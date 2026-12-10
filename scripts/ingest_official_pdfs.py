#!/usr/bin/env python3
"""Download only explicit AI-selected official PDF URLs queued in the repository.

This is a binary transfer helper, not a crawler and not a legal research agent.
Discovery, materiality assessment, cross-referencing and source selection happen
in the scheduled research task. This script validates and preserves PDF bytes.
"""
from __future__ import annotations

import hashlib
import io
import json
import re
import ssl
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlparse, urlunparse
from urllib.request import Request, urlopen

import certifi

try:
    from .queue_io import write_queue_json
except ImportError:
    from queue_io import write_queue_json

EGAZETTE_HOSTS = {"egazette.gov.in", "www.egazette.gov.in"}
# egazette.gov.in serves only its leaf certificate. The missing Let's Encrypt
# intermediates (YR1 and Root YR cross-signed by ISRG Root X1, from
# letsencrypt.org/certificates) are supplied here so that strict verification
# can build the full chain to a certifi trust anchor. They are chain-building
# material only: partial-chain trust is disabled, so a chain must still end at
# a root in certifi, and hostname checking stays on.
EXTRA_INTERMEDIATES = Path(__file__).resolve().parent.parent / "config" / "ca" / "egazette-intermediates.pem"


def strict_tls_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context(cafile=certifi.where())
    if EXTRA_INTERMEDIATES.exists():
        ctx.load_verify_locations(cafile=str(EXTRA_INTERMEDIATES))
    if hasattr(ssl, "VERIFY_X509_PARTIAL_CHAIN"):
        ctx.verify_flags &= ~ssl.VERIFY_X509_PARTIAL_CHAIN
    ctx.check_hostname = True
    ctx.verify_mode = ssl.CERT_REQUIRED
    return ctx
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
QUEUE_PATH = ROOT / "research" / "download-queue.json"
MANIFEST_PATH = ROOT / "research" / "download-manifest.json"
MAX_PDF_BYTES = 40 * 1024 * 1024
MAX_NEW_FILES_PER_RUN = 35
MAX_ITEMS_ATTEMPTED_PER_RUN = 50
MAX_TOTAL_BYTES_PER_RUN = 160 * 1024 * 1024
TIMEOUT = 40
RETRY_COOLDOWN_HOURS = 24

# Only Indian official government/court domains. Secondary publishers are never
# downloaded in bulk by this transport helper.
EXPLICIT_HOSTS = {
    "rbi.org.in",
    "www.rbi.org.in",
    "rbidocs.rbi.org.in",
    "incometaxindia.gov.in",
    "incometax.gov.in",
    "cbic-gst.gov.in",
    "api.sci.gov.in",
    "webapi.sci.gov.in",
    "sci.gov.in",
    "www.sci.gov.in",
    "delhihighcourt.nic.in",
    "www.delhihighcourt.nic.in",
    "supremecourtofindia.nic.in",
    "indiacode.nic.in",
    "www.indiacode.nic.in",
    "upload.indiacode.nic.in",
    "indiacode.gov.in",
    "www.indiacode.gov.in",
    "egazette.gov.in",
    "itat.gov.in",
    "cestat.gov.in",
    "www.cestat.gov.in",
    "gstcouncil.gov.in",
    "megpns.gov.in",
    "www.megpns.gov.in",
    "dgtr.gov.in",
    "www.dgtr.gov.in",
    "setu.dgtr.gov.in",
    "www.setu.dgtr.gov.in",
    "mea.gov.in",
    "www.mea.gov.in",
}

SOURCE_PERMISSION_POLICIES = {
    "www.sci.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.sci.gov.in/website-policies/","reason":"Supreme Court of India Copyright Policy permits reproduction with due and prominent source acknowledgement; material identified as third-party copyright is excluded."},
    "sci.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.sci.gov.in/website-policies/","reason":"Supreme Court of India Copyright Policy permits reproduction with due and prominent source acknowledgement; material identified as third-party copyright is excluded."},
    "api.sci.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.sci.gov.in/website-policies/","reason":"Supreme Court of India Copyright Policy permits reproduction with due and prominent source acknowledgement; material identified as third-party copyright is excluded."},
    "webapi.sci.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.sci.gov.in/website-policies/","reason":"Supreme Court of India Copyright Policy permits reproduction with due and prominent source acknowledgement; material identified as third-party copyright is excluded."},
    "megpns.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://megpns.gov.in/terms.html","reason":"Printing and Stationery Department, Government of Meghalaya, permits accurate reproduction of site materials with prominent source acknowledgement; material explicitly identified as third-party copyright is excluded."},
    "www.megpns.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://megpns.gov.in/terms.html","reason":"Printing and Stationery Department, Government of Meghalaya, permits accurate reproduction of site materials with prominent source acknowledgement; material explicitly identified as third-party copyright is excluded."},
    "egazette.gov.in": {"mode":"terms_review_pending","policy_url":"https://egazette.gov.in/Aboutus.aspx","reason":"The Department of Publication identifies the Controller of Publications as holding copyright in Gazette publications and warns against infringement. No blanket reproduction licence is stated. Hold media unless an exact canonical Gazette PDF and publication identity satisfy the verified Copyright Act section 52(1)(q)(i) exception (which excludes Acts), an Act is reproduced with commentary/original matter under section 52(1)(q)(ii), or item-specific written permission is evidenced."},
    "www.egazette.gov.in": {"mode":"terms_review_pending","policy_url":"https://egazette.gov.in/Aboutus.aspx","reason":"The Department of Publication identifies the Controller of Publications as holding copyright in Gazette publications and warns against infringement. No blanket reproduction licence is stated. Hold media unless an exact canonical Gazette PDF and publication identity satisfy the verified Copyright Act section 52(1)(q)(i) exception (which excludes Acts), an Act is reproduced with commentary/original matter under section 52(1)(q)(ii), or item-specific written permission is evidenced."},
    "delhihighcourt.nic.in": {"mode":"written_permission","policy_url":"https://delhihighcourt.nic.in/web/copyright-policy","reason":"High Court of Delhi Copyright Policy requires proper permission by email before reproduction; its Terms & Conditions limit downloads to personal/non-commercial use and prohibit storing site material in any public or private electronic retrieval system without prior written permission."},
    "www.delhihighcourt.nic.in": {"mode":"written_permission","policy_url":"https://delhihighcourt.nic.in/web/copyright-policy","reason":"High Court of Delhi Copyright Policy requires proper permission by email before reproduction; its Terms & Conditions limit downloads to personal/non-commercial use and prohibit storing site material in any public or private electronic retrieval system without prior written permission."},
    "dgtr.gov.in": {"mode":"written_permission","policy_url":"https://dgtr.gov.in/en/website-policy","reason":"DGTR Website Policy section 1 requires prior email permission before reproducing website material; direct linking is permitted."},
    "www.dgtr.gov.in": {"mode":"written_permission","policy_url":"https://dgtr.gov.in/en/website-policy","reason":"DGTR Website Policy section 1 requires prior email permission before reproducing website material; direct linking is permitted."},
    "mea.gov.in": {"mode":"written_permission","policy_url":"https://www.mea.gov.in/copyright-policy-mea.htm","reason":"MEA Copyright Policy prohibits partial or full reproduction without due permission; no written grant is recorded. Direct-link permission is not inferred."},
    "www.mea.gov.in": {"mode":"written_permission","policy_url":"https://www.mea.gov.in/copyright-policy-mea.htm","reason":"MEA Copyright Policy prohibits partial or full reproduction without due permission; no written grant is recorded. Direct-link permission is not inferred."},
    "gstcouncil.gov.in": {"mode":"written_permission","policy_url":"https://www.gstcouncil.gov.in/copyright-policy","reason":"GST Council Copyright Policy requires prior email permission for reproduction; third-party material also requires rights-holder permission."},
    "www.gstcouncil.gov.in": {"mode":"written_permission","policy_url":"https://www.gstcouncil.gov.in/copyright-policy","reason":"GST Council Copyright Policy requires prior email permission for reproduction; third-party material also requires rights-holder permission."},
    "courier.cbic.gov.in": {"mode":"written_permission","policy_url":"https://courier.cbic.gov.in/website-policy.jsp","reason":"ECCS Website Policy permits direct links but requires prior email permission before reproducing portal material."},
    "jawaharcustoms.gov.in": {"mode":"written_permission","policy_url":"https://jawaharcustoms.gov.in/information.aspx?PageID=3899","reason":"The official Jawaharlal Nehru Custom House Public Notice catalogue displays an all-rights-reserved footer; no reproduction licence or written permission was located. Direct links are not permission to reproduce."},
    "www.jawaharcustoms.gov.in": {"mode":"written_permission","policy_url":"https://jawaharcustoms.gov.in/information.aspx?PageID=3899","reason":"The official Jawaharlal Nehru Custom House Public Notice catalogue displays an all-rights-reserved footer; no reproduction licence or written permission was located. Direct links are not permission to reproduce."},
    "setu.dgtr.gov.in": {"mode":"terms_review_pending","policy_url":"https://setu.dgtr.gov.in/Notifications","reason":"No separate SETU reproduction policy was independently located; hold media pending terms review or permission."},
    "www.setu.dgtr.gov.in": {"mode":"terms_review_pending","policy_url":"https://setu.dgtr.gov.in/Notifications","reason":"No separate SETU reproduction policy was independently located; hold media pending terms review or permission."},
    "incometaxindia.gov.in": {"mode":"terms_review_pending","policy_url":"https://www.incometaxindia.gov.in/","reason":"This host displays an all-rights-reserved notice and no host-specific reproduction licence was located."},
    "www.incometaxindia.gov.in": {"mode":"terms_review_pending","policy_url":"https://www.incometaxindia.gov.in/","reason":"This host displays an all-rights-reserved notice and no host-specific reproduction licence was located."},
    "naccustoms.gov.in": {"mode":"terms_review_pending","policy_url":"https://www.naccustoms.gov.in/website_policy.php","reason":"NAC policy permits direct links without prior permission but says reproduction is subject to appropriate permission wherever required; no blanket reproduction licence is recorded. Hold media pending item-level permission or a verified statutory exception."},
    "www.naccustoms.gov.in": {"mode":"terms_review_pending","policy_url":"https://www.naccustoms.gov.in/website_policy.php","reason":"NAC policy permits direct links without prior permission but says reproduction is subject to appropriate permission wherever required; no blanket reproduction licence is recorded. Hold media pending item-level permission or a verified statutory exception."},
    "cbic-gst.gov.in": {"mode":"terms_review_pending","policy_url":"https://cbic-gst.gov.in/","reason":"CBIC-GST terms permit direct linking but no general reproduction licence was identified."},
    "taxinformation.cbic.gov.in": {"mode":"terms_review_pending","policy_url":"https://taxinformation.cbic.gov.in/","reason":"No reproduction licence was identified for the CBIC Tax Information Portal; strict-TLS cooldown also applies."},
    "www.cbic.gov.in": {"mode":"terms_review_pending","policy_url":"https://www.cbic.gov.in/","reason":"A reproduction licence for this CBIC host was not located."},
    "cestat.gov.in": {"mode":"written_permission","policy_url":"https://cestat.gov.in/copyright","reason":"CESTAT Copyright Policy permits viewing, downloading and printing for personal or official use with source acknowledgement, but prohibits commercial use without permission; require written permission before reproducing CESTAT content for this commercial collector."},
    "www.cestat.gov.in": {"mode":"written_permission","policy_url":"https://cestat.gov.in/copyright","reason":"CESTAT Copyright Policy permits viewing, downloading and printing for personal or official use with source acknowledgement, but prohibits commercial use without permission; require written permission before reproducing CESTAT content for this commercial collector."},
    "indiacode.nic.in": {"mode":"terms_review_pending","policy_url":"https://indiacode.gov.in/","reason":"Legacy India Code portal remains indexed; no reproduction licence was verified. Keep media pending terms review; standalone Acts also require separate section 52(1)(q)(ii) review."},
    "www.indiacode.nic.in": {"mode":"terms_review_pending","policy_url":"https://indiacode.gov.in/","reason":"Legacy India Code search pages remain indexed, but the live home page timed out in this check; no reproduction licence was verified."},
    "upload.indiacode.nic.in": {"mode":"terms_review_pending","policy_url":"https://indiacode.gov.in/","reason":"Official India Code upload host is indexed; no reproduction licence was verified. Keep media pending terms review."},
    "indiacode.gov.in": {"mode":"terms_review_pending","policy_url":"https://indiacode.gov.in/","reason":"New official India Code portal is live alongside the legacy .nic.in search interface; no reproduction licence was verified. Keep media pending terms review; standalone Acts also require separate section 52(1)(q)(ii) review."},
    "www.indiacode.gov.in": {"mode":"terms_review_pending","policy_url":"https://indiacode.gov.in/","reason":"New official India Code portal is live alongside the legacy .nic.in search interface; no reproduction licence was verified. Keep media pending terms review; standalone Acts also require separate section 52(1)(q)(ii) review."},
    "incometax.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies","reason":"The Income Tax e-Filing Copyright Policy permits reproduction free of charge subject to accuracy, source acknowledgement and third-party exclusion."},
    "www.incometax.gov.in": {"mode":"public_reproduction_licence","policy_url":"https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies","reason":"The Income Tax e-Filing Copyright Policy permits reproduction free of charge subject to accuracy, source acknowledgement and third-party exclusion."},
}

CANONICAL_HOSTS = {
    host[4:] if host.startswith("www.") else host
    for host in EXPLICIT_HOSTS
}


CBIC_HOSTS = {"cbic-gst.gov.in", "www.cbic-gst.gov.in"}
# indiacode.nic.in sits behind Akamai and its origin is often slow (Akamai 504 after
# ~60 s, or read timeouts). Per the user, network/DNS/timeouts are environment issues:
# retry with backoff and a longer read timeout, and never treat them as absence.
SLOW_HOSTS = {"indiacode.nic.in", "www.indiacode.nic.in"}
SLOW_HOST_TIMEOUT = 150
SLOW_HOST_RETRY_SLEEPS = (20, 60)
SLOW_HOST_BACKOFF_HOURS = 2
CBIC_PACING_SECONDS = 2
RESET_RETRY_SECONDS = 15


def request_safe_url(url: str) -> str:
    """Percent-encode spaces and other unsafe characters that portals leave in hrefs."""
    p = urlparse(url)
    return urlunparse(p._replace(path=quote(p.path, safe="/%:@!$&'()*+,;=-._~")))


def canonical_url(value: str) -> str:
    """Canonicalize equivalent official URLs, including www/non-www aliases."""
    try:
        p = urlparse(str(value or "").strip())
        if p.scheme.lower() not in {"http", "https"} or not p.netloc:
            return str(value or "").strip()
        host = (p.hostname or "").lower().rstrip(".")
        if host.startswith("www.") and host[4:] in CANONICAL_HOSTS:
            host = host[4:]
        netloc = host
        if p.port:
            netloc = f"{host}:{p.port}"
        path = re.sub(r"%20", " ", p.path, flags=re.I)
        path = quote(path, safe="/%:@!$&'()*+,;=-._~")
        return urlunparse((p.scheme.lower(), netloc, path, p.params, p.query, ""))
    except ValueError:
        return str(value or "").strip()


def source_host_key(url: str) -> str:
    """Return a cooldown key; normalize the observed Income Tax India apex/www alias."""
    try:
        host = (urlparse(str(url or "")).hostname or "").lower().rstrip(".")
        if host in {"incometaxindia.gov.in", "www.incometaxindia.gov.in"}:
            return "www.incometaxindia.gov.in"
        if host in {"mea.gov.in", "www.mea.gov.in"}:
            return "www.mea.gov.in"
        return host
    except ValueError:
        return ""


def alternate_urls(url: str) -> list[str]:
    """cbic-gst.gov.in serves many files only under /hindi/pdf/ even when the
    English listing links /pdf/ (and vice versa); try the twin path on HTTP 404."""
    p = urlparse(url)
    if (p.hostname or "").lower() not in CBIC_HOSTS:
        return []
    if p.path.startswith("/hindi/pdf/"):
        return [urlunparse(p._replace(path=p.path[len("/hindi"):]))]
    if p.path.startswith("/pdf/"):
        return [urlunparse(p._replace(path="/hindi" + p.path))]
    return []


def now_utc() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def write_json(path: Path, value) -> None:
    if path.resolve() == QUEUE_PATH.resolve() and isinstance(value, dict):
        write_queue_json(path, value)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def official_https_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        host = (parsed.hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    if parsed.scheme != "https" or not host or parsed.username or parsed.password:
        return False
    return (
        host in EXPLICIT_HOSTS
        or host.endswith(".gov.in")
        or host.endswith(".nic.in")
    )


def safe_slug(value: str, max_len: int = 90) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return (slug[:max_len].strip("-") or "official-document")


def category_for(item: dict) -> str:
    raw = (item.get("category") or item.get("document_type") or item.get("item_type") or "").lower()
    if any(s in raw for s in ("income", "direct-tax", "direct tax", "assessment", "tds", "tcs")):
        return "income-tax"
    if any(s in raw for s in ("judgment", "judgement", "court", "tribunal", "case", "order")):
        return "case-law"
    if any(s in raw for s in ("gst", "indirect", "cgst", "igst", "cess")):
        return "gst"
    if any(s in raw for s in ("securities", "sebi", "stock exchange", "capital market")):
        return "securities"
    if any(s in raw for s in ("banking", "reserve bank", "rbi", "monetary")):
        return "banking"
    if any(s in raw for s in ("insurance", "irdai")):
        return "insurance"
    if any(s in raw for s in ("pension", "pfrda")):
        return "pension"
    if any(s in raw for s in ("insolvency", "ibbi", "bankruptcy")):
        return "insolvency"
    if any(s in raw for s in ("company-law", "mca", "corporate affairs", "companies act")):
        return "company-law"
    if any(s in raw for s in ("ifsca", "financial services centre")):
        return "ifsca"
    return "official-law"


def valid_pdf(data: bytes, content_type: str) -> bool:
    return data.startswith(b"%PDF-") and (
        "pdf" in content_type.lower()
        or data[:1024].lstrip().startswith(b"%PDF-")
    )


def normalize_text(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").casefold())


def complete_record(record: dict) -> bool:
    return (
        record.get("status") == "downloaded"
        and bool(record.get("path"))
        and isinstance(record.get("bytes"), int)
        and record.get("bytes", 0) > 0
        and bool(re.fullmatch(r"[0-9a-f]{64}", str(record.get("sha256", "")).lower()))
    )


def find_existing_official_content_duplicate(
    documents: list[dict], digest: str, byte_count: int
) -> dict | None:
    """Find an already verified official-archive path for identical PDF bytes.

    Raw/imported corpus copies are deliberately excluded: a verified document
    should still receive a canonical documents/official/ path when only a raw
    archive copy exists.
    """
    for record in documents:
        if not isinstance(record, dict) or not complete_record(record):
            continue
        path = str(record.get("path") or "").replace("\\", "/")
        if not path.startswith("documents/official/"):
            continue
        if str(record.get("sha256") or "").lower() != digest.lower():
            continue
        if int(record.get("bytes", 0) or 0) != int(byte_count):
            continue
        return record
    return None


def parse_utc(value: str | None):
    if not value:
        return None
    try:
        parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def cooldown_hours_for_error(error: str) -> int:
    """Apply host cooldowns only to transport/access failures, not identity mismatches."""
    text = str(error or "").casefold()
    if any(term in text for term in (
        "http 403", "403 forbidden", "certificate_verify_failed",
        "certificate verify failed", "ssl:",
    )):
        return 24
    if "http 429" in text or "too many requests" in text:
        return 6
    if re.search(r"\bhttp 5\d\d\b", text) or any(term in text for term in (
        "timed out", "timeout", "urlerror", "no address associated with hostname",
        "name or service not known", "temporary failure in name resolution",
    )):
        return 2
    return 0


def active_source_cooldowns(manifest: dict, now: datetime) -> dict:
    """Derive per-host cooldowns from recent failures; successful later retrieval clears them."""
    lookback = now - timedelta(hours=48)
    successes = {}
    for record in manifest.get("documents") or []:
        if not isinstance(record, dict) or record.get("status") != "downloaded":
            continue
        success_at = parse_utc(record.get("archived_at_utc") or record.get("downloaded_at_utc"))
        if success_at is None:
            continue
        urls = [record.get("url"), record.get("final_url")]
        source_urls = record.get("source_urls") or []
        urls.extend(source_urls if isinstance(source_urls, list) else [source_urls])
        for value in urls:
            host = source_host_key(value)
            if host and success_at > successes.get(host, datetime.min.replace(tzinfo=timezone.utc)):
                successes[host] = success_at

    cooldowns = {}
    for attempt in manifest.get("attempts") or []:
        if not isinstance(attempt, dict):
            continue
        attempted_at = parse_utc(attempt.get("attempted_at_utc"))
        if attempted_at is None or attempted_at < lookback:
            continue
        hours = cooldown_hours_for_error(attempt.get("error") or "")
        if not hours:
            continue
        until = attempted_at + timedelta(hours=hours)
        if until <= now:
            continue
        urls = [attempt.get("url"), attempt.get("final_url")]
        for value in urls:
            host = source_host_key(value)
            if not host or (host in successes and successes[host] >= attempted_at):
                continue
            current = cooldowns.get(host)
            if current is None or until > current["until_dt"]:
                cooldowns[host] = {
                    "until_dt": until,
                    "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                    "reason": str(attempt.get("error") or ""),
                    "last_failure_at_utc": str(attempt.get("attempted_at_utc") or ""),
                }
    return cooldowns


def matching_manifest_record(item: dict, records: list[dict]):
    url = (item.get("pdf_url") or item.get("direct_document_url") or "").strip()
    url_key = canonical_url(url) if url else ""
    document_id = str(item.get("document_id") or "")
    gazette_id = str(item.get("gazette_id") or "")
    for record in records:
        if not complete_record(record):
            continue
        source_urls = record.get("source_urls") or []
        if not isinstance(source_urls, list):
            source_urls = [source_urls]
        record_urls = {
            canonical_url(str(value))
            for value in (record.get("url"), record.get("final_url"), *source_urls)
            if value
        }
        if url_key and url_key in record_urls:
            return record
        if document_id and document_id == str(record.get("document_id") or ""):
            return record
        if gazette_id:
            record_text = normalize_text(" ".join([
                str(record.get("document_id") or ""),
                str(record.get("title") or ""),
                str(record.get("url") or ""),
                str(record.get("final_url") or ""),
                str(record.get("path") or ""),
            ]))
            if normalize_text(gazette_id) in record_text:
                return record
    return None



def instrument_numbers(item: dict) -> list[tuple[str, str]]:
    """(number, year) pairs named by the catalogue entry or its PDF file name."""
    texts = list(item.get("identity_terms") or []) + [str(item.get("title") or "")]
    for key in ("pdf_url", "url"):
        path = urlparse(str(item.get(key) or "")).path
        texts += [seg for seg in path.split("/") if seg.lower().endswith(".pdf")]
    pairs = []
    for text in texts:
        text = str(text or "")
        # Compact portal file names such as Circular212016.pdf, circular8_2015.pdf,
        # notification682016.pdf, CircularNo.4_29062009.pdf or Circular_21_19.pdf.
        stem = re.sub(r"\.(?:hi\.)?pdf$", "", text.rsplit("/", 1)[-1], flags=re.I)
        compact = re.match(r"(?:hn)?(?:circular|notification)[-_ .]*(?:no[-_ .]*)?0*(\d{1,3})[-_ .]*"
                           r"(?:(\d{2})(\d{2})((?:19|20)\d{2})|((?:19|20)\d{2})|(\d{2}))$", stem, flags=re.I)
        if compact:
            number = compact.group(1)
            if compact.group(4):
                year = compact.group(4)
            elif compact.group(5):
                year = compact.group(5)
            else:
                year = "20" + compact.group(6)
            if (number, year) not in pairs:
                pairs.append((number, year))
        # Drop calendar dates (22.12.2020, 22-12-2020) so they are not read as numbers.
        text = re.sub(r"\b\d{1,2}[./-]\d{1,2}[./-](?:19|20)\d{2}\b", " ", text)
        for match in re.finditer(r"\b(?:Advisory\s*(?:No\.?)?\s*)?0*(\d{1,3})\s*/\s*SYS\s*/\s*WZU\s*/\s*((?:19|20)\d{2})\b", text, flags=re.I):
            pair = (str(int(match.group(1))), match.group(2))
            if pair not in pairs:
                pairs.append(pair)
        for match in re.finditer(r"(?<!\d)0*(\d{1,3})\s*(?:/|_|-|\s+of\s+|of)\s*((?:19|20)\d{2})(?!\d)", text, flags=re.I):
            pair = (match.group(1), match.group(2))
            if pair not in pairs:
                pairs.append(pair)
    return pairs[:4]


def statutory_order_numbers(item: dict) -> list[tuple[str, str]]:
    """(S.O./G.S.R. number, year) from portal file names like notification-so125-2005.pdf,
    notification-gsr37-2000.pdf or notification-1136-2006.pdf (four-digit S.O. numbers)."""
    out = []
    for key in ("pdf_url", "url"):
        for seg in urlparse(str(item.get(key) or "")).path.split("/"):
            m = re.match(r"notification[-_](?:(so|gsr)[-_]?)?(\d{1,4})[-_]((?:19|20)\d{2})\.pdf$", seg, flags=re.I)
            if m and (m.group(1) or len(m.group(2)) == 4):
                pair = ((m.group(1) or "so").lower(), m.group(2), m.group(3))
                if pair not in out:
                    out.append(pair)
    return out


def ocr_first_page(data: bytes) -> str:
    """OCR page 1 with pdftoppm + tesseract (eng+hin); returns "" if unavailable."""
    import os, shutil, subprocess, tempfile
    if not (shutil.which("pdftoppm") and shutil.which("tesseract")):
        return ""
    try:
        with tempfile.TemporaryDirectory() as tmp:
            pdf = os.path.join(tmp, "in.pdf")
            with open(pdf, "wb") as fh:
                fh.write(data)
            subprocess.run(["pdftoppm", "-r", "200", "-f", "1", "-l", "1", "-png", pdf, os.path.join(tmp, "p")], check=True, timeout=120, capture_output=True)
            pngs = sorted(f for f in os.listdir(tmp) if f.endswith(".png"))
            if not pngs:
                return ""
            out = subprocess.run(["tesseract", os.path.join(tmp, pngs[0]), "-", "-l", "eng+hin"], timeout=180, capture_output=True)
            return out.stdout.decode("utf-8", "ignore").strip()
    except Exception:
        return ""


def gstat_naa_summary_identity_ok(first_page_text: str, item: dict) -> tuple[bool, str] | None:
    """Match the official GSTAT/NAA APL-04A summary sheet on page 1.

    NAA-hosted GSTAT final-order PDFs begin with a GST APL-04A order-summary
    sheet. The actual "FINAL ORDER" heading is on a later page, so requiring
    that phrase on page 1 rejects genuine orders. This fallback remains strict:
    the official NAA host, queue case number, respondent, order date, GSTAT
    heading, APL-04A form and summary-sheet heading must all match on page 1.
    """
    source_url = str(item.get("pdf_url") or item.get("url") or "")
    source_host = (urlparse(source_url).hostname or "").lower()
    if source_host not in {"naa.gov.in", "www.naa.gov.in"}:
        return None
    document_id = str(item.get("document_id") or "")
    if not document_id.startswith("gstat-naa-final-order-"):
        return None

    case_match = re.search(r"napa-(\d+)-pb-2025(?:-|$)", document_id, flags=re.I)
    if not case_match:
        return False, "GSTAT/NAA summary identity has no NAPA case number in the queue identity"
    case_number = f"NAPA/{int(case_match.group(1))}/PB/2025"
    page_norm = normalize_text(first_page_text)
    if normalize_text(case_number) not in page_norm:
        return False, f"GSTAT/NAA first page does not contain {case_number}"

    groups = item.get("identity_groups")
    if not isinstance(groups, list) or len(groups) < 3:
        return False, "GSTAT/NAA summary identity lacks respondent/date identity groups"
    party_group = groups[0] if isinstance(groups[0], list) else [groups[0]]
    party_matches = []
    for term in party_group:
        party = re.sub(r"^\s*m\s*/\s*s\.?\s*", "", str(term or ""), flags=re.I).strip()
        party_norm = normalize_text(party)
        # Short but distinctive respondent names such as "C.G. Foods"
        # normalize to seven characters; the case number, date and form
        # markers provide the remaining independent identity checks.
        if len(party_norm) >= 6:
            party_matches.append(party_norm)
    if not party_matches or not any(party in page_norm for party in party_matches):
        return False, "GSTAT/NAA first page does not contain the expected respondent name"

    date_variants = set()
    for group in groups:
        terms = group if isinstance(group, list) else [group]
        for term in terms:
            raw = str(term or "").strip()
            for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y", "%d-%m-%Y"):
                try:
                    parsed = datetime.strptime(raw, fmt)
                except ValueError:
                    continue
                date_variants.update({
                    parsed.strftime("%d/%m/%Y"),
                    parsed.strftime("%d.%m.%Y"),
                    parsed.strftime("%d-%m-%Y"),
                })
                break
    if not date_variants or not any(normalize_text(value) in page_norm for value in date_variants):
        return False, "GSTAT/NAA first page does not contain the expected order date"

    required_markers = (
        "gstat",
        "formgstapl04a",
        "summaryoftheorderanddemandafterissueoforderbythegstappellatetribunal",
        "dateoforder",
    )
    missing_markers = [marker for marker in required_markers if marker not in page_norm]
    if missing_markers:
        return False, f"GSTAT/NAA first-page summary is missing required markers {missing_markers}"

    return True, f"matched GSTAT/NAA first-page summary identity: {case_number}, respondent and order date"


def first_page_identity_ok(data: bytes, item: dict) -> tuple[bool, str]:
    """Require readable first-page text that identifies the expected instrument."""
    try:
        reader = PdfReader(io.BytesIO(data), strict=False)
        if not reader.pages:
            return False, "PDF contains no pages"
        first_page = (reader.pages[0].extract_text() or "").strip()
        # Treaty PDFs often open with a cover, an image-only page or the CBDT
        # (Hindi) press release; pages 2-3 are read for treaty items only.
        later_pages = ""
        if re.search(r"dtaa|treaty", str(item.get("document_class") or "") + " " + str(item.get("document_type") or ""), re.I):
            for page in reader.pages[1:3]:
                try:
                    later_pages += "\n" + (page.extract_text() or "")
                except Exception:
                    pass
    except Exception as exc:
        return False, f"first-page parser error: {type(exc).__name__}"
    ocr_used = False
    if len(first_page) < 8:
        # No usable text layer: try OCR of page 1 (tesseract, eng+hin).
        ocr_text = ocr_first_page(data)
        if len(ocr_text) >= 200:
            first_page = ocr_text
            ocr_used = True
    if len(first_page) < 8:
        # Catalogue metadata cannot substitute for first-page identity. If the
        # text layer and OCR both fail, retain the PDF for manual review.
        return False, "first page has no usable text; retain for manual review"
    page_norm = normalize_text(first_page)
    # CBIC Customs courier advisories use a distinct identity format, e.g.
    # "Advisory No. 09/SYS/WZU/2026". Match that exact issuer/number/year on
    # page 1; do not weaken the generic identity check or rely on the filename.
    source_url = str(item.get("pdf_url") or item.get("url") or "")
    source_host = (urlparse(source_url).hostname or "").lower()
    advisory_context = f"{item.get('title') or ''} {item.get('document_type') or ''} {source_url}"
    if source_host == "courier.cbic.gov.in" and re.search(r"advisory", advisory_context, re.I):
        for number, year in instrument_numbers(item):
            number_value = str(int(number))
            advisory_pattern = (r"\bAdvisory\s*No\.?\s*0*" + re.escape(number_value)
                                + r"\s*/\s*SYS\s*/\s*WZU\s*/\s*" + re.escape(year) + r"\b")
            if re.search(advisory_pattern, first_page, flags=re.I):
                return True, f"matched CBIC Customs advisory identity: Advisory No. {int(number):02d}/SYS/WZU/{year}"
    # Treaty texts (DTAA / TIEA / protocols) carry no instrument number. Require the
    # first page to be a double-taxation / tax-information instrument AND to name
    # the treaty partner taken from the catalogue title or file name.
    if re.search(r"dtaa|treaty", str(item.get("document_class") or "") + " " + str(item.get("document_type") or ""), re.I):
        _src = f"{item.get('title') or ''} {urlparse(str(item.get('pdf_url') or '')).path}"
        _m = re.search(r"(?:agreement|dtaa|convention|protocol|tiea)[-_ ]+(?:with|between[-_ ]+india[-_ ]+and)[-_ ]+([a-z][a-z-]*?)(?:[-_ ](?:signed|amending|protocol|dtaa|20\d\d)|\.pdf|$)", _src, re.I)
        if _m:
            partner = _m.group(1).replace("-", " ").strip()
            _instrument = r"double\s+taxation|fiscal\s+evasion|exchange\s+of\s+information|tax(?:es)?\s+on\s+income"
            if (re.search(_instrument, first_page, re.I)
                    and re.search(r"\b" + re.escape(partner) + r"\b", first_page, re.I)):
                return True, f"matched treaty first page: double-taxation/tax-information instrument naming {partner}"
            # Page 2-3 text: must itself be the treaty text (Agreement/Convention between
            # ... and <partner> for the avoidance of double taxation ...), not a press note.
            if (later_pages and re.search(r"(?:agreement|convention|protocol)\s+between", later_pages, re.I)
                    and re.search(_instrument, later_pages, re.I)
                    and re.search(r"\b" + re.escape(partner) + r"\b", later_pages, re.I)):
                return True, f"matched treaty text on page 2-3 (page 1 is a cover/press page): agreement/convention between India and {partner}"
            if re.search("प्रेस\\s*विज्ञ", first_page[:600]):
                snippet = re.sub(r"\s+", " ", first_page[:300]).strip()
                return False, f"treaty item is a CBDT Hindi press release (प्रेस विज्ञप्ति), not the treaty text; pages 2-3 have no treaty text naming {partner}; first-page text: {snippet}"
    identity_groups = item.get("identity_groups")
    if identity_groups:
        missing_groups = []
        for group in identity_groups:
            terms = group if isinstance(group, list) else [group]
            normalized_terms = [normalize_text(term) for term in terms if normalize_text(term)]
            if not any(term in page_norm for term in normalized_terms):
                missing_groups.append([str(term) for term in terms])
        if missing_groups:
            # GSTAT/NAA final orders use a page-1 APL-04A summary sheet; the
            # "Final Order" heading is on a later page. Match the actual page-1
            # case number, respondent and order date instead of weakening the
            # generic identity rule for other official sources.
            naa_match = gstat_naa_summary_identity_ok(first_page, item)
            if naa_match is not None and naa_match[0]:
                return naa_match
            if naa_match is not None and not ocr_used:
                ocr_text = ocr_first_page(data)
                if len(ocr_text) >= 200:
                    ocr_match = gstat_naa_summary_identity_ok(ocr_text, item)
                    if ocr_match is not None and ocr_match[0]:
                        return ocr_match
            return False, (
                "first-page identity missing required groups "
                f"{missing_groups}; Gazette ID/title metadata alone is insufficient"
            )
        return True, f"matched all {len(identity_groups)} required first-page identity groups"
    candidates = item.get("identity_terms") or []
    if isinstance(candidates, str):
        candidates = [candidates]
    candidates = list(candidates) + [
        item.get("gazette_id", ""),
        item.get("title", ""),
        item.get("document_id", ""),
    ]
    for candidate in candidates:
        candidate_text = str(candidate or "").strip()
        # Catalogue rows often append publication dates to the instrument ID,
        # while the actual first page prints the ID and instrument name first.
        # Compare the full candidate and a date-free leading identity, never the
        # filename alone.
        variants = [candidate_text]
        leading = re.sub(r"\s+(?:dated|dt\.?)(?:\s.*)?$", "", candidate_text, flags=re.I).strip(" -–.,;:")
        if leading and leading != candidate_text:
            variants.append(leading)
        for variant in variants:
            candidate_norm = normalize_text(variant)
            if len(candidate_norm) >= 8 and candidate_norm in page_norm:
                return True, f"matched first-page identity: {variant[:100]}"
    # Instrument number printed on the page, e.g. "Circular No. 17/2014",
    # "Notification No. 52/2019-Central Tax", "No.17 of 2014" or Hindi "सं. 52/2019".
    # The number/year pair must come from catalogue metadata (identity terms,
    # title or the PDF file name in the URL path), and the page must print it
    # right after a "No." marker, so a bare year or page number cannot match.
    # OCR text layers often read the digit 0 as the letter O ("19/2O16").
    ocr_page = first_page[:1500]
    ocr_page = re.sub(r"(?<=\d)[Oo](?=\d)", "0", ocr_page)
    for number, year in instrument_numbers(item):
        # Hindi CBDT circulars print the year first: "2016 का परिपत्र सं. 17".
        if re.search(re.escape(year) + r"\s*का\s*\S{1,12}\s*सं\s*\.?\s*0*" + re.escape(number) + r"(?!\d)", ocr_page):
            return True, f"matched Hindi instrument number on first page: {year} circular No. {number}"
        # "No" may be glued to the preceding word in extracted text ("CircularNo.6/2020").
        pattern = (r"(?:(?<![a-z])No|(?<=circular)No|(?<=notification)No|\bNumber|स[^0-9\n]{0,6})\s*\.?\s*[:\-–]?\s*0*" + re.escape(number)
                   + r"\s*(?:/|of|-|–)\s*(?:\d{1,3}\s*/\s*)?" + re.escape(year) + r"(?!\d)")
        if re.search(pattern, ocr_page, flags=re.I):
            return True, f"matched instrument number on first page: No. {number}/{year}"
    full_page = re.sub(r"(?<=\d)[Oo](?=\d)", "0", first_page)
    for number, year in instrument_numbers(item):
        # Gazette notifications print "[Notification No. 68/2016/F. No. ...]" at the
        # end of the text, beyond the header window; require the explicit
        # "Notification/Circular No." label for this whole-page search.
        labelled = (r"(?:Notification|Circular)\s*:?\s*No\s*\.?\s*[:\-–]?\s*0*" + re.escape(number)
                    + r"\s*(?:/|of|-|–)\s*(?:\d{1,3}\s*/\s*)?" + re.escape(year) + r"(?!\d)")
        if re.search(labelled, full_page, flags=re.I):
            return True, f"matched labelled instrument number on first page: No. {number}/{year}"
        # Pre-2000 CBDT circulars: "Circular : No. 457 [F. No. 225/86/85-ITA-II], dated 30-5-1986".
        old_style = (r"Circular\s*:?\s*No\s*\.?\s*0*" + re.escape(number) + r"(?!\d)[^\n]{0,90}?dated\s*\d{1,2}[-./]\d{1,2}[-./]"
                     + re.escape(year)[-2:])
        if re.search(old_style, full_page, flags=re.I):
            return True, f"matched old-style circular number on first page: Circular No. {number} dated ... {year[-2:]}"
    for so_or_gsr, number, year in statutory_order_numbers(item):
        # S.O. or G.S.R. printed on the page.
        pattern = (r"(?:S\.O\.|G\.S\.R\.|SO|GSR)\s*\.?\s*[:\-–]?\s*0*" + re.escape(number)
                   + r"\s*(?:\(|/|of|-|–)\s*(?:\d{1,3}\s*/\s*)?" + re.escape(year) + r"(?!\d)")
        if re.search(pattern, full_page, flags=re.I):
            return True, f"matched statutory order on first page: {so_or_gsr.upper()} {number}/{year}"
    # Bilingual eGazette PDFs often print the Hindi text on page 1 and the
    # English text (with the "[Notification No. N/YYYY/F. No. ...]" footer) on
    # page 2. For eGazette items only, apply the same explicitly labelled
    # instrument-number check to pages 2-3; no looser match is accepted.
    host = (urlparse(str(item.get("pdf_url") or item.get("url") or "")).hostname or "").lower()
    if host == "egazette.gov.in":
        try:
            later = "\n".join((pg.extract_text() or "") for pg in reader.pages[1:3])
        except Exception:
            later = ""
        later = re.sub(r"(?<=\d)[Oo](?=\d)", "0", later)
        for number, year in instrument_numbers(item):
            labelled = (r"(?:Notification|Circular)\s*:?\s*No\s*\.?\s*[:\-–]?\s*0*" + re.escape(number)
                        + r"\s*(?:/|of|-|–)\s*(?:\d{1,3}\s*/\s*)?" + re.escape(year) + r"(?!\d)")
            if re.search(labelled, later, flags=re.I):
                return True, f"matched labelled instrument number on English page of bilingual Gazette: No. {number}/{year}"
    return False, "first page does not identify the expected instrument"


def download_one(url: str, item: dict) -> tuple[bytes | None, str, str]:
    """Return (data, final_url, error)."""
    urls_to_try = [request_safe_url(url)] + alternate_urls(url)
    last_error = ""
    for attempt_url in urls_to_try:
        try:
            req = Request(attempt_url, headers={"User-Agent": "Exhibit-law-collector/1.0"})
            host = (urlparse(attempt_url).hostname or "").lower()
            timeout = SLOW_HOST_TIMEOUT if host in SLOW_HOSTS else TIMEOUT
            with urlopen(req, context=strict_tls_context(), timeout=timeout) as resp:
                data = resp.read(MAX_PDF_BYTES + 1)
                final_url = resp.geturl()
                content_type = resp.headers.get("Content-Type", "")
                if len(data) > MAX_PDF_BYTES:
                    return None, final_url, f"exceeds {MAX_PDF_BYTES} byte limit"
                if not valid_pdf(data, content_type):
                    return None, final_url, "not a PDF (missing %PDF- or bad content-type)"
                ok, reason = first_page_identity_ok(data, item)
                if not ok:
                    return None, final_url, f"identity check failed: {reason}"
                return data, final_url, ""
        except HTTPError as exc:
            last_error = f"HTTP {exc.code} {exc.reason}"
            if exc.code == 404 and attempt_url != urls_to_try[-1]:
                continue
            if exc.code in (403, 429) and host in CBIC_HOSTS:
                time.sleep(CBIC_PACING_SECONDS)
            return None, attempt_url, last_error
        except URLError as exc:
            last_error = f"URLError: {exc.reason}"
            if host in SLOW_HOSTS:
                for sleep in SLOW_HOST_RETRY_SLEEPS:
                    time.sleep(sleep)
                    try:
                        with urlopen(req, context=strict_tls_context(), timeout=timeout) as resp:
                            data = resp.read(MAX_PDF_BYTES + 1)
                            final_url = resp.geturl()
                            content_type = resp.headers.get("Content-Type", "")
                            if len(data) > MAX_PDF_BYTES:
                                return None, final_url, f"exceeds {MAX_PDF_BYTES} byte limit"
                            if not valid_pdf(data, content_type):
                                return None, final_url, "not a PDF"
                            ok, reason = first_page_identity_ok(data, item)
                            if not ok:
                                return None, final_url, f"identity check failed: {reason}"
                            return data, final_url, ""
                    except Exception as retry_exc:
                        last_error = f"retry URLError: {type(retry_exc).__name__}: {retry_exc}"
            return None, attempt_url, last_error
        except Exception as exc:
            last_error = f"{type(exc).__name__}: {exc}"
            return None, attempt_url, last_error
    return None, url, last_error or "all URL variants failed"


_VERIFICATION_PENDING_LABELS = (
    "; binary verification pending",
    " (binary verification pending)",
    "; binary validation pending",
    " (binary validation pending)",
    " (provisional pending PDF text verification)",
)


def clean_verified_metadata_label(value: str) -> str:
    """Remove stale pending labels; callers must first verify the stored media."""
    cleaned = value
    for label in _VERIFICATION_PENDING_LABELS:
        cleaned = cleaned.replace(label, "")
    return cleaned


def _verified_statutory_exception(item: dict, download_url: str) -> bool:
    if item.get("legal_exception_verified") is not True:
        return False
    basis = str(item.get("legal_exception_basis") or "").casefold()
    if basis == "copyright_act_52_1_q_i":
        parsed = urlparse(download_url)
        doc_class = str(item.get("document_class") or "").casefold().replace("_","-")
        act_classes = {"act","enacted-act","finance-act","enacted-finance-act","legislation"}
        official_url = str(item.get("official_gazette_pdf_url") or "")
        official_host = (parsed.hostname or "").casefold()
        # Section 52(1)(q)(i) applies to matter published in an Official Gazette,
        # not to a third-party mirror. Require HTTPS, an exact eGazette host,
        # and the portal's canonical numeric PDF path before accepting the exception.
        canonical_path = re.fullmatch(r"/WriteReadData/\d{4}/\d+\.pdf", parsed.path) is not None
        return (
            item.get("official_gazette_publication_verified") is True
            and parsed.scheme.casefold() == "https"
            and official_host in EGAZETTE_HOSTS
            and parsed.netloc.casefold() in EGAZETTE_HOSTS
            and not parsed.query
            and not parsed.fragment
            and canonical_path
            and bool(official_url)
            and official_url == download_url
            and doc_class not in act_classes
        )
    if basis == "copyright_act_52_1_q_ii":
        return item.get("act_reproduced_with_commentary") is True and bool(item.get("commentary_path") or item.get("original_matter_path"))
    if basis == "copyright_act_52_1_q_iv":
        return item.get("court_prohibition_verified") is False
    return False


def collection_permission_block_reason(item: dict) -> str:
    """Block reproduction unless an actual grant, applicable public licence or verified statutory exception is evidenced."""
    if not isinstance(item, dict):
        return "queue item is not a document object"
    download_url = str(item.get("pdf_url") or item.get("source_url") or item.get("final_url") or "")
    download_host = (urlparse(download_url).hostname or "").casefold() if download_url else ""
    policy = SOURCE_PERMISSION_POLICIES.get(download_host, {})
    granted = item.get("permission_granted") is True
    basis = str(item.get("permission_basis") or "").casefold()
    evidence = str(item.get("permission_evidence_url") or "").strip()
    policy_evidence = str(item.get("collection_permission_evidence_url") or "").strip()

    # A public reproduction licence may exclude identified third-party material.
    # Do not let a metadata-only review flag silently pass into automated archival.
    if item.get("third_party_copyright_review_required") is True and item.get("third_party_copyright") is not False:
        return "third-party copyright review is pending; confirm no identified third-party-copyright material before reproduction"

    # A source policy URL is not an individual email grant.
    if granted and evidence and basis == "written_permission" and evidence != policy_evidence:
        return ""
    if granted and evidence and policy.get("mode") == "public_reproduction_licence":
        if basis == "public_reproduction_licence" and evidence == policy.get("policy_url") and item.get("third_party_copyright") is False:
            return ""
    if _verified_statutory_exception(item, download_url):
        return ""
    if policy:
        return str(policy.get("reason") or f"source reuse policy for {download_host} has not been cleared")
    if download_host in EGAZETTE_HOSTS:
        doc_class = str(item.get("document_class") or "").casefold().replace("_","-")
        if doc_class in {"act","enacted-act","finance-act","enacted-finance-act","legislation"} and not item.get("act_reproduced_with_commentary"):
            return "Copyright Act section 52(1)(q)(i) excludes an Act of a Legislature; section 52(1)(q)(ii) requires commentary or other original matter."
    raw = item.get("collection_permission")
    if not isinstance(raw, str) or not raw.strip():
        return "collection_permission is missing; explicit source-terms status is required before retrieval"
    normalized = re.sub(r"[^a-z0-9]+", "_", raw.casefold()).strip("_")
    blocked = ("permission_required","terms_review_pending","not_authorized","not_authorised","permission_not_documented","permission_status_unknown")
    if any(token in normalized for token in blocked):
        return f"source terms block reproduction pending permission: {raw}"
    status = item.get("collection_permission_status")
    if isinstance(status, str) and re.sub(r"[^a-z0-9]+","_",status.casefold()).strip("_") in {"permission_required","pending_permission","permission_pending","terms_review_pending","not_authorized","not_authorised","unknown"}:
        return f"collection_permission_status blocks reproduction: {status}"
    return ""


def main() -> int:
    queue = load_json(QUEUE_PATH, {"documents": []})
    manifest = load_json(MANIFEST_PATH, {"documents": [], "attempts": []})
    original_queue_snapshot = json.dumps(queue, ensure_ascii=False, sort_keys=True)

    # Repair stale queue-derived labels only when the manifest contains a
    # complete, internally consistent verification record for the actual LFS
    # binary. Older records store this under media_verification rather than the
    # legacy first_page_identity_verified boolean.
    verified_title_metadata_fixes = 0
    verified_document_type_metadata_fixes = 0
    for existing in manifest.get("documents") or []:
        if not isinstance(existing, dict) or existing.get("status") != "downloaded":
            continue
        media = existing.get("media_verification")
        if not isinstance(media, dict) or media.get("status") != "verified":
            continue
        try:
            expected_bytes = int(existing.get("bytes") or 0)
            actual_bytes = int(media.get("actual_byte_count") or 0)
            pointer_bytes = int(media.get("lfs_pointer_size_bytes") or 0)
        except (TypeError, ValueError):
            continue
        expected_sha = str(existing.get("sha256") or "").lower()
        source_url = str(existing.get("url") or existing.get("source_url") or "")
        final_url = str(existing.get("final_url") or "")
        if (
            media.get("actual_pdf_signature") != "%PDF-"
            or expected_bytes <= 0
            or actual_bytes != expected_bytes
            or pointer_bytes != expected_bytes
            or not expected_sha
            or str(media.get("sha256") or "").lower() != expected_sha
            or str(media.get("lfs_pointer_sha256") or "").lower() != expected_sha
            or not media.get("first_page_identity")
            or not source_url
            or media.get("source_url") != source_url
            or not final_url
            or media.get("final_url") != final_url
            or existing.get("tls_verification") != "verified"
        ):
            continue

        document_id = str(existing.get("document_id") or "")
        title = existing.get("title")
        if isinstance(title, str):
            cleaned_title = clean_verified_metadata_label(title)
            if document_id == "income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288":
                # The official Income Tax Department listing identifies this
                # verified Gazette ID as Notification 137/2026, G.S.R. 901(E).
                cleaned_title = (
                    "CBDT Notification No. 137/2026, G.S.R. 901(E) — "
                    "Income-tax (Seventh Amendment) Rules, 2026 "
                    "(Rule 281A and Form No. 173A)"
                )
            if cleaned_title != title:
                existing["title"] = cleaned_title
                verified_title_metadata_fixes += 1

        document_type = existing.get("document_type")
        if isinstance(document_type, str):
            cleaned_type = clean_verified_metadata_label(document_type)
            if document_id == "income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288":
                cleaned_type = "CBDT notification / Income-tax Rules amendment"
            if cleaned_type != document_type:
                existing["document_type"] = cleaned_type
                verified_document_type_metadata_fixes += 1

    items = list(queue.get("documents") or [])

    # Enforce live-release priority at the downloader itself. Discovery scripts may
    # append historical Gazette candidates after portal discovery, so queue order
    # alone is not a reliable priority guarantee. Explicit recent releases come
    # first (newest first), then other recent dated candidates, then unclassified
    # items, and finally explicit historical backfill.
    recent_cutoff = datetime.now(timezone.utc) - timedelta(days=30)

    def queue_priority(item):
        if not isinstance(item, dict):
            return (4, 0, "")
        priority = str(item.get("priority") or "").strip().casefold()
        publication = parse_utc(item.get("publication_date") or item.get("version_date"))
        is_recent = publication is not None and publication >= recent_cutoff
        is_historical = bool(item.get("is_historical_reference")) or priority == "historical-backfill"
        if priority in {"recent-official-release", "new-official-release", "current-release", "live-update"}:
            rank = 0
        elif is_recent and not is_historical:
            rank = 1
        elif is_historical:
            rank = 3
        else:
            rank = 2
        timestamp = publication.timestamp() if publication else 0
        return (rank, -timestamp, str(item.get("document_id") or item.get("title") or ""))

    items.sort(key=queue_priority)
    new_records = []
    failures = []
    duplicate_content_details = []
    duplicate_content_skips = 0
    duplicate_content_bytes = 0
    run_attempts = 0
    run_bytes = 0  # all successfully retrieved/validated PDF payload bytes
    archived_bytes = 0  # bytes represented by newly created canonical archive paths
    done_urls = set()
    done_ids = set()
    manifest_metadata_changed = False
    source_cooldowns = active_source_cooldowns(manifest, datetime.now(timezone.utc))
    manual_source_cooldowns = queue.get("manual_source_cooldowns")
    if not isinstance(manual_source_cooldowns, dict):
        manual_source_cooldowns = {}
    else:
        manual_source_cooldowns = dict(manual_source_cooldowns)
        queue["manual_source_cooldowns"] = manual_source_cooldowns
    manual_cooldown_hosts = set()
    cooldown_now = datetime.now(timezone.utc)
    for manual_host, record in list(manual_source_cooldowns.items()):
        if not isinstance(record, dict):
            manual_source_cooldowns.pop(manual_host, None)
            continue
        until = parse_utc(record.get("until_utc"))
        normalized_host = str(manual_host).strip().lower()
        if not normalized_host or until is None or until <= cooldown_now:
            manual_source_cooldowns.pop(manual_host, None)
            continue
        manual_cooldown_hosts.add(normalized_host)
        current = source_cooldowns.get(normalized_host)
        if current is None or until > current["until_dt"]:
            source_cooldowns[normalized_host] = {"until_dt": until, "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00","Z"), "reason": str(record.get("reason") or "manual source cooldown"), "last_failure_at_utc": str(record.get("observed_at_utc") or "")}
    if manual_source_cooldowns:
        queue["manual_source_cooldowns"] = manual_source_cooldowns
    elif "manual_source_cooldowns" in queue:
        queue.pop("manual_source_cooldowns", None)
    cooldown_skips = 0
    cooldown_skip_hosts = set()
    manual_source_cooldown_skips = 0
    permission_skips = 0
    permission_skip_document_ids = []
    item_retry_cooldown_skips = 0
    item_retry_cooldown_skip_hosts = set()

    # Respect per-item and per-host cooldowns. A transport failure on one host
    # cools that host immediately for the remainder of this run, while other
    # official hosts continue to be processed.
    cutoff = datetime.now(timezone.utc) - timedelta(hours=RETRY_COOLDOWN_HOURS)
    for item in items:
        if run_attempts >= MAX_ITEMS_ATTEMPTED_PER_RUN or len(new_records) >= MAX_NEW_FILES_PER_RUN or run_bytes >= MAX_TOTAL_BYTES_PER_RUN:
            break
        permission_reason = collection_permission_block_reason(item)
        if permission_reason:
            permission_skips += 1
            if len(permission_skip_document_ids) < 100:
                permission_skip_document_ids.append(str(item.get("document_id") or item.get("title") or "unknown"))
            print(f"PERMISSION SKIP {item.get('document_id')}: {permission_reason}")
            continue
        url = (item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        if not url or not official_https_url(url):
            continue
        if matching_manifest_record(item, manifest["documents"]) and not item.get("recheck"):
            continue
        # A recheck item may have a stale "downloaded" manifest record despite a
        # prior identity-validation failure. Demote it before any skip/attempt so
        # it cannot continue to be represented as verified while awaiting recheck.
        existing_recheck_index = None
        if item.get("recheck"):
            item_id = str(item.get("document_id") or "")
            item_url_key = canonical_url(url)
            for idx, old_record in enumerate(manifest["documents"]):
                old_urls = [old_record.get("url"), old_record.get("final_url"), *(old_record.get("source_urls") or [])]
                old_url_keys = {canonical_url(str(value)) for value in old_urls if value}
                if (item_id and item_id == str(old_record.get("document_id") or "")) or (item_url_key and item_url_key in old_url_keys):
                    existing_recheck_index = idx
                    break
            if existing_recheck_index is not None:
                old_record = manifest["documents"][existing_recheck_index]
                if old_record.get("status") == "downloaded":
                    old_record["status"] = "pending_identity_verification"
                    old_record["identity_recheck_queued_at_utc"] = now_utc()
                    old_record["verification_note"] = str(item.get("recheck_reason") or "A prior attempt did not verify first-page identity; a fresh strict-TLS recheck is required before this record can be treated as archived.")
        host = source_host_key(url)
        cooldown = source_cooldowns.get(host)
        if cooldown and cooldown["until_dt"] > datetime.now(timezone.utc):
            item["source_cooldown_until_utc"] = cooldown["until_utc"]
            item["source_cooldown_reason"] = cooldown["reason"]
            cooldown_skips += 1
            cooldown_skip_hosts.add(host)
            if host in manual_cooldown_hosts:
                manual_source_cooldown_skips += 1
            continue
        item.pop("source_cooldown_until_utc", None)
        item.pop("source_cooldown_reason", None)
        last = parse_utc(item.get("last_attempt_at_utc"))
        if last and last > cutoff:
            item_retry_cooldown_skips += 1
            item_retry_cooldown_skip_hosts.add(host)
            continue
        run_attempts += 1
        item["last_attempt_at_utc"] = now_utc()
        data, final_url, error = download_one(url, item)
        if error or not data:
            error_text = error or "empty data"
            attempted_at = now_utc()
            failures.append({
                "document_id": item.get("document_id"),
                "url": url,
                "final_url": final_url,
                "error": error_text,
                "attempted_at_utc": attempted_at,
            })
            cooldown_hours = cooldown_hours_for_error(error_text)
            failed_host = source_host_key(final_url or url)
            if cooldown_hours and failed_host:
                until = datetime.now(timezone.utc) + timedelta(hours=cooldown_hours)
                source_cooldowns[failed_host] = {
                    "until_dt": until,
                    "until_utc": until.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                    "reason": error_text,
                    "last_failure_at_utc": attempted_at,
                }
                item["source_cooldown_until_utc"] = source_cooldowns[failed_host]["until_utc"]
                item["source_cooldown_reason"] = error_text
            continue
        if host in manual_cooldown_hosts:
            clear_hosts = {"egazette.gov.in","www.egazette.gov.in"} if host.endswith("egazette.gov.in") else {host}
            for clear_host in clear_hosts:
                manual_source_cooldowns.pop(clear_host,None)
                manual_cooldown_hosts.discard(clear_host)
                source_cooldowns.pop(clear_host,None)
        digest = hashlib.sha256(data).hexdigest()
        run_bytes += len(data)
        duplicate_record = None
        if not item.get("recheck"):
            duplicate_record = find_existing_official_content_duplicate(
                manifest["documents"], digest, len(data)
            )
        if duplicate_record is not None:
            source_urls = duplicate_record.get("source_urls")
            if not isinstance(source_urls, list):
                source_urls = []
            duplicate_record["source_urls"] = list(dict.fromkeys(
                [str(value) for value in source_urls if value] + [url, final_url]
            ))
            alias = {
                "document_id": item.get("document_id"),
                "title": item.get("title"),
                "source_page_url": item.get("source_page_url"),
                "url": url,
                "final_url": final_url,
                "publication_date": item.get("publication_date"),
                "sha256": digest,
                "bytes": len(data),
            }
            aliases = duplicate_record.get("duplicate_source_aliases")
            if not isinstance(aliases, list):
                aliases = []
            alias_key = (alias["document_id"], alias["url"], alias["final_url"])
            if not any(
                (entry.get("document_id"), entry.get("url"), entry.get("final_url")) == alias_key
                for entry in aliases if isinstance(entry, dict)
            ):
                aliases.append(alias)
            duplicate_record["duplicate_source_aliases"] = aliases
            if duplicate_record.get("first_page_identity_verified") is not True:
                duplicate_record["first_page_identity_verified"] = True
                duplicate_record["verification_note"] = (
                    "Existing official-archive bytes were revalidated from an alternate official "
                    "source over strict TLS; PDF signature, first-page identity, byte count and "
                    "SHA-256 matched the existing canonical path."
                )
            duplicate_content_skips += 1
            duplicate_content_bytes += len(data)
            duplicate_content_details.append({
                "document_id": item.get("document_id"),
                "canonical_document_id": duplicate_record.get("document_id"),
                "canonical_path": duplicate_record.get("path"),
                "sha256": digest,
                "bytes": len(data),
                "url": url,
                "final_url": final_url,
            })
            done_urls.add(url)
            done_urls.add(final_url)
            if item.get("document_id"):
                done_ids.add(str(item["document_id"]))
            manifest_metadata_changed = True
            print(
                f"DUPLICATE CONTENT {item.get('document_id')} -> "
                f"{duplicate_record.get('path')} ({len(data)} bytes, sha256 {digest})"
            )
            continue
        year = (item.get("publication_date") or item.get("version_date") or "")[:4] or "undated"
        category = category_for(item)
        slug = safe_slug(item.get("document_id") or item.get("title") or digest[:12])
        relative_path = Path("documents") / "official" / category / year / f"{slug}-{digest[:12]}.pdf"
        absolute_path = ROOT / relative_path
        absolute_path.parent.mkdir(parents=True, exist_ok=True)
        absolute_path.write_bytes(data)
        record = {
            "document_id": item.get("document_id"),
            "title": item.get("title"),
            "document_type": item.get("document_type"),
            "category": category,
            "publication_date": item.get("publication_date"),
            "url": url,
            "final_url": final_url,
            "path": relative_path.as_posix(),
            "bytes": len(data),
            "sha256": digest,
            "status": "downloaded",
            "archived_at_utc": now_utc(),
            "source_urls": [url, final_url],
        }
        # A successful recheck of an existing object should repair its record,
        # not create a duplicate. If the official binary hash changed, preserve the
        # old record and append the newly observed version instead.
        existing_index = None
        if item.get("recheck"):
            item_id = str(item.get("document_id") or "")
            item_url_key = canonical_url(url)
            for idx, old_record in enumerate(manifest["documents"]):
                old_urls = [old_record.get("url"), old_record.get("final_url"), *(old_record.get("source_urls") or [])]
                old_url_keys = {canonical_url(str(value)) for value in old_urls if value}
                if (item_id and item_id == str(old_record.get("document_id") or "")) or (item_url_key and item_url_key in old_url_keys):
                    existing_index = idx
                    break
        record["first_page_identity_verified"] = True
        record["verification_note"] = "Verified by strict-TLS retrieval, PDF signature, parsed identity check, actual byte count and SHA-256."
        if existing_index is not None:
            old_record = manifest["documents"][existing_index]
            if old_record.get("sha256") == digest and int(old_record.get("bytes", 0) or 0) == len(data):
                manifest["documents"][existing_index] = record
            else:
                record["supersedes_path"] = old_record.get("path")
                record["previous_sha256"] = old_record.get("sha256")
                manifest["documents"].append(record)
        else:
            manifest["documents"].append(record)
        done_urls.add(url)
        done_urls.add(final_url)
        if item.get("document_id"):
            done_ids.add(str(item["document_id"]))
        new_records.append(record)
        archived_bytes += len(data)
        print(f"DOWNLOADED {relative_path.as_posix()} ({len(data)} bytes, sha256 {digest})")

    remaining_items = []
    for item in items:
        item_url = (item.get("pdf_url") or item.get("direct_document_url") or "").strip()
        item_id = str(item.get("document_id") or "")
        if (item_url and item_url in done_urls) or (item_id and item_id in done_ids):
            continue
        if not item.get("recheck", False) and matching_manifest_record(item, manifest["documents"]):
            continue
        remaining_items.append(item)
    queue["documents"] = remaining_items
    queue_changed = json.dumps(queue, ensure_ascii=False, sort_keys=True) != original_queue_snapshot
    if queue_changed:
        queue["updated_at_utc"] = now_utc()
        write_json(QUEUE_PATH, queue)

    # Always record this run's summary so the workflow post-check sees current stats
    # even when no new files or failures occurred (avoids stale previous-failure loops).
    manifest["updated_at_utc"] = now_utc()
    manifest["last_run_summary"] = {
        "time_utc": now_utc(),
        "queued_entries": len(items),
        "attempted_entries": run_attempts,
        "remaining_queue_entries": len(remaining_items),
        "new_files": len(new_records),
        "bytes_downloaded": run_bytes,
        "bytes_archived": archived_bytes,
        "duplicate_content_skips": duplicate_content_skips,
        "duplicate_content_bytes": duplicate_content_bytes,
        "duplicate_content_details": duplicate_content_details,
        "failures_this_run": len(failures),
        "verified_title_metadata_fixes": verified_title_metadata_fixes,
        "verified_document_type_metadata_fixes": verified_document_type_metadata_fixes,
        "source_cooldown_skips": cooldown_skips,
        "source_cooldown_skipped_hosts": sorted(cooldown_skip_hosts),
        "manual_source_cooldown_skips": manual_source_cooldown_skips,
        "manual_source_cooldown_hosts": sorted(manual_cooldown_hosts),
        "permission_skips": permission_skips,
        "permission_skip_document_ids": permission_skip_document_ids,
        "item_retry_cooldown_skips": item_retry_cooldown_skips,
        "item_retry_cooldown_skipped_hosts": sorted(item_retry_cooldown_skip_hosts),
        "source_cooldown_hosts": sorted(
            host for host, value in source_cooldowns.items()
            if value["until_dt"] > datetime.now(timezone.utc)
        ),
        "active_source_cooldowns": {
            host: {
                "until_utc": value["until_utc"],
                "reason": value["reason"],
            }
            for host, value in source_cooldowns.items()
            if value["until_dt"] > datetime.now(timezone.utc)
        },
    }
    if failures:
        manifest["attempts"].extend(failures)
        # Bound the log so it remains useful without ballooning indefinitely.
        manifest["attempts"] = manifest["attempts"][-5000:]
    write_json(MANIFEST_PATH, manifest)

    active_hosts = ", ".join(
        sorted(host for host, value in source_cooldowns.items()
               if value["until_dt"] > datetime.now(timezone.utc))
    ) or "none"
    print(
        f"SUMMARY: {len(new_records)} new PDFs archived ({archived_bytes} bytes); "
        f"{run_bytes} bytes downloaded in total; {duplicate_content_skips} duplicate-content skips "
        f"({duplicate_content_bytes} bytes); {run_attempts} attempted, {len(failures)} failures, "
        f"{cooldown_skips} skipped by source cooldown (active hosts: {active_hosts}), "
        f"{item_retry_cooldown_skips} skipped by per-item retry cooldown "
        f"(hosts: {', '.join(sorted(item_retry_cooldown_skip_hosts)) or 'none'}), "
        f"{len(remaining_items)} still queued."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
