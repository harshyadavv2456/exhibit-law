#!/usr/bin/env python3
"""Discover new PDFs on official Indian financial-regulator listing pages.

Bounded, polite, idempotent discovery only. Downloads are handled by the existing
strict-TLS, PDF-validating scripts/ingest_official_pdfs.py pipeline.
"""
from __future__ import annotations

import hashlib
import json
import re
import ssl
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag
from urllib.request import Request, urlopen

import certifi

try:
    from .queue_io import write_queue_json
except ImportError:
    from queue_io import write_queue_json

ROOT = Path(__file__).resolve().parents[1]
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
TIMEOUT = 20
MAX_HTML_BYTES = 8 * 1024 * 1024
MAX_DETAIL_PAGES_PER_SOURCE = 8
MAX_NEW_PER_RUN = 60
MAX_PDF_LINKS_PER_DETAIL_PAGE = 40

SOURCES = [
    {
        "name": "Reserve Bank of India",
        "domain": "rbi.org.in",
        "category": "banking",
        "seeds": [
            "https://www.rbi.org.in/Scripts/NotificationUser.aspx",
            "https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx",
        ],
    },
    {
        "name": "Securities and Exchange Board of India",
        "domain": "sebi.gov.in",
        "category": "securities",
        "seeds": [
            "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=1&ssid=7",
            "https://www.sebi.gov.in/sebiweb/home/HomeAction.do?doListing=yes&sid=1&ssid=3",
        ],
    },
    {
        "name": "Insurance Regulatory and Development Authority of India",
        "domain": "irdai.gov.in",
        "category": "insurance",
        "seeds": ["https://irdai.gov.in/circulars", "https://irdai.gov.in/orders1"],
    },
    {
        "name": "Pension Fund Regulatory and Development Authority",
        "domain": "pfrda.gov.in",
        "category": "pension",
        "seeds": ["https://www.pfrda.org.in/en/web/pfrda/regulatory-framework/circulars/active-circulars"],
    },
    {
        "name": "Insolvency and Bankruptcy Board of India",
        "domain": "ibbi.gov.in",
        "category": "insolvency",
        "seeds": ["https://ibbi.gov.in/search/index/circulars"],
    },
    {
        "name": "International Financial Services Centres Authority",
        "domain": "ifsca.gov.in",
        "category": "ifsca",
        "seeds": ["https://www.ifsca.gov.in/"],
    },
    {
        "name": "Ministry of Corporate Affairs",
        "domain": "mca.gov.in",
        "category": "company-law",
        "seeds": ["https://mca.gov.in/content/mca/global/en/home.html"],
    },
    {
        "name": "GST Council",
        "domain": "gstcouncil.gov.in",
        "category": "gst",
        "seeds": ["https://gstcouncil.gov.in/what-s-new"],
    },
]

RELEVANT_WORDS = (
    "circular", "notification", "regulation", "master circular", "order",
    "guideline", "directions", "act", "rules", "amendment", "gazette",
    "legal", "what's new", "latest", "press release", "advisory",
    "instruction", "framework", "consultation", "insolvency", "compliance",
    "risk management", "liquidity", "credit", "bank", "payment", "exchange",
    "investment", "inter-bank", "interbank", "prudential", "financial",
    "capital", "fund", "corporate", "insurance", "pension", "securities",
    "market", "tax", "gst", "company",
)
DOCUMENT_WORDS = (
    "circular", "notification", "regulation", "master circular", "order",
    "guideline", "directions", "act", "rules", "amendment", "gazette",
    "advisory", "instruction", "framework", "compliance", "press release",
)


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self._current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "a":
            self._current = {
                "href": attrs.get("href", ""),
                "text": attrs.get("title", "") or attrs.get("aria-label", ""),
            }
        elif tag.lower() == "img" and self._current is not None:
            alt = attrs.get("alt", "")
            if alt:
                self._current["text"] = (self._current.get("text", "") + " " + alt).strip()

    def handle_data(self, data):
        if self._current is not None:
            self._current["text"] = (self._current.get("text", "") + " " + data).strip()

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._current is not None:
            self.links.append(self._current)
            self._current = None


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def safe_official_url(url: str, domain: str) -> bool:
    try:
        p = urlparse(url)
        host = (p.hostname or "").lower().rstrip(".")
        return (
            p.scheme == "https"
            and (host == domain or host.endswith("." + domain))
            and not p.username and not p.password
        )
    except ValueError:
        return False


def fetch_links(url: str, domain: str):
    request = Request(url, headers={
        "User-Agent": "Exhibit-Regulatory-Reference/1.0 (polite official-document discovery)",
        "Accept": "text/html,application/xhtml+xml;q=0.9,*/*;q=0.1",
    })
    context = ssl.create_default_context(cafile=certifi.where())
    with urlopen(request, timeout=TIMEOUT, context=context) as response:
        final_url = response.geturl()
        if not safe_official_url(final_url, domain):
            raise ValueError("redirect left official authority domain")
        data = response.read(MAX_HTML_BYTES + 1)
        if len(data) > MAX_HTML_BYTES:
            raise ValueError("HTML exceeds maximum page size")
        charset = response.headers.get_content_charset() or "utf-8"
        html = data.decode(charset, errors="replace")
    parser = LinkParser()
    parser.feed(html)
    found = []
    for item in parser.links:
        href = (item.get("href") or "").strip()
        if not href or href.startswith(("javascript:", "mailto:", "tel:", "#")):
            continue
        absolute = urldefrag(urljoin(final_url, href)).url
        if safe_official_url(absolute, domain):
            label = re.sub(r"\s+", " ", item.get("text", "")).strip()
            found.append({"url": absolute, "title": label})
    return final_url, found


def is_pdf_link(link: dict) -> bool:
    parsed = urlparse(link["url"])
    url = link["url"].lower()
    title = link.get("title", "").lower()
    path = parsed.path.lower()
    host = (parsed.hostname or "").lower()
    # RBI's official notification list exposes PDF downloads through the
    # NotificationUser.aspx?id=... route, with no .pdf suffix.
    rbi_notification_download = (
        host == "rbi.org.in" or host.endswith(".rbi.org.in")
    ) and path.endswith("/notificationuser.aspx") and "id=" in parsed.query.lower()
    return (
        path.endswith(".pdf")
        or ".pdf/" in path
        or "pdf" in title
        or ("/documents/" in path and any(w in title for w in DOCUMENT_WORDS))
        or rbi_notification_download
    )


def relevant_detail(link: dict) -> bool:
    url = link["url"].lower()
    title = link.get("title", "").lower()
    if url.lower().endswith((".jpg", ".jpeg", ".png", ".zip", ".xlsx", ".docx")):
        return False
    return any(word in title or word in url for word in RELEVANT_WORDS)


def pub_date(title: str) -> str:
    for pattern, fmt in (
        (r"\b(\d{4})-(\d{2})-(\d{2})\b", "%Y-%m-%d"),
        (r"\b(\d{1,2})[./-](\d{1,2})[./-](\d{4})\b", "%d-%m-%Y"),
    ):
        m = re.search(pattern, title)
        if not m:
            continue
        try:
            if fmt == "%Y-%m-%d":
                raw = m.group(0)
            else:
                raw = m.group(1).zfill(2) + "-" + m.group(2).zfill(2) + "-" + m.group(3)
            return datetime.strptime(raw, fmt).date().isoformat()
        except ValueError:
            pass
    return ""


def document_type(title: str) -> str:
    low = title.lower()
    for word in ("master circular", "circular", "notification", "regulation", "guideline",
                 "directions", "order", "amendment", "act", "rules", "advisory", "press release"):
        if word in low:
            return word
    return "official regulatory document"


def normal_url(item: dict) -> str:
    return str(item.get("pdf_url") or item.get("direct_document_url") or "").strip()


def main() -> int:
    queue = read_json(QUEUE_PATH, {"schema_version": 1, "documents": []})
    manifest = read_json(MANIFEST_PATH, {"documents": []})
    if not isinstance(queue, dict) or not isinstance(queue.get("documents"), list):
        raise SystemExit("Invalid download queue; refusing to rewrite it.")
    if not isinstance(manifest, dict) or not isinstance(manifest.get("documents"), list):
        raise SystemExit("Invalid download manifest; refusing to rewrite it.")

    queued_urls = {normal_url(x) for x in queue["documents"] if isinstance(x, dict)}
    queued_ids = {str(x.get("document_id") or "") for x in queue["documents"] if isinstance(x, dict)}
    archived_urls = set()
    for record in manifest["documents"]:
        if not isinstance(record, dict) or record.get("status") != "downloaded":
            continue
        for key in ("url", "final_url"):
            if record.get(key):
                archived_urls.add(str(record[key]))
        archived_urls.update(str(x) for x in record.get("source_urls", []) if x)

    candidates = []
    pages_ok = 0
    pages_failed = 0
    per_source = []
    global_visited = set()

    for source in SOURCES:
        source_errors = 0
        detail_urls = []
        source_pages = 0
        print("SOURCE-START {} seeds={}".format(source["name"], len(source["seeds"])), flush=True)

        for seed in source["seeds"]:
            if seed in global_visited:
                continue
            global_visited.add(seed)
            try:
                final_url, links = fetch_links(seed, source["domain"])
                source_pages += 1
                pages_ok += 1
                print("SCAN {} seed={} links={}".format(source["name"], seed, len(links)), flush=True)
            except Exception as exc:
                pages_failed += 1
                source_errors += 1
                print("SCAN-ERROR {} seed={} error={}: {}".format(source["name"], seed, type(exc).__name__, str(exc)[:180]), flush=True)
                continue

            for link in links:
                if is_pdf_link(link):
                    candidates.append((source, seed, link))
                elif relevant_detail(link) and link["url"] not in global_visited and link["url"] not in detail_urls:
                    detail_urls.append(link["url"])

        for detail_url in detail_urls[:MAX_DETAIL_PAGES_PER_SOURCE]:
            if detail_url in global_visited:
                continue
            global_visited.add(detail_url)
            try:
                _, links = fetch_links(detail_url, source["domain"])
                source_pages += 1
                pages_ok += 1
                for link in links:
                    if is_pdf_link(link):
                        candidates.append((source, detail_url, link))
            except Exception as exc:
                pages_failed += 1
                source_errors += 1
                print("DETAIL-ERROR {} url={} error={}: {}".format(source["name"], detail_url, type(exc).__name__, str(exc)[:160]), flush=True)
            time.sleep(0.3)

        per_source.append({
            "source": source["name"],
            "pages_ok": source_pages,
            "errors": source_errors,
        })
        print("SOURCE-END {} pages_ok={} errors={} pdf_candidates_so_far={}".format(source["name"], source_pages, source_errors, len(candidates)), flush=True)

    new_entries = []
    seen_urls = set()
    for source, page_url, link in candidates:
        url = link["url"]
        if url in seen_urls or url in queued_urls or url in archived_urls:
            continue
        seen_urls.add(url)
        title = link.get("title", "").strip()
        if not title:
            title = Path(urlparse(url).path).name or "Official regulatory PDF"
        # Do not allow query-only pseudo-URLs or credentials through to the downloader.
        if not safe_official_url(url, source["domain"]):
            continue
        digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
        doc_id = "regulator-" + re.sub(r"[^a-z0-9]+", "-", source["name"].lower()).strip("-")[:35] + "-" + digest
        if doc_id in queued_ids:
            continue
        entry = {
            "document_id": doc_id,
            "title": title[:500],
            "publisher": source["name"] + ", Government of India",
            "document_type": document_type(title),
            "category": source["category"],
            "publication_date": pub_date(title),
            "effective_date": "",
            "pdf_url": url,
            "source_page_url": page_url,
            "primary_source_verified": True,
            "collection_permission": "public_official_document",
            "identity_terms": [title[:200]],
            "legal_status_note": "Discovered on an official regulator website. Publication date, instrument identity, amendment status and legal effect must be verified from the downloaded document.",
            "is_historical_reference": False,
        }
        new_entries.append(entry)
        queued_ids.add(doc_id)
        if len(new_entries) >= MAX_NEW_PER_RUN:
            break

    if new_entries:
        # New material goes ahead of the historical backfill so fresh updates do not
        # wait behind old URLs that may be unavailable or temporarily rate-limited.
        queue["documents"] = new_entries + queue["documents"]
        queue["updated_at_utc"] = now_utc()
        queue["discovery_note"] = "Newest official regulator candidates are prioritised; failed items remain queued for safe retry."
        write_queue_json(QUEUE_PATH, queue)

    print(
        f"REGULATOR-DISCOVERY pages_ok={pages_ok} pages_failed={pages_failed} "
        f"pdf_candidates={len(candidates)} newly_queued={len(new_entries)} "
        f"queue_total={len(queue['documents'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
