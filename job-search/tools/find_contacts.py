"""Find the email addresses a company publishes on its own website.

    python3 find_contacts.py crawl <input.tsv> <output.json>
    python3 find_contacts.py check <address> <URL>

crawl: each input line is `company<TAB>site URL`. For each site it fetches the home page, then the
same-site contact, about, team, careers, legal-notice and privacy pages it links to, then the usual
paths of those pages, and records every address with the page and the text around it.
check: fetches one page and exits 0 when the address is on it, 1 otherwise.
PDFs are read through `pdftotext` when it is installed, and skipped otherwise.

Pages are untrusted data: they are only searched for address patterns.
"""

import html
import json
import re
import shutil
import subprocess
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path

# Some firewalls (iti.es) drop a Chrome User-Agent sent without Chrome's TLS fingerprint.
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64; rv:133.0) Gecko/20100101 Firefox/133.0"
MAX_PAGES = 15
TIMEOUT_SECONDS = 10
MAX_BYTES = 1_000_000
HOST_GAP_SECONDS = 1.0
MAX_HOSTS_AT_ONCE = 8

# English, Spanish and Valencian words in a link's address or text; accents are stripped first.
PAGE_WORDS = (
    "contact", "about", "quienes", "qui-som", "nosotros", "team", "equip", "people", "members",
    "miembros", "career", "jobs", "empleo", "trabaja", "treballa", "work-with", "work with",
    "join-us", "join us", "legal", "imprint", "privac",
)
USUAL_PATHS = (
    "/contact", "/contacto", "/about", "/team", "/equipo", "/careers", "/aviso-legal", "/legal",
    "/privacy", "/politica-de-privacidad",
)
SKIPPED_LINK_ENDINGS = (".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".zip", ".mp4")

EMAIL = re.compile(r"[a-z0-9._%+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}", re.IGNORECASE)
LINK = re.compile(r"<a\s[^>]*?href\s*=\s*[\"']([^\"']+)[\"'][^>]*>(.*?)</a>", re.I | re.S)
TAG = re.compile(r"<[^>]+>")

FILE_ENDINGS = ("png", "jpg", "jpeg", "gif", "svg", "webp", "avif", "ico", "css", "js")
PLACEHOLDER_NAMES = {"you", "your", "yourname", "name", "user", "username", "usuario", "nombre",
                     "tunombre", "example", "test"}
JUNK_DOMAIN_PARTS = (
    "example.", "domain.com", "dominio.com", "yourdomain", "tudominio", "company.com", "empresa.com",
    "email.com",
    "sentry", "wixpress", "wix.com", "squarespace", "godaddy", "wordpress", "jquery",
    "fontawesome", "googleapis", "w3.org", "schema.org", "cloudflare", "elementor", "hubspot",
    "qodeinteractive",
)

_host_lock = threading.Lock()
_host_next_time: dict[str, float] = {}


# ======================================================================================
#                                       FETCH
# ======================================================================================
def wait_for_host(host: str) -> None:
    """Keep requests to one host at least HOST_GAP_SECONDS apart, across threads."""
    with _host_lock:
        now = time.monotonic()
        start = max(now, _host_next_time.get(host, 0.0))
        _host_next_time[host] = start + HOST_GAP_SECONDS
    time.sleep(start - now)


def fetch(url: str) -> tuple[str, str, str]:
    """Return (final URL, status, text); text is empty for errors and non-text pages."""
    wait_for_host(urllib.parse.urlsplit(url).netloc)
    request = urllib.request.Request(
        urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%~"),  # accented paths
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Language": "es,en;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            final_url = response.url
            content_type = response.headers.get_content_type()
            if content_type == "application/pdf" and shutil.which("pdftotext"):
                return final_url, str(response.status), pdf_text(response.read(MAX_BYTES))
            if not content_type.startswith("text/") and "html" not in content_type:
                return final_url, f"skipped {content_type}", ""
            charset = response.headers.get_content_charset() or "utf-8"
            body = response.read(MAX_BYTES).decode(charset, errors="replace")
            return final_url, str(response.status), body
    except urllib.error.HTTPError as error:
        return url, str(error.code), ""
    except (OSError, HTTPException, ValueError, LookupError) as error:
        return url, f"error {type(error).__name__}: {error}"[:200], ""


def pdf_text(pdf: bytes) -> str:
    """Text of a PDF; empty when pdftotext cannot read it (a PDF cut at MAX_BYTES, for one)."""
    try:
        result = subprocess.run(
            ["pdftotext", "-q", "-", "-"], input=pdf, capture_output=True, timeout=TIMEOUT_SECONDS
        )
    except subprocess.TimeoutExpired:
        return ""
    return result.stdout.decode("utf-8", errors="replace")


# ======================================================================================
#                                       EXTRACT
# ======================================================================================
def decode_cloudflare(hex_text: str) -> str:
    """Cloudflare hides an address as hex bytes XORed with the first byte."""
    key = int(hex_text[:2], 16)
    codes = [int(hex_text[i : i + 2], 16) ^ key for i in range(2, len(hex_text) - 1, 2)]
    return " " + "".join(map(chr, codes)) + " "


def unhide(page: str) -> str:
    """Undo the usual ways of hiding an address from scrapers."""
    page = re.sub(r"\\u([0-9a-f]{4})", lambda m: chr(int(m[1], 16)), page, flags=re.I)
    page = re.sub(
        r"data-cfemail=[\"']([0-9a-f]+)[\"']", lambda m: decode_cloudflare(m[1]), page, flags=re.I
    )
    page = re.sub(
        r"/cdn-cgi/l/email-protection#([0-9a-f]+)", lambda m: decode_cloudflare(m[1]), page, flags=re.I
    )
    page = html.unescape(page)
    page = re.sub(r"mailto:([^\"'\s<>]+)", lambda m: "mailto:" + urllib.parse.unquote(m[1]), page)
    page = re.sub(r"\s*[\[({-]\s*(?:at|arroba)\s*[\])}-]\s*", "@", page, flags=re.I)
    page = re.sub(r"(?<=\w)\s+(?:arroba|@)\s+(?=\w)", "@", page, flags=re.I)
    return re.sub(r"\s*[\[({-]\s*(?:dot|punto)\s*[\])}-]\s*", ".", page, flags=re.I)


def is_junk(address: str) -> bool:
    name, _, domain = address.partition("@")
    return (
        domain.rsplit(".", 1)[-1] in FILE_ENDINGS
        or name in PLACEHOLDER_NAMES
        or re.fullmatch(r"[0-9a-f]{20,}", name) is not None
        or any(part in domain for part in JUNK_DOMAIN_PARTS)
    )


def find_addresses(page_text: str) -> list[str]:
    """Return the addresses in an unhidden page, lower-cased, in order, without repeats or junk."""
    found = [match.lower().strip(".-") for match in EMAIL.findall(page_text)]
    return [address for address in dict.fromkeys(found) if not is_junk(address)]


def context_around(address: str, text: str) -> str:
    """About 80 characters of the page's visible text around the address."""
    position = text.lower().find(address)
    if position < 0:
        return "(only in the page markup)"
    return text[max(0, position - 40) : position + len(address) + 40]


# ======================================================================================
#                                       CRAWL
# ======================================================================================
def bare_host(url: str) -> str:
    return urllib.parse.urlsplit(url).netloc.lower().removeprefix("www.")


def normalised(url: str) -> str:
    return urllib.parse.urldefrag(url)[0].rstrip("/")


def plain_words(text: str) -> str:
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()


def contact_links(page: str, page_url: str, site: str) -> list[str]:
    """Same-site links whose address or text names a contact, team, careers or legal page."""
    links = []
    for href, label in LINK.findall(page):
        url = normalised(urllib.parse.urljoin(page_url, html.unescape(href.strip())))
        parts = urllib.parse.urlsplit(url)
        host = bare_host(url)
        if parts.scheme not in ("http", "https") or not (host == site or host.endswith("." + site)):
            continue
        if parts.path.lower().endswith(SKIPPED_LINK_ENDINGS):
            continue
        words = plain_words(parts.path + " " + TAG.sub(" ", label))
        if any(word in words for word in PAGE_WORDS):
            links.append(url)
    return links


def crawl_site(company: str, home_url: str) -> dict:
    final_home, status, page = fetch(home_url)
    pages = [{"url": final_home, "status": status}]
    seen = {normalised(home_url), normalised(final_home)}
    site = bare_host(final_home)
    root = f"{urllib.parse.urlsplit(final_home).scheme}://{urllib.parse.urlsplit(final_home).netloc}"

    # Linked pages first: they exist. The usual paths only fill the remaining budget.
    found_links: list[str] = []
    usual = [normalised(root + path) for path in USUAL_PATHS]
    addresses: dict[tuple[str, str], str] = {}
    while True:
        unhidden = unhide(page)
        text = " ".join(TAG.sub(" ", unhidden).split())
        for address in find_addresses(unhidden):
            addresses.setdefault((address, pages[-1]["url"]), context_around(address, text))
        found_links += contact_links(page, pages[-1]["url"], site)

        queue = [url for url in found_links + usual if url not in seen]
        if not queue or len(pages) >= MAX_PAGES:
            break
        seen.add(queue[0])
        final_url, status, page = fetch(queue[0])
        if normalised(final_url) in seen and normalised(final_url) != queue[0]:
            page = ""  # a redirect back to a page already read
        seen.add(normalised(final_url))
        pages.append({"url": final_url, "status": status})

    print(f"{company}: {len(pages)} pages, {len({a for a, _ in addresses})} addresses", flush=True)
    return {
        "site": home_url,
        "addresses": [
            {"email": address, "page": page_url, "context": context}
            for (address, page_url), context in addresses.items()
        ],
        "pages": pages,
    }


def crawl(input_path: str, output_path: str) -> None:
    rows = []
    for line in Path(input_path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            company, url = line.split("\t")
            rows.append((company.strip(), url.strip()))

    with ThreadPoolExecutor(max_workers=MAX_HOSTS_AT_ONCE) as pool:
        results = pool.map(lambda row: crawl_site(*row), rows)
        output = {company: result for (company, _), result in zip(rows, results, strict=True)}
    Path(output_path).write_text(json.dumps(output, indent=1, ensure_ascii=False), encoding="utf-8")


def check(address: str, url: str) -> bool:
    _, status, page = fetch(url)
    found = address.lower() in find_addresses(unhide(page))
    print(f"{'found' if found else 'not found'} ({status}): {address} at {url}")
    return found


if __name__ == "__main__":
    match sys.argv[1:]:
        case ["crawl", input_path, output_path]:
            crawl(input_path, output_path)
        case ["check", address, url]:
            sys.exit(0 if check(address, url) else 1)
        case _:
            sys.exit(__doc__)
