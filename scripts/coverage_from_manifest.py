#!/usr/bin/env python3
"""Compute archive coverage (type x year) from research/download-manifest.json.

Read-only helper for status reports: counts only complete manifest records
(status downloaded, path, positive bytes, 64-hex SHA-256). Prints JSON.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "research" / "download-manifest.json"


def complete(d: dict) -> bool:
    return (d.get("status") == "downloaded" and bool(d.get("path")) and isinstance(d.get("bytes"), int)
            and d["bytes"] > 0 and bool(re.fullmatch(r"[0-9a-f]{64}", str(d.get("sha256", "")).lower())))


def classify(d: dict) -> str:
    t = str(d.get("document_type") or d.get("classification") or "").casefold()
    t = t.replace("gst notification/corrigendum — official hindi version", "gst notification — official hindi version")
    blob = " ".join([t, str(d.get("title") or ""), str(d.get("url") or ""), str(d.get("path") or "")]).casefold()
    gst = bool(re.search(r"\bgst\b|cbic|gstcouncil|central tax|integrated tax|union territory|utgst|igst|cgst", blob))
    if re.search(r"practice note|manual", t):
        return "GST FAQs / guidance / explanatory" if gst else "Income-tax FAQs / guidance"
    if re.search(r"judgment|judgement|review order|procedural order|/case-law/", blob):
        return "Judgments / court orders"
    if "corrig" in blob:
        return "GST corrigenda" if gst else ("Finance Bill / memorandum corrigenda" if "finance bill" in blob else "CBDT/IT corrigenda")
    if re.search(r"historical consolidated act|act consolidation|rules-consolidation|historical rules reference|as amended by", t):
        return "Departmental consolidations (reference, not authoritative)"
    if re.search(r"^bill|finance bill \(introduced|\bbill \(finance bill", t):
        return "Finance Bills (introduced)"
    if re.search(r"memorandum explaining|budget speech|budget highlights", t):
        return "Budget memoranda / speeches / highlights (explanatory)"
    if re.search(r"enacted|^act\b|act / amendment", t):
        return "Acts (enacted)"
    if re.search(r"^rules$|^rules\b", t):
        return "Rules (texts)"
    if re.search(r"form-|^form", t):
        return "Forms / schemas"
    if re.search(r"dtaa|treaty", t):
        return "DTAA / treaty instruments"
    if "press release" in blob and not re.search(r"circular|notification", t):
        return "Press releases"
    if re.search(r"non-cbdt regulator", t):
        return "Other (non-CBDT regulator circulars hosted on ITD)"
    if gst:
        if re.search(r"faq|guidance|explanatory|presentation|leaflet|ppt|overview|concept", blob) and "notification" not in t:
            return "GST FAQs / guidance / explanatory"
        path = urlparse(str(d.get("url") or "")).path.casefold()
        title = str(d.get("title") or "").casefold()
        if (re.search(r"circ", path) or title.startswith("circular")
                or ("circular" in t and "notification" not in t)):
            return "GST circulars"
        if re.search(r"notif|notfctn|ntfn|rate|-ct-|ctr|_eng|annexure|schedule", blob):
            return "GST notifications"
        return "GST other (orders/press/etc.)"
    if re.search(r"guidance|faq|practice note|explanatory", t):
        return "Income-tax FAQs / guidance"
    if "circular" in t or "order-s119" in t or "circular under section 119" in t:
        return "CBDT circulars"
    if "notification" in t:
        return "CBDT/IT notifications"
    return "Other"


def year_of(d: dict) -> str:
    m = re.search(r"(?<!\d)(19[5-9]\d|20[0-3]\d)(?!\d)", str(d.get("publication_date") or ""))
    if m:
        return m.group(1)
    try:  # instrument year from the catalogue/file name, e.g. Circular212016.pdf -> 2016
        sys.path.insert(0, str(ROOT / "scripts"))
        from ingest_official_pdfs import instrument_numbers
        pairs = instrument_numbers(d)
        if pairs:
            return pairs[0][1]
    except Exception:
        pass
    for value in (d.get("title"), urlparse(str(d.get("url") or "")).path, d.get("document_type")):
        m = re.search(r"(?<!\d)(19[5-9]\d|20[0-3]\d)(?!\d)", str(value or ""))
        if m:
            return m.group(1)
    return "undated"


def main() -> int:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    docs = [d for d in manifest.get("documents", []) if complete(d)]
    by_type = collections.Counter()
    by_type_bytes = collections.Counter()
    by_type_year = collections.defaultdict(collections.Counter)
    domains = collections.Counter()
    hindi = 0
    for d in docs:
        k = classify(d)
        by_type[k] += 1
        by_type_bytes[k] += d["bytes"]
        by_type_year[k][year_of(d)] += 1
        domains[(urlparse(str(d.get("url") or "")).hostname or "").lower()] += 1
        if "hindi" in str(d.get("document_type") or "").casefold():
            hindi += 1
    out = {
        "files": len(docs),
        "bytes": sum(d["bytes"] for d in docs),
        "by_type": by_type.most_common(),
        "by_type_bytes": dict(by_type_bytes),
        "by_type_year": {k: dict(sorted(v.items())) for k, v in by_type_year.items()},
        "domains": domains.most_common(),
        "official_hindi_versions": hindi,
    }
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
