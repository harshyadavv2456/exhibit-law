#!/usr/bin/env python3
"""Search the local Exhibit SQLite FTS5 regulatory database."""
from __future__ import annotations

import argparse
import os
import re
import sqlite3
from pathlib import Path

DEFAULT_DB = Path(__file__).resolve().parents[1] / ".work" / "search.sqlite3"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="Words to search in official regulatory PDF text")
    parser.add_argument("--limit", type=int, default=10, help="Maximum results (default: 10)")
    args = parser.parse_args()
    if args.limit < 1 or args.limit > 100:
        parser.error("--limit must be between 1 and 100")

    db_path = Path(os.environ.get("EXHIBIT_REGULATORY_DB") or os.environ.get("NEUROTROM_REGULATORY_DB") or str(DEFAULT_DB)).expanduser()
    if not db_path.exists():
        raise SystemExit("Local database not found. Run python -m lawkit.build (it leaves the working index in .work/search.sqlite3 via EXHIBIT_REGULATORY_DB) or scripts/build_regulatory_search_db.py first.")

    terms = re.findall(r"[A-Za-z0-9][A-Za-z0-9_./-]*", args.query)
    if not terms:
        parser.error("query must contain at least one searchable word")
    match = " AND ".join('"' + term.replace('"', '""') + '"' for term in terms)

    with sqlite3.connect(str(db_path), timeout=30) as conn:
        try:
            rows = conn.execute("""
                SELECT path, page_no, title, authority, source_url,
                       snippet(pages, 6, '[', ']', ' … ', 28) AS excerpt
                FROM pages
                WHERE pages MATCH ?
                ORDER BY rank
                LIMIT ?
            """, (match, args.limit)).fetchall()
            totals = conn.execute("""
                SELECT count(*), count(DISTINCT path) FROM documents
            """).fetchone()
            status = conn.execute("""
                SELECT extraction_status, count(*) FROM documents GROUP BY extraction_status
            """).fetchall()
        except sqlite3.OperationalError as exc:
            raise SystemExit(f"Search failed: {exc}") from exc

    print(f"Database: {db_path}")
    print(f"Indexed documents: {totals[0]} | unique source files: {totals[1]}")
    print("Extraction status: " + ", ".join(f"{name}={count}" for name, count in status))
    print(f"\nResults for: {args.query}\n")
    if not rows:
        print("No matches.")
        return 0
    for i, row in enumerate(rows, start=1):
        path, page_no, title, authority, source_url, excerpt = row
        print(f"{i}. {title} (page {page_no})")
        if authority:
            print(f"   Authority: {authority}")
        print(f"   File: {path}")
        if source_url:
            print(f"   Source: {source_url}")
        print(f"   {excerpt}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
