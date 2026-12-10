# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/mask.py); edit it there, not here.
"""The one masking boundary (roadmap step 3; owner, 10 Dec 2026: "really no personal info goes public ever").

Everything that leaves a firm's machine or goes public passes through here: law summaries, manifests, index entries, bundles, logs that
leave the machine, samples rebuilt from Drive, and every AI request. Kinds masked:

  identifiers   PAN, GSTIN, TAN, CIN, Aadhaar, UDIN, membership no., DIN, bank account (by context), card numbers, IFSC
  contact       email, mobile and landline phone, postal address lines (address words plus a PIN code)
  secrets       password / PIN / OTP / login lines, API keys and tokens (sk-, ghp_, github_pat_, AKIA, xox?-, JWT, Bearer), private-key blocks
  names         every name the caller passes (clients, trade names, people, senders), and in strict mode honorific + name and
                "Capitalised Words Pvt Ltd / LLP / Traders ..." entity names
  long numbers  strict mode only: any run of 11+ digits that the context does not show to be a form, section or notification number

redact(text, names, keep, mapping, strict) -> (masked text, {placeholder: original}); the mapping never leaves the machine, so an AI answer can
be put back with restore(). leaks(text, names, strict) lists anything a mask should have caught ([] = clean): the gateway and the public-repo
scanners refuse on a non-empty list. Legal text is not altered: in law mode (strict=False) only identifiers, contacts and secrets are masked,
so section text, case titles and provenance (title, URL, hash, dates) stay as they are.

control/redact.py and frontier.redact are this module; privacy.scrub (logs that stay on the firm's own machine) uses its secret patterns.
"""
from __future__ import annotations

import re

# order matters: the longer identifier first, so a PAN inside a GSTIN is taken with the GSTIN
PATTERNS = [
    ("PRIVATE_KEY", r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"),
    ("TOKEN", r"\b(?:sk|pk|rk)[-_](?:live|test|proj|ant)?[-_]?[A-Za-z0-9_-]{16,}\b|\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b"
              r"|\bAKIA[0-9A-Z]{16}\b|\bxox[abposr]-[A-Za-z0-9-]{10,}\b|\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"
              r"|\bAIza[0-9A-Za-z_-]{35}\b"),
    ("BEARER", r"(?P<pre>\b[Bb]earer\s+)(?P<v>[A-Za-z0-9._~+/=-]{16,})"),
    ("SECRET", r"(?P<pre>(?i:\b(?:pass ?words?|passwd|pwd|passcode|m?pin|t?pin|otp|secret|api[_ -]?key|access[_ -]?token|client[_ -]?secret|"
               r"user ?(?:id|name)|log ?-?in(?: ?id)?)\b)\s*[:=]\s*)(?P<v>\S[^\n]*)"),
    ("GSTIN", r"\b\d{2}[A-Z]{5}\d{4}[A-Z][A-Z0-9]Z[A-Z0-9]\b"),
    ("ARN", r"\bA[A-Z]\d{8}[A-Z0-9]{5,7}\b"),                      # GST application reference number
    ("CIN", r"\b[LU]\d{5}[A-Z]{2}\d{4}[A-Z]{3}\d{6}\b"),
    ("UDIN", r"\b\d{8}[A-Z]{6}\d{4}\b"),
    ("PAN", r"\b[A-Z]{5}\d{4}[A-Z]\b"),
    ("TAN", r"\b[A-Z]{4}\d{5}[A-Z]\b"),
    ("IFSC", r"\b[A-Z]{4}0[A-Z0-9]{6}\b"),
    ("EMAIL", r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b"),
    ("CARD", r"(?<!\w)(?<!\d[,.])(?:\d{4}[ -]){3}\d{4}(?!\w)(?![,.]\d)"),
    ("AADHAAR", r"(?<!\w)(?<!\d[,.])(?:[2-9]\d{3}([ -])\d{4}\1\d{4}|[2-9]\d{11})(?!\w)(?![,.]\d)"),
    ("PHONE", r"(?<!\w)(?<!\d[,.])(?:\+91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\w)(?![,.]\d)|(?<!\w)(?<!\d[,.])(?:\+91[ -]?)?0\d{2,4}[ -]\d{6,8}(?!\w)(?![,.]\d)"),
    ("ACCOUNT", r"(?P<pre>(?i:\b(?:a/c|acct|account|bank account|savings account|current account)(?:\s*(?:no\.?|number|#))?)\s*[:#.-]?\s*)(?P<v>[X\d]{2,}\d{4,16})\b"),
    ("MRN", r"(?P<pre>(?:[Mm]embership [Nn]o\.?|M\. ?No\.?|MRN)\s*[:#.-]?\s*)(?P<v>\d{6})\b"),
    ("DIN", r"(?P<pre>\b(?:DIN|Director Identification Number)\s*[:#.-]?\s*)(?P<v>\d{8})\b"),
]
# an address line: address words with a PIN code on the same line
ADDRESS = re.compile(r"(?im)^[^\n]*\b(?:road|rd\.?|street|st\.|marg|nagar|lane|gali|chowk|sector|plot|flat|floor|bldg|building|tower|society|"
                     r"apartments?|colony|near|opp\.?|behind|village|taluka|tehsil|dist\.?|district|block|phase|house|h\.? ?no\.?|shop|"
                     r"complex|park|vihar|enclave|bazar|bazaar|pune|mumbai|delhi|bengaluru|bangalore|chennai|kolkata|hyderabad|ahmedabad|"
                     r"jaipur|surat|lucknow|nashik|nagpur|thane|indore|bhopal)\b[^\n]*"
                     # a PIN code, not an amount: no rupee mark (₹, `, Rs, INR) before it, no "rupees" or "/-" after it
                     r"(?<![\d,.])(?<!₹)(?<!₹ )(?<!`)(?<!` )(?<!Rs)(?<!Rs )(?<!Rs\.)(?<!Rs\. )(?<!INR)(?<!INR )"
                     r"[1-9]\d{2} ?\d{3}(?![\d,.]|/-| ?(?:rupees|lakh|crore)|\s+\d{3,})[^\n]*$")
# in law text a government office's address (the Government Press, a Ministry, a Board, a court) is not personal and stays
_OFFICIAL_ADDRESS = re.compile(r"(?i)\b(?:government|govt\.?|press|ministry|bhawan|bhavan|central board|commissionerate|directorate|"
                               r"department|tribunal|court|north block|gazette|controller of publications|secretariat|cbic|cbdt|cestat|itat|authority|"
                               r"commission|bench)\b")
HONORIFIC = re.compile(r"\b(?:Mr|Mrs|Ms|Miss|Shri|Smt|Sri|Kumari|Dr|CA|Adv)\.? (?:[A-Z][a-z]+|[A-Z]\.)(?: (?:[A-Z][a-z]+|[A-Z]\.)){0,3}")
ENTITY = re.compile(r"\b(?:[A-Z][A-Za-z&.'-]+ ){1,5}(?:Private Limited|Pvt\.? Ltd\.?|Limited|Ltd\.?|LLP|Traders|Trading Co\.?|Enterprises|"
                    r"Industries|Associates|Agencies|Suppliers|& Co\.?|& Sons|Brothers|Hotels?|Motors|Automobiles|HUF)\b")
LONG_NUMBER = re.compile(r"(?<![\w.,/-])\d{11,19}(?![\w.,/-])")
_NUMBER_CONTEXT = re.compile(r"(?i)(notification|circular|section|rule|form|order|instruction|f\. ?no\.?)\W{0,4}$")

_AADHAAR_LABEL = re.compile(r"(?i)(aadhaa?r|\buid\b|enrol)")
KINDS = [k for k, _ in PATTERNS] + ["ADDRESS", "NAME", "NUMBER"]
_COMPILED = [(k, re.compile(p)) for k, p in PATTERNS]


def _clean_names(names) -> list:
    out = {re.sub(r"\s+", " ", str(x)).strip() for x in (names or []) if x}
    return sorted((n for n in out if len(n) >= 3), key=len, reverse=True)


_LABELLED_AADHAAR = re.compile(r"(?P<pre>(?i:\b(?:aadhaa?r|uidai|uid)\b(?:\s*(?:card|no\.?|number|#))*)\s*[:#.-]?\s*)"
                               r"(?P<v>\d{4}(?P<s>[ -]?)\d{4}(?P=s)\d{4})(?![\d,.])")


def _is_address(line: str, strict: bool) -> bool:
    """A matched address line, unless it is a row of a figures table (three or more 5+ digit numbers), or, in law text, a government office."""
    if len(re.findall(r"(?<![\d,.])\d{5,}(?![\d,.])", line)) >= 3:
        return False
    return strict or not _OFFICIAL_ADDRESS.search(line)


def _luhn(digits: str) -> bool:
    s = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch) * (2 if i % 2 else 1)
        s += d - 9 if d > 9 else d
    return s % 10 == 0


def _real(kind: str, value: str, strict: bool, m=None) -> bool:
    """Shape matched; is it really that identifier? A year list is never a card; in law text (strict=False) a card must pass the Luhn check
    and an account number must be at least 9 digits (round amounts after the word "account" are amounts)."""
    if kind in ("CARD", "AADHAAR") and all(re.fullmatch(r"(?:19|20)\d\d", g) for g in re.split(r"[ -]", value) if g):
        return False
    if kind == "CARD":
        groups = re.split(r"[ -]", value)
        if all(re.fullmatch(r"(?:19|20)\d\d", g) for g in groups):
            return False
        return strict or _luhn("".join(groups))
    if kind == "PHONE":
        r = re.fullmatch(r"(\d{5})-(\d{5})", value)
        if r and 0 < int(r.group(2)) - int(r.group(1)) < 1000:
            return False                              # "86223-86232": a range of numbers (pages, Gazette IDs), not a phone
    if not strict and kind == "PAN" and value[3:4] not in ("P", "H"):
        return False                                  # law text: a notified trust's, company's or authority's PAN is part of the law;
                                                      # only an individual's (P) or HUF's (H) PAN is personal
    if not strict and kind == "EMAIL" and re.search(r"@(?:[\w-]+\.)*(?:gov|nic)\.in$", value, re.I):
        return False                                  # an official government address published with the instrument
    if kind == "PHONE" and m is not None and re.search(r"\d[ -]\d", value):
        # a spaced "phone" with numbers on both sides is two cells of a figures table, not a phone number
        before, after = m.string[max(0, m.start() - 12):m.start()], m.string[m.end():m.end() + 12]
        if re.search(r"\d{3,}[ \t]+$", before) and re.match(r"[ \t]+\d{3,}", after):
            return False
    if kind == "ACCOUNT" and not strict:
        return len(re.sub(r"\D", "", value)) >= 9 and not re.fullmatch(r"\d0{5,}", value)
    return True


def redact(text: str, names: list | None = None, keep: set | None = None, mapping: dict | None = None, strict: bool = True) -> tuple:
    """(masked text, mapping {placeholder: original}). keep: kinds the task needs in clear (e.g. {'GSTIN'} for a GSTIN check).
    strict=True (default, anything leaving a firm): also names by shape and long numbers. strict=False (law text): identifiers,
    contacts, addresses and secrets only."""
    keep = {k.upper() for k in (keep or set())}
    mapping = dict(mapping or {})
    back = {v: k for k, v in mapping.items()}
    count: dict = {}
    for p in mapping:
        kind, _, n = p.strip("[]").rpartition("-")
        if n.isdigit():
            count[kind] = max(count.get(kind, 0), int(n))

    def ph(kind, val):
        if val in back:
            return back[val]
        count[kind] = count.get(kind, 0) + 1
        p = f"[{kind}-{count[kind]}]"
        mapping[p], back[val] = val, p
        return p

    out = str(text or "")
    for kind, rx in _COMPILED[:4]:                      # secrets first: a password line may itself contain anything
        if kind not in keep:
            out = rx.sub(lambda m, k=kind: (m.group("pre") + ph(k, m.group("v"))) if "v" in m.re.groupindex else ph(k, m.group(0)), out)
    if "AADHAAR" not in keep:                           # a number labelled Aadhaar/UID is one, whatever its shape says
        out = _LABELLED_AADHAAR.sub(lambda m: m.group("pre") + ph("AADHAAR", m.group("v")), out)
    if "ADDRESS" not in keep:
        out = ADDRESS.sub(lambda m: ph("ADDRESS", m.group(0).strip()) if _is_address(m.group(0), strict) else m.group(0), out)
    if "NAME" not in keep:
        for n in _clean_names(names):
            out = re.sub(r"(?<!\w)" + re.escape(n) + r"(?!\w)", lambda m: ph("NAME", m.group(0)), out, flags=re.I)
        if strict:
            out = ENTITY.sub(lambda m: ph("NAME", m.group(0)), out)
            out = HONORIFIC.sub(lambda m: ph("NAME", m.group(0)), out)
    for kind, rx in _COMPILED[4:]:
        if kind == "AADHAAR" and not strict:          # law text: tariff rows look like 12 digits; only a labelled number is an Aadhaar
            out = rx.sub(lambda m: ph("AADHAAR", m.group(0)) if _AADHAAR_LABEL.search(m.string[max(0, m.start() - 40):m.start()]) else m.group(0), out)
            continue
        if kind not in keep:
            out = rx.sub(lambda m, k=kind: m.group(0) if not _real(k, m.group("v") if "v" in m.re.groupindex else m.group(0), strict, m)
                         else (m.group("pre") + ph(k, m.group("v"))) if "v" in m.re.groupindex else ph(k, m.group(0)), out)
    if strict and "NUMBER" not in keep:
        out = LONG_NUMBER.sub(lambda m: m.group(0) if _NUMBER_CONTEXT.search(m.string[max(0, m.start() - 30):m.start()])
                              else ph("NUMBER", m.group(0)), out)
    return out, mapping


def mask(text: str, names: list | None = None, strict: bool = True, keep: set | None = None) -> str:
    """Masked text only (the mapping is dropped: nothing to put back)."""
    return redact(text, names, keep=keep, strict=strict)[0]


def mask_obj(obj, names: list | None = None, strict: bool = True, keep: set | None = None, skip_keys: tuple = ()):
    """Mask every string inside a JSON-like structure. skip_keys: provenance fields left exact (sha256, url, path ...)."""
    if isinstance(obj, str):
        return mask(obj, names, strict, keep)
    if isinstance(obj, dict):
        return {k: (v if k in skip_keys else mask_obj(v, names, strict, keep, skip_keys)) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [mask_obj(v, names, strict, keep, skip_keys) for v in obj]
    return obj


def restore(text: str, mapping: dict) -> str:
    for p, v in sorted(mapping.items(), key=lambda x: -len(x[0])):
        text = text.replace(p, v)
    return text


def leaks(text: str, names: list | None = None, keep: set | None = None, strict: bool = True) -> list:
    """Identifiers still present in a text that should have been masked ([] = clean). Placeholders are not leaks."""
    keep = {k.upper() for k in (keep or set())}
    t = str(text or "")
    found = []
    for kind, rx in _COMPILED:
        if kind == "AADHAAR" and not strict:
            found += [f"AADHAAR: {m.group(0)}" for m in rx.finditer(t) if _AADHAAR_LABEL.search(t[max(0, m.start() - 40):m.start()])]
            continue
        if kind not in keep:
            found += [f"{kind}: {m.group('v') if 'v' in m.re.groupindex else m.group(0)}" for m in rx.finditer(t)
                      if not (m.group("v") if "v" in m.re.groupindex else m.group(0)).startswith("[")
                      and _real(kind, m.group("v") if "v" in m.re.groupindex else m.group(0), strict, m)]
    if "AADHAAR" not in keep:
        found += [f"AADHAAR: {m.group('v')}" for m in _LABELLED_AADHAAR.finditer(t)]
    if "ADDRESS" not in keep:
        found += [f"ADDRESS: {m.group(0).strip()[:60]}" for m in ADDRESS.finditer(t) if _is_address(m.group(0), strict)]
    if "NAME" not in keep:
        found += [f"NAME: {n}" for n in _clean_names(names) if re.search(r"(?<!\w)" + re.escape(n) + r"(?!\w)", t, re.I)]
        if strict:
            found += [f"NAME: {m.group(0)}" for m in ENTITY.finditer(t)] + [f"NAME: {m.group(0)}" for m in HONORIFIC.finditer(t)]
    if strict and "NUMBER" not in keep:
        found += [f"NUMBER: {m.group(0)}" for m in LONG_NUMBER.finditer(t)
                  if not _NUMBER_CONTEXT.search(m.string[max(0, m.start() - 30):m.start()])]
    return found


def known_names() -> list:
    """Every name this machine knows a client, party, person or sender by (matter folders and their CLIENT meta, desk mail senders,
    accounting parties). Each source is optional: a fresh install has none of them."""
    out: set = set()
    try:
        from .desk import learn
        out.update(learn._names())
    except Exception:      # noqa: BLE001 - no matters root or desk db yet
        pass
    try:
        import sqlite3

        from . import config
        p = config.STATE / "accounting" / "exhibit_accounts.sqlite3"
        if p.exists():
            c = sqlite3.connect(f"file:{p}?mode=ro", uri=True)
            for r in c.execute("SELECT legal_name, trade_name FROM parties"):
                out.update(x for x in r if x)
            c.close()
    except Exception:      # noqa: BLE001
        pass
    return _clean_names(out)
