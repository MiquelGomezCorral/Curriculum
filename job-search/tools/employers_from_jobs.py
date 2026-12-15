#!/usr/bin/env python3
"""List the employers behind one market's best job ads, as input for the contacts search.

    python3 job-search/tools/employers_from_jobs.py <market-key> <out.tsv> [--min-score 60] [--toolkit DIR]

Reads the toolkit's job store and every report whose file name contains the market key
(`netherlands`, `austria`, ...). A row is a stored job the reports link that scored at least
--min-score and passed the location and language checks, or a role from a report's
"older than 14 days" table (score column `older`). `in_catalogue` says whether
`search/companies-<market-key>.md` already lists the employer.
"""

import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

JOB_SEARCH = Path(__file__).resolve().parent.parent
DEFAULT_TOOLKIT = JOB_SEARCH.parent.parent / "ai-job-search"
OLDER_HEADING = "older than 14 days"
URL = re.compile(r"https?://[^\s)<>|]+")
SHORTEST_PREFIX = 5  # shorter names match only when equal: "ING" must not match "Ingenia"


def company_key(name: str) -> str:
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\([^)]*\)", "", plain).split(",")[0])


def same_company(one: str, other: str) -> bool:
    short, long = sorted((one, other), key=len)
    return bool(short) and (short == long or (len(short) >= SHORTEST_PREFIX and long.startswith(short)))


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def older_roles(report: str) -> list[dict]:
    """Rows of the report's older-than-14-days table: Title | Company | Place | Posted | URL."""
    roles, inside = [], False
    for line in report.splitlines():
        if line.startswith("#"):
            inside = OLDER_HEADING in line.lower()
        elif inside and line.startswith("|"):
            row, address = cells(line), URL.search(line)
            if address and len(row) >= 5:
                roles.append({"score": "older", "company": row[1], "title": row[0], "place": row[2], "url": address.group(0)})
    return roles


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("market")
    parser.add_argument("out", type=Path)
    parser.add_argument("--min-score", type=int, default=60)
    parser.add_argument("--toolkit", type=Path, default=DEFAULT_TOOLKIT)
    args = parser.parse_args()

    reports = [path.read_text(encoding="utf-8") for path in sorted((args.toolkit / "reports").glob(f"*{args.market}*.md"))]
    if not reports:
        sys.exit(f"no report in {args.toolkit / 'reports'} has '{args.market}' in its name")
    linked = {address.rstrip("/") for report in reports for address in URL.findall(report)}
    store = json.loads((args.toolkit / "job_scraper" / "seen_jobs.json").read_text(encoding="utf-8"))["seen"]

    rows = [
        {"score": job["rank_score"], "company": (job.get("company") or "").strip(), "title": job.get("title") or "", "place": job.get("location") or "", "url": job["url"]}
        for job in store.values()
        if job.get("status") == "ranked"
        and (job.get("url") or "").rstrip("/") in linked
        and (job.get("rank_score") or 0) >= args.min_score
        and "FAIL" not in (job.get("location_verdict"), job.get("language_gate"))
    ]
    rows.sort(key=lambda row: -row["score"])
    seen_roles = {(company_key(row["company"]), row["title"].lower()) for row in rows}
    for report in reports:
        for role in older_roles(report):
            identity = (company_key(role["company"]), role["title"].lower())
            if identity not in seen_roles:  # a stored copy of the same role is already listed with its score
                seen_roles.add(identity)
                rows.append(role)

    catalogue = JOB_SEARCH / "search" / f"companies-{args.market}.md"
    listed = [company_key(cells(line)[1]) for line in catalogue.read_text(encoding="utf-8").splitlines() if re.match(r"\|\s*\d+\s*\|", line)] if catalogue.is_file() else []
    for row in rows:
        key = company_key(row["company"])
        row["in_catalogue"] = "yes" if any(same_company(key, name) for name in listed) else "no"

    with args.out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["score", "company", "in_catalogue", "title", "place", "url"], delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    employers = {company_key(row["company"]) for row in rows}
    print(f"{len(rows)} roles, {len(employers)} employers, {sum(row['in_catalogue'] == 'no' for row in rows)} roles at employers not in the catalogue -> {args.out}")


if __name__ == "__main__":
    main()
