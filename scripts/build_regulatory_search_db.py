#!/usr/bin/env python3
"""Incrementally build a local searchable SQLite FTS5 index from archived PDFs.

The SQLite file lives in macOS Application Support, not in Git. Source PDFs,
validated manifests and queue changes are versioned in this repository (exhibit-law).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
PDF_ROOTS = (
    ROOT / "documents" / "official",
    ROOT / "documents" / "secondary",      # copies of official texts that only CA sites serve; always labelled as copies
    ROOT / "archive" / "colab-v2.2" / "01_raw" / "downloads",
    ROOT / "archive" / "colab-v2.2" / "02_raw",
)
DEFAULT_DB = Path(__file__).resolve().parents[1] / ".work" / "search.sqlite3"
MAX_TEXT_PER_PAGE = 250_000


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_manifest() -> dict[str, dict]:
    try:
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    out = {}
    for record in data.get("documents", []):
        if not isinstance(record, dict) or not record.get("path"):
            continue
        out[str(record["path"]).replace("\\", "/")] = record
    return out


GLYPH_RUN = re.compile(r"(?:/c\d{1,3}){6,}")


def decode_glyph_codes(value: str) -> str:
    """Some Government PDFs lack a ToUnicode map, so extraction yields '/c105/c115' (ASCII codes). Decode them."""
    if not GLYPH_RUN.search(value):
        return value
    return re.sub(r"/c(\d{1,3})", lambda m: chr(int(m.group(1))) if 9 <= int(m.group(1)) < 256 else " ", value)


def clean_text(value: str) -> str:
    value = decode_glyph_codes(value or "")
    # Lone surrogates from broken PDF font maps cannot be encoded to UTF-8 and abort SQLite inserts.
    value = (value or "").encode("utf-8", "ignore").decode("utf-8", "ignore").replace("\x00", " ")
    value = re.sub(r"[\x01-\x08\x0b\x0c\x0e-\x1f]", " ", value)
    value = re.sub(r"[ \t]+", " ", value)
    value = re.sub(r"\n[ \t]*\n[ \t]*\n+", "\n\n", value)
    return value.strip()[:MAX_TEXT_PER_PAGE]


def configure_db(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path), timeout=60)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA busy_timeout=60000")
    conn.execute("PRAGMA foreign_keys=ON")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            path TEXT PRIMARY KEY,
            sha256 TEXT NOT NULL,
            title TEXT NOT NULL,
            authority TEXT NOT NULL DEFAULT '',
            source_url TEXT NOT NULL DEFAULT '',
            document_type TEXT NOT NULL DEFAULT '',
            category TEXT NOT NULL DEFAULT '',
            publication_date TEXT NOT NULL DEFAULT '',
            effective_date TEXT NOT NULL DEFAULT '',
            page_count INTEGER NOT NULL DEFAULT 0,
            pages_with_text INTEGER NOT NULL DEFAULT 0,
            extracted_characters INTEGER NOT NULL DEFAULT 0,
            extraction_status TEXT NOT NULL,
            indexed_at_utc TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS pages USING fts5(
            path UNINDEXED,
            sha256 UNINDEXED,
            page_no UNINDEXED,
            title,
            authority,
            source_url UNINDEXED,
            content,
            tokenize='unicode61 remove_diacritics 2'
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS refresh_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            started_at_utc TEXT NOT NULL,
            finished_at_utc TEXT NOT NULL,
            files_seen INTEGER NOT NULL,
            files_changed INTEGER NOT NULL,
            pages_indexed INTEGER NOT NULL,
            extraction_errors INTEGER NOT NULL
        )
    """)
    # Fail early with a useful message if this SQLite build lacks FTS5.
    conn.execute("SELECT count(*) FROM pages").fetchone()
    conn.commit()
    return conn


def extract_document(path: Path, rel: str) -> tuple:
    """(status, page_count, [(page_no, text)], total_chars, errors) for one archived PDF or official HTML page. Deterministic for
    the same bytes and the same tools (pypdf; OCR only for a scanned PDF)."""
    errors = []
    extracted_pages = []
    page_count = 0
    total_chars = 0
    status = "indexed"

    if path.suffix.lower() == ".html":
        # An official web page archived by neurotrom/official_fetch.fetch_page: visible text in ~3,000-character "pages".
        try:
            import html as _html
            raw = path.read_text("utf-8", errors="replace")
            raw = re.sub(r"(?is)<(script|style|nav|header|footer)\b.*?</\1>", " ", raw)
            txt = clean_text(_html.unescape(re.sub(r"<[^>]+>", " ", raw)))
            chunks, i = [], 0
            while i < len(txt):
                j = min(len(txt), i + 3000)
                k = txt.rfind(". ", i + 1500, j) if j < len(txt) else -1
                j = k + 1 if k > 0 else j
                chunks.append(txt[i:j].strip())
                i = j
            extracted_pages = [(n, c) for n, c in enumerate(chunks, start=1) if len(c) >= 20]
            page_count = len(chunks)
            total_chars = sum(len(c) for _, c in extracted_pages)
            status = "indexed" if extracted_pages else "error"
        except Exception as exc:
            status = "error"
            errors.append(f"HTML {rel}: {type(exc).__name__}: {str(exc)[:250]}")
        reader = None
    try:
        if path.suffix.lower() == ".html":
            raise StopIteration
        reader = PdfReader(str(path), strict=False)
        page_count = len(reader.pages)
        for page_number, page in enumerate(reader.pages, start=1):
            text = clean_text(page.extract_text() or "")
            if len(text) >= 20:
                extracted_pages.append((page_number, text))
                total_chars += len(text)
        if not extracted_pages:
            status = "needs_ocr"
            # Scanned document: read it with on-device OCR so it becomes searchable like any other
            try:
                sys.path.insert(0, str(ROOT))
                try:
                    from lawkit import ocr as _ocr          # the law repo
                except ImportError:
                    from neurotrom.agent import ocr as _ocr  # the code repo
                for pg in _ocr.read_pdf(path):
                    t = clean_text(pg["text"])
                    if len(t) >= 20:
                        extracted_pages.append((pg["page"], t))
                        total_chars += len(t)
                if extracted_pages:
                    status = "indexed"
                    print(f"OCR {rel}: {len(extracted_pages)} page(s) recognised")
            except Exception as exc:  # no OCR available (non-macOS CI) -> stays needs_ocr
                print(f"OCR unavailable for {rel}: {type(exc).__name__}")
    except StopIteration:
        pass
    except Exception as exc:
        status = "error"
        errors.append(f"PDF {rel}: {type(exc).__name__}: {str(exc)[:250]}")

    return status, page_count, extracted_pages, total_chars, errors


def main() -> int:
    db_path = Path(os.environ.get("EXHIBIT_REGULATORY_DB") or os.environ.get("NEUROTROM_REGULATORY_DB") or str(DEFAULT_DB)).expanduser()
    manifest = load_manifest()
    files = []
    for root in PDF_ROOTS:
        if root.exists():
            files.extend(p for p in root.rglob("*") if p.is_file() and (p.suffix.lower() == ".pdf"
                         or (p.suffix.lower() == ".html" and ("documents/official/" in p.as_posix() or "documents/secondary/" in p.as_posix()))))   # HTML: only pages archived by official_fetch
    # Stable processing order means logs and updates are reproducible.
    files = sorted(set(files))
    run_started = now_utc()
    changed = 0
    pages_indexed = 0
    extraction_errors = 0
    errors = []

    conn = configure_db(db_path)
    try:
        conn.execute("BEGIN IMMEDIATE")
        for path in files:
            rel = path.relative_to(ROOT).as_posix()
            try:
                with path.open("rb") as head_file:
                    header = head_file.read(160)
                if header.startswith(b"version https://git-lfs.github.com/spec/v1"):
                    print(f"SKIP LFS POINTER {rel}: file bytes are not materialized locally yet")
                    continue
                digest = sha256_file(path)
            except OSError as exc:
                extraction_errors += 1
                errors.append(f"HASH {rel}: {type(exc).__name__}: {exc}")
                continue

            previous = conn.execute(
                "SELECT sha256, extraction_status FROM documents WHERE path = ?", (rel,)
            ).fetchone()
            if previous and previous[0] == digest and previous[1] in ("indexed", "needs_ocr"):
                continue

            record = manifest.get(rel, {})
            title = str(record.get("title") or path.stem.replace("-", " "))
            authority = str(record.get("publisher") or "")
            source_url = str(record.get("url") or record.get("final_url") or "")
            doc_type = str(record.get("document_type") or "")
            category = str(record.get("category") or path.parent.name)
            publication_date = str(record.get("publication_date") or "")
            effective_date = str(record.get("effective_date") or "")
            status, page_count, extracted_pages, total_chars, doc_errors = extract_document(path, rel)
            if doc_errors:
                extraction_errors += len(doc_errors)
                errors.extend(doc_errors)
            conn.execute("DELETE FROM pages WHERE path = ?", (rel,))
            conn.execute("""
                INSERT INTO documents(
                    path, sha256, title, authority, source_url, document_type, category,
                    publication_date, effective_date, page_count, pages_with_text,
                    extracted_characters, extraction_status, indexed_at_utc
                ) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                ON CONFLICT(path) DO UPDATE SET
                    sha256=excluded.sha256, title=excluded.title, authority=excluded.authority,
                    source_url=excluded.source_url, document_type=excluded.document_type,
                    category=excluded.category, publication_date=excluded.publication_date,
                    effective_date=excluded.effective_date, page_count=excluded.page_count,
                    pages_with_text=excluded.pages_with_text,
                    extracted_characters=excluded.extracted_characters,
                    extraction_status=excluded.extraction_status,
                    indexed_at_utc=excluded.indexed_at_utc
            """, (
                rel, digest, title, authority, source_url, doc_type, category,
                publication_date, effective_date, page_count, len(extracted_pages),
                total_chars, status, now_utc(),
            ))
            for page_number, text in extracted_pages:
                conn.execute("""
                    INSERT INTO pages(path, sha256, page_no, title, authority, source_url, content)
                    VALUES(?,?,?,?,?,?,?)
                """, (rel, digest, page_number, title, authority, source_url, text))
            pages_indexed += len(extracted_pages)
            changed += 1
            conn.commit()
            conn.execute("BEGIN IMMEDIATE")
            print(f"INDEXED {rel}: status={status}; pages={page_count}; searchable_pages={len(extracted_pages)}")

        conn.execute("""
            INSERT INTO refresh_runs(
                started_at_utc, finished_at_utc, files_seen, files_changed, pages_indexed, extraction_errors
            ) VALUES(?,?,?,?,?,?)
        """, (run_started, now_utc(), len(files), changed, pages_indexed, extraction_errors))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

    print(f"DB_PATH {db_path}")
    print(f"DB_REFRESH files_seen={len(files)} files_changed={changed} pages_indexed={pages_indexed} extraction_errors={extraction_errors}")
    if errors:
        for item in errors[:30]:
            print("WARN " + item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
