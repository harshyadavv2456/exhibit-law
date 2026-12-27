# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/web.py); edit it there, not here.
"""Polite, read-only web access for the Scholar agent: robots.txt is obeyed per site, requests are rate-limited,
only HTML is read, responses are size-capped, and fetched text is treated purely as data."""
from __future__ import annotations

import gzip
import re
import ssl
from pathlib import Path
import time
import urllib.error
import urllib.request
import urllib.robotparser
from html.parser import HTMLParser
from urllib.parse import urlparse

try:
    import certifi
except ImportError:  # the launchd venv has it; plain system Python may not
    certifi = None

UA = "ExhibitScholar/1.0 (research aid for a chartered accountant; polite, robots.txt-respecting)"
MIN_GAP = 4.0
MAX_BYTES = 2_000_000
_ctx = ssl.create_default_context(cafile=certifi.where() if certifi else None)
# egazette.gov.in sends only its leaf certificate: the public Let's Encrypt intermediates are added as chain-building material (the same file and
# rule as exhibit-law scripts/ingest_official_pdfs.py). Partial-chain trust stays off, so every chain must still end at a certifi root; hostnames are checked.
_INTERMEDIATES = Path(__file__).resolve().parents[1] / "config" / "ca" / "egazette-intermediates.pem"
if _INTERMEDIATES.exists():
    _ctx.load_verify_locations(cafile=str(_INTERMEDIATES))
if hasattr(ssl, "VERIFY_X509_PARTIAL_CHAIN"):
    _ctx.verify_flags &= ~ssl.VERIFY_X509_PARTIAL_CHAIN
_robots: dict = {}
_last: dict = {}


def allowed(url: str) -> bool:
    host = urlparse(url).netloc
    if host not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(f"https://{host}/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15, context=_ctx) as r:
                rp.parse(r.read().decode("utf-8", "replace").splitlines())
        except urllib.error.HTTPError as e:
            # RFC 9309 s.2.3.1.3: a robots.txt that is "unavailable" (4xx) places no restriction. Only the plain "no such file" answers are taken
            # that way (404/410, and an object store's AccessDenied/NoSuchKey XML for a missing object); any other refusal stays conservative.
            body = b""
            try:
                body = e.read(400)
            except Exception:
                pass
            if e.code in (404, 410) or (e.code == 403 and re.search(rb"<Code>(?:AccessDenied|NoSuchKey)</Code>", body)):
                rp.parse([])
            else:
                rp = None
        except Exception:
            rp = None  # unreachable robots.txt: be conservative and do not crawl
        _robots[host] = rp
    rp = _robots[host]
    return bool(rp and rp.can_fetch(UA, url))


def fetch(url: str, accept: str = "text/html", gap: float | None = None) -> tuple:
    """(status, text). Returns (0, reason) when refused or failed; never raises. gap: seconds since the last read of the same site
    for this one call (a live search while a CA waits); other calls keep MIN_GAP."""
    if not url.startswith("https://"):
        return 0, "only https is fetched"
    if not allowed(url):
        return 0, "disallowed by robots.txt"
    host = urlparse(url).netloc
    wait = (MIN_GAP if gap is None else gap) - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.time()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept, "Accept-Encoding": "gzip"})
        with urllib.request.urlopen(req, timeout=25, context=_ctx) as r:
            ctype = r.headers.get("Content-Type", "")
            if not any(t in ctype for t in ("html", "xml", "text")):
                return r.status, "non-text content skipped"
            data = r.read(MAX_BYTES)
            if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
                data = gzip.decompress(data)
            return r.status, data.decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, f"HTTP {e.code}"
    except Exception as e:
        return 0, f"{type(e).__name__}: {e}"


class _Text(HTMLParser):
    SKIP = {"script", "style", "nav", "footer", "header", "aside", "form", "noscript", "svg", "iframe"}

    def __init__(self):
        super().__init__()
        self.parts, self.skip, self.title, self._in_title = [], 0, "", False

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        if tag == "title":
            self._in_title = True
        if tag in ("p", "br", "li", "h1", "h2", "h3", "h4", "tr", "div"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif not self.skip and data.strip():
            self.parts.append(data)


def extract(html: str) -> tuple:
    """(title, readable text)."""
    p = _Text()
    try:
        p.feed(html)
    except Exception:
        pass
    text = re.sub(r"[ \t]+", " ", "".join(p.parts))
    text = re.sub(r"\n\s*\n+", "\n", text).strip()
    return re.sub(r"\s+", " ", p.title).strip(), text


def sitemap_urls(sitemap_url: str, limit: int = 20000, depth: int = 0) -> list:
    status, body = fetch(sitemap_url, accept="application/xml,text/xml")
    if status != 200:
        return []
    locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)
    if "<sitemapindex" in body and depth < 2:
        out = []
        for u in locs[:12]:
            out += sitemap_urls(u, limit, depth + 1)
            if len(out) >= limit:
                break
        return out[:limit]
    return locs[:limit]
