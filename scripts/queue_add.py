#!/usr/bin/env python3
"""Add newly discovered official documents to the download queue: the one entry point for the daily discovery task.

    python scripts/queue_add.py CANDIDATES.json        (a JSON list of candidate items)

Each candidate is checked before anything is written; the queue is only ever appended to:
  - document_id, title, publisher, document_type, publication_date (YYYY-MM-DD), pdf_url, source_page_url are present;
  - pdf_url and source_page_url are strict https on an official host (the collector's own rule: *.gov.in, *.nic.in and the
    explicit official hosts);
  - identity_terms: at least one phrase that must appear on the document's first page (the ingest refuses a file without it);
  - collection_permission is "public_official_document" with a collection_permission_basis sentence;
  - not already queued or archived (same document_id or the same URL).
Accepted items are appended to research/download-queue.json (written by queue_io, the collector's writer) and recorded in
research/download-queue-addenda/<date>/<time>-daily-discovery.json. Nothing is downloaded here: the hourly ingest downloads, checks the
first-page identity and archives. Prints a JSON report; exits 1 if any candidate was refused (the accepted ones are still added)."""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.ingest_official_pdfs import canonical_url, official_https_url  # noqa: E402
from scripts.queue_io import write_queue_json  # noqa: E402

QUEUE = ROOT / "research" / "download-queue.json"
MANIFEST = ROOT / "research" / "download-manifest.json"
ADDENDA = ROOT / "research" / "download-queue-addenda"
REQUIRED = ("document_id", "title", "publisher", "document_type", "publication_date", "pdf_url", "source_page_url")


def problems(item: dict) -> list:
    out = [f"missing {k}" for k in REQUIRED if not str(item.get(k) or "").strip()]
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{5,150}", str(item.get("document_id") or "")):
        out.append("document_id must be lower-case words joined by hyphens")
    if item.get("publication_date") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(item["publication_date"])):
        out.append("publication_date must be YYYY-MM-DD")
    for k in ("pdf_url", "source_page_url"):
        if item.get(k) and not official_https_url(str(item[k])):
            out.append(f"{k} is not strict https on an official host")
    terms = item.get("identity_terms")
    if not isinstance(terms, list) or not [t for t in terms if isinstance(t, str) and len(t.strip()) >= 4]:
        out.append("identity_terms needs at least one first-page phrase")
    if item.get("collection_permission") != "public_official_document" or len(str(item.get("collection_permission_basis") or "")) < 20:
        out.append('collection_permission must be "public_official_document" with a collection_permission_basis sentence')
    return out


def main(argv: list) -> int:
    if not argv:
        print(__doc__)
        return 2
    candidates = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    if not isinstance(candidates, list):
        raise SystemExit("candidates file must hold a JSON list")
    queue = json.loads(QUEUE.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    known_ids, known_urls = set(), set()
    for rec in queue.get("documents", []) + manifest.get("documents", []):
        known_ids.add(str(rec.get("document_id") or ""))
        for k in ("pdf_url", "url", "final_url", "direct_document_url"):
            if rec.get(k):
                known_urls.add(canonical_url(str(rec[k])))
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    stamp = now.isoformat().replace("+00:00", "Z")
    added, refused, duplicate = [], [], []
    for item in candidates:
        if not isinstance(item, dict):
            refused.append({"item": str(item)[:80], "problems": ["not an object"]})
            continue
        bad = problems(item)
        if bad:
            refused.append({"document_id": item.get("document_id"), "problems": bad})
            continue
        if item["document_id"] in known_ids or canonical_url(item["pdf_url"]) in known_urls:
            duplicate.append(item["document_id"])
            continue
        rec = dict(item, queued_at_utc=stamp, primary_source_verified=False, priority=item.get("priority") or "current-law",
                   next_action="hourly ingest: strict-TLS download, first-page identity check, archive", queued_by="daily discovery")
        queue["documents"].append(rec)
        known_ids.add(rec["document_id"])
        known_urls.add(canonical_url(rec["pdf_url"]))
        added.append(rec["document_id"])
    if added:
        queue["updated_at_utc"] = stamp
        queue["last_queue_update_note"] = f"daily discovery queued {len(added)} official document(s)"
        write_queue_json(QUEUE, queue)
        d = ADDENDA / now.date().isoformat()
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{now.strftime('%Y%m%dT%H%MZ')}-daily-discovery.json").write_text(
            json.dumps({"queued_at_utc": stamp, "added": [c for c in candidates if isinstance(c, dict) and c.get("document_id") in added],
                        "refused": refused, "duplicates": duplicate}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"added": added, "duplicates": duplicate, "refused": refused}, ensure_ascii=False, indent=1))
    return 1 if refused else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
