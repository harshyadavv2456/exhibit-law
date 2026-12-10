#!/usr/bin/env python3
"""Idempotently queue official eGazette backfill and recent scope-review candidates.

This step queues only official-listing metadata and explicit official PDF URLs.
Recent unclassified candidates may be metadata-only; they are never legal
classifications or archived media. The ingestion workflow remains the only
PDF archival path.
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

try:
    from .queue_io import write_queue_json
except ImportError:
    from queue_io import write_queue_json
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
INDEX_PATH = ROOT / "research" / "discovery" / "egazette-mof-cbdt-gst-2024-01_2026-10.json"
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
SOURCE_PAGE = "https://egazette.gov.in/"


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


def complete(record: dict) -> bool:
    return (
        record.get("status") == "downloaded"
        and bool(record.get("path"))
        and isinstance(record.get("bytes"), int)
        and record.get("bytes", 0) > 0
        and bool(re.fullmatch(r"[0-9a-f]{64}", str(record.get("sha256", "")).lower()))
    )


def enrich_existing_candidate(existing: dict, row: dict) -> bool:
    """Enrich a queued Gazette metadata record without claiming verified media."""
    if not isinstance(existing, dict) or not isinstance(row, dict) or complete(existing):
        return False
    url = str(row.get("pdf_url") or "").strip()
    if not url:
        return False
    existing_url = str(existing.get("pdf_url") or "").strip()
    if existing_url and existing_url != url:
        return False

    fields = (
        "title", "publisher", "document_type", "document_class", "category",
        "publication_date", "publication_date_verified", "issue_date", "effective_date",
        "pdf_url", "source_page_url", "primary_source_verified", "official_listing_verified",
        "official_pdf_url_resolved", "collection_permission", "collection_permission_note",
        "identity_terms", "is_historical_reference", "priority", "legal_status_note",
        "publication_date_evidence", "publication_time_status", "source_resolution_status",
        "recheck_reason", "scope_review_required",
    )
    changed = False
    fields_to_copy = fields
    if existing.get("permission_granted") is True:
        fields_to_copy = tuple(
            key for key in fields
            if key not in {"collection_permission", "collection_permission_note"}
        )
    for key in fields_to_copy:
        if key not in row:
            continue
        value = row[key]
        if key == "source_page_url" and not value:
            continue
        if existing.get(key) != value:
            existing[key] = value
            changed = True

    # Never downgrade previously verified media, but never promote metadata-only
    # text extraction to binary/first-page verification.
    if existing.get("instrument_identity_verified") is not True and existing.get("instrument_identity_verified") is not False:
        existing["instrument_identity_verified"] = False
        changed = True
    if existing.get("direct_pdf_binary_verified") is not True and existing.get("direct_pdf_binary_verified") is not False:
        existing["direct_pdf_binary_verified"] = False
        changed = True
    if existing.get("permission_granted") is not True and existing.get("permission_granted") is not False:
        existing["permission_granted"] = False
        changed = True
    if existing.get("permission_granted") is not True and existing.get("collection_permission") != "terms_review_pending":
        existing["collection_permission"] = "terms_review_pending"
        changed = True
    return changed


def safe_id(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", str(value or "").casefold()).strip("-")


def archived_title_duplicate(subject: str, archived_text: list[str], index_key: str) -> bool:
    """Avoid title-only dedupe for unclassified Gazette rows with generic subjects.

    Distinct Gazette IDs can carry successive tariff-value notifications with the
    same short catalogue title. Unclassified listing candidates therefore dedupe
    only by their Gazette ID or exact URL, never by a generic subject label.
    """
    if index_key == "unclassified_recent":
        return False
    title_norm = norm(subject)
    return len(title_norm) >= 18 and any(title_norm in text for text in archived_text)


def parse_date(value: str):
    raw = str(value or "").strip()
    for fmt in ("%d-%b-%Y", "%d-%B-%Y", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            pass
    match = re.search(r"(19|20)\d{2}", raw)
    return datetime(int(match.group(0)), 1, 1).date() if match else datetime.max.date()


def main() -> int:
    index = read_json(INDEX_PATH, {})
    queue = read_json(QUEUE_PATH, {})
    manifest = read_json(MANIFEST_PATH, {})
    if not isinstance(index, dict) or not isinstance(queue, dict) or not isinstance(manifest, dict):
        raise SystemExit("Expected JSON objects for discovery index, queue and manifest.")
    queued = queue.get("documents", [])
    records = manifest.get("documents", [])
    if not isinstance(queued, list) or not isinstance(records, list):
        raise SystemExit("Queue/manifest schema invalid; refusing to rewrite.")

    queued_urls = {
        str(item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        for item in queued if isinstance(item, dict)
    }
    queued_ids = {str(item.get("document_id") or "") for item in queued if isinstance(item, dict)}
    queued_gazette_ids = {str(item.get("gazette_id") or "").casefold() for item in queued if isinstance(item, dict)}
    queued_by_gazette_id = {
        str(item.get("gazette_id") or "").casefold(): item
        for item in queued if isinstance(item, dict) and str(item.get("gazette_id") or "").strip()
    }
    enriched_count = 0
    complete_records = [r for r in records if isinstance(r, dict) and complete(r)]
    archived_urls = {
        str(value)
        for record in complete_records
        for value in (record.get("url"), record.get("final_url"), *(record.get("source_urls") or []))
        if value
    }
    archived_text = []
    for record in complete_records:
        archived_text.append(norm(" ".join([
            str(record.get("document_id") or ""),
            str(record.get("gazette_id") or ""),
            str(record.get("title") or ""),
            str(record.get("url") or ""),
            str(record.get("final_url") or ""),
            str(record.get("path") or ""),
        ])))

    candidates = []
    for key, publisher, category, instrument_type in (
        ("cbdt", "Central Board of Direct Taxes, Ministry of Finance, Government of India", "income-tax", "CBDT Gazette notification"),
        ("gst_related", "Ministry of Finance / GST authorities, Government of India", "gst", "GST-related Gazette notification"),
        ("unclassified_recent", "Ministry of Finance, Government of India", "unclassified", "Official Gazette candidate — identity and scope review pending"),
    ):
        rows = index.get(key, [])
        if not isinstance(rows, list):
            continue
        for row in rows:
            if not isinstance(row, dict) or row.get("archived_in_manifest") is True:
                continue
            url = str(row.get("pdf_url") or "").strip()
            gazette_id = str(row.get("gazette_id") or "").strip()
            subject = str(row.get("subject") or "").strip()
            if not gazette_id or not subject:
                continue
            if not url and key != "unclassified_recent":
                continue
            if url:
                parsed = urlparse(url)
                if parsed.scheme != "https" or parsed.hostname != "egazette.gov.in" or parsed.query:
                    continue
            if url and url in archived_urls:
                continue
            # Avoid requeueing or enriching the same Gazette instrument already
            # archived from another official URL. Match the unique issue identifier.
            nid = norm(gazette_id)
            if nid and any(nid in text for text in archived_text):
                continue
            existing = queued_by_gazette_id.get(gazette_id.casefold())
            if existing is not None:
                if url and enrich_existing_candidate(existing, row):
                    enriched_count += 1
                continue
            if url and url in queued_urls:
                continue
            if gazette_id.casefold() in queued_gazette_ids:
                continue
            # Some instruments are already archived from a second official
            # portal. Avoid duplicating them when the indexed eGazette subject
            # is a distinctive full title embedded in the archived title.
            if archived_title_duplicate(subject, archived_text, key):
                continue
            doc_id = str(row.get("document_id") or ("egazette-" + safe_id(gazette_id)))
            if doc_id in queued_ids:
                continue
            date_value = row.get("publish_date") or row.get("publication_date") or row.get("issue_date")
            queued_at = datetime.utcnow().replace(microsecond=0).isoformat() + "Z"
            candidates.append({
                "_sort_date": parse_date(date_value),
                "document_id": doc_id,
                "gazette_id": gazette_id,
                "title": str(row.get("title") or subject),
                "publisher": str(row.get("publisher") or publisher),
                "document_type": str(row.get("document_type") or instrument_type),
                "document_class": str(row.get("document_class") or "official-gazette-candidate-pending-identity"),
                "category": str(row.get("category") or category),
                "publication_date": str(date_value or ""),
                "publication_date_verified": bool(row.get("publication_date_verified", bool(date_value))),
                "issue_date": str(row.get("issue_date") or ""),
                "effective_date": str(row.get("effective_date") or ""),
                "pdf_url": url,
                "source_page_url": str(row.get("source_page_url") or SOURCE_PAGE),
                "primary_source_verified": bool(row.get("primary_source_verified", True)),
                "official_listing_verified": bool(row.get("official_listing_verified", True)),
                "official_pdf_url_resolved": bool(row.get("official_pdf_url_resolved", bool(url))),
                "instrument_identity_verified": bool(row.get("instrument_identity_verified", False)),
                "direct_pdf_binary_verified": bool(row.get("direct_pdf_binary_verified", False)),
                "collection_permission": str(row.get("collection_permission") or "public_official_document"),
                "collection_permission_note": str(row.get("collection_permission_note") or ""),
                "identity_terms": row.get("identity_terms") if isinstance(row.get("identity_terms"), list) else [gazette_id],
                "is_historical_reference": bool(row.get("is_historical_reference", True)),
                "priority": str(row.get("priority") or ""),
                "legal_status_note": str(row.get("legal_status_note") or "Official eGazette listing only; confirm exact instrument identity, legal status, commencement and effective date from the PDF. Listing metadata alone is not a legal conclusion."),
                "publication_date_evidence": str(row.get("publication_date_evidence") or f"Official eGazette listing: Gazette ID={gazette_id}; subject={subject}; date={date_value or 'not exposed'}."),
                "publication_time_status": str(row.get("publication_time_status") or "listing date only; exact posting time unavailable"),
                "source_resolution_status": str(row.get("source_resolution_status") or ("official_listing_and_pdf_url_resolved_binary_pending" if url else "official_listing_verified_pdf_url_unresolved")),
                "source_final_url": str(row.get("source_final_url") or ""),
                "recheck_reason": str(row.get("recheck_reason") or ("Official PDF URL resolved but binary identity remains pending." if url else "No direct official PDF URL resolved; do not synthesize a URL from the Gazette ID.")),
                "last_attempt_at_utc": str(row.get("last_attempt_at_utc") or ""),
                "discovered_at_utc": str(row.get("discovered_at_utc") or queued_at),
                "queued_at_utc": queued_at,
                "scope_review_required": bool(row.get("scope_review_required", False)),
            })

    candidates.sort(key=lambda item: (item["_sort_date"], item["gazette_id"]))
    for item in candidates:
        item.pop("_sort_date", None)
    if not candidates and not enriched_count:
        print(f"No new eligible eGazette PDFs or metadata enrichments; queue already has {len(queued)} entries.")
        return 0

    # Preserve the user's explicit queue ordering and existing failed/deferred items.
    new_items = queued + candidates
    queue["documents"] = new_items
    queue["updated_at_utc"] = datetime.utcnow().replace(microsecond=0).isoformat() + "Z"
    queue["instructions"] = (
        "Idempotent official eGazette queue. Recent official candidates carry explicit recent priority; historical "
        "backfill remains secondary. Metadata-only/unclassified entries are not PDF media or legal conclusions. "
        "Remove an item only after manifest status=downloaded, repository path, actual positive byte count, "
        "SHA-256 and first-page identity verification are recorded. Failures remain queued with a retry "
        "cooldown. The ingestion workflow is the only PDF media archival path; never bypass verified TLS "
        "or mark inaccessible/nonmatching files archived."
    )
    write_json(QUEUE_PATH, queue)
    print(
        f"Queued {len(candidates)} new official eGazette candidates and enriched "
        f"{enriched_count} existing metadata-only candidates; {len(new_items)} total queue entries."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
