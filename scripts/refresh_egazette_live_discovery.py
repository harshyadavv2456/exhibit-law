#!/usr/bin/env python3
"""Refresh current official eGazette listings without guessing PDF URLs.

The public listing is evidence for a candidate only. Direct PDF URLs remain blank
until independently resolved, and strict TLS verification is always enabled.
"""
from __future__ import annotations

import json
import os
import re
import ssl
from datetime import datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

import certifi

try:
    from .queue_io import write_queue_json
except ImportError:
    from queue_io import write_queue_json

try:
    from .ingest_official_pdfs import active_source_cooldowns, cooldown_hours_for_error, parse_utc
except ImportError:
    from ingest_official_pdfs import active_source_cooldowns, cooldown_hours_for_error, parse_utc

ROOT = Path(__file__).resolve().parents[1]
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
SOURCE_URL = "https://egazette.gov.in/"
EXTRA_INTERMEDIATES = ROOT / "config" / "ca" / "egazette-intermediates.pem"
ALLOWED_HOSTS = {"egazette.gov.in", "www.egazette.gov.in"}
MAX_HTML_BYTES = 6 * 1024 * 1024
MAX_NEW_ITEMS = 40
TIMEOUT_SECONDS = 30
GAZETTE_ID_RE = re.compile(r"\b(CG-DL-[EW]-\d{8}-\d+)\b", re.I)
DATE_FORMATS = ("%d-%b-%Y", "%d-%B-%Y", "%Y-%m-%d", "%d/%m/%Y")
SIZE_RE = re.compile(r"\b\d+(?:\.\d+)?\s*MB\b", re.I)
RELEVANT_SUBJECT_RE = re.compile(
    r"\b(?:income[\s-]*tax|tax deducted|tax collected|TDS|TCS|GST|goods and services|"
    r"central tax|CGST|IGST|UTGST|customs|excise|tariff|anti[\s-]?dumping|"
    r"countervailing|safeguard|finance act|DTAA|double taxation|tax treaty|"
    r"inland container depot|ICD\s+at)\b",
    re.I,
)
USER_AGENT = "Exhibit-Reference-Library/1.0 (official eGazette catalogue discovery)"


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def strict_tls_context() -> ssl.SSLContext:
    """Use certifi plus official chain-building intermediates; never disable checks."""
    context = ssl.create_default_context(cafile=certifi.where())
    if EXTRA_INTERMEDIATES.exists():
        context.load_verify_locations(cafile=str(EXTRA_INTERMEDIATES))
    partial_chain = getattr(ssl, "VERIFY_X509_PARTIAL_CHAIN", 0)
    if partial_chain:
        context.verify_flags &= ~partial_chain
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    return context


class GazetteTableParser(HTMLParser):
    """Extract listing cells and explicit anchor hrefs; never synthesize PDF URLs."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[dict] = []
        self._in_row = False
        self._in_cell = False
        self._cells: list[str] = []
        self._links: list[str] = []
        self._parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attributes = dict(attrs)
        if tag == "tr":
            self._in_row = True
            self._cells = []
            self._links = []
        elif tag == "td" and self._in_row:
            self._in_cell = True
            self._parts = []
        elif tag == "a" and self._in_row:
            href = attributes.get("href")
            if href:
                self._links.append(str(href).strip())

    def handle_data(self, data: str) -> None:
        if self._in_cell and data.strip():
            self._parts.append(data.strip())

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if tag == "td" and self._in_row and self._in_cell:
            self._cells.append(re.sub(r"\s+", " ", " ".join(self._parts)).strip())
            self._parts = []
            self._in_cell = False
        elif tag == "tr" and self._in_row:
            if self._cells:
                self.rows.append({"cells": self._cells, "links": self._links})
            self._cells = []
            self._links = []
            self._in_row = False
            self._in_cell = False
            self._parts = []


def parse_date(value: str) -> str:
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(value.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    return ""


def parse_gazette_rows(html: str) -> list[dict]:
    parser = GazetteTableParser()
    parser.feed(html)
    results = []
    for parsed in parser.rows:
        cells = parsed.get("cells") or []
        joined = " ".join(cells)
        match = GAZETTE_ID_RE.search(joined)
        if not match or len(cells) < 3:
            continue
        gazette_id = match.group(1).upper()
        ministry = cells[0].strip()
        subject = cells[1].strip() if len(cells) > 1 else ""
        raw_date = cells[2].strip() if len(cells) > 2 else ""
        date = parse_date(raw_date)
        size = next((cell for cell in reversed(cells) if SIZE_RE.search(cell)), "")
        pdf_url = ""
        for href in parsed.get("links") or []:
            target = urljoin(SOURCE_URL, str(href))
            u = urlparse(target)
            if u.scheme=="https" and (u.hostname or "").lower() in {"egazette.gov.in","www.egazette.gov.in"} and u.path.lower().startswith("/writereaddata/") and u.path.lower().endswith(".pdf"):
                pdf_url = target
                break
        results.append({"ministry":ministry,"subject":subject,"raw_publication_date":raw_date,"publication_date":date,"gazette_id":gazette_id,"displayed_size_label":size,"pdf_url":pdf_url})
    return results


def is_weekly_issue_row(row: dict) -> bool:
    """Recognize multi-ministry weekly Gazette containers without classifying them as tax law."""
    gazette_id = str(row.get("gazette_id") or "").upper()
    ministry = str(row.get("ministry") or "").casefold()
    subject = str(row.get("subject") or "").casefold()
    return (
        gazette_id.startswith("CG-DL-W-")
        and "multiple" in ministry
        and "multiple subjects" in subject
    )


def is_relevant_row(row: dict) -> bool:
    # Weekly issue containers must be queued for scope review because they can
    # contain tax notifications or treaty material even when the index title is generic.
    # They remain unclassified until the full issue is inspected.
    return is_weekly_issue_row(row) or bool(RELEVANT_SUBJECT_RE.search(str(row.get("subject") or "")))


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").casefold())


def complete_manifest_record(record: dict) -> bool:
    status = str(record.get("status") or record.get("download_status") or "").casefold()
    path = record.get("path") or record.get("archive_path") or record.get("repository_path")
    size = record.get("bytes") or record.get("byte_count")
    digest = str(record.get("sha256") or "").lower()
    return (
        status in {"downloaded", "archived", "verified", "verified_runner_lfs_media"}
        and bool(path)
        and isinstance(size, int)
        and size > 0
        and bool(re.fullmatch(r"[0-9a-f]{64}", digest))
    )


def record_mentions_gazette(record: dict, gazette_id: str) -> bool:
    if str(record.get("gazette_id") or "").casefold() == gazette_id.casefold():
        return True
    fields = ("document_id", "id", "title", "path", "archive_path", "url", "final_url", "source_url")
    return normalize(gazette_id) in normalize(" ".join(str(record.get(k) or "") for k in fields))


def category_for_subject(subject: str) -> str:
    value = subject.casefold()
    if any(term in value for term in ("income tax", "income-tax", "tax deducted", "tax collected", "tds", "tcs")):
        return "income-tax"
    if any(term in value for term in ("gst", "goods and services", "central tax", "cgst", "igst", "utgst")):
        return "gst"
    if any(term in value for term in ("customs", "excise", "tariff", "inland container depot", "icd at")):
        return "customs"
    if any(term in value for term in ("anti-dumping", "antidumping", "countervailing", "safeguard")):
        return "trade-remedies"
    if any(term in value for term in ("dtaa", "double taxation", "tax treaty")):
        return "treaties"
    return "tax-law-candidate"


def candidate_from_row(row: dict, discovered_at_utc: str) -> dict:
    gazette_id = str(row["gazette_id"])
    subject = str(row.get("subject") or "").strip()
    ministry = str(row.get("ministry") or "Government of India").strip()
    date = str(row.get("publication_date") or "")
    pdf_url = str(row.get("pdf_url") or "").strip()
    resolved = bool(pdf_url)
    if is_weekly_issue_row(row):
        return {
            "document_id": f"egazette-weekly-issue-{normalize(gazette_id)}-scope-review",
            "title": f"Weekly Gazette issue {gazette_id} — multiple ministries/subjects; scope review pending",
            "publisher": "Department of Publication, Government of India",
            "document_type": "Official weekly Gazette issue candidate; constituent instruments not yet identified",
            "document_class": "official-weekly-gazette-issue-candidate-pending-scope-review",
            "category": "unclassified",
            "publication_date": date,
            "publication_date_verified": bool(date),
            "issue_date": "",
            "effective_date": "",
            "pdf_url": pdf_url,
            "source_page_url": SOURCE_URL,
            "primary_source_verified": True,
            "official_listing_verified": True,
            "official_pdf_url_resolved": resolved,
            "instrument_identity_verified": False,
            "direct_pdf_binary_verified": False,
            "collection_permission": "terms_review_pending",
            "identity_terms": [gazette_id, "Weekly", "multiple ministries", "multiple subjects"],
            "identity_groups": [],
            "is_historical_reference": False,
            "priority": "scope-review",
            "legal_status_note": "Issue-level scope-review candidate only; it is not a tax-law instrument. The official eGazette homepage labels the issue as containing multiple ministries and subjects. Do not classify it as tax law or infer constituent instrument titles/effective dates until the full issue is inspected. Queue any identified tax or treaty instruments separately.",
            "last_attempt_at_utc": "",
            "publication_date_evidence": f"Official eGazette homepage Recent Weekly Gazettes row: date={row.get('raw_publication_date') or date}; Gazette ID={gazette_id}. The homepage row does not separately expose the issue date; catalogue size is not actual binary bytes.",
            "recheck_reason": "An explicit official PDF href was resolved; the issue binary is not verified. Fetch only with strict TLS, review reproduction terms, then inspect the full issue and identify constituent instruments." if resolved else "No explicit official PDF href found; do not synthesize a URL from the Gazette ID. Resolve through the official download controls after source cooldown.",
            "gazette_id": gazette_id,
            "displayed_size_label": row.get("displayed_size_label", ""),
            "source_resolution_status": "official_weekly_issue_listing_pdf_url_resolved_binary_pending" if resolved else "official_weekly_issue_listing_verified_pdf_url_unresolved",
            "publication_time_status": "homepage publication-date label only; issue date not separately displayed; exact posting time unavailable",
            "discovered_at_utc": discovered_at_utc,
            "queued_at_utc": discovered_at_utc,
            "issue_scope_review_required": True,
            "next_action": "Resolve the exact official issue PDF URL and inspect the full issue under applicable terms; queue any tax-law or treaty instruments separately."
        }
    return {
        "document_id": f"egazette-live-{normalize(gazette_id)}-candidate",
        "title": f"Gazette ID {gazette_id} — {ministry}: {subject or 'subject unavailable'} (instrument identity pending PDF)",
        "publisher": f"{ministry}, Government of India",
        "document_type": "Official Gazette candidate; exact instrument and legal effect pending PDF identity",
        "document_class": "official-gazette-candidate-pending-identity",
        "category": category_for_subject(subject),
        "publication_date": date,
        "publication_date_verified": bool(date),
        "issue_date": "",
        "effective_date": "",
        "pdf_url": pdf_url,
        "source_page_url": SOURCE_URL,
        "primary_source_verified": True,
        "official_listing_verified": True,
        "official_pdf_url_resolved": resolved,
        "instrument_identity_verified": False,
        "direct_pdf_binary_verified": False,
        "collection_permission": "public_official_document",
        "identity_terms": [gazette_id, ministry, subject],
        "identity_groups": [],
        "is_historical_reference": False,
        "priority": "recent-official-release",
        "legal_status_note": "Official eGazette listing metadata only; exact title, instrument number, statutory authority, operative text and effective date remain unverified until the official PDF is fetched and first-page identity is matched. Do not infer law from a catalogue title.",
        "last_attempt_at_utc": "",
        "publication_date_evidence": f"Official eGazette listing row: ministry={ministry}; subject={subject}; date={row.get('raw_publication_date') or date}; Gazette ID={gazette_id}. Catalogue size is not actual binary bytes.",
        "recheck_reason": "An explicit official PDF href was resolved; the binary is not verified. Fetch only with strict TLS, then validate %PDF-, first page, final URL, actual bytes, SHA-256 and LFS pointer." if resolved else "No explicit official PDF href found; do not synthesize a URL from the Gazette ID.",
        "gazette_id": gazette_id,
        "displayed_size_label": row.get("displayed_size_label",""),
        "source_resolution_status": "official_listing_and_pdf_url_resolved_binary_pending" if resolved else "official_catalogue_verified_direct_pdf_unresolved",
        "publication_time_status": "listing date only; exact posting time unavailable",
        "discovered_at_utc": discovered_at_utc,
        "queued_at_utc": discovered_at_utc,
    }


def select_new_candidates(rows: list[dict], queue_docs: list[dict], manifest_docs: list[dict], now: str) -> tuple[list[dict], dict]:
    queued_ids = {str(d.get("document_id") or "") for d in queue_docs if isinstance(d, dict)}
    queued_gazette_ids = {str(d.get("gazette_id") or "").casefold() for d in queue_docs if isinstance(d, dict)}
    relevant = [row for row in rows if is_relevant_row(row)]
    added: list[dict] = []
    skipped_queued = 0
    skipped_archived = 0
    seen: set[str] = set()
    for row in relevant:
        gazette_id = str(row.get("gazette_id") or "")
        normalized_id = normalize(gazette_id)
        if not gazette_id or normalized_id in seen:
            continue
        seen.add(normalized_id)
        if gazette_id.casefold() in queued_gazette_ids or any(normalized_id in normalize(did) for did in queued_ids):
            skipped_queued += 1
            continue
        if any(complete_manifest_record(r) and record_mentions_gazette(r, gazette_id) for r in manifest_docs if isinstance(r, dict)):
            skipped_archived += 1
            continue
        added.append(candidate_from_row(row, now))
        if len(added) >= MAX_NEW_ITEMS:
            break
    return added, {
        "rows_seen": len(rows),
        "relevant_rows": len(relevant),
        "new_candidates": len(added),
        "skipped_already_queued": skipped_queued,
        "skipped_already_archived": skipped_archived,
    }


def fetch_live_html() -> tuple[str, str, int]:
    request = Request(
        SOURCE_URL,
        headers={"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"},
    )
    with urlopen(request, context=strict_tls_context(), timeout=TIMEOUT_SECONDS) as response:
        final_url = response.geturl()
        parsed = urlparse(final_url)
        if parsed.scheme != "https" or (parsed.hostname or "").lower() not in ALLOWED_HOSTS:
            raise RuntimeError(f"eGazette redirected to a non-approved URL: {final_url}")
        body = response.read(MAX_HTML_BYTES + 1)
        if len(body) > MAX_HTML_BYTES:
            raise RuntimeError(f"eGazette HTML exceeded {MAX_HTML_BYTES} bytes")
        charset = response.headers.get_content_charset() or "utf-8"
        html = body.decode(charset, errors="replace")
        if not any(marker in html.casefold() for marker in ("recent extra ordinary gazettes", "recent extraordinary gazettes", "government gazettes")):
            raise RuntimeError("Official eGazette response did not contain expected listing markers")
        return html, final_url, len(body)


def utf8_byte_length(value: str) -> int:
    return len(value.encode("utf-8"))


def write_queue(queue: dict) -> None:
    write_queue_json(QUEUE_PATH, queue)


def emit_summary(summary: dict) -> None:
    rendered = [
        "### Live eGazette discovery",
        f"- Status: {summary.get('status')}",
        f"- Official listing rows parsed: {summary.get('rows_seen', 0)}",
        f"- Relevant rows: {summary.get('relevant_rows', 0)}",
        f"- New candidates queued: {summary.get('new_candidates', 0)}",
        f"- Skipped because already queued: {summary.get('skipped_already_queued', 0)}",
        f"- Skipped because complete in manifest: {summary.get('skipped_already_archived', 0)}",
        f"- TLS verification: {summary.get('tls_verification', 'not established')}",
        f"- Final official URL: {summary.get('final_url', 'unavailable')}",
    ]
    if summary.get("error"):
        rendered.append(f"- Error: {summary['error']}")
    block = "\n".join(rendered) + "\n"
    print(block)
    summary_path = Path(os.environ.get("GITHUB_STEP_SUMMARY", "/nonexistent"))
    if summary_path.exists():
        with summary_path.open("a", encoding="utf-8") as handle:
            handle.write(block + "\n")


def active_manual_source_cooldown(queue: dict, now: datetime | None = None) -> dict | None:
    now = now or datetime.now(timezone.utc)
    cooldowns = queue.get("manual_source_cooldowns") or {}
    if not isinstance(cooldowns, dict):
        return None
    for host in ("egazette.gov.in", "www.egazette.gov.in"):
        record = cooldowns.get(host)
        if not isinstance(record, dict):
            continue
        until = parse_utc(record.get("until_utc"))
        if until is not None and until > now:
            return {"host":host,"until_utc":str(record.get("until_utc") or ""),"reason":str(record.get("reason") or "manual source cooldown")}
    return None


def main() -> int:
    now_dt = datetime.now(timezone.utc)
    now = now_dt.replace(microsecond=0).isoformat().replace("+00:00", "Z")
    queue = None
    try:
        queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        queue_docs = queue.get("documents", [])
        manifest_docs = manifest.get("documents", [])
        if not isinstance(queue_docs, list) or not isinstance(manifest_docs, list):
            raise RuntimeError("Queue or manifest documents field is not a list")
        manual = active_manual_source_cooldown(queue, now_dt)
        active = active_source_cooldowns(manifest, now_dt)
        derived = next((active[h] for h in ("egazette.gov.in","www.egazette.gov.in") if h in active), None)
        cooldown = manual or ({"host":"egazette.gov.in","until_utc":derived["until_utc"],"reason":derived["reason"]} if derived else None)
        if cooldown:
            emit_summary({"status":"skipped_source_cooldown","checked_at_utc":now,"source_url":SOURCE_URL,"tls_verification":"strict_verified_tls","source_cooldown_host":cooldown["host"],"source_cooldown_until_utc":cooldown["until_utc"],"source_cooldown_reason":cooldown["reason"],"new_candidates":0,"direct_pdf_urls_resolved":0,"direct_pdf_binaries_verified":0,"note":"eGazette was not contacted during cooldown; other official-source discovery must continue."})
            return 0
        html, final_url, byte_count = fetch_live_html()
        rows = parse_gazette_rows(html)
        candidates, counts = select_new_candidates(rows, queue_docs, manifest_docs, now)
        summary = {"status":"checked","checked_at_utc":now,"source_url":SOURCE_URL,"final_url":final_url,"http_body_bytes":byte_count,"tls_verification":"strict_verified_tls","direct_pdf_urls_resolved":sum(1 for x in candidates if x.get("official_pdf_url_resolved")),"direct_pdf_binaries_verified":0,**counts}
        if candidates:
            queue_docs.extend(candidates)
            queue["documents"] = queue_docs
            queue["updated_at_utc"] = now
            queue["live_gazette_discovery_summary"] = {**summary,"new_candidate_ids":[x["document_id"] for x in candidates],"note":"Explicit official listing links only; resolved URL is not a verified PDF binary."}
            write_queue(queue)
        emit_summary(summary)
        return 0
    except (HTTPError, URLError, ssl.SSLError, TimeoutError, OSError, ValueError, RuntimeError) as exc:
        error = f"{type(exc).__name__}: {str(exc)[:400]}"
        hours = cooldown_hours_for_error(error)
        summary = {"status":"source_unavailable_or_parse_failed","checked_at_utc":now,"source_url":SOURCE_URL,"tls_verification":"strict verification enabled; connection not established","error":error,"new_candidates":0,"direct_pdf_urls_resolved":0,"direct_pdf_binaries_verified":0}
        if isinstance(queue,dict) and hours:
            until_dt=now_dt+timedelta(hours=hours)
            until_utc=until_dt.replace(microsecond=0).isoformat().replace("+00:00","Z")
            cooldowns=queue.setdefault("manual_source_cooldowns",{})
            if not isinstance(cooldowns,dict):
                cooldowns={}
                queue["manual_source_cooldowns"]=cooldowns
            for host in ("egazette.gov.in","www.egazette.gov.in"):
                cooldowns[host]={"until_utc":until_utc,"observed_at_utc":now,"cooldown_hours":hours,"reason":error,"source_access_method":"GitHub Actions listing discovery; strict TLS","tls_verification":"enabled"}
            queue["updated_at_utc"]=now
            queue["live_gazette_discovery_summary"]={**summary,"source_cooldown_until_utc":until_utc,"source_cooldown_hours":hours}
            write_queue(queue)
            summary["source_cooldown_until_utc"]=until_utc
        emit_summary(summary)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
