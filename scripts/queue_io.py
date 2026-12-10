"""Canonical JSON writing for the official download queue.

queue_count is the number of document objects. queue_utf8_bytes is the canonical
serialized UTF-8 byte count. queue_character_count is retained as a compatibility
alias and intentionally means the same UTF-8 byte count, including the trailing
newline. All current and legacy queue-integrity counters are synchronized by
every meaningful queue write.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path


def _now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _document_metrics(queue: dict) -> dict:
    documents = queue["documents"]
    ids = [
        str(item.get("document_id") or "").strip()
        for item in documents
        if isinstance(item, dict)
    ]
    nonblank_ids = [value for value in ids if value]
    seen = set()
    duplicates = set()
    for value in nonblank_ids:
        if value in seen:
            duplicates.add(value)
        seen.add(value)

    direct_pdf_url_count = sum(
        1
        for item in documents
        if isinstance(item, dict) and bool(str(item.get("pdf_url") or "").strip())
    )
    candidate_pdf_url_count = sum(
        1
        for item in documents
        if isinstance(item, dict) and bool(str(item.get("candidate_pdf_url") or "").strip())
    )
    candidate_only_pdf_url_count = sum(
        1
        for item in documents
        if isinstance(item, dict)
        and bool(str(item.get("candidate_pdf_url") or "").strip())
        and not bool(str(item.get("pdf_url") or "").strip())
    )
    no_pdf_url_count = len(documents) - direct_pdf_url_count - candidate_only_pdf_url_count

    return {
        "queue_count": len(documents),
        "unique_candidate_count": len(set(nonblank_ids)),
        "blank_document_id_count": len(documents) - len(nonblank_ids),
        "duplicate_document_ids": sorted(duplicates),
        "with_pdf_url": direct_pdf_url_count,
        "without_pdf_url": len(documents) - direct_pdf_url_count,
        "candidate_pdf_url_count": candidate_pdf_url_count,
        "candidate_only_pdf_url_count": candidate_only_pdf_url_count,
        "no_pdf_url_count": no_pdf_url_count,
    }


def _counter_aliases(metrics: dict) -> dict:
    """Build every supported current and legacy counter from the same live metrics."""
    return {
        "queue_count": metrics["queue_count"],
        "queue_records": metrics["queue_count"],
        "records": metrics["queue_count"],
        "unique_candidate_ids": metrics["unique_candidate_count"],
        "unique_candidate_count": metrics["unique_candidate_count"],
        "unique_ids": metrics["unique_candidate_count"],
        "blank_document_id_count": metrics["blank_document_id_count"],
        "duplicate_document_ids": metrics["duplicate_document_ids"],
        "duplicate_ids": len(metrics["duplicate_document_ids"]),
        "with_pdf_url": metrics["with_pdf_url"],
        "without_pdf_url": metrics["without_pdf_url"],
        "direct_pdf_url_count": metrics["with_pdf_url"],
        "candidate_pdf_url_count": metrics["candidate_pdf_url_count"],
        "candidate_only_pdf_url_count": metrics["candidate_only_pdf_url_count"],
        "no_pdf_url_count": metrics["no_pdf_url_count"],
        "without_any_pdf_url_count": metrics["no_pdf_url_count"],
        "queue_with_pdf_url_count": metrics["with_pdf_url"],
        "queue_without_pdf_url_count": metrics["without_pdf_url"],
    }


def has_stale_unique_candidate_alias(queue: dict) -> bool:
    """Return true when any present queue-integrity count alias disagrees with live documents."""
    if not isinstance(queue, dict) or not isinstance(queue.get("documents"), list):
        return False

    metrics = _document_metrics(queue)
    expected = _counter_aliases(metrics)
    for key in ("queue_integrity", "latest_queue_integrity_audit", "latest_queue_integrity_check"):
        audit = queue.get(key)
        if isinstance(audit, dict):
            for alias, value in expected.items():
                if alias in audit and audit[alias] != value:
                    return True

    top_level = {
        "queue_count": metrics["queue_count"],
        "unique_candidate_count": metrics["unique_candidate_count"],
        "queue_with_pdf_url_count": metrics["with_pdf_url"],
        "queue_without_pdf_url_count": metrics["without_pdf_url"],
        "direct_pdf_url_count": metrics["with_pdf_url"],
        "candidate_pdf_url_count": metrics["candidate_pdf_url_count"],
        "candidate_only_pdf_url_count": metrics["candidate_only_pdf_url_count"],
        "no_pdf_url_count": metrics["no_pdf_url_count"],
        "without_any_pdf_url_count": metrics["no_pdf_url_count"],
    }
    return any(key in queue and queue[key] != value for key, value in top_level.items())


def _refresh_nested_audits(queue: dict, metrics: dict, checked_at_utc: str) -> None:
    for key in ("queue_integrity", "latest_queue_integrity_audit", "latest_queue_integrity_check"):
        audit = queue.get(key)
        if not isinstance(audit, dict):
            continue
        audit.update(_counter_aliases(metrics))
        audit.update({
            "checked_at_utc": checked_at_utc,
            "utf8_bytes": 0,
            "character_count_compatibility_alias": 0,
            "serialized_utf8_bytes": 0,
            "unicode_code_points": 0,
        })
        if key == "queue_integrity" and "verified" in audit:
            audit["verified"] = metrics["blank_document_id_count"] == 0 and not metrics["duplicate_document_ids"]
        if key != "queue_integrity":
            audit["queue_writer_integrity_sync_pending_code_fix"] = False


def serialize_queue(queue: dict) -> str:
    if not isinstance(queue, dict) or not isinstance(queue.get("documents"), list):
        raise ValueError("Queue must be an object with a documents list")

    metrics = _document_metrics(queue)
    queue["queue_count"] = metrics["queue_count"]
    queue["unique_candidate_count"] = metrics["unique_candidate_count"]
    queue["queue_with_pdf_url_count"] = metrics["with_pdf_url"]
    queue["queue_without_pdf_url_count"] = metrics["without_pdf_url"]
    queue["direct_pdf_url_count"] = metrics["with_pdf_url"]
    queue["candidate_pdf_url_count"] = metrics["candidate_pdf_url_count"]
    queue["candidate_only_pdf_url_count"] = metrics["candidate_only_pdf_url_count"]
    queue["no_pdf_url_count"] = metrics["no_pdf_url_count"]

    checked_at_utc = _now_utc()
    _refresh_nested_audits(queue, metrics, checked_at_utc)

    # Byte counters are part of the serialized payload, so iterate until all
    # top-level and current/legacy nested counters describe the final UTF-8 bytes.
    for _ in range(20):
        payload = json.dumps(queue, ensure_ascii=False, indent=2) + "\n"
        actual_bytes = len(payload.encode("utf-8"))
        actual_code_points = len(payload)
        changed = False

        for key, value in {
            "queue_character_count": actual_bytes,
            "queue_utf8_bytes": actual_bytes,
        }.items():
            if queue.get(key) != value:
                queue[key] = value
                changed = True

        for key in ("queue_integrity", "latest_queue_integrity_audit", "latest_queue_integrity_check"):
            audit = queue.get(key)
            if not isinstance(audit, dict):
                continue
            nested_expected = {
                "utf8_bytes": actual_bytes,
                "character_count_compatibility_alias": actual_bytes,
                "serialized_utf8_bytes": actual_bytes,
                "unicode_code_points": actual_code_points,
            }
            for nested_key, value in nested_expected.items():
                if audit.get(nested_key) != value:
                    audit[nested_key] = value
                    changed = True

        if not changed:
            return payload

    raise RuntimeError("Queue integrity byte-count fields did not converge to the serialized UTF-8 length")


def write_queue_json(path: Path, queue: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = serialize_queue(queue)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(payload, encoding="utf-8")
    temporary.replace(path)
