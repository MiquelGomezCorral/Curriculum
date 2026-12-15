#!/usr/bin/env python3
"""Build the job search pages and publish them on the page hub.

One searchable, filterable table of five lists (jobs, companies, the approach list, contacts
and the companies left out) and a short overview page that links to it. Reads the Markdown
files in job-search/search/ and job-search/contacts/ and the toolkit's job store and ranking
reports; a missing input only leaves its list out. Writes nothing in the repository (it is
public, and contacts are kept out of it): every generated file goes to the hub's page folder
under the Git common directory. Safe to run again: every run rewrites the same page.

Usage:
    python3 job-search/pages/build_pages.py [--toolkit PATH]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

from places import fold, places_in_city_cell, places_in_job_location

PAGES = Path(__file__).resolve().parent
JOB_SEARCH = PAGES.parent
SEARCH = JOB_SEARCH / "search"
TRAPS = SEARCH / "ad-traps.md"  # written by job-search/tools/ad_traps.py scan
CONTACTS_DIR = JOB_SEARCH / "contacts"
REPO = JOB_SEARCH.parent
DEFAULT_TOOLKIT = REPO.parent / "ai-job-search"
SKILL = Path.home() / ".claude" / "skills" / "agent-artifacts"

PAGE_NAME = "job-search"
PUBLISHED_BY = "claude · opus-5.5"
REBUILD = "python3 job-search/pages/build_pages.py"
DATA_SLOT = '<script type="application/json" id="table-data">null</script>'
# The owner's order of preference; a market's files and reports carry its key in their name.
MARKETS = {
    "valencia": "Valencia region", "spain": "Rest of Spain", "belgium": "Belgium", "austria": "Austria",
    "netherlands": "Netherlands", "denmark": "Denmark", "ireland": "Ireland", "finland": "Finland", "sweden": "Sweden",
    "norway": "Norway", "uk": "United Kingdom", "germany": "Germany", "luxembourg": "Luxembourg",
}  # fmt: skip
NOT_KNOWN = "Not known"


# ======================================================================================
#                                   MARKDOWN TABLES
# ======================================================================================
MD_LINK = re.compile(r"\[([^\]]*)\]\((https?://[^)\s]+)\)")
GENERIC_LINK_TEXT = {"link", "apply", "posting", "here", "page", "site", "careers"}


def clean(text: str) -> str:
    """Plain text from a Markdown cell: no bold or code marks, links written as their address."""

    def unlink(match: re.Match) -> str:
        label, url = match.group(1).strip(), match.group(2)
        return url if label.lower() in GENERIC_LINK_TEXT or label.startswith("http") else f"{label} ({url})"

    text = MD_LINK.sub(unlink, text)
    text = text.replace("**", "").replace("`", "").replace("<br>", "; ")
    return re.sub(r"\s+", " ", text).strip()


def split_cells(line: str) -> list[str]:
    inner = line[1:-1] if line.endswith("|") and len(line) > 1 else line[1:]
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", inner)]


def read_tables(path: Path) -> list[tuple[str, list[dict[str, str]]]]:
    """Every pipe table in a Markdown file as (heading above it, rows).

    Row keys are the lowercase header names; values are the raw cell text, so callers can
    still see tags and links before cleaning.
    """
    tables, heading, header, rows = [], "", None, []
    for line in [*path.read_text(encoding="utf-8").splitlines(), ""]:
        stripped = line.strip()
        if stripped.startswith("|"):
            cells = split_cells(stripped)
            if header is None:
                header = [clean(cell).lower() for cell in cells]
            elif not rows and all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                continue
            else:
                rows.append(dict(zip(header, cells + [""] * (len(header) - len(cells)))))
            continue

        if header is not None:
            tables.append((heading, rows))
            header, rows = None, []
        if stripped.startswith("#"):
            heading = stripped.lstrip("#").strip()
    return tables


def sentence(text: str) -> str:
    return text[:1].upper() + text[1:]


def without_brackets(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", "", text)).strip(" ,;")


def merge_spellings(rows: list[dict], key: str) -> None:
    """Write every value of rows[key] (a list) in its most used spelling, so "València" and
    "Valencia" end up as one filter choice."""
    counts = Counter(value for row in rows for value in row[key])
    best: dict[str, str] = {}
    for value, _ in counts.most_common():
        best.setdefault(fold(value), value)
    for row in rows:
        row[key] = list(dict.fromkeys(best[fold(value)] for value in row[key]))


# ======================================================================================
#                                      COMPANIES
# ======================================================================================
AREAS = {  # catalogue tag -> (plain label, rank); a lower rank fits the owner better
    "cv": ("Computer vision", 0),
    "rl-optimization": ("RL and optimisation", 1),
    "nlp-speech": ("NLP and speech", 1),
    "tabular": ("Tabular and time series", 2),
    "llm": ("LLM, beside other models", 3),
    "llm-only": ("LLM apps only", 3),
}
NO_AREA = ("Not stated", 4)
BACKTICK_TAG = re.compile(r"`([A-Za-z-]+)`")
TRAILING_TAG_LIST = re.compile(r"\[([A-Za-z ,-]+)\]\s*$")

# "Open role now" is read from the Notes cell: the first rule that matches wins, no match is
# "Unsure". OPEN_ROLE_HELP explains the same rules to the reader inside the filter.
OPEN_ROLE_RULES = [
    (r"probably closed", "Unsure"),
    (r"\bnot hiring\b", "No"),
    (r"\bhiring\b", "Yes"),
    (r"not confirmed|appeared\b.*\bsearch|search snippet", "Unsure"),
    (
        r"\b(?:not|non-|none|no) ?(?:ML|machine.learning)\b|none in machine learning|no open positions"
        r"|internship only|PhD call|\bonly an? .{0,40}\bopen now",
        "No",
    ),
    (r"\bopen(?: now)?:|\bopen now\b", "Yes"),
]
OPEN_ROLE_HELP = (
    'Read from each company\'s notes. "Yes": the notes say hiring now or name an open role. '
    '"No": no machine-learning opening, only other jobs, only an internship or a PhD call. '
    '"Unsure": nothing said, or an ad seen only in search results and not confirmed.'
)
OPEN_ROLE_RANK = {"Yes": 0, "Unsure": 1, "No": 2}


def open_role(notes: str) -> str:
    for pattern, answer in OPEN_ROLE_RULES:
        if re.search(pattern, notes, re.IGNORECASE):
            return answer
    return "Unsure"


def split_areas(work: str) -> tuple[list[str], int, str]:
    """Area labels, the best area's rank, and the model-work text without its tags."""
    tags = [tag for tag in BACKTICK_TAG.findall(work) if tag.lower() in AREAS]
    work = BACKTICK_TAG.sub(lambda m: "" if m.group(1).lower() in AREAS else m.group(0), work)
    listed = TRAILING_TAG_LIST.search(work)
    if listed:
        tags += [tag.strip() for tag in listed.group(1).split(",") if tag.strip()]
        work = work[: listed.start()]

    tags = list(dict.fromkeys(tags))
    labels = [AREAS.get(tag.lower(), (tag, NO_AREA[1]))[0] for tag in tags] or [NO_AREA[0]]
    rank = min((AREAS.get(tag.lower(), NO_AREA)[1] for tag in tags), default=NO_AREA[1])
    return labels, rank, clean(work)


def split_cities(cell: str) -> list[str]:
    """Cities named in a City cell; "(+Madrid, Barcelona)" adds offices, other brackets are notes."""
    text = clean(cell)
    extra = [m.group(1) for m in re.finditer(r"\(\+([^)]*)\)", text)]
    return places_in_city_cell(",".join([text, *extra])) or [NOT_KNOWN]


def short_value(cell: str) -> str:
    text = without_brackets(clean(cell))
    return NOT_KNOWN if not text or text.lower() in {"unknown", "not researched", "-", "—"} else sentence(text)


def load_companies(path: Path, market: str) -> list[dict]:
    rows = []
    for heading, table in read_tables(path):
        for cell in table:
            if "ml work" not in cell or not clean(cell.get("company", "")):
                continue
            areas, area_rank, work = split_areas(cell["ml work"])
            notes = clean(cell.get("notes", ""))
            careers = clean(cell.get("careers page", ""))
            answer = open_role(notes)
            rows.append(
                {
                    "name": clean(cell["company"]),
                    "areas": areas,
                    "area_rank": area_rank,
                    "work": work,
                    "cities": split_cities(cell.get("city", "")),
                    "type": short_value(cell.get("type", "")),
                    "size": short_value(cell.get("size", "")),
                    "open": answer,
                    "open_rank": OPEN_ROLE_RANK[answer],
                    "careers": careers,
                    "has_careers": "Yes" if "http" in careers else "No",
                    "market": market,
                    "size_found": clean(cell.get("size", "")),
                    "platform": clean(cell.get("hiring platform", "")),
                    "remote": clean(cell.get("remote", "")),
                    "evidence": clean(cell.get("evidence", "")),
                    "notes": notes,
                    "section": re.sub(r"^\d+\.\s*", "", heading),
                    "checked": clean(cell.get("checked", "")),
                }
            )
    return rows


COMPANIES = {
    "id": "companies",
    "label": "Companies",
    "noun": "companies",
    "empty": "They appear here after the company search for a market has run.",
    "columns": [
        {"key": "name", "label": "Company"},
        {"key": "areas", "label": "Areas", "kind": "list", "sortKey": "area_rank", "sortWords": ["best first", "best last"]},
        {"key": "work", "label": "Model work", "kind": "clamp"},
        {"key": "cities", "label": "City"},
        {"key": "type", "label": "Type"},
        {"key": "size", "label": "Size", "wide": True},
        {
            "key": "open",
            "label": "Open role",
            "kind": "chip",
            "tones": {"Yes": "ok", "Unsure": "warn", "No": "muted"},
            "sortKey": "open_rank",
            "sortWords": ["yes first", "no first"],
        },
        {"key": "careers", "label": "Careers page", "wide": True},
        {"key": "market", "label": "Market", "table": False},
        {"key": "size_found", "label": "Size as found", "table": False},
        {"key": "platform", "label": "Hiring platform", "table": False},
        {"key": "remote", "label": "Remote work", "table": False},
        {"key": "evidence", "label": "Evidence", "table": False},
        {"key": "notes", "label": "Notes", "table": False},
        {"key": "section", "label": "Catalogue section", "table": False},
        {"key": "checked", "label": "Checked", "table": False},
    ],
    "filters": [
        {"key": "market", "label": "Market", "order": list(MARKETS.values())},
        {"key": "type", "label": "Type"},
        {"key": "size", "label": "Size"},
        {"key": "areas", "label": "Areas", "order": [label for label, _ in AREAS.values()] + [NO_AREA[0]]},
        {"key": "cities", "label": "City"},
        {"key": "has_careers", "label": "Careers page", "order": ["Yes", "No"]},
        {"key": "open", "label": "Open role", "order": list(OPEN_ROLE_RANK), "help": OPEN_ROLE_HELP},
    ],
    "sort": {"key": "areas", "dir": "asc"},
    "tiebreak": "name",
}


# ======================================================================================
#                                     RANKED JOBS
# ======================================================================================
TIERS = {  # work-type tiers from the toolkit's 04-job-evaluation.md
    "A": "A: building and training models",
    "B": "B: model-level LLM work",
    "C": "C: LLM applications",
    "D": "D: prompt or agent building",
}
NOT_ML_TIER = "None: not model work"
TIER_LETTER = re.compile(r"^\W*(?:tier\s+)?([A-D])\b", re.IGNORECASE)
JOB_STATUSES = {  # the store's status -> plain word; "skipped" is the report's "Excluded"
    "ranked": "Ranked",
    "left out": "Left out",  # ranked by the toolkit, then failed its location or language check
    "older": "Older than 14 days",  # open on the employer's page, posted past the limit; a stored copy keeps its score
    "skipped": "Excluded",
    "unreachable": "Could not fetch",
    "expired": "Expired",
    "new": "Not ranked yet",
}
VERDICTS = ["Strong Fit", "Good Fit", "Moderate Fit", "Weak Fit", "Poor Fit", "Left out: location", "Left out: language"]
VERDICT_TONES = {"Strong Fit": "ok", "Good Fit": "ok", "Moderate Fit": "warn", "Left out: location": "bad", "Left out: language": "bad"}
URL = re.compile(r"https?://[^\s)<>|]+")
REMOTE = re.compile(r"\b(?:remote|remoto|teletrabajo|home ?office)\b", re.IGNORECASE)


def split_flags(text: str) -> list[str]:
    flags = [flag.strip() for flag in clean(text).split(";")]
    return [flag for flag in flags if flag and flag.lower() not in {"none", "-", "—", "n/a"}]


def flag_kind(flag: str) -> str:
    """The filter choice for a flag: its name before any ": detail", without amounts or
    asides, so "salary 50-90k stated" and "salary 48-78k stated" share one choice while
    "defence (Spain)" keeps its one-word bracket."""
    kind = re.sub(r"\s*\([^)]*[\d\s][^)]*\)", "", flag.split(":")[0])
    return re.sub(r"^salary \S*\d\S*", "salary", kind).strip()


def tier_label(note: str) -> str:
    """The tier's plain label; empty when no report gave one."""
    letter = TIER_LETTER.match(note)
    if letter:
        return TIERS[letter.group(1).upper()]
    return NOT_ML_TIER if note.lower().startswith("none") else ""


def posting_key(url: str) -> str:
    return url.strip().rstrip("/")


LEGAL_FORM = re.compile(r"[\s,]+(?:s\.?l\.?u?\.?|s\.?a\.?u?\.?|gmbh|ltd\.?|inc\.?|corp\.?)$", re.IGNORECASE)


def name_key(company: str, title: str) -> str:
    """Second join key: a report may link the employer's own page while the store keeps a board copy."""
    return company_key(LEGAL_FORM.sub("", company.strip())) + "|" + re.sub(r"[^a-z0-9]", "", fold(title))


def load_report_notes(reports: list[Path]) -> dict[str, dict]:
    """Tier, flags and ranking note per posting address, from the ranking reports' tables.

    The toolkit's store keeps no tier or flags; the reports do. Newer reports win.
    """
    notes: dict[str, dict] = {}
    for path in sorted(reports):
        for _, table in read_tables(path):
            for cell in table:
                if "tier" not in cell and "flags" not in cell:
                    continue
                note = {
                    "market": report_market(path),
                    "tier_note": clean(cell.get("tier", "")),
                    "flags": split_flags(cell.get("flags", "")),
                    "reason": clean(cell.get("one-line reason", "")),
                }
                address = next((URL.search(value) for value in cell.values() if URL.search(value)), None)
                if address:
                    notes[posting_key(address.group(0))] = note
                if cell.get("company") and cell.get("title"):
                    notes[name_key(clean(cell["company"]), clean(cell["title"]))] = note
        # A posting the report lists outside its tables (excluded, not fetched) still belongs to its market.
        for address in URL.findall(path.read_text(encoding="utf-8")):
            notes.setdefault(posting_key(address), {"market": report_market(path)})
    return notes


OLDER_HEADING = "older than 14 days"  # the reports' "Open on the employer's page, older than 14 days" table
EMPLOYER_PAGE = "employer page"  # source of a role the toolkit does not store


def older_roles(reports: list[Path]) -> list[dict]:
    """Roles a report found open on the employer's page but past the 14-day limit, shaped like store entries.

    One row per posting address; the first report row wins, so its company name is the one matched to the store.
    """
    found: dict[str, dict] = {}
    for path in sorted(reports):
        for heading, table in read_tables(path):
            if OLDER_HEADING not in heading.lower():
                continue
            for cell in table:
                address = URL.search(cell.get("url", ""))
                if not address or posting_key(address.group(0)) in found:
                    continue
                posted = clean(cell.get("posted", ""))
                day = re.match(r"\d{4}-\d{2}-\d{2}", posted)
                basis = posted[day.end() :].strip() if day else posted
                bracketed = re.fullmatch(r"\(([^()]*)\)", basis)
                found[posting_key(address.group(0))] = {
                    "title": clean(cell.get("title", "")),
                    "company": clean(cell.get("company", "")),
                    "location": clean(cell.get("place", "")),
                    "url": address.group(0),
                    "posted_date": day.group(0) if day else "",
                    "status": "older",
                    "portal": EMPLOYER_PAGE,
                    "note": bracketed.group(1) if bracketed else basis,
                }
    return list(found.values())


def report_market(path: Path) -> str:
    """The market a ranking report covers, from its file name (one run per market)."""
    return next((label for key, label in MARKETS.items() if key in path.stem), "")


def job_places(location: str) -> list[str]:
    """The places a job ad names, plus "Remote" when it offers remote work."""
    places = places_in_job_location(location)
    if REMOTE.search(location):
        places.append("Remote")
    return places or [NOT_KNOWN]


def load_traps(path: Path) -> dict[str, list[str]]:
    """Each ad's rows in ad-traps.md by posting address, as "kind: quoted text (bait words: ...)"."""
    traps: dict[str, list[str]] = {}
    for _, rows in read_tables(path) if path.is_file() else []:
        for row in rows:
            words = clean(row.get("bait words", ""))
            detail = f"{clean(row.get('kind', ''))}: {clean(row.get('quoted text', ''))}"
            traps.setdefault(posting_key(clean(row.get("url", ""))), []).append(detail + (f" (bait words: {words})" if words else ""))
    return traps


def load_jobs(store: Path, reports: list[Path], traps: dict[str, list[str]]) -> list[dict]:
    try:
        data = json.loads(store.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        print(f"warning: jobs left out, cannot read {store}: {error}", file=sys.stderr)
        return []
    entries = data.get("seen", data) if isinstance(data, dict) else {}
    report_notes = load_report_notes(reports)
    stored = [entry for entry in entries.values() if isinstance(entry, dict)]
    older = older_roles(reports)
    # A report dates a role by the employer's page while the store keeps a board copy of it: the stored
    # copy shows once, as older, with its score. A copy that failed a check stays "left out".
    aged = {posting_key(role["url"]): role for role in older}
    aged |= {name_key(role["company"], role["title"]): role for role in older}
    covered: set[str] = set()
    shown = []
    for entry in stored:
        by_name = name_key(entry["company"], entry.get("title") or "") if entry.get("company") else ""
        role = aged.get(posting_key(entry.get("url") or "")) or aged.get(by_name)
        if role and entry.get("status") in ("ranked", "new"):
            covered.add(role["url"])
            if "FAIL" not in (entry.get("location_verdict"), entry.get("language_gate")):
                entry = {**entry, "status": "older", "posted_date": role["posted_date"], "note": role["note"]}
        shown.append(entry)
    shown += [role for role in older if role["url"] not in covered]

    rows = []
    for entry in shown:
        url = entry.get("url") or ""
        noted = report_notes.get(posting_key(url)) or report_notes.get(
            name_key(entry.get("company") or "", entry.get("title") or ""), {}
        )

        flags = list(noted.get("flags", []))
        if entry.get("location_verdict") == "FLAG":
            flags.append("location to check")
        if entry.get("language_gate") == "FLAG":
            flags.append("language level to check")
        if entry.get("guard") not in (None, "clean"):
            flags.append("posting text warning")
        trap = traps.get(posting_key(url), [])
        if trap:
            flags.append("trap in the ad")

        if entry.get("location_verdict") == "FAIL":
            verdict = "Left out: location"
        elif entry.get("language_gate") == "FAIL":
            verdict = "Left out: language"
        else:
            verdict = entry.get("rank_verdict") or ""
        status = entry.get("status") or ""
        # A failed check drops the job: no score in the list, so it never sorts among the real candidates.
        left_out = status == "ranked" and verdict.startswith("Left out")
        score = None if left_out else entry.get("rank_score")
        scored_before = f"Scored {entry.get('rank_score')} before the check that left it out." if left_out else ""
        language = " ".join(filter(None, [entry.get("language_gate"), entry.get("language_note")]))

        rows.append(
            {
                "title": entry.get("title") or "Untitled posting",
                "url": url,
                "score": score,
                "company": entry.get("company") or NOT_KNOWN,
                "place": job_places(entry.get("location") or ""),
                "market": noted.get("market", ""),
                "tier": tier_label(noted.get("tier_note", "")),
                "verdict": verdict,
                "flags": flags,
                "flag_kinds": list(dict.fromkeys(flag_kind(flag) for flag in flags)),
                "status": JOB_STATUSES["left out"] if left_out else JOB_STATUSES.get(status, sentence(status)),
                "ranked": status == "ranked" or (status == "older" and entry.get("rank_score") is not None),
                "source": (entry.get("portal") or entry.get("source") or NOT_KNOWN).removesuffix("-search"),
                "posted": entry.get("posted_date") or "",
                "location": entry.get("location") or "",
                "tier_note": noted.get("tier_note", ""),
                "deadline": entry.get("deadline") or "",
                "employment": (entry.get("employment_type") or "").replace("_", " "),
                "strengths": entry.get("strengths") or [],
                "gaps": entry.get("gaps") or [],
                "reason": noted.get("reason", "") or scored_before,
                "note": entry.get("note") or "",
                "location_check": entry.get("location_verdict") or "",
                "language_check": language,
                "guard": entry.get("guard") or "",
                "trap": trap,
                "first_seen": entry.get("first_seen") or "",
                "rank_date": entry.get("rank_date") or "",
            }
        )
    merge_spellings(rows, "place")
    return rows


JOBS = {
    "id": "jobs",
    "label": "Jobs",
    "noun": "jobs",
    "empty": "They appear here after a job search has run.",
    "columns": [
        {"key": "title", "label": "Job", "link": "url"},
        {"key": "score", "label": "Score", "kind": "number"},
        {"key": "company", "label": "Company"},
        {"key": "place", "label": "Location"},
        {"key": "tier", "label": "Tier"},
        {"key": "verdict", "label": "Verdict", "kind": "chip", "tones": VERDICT_TONES, "sortKey": "score", "sortWords": ["weakest first", "best first"]},
        {"key": "flags", "label": "Flags", "kind": "list"},
        {"key": "status", "label": "Status"},
        {"key": "source", "label": "Source", "wide": True},
        {"key": "posted", "label": "Posted", "kind": "date", "wide": True, "sortWords": ["oldest first", "newest first"]},
        {"key": "url", "label": "Posting", "table": False},
        {"key": "location", "label": "Location as posted", "table": False},
        {"key": "market", "label": "Market", "table": False},
        {"key": "tier_note", "label": "Tier as noted", "table": False},
        {"key": "deadline", "label": "Deadline", "table": False},
        {"key": "employment", "label": "Employment type", "table": False},
        {"key": "strengths", "label": "Strengths", "table": False},
        {"key": "gaps", "label": "Gaps", "table": False},
        {"key": "reason", "label": "Ranking note", "table": False},
        {"key": "note", "label": "Search note", "table": False},
        {"key": "location_check", "label": "Location check", "table": False},
        {"key": "language_check", "label": "Language check", "table": False},
        {"key": "guard", "label": "Posting check", "table": False},
        {"key": "trap", "label": "Trap in the ad", "table": False},
        {"key": "first_seen", "label": "First seen", "table": False},
        {"key": "rank_date", "label": "Ranked on", "table": False},
    ],
    "filters": [
        {"key": "score", "label": "Lowest score", "kind": "min"},
        {"key": "verdict", "label": "Verdict", "order": VERDICTS},
        {"key": "tier", "label": "Tier", "order": [*TIERS.values(), NOT_ML_TIER]},
        {"key": "flag_kinds", "label": "Flags"},
        {"key": "company", "label": "Company"},
        {"key": "place", "label": "Location"},
        {
            "key": "market",
            "label": "Market",
            "order": list(MARKETS.values()),
            "help": "From the ranking report that lists the job. A job no report lists yet has no market.",
        },
        {"key": "status", "label": "Status", "order": list(JOB_STATUSES.values())},
        {"key": "source", "label": "Source"},
    ],
    "sort": {"key": "score", "dir": "desc"},
    "tiebreak": "title",
    # Details order: what every posting has first, then the ranking, drawn only for ranked jobs, so an
    # unranked job's details are the first part of a ranked job's and no field changes place.
    "details": [
        {"keys": ["title", "url", "company", "place", "location", "market", "status", "source", "posted", "first_seen", "deadline", "employment", "note"]},
        {
            "keys": ["score", "verdict", "tier", "tier_note", "flags", "trap", "strengths", "gaps", "reason", "location_check", "language_check", "guard", "rank_date"],
            "when": "ranked",
        },
    ],
}


# ======================================================================================
#                             APPROACH LIST AND LEFT OUT
# ======================================================================================
PRIORITIES = ["High", "Medium", "Low"]
STATUSES = ["Rejected by owner", "Rejected", "No evidence yet"]


def load_approach(path: Path, market: str) -> list[dict]:
    rows = []
    for _, table in read_tables(path):
        for cell in table:
            if "priority" not in cell or not clean(cell.get("company", "")):
                continue
            route = clean(cell.get("where to send an open application", ""))
            priority = sentence(clean(cell["priority"]))
            rows.append(
                {
                    "name": clean(cell["company"]),
                    "priority": priority,
                    "priority_rank": PRIORITIES.index(priority) if priority in PRIORITIES else len(PRIORITIES),
                    "work": clean(cell.get("their model work", "")),
                    "open_now": clean(cell.get("open role now", "")),
                    "route": route,
                    "has_route": "No" if not route or route.lower().startswith("none") else "Yes",
                    "team": clean(cell.get("team page", "")),
                    "size": clean(cell.get("size", "")),
                    "market": market,
                    "checked": clean(cell.get("checked", "")),
                }
            )
    return rows


APPROACH = {
    "id": "approach",
    "label": "Approach list",
    "noun": "companies to approach",
    "empty": "They appear here after the approach list for a market has been made.",
    "columns": [
        {"key": "name", "label": "Company"},
        {"key": "priority", "label": "Priority", "sortKey": "priority_rank", "sortWords": ["high first", "low first"]},
        {"key": "work", "label": "Their model work", "kind": "clamp"},
        {"key": "open_now", "label": "Open role now", "kind": "clamp"},
        {"key": "route", "label": "Where to apply", "kind": "wrap"},
        {"key": "team", "label": "Team page", "wide": True},
        {"key": "size", "label": "Size", "wide": True},
        {"key": "market", "label": "Market", "table": False},
        {"key": "checked", "label": "Checked", "table": False},
    ],
    "filters": [
        {"key": "priority", "label": "Priority", "order": PRIORITIES},
        {"key": "has_route", "label": "Published route", "order": ["Yes", "No"], "help": 'Yes when the list names a place to send an open application, not "none found".'},
        {"key": "market", "label": "Market", "order": list(MARKETS.values())},
    ],
    "sort": {"key": "priority", "dir": "asc"},
    "tiebreak": "",
}


def load_left_out(path: Path) -> list[dict]:
    rows = []
    for _, table in read_tables(path):
        for cell in table:
            if "reason" not in cell or not clean(cell.get("company", "")):
                continue
            reason = clean(cell["reason"])
            status = sentence(clean(cell.get("status", "")).lower())
            market = clean(cell.get("market", ""))
            rows.append(
                {
                    "name": clean(cell["company"]),
                    "market": MARKETS.get(fold(market), market) or NOT_KNOWN,
                    "status": status,
                    "status_rank": STATUSES.index(status) if status in STATUSES else len(STATUSES),
                    "reason": reason,
                    "reason_group": sentence(re.split(r":|\.\s|;", reason, maxsplit=1)[0].strip()) or NOT_KNOWN,
                    "date": clean(cell.get("date", "")),
                    "by": clean(cell.get("by", "")),
                }
            )
    return rows


LEFT_OUT = {
    "id": "left-out",
    "label": "Left out",
    "noun": "companies left out",
    "empty": "They appear here once the company search has left some companies out.",
    "columns": [
        {"key": "name", "label": "Company"},
        {"key": "market", "label": "Market"},
        {"key": "status", "label": "Status", "sortKey": "status_rank", "sortWords": ["owner's picks first", "no evidence first"]},
        {"key": "reason", "label": "Reason", "kind": "wrap"},
        {"key": "date", "label": "Date", "kind": "date"},
        {"key": "by", "label": "By"},
    ],
    "filters": [
        {"key": "market", "label": "Market", "order": list(MARKETS.values())},
        {"key": "status", "label": "Status", "order": STATUSES},
        {"key": "reason_group", "label": "Reason"},
    ],
    "sort": {"key": "status", "dir": "asc"},
    "tiebreak": "name",
}


# ======================================================================================
#                                       CONTACTS
# ======================================================================================
def or_blank(text: str) -> str:
    return "" if text.lower() in {"-", "—", "none", "n/a"} else text


def company_key(name: str) -> str:
    """Contacts count for a company when both names agree up to the first comma, without
    bracketed parts, case, accents or punctuation: "ITI" matches "ITI (Instituto ...)"."""
    return re.sub(r"[^a-z0-9]", "", fold(without_brackets(name).split(",")[0]))


def load_contacts(path: Path, market: str) -> list[dict]:
    """Rows of the file's first table that has Company and Email columns."""
    for _, table in read_tables(path):
        if not table or not {"company", "email"} <= table[0].keys():
            continue
        return [
            {
                "name": clean(cell["company"]),
                "person": or_blank(clean(cell.get("person", ""))),
                "role": or_blank(clean(cell.get("role", ""))),
                "email": clean(cell["email"]) if "@" in cell["email"] else "",
                "kind": sentence(clean(cell.get("kind", ""))),
                "found": or_blank(clean(cell.get("found at", ""))),
                "note": or_blank(clean(cell.get("note", ""))),
                "checked": clean(cell.get("checked", "")),
                "market": market,
            }
            for cell in table
            if clean(cell["company"])
        ]
    return []


def with_contact_counts(spec: dict, rows: list[dict], counts: Counter) -> dict:
    """The data set, plus a "Contacts" count column when any contact is known."""
    if not counts:
        return {**spec, "rows": rows}
    for row in rows:
        row["contacts"] = counts.get(company_key(row["name"]))
    column = {"key": "contacts", "label": "Contacts", "kind": "number", "sortWords": ["fewest first", "most first"]}
    shown = [c for c in spec["columns"] if c.get("table", True)]
    hidden = [c for c in spec["columns"] if not c.get("table", True)]
    return {**spec, "columns": [*shown, column, *hidden], "rows": rows}


CONTACTS = {
    "id": "contacts",
    "label": "Contacts",
    "noun": "contacts",
    "empty": "They appear here after the contacts search for a market has run.",
    "columns": [
        {"key": "name", "label": "Company"},
        {"key": "person", "label": "Person"},
        {"key": "role", "label": "Role"},
        {"key": "email", "label": "Email"},
        {"key": "kind", "label": "Kind"},
        {"key": "found", "label": "Found at", "wide": True},
        {"key": "note", "label": "Note", "kind": "clamp"},
        {"key": "checked", "label": "Checked", "kind": "date", "wide": True},
        {"key": "market", "label": "Market", "table": False},
    ],
    "filters": [
        {"key": "kind", "label": "Kind"},
        {"key": "role", "label": "Role"},
        {"key": "name", "label": "Company"},
        {"key": "market", "label": "Market", "order": list(MARKETS.values())},
    ],
    "sort": {"key": "name", "dir": "asc"},
    "tiebreak": "person",
}


# ======================================================================================
#                                    PAGE BUILDING
# ======================================================================================
def market_of(path: Path, prefix: str) -> str:
    stem = path.stem.removeprefix(prefix)
    return MARKETS.get(stem, sentence(stem.replace("-", " ")))


def changed_on(path: Path) -> str:
    return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")


def collect(toolkit: Path) -> tuple[list[dict], list[list[str]]]:
    """The five data sets and one "Built from" line per input: file, what it holds, rows, date."""
    sources: list[list[str]] = []

    def add(path: Path, what: str, rows: int | str) -> None:
        sources.append([path.relative_to(REPO.parent).as_posix(), what, str(rows), changed_on(path)])

    def missing(where: str, what: str) -> None:
        sources.append([where, what, "not found yet", ""])

    companies = []
    for path in sorted(SEARCH.glob("companies-*.md")):
        if path.name == "companies-rejected.md":
            continue
        rows = load_companies(path, market_of(path, "companies-"))
        companies += rows
        add(path, f"Company catalogue, {market_of(path, 'companies-')}", len(rows))
    if not companies:
        missing("Curriculum/job-search/search/companies-<market>.md", "Company catalogues")
    merge_spellings(companies, "cities")

    approach = []
    for path in sorted(SEARCH.glob("outreach-*.md")):
        rows = load_approach(path, market_of(path, "outreach-"))
        approach += rows
        add(path, f"Approach list, {market_of(path, 'outreach-')}", len(rows))
    if not approach:
        missing("Curriculum/job-search/search/outreach-<market>.md", "Approach list")

    contacts = []
    for path in sorted(CONTACTS_DIR.glob("contacts-*.md")):
        rows = load_contacts(path, market_of(path, "contacts-"))
        contacts += rows
        add(path, f"Contacts, {market_of(path, 'contacts-')}", len(rows))
    if not contacts:
        missing("Curriculum/job-search/contacts/contacts-<market>.md", "Contacts")
    contact_counts = Counter(company_key(row["name"]) for row in contacts)

    left_out = []
    rejected = SEARCH / "companies-rejected.md"
    if rejected.is_file():
        left_out = load_left_out(rejected)
        add(rejected, "Companies left out", len(left_out))
    else:
        missing("Curriculum/job-search/search/companies-rejected.md", "Companies left out")

    jobs = []
    store = toolkit / "job_scraper" / "seen_jobs.json"
    reports = sorted((toolkit / "reports").glob("*.md"))
    if store.is_file():
        traps = load_traps(TRAPS)
        jobs = load_jobs(store, reports, traps)
        from_pages = sum(row["source"] == EMPLOYER_PAGE for row in jobs)
        add(store, "Ranked jobs (the toolkit's job store)", len(jobs) - from_pages)
        for path in reports:
            add(path, "Work type and flags of ranked jobs; open roles older than 14 days", "joined by posting address")
        if TRAPS.is_file():
            add(TRAPS, "Traps found in job ads (flag \"trap in the ad\")", len(traps))
    else:
        missing(f"{toolkit.name}/job_scraper/seen_jobs.json", "Ranked jobs")

    sets = [
        {**JOBS, "rows": jobs},
        with_contact_counts(COMPANIES, companies, contact_counts),
        with_contact_counts(APPROACH, approach, contact_counts),
        {**CONTACTS, "rows": contacts},
        {**LEFT_OUT, "rows": left_out},
    ]
    return sets, sources


def overview(sets: list[dict], sources: list[list[str]], built: datetime) -> dict:
    """The engine page (agent-artifacts report template shape) that links to the table."""
    rows = {s["id"]: s["rows"] for s in sets}
    per_market = Counter(row["market"] for row in rows["companies"])
    ranked = sum(row["status"] == JOB_STATUSES["ranked"] for row in rows["jobs"])
    stats = [{"value": str(ranked), "label": f"jobs ranked, of {len(rows['jobs'])} found", "tone": "info"}]
    stats += [{"value": str(n), "label": f"companies, {market}"} for market, n in per_market.items()]
    stats += [
        {"value": str(len(rows["approach"])), "label": "on the approach list"},
        {"value": str(len(rows["contacts"])), "label": "contacts"},
        {"value": str(len(rows["left-out"])), "label": "companies left out", "tone": "muted"},
    ]
    return {
        "eyebrow": f"Job search · built {built:%Y-%m-%d %H:%M}",
        "title": "Job search data",
        "subtitle": (
            "Every job, company and decision from the job search in one table you can search, "
            "filter and sort. The table keeps your search and filters in its address, so a "
            "bookmark or a shared link opens the same view."
        ),
        "sections": [
            {
                "id": "open",
                "title": "Open the table",
                "blocks": [
                    {
                        "type": "callout",
                        "title": "Job search table",
                        "text": "[Open the job search table](table.html): jobs, companies, the approach list, contacts and the companies left out.",
                        "tone": "info",
                    },
                    {"type": "stats", "items": stats},
                ],
            },
            {
                "id": "sources",
                "title": "Built from",
                "blocks": [
                    {"type": "text", "text": "Each list comes from these files. A list whose file is not found yet is left out of the table."},
                    {"type": "table", "columns": ["File", "What it holds", "Rows", "Last changed"], "rows": sources},
                ],
            },
            {
                "id": "rebuild",
                "title": "Rebuild it",
                "blocks": [
                    {"type": "text", "text": "Run this from the Curriculum repository after the files change. It updates this page at the same address."},
                    {"type": "code", "text": REBUILD},
                ],
            },
        ],
    }


def run(*command: str) -> str:
    """Run a page-skill script from the repository, so the hub files the page under it."""
    result = subprocess.run(command, cwd=REPO, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"{Path(command[1]).name} {command[2]} failed:\n{(result.stderr or result.stdout).strip()}")
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)
    return result.stdout.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and publish the job search table page.")
    parser.add_argument("--toolkit", type=Path, default=DEFAULT_TOOLKIT, help="the ai-job-search toolkit folder")
    args = parser.parse_args()

    built = datetime.now().astimezone()
    sets, sources = collect(args.toolkit.resolve())
    template = (PAGES / "table.html").read_text(encoding="utf-8")
    if template.count(DATA_SLOT) != 1:
        sys.exit(f"{PAGES / 'table.html'} must hold the data slot exactly once: {DATA_SLOT}")

    # "<" escaped so no text inside the data can close the script element early.
    payload = json.dumps({"built": built.isoformat(), "files": len(sources), "sets": sets}, ensure_ascii=False, separators=(",", ":"))
    viewer = template.replace(DATA_SLOT, DATA_SLOT.replace("null", payload.replace("<", "\\u003c")))

    hub = str(SKILL / "scripts" / "hub.py")
    folder = Path(run(sys.executable, hub, "dir", PAGE_NAME).splitlines()[-1])
    (folder / "table.html").write_text(viewer, encoding="utf-8")
    (folder / "data.json").write_text(json.dumps(overview(sets, sources, built), ensure_ascii=False, indent=2), encoding="utf-8")
    run(sys.executable, str(SKILL / "scripts" / "fill.py"), str(folder / "data.json"), str(folder / "index.html"))
    print(
        run(
            sys.executable, hub, "publish", str(folder),
            "--title", "Job search table",
            "--desc", "Search, filter and sort the jobs, companies, approach list, contacts and companies left out",
            "--by", PUBLISHED_BY,
        )
    )
    for s in sets:
        print(f"{s['label']}: {len(s['rows'])} rows")


if __name__ == "__main__":
    main()
