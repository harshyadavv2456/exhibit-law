#!/usr/bin/env python3
"""Discover direct PDF links from official CBIC and Income Tax Department portals.

This is a bounded, idempotent index crawler. It only queues direct HTTPS PDF
URLs hosted by configured official government domains; it never downloads or
archives PDFs itself. The existing GitHub Actions ingestion job remains the
only media archival path, including PDF signature/identity, SHA-256, and LFS.
"""
from __future__ import annotations

import hashlib
import json
import re
import ssl
import sys
from datetime import datetime, timedelta, timezone
from html import unescape
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlparse, urldefrag, quote, urlunparse
from urllib.request import Request, urlopen

import certifi

try:
    from .queue_io import has_stale_unique_candidate_alias, write_queue_json
except ImportError:
    from queue_io import has_stale_unique_candidate_alias, write_queue_json

try:
    from .ingest_official_pdfs import (
        RETRY_COOLDOWN_HOURS,
        active_source_cooldowns,
        cooldown_hours_for_error,
        collection_permission_block_reason,
        matching_manifest_record,
        official_https_url,
        parse_utc,
        source_host_key,
    )
except ImportError:
    from ingest_official_pdfs import (
        RETRY_COOLDOWN_HOURS,
        active_source_cooldowns,
        cooldown_hours_for_error,
        collection_permission_block_reason,
        matching_manifest_record,
        official_https_url,
        parse_utc,
        source_host_key,
    )

ROOT = Path(__file__).resolve().parents[1]
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
TIMEOUT = 18
MAX_HTML_BYTES = 6 * 1024 * 1024
MAX_PAGES_PER_RUN = 60
MAX_NEW_QUEUE_ITEMS = 40
MAX_BACKLOG_BEFORE_PAUSING_DISCOVERY = 200
ALLOWED_HOSTS = {
    "cbic-gst.gov.in",
    "taxinformation.cbic.gov.in",
    "courier.cbic.gov.in",
    "jawaharcustoms.gov.in",
    "www.jawaharcustoms.gov.in",
    "incometax.gov.in",
    "www.incometax.gov.in",
    "incometaxindia.gov.in",
    "www.incometaxindia.gov.in",
    "wm.incometaxindia.gov.in",
    "wmstatic-prd.incometaxindia.gov.in",
    "indiacode.gov.in",
    "www.indiacode.gov.in",
    "indiacode.nic.in",
    "www.indiacode.nic.in",
    "upload.indiacode.nic.in",
    "gstcouncil.gov.in",
    "www.gstcouncil.gov.in",
    "dgtr.gov.in",
    "www.dgtr.gov.in",
    "setu.dgtr.gov.in",
    "www.setu.dgtr.gov.in",
    "gstat.gov.in",
    "www.gstat.gov.in",
}
ITD_FEED_HOSTS = {"wm.incometaxindia.gov.in", "wmstatic-prd.incometaxindia.gov.in"}
ITD_HOSTS = {"incometaxindia.gov.in", "www.incometaxindia.gov.in", *ITD_FEED_HOSTS}
ITD_FEED_URLS = [
    "https://wm.incometaxindia.gov.in/notification-rss-feed/-/asset_publisher/bxhj/rss",
    "https://wm.incometaxindia.gov.in/circular-rss-feed/-/asset_publisher/bxhj/rss",
    "https://wm.incometaxindia.gov.in/press-release-rss-feed/-/asset_publisher/bxhj/rss",
    "https://wm.incometaxindia.gov.in/miscellaneous-communications-rss-feed/-/asset_publisher/bxhj/rss",
]
GST_COUNCIL_HOSTS = {"gstcouncil.gov.in", "www.gstcouncil.gov.in"}
DGTR_HOSTS = {"dgtr.gov.in", "www.dgtr.gov.in", "setu.dgtr.gov.in", "www.setu.dgtr.gov.in"}
JNCH_HOSTS = {"jawaharcustoms.gov.in", "www.jawaharcustoms.gov.in"}
GSTAT_HOSTS = {"gstat.gov.in", "www.gstat.gov.in"}


def should_run_itd_headless(*, backlog_paused: bool, candidate_count: int) -> bool:
    """Keep bounded live Income Tax API discovery active during historical backfill pauses."""
    # backlog_paused suppresses historical catalogue expansion only; it must not
    # suppress this bounded current/priority discovery channel.
    return candidate_count < MAX_NEW_QUEUE_ITEMS


def itd_document_url(url: str) -> bool:
    """Liferay document-library links on the redesigned incometaxindia.gov.in.

    They look like /documents/d/guest/<slug> or /documents/<g>/<f>/<name>.pdf/<uuid>?...
    and carry no .pdf suffix; the ingest step still requires a %PDF- header.
    """
    p = urlparse(url)
    return (p.hostname or "").lower() in ITD_HOSTS and p.path.startswith("/documents/")


def itd_listing_child(url: str) -> bool:
    """Follow only pagination/sub-pages of the CBDT listing seeds, not the whole portal."""
    p = urlparse(url)
    if (p.hostname or "").lower() not in ITD_HOSTS or itd_document_url(url):
        return False
    roots = ("/circulars", "/notifications", "/dtaa", "/all-acts", "/all-rules", "/finance-acts", "/finance-bills")
    return any(p.path == r or p.path.startswith(r + "/") or p.path.startswith(r + "-") for r in roots)
LIVE_SEED_PAGES = [
    # Check current-release feeds before historical catalogues on every run.
    "https://www.incometax.gov.in/iec/foportal/latest-news",
    *ITD_FEED_URLS,
    "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/Filing-your-Return/ITR%207-Post-processing-queries-FAQs",
    "https://www.incometax.gov.in/iec/foportal/downloads/income-tax-returns",
    "https://www.incometax.gov.in/iec/foportal/downloads",
    "https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers",
    "https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%2520of%2520small%2520taxpayers-um",
    "https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um",
    "https://www.incometax.gov.in/iec/foportal/newdownloads/form1%20of%20fast%20ds",
    # Canonical India Code portal: legacy .nic.in homepage now explicitly announces migration.
    "https://indiacode.gov.in/",
    "https://naccustoms.gov.in/",
    "https://naccustoms.gov.in/annexureb_external.php",
    "https://naccustoms.gov.in/annexurec_external.php",
    "https://cbic-gst.gov.in/sitemap.html",
    "https://cbic-gst.gov.in/",
    "https://cbic-gst.gov.in/advisories-hsns.html",
    "https://courier.cbic.gov.in/advisory.jsp",
    "https://courier.cbic.gov.in/newsViewAll.jsp",
    "https://jawaharcustoms.gov.in/information.aspx?PageID=3899",
    "https://gstcouncil.gov.in/press-release",
    "https://www.gstcouncil.gov.in/what-s-new?page=0",
    "https://gstcouncil.gov.in/",
    # Recent DGTR case-detail pages resolve direct official PDFs and the dates printed on
    # those documents. SETU's Notifications table can show a later portal publication date
    # for the same file (for example, 08-Nov rows whose case-page PDFs are dated 04/05-Nov).
    # Keep the document date from the case-page/PDF identity; do not overwrite it with a
    # later SETU listing/synchronization date.
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-para-tert-octyl-phenol-ptop",
    "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-t-shaped-elevatorlift-solid-guide",
    "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-penicillin-g-and-its-salts-peoples",
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-6-amino-penicillanic-acid-6-apa",
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0",
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-medical-examination-rubber-gloves-malaysia",
    "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-untreated-fumed-silica-china-pr",
    # Current Customs trade-remedy releases; findings are recommendations unless a separate duty notification is issued.
    "https://dgtr.gov.in/en",
    "https://www.setu.dgtr.gov.in/Notifications",
    # Official GSTAT case-law discovery; no reproduction licence has been verified.
    "https://gstat.gov.in/announcements",
    "https://gstat.gov.in/Whats-new",
    "https://gstat.gov.in/explore-service",
    "https://gstat.gov.in/orders",
]
SEED_PAGES = LIVE_SEED_PAGES + [
    # Historical coverage follows the live-release sources above.
    "https://www.incometaxindia.gov.in/circulars",
    "https://www.incometaxindia.gov.in/notifications",
    "https://www.incometaxindia.gov.in/dtaa",
    "https://www.incometaxindia.gov.in/all-acts",
    "https://www.incometaxindia.gov.in/all-rules",
    "https://www.incometaxindia.gov.in/finance-acts",
    "https://www.incometaxindia.gov.in/finance-bills",
    # Legacy .nic.in search remains a historical/redirect fallback; canonical .gov.in discovery is live-first above.
    "https://www.indiacode.nic.in/indiacode/home.jsp",
    "https://www.incometaxindia.gov.in/faqs-and-guidance-notes-on-forms-as-per-income-tax-rules-2026",
    "https://cbic-gst.gov.in/hindi/central-tax-notifications.html",
    "https://cbic-gst.gov.in/hindi/central-tax-rate.html",
    "https://cbic-gst.gov.in/hindi/integrated-tax-notifications.html",
    "https://cbic-gst.gov.in/hindi/integrated-tax-rate.html",
    "https://cbic-gst.gov.in/hindi/union-territory-tax.html",
    "https://cbic-gst.gov.in/hindi/union-territory-tax-rate.html",
    "https://cbic-gst.gov.in/hindi/circulars.html",
    "https://cbic-gst.gov.in/circulars-cgst.html",
    "https://cbic-gst.gov.in/circulars-igst.html",
]
RELEVANT_LINK_WORDS = (
    "notification", "circular", "download", "income-tax-act", "income-tax-rule",
    "latest-news", "forms", "gazette", "gst", "rule", "act", "order", "corrigendum",
    "advisory", "press", "recommendation", "faq", "newsletter", "judgment", "judgement",
    "pronouncement", "court", "latest", "dgtr", "setu", "e-journal", "ejournal", "anti-dumping", "antidumping",
    "countervailing", "safeguard", "trade remedy", "final finding", "interested party", "isopropyl alcohol"
)


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def discovery_summary_changed(previous_summary: dict, current_summary: dict) -> bool:
    """Compare discovery results while ignoring the volatile check timestamp."""
    previous = previous_summary if isinstance(previous_summary, dict) else {}
    current = current_summary if isinstance(current_summary, dict) else {}
    stable = lambda value: {key: item for key, item in value.items() if key != "checked_at_utc"}
    return stable(previous) != stable(current)


def read_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def write_json(path: Path, value) -> None:
    if path.resolve() == QUEUE_PATH.resolve() and isinstance(value, dict):
        write_queue_json(path, value)
        return
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").casefold())


def canonical_url(value: str) -> str:
    """Canonicalize official URL aliases and space encoding for idempotent deduplication."""
    value = str(value or "").strip()
    try:
        parsed = urlparse(value)
        if parsed.scheme.lower() not in {"http", "https"} or not parsed.netloc:
            return value
        host = (parsed.hostname or "").lower().rstrip(".")
        known_hosts = {h[4:] if h.startswith("www.") else h for h in ALLOWED_HOSTS}
        if host.startswith("www.") and host[4:] in known_hosts:
            host = host[4:]
        netloc = host
        if parsed.port:
            netloc = f"{host}:{parsed.port}"
        # Decode only unreserved characters plus spaces/parentheses before quoting.
        # Do not decode reserved separators such as %2F, which can change path meaning.
        def normalize_escape(match):
            byte = int(match.group(1), 16)
            char = chr(byte)
            if char in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~ ()":
                return char
            return "%" + match.group(1).upper()

        path = re.sub(r"%([0-9A-Fa-f]{2})", normalize_escape, parsed.path)
        path = quote(path, safe="/%:@!$&'()*+,;=-._~")
        return urlunparse((parsed.scheme.lower(), netloc, path, parsed.params, parsed.query, ""))
    except ValueError:
        return value



# These exact three GST Council employment PDFs were reviewed from their official first
# pages and confirmed out of tax-law scope. Keep this allowlist narrow: an
# inaccessible or merely title-labelled candidate must remain pending review.
VERIFIED_NON_TAX_GST_COUNCIL_URLS = frozenset({
    canonical_url("https://gstcouncil.gov.in/sites/default/files/2025-09/document-339.pdf"),
    canonical_url("https://gstcouncil.gov.in/sites/default/files/2026-02/vacancy_circular_0.pdf"),
    canonical_url("https://gstcouncil.gov.in/sites/default/files/2025-07/vacancy_circular_1_0.pdf"),
})


def is_verified_non_tax_gstcouncil_url(url: str) -> bool:
    try:
        host = (urlparse(str(url or "")).hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return host in GST_COUNCIL_HOSTS and canonical_url(url) in VERIFIED_NON_TAX_GST_COUNCIL_URLS


# This exact DGTR career result was reviewed from the official listing title and
# is recruitment material, not a trade-remedy proceeding or tax-law instrument.
VERIFIED_NON_TAX_DGTR_URLS = frozenset({
    canonical_url("https://dgtr.gov.in/sites/default/files/2026-11/Result%20LEGAL_0001.pdf"),
})
VERIFIED_NON_TAX_DGTR_PAGE_URLS = frozenset({
    canonical_url("https://dgtr.gov.in/en/career/result-interview-held-22102026-and-23102026-engagement-independent-consultants-contract"),
})


def is_verified_non_tax_dgtr_url(url: str) -> bool:
    try:
        host = (urlparse(str(url or "")).hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return host in {"dgtr.gov.in", "www.dgtr.gov.in"} and canonical_url(url) in VERIFIED_NON_TAX_DGTR_URLS


def is_verified_non_tax_dgtr_page(url: str) -> bool:
    try:
        host = (urlparse(str(url or "")).hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return host in {"dgtr.gov.in", "www.dgtr.gov.in"} and canonical_url(url) in VERIFIED_NON_TAX_DGTR_PAGE_URLS


def remove_verified_non_tax_gstcouncil_items(items: list) -> tuple[list, list]:
    kept, removed = [], []
    for item in items:
        url = item.get("pdf_url") or item.get("direct_document_url") or "" if isinstance(item, dict) else ""
        if isinstance(item, dict) and is_verified_non_tax_gstcouncil_url(url):
            removed.append(item)
        else:
            kept.append(item)
    return kept, removed


def remove_verified_non_tax_dgtr_items(items: list) -> tuple[list, list]:
    kept, removed = [], []
    for item in items:
        if not isinstance(item, dict):
            kept.append(item)
            continue
        url = item.get("pdf_url") or item.get("direct_document_url") or ""
        page = item.get("source_page_url") or ""
        if is_verified_non_tax_dgtr_url(url) or is_verified_non_tax_dgtr_page(page):
            removed.append(item)
        else:
            kept.append(item)
    return kept, removed

def safe_slug(value: str, max_len: int = 100) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value or "").casefold()).strip("-")[:max_len].strip("-") or "official-document"


def allowed_url(url: str) -> bool:
    try:
        p = urlparse(url)
        return p.scheme == "https" and (p.hostname or "").lower().rstrip(".") in ALLOWED_HOSTS and not p.username and not p.password
    except ValueError:
        return False


MANUAL_SOURCE_COOLDOWNS: dict = {}


class ManualSourceCooldownError(RuntimeError):
    """Raised when an official host is under an explicit, still-active cooldown."""


def _parse_utc(value):
    if value is None or str(value).strip().lower() in {"", "none", "null"}:
        return None
    if isinstance(value, datetime):
        parsed = value
    else:
        try:
            parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        except (TypeError, ValueError):
            return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def manual_source_cooldown_for_url(url: str, cooldowns=None, now=None):
    host = (urlparse(url).hostname or "").lower().rstrip(".")
    entries = cooldowns if isinstance(cooldowns, dict) else MANUAL_SOURCE_COOLDOWNS
    aliases = [host]
    if host.startswith("www."):
        aliases.append(host[4:])
    else:
        aliases.append("www." + host)
    current = _parse_utc(now) if now else datetime.now(timezone.utc)
    for candidate_host in aliases:
        record = entries.get(candidate_host)
        if not isinstance(record, dict):
            continue
        until = record.get("until_utc")
        if not until:
            continue
        try:
            expiry = _parse_utc(until)
        except (TypeError, ValueError):
            continue
        if expiry > current:
            return {
                "host": candidate_host,
                "until_utc": str(until),
                "reason": str(record.get("reason") or "manual source cooldown"),
            }
    return None


def derive_manual_source_cooldowns(queue: dict, manifest: dict, now: datetime | None = None) -> tuple[dict, dict]:
    """Merge downloader TLS cooldowns and repeated headless-API 403s into portal crawl cooldowns."""
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)

    existing = queue.get("manual_source_cooldowns") if isinstance(queue.get("manual_source_cooldowns"), dict) else {}
    cooldowns = {str(host).lower(): dict(value) for host, value in existing.items() if isinstance(value, dict)}
    provenance = {}

    for host, record in cooldowns.items():
        until = _parse_utc(record.get("until_utc"))
        if until and until > current:
            provenance[host] = "existing_queue_manual_cooldown"

    # The downloader stores strict-TLS and transport failures in manifest attempts.
    # Portal discovery must honor those same host cooldowns before opening listing/API pages.
    for host, record in active_source_cooldowns(manifest, current).items():
        until = record.get("until_dt")
        if until is None or until <= current:
            continue
        current_until = _parse_utc((cooldowns.get(host) or {}).get("until_utc"))
        if current_until is None or current_until < until:
            cooldowns[host] = {
                "until_utc": record.get("until_utc") or until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                "reason": str(record.get("reason") or "active downloader source cooldown"),
            }
            provenance[host] = "manifest_attempt_history"

    # The legacy Income Tax India headless API returned repeated HTTP 403s in the
    # previous sweep. Derive a 24-hour cooldown from that persisted evidence so
    # every hourly run does not repeat the same blocked search requests.
    previous = queue.get("portal_discovery_summary") if isinstance(queue.get("portal_discovery_summary"), dict) else {}
    previous_checked = _parse_utc(previous.get("checked_at_utc"))
    samples = previous.get("headless_api_failure_samples") if isinstance(previous.get("headless_api_failure_samples"), list) else []
    http_403_count = sum(
        1 for item in samples
        if isinstance(item, dict) and "HTTP Error 403" in str(item.get("error") or "")
    )
    if http_403_count >= 3 and previous_checked is not None:
        until = previous_checked + timedelta(hours=RETRY_COOLDOWN_HOURS)
        if until > current:
            host = "www.incometaxindia.gov.in"
            current_until = _parse_utc((cooldowns.get(host) or {}).get("until_utc"))
            if current_until is None or current_until < until:
                cooldowns[host] = {
                    "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                    "reason": (
                        f"previous headless document API sweep recorded {http_403_count} HTTP 403 failures; "
                        f"cool down for {RETRY_COOLDOWN_HOURS} hours"
                    ),
                }
                provenance[host] = f"previous_headless_api_http_403:{http_403_count}"

    # Remove expired/malformed records; they must not linger as apparent active holds.
    for host in list(cooldowns):
        until = _parse_utc(cooldowns[host].get("until_utc"))
        if until is None or until <= current:
            cooldowns.pop(host, None)
            provenance.pop(host, None)
    return cooldowns, provenance


def fetch_html(url: str) -> tuple[str, str]:
    cooldown = manual_source_cooldown_for_url(url)
    if cooldown:
        raise ManualSourceCooldownError(
            f"manual source cooldown active until {cooldown['until_utc']}: {cooldown['reason']}"
        )
    request = Request(url, headers={
        "User-Agent": "Exhibit-Reference-Library/1.0 (official tax-law index discovery)",
        "Accept": "application/rss+xml, application/xml;q=0.9, text/html,application/xhtml+xml;q=0.8,*/*;q=0.1",
    })
    ctx = ssl.create_default_context(cafile=certifi.where())
    with urlopen(request, timeout=TIMEOUT, context=ctx) as response:
        final_url = response.geturl()
        if not allowed_url(final_url):
            raise ValueError("redirect left the official HTTPS allowlist")
        data = response.read(MAX_HTML_BYTES + 1)
        if len(data) > MAX_HTML_BYTES:
            raise ValueError("HTML page exceeds size limit")
        charset = response.headers.get_content_charset() or "utf-8"
        return data.decode(charset, errors="replace"), final_url


def is_itd_rss_feed_url(url: str) -> bool:
    """Recognize only the official CBDT notification/circular/press RSS endpoints."""
    try:
        parsed = urlparse(str(url or ""))
    except ValueError:
        return False
    host = (parsed.hostname or "").lower().rstrip(".")
    return (
        parsed.scheme.lower() == "https"
        and host in ITD_FEED_HOSTS
        and parsed.path.rstrip("/").endswith("/rss")
    )


def parse_income_tax_rss(xml_text: str) -> list[dict]:
    """Parse official RSS 2.0/RDF/Atom metadata without treating feed text as a legal instrument."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise ValueError(f"invalid official Income Tax RSS XML: {exc}") from exc

    def local_name(tag: str) -> str:
        return str(tag or "").rsplit("}", 1)[-1].casefold()

    def clean(node) -> str:
        raw = "".join(node.itertext()) if hasattr(node, "itertext") else str(node or "")
        raw = re.sub(r"<[^>]*>", " ", raw)
        return re.sub(r"\s+", " ", unescape(raw)).strip()

    items = []
    for node in root.iter():
        if local_name(node.tag) not in {"item", "entry"}:
            continue
        values = {}
        for child in list(node):
            name = local_name(child.tag)
            if name == "link":
                href = str(child.attrib.get("href") or clean(child)).strip()
                rel = str(child.attrib.get("rel") or "alternate").casefold()
                if href and (rel == "alternate" or not values.get("link")):
                    values["link"] = href
            elif name in {"enclosure", "content"}:
                media_url = str(child.attrib.get("url") or child.attrib.get("src") or "").strip()
                if media_url:
                    values["media_url"] = media_url
            elif name in {"title", "pubdate", "published", "updated", "date", "description", "summary"}:
                values[name] = clean(child)
        title = values.get("title", "")
        link = values.get("link", "")
        media_url = values.get("media_url", "")
        if title and (link or media_url):
            items.append({
                "title": title,
                "link": link,
                "media_url": media_url,
                "publication_date_text": (
                    values.get("pubdate") or values.get("published")
                    or values.get("updated") or values.get("date") or ""
                ),
                "description": values.get("description") or values.get("summary") or "",
            })
    return items


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self.loose_links = []
        self.row = None
        self.anchor = None
        self.title_text = []
        self.in_title = False
        self.preceding_text = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag.lower() == "title":
            self.in_title = True
        if tag.lower() == "tr":
            self.row = {"parts": [], "links": []}
        if tag.lower() == "a":
            self.anchor = {"href": attrs.get("href", ""), "text": [], "context_before": self.preceding_text[-1200:]}

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data)
        if self.row is not None:
            self.row["parts"].append(data)
        if self.anchor is not None:
            self.anchor["text"].append(data)
        else:
            self.preceding_text = (self.preceding_text + " " + data)[-1200:]

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag == "title":
            self.in_title = False
        if tag == "a" and self.anchor is not None:
            link = {
                "href": self.anchor.get("href", ""),
                "text": " ".join(self.anchor.get("text", [])).strip(),
                "context_before": self.anchor.get("context_before", ""),
            }
            if self.row is not None:
                self.row["links"].append(link)
            else:
                self.loose_links.append(link)
            self.preceding_text = (self.preceding_text + " " + link["text"])[-1200:]
            self.anchor = None
        if tag == "tr" and self.row is not None:
            row_text = " ".join(self.row["parts"])
            for link in self.row["links"]:
                link["row_text"] = row_text
            self.rows.extend(self.row["links"])
            self.row = None

    def all_links(self):
        return self.rows + self.loose_links


def extract_date(text: str) -> str:
    """Parse numeric, abbreviated, full-month, and ordinal English dates safely."""
    numeric = re.search(r"\b(\d{1,2})[./-](\d{1,2})[./-](\d{4})\b", text or "", flags=re.I)
    if numeric:
        day, month, year = numeric.groups()
        try:
            return datetime.strptime(f"{int(day):02d}-{int(month):02d}-{year}", "%d-%m-%Y").date().isoformat()
        except ValueError:
            pass

    named = re.search(
        r"\b(\d{1,2})(?:st|nd|rd|th)?[\s-]+([A-Za-z]{3,9})[\s-]+(\d{4})\b",
        text or "",
        flags=re.I,
    )
    if named:
        day, month_name, year = named.groups()
        normalized = f"{int(day):02d}-{month_name.title()}-{year}"
        for fmt in ("%d-%b-%Y", "%d-%B-%Y"):
            try:
                return datetime.strptime(normalized, fmt).date().isoformat()
            except ValueError:
                continue

    match = re.search(r"\b(?:19|20)\d{2}\b", text or "")
    return match.group(0) if match else ""


def is_recent_publication(value: str) -> bool:
    """Treat explicitly dated publications from the last 30 days as live-update candidates."""
    value = str(value or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return False
    try:
        published = datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return False
    return published >= (datetime.now(timezone.utc).date() - timedelta(days=30))


def identity_terms_for(text: str, url: str) -> list[str]:
    terms = []
    # Tax instrument numbers, such as 27/2022-Central Tax or 188/20/2022-GST.
    patterns = [
        r"\b(?:public\s+notice|pn)\s*(?:no\.?\s*)?\d{1,3}\s*/\s*20\d{2}\b",
        r"\b\d{1,3}\s*/\s*\d{1,3}\s*/\s*\d{4}\s*[-–]?[A-Za-z() ]{0,24}\b",
        r"\b\d{1,3}\s*/\s*\d{4}\s*[-–]?(?:Central|Integrated|Union Territory|UT|CGST|IGST|GST)[A-Za-z() ]{0,24}\b",
        r"\b(?:G\.S\.R\.?|S\.O\.?|Notification\s+No\.?|Circular\s+No\.?)\s*[\w()./-]{3,40}",
        r"\b(?:Advisory\s*(?:No\.?)?\s*)?0*\d{1,3}\s*/\s*SYS\s*/\s*WZU\s*/\s*(?:19|20)\d{2}\b",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, text or "", flags=re.I):
            candidate = re.sub(r"\s+", " ", match.group(0)).strip(" -–.")
            if norm(candidate) and candidate not in terms:
                terms.append(candidate)
            if len(terms) >= 5:
                return terms
    # Liferay document URLs end in a UUID; the file name is the ".pdf" segment.
    segments = [seg for seg in urlparse(url).path.split("/") if seg]
    pdf_segments = [seg for seg in segments if seg.lower().endswith(".pdf")]
    basename = pdf_segments[-1] if pdf_segments else (segments[-1] if segments else "")
    file_stem = re.sub(r"\.pdf$", "", basename, flags=re.I)
    match = re.search(r"(\d{1,3})[-_ ]+(?:of[-_ ]+)?(20\d{2})", file_stem, flags=re.I)
    if match:
        candidate = f"{match.group(1)}/{match.group(2)}"
        if candidate not in terms:
            terms.append(candidate)
    return terms[:5]


def content_is_download_link(link: dict, url: str) -> bool:
    path = urlparse(url).path.casefold()
    if itd_document_url(url):
        return "hindi" not in path
    if not path.endswith(".pdf"):
        return False
    # CBIC pages expose English/Hindi pairs. Keep the English original in the
    # automated archive; the Hindi translation often has no machine-readable
    # first-page text and would otherwise clog automated verification retries.
    basename = path.rsplit("/", 1)[-1]
    anchor_text = str(link.get("text") or "")
    if (
        "hindi" in basename
        or re.search(r"(?:^|[-_])h(?:[-_.]|$)", basename)
        or "देखें" in anchor_text
    ):
        return False
    return True


def dgtr_identity_groups(context: str) -> list[list[str]]:
    """Build conservative first-page identity groups for DGTR trade-remedy PDFs."""
    groups: list[list[str]] = []
    file_no = re.search(r"\bF\.?\s*No\.?\s*[:.]?\s*(\d{1,3}/\d{1,3}/20\d{2})(?:\s*[-–]?\s*DGTR)?\b", context or "", re.I)
    case_no = re.search(r"\b(?:AD|CVD|QR)/(?:OI|SSR|MTR|AC|ABS|NSR|AA)/\d{1,4}/20\d{2}\b", context or "", re.I)
    if file_no:
        groups.append([file_no.group(1)])
    if case_no:
        groups.append([case_no.group(0)])
    product = re.search(
        r"(?:imports of|investigation concerning imports of|on imports of)\s+[“\"']?(.+?)(?:[”\"']?\s+(?:originating|exported|from|reg\.?|—|–|$))",
        context or "", re.I,
    )
    if product:
        value = re.sub(r"^[\s“\"']+|[\s”\"',.;:]+$", "", product.group(1)).strip()
        if len(norm(value)) >= 4:
            groups.append([value])
    country = re.search(
        r"\b(?:originating in or exported from|exported from|from)\s+([A-Za-z][A-Za-z .&'-]{1,45}?)(?=[,.;]|$)",
        context or "",
        re.I,
    )
    if country:
        country_name = re.sub(r"\s+", " ", country.group(1)).strip(" .,-")
        if len(norm(country_name)) >= 3:
            # DGTR index text may say "the European Union" while the signed
            # first-page PDF omits the leading article. Keep both literal
            # forms in one synonym group; do not weaken the product/case/type
            # identity groups surrounding this country check.
            country_aliases = [country_name]
            without_leading_article = re.sub(r"^the\s+", "", country_name, flags=re.I)
            if without_leading_article and without_leading_article != country_name:
                country_aliases.append(without_leading_article)
            groups.append(country_aliases)

    kind = None
    if re.search(r"\bfinal findings?\b", context or "", re.I):
        kind = ["final finding", "final findings"]
    elif re.search(r"corrigendum", context or "", re.I):
        kind = ["corrigendum"]
    elif re.search(r"extension", context or "", re.I):
        kind = ["extension"]
    elif re.search(r"interested parties|interested party", context or "", re.I):
        kind = ["interested parties", "interested party"]
    elif re.search(r"initiation notification", context or "", re.I):
        kind = ["initiation notification", "initiation"]
    elif re.search(r"updation of e-?mail id|updation of email id|email id for future communication", context or "", re.I):
        kind = ["updation of e-mail id", "updation of email id", "email id"]
    if kind:
        groups.append(kind)
    return groups


DGTR_CASE_PAGE_CONTEXT = {
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0": (
        "File No. 6/61/2026-DGTR; SETU Case ID AD/OI/062/2026; Product Pentaerythritol; Country Russian Federation"
    ),
    "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-medical-examination-rubber-gloves-malaysia": (
        "File No. 6/43/2025-DGTR; Case No. AD (OI)-38/2025; Product Medical Examination Rubber Gloves; Malaysia and Thailand"
    ),
    "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-untreated-fumed-silica-china-pr": (
        "File No. 7/09/2026-DGTR; Case No. AD (SSR)-05/2026; Untreated Fumed Silica; PDF scope China PR only; page title also lists Korea RP"
    ),
}


def contextualize_dgtr_page_title(page_url: str, page_title: str) -> str:
    """Attach verified case identifiers when a DGTR case page's HTML title omits them."""
    key = canonical_url(page_url)
    for source_url, context in DGTR_CASE_PAGE_CONTEXT.items():
        if canonical_url(source_url) == key:
            return " ".join(part for part in (str(page_title or "").strip(), context) if part)
    return str(page_title or "").strip()


def dgtr_document_match_key(item: dict) -> tuple[str, str, str, str] | None:
    """Conservative identity for matching a metadata-only DGTR item to its direct case-page PDF."""
    groups = item.get("identity_groups") if isinstance(item.get("identity_groups"), list) else []
    group_text = " ".join(
        " ".join(str(value) for value in group if value is not None)
        for group in groups if isinstance(group, (list, tuple))
    )
    terms = item.get("identity_terms") if isinstance(item.get("identity_terms"), list) else []
    blob = " ".join(
        str(value or "")
        for value in (
            item.get("document_id"), item.get("title"), item.get("document_type"),
            item.get("document_class"), item.get("source_page_url"), group_text,
            " ".join(str(value) for value in terms),
        )
    )
    case = re.search(r"\b(?:AD|CVD|QR)/(?:OI|SSR|MTR|AC|ABS|NSR|AA)/\d{1,4}/20\d{2}\b", blob, re.I)
    product = "pentaerythritol" if re.search(r"pentaerythritol", blob, re.I) else ""
    if not re.search(r"extension", blob, re.I) or not re.search(r"questionnaire", blob, re.I):
        return None
    date = str(item.get("publication_date") or "").strip()
    return ((case.group(0).upper() if case else ""), product, "questionnaire-extension", date)


def enrich_existing_dgtr_candidate(queue_items: list[dict], candidate: dict, *, allow_metadata_only: bool = True) -> dict | None:
    """Merge a resolved DGTR PDF into one unambiguous queue identity."""
    if not isinstance(candidate, dict):
        return None
    candidate_url = str(candidate.get("pdf_url") or candidate.get("direct_document_url") or "").strip()
    if (urlparse(candidate_url).hostname or "").lower() not in DGTR_HOSTS:
        return None
    candidate_key = dgtr_document_match_key(candidate)
    if not candidate_key:
        return None
    candidate_case, candidate_product, candidate_kind, candidate_date = candidate_key
    direct_matches, metadata_matches = [], []
    for item in queue_items:
        if not isinstance(item, dict):
            continue
        existing_key = dgtr_document_match_key(item)
        if not existing_key:
            continue
        existing_case, existing_product, existing_kind, existing_date = existing_key
        same_case = bool(candidate_case and existing_case and candidate_case == existing_case)
        same_product_without_conflicting_case = bool(candidate_product and existing_product and candidate_product == existing_product and not (candidate_case and existing_case))
        same_date = not (candidate_date and existing_date) or candidate_date == existing_date
        if not ((same_case or same_product_without_conflicting_case) and candidate_kind == existing_kind and same_date):
            continue
        existing_url = str(item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        if existing_url:
            if canonical_url(existing_url) == canonical_url(candidate_url):
                direct_matches.append(item)
        else:
            metadata_matches.append(item)
    if len(direct_matches) > 1 or len(metadata_matches) > 1:
        return None
    if direct_matches and metadata_matches:
        target, duplicate = metadata_matches[0], direct_matches[0]
    elif direct_matches:
        target, duplicate = direct_matches[0], None
    elif allow_metadata_only and metadata_matches:
        target, duplicate = metadata_matches[0], None
    else:
        return None

    def merge_unique_list(key: str, values: list) -> None:
        current = target.get(key) if isinstance(target.get(key), list) else []
        for value in values:
            if key == "identity_groups" and isinstance(value, list):
                marker = tuple(str(part) for part in value)
                existing_markers = [tuple(str(part) for part in group) for group in current if isinstance(group, list)]
                if marker not in existing_markers:
                    current.append(value)
            elif value is not None and value != "" and value not in current:
                current.append(value)
        target[key] = current

    source_pages = [target.get("source_page_url"), candidate.get("source_page_url")]
    if duplicate:
        source_pages.append(duplicate.get("source_page_url"))
        source_pages.extend(duplicate.get("source_page_urls") if isinstance(duplicate.get("source_page_urls"), list) else [])
    source_pages.extend(candidate.get("source_page_urls") if isinstance(candidate.get("source_page_urls"), list) else [])
    merge_unique_list("source_page_urls", source_pages)
    for source in ([duplicate] if duplicate else []) + [candidate]:
        if not isinstance(source, dict):
            continue
        merge_unique_list("identity_terms", source.get("identity_terms") if isinstance(source.get("identity_terms"), list) else [])
        merge_unique_list("identity_groups", source.get("identity_groups") if isinstance(source.get("identity_groups"), list) else [])
        for key in ("publisher","document_type","document_class","category","primary_source_verified","collection_permission",
                    "collection_permission_status","permission_granted","permission_basis","permission_evidence_url",
                    "collection_permission_evidence_url","collection_permission_note","is_historical_reference","priority",
                    "legal_status_note","case_id","file_number","document_date","document_date_precision","publication_date",
                    "publication_date_verified","official_listing_url","official_detail_url","source_resolution_status","source_resolution_note"):
            value = source.get(key)
            if value not in (None, "", [], {}):
                if key in {"primary_source_verified","collection_permission","collection_permission_status","permission_granted",
                           "permission_basis","permission_evidence_url","collection_permission_evidence_url","collection_permission_note",
                           "is_historical_reference","priority","publication_date","publication_date_verified"} or not target.get(key):
                    target[key] = value
    if candidate.get("source_page_url"):
        target["source_page_url"] = candidate["source_page_url"]
    target["pdf_url"] = candidate_url
    if candidate.get("title") and not target.get("title"):
        target["title"] = candidate["title"]
    if candidate_date and target.get("publication_date") != candidate_date:
        if target.get("publication_date"):
            target["source_listing_publication_date"] = target["publication_date"]
        target["publication_date"] = candidate_date
    if duplicate:
        alias_id = str(duplicate.get("document_id") or "").strip()
        if alias_id:
            merge_unique_list("merged_from_document_ids", [alias_id])
            merge_unique_list("metadata_alias_document_ids", [alias_id])
        queue_items.remove(duplicate)
    target["document_identity_verified"] = False
    target["media_archived"] = False
    target["actual_pdf_binary_downloaded"] = False
    target["direct_pdf_binary_verified"] = False
    target["first_page_identity_verified"] = False
    target["direct_pdf_url_reconciled_at_utc"] = now_utc()
    target["direct_pdf_url_reconciliation"] = "DGTR PDF URL merged into one stable identity; raw binary, %PDF- signature, actual bytes, SHA-256 and LFS validation remain pending."
    return target

def collection_permission_metadata_for_host(host: str) -> dict:
    """Return source-policy metadata; never store a policy URL as a written grant."""
    host = (host or "").casefold()
    if host == "courier.cbic.gov.in":
        return {"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required","permission_granted":False,"permission_basis":"written_permission_required","permission_evidence_url":"","collection_permission_evidence_url":"https://courier.cbic.gov.in/website-policy.jsp","collection_permission_note":"ECCS policy permits direct links but requires prior email permission before reproducing portal material."}
    if host in JNCH_HOSTS:
        return {"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required","permission_granted":False,"permission_basis":"written_permission_required","permission_evidence_url":"","collection_permission_evidence_url":"https://jawaharcustoms.gov.in/information.aspx?PageID=3899","collection_permission_note":"The official JNCH Public Notice catalogue displays an all-rights-reserved footer. Direct links are not treated as permission to reproduce; keep media pending written permission or a verified statutory exception."}
    if host in {"dgtr.gov.in","www.dgtr.gov.in"}:
        return {"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required","permission_granted":False,"permission_basis":"written_permission_required","permission_evidence_url":"","collection_permission_evidence_url":"https://dgtr.gov.in/en/website-policy","collection_permission_note":"DGTR Website Policy section 1 requires prior email permission before reproduction; direct links are permitted. Keep media pending until permission or an exact Official Gazette copy is verified."}
    if host in {"setu.dgtr.gov.in","www.setu.dgtr.gov.in"}:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://setu.dgtr.gov.in/Notifications","collection_permission_note":"No separate SETU reproduction policy was independently located; hold media pending terms review or written permission."}
    if host in GST_COUNCIL_HOSTS:
        return {"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required","permission_granted":False,"permission_basis":"written_permission_required","permission_evidence_url":"","collection_permission_evidence_url":"https://www.gstcouncil.gov.in/copyright-policy","collection_permission_note":"GST Council Copyright Policy requires prior email permission for reproduction; third-party material also requires rights-holder permission. Direct links are permitted."}
    if host in {"mea.gov.in","www.mea.gov.in"}:
        return {"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required","permission_granted":False,"permission_basis":"written_permission_required","permission_evidence_url":"","collection_permission_evidence_url":"https://www.mea.gov.in/copyright-policy-mea.htm","collection_permission_note":"MEA Copyright Policy prohibits partial or full reproduction without due permission; no written grant is recorded. Hold media and do not use Box copies as official archive media."}
    if host in {"incometax.gov.in","www.incometax.gov.in"}:
        url="https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies"
        return {"collection_permission":"public_reproduction_licence_subject_to_third_party_exclusion","collection_permission_status":"public_reproduction_licence","permission_granted":True,"permission_basis":"public_reproduction_licence","permission_evidence_url":url,"collection_permission_evidence_url":url,"third_party_copyright":False,"collection_permission_note":"Income Tax e-Filing Copyright Policy permits reproduction free of charge if accurate and source-acknowledged; third-party material is excluded. Candidate is identified as Department/CBDT material."}
    if host in ITD_HOSTS:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://www.incometaxindia.gov.in/","collection_permission_note":"All-rights-reserved notice is visible; the official Tax Feeds page exposes these RSS endpoints for discovery, but no reproduction licence was identified for this host. Keep media pending or use an exact separately licensed Official Gazette/e-Filing copy."}
    if host in {"cbic-gst.gov.in","taxinformation.cbic.gov.in","www.cbic.gov.in"}:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://cbic-gst.gov.in/","collection_permission_note":"Direct linking is permitted by CBIC-GST terms, but no reproduction licence was identified; hold direct-host media pending a verified Official Gazette copy or written permission."}
    if host in {"indiacode.gov.in","www.indiacode.gov.in","indiacode.nic.in","www.indiacode.nic.in","upload.indiacode.nic.in"}:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://indiacode.gov.in/","collection_permission_note":"India Code's new official portal is live alongside legacy .nic.in and upload endpoints; no reproduction licence has been verified across these portals. Keep media pending terms review; standalone Acts require separate section 52(1)(q)(ii) review."}
    if host in {"naccustoms.gov.in","www.naccustoms.gov.in"}:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://www.naccustoms.gov.in/website_policy.php","collection_permission_note":"NAC policy permits direct linking without prior permission but says reproduction is subject to appropriate permission wherever required. No blanket reproduction licence is recorded; hold media pending item-level permission or a verified statutory exception."}
    if host in GSTAT_HOSTS:
        return {"collection_permission":"terms_review_pending","collection_permission_status":"terms_review_pending","permission_granted":False,"permission_basis":"terms_review_pending","permission_evidence_url":"","collection_permission_evidence_url":"https://gstat.gov.in/announcements","collection_permission_note":"Official GSTAT announcements, E-Journal navigation and Orders search are discovery sources only. No host-specific reproduction licence or written grant has been verified; keep media pending terms review and do not archive secondary case copies."}
    return {"collection_permission":"public_official_document","collection_permission_status":"public_official_document","permission_granted":None,"permission_basis":"not_required_or_not_yet_reviewed","permission_evidence_url":"","collection_permission_evidence_url":"","collection_permission_note":"Official source candidate; strict TLS, PDF signature, first-page identity, byte count, SHA-256 and LFS validation remain mandatory."}


def collect_candidate(link: dict, page_url: str, page_title: str) -> dict | None:
    href = str(link.get("href") or "").strip()
    if not href or href.startswith(("javascript:", "mailto:", "#")):
        return None
    url, _ = urldefrag(urljoin(page_url, href))
    if not allowed_url(url) or not content_is_download_link(link, url):
        return None
    page_parts = urlparse(page_url)
    page_host = (page_parts.hostname or "").lower()
    if (
        page_host in DGTR_HOSTS
        and page_parts.path.rstrip("/").casefold() in {"/public-hearings", "/en/public-hearings"}
    ):
        # The DGTR Public Hearing index is an event listing, not a publication
        # catalogue. Its displayed date field can be newer than the linked PDF:
        # On the 7-Nov-2026 check, the index displayed 11/05/2026 beside
        # PDFs dated 27-Feb, 4-Mar and 7-Apr 2025; the row value is not the
        # linked document's publication date or scheduled hearing date.
        # Do not turn that event/index date into a false recent publication
        # date or automatically queue routine hearing notices from this page.
        # Current DGTR releases remain discoverable through the homepage,
        # case pages and SETU Notifications catalogue.
        return None
    # Exclude only exact, officially reviewed out-of-scope recruitment records.
    # Never infer an exclusion from an unverified title or inaccessible binary.
    if (
        is_verified_non_tax_gstcouncil_url(url)
        or is_verified_non_tax_dgtr_url(url)
        or is_verified_non_tax_dgtr_page(page_url)
    ):
        return None
    row_text = re.sub(r"\s+", " ", str(link.get("row_text") or "")).strip()
    anchor_text = re.sub(r"\s+", " ", str(link.get("text") or "")).strip()
    _path = urlparse(url).path
    _pdf_seg = [seg for seg in _path.split("/") if seg.lower().endswith(".pdf")]
    basename = _pdf_seg[-1] if _pdf_seg else _path.rstrip("/").rsplit("/", 1)[-1]
    host = (urlparse(url).hostname or "").lower()
    if host in DGTR_HOSTS:
        before = re.sub(r"\s+", " ", str(link.get("context_before") or "")).strip()
        date_marks = list(re.finditer(
            r"\b(?:\d{1,2}[./-]\d{1,2}[./-]\d{4}|\d{1,2}(?:st|nd|rd|th)?[ -][A-Za-z]{3,9}[ -]\d{4})\b",
            before,
            re.I,
        ))
        if date_marks:
            before = before[date_marks[-1].start():]
        # DGTR tables often label the PDF link only "Download". Include the
        # official case-page title so product, country, and document kind remain
        # available for first-page identity checks.
        context = " ".join(
            part for part in (row_text, before, page_title, anchor_text, basename) if part
        ).strip()
    else:
        context = row_text or anchor_text or page_title or basename
    if not context or context.lower() in {"view", "download", "pdf"}:
        context = basename
    # Prefer the text before a generic View/Download cell if table structure gives
    # a useful notification or circular identifier.
    identity_terms = identity_terms_for(context + " " + basename, url)
    publication_date = extract_date(context)
    parsed_year = re.search(r"(?:19|20)\d{2}", publication_date or "")
    doc_year = parsed_year.group(0) if parsed_year else ""
    blob = f"{context} {url}".casefold()
    if host in {"cbic-gst.gov.in", "taxinformation.cbic.gov.in"}:
        publisher = "Central Board of Indirect Taxes and Customs, Government of India"
        category = "gst"
        if "corrigendum" in blob:
            document_type, doc_class = "CBIC corrigendum", "corrigendum"
        elif "notification" in blob:
            document_type, doc_class = "CBIC tax notification", "notification"
        elif "circular" in blob:
            document_type, doc_class = "CBIC circular", "circular"
        elif re.search(r"\bform\b|certificate_chartered_engineer|hsns_ce[-_ ]?01", blob):
            document_type, doc_class = "CBIC prescribed form", "form"
        elif re.search(r"\badvisory\b", blob):
            document_type, doc_class = "CBIC official procedural advisory", "official-guidance"
        else:
            document_type, doc_class = "CBIC official order/guidance", "official-guidance"
    elif host == "courier.cbic.gov.in":
        publisher = "Office of the Additional Director General (Systems), West Zonal Unit, CBIC, Government of India"
        category = "customs"
        if "corrigendum" in blob:
            document_type, doc_class = "CBIC Customs corrigendum", "corrigendum"
        elif "notification" in blob:
            document_type, doc_class = "CBIC Customs notification", "notification"
        else:
            document_type, doc_class = "CBIC Customs operational advisory/public notice", "advisory"
    elif host in JNCH_HOSTS:
        publisher = "Office of the Commissioner of Customs NS-II, Jawaharlal Nehru Custom House, Nhava Sheva, CBIC, Government of India"
        category = "customs"
        document_type, doc_class = "CBIC Customs public notice (administrative guidance)", "official-guidance"
    elif host in GST_COUNCIL_HOSTS:
        publisher = "Goods and Services Tax Council, Government of India"
        category = "gst-council"
        if re.search(r"faq|frequently asked questions", blob):
            document_type, doc_class = "GST Council FAQ (nonbinding explanatory guidance)", "nonbinding-guidance"
        elif re.search(r"press[- _]?release|recommendation", blob):
            document_type, doc_class = "GST Council recommendations/press release (nonbinding until implemented by law)", "nonbinding-guidance"
        else:
            document_type, doc_class = "GST Council document (scope and legal status pending first-page review)", "scope-review"
    elif host in DGTR_HOSTS:
        publisher = "Directorate General of Trade Remedies, Ministry of Commerce & Industry, Government of India"
        category = "customs"
        if re.search(r"\bfinal findings?\b", blob):
            document_type, doc_class = "DGTR final finding/recommendation (not itself a duty-imposition notification)", "trade-remedy-finding"
        elif re.search(r"corrigendum", blob):
            document_type, doc_class = "DGTR corrigendum", "corrigendum"
        elif re.search(r"extension", blob):
            document_type, doc_class = "DGTR procedural extension notice (not a duty-imposition notification)", "trade-remedy-procedural-notice"
        elif re.search(r"interested parties|interested party", blob):
            document_type, doc_class = "DGTR interested-party list (procedural; not a duty-imposition notification)", "trade-remedy-interested-party-list"
        elif re.search(r"notification", blob):
            document_type, doc_class = "DGTR investigation notification; verify legal effect from the PDF and any separate Gazette instrument", "trade-remedy-notification-candidate"
        elif re.search(r"updation of e-?mail id|updation of email id|email id for future communication", blob):
            document_type, doc_class = "DGTR procedural notice updating case contact details; not a duty-imposition notification", "trade-remedy-procedural-notice"
        else:
            document_type, doc_class = "DGTR official trade-remedy proceeding document", "trade-remedy-procedural"
    else:
        publisher = "Income Tax Department / CBDT, Government of India"
        category = "income-tax"
        if host in ITD_HOSTS or host in {"incometax.gov.in", "www.incometax.gov.in"}:
            document_type, doc_class = itd_classify(context, url)
        else:
            document_type, doc_class = "Income-tax official document", "guidance"
    path_stub = safe_slug(basename[:-4] if basename.lower().endswith(".pdf") else basename, 75)
    prefix = "jnch" if host in JNCH_HOSTS else "dgtr" if host in DGTR_HOSTS else "cbic" if category in {"gst", "customs"} else "gstcouncil" if category == "gst-council" else "incometax"
    doc_id = f"{prefix}-{path_stub}-{hashlib.sha256(url.encode()).hexdigest()[:8]}"
    if host in JNCH_HOSTS:
        legal_note = "Official JNCH Customs public notice and administrative guidance. It is not an Act, Rule, statutory notification or duty-imposition instrument. Preserve its public-notice number and publication date; media reproduction remains blocked pending written permission or a verified statutory exception."
    elif host in DGTR_HOSTS and doc_class == "trade-remedy-finding":
        legal_note = "DGTR final findings/recommendations are not themselves binding Customs duty notifications. Verify any separate Department of Revenue/Gazette instrument before treating a duty as imposed."
    elif host in DGTR_HOSTS and doc_class in {"trade-remedy-procedural-notice", "trade-remedy-interested-party-list", "trade-remedy-procedural"}:
        legal_note = "Official DGTR procedural document for a trade-remedy investigation. It does not itself impose duty; preserve any deadline and verify identity from the PDF first page."
    elif host in DGTR_HOSTS:
        legal_note = "Official DGTR trade-remedy notification candidate. Verify the instrument's exact legal effect and any separate Gazette duty notification from the PDF; do not classify from the listing title alone."
    elif category == "gst-council" and doc_class == "nonbinding-guidance":
        legal_note = "Official GST Council FAQ or recommendations material. FAQs and recommendations are explanatory and nonbinding; they do not themselves amend an Act or Rule. Verify implementation through the relevant competent legal instrument."
    elif category == "gst-council":
        legal_note = "Official GST Council document; scope and legal status remain unresolved because the first-page identity has not been verified. Keep as scope-review metadata and do not infer tax relevance or nonbinding status from a listing title."
    elif category == "customs" and doc_class == "advisory":
        legal_note = "Official CBIC Customs operational advisory/public notice. Treat as operational guidance unless the document itself establishes a different legal status; verify identity and dates from the PDF."
    elif category == "gst" and doc_class == "form":
        legal_note = "Official CBIC prescribed form associated with the HSNS Cess Rules. Preserve its rule reference and version; it is a form, not a separate statutory notification."
    elif category == "gst" and doc_class == "official-guidance" and "advisory" in blob:
        legal_note = "Official CBIC procedural advisory. Treat as guidance, not an Act, Rule or notification; verify its date and operational effect from the PDF."
    else:
        legal_note = "Direct PDF link found in an official government catalogue. Confirm instrument identity, legal status and dates from the PDF; catalogue metadata alone is not a legal conclusion."
    return {
        "document_id": doc_id,
        "title": context[:500],
        "publisher": publisher,
        "document_type": document_type,
        "document_class": doc_class,
        "category": category,
        "publication_date": publication_date or doc_year,
        "effective_date": "",
        "pdf_url": url,
        "source_page_url": page_url,
        "primary_source_verified": True,
        **collection_permission_metadata_for_host(host),
        "identity_terms": identity_terms,
        "identity_groups": dgtr_identity_groups(context) if host in DGTR_HOSTS else [],
        "is_historical_reference": not is_recent_publication(publication_date),
        "priority": "recent-official-release" if is_recent_publication(publication_date) else "historical-backfill",
        "legal_status_note": legal_note,
    }



def official_income_tax_priority_candidates() -> list[dict]:
    """Return exact official Income Tax Department PDF URLs discovered and text-identity checked.

    These are metadata candidates only. The legacy host's all-rights-reserved terms
    remain unresolved, so no raw media is downloaded or archived until permission
    or a separately verified lawful reproduction basis is recorded.
    """
    specs = [
        {
            "document_id": "egazette-live-cgdle16112026277953-candidate",
            "title": "CBDT Notification No. 142/2026 (S.O. 6239(E)) — Joint Plant Committee specified-income exemption under the Income-tax Act, 1961",
            "document_type": "CBDT notification",
            "document_class": "notification",
            "publication_date": "",
            "document_date": "2026-11-16",
            "publication_date_verified": False,
            "pdf_url": "https://www.incometaxindia.gov.in/documents/d/guest/notification-no-142-2026-pdf",
            "official_gazette_pdf_url": "",
            "official_gazette_id": "CG-DL-E-16112026-277953",
            "official_gazette_id_source_note": "Existing Gazette metadata candidate ID retained; direct eGazette PDF endpoint timed out in this check and is not treated as a verified media URL.",
            "applicability": "Deemed to apply for FY 2022-23 through FY 2025-26, corresponding to AY 2023-24 through AY 2026-27.",
            "identity_terms": [
                "Notification No. 142/2026", "S.O. 6239(E)", "Joint Plant Committee",
                "section 10(46)", "Income-tax Act, 1961", "section 536(2)", "Income-tax Act, 2025"
            ],
            "source_pdf_page_count": 2,
            "publication_date_evidence": "The official PDF first page states New Delhi, 16 November 2026 (document/instrument date). The existing Gazette metadata candidate ID contains 16112026, but the Gazette publication date was not independently revalidated in this check.",
            "source_text_identity_note": "The official Department-hosted PDF text identifies the Ministry of Finance, Department of Revenue, CBDT, the 16-Nov-2026 date, S.O. 6239(E), and Joint Plant Committee. This is text extraction, not a collector-side raw-binary validation.",
            "legal_status_note": "CBDT delegated legislation, not guidance. Issued under the savings provisions of section 536(2) of the Income-tax Act, 2025 for the purposes of section 10(46) of the 1961 Act; deemed applicable to FY 2022-23 through FY 2025-26 subject to its conditions. No single calendar effective_date is asserted."
        },
        {
            "document_id": "income-tax-notification-143-2026-so-6240-e-joint-plant-committee",
            "title": "CBDT Notification No. 143/2026 (S.O. 6240(E)) — Joint Plant Committee specified-income exemption under Schedule III, Income-tax Act, 2025",
            "document_type": "CBDT notification",
            "document_class": "notification",
            "publication_date": "",
            "document_date": "2026-11-16",
            "publication_date_verified": False,
            "pdf_url": "https://www.incometaxindia.gov.in/documents/d/guest/notification-no-143-2026-pdf",
            "official_gazette_pdf_url": "",
            "official_gazette_id": "",
            "applicability": "Tax year 2026-27, subject to the conditions in the notification.",
            "identity_terms": [
                "Notification No. 143/2026", "S.O. 6240(E)", "Joint Plant Committee",
                "Schedule III", "section 11", "Income-tax Act, 2025"
            ],
            "source_pdf_page_count": 1,
            "publication_date_evidence": "Official PDF first-page text states New Delhi, 16 November 2026 and S.O. 6240(E); it identifies the Joint Plant Committee.",
            "source_text_identity_note": "The official Department-hosted one-page PDF text identifies the Ministry of Finance, Department of Revenue, CBDT, the 16-Nov-2026 date, S.O. 6240(E), and Joint Plant Committee. This is text extraction, not a collector-side raw-binary validation.",
            "legal_status_note": "CBDT delegated legislation under Schedule III [Table: Sl. No. 36] read with section 11 of the Income-tax Act, 2025. Applies for tax year 2026-27 subject to the specified conditions; distinct from Notification 142/2026 under the saved 1961 Act."
        },
        {
            "document_id": "income-tax-notification-144-2026-so-6241-e-tata-memorial-centre",
            "title": "CBDT Notification No. 144 of 2026-CBDT (S.O. 6241(E)) — Tata Memorial Centre scientific-research approval",
            "document_type": "CBDT notification",
            "document_class": "notification",
            "publication_date": "",
            "document_date": "2026-11-16",
            "publication_date_verified": False,
            "pdf_url": "https://www.incometaxindia.gov.in/documents/d/guest/notification-no-144-2026-pdf",
            "official_gazette_pdf_url": "",
            "official_gazette_id": "",
            "applicability": "Tax years 2026-27 through 2030-31, subject to continued SIRO approval and the stated reporting conditions.",
            "identity_terms": [
                "Notification No. 144 of 2026-CBDT", "S.O. 6241(E)", "Tata Memorial Centre",
                "section 45(3)(a)(i)", "section 45(4)(b)", "Income-tax Act, 2025",
                "Income-tax Rules, 2026", "Form No. 15", "Form No. 16"
            ],
            "source_pdf_page_count": 1,
            "publication_date_evidence": "Official PDF first-page text states New Delhi, 16 November 2026, No. 144 of 2026-CBDT and S.O. 6241(E).",
            "source_text_identity_note": "The official Department-hosted one-page PDF text identifies the Ministry of Finance, Department of Revenue, CBDT, the 16-Nov-2026 date, S.O. 6241(E), and Tata Memorial Centre.",
            "legal_status_note": "CBDT delegated legislation approving Tata Memorial Centre for scientific research under sections 45(3)(a)(i) and 45(4)(b) of the Income-tax Act, 2025 and rules 32/34 of the 2026 Rules. Effective for tax years 2026-27 through 2030-31, subject to the notification's SIRO and reporting conditions."
        },
        {
            "document_id": "income-tax-fast-ds-supplementary-faqs-2026-11-20",
            "title": "Supplementary FAQs — Foreign Assets of Small Taxpayers Disclosure Scheme, 2026 (FAST-DS), Q.51–Q.93",
            "document_type": "Income Tax Department supplementary FAQs (official guidance)",
            "document_class": "guidance",
            "publication_date": "",
            "document_date": "2026-11-20",
            "publication_date_verified": False,
            "pdf_url": "https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf",
            "official_gazette_pdf_url": "",
            "official_gazette_id": "",
            "applicability": "Supplementary explanatory guidance for the FAST-DS 2026 FAQ series, questions 51 through 93.",
            "identity_terms": [
                "Supplementary FAQs", "FAST-DS", "Foreign Assets of Small Taxpayers - Disclosure Scheme, 2026",
                "Q.51", "Q.93"
            ],
            "source_pdf_page_count": 11,
            "publication_date_evidence": "No separate portal publication date was verified. The official PDF filename/title contains 20.11.2026; record this as document_date only, not publication_date.",
            "source_text_identity_note": "The official Department-hosted eleven-page PDF text begins 'Supplementary FAQs' and identifies the Foreign Assets of Small Taxpayers - Disclosure Scheme, 2026 FAQ continuation (Q.51 onwards).",
            "legal_status_note": "Official explanatory FAQ/guidance only. It is nonbinding and does not amend the Finance Act, 2026 or the FAST-DS Rules."
        }
    ]
    result = []
    for spec in specs:
        url = str(spec["pdf_url"])
        host = (urlparse(url).hostname or "").lower()
        item = {
            "document_id": spec["document_id"],
            "title": spec["title"],
            "publisher": "Income Tax Department / Central Board of Direct Taxes, Government of India",
            "document_type": spec["document_type"],
            "document_class": spec["document_class"],
            "category": "income-tax",
            "publication_date": spec["publication_date"],
            "document_date": spec.get("document_date") or spec["publication_date"],
            "document_date_precision": "day",
            "effective_date": "",
            "applicability": spec["applicability"],
            "pdf_url": url,
            "source_page_url": url,
            "source_page_urls": [url],
            "official_source_url": url,
            "official_gazette_pdf_url": spec["official_gazette_pdf_url"],
            "official_gazette_id": spec["official_gazette_id"],
            "official_gazette_id_source_note": spec.get("official_gazette_id_source_note", ""),
            "primary_source_verified": True,
            **collection_permission_metadata_for_host(host),
            "identity_terms": spec["identity_terms"],
            "identity_groups": [],
            "publication_date_verified": bool(spec.get("publication_date_verified", True)),
            "publication_date_evidence": spec["publication_date_evidence"],
            "source_text_identity_match": True,
            "source_text_identity_note": spec["source_text_identity_note"],
            "source_pdf_page_count": spec["source_pdf_page_count"],
            "source_resolution_status": "official_department_pdf_url_resolved_text_extracted_raw_binary_pending_terms_review",
            "source_resolution_note": (
                "Official Income Tax Department-hosted PDF URL resolved and document identity was matched "
                "from extracted PDF text. The eGazette direct PDF endpoint timed out and is not used as a media URL. "
                "Raw PDF binary, strict-TLS collector download, actual byte count, SHA-256 and LFS validation remain pending. "
                "Reproduction terms for this legacy host are not cleared."
            ),
            "is_historical_reference": False,
            "priority": "recent-official-release",
            "legal_status_note": spec["legal_status_note"],
            "document_identity_verified": False,
            "media_archived": False,
            "actual_pdf_binary_downloaded": False,
            "direct_pdf_binary_verified": False,
            "first_page_identity_verified": False,
            "rights_hold_reason": (
                "All-rights-reserved notice on www.incometaxindia.gov.in; no reproduction licence or "
                "written permission is recorded. Keep metadata queued and do not archive media until rights review resolves."
            )
        }
        result.append(item)
    return result


def law_index_gap_candidates() -> list[dict]:
    """Primary texts Exhibit's engines cite but its law index does not yet hold (owner request, Dec 2026).

    Indexed automatically by neurotrom/sections.py (codes ITR1962, COA2013, FEMA1999) once archived. Metadata only until the
    collector's permission and identity checks pass, exactly like every other candidate; the rights notes are per host."""
    specs = [
        ("income-tax-rules-1962-consolidated-itd", "Income-tax Rules, 1962 (consolidated, Income Tax Department)", "Income Tax Department / CBDT, Government of India",
         "https://incometaxindia.gov.in/forms/income-tax%20rules/103120000000026282.pdf", "income-tax", "rules",
         ["Income-tax Rules, 1962", "Rule 2A", "section 10(13A)", "Rule 10D"],
         "Needed for AY 2026-27 and earlier: rule 2A (HRA), rules 10A-10E (transfer pricing), rule 6DD (cash payments), rule 119A (interest rounding)."),
        ("companies-act-2013-mca", "The Companies Act, 2013 (Act No. 18 of 2013), Ministry of Corporate Affairs copy", "Ministry of Corporate Affairs, Government of India",
         "https://www.mca.gov.in/Ministry/pdf/CompaniesAct2013.pdf", "company-law", "act",
         ["THE COMPANIES ACT, 2013", "ARRANGEMENT OF SECTIONS", "Short title, extent, commencement and application"],
         "Cited by the ROC compliance, statutory audit and valuation engines (meetings, AGM, AOC-4, MGT-7, CARO)."),
        ("fema-1999-indiacode-as-on-2026-06-01", "The Foreign Exchange Management Act, 1999 (Act No. 42 of 1999), India Code text as on 1 June 2026", "Legislative Department (India Code), Government of India",
         "https://www.indiacode.nic.in/bitstream/123456789/1988/1/a199942.pdf", "foreign-exchange", "act",
         ["The Foreign Exchange Management Act, 1999", "ACT NO. 42 OF 1999", "Capital account transactions"],
         "Cited by the ROC/FEMA (FC-GPR) and transfer-pricing engines."),
        ("ibc-2016-legislative-department", "The Insolvency and Bankruptcy Code, 2016 (Act No. 31 of 2016), Legislative Department copy", "Legislative Department, Ministry of Law and Justice, Government of India",
         "https://lddashboard.legislative.gov.in/sites/default/files/The%20Insolvency%20and%20Bankruptcy%20Code%2C%202016..pdf", "insolvency", "act",
         ["THE INSOLVENCY AND BANKRUPTCY CODE, 2016", "ARRANGEMENT OF SECTIONS"],
         "Cited by the IBC shell (step 73): CIRP timeline, s.29A, ss.43-66 avoidance transactions, s.53 waterfall."),
        ("fem-non-debt-instruments-rules-2019-rbi", "Foreign Exchange Management (Non-debt Instruments) Rules, 2019 (RBI copy, updated)", "Reserve Bank of India / Ministry of Finance (DEA)",
         "https://website.rbi.org.in/documents/87730/39710850/FEMMPRND07112019923b015079e44e1c87b1b624707265f2.pdf", "foreign-exchange", "rules",
         ["Foreign Exchange Management (Non-debt Instruments) Rules, 2019"],
         "Cited by the FEMA desk (FC-GPR pricing, sectoral caps, downstream investment)."),
        # Remaining Build step 101: the archived Companies Act is a January 2017 consolidation; these show what changed after it
        ("companies-amendment-act-2017-no-1-of-2018-ibbi", "The Companies (Amendment) Act, 2017 (No. 1 of 2018)", "Ministry of Law and Justice (copy hosted by IBBI)",
         "https://ibbi.gov.in/webadmin/pdf/legalframwork/2018/Jan/181439_2018-01-04%2021:34:07.pdf", "company-law", "act",
         ["THE COMPANIES (AMENDMENT) ACT, 2017", "NO. 1 OF 2018"],
         "Post-2017 amendments to sections the desks quote (ss.92, 96, 135, 137, 138, 143) must be read from it."),
        ("companies-amendment-act-2019-mca", "The Companies (Amendment) Act, 2019", "Ministry of Corporate Affairs, Government of India",
         "https://www.mca.gov.in/Ministry/pdf/AMENDMENTACT_01082019.pdf", "company-law", "act",
         ["THE COMPANIES (AMENDMENT) ACT, 2019"],
         "Needed to check which sections the desks quote were amended after the archived 2017 consolidation."),
        ("companies-amendment-act-2020-mca", "The Companies (Amendment) Act, 2020", "Ministry of Corporate Affairs, Government of India",
         "https://www.mca.gov.in/Ministry/pdf/AmendmentAct_29092020.pdf", "company-law", "act",
         ["THE COMPANIES (AMENDMENT) ACT, 2020"],
         "Needed to check which sections the desks quote were amended after the archived 2017 consolidation."),
    ]
    out = []
    for doc_id, title, publisher, url, category, klass, terms, why in specs:
        host = (urlparse(url).hostname or "").lower()
        out.append({
            "document_id": doc_id, "title": title, "publisher": publisher, "document_type": klass.title(), "document_class": klass, "category": category,
            "publication_date": "", "document_date": "", "document_date_precision": "", "effective_date": "", "applicability": why,
            "pdf_url": url, "source_page_url": url, "source_page_urls": [url], "official_source_url": url,
            "official_gazette_pdf_url": "", "official_gazette_id": "", "official_gazette_id_source_note": "",
            "primary_source_verified": True, **collection_permission_metadata_for_host(host),
            "identity_terms": terms, "identity_groups": [], "publication_date_verified": False,
            "publication_date_evidence": "Consolidated text; no single publication date asserted.",
            "source_text_identity_match": False, "source_text_identity_note": "Identity to be confirmed from the first page by the collector.",
            "source_pdf_page_count": 0, "source_resolution_status": "official_url_queued_for_collector_identity_and_permission_checks",
            "source_resolution_note": "Queued because Exhibit's engines cite this text and the law index lacks it. Strict TLS, PDF signature, first-page identity, byte count, SHA-256 and LFS validation remain mandatory.",
            "is_historical_reference": False, "priority": "law-index-gap", "legal_status_note": "Primary legislation / rules (consolidated). Amendments after the consolidation date must be checked.",
            "document_identity_verified": False, "media_archived": False, "actual_pdf_binary_downloaded": False, "direct_pdf_binary_verified": False,
            "first_page_identity_verified": False})
    return out


def merge_official_income_tax_priority_candidates(
    queue_items: list[dict],
    manifest_docs: list[dict],
    archived_url_keys: set[str] | None = None,
    candidates: list[dict] | None = None,
) -> tuple[list[dict], int, list[dict]]:
    """Idempotently add current official Income Tax releases (or the given candidates) or enrich Gazette metadata candidates."""
    archived = archived_url_keys if isinstance(archived_url_keys, set) else set()
    queued_ids = {
        str(item.get("document_id") or "")
        for item in queue_items if isinstance(item, dict)
    }
    queued_urls = {
        canonical_url(str(item.get("pdf_url") or item.get("direct_document_url") or ""))
        for item in queue_items if isinstance(item, dict) and (item.get("pdf_url") or item.get("direct_document_url"))
    }
    new_candidates: list[dict] = []
    enriched = 0
    staged: list[dict] = []
    for candidate in (official_income_tax_priority_candidates() if candidates is None else candidates):
        doc_id = str(candidate.get("document_id") or "")
        url = str(candidate.get("pdf_url") or "")
        url_key = canonical_url(url)
        if not doc_id or not url or url_key in archived:
            continue
        manifest_match = matching_manifest_record(candidate, manifest_docs)
        if isinstance(manifest_match, dict) and manifest_match.get("status") == "downloaded":
            continue
        existing = next(
            (item for item in queue_items if isinstance(item, dict) and str(item.get("document_id") or "") == doc_id),
            None,
        )
        if existing is not None:
            before = json.dumps(existing, ensure_ascii=False, sort_keys=True)
            # Preserve the known Gazette locator on the existing metadata-only
            # record, but do not promote it into the current candidate media URL:
            # direct eGazette retrieval timed out and publication identity remains pending.
            if str(existing.get("official_gazette_id") or candidate.get("official_gazette_id") or "") == "CG-DL-E-16112026-277953":
                existing["official_gazette_pdf_url"] = "https://egazette.gov.in/WriteReadData/2026/277953.pdf"
                existing["official_gazette_id_source_note"] = str(candidate.get("official_gazette_id_source_note") or "")
            old_url = str(existing.get("pdf_url") or existing.get("direct_document_url") or "").strip()
            if old_url and canonical_url(old_url) != url_key:
                alternates = existing.get("alternate_official_urls") if isinstance(existing.get("alternate_official_urls"), list) else []
                if old_url not in alternates:
                    alternates.append(old_url)
                existing["alternate_official_urls"] = alternates
            for field in ("source_page_urls", "identity_terms", "alternate_official_urls"):
                values = existing.get(field) if isinstance(existing.get(field), list) else []
                incoming = candidate.get(field) if isinstance(candidate.get(field), list) else []
                if field == "source_page_urls":
                    existing_source_page = str(existing.get("source_page_url") or "").strip()
                    if existing_source_page:
                        incoming = [existing_source_page, *incoming]
                    if candidate.get("source_page_url"):
                        incoming = [*incoming, candidate["source_page_url"]]
                for value in incoming:
                    if value and value not in values:
                        values.append(value)
                if values:
                    existing[field] = values
            for field, value in candidate.items():
                if field in {"document_id", "source_page_urls", "identity_terms", "alternate_official_urls"}:
                    continue
                if value not in (None, "", [], {}):
                    existing[field] = value
            existing["document_identity_verified"] = False
            existing["media_archived"] = False
            existing["actual_pdf_binary_downloaded"] = False
            existing["direct_pdf_binary_verified"] = False
            existing["first_page_identity_verified"] = False
            if json.dumps(existing, ensure_ascii=False, sort_keys=True) != before:
                enriched += 1
            staged.append(candidate)
            queued_ids.add(doc_id)
            queued_urls.add(url_key)
            continue
        if doc_id in queued_ids or url_key in queued_urls:
            continue
        if isinstance(manifest_match, dict):
            continue
        new_candidates.append(candidate)
        staged.append(candidate)
        queued_ids.add(doc_id)
        queued_urls.add(url_key)
    return new_candidates, enriched, staged


def jnch_candidate_in_live_scope(candidate: dict) -> bool:
    """Keep only recent JNCH notices with a substantive Customs/duty/benefit connection."""
    if not isinstance(candidate, dict):
        return False
    host = (urlparse(str(candidate.get("pdf_url") or "")).hostname or "").lower()
    if host not in JNCH_HOSTS:
        return True
    if not is_recent_publication(str(candidate.get("publication_date") or "")):
        return False
    identity = candidate.get("identity_terms") if isinstance(candidate.get("identity_terms"), list) else []
    text = " ".join([str(candidate.get("title") or ""), *(str(x) for x in identity)])
    return bool(re.search(
        r"\brodt[e]p\b|\bata\s+carnet\b|\bfta\b|free\s+trade\s+agreement|"
        r"baggage\s+rules|customs\s+tariff|customs\s+duty|drawback|refund|"
        r"re-assessment|scmtr|sea\s+cargo\s+manifest|section\s+(?:49|74)\b|export\s+policy",
        text,
        re.I,
    ))


ITD_SITE_ID = "20117"  # scope group of www.incometaxindia.gov.in (from its /documents/20117/... library)
ITD_HEADLESS_TERMS = ("as amended by finance act", "income-tax act", "income-tax rules", "dtaa", "agreement", "protocol", "convention", "circular", "notification", "guidance note", "explanatory")
ITD_HEADLESS_MAX_PAGES = 4
# Priority gaps (2026-10-17): treaty texts and consolidated Acts/Rules. Searched
# even while the backlog is above MAX_BACKLOG_BEFORE_PAUSING_DISCOVERY, bounded by
# PRIORITY_MAX_NEW, and placed at the front of the queue so the downloader
# reaches them before long-tail retries.
ITD_PRIORITY_TERMS = ("comprehensive agreement", "dtaa", "convention", "avoidance of double taxation", "as amended by finance act", "income-tax act, 1961", "income-tax rules, 1962")
PRIORITY_MAX_NEW = 24
ITD_SKIP_TITLE = re.compile(r"advertis|vacanc|deputation|recruit|tender|transfer|posting|empanel|walk-in|result|seniority|promotion|directory|organi[sz]ation chart|hindi", re.I)


def itd_classify(title: str, url: str) -> tuple[str, str]:
    """(document_type, document_class) for incometaxindia.gov.in library items."""
    blob = f"{title} {url}".casefold()
    if re.search(r"/fn-\d|guidance[- ]note|comprehensive[- ]note", blob):
        return "guidance (guidance note on form, Income-tax Rules, 2026)", "guidance"
    if re.search(r"form-[\d-]+-faqs|faqs?\b", blob):
        return "guidance (FAQs)", "guidance"
    if re.search(r"press[-_ ]?release", blob):
        return "press release (CBDT / Ministry of Finance)", "press-release"
    if re.search(r"mirsd|sebi|dbr|rbi|irda|pfrda", blob):
        return "circular (non-CBDT regulator: SEBI/RBI/IRDAI, hosted on incometaxindia.gov.in)", "circular"
    if re.search(r"income[- ]tax (act|rules),? 19\d\d", blob) and re.search(r"amended|consolidat", blob):
        return "Historical consolidated Act reference", "consolidation"
    if "corrigend" in blob:
        return "CBDT corrigendum", "corrigendum"
    if "circular" in blob:
        return "CBDT circular", "circular"
    if "notification" in blob:
        return "CBDT notification", "notification"
    if re.search(r"advance[- ]pricing|map[- ]guidance|mutual[- ]agreement|fatca|crs|guidance", blob):
        return "guidance (international taxation)", "guidance"
    if re.search(r"dtaa|agreement|protocol|convention|treaty", blob):
        return "DTAA / tax treaty text", "dtaa"
    return "Income-tax official document", "guidance"


def itd_headless_candidates(known_urls: set, known_ids: set, limit: int, terms: tuple = ITD_HEADLESS_TERMS, failure_log: list | None = None) -> list[dict]:
    """Discover CBDT PDFs through the guest headless-delivery documents API.

    The redesigned incometaxindia.gov.in renders its circular/notification/DTAA
    listings client-side; the same public document library is readable as JSON.
    Only PDF entries whose titles name a circular, notification or treaty are kept;
    the ingest step still verifies %PDF-, first-page identity and SHA-256.
    """
    found = []
    failures = failure_log if failure_log is not None else []
    base = "https://www.incometaxindia.gov.in"
    for term in terms:
        for page in range(1, ITD_HEADLESS_MAX_PAGES + 1):
            if len(found) >= limit:
                return found
            api = (f"{base}/o/headless-delivery/v1.0/sites/{ITD_SITE_ID}/documents?flatten=true"
                   f"&pageSize=100&page={page}&sort=dateCreated:desc&search={term.replace(' ', '%20')}")
            try:
                text, _ = fetch_html(api)
                if not text.strip():
                    raise ValueError("empty response from headless API")
                try:
                    data = json.loads(text)
                except json.JSONDecodeError as exc:
                    preview = re.sub(r"\s+", " ", text[:120]).strip()
                    raise ValueError(f"non-JSON response from headless API: {preview or '<empty>'}") from exc
                if not isinstance(data, dict):
                    raise ValueError(f"unexpected headless API JSON type: {type(data).__name__}")
            except Exception as exc:
                failure = {"term": term, "page": page, "error": f"{type(exc).__name__}: {str(exc)[:150]}"}
                failures.append(failure)
                print(f"ITD-HEADLESS FAIL {term} p{page}: {failure['error']}")
                break
            items = data.get("items") or []
            for it in items:
                title = re.sub(r"\s+", " ", str(it.get("title") or "")).strip()
                ext = str(it.get("fileExtension") or "").lower()
                fmt = str(it.get("encodingFormat") or "").lower()
                content_url = str(it.get("contentUrl") or "")
                if not content_url or (ext != "pdf" and "pdf" not in fmt):
                    continue
                desc = re.sub(r"\s+", " ", str(it.get("description") or "")).strip()
                blob = f"{title} {desc}"
                if not re.search(r"circular|notification|dtaa|agreement|protocol|convention|treaty|guidance|explanatory|income[- ]tax act|income[- ]tax rules|amended by finance act", blob, re.I) or ITD_SKIP_TITLE.search(blob):
                    continue
                url = urljoin(base, content_url)
                # Stable URL: drop cache-buster/download params so re-scans dedupe.
                url = url.split("?", 1)[0]
                if not allowed_url(url) or url in known_urls:
                    continue
                cand = collect_candidate({"href": url, "text": title, "row_text": f"{title} {desc}".strip()},
                                         f"{base}/circulars", "Income Tax Department document library")
                if cand is None or cand["document_id"] in known_ids:
                    continue
                cand["document_type"], cand["document_class"] = itd_classify(blob, url)
                cand["source_page_url"] = f"{base}/o/headless-delivery/v1.0/sites/{ITD_SITE_ID}/documents (search={term})"
                cand["portal_document_id"] = it.get("id")
                cand["portal_date_created"] = it.get("dateCreated")
                found.append(cand)
                known_urls.add(url)
                known_ids.add(cand["document_id"])
                if len(found) >= limit:
                    return found
            if page >= int(data.get("lastPage") or 1):
                break
    return found


def remove_archived_duplicate_queue_items(items: list[dict], archived_url_keys: set[str]) -> tuple[list[dict], list[dict]]:
    """Remove already-archived URL duplicates without discarding explicit rechecks.

    A recheck is an integrity task: even if its URL is present in the manifest,
    the ingestion workflow must see it so it can demote stale downloaded status
    and perform fresh strict-TLS/media/identity validation.
    """
    kept = []
    removed = []
    for item in items:
        if not isinstance(item, dict):
            kept.append(item)
            continue
        url = str(item.get("pdf_url") or item.get("direct_document_url") or "")
        if item.get("recheck"):
            kept.append(item)
            continue
        if canonical_url(url) in archived_url_keys:
            removed.append(item)
        else:
            kept.append(item)
    return kept, removed


def initial_page_queues(backlog_paused: bool) -> tuple[list[str], list[str]]:
    """Keep live feeds and their linked detail pages ahead of historical catalogues."""
    live = list(LIVE_SEED_PAGES)
    live_set = set(live)
    historical = [] if backlog_paused else [page for page in SEED_PAGES if page not in live_set]
    return live, historical


def eligible_download_backlog_count(queue_items: list[dict], manifest: dict, manual_cooldowns: dict | None = None, now: datetime | None = None) -> int:
    """Count only candidates the downloader could attempt now.

    Permission holds, missing/non-official URLs, already-archived duplicates,
    active host cooldowns and per-item retry cooldowns must not starve historical
    catalogue discovery. The raw queue size remains useful telemetry, but it is
    not a measure of work that can actually be downloaded.
    """
    current = now or datetime.now(timezone.utc)
    if current.tzinfo is None:
        current = current.replace(tzinfo=timezone.utc)
    manifest_docs = manifest.get("documents") or []
    if not isinstance(manifest_docs, list):
        manifest_docs = []
    cooldowns = active_source_cooldowns(manifest, current)
    manual = manual_cooldowns if isinstance(manual_cooldowns, dict) else {}
    cutoff = current - timedelta(hours=RETRY_COOLDOWN_HOURS)
    eligible = 0

    for item in queue_items:
        if not isinstance(item, dict) or collection_permission_block_reason(item):
            continue
        url = str(item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        if not url or not official_https_url(url):
            continue
        if matching_manifest_record(item, manifest_docs) and not item.get("recheck"):
            continue
        host = source_host_key(url)
        cooldown = cooldowns.get(host)
        if cooldown and cooldown.get("until_dt") and cooldown["until_dt"] > current:
            continue
        if manual_source_cooldown_for_url(url, cooldowns=manual, now=current):
            continue
        last_attempt = parse_utc(item.get("last_attempt_at_utc"))
        if last_attempt and last_attempt > cutoff:
            continue
        eligible += 1
    return eligible


def should_pause_historical_discovery(eligible_backlog_count: int) -> bool:
    """Pause catalogue expansion only when the downloadable backlog is genuinely large."""
    return int(eligible_backlog_count) >= MAX_BACKLOG_BEFORE_PAUSING_DISCOVERY


def main() -> int:
    queue = read_json(QUEUE_PATH, {})
    manifest = read_json(MANIFEST_PATH, {})
    if not isinstance(queue, dict) or not isinstance(manifest, dict):
        raise SystemExit("Queue or manifest JSON is not an object; refusing to modify it.")
    global MANUAL_SOURCE_COOLDOWNS
    previous_manual_cooldowns = queue.get("manual_source_cooldowns", {}) if isinstance(queue.get("manual_source_cooldowns"), dict) else {}
    MANUAL_SOURCE_COOLDOWNS, manual_cooldown_provenance = derive_manual_source_cooldowns(queue, manifest)
    manual_cooldowns_mutated = MANUAL_SOURCE_COOLDOWNS != previous_manual_cooldowns
    if MANUAL_SOURCE_COOLDOWNS:
        queue["manual_source_cooldowns"] = MANUAL_SOURCE_COOLDOWNS
    elif "manual_source_cooldowns" in queue:
        queue.pop("manual_source_cooldowns", None)
    queue_items = queue.get("documents", [])
    manifest_docs = manifest.get("documents", [])
    if not isinstance(queue_items, list) or not isinstance(manifest_docs, list):
        raise SystemExit("Queue/manifest schema invalid; refusing to modify.")

    complete = [
        d for d in manifest_docs
        if isinstance(d, dict)
        and d.get("status") == "downloaded"
        and d.get("path")
        and isinstance(d.get("bytes"), int) and d.get("bytes", 0) > 0
        and bool(re.fullmatch(r"[0-9a-f]{64}", str(d.get("sha256", "")).lower()))
    ]
    archived_urls = {
        str(url) for d in complete
        for url in (d.get("url"), d.get("final_url"), d.get("superseded_url"), *(d.get("source_urls") or []))
        if url
    }
    archived_url_keys = {canonical_url(url) for url in archived_urls}
    queue_items, removed_verified_non_tax_items = remove_verified_non_tax_gstcouncil_items(queue_items)
    if removed_verified_non_tax_items:
        print(
            f"Removed {len(removed_verified_non_tax_items)} exact-URL GST Council employment item(s) "
            "whose official first pages/listing titles were verified out of tax-law scope."
        )
    queue_items, removed_verified_non_tax_dgtr = remove_verified_non_tax_dgtr_items(queue_items)
    if removed_verified_non_tax_dgtr:
        print(
            f"Removed {len(removed_verified_non_tax_dgtr)} exact-URL/source-page DGTR recruitment item(s) "
            "whose official listing identifies them as employment material, not tax-law or trade-remedy records."
        )
    queue_items, removed_archived_items = remove_archived_duplicate_queue_items(queue_items, archived_url_keys)
    removed_archived_duplicates = len(removed_archived_items)
    if removed_archived_duplicates:
        print(f"Removed {removed_archived_duplicates} queue item(s) whose canonical official URL is already archived and manifested.")

    queued_urls = {
        str(item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        for item in queue_items if isinstance(item, dict)
    } | {
        # URLs replaced after rediscovery (dead cbic-gst links) must not be re-queued.
        str(item.get("superseded_url") or "").strip()
        for item in queue_items if isinstance(item, dict) and item.get("superseded_url")
    }
    queued_url_keys = {canonical_url(url) for url in queued_urls if url}
    queued_ids = {str(item.get("document_id") or "") for item in queue_items if isinstance(item, dict)}
    archived_text = [
        norm(" ".join([
            str(d.get("document_id") or ""), str(d.get("title") or ""),
            str(d.get("url") or ""), str(d.get("final_url") or ""), str(d.get("path") or ""),
        ]))
        for d in complete
    ]

    eligible_backlog = eligible_download_backlog_count(
        queue_items,
        manifest,
        queue.get("manual_source_cooldowns", {}),
    )
    backlog_paused = should_pause_historical_discovery(eligible_backlog)
    if backlog_paused:
        print(
            f"Eligible downloadable backlog has {eligible_backlog} items "
            f"(raw queue {len(queue_items)}); deferring historical expansion, "
            "but current-release discovery remains active."
        )
    else:
        print(
            f"Eligible downloadable backlog has {eligible_backlog} items "
            f"(raw queue {len(queue_items)}); continuing bounded historical catalogue expansion."
        )

    candidates = []
    enriched_existing_candidates = 0
    priority_new, priority_enriched, priority_staged = merge_official_income_tax_priority_candidates(
        queue_items, manifest_docs, archived_url_keys
    )
    gap_new, gap_enriched, gap_staged = merge_official_income_tax_priority_candidates(      # law texts the engines cite but the index lacks
        queue_items, manifest_docs, archived_url_keys, candidates=law_index_gap_candidates()
    )
    priority_new, priority_enriched, priority_staged = priority_new + gap_new, priority_enriched + gap_enriched, priority_staged + gap_staged
    candidates.extend(priority_new)
    enriched_existing_candidates += priority_enriched
    for priority_item in priority_staged:
        priority_url = str(priority_item.get("pdf_url") or "")
        if priority_url:
            queued_urls.add(priority_url)
            queued_url_keys.add(canonical_url(priority_url))
        if priority_item.get("document_id"):
            queued_ids.add(str(priority_item["document_id"]))
    if priority_new or priority_enriched:
        print(
            f"Priority Income Tax releases: {len(priority_new)} new candidate(s), "
            f"{priority_enriched} existing Gazette metadata candidate(s) enriched; "
            "all four remain terms-held and media-unverified."
        )
    live_seed_queue, deferred_historical_seeds = initial_page_queues(backlog_paused)
    page_queue = []
    seen_pages = set()
    failures = []
    manual_cooldown_skips = []
    manual_cooldown_hosts = set()
    rss_context_by_url = {}
    rss_failed_hosts = set()
    rss_feeds_checked = 0
    rss_items_seen = 0
    rss_item_pages_followed = 0
    rss_direct_candidates = 0
    rss_feed_failures = 0
    while len(seen_pages) < MAX_PAGES_PER_RUN:
        if live_seed_queue:
            page_url = live_seed_queue.pop(0)
        elif page_queue:
            page_url = page_queue.pop(0)
        elif deferred_historical_seeds:
            page_queue = [page for page in deferred_historical_seeds if page not in seen_pages]
            deferred_historical_seeds = []
            if not page_queue:
                break
            page_url = page_queue.pop(0)
        else:
            break
        if page_url in seen_pages or not allowed_url(page_url):
            continue
        if is_itd_rss_feed_url(page_url) and (urlparse(page_url).hostname or "").lower() in rss_failed_hosts:
            manual_cooldown_skips.append({"source_page_url": page_url, "reason": "same-run RSS host failure; remaining feeds skipped"})
            continue
        seen_pages.add(page_url)
        try:
            html, final_url = fetch_html(page_url)
        except ManualSourceCooldownError as exc:
            host = (urlparse(page_url).hostname or "").lower()
            manual_cooldown_hosts.add(host)
            manual_cooldown_skips.append({"source_page_url": page_url, "reason": str(exc)})
            if is_itd_rss_feed_url(page_url):
                rss_failed_hosts.add(host)
            print(f"INDEX SKIP: {page_url} ({exc})")
            continue
        except Exception as exc:
            failure = {"source_page_url": page_url, "error": f"{type(exc).__name__}: {str(exc)[:300]}"}
            failures.append(failure)
            if is_itd_rss_feed_url(page_url):
                rss_feed_failures += 1
                host = (urlparse(page_url).hostname or "").lower()
                rss_failed_hosts.add(host)
                hours = cooldown_hours_for_error(str(exc))
                if hours:
                    until = datetime.now(timezone.utc) + timedelta(hours=hours)
                    MANUAL_SOURCE_COOLDOWNS[host] = {
                        "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                        "reason": f"official CBDT RSS transport/access failure: {type(exc).__name__}: {str(exc)[:180]}",
                    }
                    manual_cooldowns_mutated = True
                    manual_cooldown_hosts.add(host)
            print(f"INDEX FAIL: {page_url} ({type(exc).__name__}: {str(exc)[:180]})")
            continue

        if is_itd_rss_feed_url(final_url) or is_itd_rss_feed_url(page_url):
            rss_feeds_checked += 1
            try:
                feed_items = parse_income_tax_rss(html)
            except Exception as exc:
                rss_feed_failures += 1
                host = (urlparse(page_url).hostname or "").lower()
                rss_failed_hosts.add(host)
                failures.append({"source_page_url": page_url, "error": f"{type(exc).__name__}: {str(exc)[:300]}"})
                hours = cooldown_hours_for_error(str(exc))
                if hours:
                    until = datetime.now(timezone.utc) + timedelta(hours=hours)
                    MANUAL_SOURCE_COOLDOWNS[host] = {
                        "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                        "reason": f"official CBDT RSS parse/transport failure: {type(exc).__name__}: {str(exc)[:180]}",
                    }
                    manual_cooldowns_mutated = True
                    manual_cooldown_hosts.add(host)
                print(f"RSS FAIL: {page_url} ({type(exc).__name__}: {str(exc)[:180]})")
                continue

            rss_items_seen += len(feed_items)
            for feed_item in feed_items:
                title = str(feed_item.get("title") or "").strip()
                publication_date_text = str(feed_item.get("publication_date_text") or "").strip()
                description = str(feed_item.get("description") or "").strip()
                context = " ".join(part for part in (title, publication_date_text, description) if part)
                feed_meta = {
                    "feed_url": final_url,
                    "title": title,
                    "publication_date_text": publication_date_text,
                    "context": context,
                }
                media_url = urljoin(final_url, str(feed_item.get("media_url") or "").strip())
                item_url = urljoin(final_url, str(feed_item.get("link") or "").strip())
                direct_url = media_url if media_url and allowed_url(media_url) and (
                    urlparse(media_url).path.lower().endswith(".pdf") or itd_document_url(media_url)
                ) else item_url
                if direct_url and allowed_url(direct_url) and (
                    urlparse(direct_url).path.lower().endswith(".pdf") or itd_document_url(direct_url)
                ):
                    candidate = collect_candidate(
                        {"href": direct_url, "text": title or "Official RSS document", "row_text": context},
                        final_url,
                        title,
                    )
                    if candidate is None:
                        continue
                    candidate["rss_feed_url"] = final_url
                    candidate["rss_item_title"] = title
                    candidate["rss_item_publication_date"] = publication_date_text
                    candidate["source_resolution_status"] = "official_rss_item_direct_document_identity_pending"
                    candidate["publication_date_evidence"] = (
                        f"Official CBDT RSS feed {final_url}: title={title}; "
                        f"feed publication date={publication_date_text or 'not exposed'}."
                    )
                    candidate["legal_status_note"] = (
                        str(candidate.get("legal_status_note") or "")
                        + " RSS title/date are discovery metadata only; verify the official document first page, instrument identity and legal effect before archival."
                    )
                    candidate["is_historical_reference"] = not is_recent_publication(candidate.get("publication_date", ""))
                    candidate["priority"] = "recent-official-release" if not candidate["is_historical_reference"] else "historical-backfill"
                    url = candidate["pdf_url"]
                    if url in archived_urls or canonical_url(url) in archived_url_keys:
                        continue
                    if url in queued_urls or canonical_url(url) in queued_url_keys or candidate["document_id"] in queued_ids:
                        continue
                    candidates.append(candidate)
                    queued_urls.add(url)
                    queued_url_keys.add(canonical_url(url))
                    queued_ids.add(candidate["document_id"])
                    rss_direct_candidates += 1
                    if len(candidates) >= MAX_NEW_QUEUE_ITEMS:
                        break
                elif item_url and allowed_url(item_url):
                    key = canonical_url(item_url)
                    rss_context_by_url[key] = feed_meta
                    if item_url not in seen_pages and item_url not in page_queue and len(page_queue) + len(seen_pages) < MAX_PAGES_PER_RUN * 2:
                        page_queue.insert(0, item_url)
                        rss_item_pages_followed += 1
                if len(candidates) >= MAX_NEW_QUEUE_ITEMS:
                    break
            print(f"RSS {page_url} -> {final_url}: items={len(feed_items)} direct_candidates={rss_direct_candidates}; item_pages_followed={rss_item_pages_followed}")
            continue

        parser = LinkParser()
        parser.feed(html)

        rss_meta = rss_context_by_url.pop(canonical_url(page_url), None)
        page_title_parts = []
        if isinstance(rss_meta, dict) and rss_meta.get("context"):
            page_title_parts.append(str(rss_meta["context"]))
        parsed_title = " ".join(parser.title_text).strip()
        if parsed_title:
            page_title_parts.append(parsed_title)
        page_title = " ".join(page_title_parts).strip()
        page_title = contextualize_dgtr_page_title(final_url, page_title)
        _links = parser.all_links()
        _pdf_links = sum(1 for _l in _links if ".pdf" in str(_l.get("href") or "").casefold())
        _before = len(candidates)
        for link in _links:
            candidate = collect_candidate(link, final_url, page_title)
            if candidate is not None:
                if isinstance(rss_meta, dict):
                    candidate["rss_feed_url"] = rss_meta.get("feed_url", "")
                    candidate["rss_item_title"] = rss_meta.get("title", "")
                    candidate["rss_item_publication_date"] = rss_meta.get("publication_date_text", "")
                    candidate["source_resolution_status"] = "official_rss_item_article_page_document_identity_pending"
                    candidate["publication_date_evidence"] = (
                        f"Official CBDT RSS feed {rss_meta.get('feed_url', '')}: "
                        f"title={rss_meta.get('title', '')}; "
                        f"feed publication date={rss_meta.get('publication_date_text', '') or 'not exposed'}; "
                        f"document link found on {final_url}."
                    )
                    candidate["legal_status_note"] = (
                        str(candidate.get("legal_status_note") or "")
                        + " RSS title/date are discovery metadata only; verify the official document first page, instrument identity and legal effect before archival."
                    )
                if not jnch_candidate_in_live_scope(candidate):
                    continue
                # A recent dated item is live-update work; older items are backfill.
                candidate["is_historical_reference"] = not is_recent_publication(candidate.get("publication_date", ""))
                candidate["priority"] = "recent-official-release" if not candidate["is_historical_reference"] else "historical-backfill"
                url = candidate["pdf_url"]
                if url in archived_urls or canonical_url(url) in archived_url_keys:
                    continue
                already_queued_url = url in queued_urls or canonical_url(url) in queued_url_keys
                enriched = enrich_existing_dgtr_candidate(queue_items, candidate, allow_metadata_only=not already_queued_url)
                if enriched is not None:
                    enriched_existing_candidates += 1
                    queued_urls.add(url)
                    queued_url_keys.add(canonical_url(url))
                    queued_ids = {str(item.get("document_id")) for item in queue_items if isinstance(item, dict) and item.get("document_id")}
                    print(f"ENRICHED existing DGTR queue identity {enriched.get('document_id')}; merged any duplicate direct-URL alias.")
                    continue
                if already_queued_url:
                    continue
                if candidate["document_id"] in queued_ids:
                    continue
                identity = candidate.get("identity_terms") or []
                if any(norm(term) and any(norm(term) in t for t in archived_text) for term in identity):
                    # Avoid queuing the same numbered legal instrument when it was
                    # already archived from another official government domain.
                    continue
                candidates.append(candidate)
                queued_urls.add(url)
                queued_url_keys.add(canonical_url(url))
                queued_ids.add(candidate["document_id"])
                if len(candidates) >= MAX_NEW_QUEUE_ITEMS:
                    break

            href = str(link.get("href") or "").strip()
            if not href or href.startswith(("javascript:", "mailto:", "#")):
                continue
            child, _ = urldefrag(urljoin(final_url, href))
            if not allowed_url(child) or child in seen_pages or child in page_queue:
                continue
            parsed_child = urlparse(child)
            if parsed_child.path.lower().endswith(".pdf") or itd_document_url(child):
                continue
            word_blob = (href + " " + str(link.get("text") or "")).casefold()
            if any(word in word_blob for word in RELEVANT_LINK_WORDS) and child not in page_queue:
                child_host = (parsed_child.hostname or "").lower()
                child_path = parsed_child.path.lower()
                if child_host in ITD_HOSTS:
                    if itd_listing_child(child):
                        page_queue.insert(0, child)
                elif child_host in {"incometax.gov.in", "www.incometax.gov.in"}:
                    # The live news/download seeds expose the current PDFs. Do not
                    # spend the bounded crawl budget on unrelated portal help pages.
                    if "/help/" in child_path or "/themes/" in child_path or child_path.endswith(".zip"):
                        continue
                    if len(page_queue) + len(seen_pages) < MAX_PAGES_PER_RUN * 2:
                        page_queue.append(child)
                elif child_host in DGTR_HOSTS:
                    # Follow current trade-remedy case pages before generic portal subpages.
                    if len(page_queue) + len(seen_pages) < MAX_PAGES_PER_RUN * 2:
                        page_queue.insert(0, child)
                elif len(page_queue) + len(seen_pages) < MAX_PAGES_PER_RUN * 2:
                    page_queue.append(child)

        print(f"PAGE {page_url} -> {final_url}: links={len(_links)} pdf_links={_pdf_links} new_candidates={len(candidates) - _before}")

    # Only after the official portal sweep, spend remaining capacity on the
    # bounded headless document API. It must never run ahead of current feeds.
    headless_added = 0
    headless_failures = []
    headless_api_checked = False
    headless_api_skip_reason = ""
    headless_cooldown = manual_source_cooldown_for_url("https://www.incometaxindia.gov.in/", MANUAL_SOURCE_COOLDOWNS)
    if should_run_itd_headless(backlog_paused=backlog_paused, candidate_count=len(candidates)) and headless_cooldown:
        headless_api_skip_reason = f"manual source cooldown active until {headless_cooldown['until_utc']} for {headless_cooldown['host']}"
        manual_cooldown_hosts.add(headless_cooldown["host"])
        manual_cooldown_skips.append({"source_page_url": "https://www.incometaxindia.gov.in/", "reason": headless_api_skip_reason})
        print(f"HEADLESS API SKIP: {headless_api_skip_reason}")
    elif should_run_itd_headless(backlog_paused=backlog_paused, candidate_count=len(candidates)):
        headless_api_checked = True
        try:
            known = set(archived_urls) | set(queued_urls) | archived_url_keys | queued_url_keys
            known |= {u.split("?", 1)[0] for u in archived_urls | set(queued_urls)}
            remaining = min(8, MAX_NEW_QUEUE_ITEMS - len(candidates))
            for _c in itd_headless_candidates(known, queued_ids, remaining, failure_log=headless_failures):
                _ids = [norm(t) for t in (_c.get("identity_terms") or []) if norm(t)]
                if any(len(t) >= 6 and any(t in a for a in archived_text) for t in _ids):
                    continue
                _url = str(_c.get("pdf_url") or "")
                if canonical_url(_url) in archived_url_keys or canonical_url(_url) in queued_url_keys or _c["document_id"] in queued_ids:
                    continue
                candidates.append(_c)
                queued_urls.add(_url)
                queued_url_keys.add(canonical_url(_url))
                queued_ids.add(_c["document_id"])
                headless_added += 1
        except Exception as exc:
            failure = {"term": "<sweep>", "page": 0, "error": f"{type(exc).__name__}: {str(exc)[:200]}"}
            headless_failures.append(failure)
            print(f"ITD-HEADLESS ERROR {failure['error']}")
    else:
        headless_api_skip_reason = "new-candidate limit reached"
    print(f"ITD-HEADLESS queued {headless_added} candidates after official portal sweep; checked={headless_api_checked}; API failures={len(headless_failures)}; skip_reason={headless_api_skip_reason or 'none'}")

    discovery_summary = {
        "checked_at_utc": now_utc(),
        "pages_checked": len(seen_pages),
        "new_candidates_queued": len(candidates),
        "existing_metadata_candidates_enriched": enriched_existing_candidates,
        "index_failures": len(failures),
        "failure_samples": failures[:20],
        "headless_api_checked": headless_api_checked,
        "headless_api_skip_reason": headless_api_skip_reason,
        "headless_api_failures": len(headless_failures),
        "headless_api_failure_samples": headless_failures[:20],
        "manual_source_cooldown_skips": len(manual_cooldown_skips),
        "manual_source_cooldown_hosts": sorted(manual_cooldown_hosts),
        "income_tax_rss_feeds_checked": rss_feeds_checked,
        "income_tax_rss_items_seen": rss_items_seen,
        "income_tax_rss_item_pages_followed": rss_item_pages_followed,
        "income_tax_rss_direct_candidates": rss_direct_candidates,
        "income_tax_rss_feed_failures": rss_feed_failures,
        "manual_source_cooldown_details": manual_cooldown_skips[:20],
        "manual_source_cooldown_provenance": manual_cooldown_provenance,
        "manual_source_cooldowns_active": {
            host: {
                "until_utc": record.get("until_utc"),
                "reason": record.get("reason", ""),
            }
            for host, record in MANUAL_SOURCE_COOLDOWNS.items()
        },
        "source_families": ["Income Tax e-Filing latest news/downloads", "CBDT official RSS feeds for notifications/circulars/press releases/miscellaneous communications (metadata discovery only)", "CBIC latest updates and notifications", "CBIC Customs/ECCS advisories", "GST Council press releases/FAQs (nonbinding where appropriate)", "CBIC rate notifications/circulars/orders", "DGTR current case-detail pages and SETU notifications", "CBDT circulars/notifications/DTAAs (incometaxindia.gov.in)"],
    }

    integrity_alias_stale = has_stale_unique_candidate_alias(queue)
    previous_summary = queue.get("portal_discovery_summary") or {}
    summary_changed = discovery_summary_changed(previous_summary, discovery_summary)

    if not candidates:
        print(f"Official portal crawler found no new direct PDFs. Pages checked: {len(seen_pages)}; enriched existing candidates: {enriched_existing_candidates}; HTML index failures: {len(failures)}; manual source cooldown skips: {len(manual_cooldown_skips)}; ITD headless API checked={headless_api_checked}, failures={len(headless_failures)}; skip_reason={headless_api_skip_reason or 'none'}.")
        if removed_archived_duplicates or removed_verified_non_tax_items or enriched_existing_candidates:
            queue["documents"] = queue_items
        if removed_archived_duplicates or removed_verified_non_tax_items or enriched_existing_candidates or summary_changed or integrity_alias_stale or manual_cooldowns_mutated:
            queue["portal_discovery_summary"] = discovery_summary
            if MANUAL_SOURCE_COOLDOWNS:
                queue["manual_source_cooldowns"] = MANUAL_SOURCE_COOLDOWNS
            elif "manual_source_cooldowns" in queue:
                queue.pop("manual_source_cooldowns", None)
            queue["updated_at_utc"] = now_utc()
            write_queue_json(QUEUE_PATH, queue)
            if removed_verified_non_tax_items:
                print(
                    f"Persisted removal of {len(removed_verified_non_tax_items)} exact-URL, first-page-verified "
                    "GST Council employment item(s); uncertain candidates remain queued."
                )
            elif removed_archived_duplicates:
                print(f"Persisted removal of {removed_archived_duplicates} already-archived duplicate queue item(s).")
            elif summary_changed:
                print("Persisted changed portal discovery audit summary.")
            elif integrity_alias_stale:
                print("Persisted stale nested unique-candidate counter repair.")
        return 0

    # Keep live/recent releases ahead of historical backfill, newest first within
    # each class. Existing pending nonhistorical candidates retain their priority.
    def queue_priority(item):
        historical = bool(item.get("is_historical_reference", True))
        value = str(item.get("publication_date") or "")
        try:
            ordinal = datetime.strptime(value, "%Y-%m-%d").date().toordinal()
        except ValueError:
            ordinal = 0
        return (1 if historical else 0, -ordinal, str(item.get("pdf_url") or ""))

    final_documents = sorted(queue_items + candidates, key=queue_priority)
    queue_mutated = bool(candidates or enriched_existing_candidates or removed_archived_duplicates or removed_verified_non_tax_items or summary_changed or manual_cooldowns_mutated or integrity_alias_stale or final_documents != queue_items)
    if queue_mutated:
        queue["documents"] = final_documents
        if MANUAL_SOURCE_COOLDOWNS:
            queue["manual_source_cooldowns"] = MANUAL_SOURCE_COOLDOWNS
        elif "manual_source_cooldowns" in queue:
            queue.pop("manual_source_cooldowns", None)
        queue["updated_at_utc"] = now_utc()
        queue["portal_discovery_summary"] = discovery_summary
        write_queue_json(QUEUE_PATH, queue)
    else:
        print("Official portal discovery found no queue change; skipped timestamp-only queue rewrite.")
    print(f"Official portal crawler: queued {len(candidates)} new PDF candidates and enriched {enriched_existing_candidates} existing candidates from {len(seen_pages)} pages; index failures={len(failures)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
