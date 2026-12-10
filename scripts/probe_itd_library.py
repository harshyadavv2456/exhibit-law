#!/usr/bin/env python3
"""Read-only probe of the incometaxindia.gov.in public document library (runner only).

Writes listing metadata (no PDF bytes) to research/discovery/itd-library-probe.json so
treaty texts, consolidated Acts/Rules and folder structure can be reviewed and queued.
Strict TLS (certifi). The box gets HTTP 403 from this host; run via workflow_dispatch.
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from queue_official_portal_backfill import fetch_html, ITD_SITE_ID  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "discovery" / "itd-library-probe.json"
BASE = "https://www.incometaxindia.gov.in"

DTAA_PARTNERS = [
    "Albania", "Armenia", "Australia", "Austria", "Bangladesh", "Belarus", "Belgium", "Bhutan", "Botswana",
    "Brazil", "Bulgaria", "Canada", "China", "Colombia", "Croatia", "Cyprus", "Czech", "Denmark", "Estonia",
    "Ethiopia", "Fiji", "Finland", "France", "Georgia", "Germany", "Greece", "Hong Kong", "Hungary", "Iceland",
    "Indonesia", "Ireland", "Israel", "Italy", "Japan", "Jordan", "Kazakhstan", "Kenya", "Korea", "Kuwait",
    "Kyrgyz", "Latvia", "Libya", "Lithuania", "Luxembourg", "Macedonia", "Malaysia", "Malta", "Mauritius",
    "Mexico", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia", "Nepal", "Netherlands",
    "New Zealand", "Norway", "Oman", "Philippines", "Poland", "Portugal", "Qatar", "Romania", "Russia",
    "Saudi Arabia", "Serbia", "Singapore", "Slovenia", "South Africa", "Spain", "Sri Lanka", "Sudan", "Sweden",
    "Switzerland", "Syria", "Tajikistan", "Tanzania", "Thailand", "Trinidad", "Turkey", "Turkmenistan",
    "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States", "Uruguay", "Uzbekistan",
    "Vietnam", "Zambia", "Slovak", "Ghana", "Afghanistan", "Maldives", "SAARC", "Iran", "Chile", "Argentina",
]
GENERAL_TERMS = [
    "Income-tax Act, 1961", "Income Tax Act 1961", "IT Act 1961", "Act 1961", "Income-tax Rules, 1962",
    "Income Tax Rules 1962", "Rules 1962", "as amended", "Finance Act", "Finance (No. 2) Act",
    "Double Taxation Avoidance Agreement", "Comprehensive Agreement", "Tax Information Exchange", "Limited Agreement",
]


def get_json(url: str):
    for attempt in range(3):
        try:
            text, _ = fetch_html(url)
            return json.loads(text)
        except Exception as exc:  # environment issues: retry, never conclude absence
            err = f"{type(exc).__name__}: {str(exc)[:160]}"
            time.sleep(3 * (attempt + 1))
    return {"_error": err}


def slim(it: dict) -> dict:
    return {
        "id": it.get("id"),
        "title": re.sub(r"\s+", " ", str(it.get("title") or "")).strip(),
        "description": re.sub(r"\s+", " ", str(it.get("description") or "")).strip()[:300],
        "fileExtension": it.get("fileExtension"),
        "encodingFormat": it.get("encodingFormat"),
        "sizeInBytes": it.get("sizeInBytes"),
        "contentUrl": str(it.get("contentUrl") or "").split("?", 1)[0],
        "documentFolderId": it.get("documentFolderId"),
        "dateCreated": it.get("dateCreated"),
    }


def main() -> int:
    out = {"generated_at_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
           "note": "Listing metadata only (read-only probe). Absence of a hit is not evidence a document does not exist.",
           "folders": [], "searches": {}, "errors": []}
    data = get_json(f"{BASE}/o/headless-delivery/v1.0/sites/{ITD_SITE_ID}/document-folders?flatten=true&pageSize=500")
    if "_error" in data:
        out["errors"].append({"folders": data["_error"]})
    else:
        out["folders"] = [{"id": f.get("id"), "name": f.get("name"), "parentDocumentFolderId": f.get("parentDocumentFolderId"),
                           "numberOfDocuments": f.get("numberOfDocuments"), "numberOfDocumentFolders": f.get("numberOfDocumentFolders")}
                          for f in data.get("items") or []]
    terms = GENERAL_TERMS + DTAA_PARTNERS
    for term in terms:
        hits = []
        for page in (1, 2):
            data = get_json(f"{BASE}/o/headless-delivery/v1.0/sites/{ITD_SITE_ID}/documents?flatten=true&pageSize=100&page={page}&search={quote(term)}")
            if "_error" in data:
                out["errors"].append({term: data["_error"]})
                break
            hits += [slim(it) for it in data.get("items") or []]
            if page >= int(data.get("lastPage") or 1):
                break
            time.sleep(0.5)
        out["searches"][term] = hits
        time.sleep(0.5)
    # Documents in folders whose names suggest treaties / Acts / Rules.
    out["folder_documents"] = {}
    for f in out["folders"]:
        if re.search(r"dtaa|treat|agreement|convention|act|rule|law|legislat", str(f.get("name") or ""), re.I):
            data = get_json(f"{BASE}/o/headless-delivery/v1.0/document-folders/{f['id']}/documents?pageSize=500")
            if "_error" in data:
                out["errors"].append({f"folder {f['id']}": data["_error"]})
                continue
            out["folder_documents"][str(f["id"])] = [slim(it) for it in data.get("items") or []]
            time.sleep(0.5)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    total = sum(len(v) for v in out["searches"].values())
    print(f"PROBE folders={len(out['folders'])} search_hits={total} folder_docs={sum(len(v) for v in out['folder_documents'].values())} errors={len(out['errors'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
