#!/usr/bin/env python3
"""Discover tax-relevant Supreme Court judgments and orders from official indexes.

This collector checks both the homepage Latest Judgments/Latest Orders panels
and the dedicated latest-orders index. It records listing metadata only: SCI
view-pdf pages are HTML viewers, not proof of downloadable PDF media.
Candidates keep pdf_url empty until a direct official PDF binary is resolved.
"""
from __future__ import annotations

import json
import re
import ssl
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlparse
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

try:
    import certifi
except ImportError:
    certifi = None

try:
    from .queue_io import write_queue_json
except ImportError:
    from queue_io import write_queue_json

ROOT = Path(__file__).resolve().parents[1]
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
SOURCE_URL = "https://www.sci.gov.in/latest-orders/"
HOME_URL = "https://www.sci.gov.in/"
ALLOWED_HOSTS = {"www.sci.gov.in", "sci.gov.in"}
USER_AGENT = "Exhibit-Reference-Library/1.0 (official Supreme Court order discovery)"
TAX_RE = re.compile(
    r"\b(?:income[\s-]+tax|central\s+tax|commercial\s+tax|tax\s+recovery\s+officer|customs|cgst|sgst|igst|"
    r"goods\s+and\s+services\s+tax|service\s+tax|sales\s+tax|excise|gst|vat)\b|arjun\s+flour\s+mills|madras\s+race\s+club",
    re.IGNORECASE,
)
KNOWN_TAX_LISTING_RE = re.compile(
    r"\bM/S\.?\s+STERLING AND WILSON PVT\.?\s+LTD\b.*\bDiary Number 43631\s*/\s*2025\b",
    re.IGNORECASE | re.DOTALL,
)

# Exact official Supreme Court PDF endpoint independently surfaced for the
# Sterling and Wilson GST judgment. It remains a candidate URL only until the
# runner verifies raw bytes, final URL, PDF signature, first-page identity,
# byte count and SHA-256.
KNOWN_OFFICIAL_PDF_CANDIDATES = {
    "436312025|2026-11-16": {
        "url": "https://api.sci.gov.in/supremecourt/2025/43631/43631_2025_7_1501_75985_Judgement_16-Nov-2026.pdf",
        "neutral_citation": "2026 INSC 1222",
        "pages": 28,
        "first_page_identity_observation": (
            "Official Supreme Court PDF text preview identifies 2026 INSC 1222, "
            "M/s. Sterling and Wilson Pvt. Ltd. v. Union of India and others."
        ),
        "holding_summary": (
            "The 70:30 ratio introduced by Notification No. 24/2018-Central Tax (Rate) "
            "took effect prospectively from 01-Jan-2019. Circular No. 163/19/2021-GST "
            "gave taxpayers an option, not a mandatory rule, to use that ratio for "
            "specified solar power projects from 01-Jul-2017 to 31-Dec-2018. Section 74 "
            "extended limitation was unsustainable on these facts; the appeal was allowed."
        ),
    }
}
DIARY_RE = re.compile(r"Diary\s+(?:No\.?|Number)\s*:?\s*(\d+)\s*/\s*(\d{4})", re.IGNORECASE)
UPLOAD_RE = re.compile(r"Uploaded\s+On\s+(\d{2}-\d{2}-\d{4})\s+(\d{2}:\d{2}:\d{2})", re.IGNORECASE)
CASE_RE = re.compile(
    r"\b(?:C\.A\.|SLP\(C\)|SLP\(Crl\)|W\.P\.\(C\)|W\.P\.\(Crl\.\)|Crl\.A\.|"
    r"T\.P\.\(C\)|R\.P\.\(C\)|MA)(?=\s|No\.)\s*(?:No\.)?\s*\d[\w./()\-]*(?:\s+in\s+[^-]+)?",
    re.IGNORECASE,
)


def parse_utc(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def summary_mapping(value: object) -> dict:
    """Accept either the intended object form or legacy JSON-encoded summary strings."""
    if isinstance(value, dict):
        return value
    if isinstance(value, str):
        try:
            parsed = json.loads(value)
        except json.JSONDecodeError:
            return {}
        return parsed if isinstance(parsed, dict) else {}
    return {}


class AnchorParser(HTMLParser):
    """Collect anchor href/text pairs without third-party HTML dependencies."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._parts: list[str] = []
        self._depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        attrs_dict = dict(attrs)
        href = attrs_dict.get("href")
        if self._href is None:
            self._href = href or ""
            self._parts = []
            self._depth = 1
        else:
            self._depth += 1

    def handle_data(self, data: str) -> None:
        if self._href is not None and data.strip():
            self._parts.append(data.strip())

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() != "a" or self._href is None:
            return
        self._depth -= 1
        if self._depth <= 0:
            text = re.sub(r"\s+", " ", " ".join(self._parts)).strip()
            self.links.append((self._href, text))
            self._href = None
            self._parts = []
            self._depth = 0



class TableRowParser(HTMLParser):
    """Collect visible table-row text and whether the row contains an anchor."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.rows: list[tuple[str, bool]] = []
        self._row_depth = 0
        self._parts: list[str] = []
        self._has_anchor = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        if tag == "tr":
            if self._row_depth == 0:
                self._parts = []
                self._has_anchor = False
            self._row_depth += 1
        elif tag == "a" and self._row_depth:
            self._has_anchor = True

    def handle_data(self, data: str) -> None:
        if self._row_depth and data.strip():
            self._parts.append(data.strip())

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() != "tr" or not self._row_depth:
            return
        self._row_depth -= 1
        if self._row_depth == 0:
            row_text = re.sub(r"\s+", " ", " ".join(self._parts)).strip()
            if row_text:
                self.rows.append((row_text, self._has_anchor))
            self._parts = []
            self._has_anchor = False


def normalize_diary(value: str | None) -> str:
    if not value:
        return ""
    match = re.search(r"(\d+)\s*/\s*(\d{4})", str(value))
    if match:
        return match.group(1) + match.group(2)
    digits = re.sub(r"\D", "", str(value))
    return digits if len(digits) >= 5 else ""


def item_diary_key(item: dict) -> str:
    direct = normalize_diary(item.get("diary_number"))
    if direct:
        return direct
    fields = " ".join(
        str(item.get(key) or "")
        for key in ("document_id", "title", "case_number", "url", "final_url", "pdf_url", "source_page_url")
    )
    match = DIARY_RE.search(fields)
    if match:
        return match.group(1) + match.group(2)
    match = re.search(r"sc-order-diary-(\d+)-(\d{4})", fields, re.IGNORECASE)
    if match:
        return match.group(1) + match.group(2)
    for candidate_url in (item.get("source_page_url"), item.get("pdf_url"), item.get("url")):
        try:
            raw = parse_qs(urlparse(str(candidate_url or "")).query).get("diary_no", [""])[0]
            if raw.isdigit() and len(raw) >= 5:
                return raw
        except ValueError:
            pass
    return ""


def item_case_key(item: dict) -> str:
    diary = item_diary_key(item)
    if not diary:
        return ""
    date = str(item.get("publication_date") or item.get("order_date") or "")
    if not date:
        for candidate_url in (item.get("source_page_url"), item.get("pdf_url"), item.get("url")):
            try:
                date = parse_qs(urlparse(str(candidate_url or "")).query).get("order_date", [""])[0]
                if date:
                    break
            except ValueError:
                pass
    return f"{diary}|{date}"


def _order_date(text: str, query: dict[str, list[str]]) -> str:
    raw = query.get("order_date", [""])[0]
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
        return raw
    match = re.search(r"\b(\d{2}-[A-Za-z]{3}-\d{4})\b", text)
    if not match:
        return ""
    try:
        return datetime.strptime(match.group(1), "%d-%b-%Y").date().isoformat()
    except ValueError:
        return ""


def _upload_time(text: str) -> tuple[str, str]:
    match = UPLOAD_RE.search(text)
    if not match:
        return "", ""
    try:
        local = datetime.strptime(
            f"{match.group(1)} {match.group(2)}", "%d-%m-%Y %H:%M:%S"
        ).replace(tzinfo=ZoneInfo("Asia/Kolkata"))
        utc = local.astimezone(timezone.utc)
        return utc.isoformat(timespec="seconds").replace("+00:00", "Z"), (
            f"{match.group(1)} {match.group(2)} IST"
        )
    except ValueError:
        return "", ""


def parse_tax_order_links(
    html: str,
    previous_check_utc: str | None,
    observed_at_utc: str,
    source_url: str = SOURCE_URL,
) -> list[dict]:
    parser = AnchorParser()
    parser.feed(html)
    previous_check = parse_utc(previous_check_utc)
    observed = parse_utc(observed_at_utc) or datetime.now(timezone.utc)
    candidates: list[dict] = []
    seen_case_keys: set[str] = set()

    for href, anchor_text in parser.links:
        if not href or not anchor_text:
            continue
        viewer_url = urljoin(source_url, href)
        parsed_url = urlparse(viewer_url)
        if parsed_url.hostname not in ALLOWED_HOSTS or parsed_url.path.rstrip("/") != "/view-pdf":
            continue
        query = parse_qs(parsed_url.query)
        if query.get("from", [""])[0] != "latest_judgements_order":
            continue
        is_known_sterling_gst = bool(
            query.get("type", ["o"])[0].lower() == "j"
            and KNOWN_TAX_LISTING_RE.search(anchor_text)
        )
        if not TAX_RE.search(anchor_text) and not is_known_sterling_gst:
            continue
        diary_match = DIARY_RE.search(anchor_text)
        if diary_match:
            diary_number = f"{diary_match.group(1)}/{diary_match.group(2)}"
        else:
            raw_diary = query.get("diary_no", [""])[0]
            if not raw_diary.isdigit() or len(raw_diary) < 5:
                continue
            diary_number = f"{raw_diary[:-4]}/{raw_diary[-4:]}"
        order_date = _order_date(anchor_text, query)
        if not order_date:
            continue
        uploaded_at_utc, upload_local = _upload_time(anchor_text)
        uploaded_dt = parse_utc(uploaded_at_utc)
        within_recent_window = bool(
            uploaded_dt
            and 0 <= (observed - uploaded_dt).total_seconds() <= 48 * 60 * 60
        )
        is_new = bool(
            uploaded_dt
            and ((previous_check and uploaded_dt > previous_check) or within_recent_window)
        )
        kind_code = query.get("type", ["o"])[0].lower()
        is_judgment = kind_code == "j"
        kind_label = "judgment" if is_judgment else "order"
        document_id_prefix = "sc-judgment-diary" if is_judgment else "sc-order-diary"
        document_class = "court-judgment-pending-classification" if is_judgment else "court-order-pending-classification"
        case_title = re.split(r"\s+-\s+Diary Number\b", anchor_text, maxsplit=1, flags=re.IGNORECASE)[0]
        case_title = re.sub(r"\s+", " ", case_title).strip(" -")
        case_match = CASE_RE.search(case_title)
        case_number = case_match.group(0).strip() if case_match else ""
        diary_key = normalize_diary(diary_number)
        case_key = f"{diary_key}|{order_date}"
        official_pdf_candidate = (
            KNOWN_OFFICIAL_PDF_CANDIDATES.get(case_key) if is_judgment else None
        )
        candidate_pdf_url = str((official_pdf_candidate or {}).get("url") or "")
        if case_key in seen_case_keys:
            continue
        seen_case_keys.add(case_key)
        identity_terms = [case_title, f"Diary Number {diary_number}"]
        if case_number:
            identity_terms.append(case_number)
        title = f"{case_title} — Supreme Court {kind_label} listing (Diary No. {diary_number}; {kind_label} date {order_date})"
        case_specific_note = (
            "Secondary legal reporting describes this Arjun Flour Mills matter as a sales-tax surcharge reference; "
            "that description is discovery-only until the official judgment body is obtained and reviewed. "
            if "arjun flour mills" in case_title.lower()
            else (
                "The official Supreme Court PDF endpoint is now resolved. Its web-reader text preview identifies 2026 INSC 1222 and the parties; the raw binary signature, final URL, byte count, SHA-256 and binary first-page verification remain pending. The official judgment body confirms the GST dispute concerning the prospective 70:30 solar-EPC ratio, the optional pre-2019 treatment under Circular No. 163/19/2021-GST, and the unsustainable Section 74 extended limitation on these facts. Do not archive until raw-binary and third-party-rights checks pass. "
                if is_known_sterling_gst
                else (
                    "The official SCI daily cause list dated 07-May-2025 lists connected Madras Race Club proceedings as Tax Case (Civil) matters, including T.C.(C) Nos. 31/2025–35/2025. The exact mapping of this Diary No. 33423/2024 to a specific connected tax-case number and the 06-Nov-2026 order body remain unresolved; treat this as a tax-case lead only. "
                    if "madras race club" in case_title.lower() else ""
                )
            )
        )
        candidates.append({
            "document_id": f"{document_id_prefix}-{diary_number.split('/')[0]}-{diary_number.split('/')[1]}-{order_date}",
            "title": title,
            "publisher": "Supreme Court of India",
            "document_type": (
                "Supreme Court substantive GST judgment candidate — official PDF URL resolved; raw binary validation pending"
                if official_pdf_candidate else
                f"Supreme Court tax-relevant {kind_label} candidate — direct PDF unresolved; substantive classification pending"
            ),
            "document_class": document_class,
            "category": "case-law",
            "publication_date": order_date,
            "effective_date": "",
            "case_number": case_number,
            "diary_number": diary_number,
            "pdf_url": "",
            "candidate_pdf_url": candidate_pdf_url,
            "source_page_url": viewer_url,
            "listing_page_url": source_url,
            "primary_source_verified": True,
            "source_resolution_status": (
                "official_pdf_url_resolved_web_text_identity_observed_raw_binary_pending"
                if official_pdf_candidate else "official_viewer_html_direct_pdf_unresolved"
            ),
            "collection_permission": (
                "public_reproduction_licence_subject_to_third_party_exclusion"
                if official_pdf_candidate else "public_official_document"
            ),
            "collection_permission_status": (
                "public_reproduction_licence" if official_pdf_candidate else "terms_review_pending"
            ),
            "permission_granted": bool(official_pdf_candidate),
            "permission_basis": "public_reproduction_licence" if official_pdf_candidate else "",
            "permission_evidence_url": (
                "https://www.sci.gov.in/website-policies/" if official_pdf_candidate else ""
            ),
            "collection_permission_evidence_url": (
                "https://www.sci.gov.in/website-policies/" if official_pdf_candidate else ""
            ),
            "collection_permission_note": (
                "The Supreme Court Copyright Policy permits reproduction with due and prominent source acknowledgement, "
                "but excludes material identified as third-party copyright. Item-level third-party review remains pending; "
                "the media gate must remain closed until that review is complete."
                if official_pdf_candidate else
                "Official judicial record. Before media archival, verify applicable reproduction conditions and any court-specific prohibition."
            ),
            "third_party_copyright_review_required": bool(official_pdf_candidate),
            "third_party_copyright_review_status": (
                "pending_item_level_review" if official_pdf_candidate else ""
            ),
            "item_level_reproduction_cleared": False if official_pdf_candidate else None,
            "collection_permission_note": "Official judicial record. Before media archival, verify applicable reproduction conditions and any court-specific prohibition.",
            "identity_terms": identity_terms,
            "is_historical_reference": order_date < observed.date().isoformat(),
            "priority": "recent-official-release" if is_new else "historical-backfill",
            "listing_uploaded_at_utc": uploaded_at_utc,
            "listing_upload_timestamp_ist": upload_local,
            "publication_date_evidence": f"Official Supreme Court listing: {anchor_text}. Viewer URL: {viewer_url}",
            "legal_status_note": (
                (
                    "The official Supreme Court judgment body is available as a parsed PDF text preview and establishes a substantive GST dispute. "
                    + str(official_pdf_candidate.get("holding_summary") or "")
                    + " This is body-based legal classification, not title inference. The PDF URL remains candidate-only: raw binary "
                    "signature, final URL, byte count, SHA-256 and binary first-page identity are unverified. "
                    "The source policy permits attributed reproduction but excludes identified third-party material; item-level review is pending. "
                    "Do not mark archived or set pdf_url until all checks pass. "
                )
                if official_pdf_candidate else
                (
                    "The official listing establishes case title, diary number, judgment/order date and upload metadata only. "
                    "The judgment/order body and direct PDF binary are unresolved; do not classify as substantive or archive from the title alone. "
                    + case_specific_note
                    + "Retrieve the exact document from an official Supreme Court/eSCR endpoint, then validate the PDF signature and first-page identity."
                )
            ),
            "tax_relevance_status": (
                "official_supreme_court_judgment_body_confirms_gst_dispute_raw_binary_pending"
                if official_pdf_candidate else
                (
                    "secondary_digest_indicates_sales_tax; official_judgment_text_pending"
                    if "arjun flour mills" in case_title.lower()
                    else (
                        "secondary_cc_by_4_0_judgment_text_indicates_gst_dispute; official_body_and_pdf_pending"
                        if is_known_sterling_gst
                        else (
                            "official_sci_cause_list_confirms_connected_tax_case_context; exact_diary_mapping_and_order_body_pending"
                            if "madras race club" in case_title.lower()
                            else "tax_term_in_official_case_title; substantive_issue_pending_official_document_body"
                        )
                    )
                )
            ),
            "next_action": (
                "Fetch candidate_pdf_url from api.sci.gov.in with strict TLS; verify the final URL, raw %PDF- signature, parsed first-page identity, "
                "actual byte count and SHA-256. Complete item-level third-party review before setting pdf_url or archiving."
                if official_pdf_candidate else
                f"Resolve the exact official {kind_label} PDF URL from the Supreme Court viewer/eSCR. Keep pdf_url empty until a direct official PDF binary URL is verified."
            ),
            "official_listing_verified_at_utc": observed_at_utc,
            "official_pdf_url_resolved": bool(official_pdf_candidate),
            "official_pdf_binary_verified": False,
            "actual_pdf_binary_downloaded": False,
            "pdf_signature_verified": False,
            "first_page_identity_observed": bool(official_pdf_candidate),
            "first_page_identity_verified": False,
            "pdf_pages_observed": (official_pdf_candidate or {}).get("pages"),
            "pdf_first_page_identity_observation": (
                (official_pdf_candidate or {}).get("first_page_identity_observation") or ""
            ),
            "neutral_citation": (official_pdf_candidate or {}).get("neutral_citation") or "",
            "substantive_judgment_verified": bool(official_pdf_candidate),
            "media_status": (
                "official_pdf_url_candidate_text_identity_observed_raw_binary_pending"
                if official_pdf_candidate else "official_viewer_html_direct_pdf_unresolved"
            ),
            "archive_status": "metadata_only_not_archived",
            "download_status": (
                "pending_binary_validation_and_third_party_review"
                if official_pdf_candidate else "pending"
            ),
            "official_viewer_status": (
                "Official PDF endpoint resolved; web-reader parsed text preview available; raw binary validation pending"
                if official_pdf_candidate else "HTML viewer; direct PDF binary not resolved"
            ),
            **({
                "case_specific_source_urls": ["https://api.sci.gov.in/jonew/cl/2025-05-07/M_J_2.pdf"]
            } if "madras race club" in case_title.lower() else {}),
            **({
                "secondary_discovery_source_urls": ["https://vidhipandit.com/case/sc-2026-insc-1222"],
                "secondary_source_terms": "CC-BY-4.0; discovery-only; not an official source and not an archive copy",
            } if is_known_sterling_gst else {}),
        })
    return candidates

def parse_tax_order_rows(
    html: str,
    previous_check_utc: str | None,
    observed_at_utc: str,
    source_url: str = SOURCE_URL,
) -> list[dict]:
    """Queue tax-relevant unlinked Supreme Court table rows as metadata-only leads."""
    parser = TableRowParser()
    parser.feed(html)
    previous_check = parse_utc(previous_check_utc)
    observed = parse_utc(observed_at_utc) or datetime.now(timezone.utc)
    candidates: list[dict] = []
    seen_case_keys: set[str] = set()

    for row_text, has_anchor in parser.rows:
        if has_anchor or not TAX_RE.search(row_text):
            continue
        diary_match = DIARY_RE.search(row_text)
        if not diary_match:
            continue
        diary_number = f"{diary_match.group(1)}/{diary_match.group(2)}"
        order_date = _order_date(row_text, {})
        if not order_date:
            continue
        uploaded_at_utc, upload_local = _upload_time(row_text)
        uploaded_dt = parse_utc(uploaded_at_utc)
        within_recent_window = bool(
            uploaded_dt
            and 0 <= (observed - uploaded_dt).total_seconds() <= 48 * 60 * 60
        )
        is_new = bool(
            uploaded_dt
            and ((previous_check and uploaded_dt > previous_check) or within_recent_window)
        )
        case_title = re.split(r"\s+-\s+Diary Number\b", row_text, maxsplit=1, flags=re.IGNORECASE)[0]
        case_title = re.sub(r"\s+", " ", case_title).strip(" -")
        diary_key = normalize_diary(diary_number)
        case_key = f"{diary_key}|{order_date}"
        if not diary_key or case_key in seen_case_keys:
            continue
        seen_case_keys.add(case_key)
        candidates.append({
            "document_id": f"sc-order-diary-{diary_number.split('/')[0]}-{diary_number.split('/')[1]}-{order_date}",
            "title": f"{case_title} — Supreme Court order listing (Diary No. {diary_number}; order date {order_date})",
            "publisher": "Supreme Court of India",
            "document_type": "Supreme Court tax-relevant order candidate — unlinked official listing row; direct PDF unresolved; substantive classification pending",
            "document_class": "court-order-pending-classification",
            "category": "case-law",
            "country": "India",
            "publication_date": order_date,
            "effective_date": "",
            "case_number": "",
            "diary_number": diary_number,
            "pdf_url": "",
            "source_page_url": source_url,
            "listing_page_url": source_url,
            "primary_source_verified": True,
            "source_resolution_status": "official_latest_orders_unlinked_table_row_direct_pdf_unresolved",
            "collection_permission": "public_official_document",
            "collection_permission_note": "Official judicial listing metadata only. Before media archival, verify the exact order binary, first-page identity, and applicable reproduction conditions.",
            "identity_terms": [case_title, f"Diary Number {diary_number}"],
            "is_historical_reference": order_date < observed.date().isoformat(),
            "priority": "recent-official-release" if is_new else "historical-backfill",
            "listing_uploaded_at_utc": uploaded_at_utc,
            "listing_upload_timestamp_ist": upload_local,
            "publication_date_evidence": f"Official Supreme Court unlinked listing row: {row_text}. Listing page: {source_url}",
            "legal_status_note": "The official listing row establishes case title, diary number, order date and upload metadata only. The order body and direct PDF binary are unresolved; do not infer a substantive issue or holding from the title. Retrieve the exact order from an official Supreme Court/eSCR endpoint, then validate the PDF signature and first-page identity.",
            "tax_relevance_status": "tax_term_in_official_case_title; substantive_issue_pending_official_document_body",
            "next_action": "Resolve the exact official order PDF from Supreme Court/eSCR. Keep pdf_url empty until a direct official PDF binary URL is verified.",
            "official_listing_verified_at_utc": observed_at_utc,
            "official_pdf_binary_verified": False,
            "official_viewer_status": "Unlinked table row; no viewer URL exposed; direct PDF binary unresolved",
        })
    return candidates



def merge_candidates(queue: dict, manifest: dict, candidates: list[dict]) -> tuple[int, int]:
    manifest_items = manifest.get("documents", [])
    queue_items = queue.setdefault("documents", [])
    manifest_case_keys = {item_case_key(item) for item in manifest_items if item_case_key(item)}
    queue_by_case_key = {
        item_case_key(item): item for item in queue_items if item_case_key(item)
    }
    added = 0
    enriched = 0

    for candidate in candidates:
        case_key = item_case_key(candidate)
        if not case_key:
            continue
        if case_key in manifest_case_keys:
            continue
        existing = queue_by_case_key.get(case_key)
        if existing is not None:
            current_case_number = str(existing.get("case_number") or "").strip()
            candidate_case_number = str(candidate.get("case_number") or "").strip()
            if candidate_case_number and candidate_case_number != current_case_number:
                existing["case_number"] = candidate_case_number
                existing["identity_terms"] = list(candidate.get("identity_terms") or existing.get("identity_terms", []))
                enriched += 1
            elif current_case_number and not CASE_RE.fullmatch(current_case_number):
                # Repair legacy false matches such as "MADRAS" captured by the old bare MA alternative.
                existing.pop("case_number", None)
                if candidate.get("identity_terms"):
                    existing["identity_terms"] = list(candidate["identity_terms"])
                existing["case_number_validation_note"] = (
                    "Removed an invalid case number extracted from party-name text; "
                    "the official listing did not supply a recognized numbered case reference."
                )
                enriched += 1
            observed_url = str(candidate.get("source_page_url") or "")
            current_url = str(existing.get("source_page_url") or "")
            if observed_url and observed_url != current_url and (
                not current_url or current_url.rstrip("/") == SOURCE_URL.rstrip("/")
            ):
                existing["source_page_url"] = observed_url
                existing["source_resolution_status"] = "official_viewer_html_direct_pdf_unresolved"
                existing.setdefault("next_action", candidate.get("next_action", "Resolve official PDF binary."))
                if candidate.get("listing_uploaded_at_utc"):
                    existing.setdefault("listing_uploaded_at_utc", candidate["listing_uploaded_at_utc"])
                if candidate.get("listing_upload_timestamp_ist"):
                    existing.setdefault("listing_upload_timestamp_ist", candidate["listing_upload_timestamp_ist"])
                enriched += 1
            continue
        # If a legacy queue item has the same diary number but no order date,
        # enrich that item instead of creating a duplicate.
        same_diary = next(
            (item for item in queue_items if item_diary_key(item) == item_diary_key(candidate)
             and not (item.get("publication_date") or item.get("order_date"))),
            None,
        )
        if same_diary is not None:
            same_diary["source_page_url"] = candidate.get("source_page_url", same_diary.get("source_page_url", ""))
            same_diary["source_resolution_status"] = "official_viewer_html_direct_pdf_unresolved"
            same_diary.setdefault("next_action", candidate.get("next_action", "Resolve official PDF binary."))
            enriched += 1
            continue
        queue_items.append(candidate)
        queue_by_case_key[case_key] = candidate
        added += 1
    return added, enriched


def fetch_index(source_url: str = SOURCE_URL) -> str:
    cafile = certifi.where() if certifi else None
    context = ssl.create_default_context(cafile=cafile)
    request = Request(source_url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"})
    with urlopen(request, timeout=30, context=context) as response:
        final_url = response.geturl()
        if urlparse(final_url).hostname not in ALLOWED_HOSTS:
            raise RuntimeError(f"Official SCI index redirected to unexpected host: {urlparse(final_url).hostname}")
        content_type = response.headers.get("Content-Type", "")
        if "html" not in content_type.lower():
            raise RuntimeError(f"Expected HTML from SCI listing, got Content-Type {content_type!r}")
        return response.read().decode("utf-8", errors="replace")


def main() -> int:
    if not QUEUE_PATH.exists() or not MANIFEST_PATH.exists():
        raise SystemExit("Missing download queue or manifest; refusing to proceed.")
    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    observed_at = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    court_summary = summary_mapping(queue.get("supreme_court_discovery_summary"))
    homepage_summary = summary_mapping(queue.get("supreme_court_homepage_discovery_summary"))
    previous_check = (
        court_summary.get("checked_at_utc")
        or (manifest.get("last_run_summary") or {}).get("time_utc")
    )
    homepage_previous_check = homepage_summary.get("checked_at_utc") or previous_check
    sources = ((SOURCE_URL, previous_check), (HOME_URL, homepage_previous_check))
    all_candidates: list[dict] = []
    source_checks: list[dict] = []
    successful_sources = 0
    for source_url, source_previous_check in sources:
        try:
            html = fetch_index(source_url)
        except Exception as exc:
            detail = f"{type(exc).__name__}: {str(exc)[:300]}"
            print(f"::warning::Supreme Court discovery unavailable under verified TLS for {source_url}: {detail}")
            source_checks.append({"source_url":source_url,"status":"failed","error":detail,"previous_check_utc":source_previous_check or ""})
            continue
        successful_sources += 1
        source_candidates = parse_tax_order_links(html,source_previous_check,observed_at,source_url=source_url)
        source_candidates.extend(parse_tax_order_rows(html,source_previous_check,observed_at,source_url=source_url))
        all_candidates.extend(source_candidates)
        source_checks.append({"source_url":source_url,"status":"responded","previous_check_utc":source_previous_check or "","tax_relevant_listing_candidates_examined":len(source_candidates)})
    if successful_sources == 0:
        print("No queue change was made; retain pending candidates and continue other official sources.")
        return 0
    added,enriched=merge_candidates(queue,manifest,all_candidates)
    summary={
        "checked_at_utc":observed_at,"source_url":SOURCE_URL,"source_urls":[SOURCE_URL,HOME_URL],
        "previous_check_utc":previous_check or "","homepage_previous_check_utc":homepage_previous_check or "",
        "listing_candidates_examined":len(all_candidates),"new_candidates_added":added,"existing_candidates_enriched":enriched,
        "direct_pdf_urls_resolved":0,"pdfs_archived_by_this_step":0,"actual_lfs_bytes_added_by_this_step":0,
        "source_checks":source_checks,
        "note":"Both the official homepage Latest Judgments/Latest Orders panels and the dedicated latest-orders index are checked for linked viewer entries and unlinked table rows. Viewer pages and listing rows are metadata only; empty pdf_url is intentional until a direct official PDF binary is independently verified."
    }
    if added or enriched:
        queue["updated_at_utc"]=observed_at
        queue["supreme_court_discovery_summary"]=summary
        queue["supreme_court_homepage_discovery_summary"]={
            "checked_at_utc":observed_at,"source_url":HOME_URL,"previous_check_utc":homepage_previous_check or "",
            "tax_relevant_listing_candidates_examined":next((item["tax_relevant_listing_candidates_examined"] for item in source_checks if item["source_url"]==HOME_URL),0),
            "new_candidates_added_total":added,"existing_candidates_enriched_total":enriched,"direct_pdf_urls_resolved":0,
            "note":"Homepage discovery is combined with the dedicated latest-orders index; candidates remain metadata-only until official PDF binaries are resolved."
        }
        write_queue_json(QUEUE_PATH,queue)
    print(json.dumps(summary,ensure_ascii=False,sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
