"""Paths for the law repo. The working index is a scratch SQLite file under .work/ (never committed); the published bundle is bundle/."""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = Path(os.environ.get("EXHIBIT_LAW_WORK") or ROOT / ".work")
SEARCH_DB = Path(os.environ.get("EXHIBIT_REGULATORY_DB") or WORK / "search.sqlite3")
BUNDLE = Path(os.environ.get("EXHIBIT_LAW_BUNDLE") or ROOT / "bundle")
MANIFEST = ROOT / "research" / "download-manifest.json"
PUBLIC_KEY = ROOT / "keys" / "law_signing_public.pem"
