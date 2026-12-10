#!/usr/bin/env python3
"""Verify the actual LFS media bytes for the archived Mepco Supreme Court judgment."""
from __future__ import annotations

import hashlib
import io
import json
import re
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "research" / "download-manifest.json"
TARGET_ID = "mepco-industries-ltd-v-cit-2026-10-07"


def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    records = data.get("documents", [])
    record = next(
        (item for item in records if item.get("document_id") == TARGET_ID),
        None,
    )
    if not record:
        raise SystemExit(f"FAIL: {TARGET_ID} is missing from the manifest.")
    if record.get("status") != "downloaded":
        raise SystemExit(f"FAIL: {TARGET_ID} is not marked downloaded.")

    path = ROOT / str(record.get("path") or "")
    if not path.is_file():
        raise SystemExit(f"FAIL: LFS materialized file is missing: {record.get('path')}")
    raw = path.read_bytes()
    if raw.startswith(b"version https://git-lfs.github.com/spec/v1"):
        raise SystemExit("FAIL: checkout still contains an LFS pointer, not PDF media bytes.")
    if not raw.startswith(b"%PDF-"):
        raise SystemExit("FAIL: actual LFS object does not start with %PDF-.")
    observed_sha = hashlib.sha256(raw).hexdigest()
    observed_bytes = len(raw)
    if observed_bytes != int(record.get("bytes") or 0):
        raise SystemExit(
            f"FAIL: byte count mismatch; manifest={record.get('bytes')} actual={observed_bytes}."
        )
    expected_sha = str(record.get("sha256") or "").lower()
    if observed_sha != expected_sha:
        raise SystemExit(f"FAIL: SHA-256 mismatch; manifest={expected_sha} actual={observed_sha}.")

    try:
        reader = PdfReader(io.BytesIO(raw), strict=False)
        if not reader.pages:
            raise ValueError("zero-page PDF")
        first_page = (reader.pages[0].extract_text() or "").casefold()
    except Exception as exc:
        raise SystemExit(f"FAIL: cannot inspect first page: {type(exc).__name__}: {exc}")
    first_norm = re.sub(r"[^a-z0-9]+", "", first_page)
    if "mepco" not in first_norm or not (
        "incometax" in first_norm or "commissionerofincome" in first_norm
    ):
        raise SystemExit("FAIL: first-page text did not identify the Mepco Income Tax judgment.")
    print(
        f"VERIFIED LFS MEDIA: {record['path']} | bytes={observed_bytes} | "
        f"sha256={observed_sha} | first-page identity=Mepco Income Tax judgment"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
