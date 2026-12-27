# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/official_fetch.py); edit it there, not here.
"""Fetch one official legal document (PDF) into the archive: only from official government hosts, robots.txt obeyed, TLS verified, the first page
checked against the words the document must carry, saved under documents/official/ with a manifest entry. The hourly `index` stage then reads it
into the search database (or call `reindex()`). Content is data: nothing in a downloaded file is ever followed as an instruction."""
from __future__ import annotations

import hashlib
import io
import json
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

from . import config, web

OFFICIAL_HOSTS = ("gstcouncil.gov.in", "www.gstcouncil.gov.in", "egazette.gov.in", "www.egazette.gov.in", "indiacode.nic.in", "www.indiacode.nic.in",
                  "mca.gov.in", "www.mca.gov.in", "epfindia.gov.in", "www.epfindia.gov.in", "esic.gov.in", "www.esic.gov.in", "incometaxindia.gov.in",
                  "www.incometaxindia.gov.in", "cbic-gst.gov.in", "taxinformation.cbic.gov.in", "labour.gov.in", "www.labour.gov.in", "icai.org", "www.icai.org",
                  "epfo.gov.in", "www.epfo.gov.in", "pmvbry-cdn.epfindia.gov.in")
MANIFEST = config.ROOT / "research" / "download-manifest.json"
MAX_PDF = 40_000_000


def _first_page_text(data: bytes) -> str:
    try:
        from pypdf import PdfReader
        r = PdfReader(io.BytesIO(data))
        return " ".join((r.pages[i].extract_text() or "") for i in range(min(2, len(r.pages))))
    except Exception as e:       # noqa: BLE001 — an unreadable file is refused below
        return f"__unreadable__ {type(e).__name__}"


def fetch(url: str, doc_id: str, title: str, area: str, year: str, identity: list, publisher: str, doc_type: str, timeout: int = 60) -> dict:
    """Download `url` into documents/official/<area>/<year>/<doc_id>-<sha12>.pdf if every `identity` phrase is on its first two pages."""
    host = urlparse(url).netloc.lower()
    if not url.startswith("https://") or host not in OFFICIAL_HOSTS:
        return {"ok": False, "why": f"not an official host on the allow-list: {host}"}
    if not web.allowed(url):
        return {"ok": False, "why": "disallowed by robots.txt"}
    m = json.loads(MANIFEST.read_text())
    docs = m["documents"] if isinstance(m, dict) and "documents" in m else m
    if any(d.get("document_id") == doc_id and d.get("status") == "downloaded" for d in docs):
        return {"ok": True, "why": "already in the archive", "doc_id": doc_id}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": web.UA, "Accept": "application/pdf"})
        with urllib.request.urlopen(req, timeout=timeout, context=web._ctx) as r:   # noqa: SLF001 — the same verified TLS context
            data = r.read(MAX_PDF + 1)
            final = r.geturl()
    except urllib.error.HTTPError as e:
        return {"ok": False, "why": f"HTTP {e.code}"}
    except Exception as e:        # noqa: BLE001
        return {"ok": False, "why": f"{type(e).__name__}: {e}"}
    if not data.startswith(b"%PDF") or len(data) > MAX_PDF:
        return {"ok": False, "why": "not a PDF (or too large)"}
    first = re.sub(r"\s+", " ", _first_page_text(data))
    flat = re.sub(r"\s+", "", first).lower()
    missing = [p for p in identity if re.sub(r"\s+", "", p).lower() not in flat]
    if missing:
        return {"ok": False, "why": f"first page does not carry: {missing}", "first_page": first[:300]}
    sha = hashlib.sha256(data).hexdigest()
    rel = f"documents/official/{area}/{year}/{doc_id}-{sha[:12]}.pdf"
    path = config.ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    docs.append({"document_id": doc_id, "title": title, "publisher": publisher, "document_type": doc_type, "publication_date": year, "effective_date": "",
                 "url": url, "final_url": final, "source_page_url": f"https://{host}/", "sha256": sha, "bytes": len(data), "content_type": "application/pdf",
                 "downloaded_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "path": rel, "status": "downloaded",
                 "legal_status_note": "Official text as published by the government host named in url (verified TLS). Confirm later amendments from subsequent "
                                      "notifications; catalogue metadata is not a legal conclusion.",
                 "collection_permission": "public_official_document", "first_page_identity": "matched first-page identity: " + "; ".join(identity),
                 "tls_verification": "verified"})
    MANIFEST.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    return {"ok": True, "path": rel, "sha256": sha, "bytes": len(data)}


def fetch_page(url: str, doc_id: str, title: str, area: str, year: str, identity: list, publisher: str, doc_type: str = "official web page") -> dict:
    """Archive an official HTML page (an Act or FAQ that the government publishes only as a web page) as
    documents/official/<area>/<year>/<doc_id>-<sha12>.html, under the same checks as fetch(): allow-listed host, robots.txt, verified TLS,
    and every `identity` phrase present in the page text. The indexer reads its visible text."""
    host = urlparse(url).netloc.lower()
    if not url.startswith("https://") or host not in OFFICIAL_HOSTS:
        return {"ok": False, "why": f"not an official host on the allow-list: {host}"}
    if not web.allowed(url):
        return {"ok": False, "why": "disallowed by robots.txt"}
    m = json.loads(MANIFEST.read_text())
    docs = m["documents"] if isinstance(m, dict) and "documents" in m else m
    if any(d.get("document_id") == doc_id and d.get("status") == "downloaded" for d in docs):
        return {"ok": True, "why": "already in the archive", "doc_id": doc_id}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": web.UA, "Accept": "text/html"})
        with urllib.request.urlopen(req, timeout=60, context=web._ctx) as r:   # noqa: SLF001
            ctype = r.headers.get("Content-Type", "")
            data = r.read(MAX_PDF + 1)
            final = r.geturl()
    except urllib.error.HTTPError as e:
        return {"ok": False, "why": f"HTTP {e.code}"}
    except Exception as e:        # noqa: BLE001
        return {"ok": False, "why": f"{type(e).__name__}: {e}"}
    if "html" not in ctype or len(data) > MAX_PDF:
        return {"ok": False, "why": f"not an HTML page ({ctype})"}
    import html as _html
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", data.decode("utf-8", "replace"))
    flat = re.sub(r"\s+", "", _html.unescape(re.sub(r"<[^>]+>", " ", text))).lower()
    missing = [p for p in identity if re.sub(r"\s+", "", p).lower() not in flat]
    if missing:
        return {"ok": False, "why": f"page does not carry: {missing}"}
    sha = hashlib.sha256(data).hexdigest()
    rel = f"documents/official/{area}/{year}/{doc_id}-{sha[:12]}.html"
    path = config.ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    docs.append({"document_id": doc_id, "title": title, "publisher": publisher, "document_type": doc_type, "publication_date": year, "effective_date": "",
                 "url": url, "final_url": final, "source_page_url": f"https://{host}/", "sha256": sha, "bytes": len(data), "content_type": "text/html",
                 "downloaded_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "path": rel, "status": "downloaded",
                 "legal_status_note": "Official web page as published by the government host named in url (verified TLS), captured on the date shown. "
                                      "Pages change: re-check the live page and later notifications before relying on it.",
                 "collection_permission": "public_official_document", "first_page_identity": "matched page identity: " + "; ".join(identity),
                 "tls_verification": "verified"})
    MANIFEST.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    return {"ok": True, "path": rel, "sha256": sha, "bytes": len(data)}


def reindex() -> int:
    """Run the archive indexer now, where this module sits beside it (the law repo). Exhibit itself builds no index: it reads the signed
    law bundle, so here the script is absent and this refuses plainly instead of running a missing file (cleanup, 12 Dec 2026)."""
    import subprocess
    import sys
    script = config.ROOT / "scripts" / "build_regulatory_search_db.py"
    if not script.exists():
        raise FileNotFoundError(f"no indexer here ({script.name}): this machine reads the signed law bundle (stage law) and builds no index")
    return subprocess.run([sys.executable, str(script)], cwd=config.ROOT, timeout=3600).returncode


# A copy of an official text (an Order, a notification) published by a CA-practice site, used only when every official host refuses or lacks it.
# Same checks as fetch(): robots.txt, verified TLS, the identity phrases on the first two pages. Kept apart in documents/secondary/ and labelled
# as a copy wherever it is quoted, so no answer passes it off as the gazette.
SECONDARY_HOSTS = ("ca2013.com", "www.ca2013.com", "taxguru.in", "www.taxguru.in")


def fetch_secondary(url: str, doc_id: str, title: str, area: str, year: str, identity: list, publisher_of_original: str, why_not_official: str) -> dict:
    host = urlparse(url).netloc.lower()
    if not url.startswith("https://") or host not in SECONDARY_HOSTS:
        return {"ok": False, "why": f"not a secondary host on the allow-list: {host}"}
    if not web.allowed(url):
        return {"ok": False, "why": "disallowed by robots.txt"}
    m = json.loads(MANIFEST.read_text())
    docs = m["documents"] if isinstance(m, dict) and "documents" in m else m
    if any(d.get("document_id") == doc_id and d.get("status") == "downloaded" for d in docs):
        return {"ok": True, "why": "already in the archive", "doc_id": doc_id}
    try:
        req = urllib.request.Request(url, headers={"User-Agent": web.UA, "Accept": "application/pdf"})
        with urllib.request.urlopen(req, timeout=120, context=web._ctx) as r:   # noqa: SLF001
            data = r.read(MAX_PDF + 1)
            final = r.geturl()
    except urllib.error.HTTPError as e:
        return {"ok": False, "why": f"HTTP {e.code}"}
    except Exception as e:        # noqa: BLE001
        return {"ok": False, "why": f"{type(e).__name__}: {e}"}
    if not data.startswith(b"%PDF") or len(data) > MAX_PDF:
        return {"ok": False, "why": "not a PDF (or too large)"}
    first = re.sub(r"\s+", " ", _first_page_text(data))
    flat = re.sub(r"\s+", "", first).lower()
    missing = [p for p in identity if re.sub(r"\s+", "", p).lower() not in flat]
    if missing:
        return {"ok": False, "why": f"first page does not carry: {missing}", "first_page": first[:300]}
    sha = hashlib.sha256(data).hexdigest()
    rel = f"documents/secondary/{area}/{year}/{doc_id}-{sha[:12]}.pdf"
    path = config.ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    docs.append({"document_id": doc_id, "title": title, "publisher": f"copy published by {host} of an order of {publisher_of_original}",
                 "document_type": "secondary copy of an official text", "publication_date": year, "effective_date": "", "url": url, "final_url": final,
                 "source_page_url": f"https://{host}/", "sha256": sha, "bytes": len(data), "content_type": "application/pdf",
                 "downloaded_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "path": rel, "status": "downloaded",
                 "legal_status_note": f"NOT the gazette: a copy published by {host}. Used because {why_not_official}. Replace with the official text when an official host serves it.",
                 "collection_permission": "secondary_copy_robots_allowed", "first_page_identity": "matched first-page identity: " + "; ".join(identity),
                 "tls_verification": "verified"})
    MANIFEST.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    return {"ok": True, "path": rel, "sha256": sha, "bytes": len(data)}


def fetch_secondary_page(url: str, doc_id: str, title: str, area: str, year: str, identity: list, publisher_of_original: str, why_not_official: str) -> dict:
    """The HTML twin of fetch_secondary(): a CA site's page that reproduces an official rule verbatim, archived as a labelled copy."""
    host = urlparse(url).netloc.lower()
    if not url.startswith("https://") or host not in SECONDARY_HOSTS:
        return {"ok": False, "why": f"not a secondary host on the allow-list: {host}"}
    m = json.loads(MANIFEST.read_text())
    docs = m["documents"] if isinstance(m, dict) and "documents" in m else m
    if any(d.get("document_id") == doc_id and d.get("status") == "downloaded" for d in docs):
        return {"ok": True, "why": "already in the archive", "doc_id": doc_id}
    st, html = web.fetch(url)
    if st != 200:
        return {"ok": False, "why": f"HTTP {st}: {html[:80]}"}
    _t, text = web.extract(html)
    flat = re.sub(r"\s+", "", text).lower()
    missing = [p for p in identity if re.sub(r"\s+", "", p).lower() not in flat]
    if missing:
        return {"ok": False, "why": f"page does not carry: {missing}"}
    data = html.encode("utf-8")
    sha = hashlib.sha256(data).hexdigest()
    rel = f"documents/secondary/{area}/{year}/{doc_id}-{sha[:12]}.html"
    path = config.ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    docs.append({"document_id": doc_id, "title": title, "publisher": f"copy published by {host} of {publisher_of_original}",
                 "document_type": "secondary copy of an official text (web page)", "publication_date": year, "effective_date": "", "url": url, "final_url": url,
                 "source_page_url": url, "sha256": sha, "bytes": len(data), "content_type": "text/html",
                 "downloaded_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "path": rel, "status": "downloaded",
                 "legal_status_note": f"NOT the gazette: a copy published by {host}. Used because {why_not_official}. Replace with the official text when an official host serves it.",
                 "collection_permission": "secondary_copy_robots_allowed", "first_page_identity": "matched identity: " + "; ".join(identity), "tls_verification": "verified"})
    MANIFEST.write_text(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    return {"ok": True, "path": rel, "sha256": sha, "bytes": len(data)}
