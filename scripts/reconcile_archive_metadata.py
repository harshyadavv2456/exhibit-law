#!/usr/bin/env python3
"""Reconcile only date metadata backed by fully verified PDF/LFS evidence."""
from __future__ import annotations

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

NOTIFICATION_137_ID = "income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288"
NOTIFICATION_137_DATE = "2026-10-19"
NOTIFICATION_137_SOURCE = "https://egazette.gov.in/WriteReadData/2026/277288.pdf"

NOTIFICATION_3_ID = "dgit-systems-notification-3-2026-form-98-registration"
NOTIFICATION_3_ISSUE_DATE = "2026-09-15"
NOTIFICATION_3_PUBLICATION_DATE = "2026-09-21"
NOTIFICATION_3_EFFECTIVE_DATE = "2026-09-15"
NOTIFICATION_3_PDF_SOURCE = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Notification-3-of-2026.pdf"
NOTIFICATION_3_LISTING_SOURCE = "https://www.incometax.gov.in/iec/foportal/latest-news"

ORPHAN_RELATIVE_PATH = Path(
    "documents/official/gst/2026/"
    "cbic-circular-no-257-03-2026-gst-guidelines-for-gst-registration-applications-a9a6269ff667.pdf"
)
LFS_POINTER_RE = re.compile(
    rb"^version https://git-lfs\.github\.com/spec/v1\s+"
    rb"oid sha256:([0-9a-f]{64})\s+size (\d+)\s*$"
)


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def read_json(path: Path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value) -> None:
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def record_path(record: dict) -> str:
    for key in ("path", "archive_path", "repository_path", "file_path"):
        value = record.get(key)
        if isinstance(value, str) and value:
            return value.replace("\\", "/")
    return ""


def complete_record(record: dict) -> bool:
    """Require actual PDF, parsed identity, matching digest/size and LFS-pointer evidence."""
    status = str(record.get("status") or record.get("download_status") or "").casefold()
    path = record_path(record)
    size = record.get("bytes", record.get("byte_count"))
    digest = str(record.get("sha256") or "").lower()
    media = record.get("media_verification") or {}
    if not isinstance(media, dict):
        return False
    media_status = str(media.get("status") or "").casefold()
    actual_signature = str(media.get("actual_pdf_signature") or "")
    actual_size = media.get("actual_byte_count")
    actual_sha = str(media.get("sha256") or "").lower()
    pointer_sha = str(media.get("lfs_pointer_sha256") or "").lower()
    pointer_size = media.get("lfs_pointer_size_bytes")
    first_page_identity = str(media.get("first_page_identity") or "").strip()
    source_url = str(media.get("source_url") or "").strip()
    final_url = str(media.get("final_url") or "").strip()
    return (
        status in {"downloaded", "archived", "verified", "verified_runner_lfs_media"}
        and bool(path)
        and isinstance(size, int)
        and size > 0
        and bool(re.fullmatch(r"[0-9a-f]{64}", digest))
        and media_status == "verified"
        and actual_signature.startswith("%PDF-")
        and actual_size == size
        and actual_sha == digest
        and pointer_sha == digest
        and pointer_size == size
        and bool(first_page_identity)
        and bool(source_url)
        and bool(final_url)
    )


def target_notification_137(record: dict) -> bool:
    identity = " ".join(str(record.get(key) or "") for key in (
        "document_id", "id", "title", "path", "archive_path", "url", "source_url", "final_url"
    )).casefold()
    return (
        str(record.get("document_id") or record.get("id") or "") == NOTIFICATION_137_ID
        or ("277288" in identity and ("281a" in identity or "173a" in identity or "137/2026" in identity))
    )


def target_notification_3(record: dict) -> bool:
    identity = " ".join(str(record.get(key) or "") for key in (
        "document_id", "id", "title", "path", "archive_path", "url", "source_url", "final_url"
    )).casefold().replace(" ", "")
    return (
        str(record.get("document_id") or record.get("id") or "") == NOTIFICATION_3_ID
        or ("notificationno.3of2026" in identity and ("form98" in identity or "formno98" in identity))
    )


def set_date(record: dict, field: str, expected: str, source_url: str, basis: str,
             changes: list[str], change_key: str, allowed_current: tuple[str, ...] = ()) -> str:
    current = str(record.get(field) or "").strip()
    if current == expected:
        return "already_correct"
    if not current or current in allowed_current:
        record[field] = expected
        record[f"{field}_basis"] = basis
        record[f"{field}_source_url"] = source_url
        changes.append(change_key)
        return f"corrected_to_{expected}"
    return f"conflicting_existing_date:{current}"


def reconcile_target(records: list[dict], predicate, label: str, date_specs: list[dict],
                     changes: list[str], checked_at: str) -> dict:
    targets = [record for record in records if isinstance(record, dict) and predicate(record)]
    if not targets:
        return {"status": "target_record_not_found"}
    if len(targets) != 1:
        return {"status": "multiple_matching_records; no edit made", "matching_records": len(targets)}
    record = targets[0]
    if not complete_record(record):
        return {"status": "target_record_not_fully_media_verified"}
    statuses = {}
    for spec in date_specs:
        statuses[spec["field"]] = set_date(
            record,
            spec["field"],
            spec["value"],
            spec["source_url"],
            spec["basis"],
            changes,
            f"{label}_{spec['field']}",
            tuple(spec.get("allowed_current", ())),
        )
    record["date_reconciliation_evidence"] = {
        "checked_at_utc": checked_at,
        "issue_date": statuses.get("issue_date"),
        "publication_date": statuses.get("publication_date"),
        "effective_date": statuses.get("effective_date"),
    }
    if label == "notification_137":
        notes = record.setdefault("source_conflict_notes", [])
        note = (
            "The Income Tax Department latest-news entry dated 27-Oct-2026 uses 'proposed' wording "
            "for the Seventh Amendment Rules, while the archived Gazette instrument CG-DL-E-19102026-277288 "
            "is an operative published notification. Classification and commencement follow the Gazette text."
        )
        if note not in notes:
            notes.append(note)
    return {"status": "reconciled", "date_statuses": statuses}


def registry_mentions_path(registry: dict, path: str) -> bool:
    for record in registry.get("documents", []):
        if isinstance(record, dict) and record_path(record) == path:
            return True
    return False


def reconcile(root: Path, now: str | None = None) -> dict:
    checked_at = now or now_utc()
    manifest_path = root / "research" / "download-manifest.json"
    registry_path = root / "research" / "source-registry.json"
    manifest = read_json(manifest_path, {})
    registry = read_json(registry_path, {"documents": []})
    records = manifest.get("documents", [])
    if not isinstance(records, list):
        raise ValueError("Manifest documents field is not a list")

    changes: list[str] = []
    notification_137 = reconcile_target(
        records,
        target_notification_137,
        "notification_137",
        [
            {
                "field": "issue_date",
                "value": NOTIFICATION_137_DATE,
                "source_url": NOTIFICATION_137_SOURCE,
                "basis": "Official Gazette ID CG-DL-E-19102026-277288 and the notification heading establish 19-Oct-2026 as the issue date.",
                "allowed_current": ("2026-10",),
            },
            {
                "field": "publication_date",
                "value": NOTIFICATION_137_DATE,
                "source_url": NOTIFICATION_137_SOURCE,
                "basis": "Official Gazette ID CG-DL-E-19102026-277288 encodes publication on 19-Oct-2026.",
                "allowed_current": ("2026-10",),
            },
            {
                "field": "effective_date",
                "value": NOTIFICATION_137_DATE,
                "source_url": NOTIFICATION_137_SOURCE,
                "basis": "Rule 1(2) states commencement on publication in the Official Gazette; Gazette publication was 19-Oct-2026.",
                "allowed_current": ("2026-10",),
            },
        ],
        changes,
        checked_at,
    )
    notification_3 = reconcile_target(
        records,
        target_notification_3,
        "notification_3",
        [
            {
                "field": "issue_date",
                "value": NOTIFICATION_3_ISSUE_DATE,
                "source_url": NOTIFICATION_3_PDF_SOURCE,
                "basis": "The first page of the official DGIT(Systems) Notification No. 3 of 2026 is dated 15-Sep-2026.",
                "allowed_current": ("2026-09",),
            },
            {
                "field": "publication_date",
                "value": NOTIFICATION_3_PUBLICATION_DATE,
                "source_url": NOTIFICATION_3_LISTING_SOURCE,
                "basis": "The official Income Tax Department latest-news listing posts Notification No. 3 of 2026 on 21-Sep-2026; this is distinct from its 15-Sep issue date.",
                "allowed_current": ("2026-09", "2026-09-15"),
            },
            {
                "field": "effective_date",
                "value": NOTIFICATION_3_EFFECTIVE_DATE,
                "source_url": NOTIFICATION_3_PDF_SOURCE,
                "basis": "Paragraph 3(f) of the official notification states that it comes into force on 15-Sep-2026.",
                "allowed_current": ("2026-09",),
            },
        ],
        changes,
        checked_at,
    )

    orphan_path = root / ORPHAN_RELATIVE_PATH
    orphan_relative = ORPHAN_RELATIVE_PATH.as_posix()
    manifest_mentions = any(
        isinstance(record, dict) and record_path(record) == orphan_relative
        for record in records
    )
    registry_mentions = registry_mentions_path(registry, orphan_relative)
    orphan_status = "path_not_present"
    orphan_oid = ""
    orphan_size = None
    if orphan_path.exists():
        raw = orphan_path.read_bytes()
        if raw.startswith(b"%PDF-"):
            orphan_status = "real_pdf_signature_found; left untouched for manual identity audit"
        else:
            match = LFS_POINTER_RE.fullmatch(raw.strip())
            if not match:
                orphan_status = "not_a_valid_lfs_pointer; left untouched"
            else:
                orphan_oid = match.group(1).decode("ascii")
                orphan_size = int(match.group(2))
                if manifest_mentions or registry_mentions:
                    orphan_status = "referenced_by_manifest_or_registry; left untouched"
                elif orphan_size <= 0 or orphan_size > 1024:
                    orphan_status = "pointer_payload_size_not_expected; left untouched"
                else:
                    # An LFS pointer is metadata, not the PDF payload. Its declared size cannot prove
                    # that the target is not a PDF (small valid PDFs exist). Preserve the pointer
                    # until the LFS payload is materialized and independently identity-audited.
                    orphan_status = "unmanifested_lfs_pointer_pending_payload_identity_audit; left untouched"

    summary = {
        "checked_at_utc": checked_at,
        "notification_137": notification_137,
        "notification_3": notification_3,
        "notification_137_source_url": NOTIFICATION_137_SOURCE,
        "notification_3_pdf_source_url": NOTIFICATION_3_PDF_SOURCE,
        "notification_3_listing_source_url": NOTIFICATION_3_LISTING_SOURCE,
        "orphan_circular_257_pointer_status": orphan_status,
        "orphan_pointer_oid": orphan_oid,
        "orphan_pointer_declared_payload_bytes": orphan_size,
        "manifest_paths_missing_from_tree": "requires post-ingestion tree crosswalk",
        "changes": changes,
        "status": "changed" if changes else "no_safe_changes",
    }
    if changes:
        manifest["last_integrity_reconciliation"] = summary
        manifest["updated_at_utc"] = checked_at
        write_json(manifest_path, manifest)

    rendered = [
        "### Archive metadata reconciliation",
        f"- Status: {summary['status']}",
        f"- Notification 137/2026 dates: {notification_137}",
        f"- DGIT(Systems) Notification 3/2026 dates: {notification_3}",
        f"- Circular 257 orphan pointer: {orphan_status}",
        f"- Changes: {', '.join(changes) if changes else 'none'}",
        "- No PDF bytes were downloaded or uploaded by this step.",
    ]
    block = "\n".join(rendered) + "\n"
    print(block)
    summary_path = Path(os.environ.get("GITHUB_STEP_SUMMARY", "/nonexistent"))
    if summary_path.exists():
        with summary_path.open("a", encoding="utf-8") as handle:
            handle.write(block + "\n")
    return summary


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    reconcile(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
