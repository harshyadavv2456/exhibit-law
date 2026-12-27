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
    ("UAN", r"(?P<pre>\b(?:UAN|Universal Account Number)(?:\s*(?:no\.?|number|#))?\s*[:#.-]?\s*)(?P<v>\d{4}([ -]?)\d{4}\3\d{4})(?![\d,]|\.\d)"),
    ("LLPIN", r"(?P<pre>\b(?:LLPIN|LLP ?IN|LLP Identification Number)(?:\s*(?:no\.?|number|#))?\s*[:#.-]?\s*)(?P<v>[A-Z]{3}-\d{4})\b"),
    ("CARD", r"(?<!\w)(?<!\d[,.])(?:\d{4}[ -]){3}\d{4}(?!\w)(?![,.]\d)"),
    ("AADHAAR", r"(?<!\w)(?<!\d[,.])(?:[2-9]\d{3}([ -])\d{4}\1\d{4}|[2-9]\d{11})(?!\w)(?![,.]\d)"),
    ("PHONE", r"(?<!\w)(?<!\d[,.])(?:\+91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\w)(?![,.]\d)|(?<!\w)(?<!\d[,.])(?:\+91[ -]?)?0\d{2,4}[ -]\d{6,8}(?!\w)(?![,.]\d)"),
    ("ACCOUNT", r"(?P<pre>(?i:\b(?:a/c|acct|account|bank account|savings account|current account)(?:\s*(?:no\.?|number|#))?)\s*[:#.-]?\s*)(?P<v>[X\d]{2,}\d{4,16})\b"),
    ("MRN", r"(?P<pre>(?:[Mm]embership [Nn]o\.?|M\. ?No\.?|MRN)\s*[:#.-]?\s*)(?P<v>\d{6})\b"),
    ("DIN", r"(?P<pre>\b(?:DIN|Director Identification Number)\s*[:#.-]?\s*)(?P<v>\d{8})\b"),
]
# a date as people write one: 07/01/1990, 1990-01-07, 7 January 1990, 7th Jan, 1990, Jan 7, 1990
_MONTHS = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
DATE = (r"(?:\d{1,2}[\-./]\d{1,2}[\-./](?:19|20)?\d{2}(?!\d)|(?:19|20)\d{2}[\-./]\d{1,2}[\-./]\d{1,2}(?!\d)"
        r"|\d{1,2}(?:st|nd|rd|th)?[ \-]?(?i:" + _MONTHS + r")\.?,?[ \-]?(?:19|20)\d{2}(?!\d)"
        r"|(?i:" + _MONTHS + r")\.? \d{1,2}(?:st|nd|rd|th)?,? (?:19|20)\d{2}(?!\d))")
_STATES = (r"AN|AP|AR|AS|BR|CG|CH|DD|DL|DN|GA|GJ|HP|HR|JH|JK|KA|KL|LA|LD|MH|ML|MN|MP|MZ|NL|OD|OR|PB|PY|RJ|SK|TN|TR|TS|UK|UP|WB")
_PIN_PLACES = (r"mumbai|delhi|new delhi|pune|nagpur|nashik|thane|bengaluru|bangalore|chennai|kolkata|hyderabad|ahmedabad|jaipur|surat|"
               r"lucknow|indore|bhopal|noida|gurugram|gurgaon|ghaziabad|faridabad|chandigarh|kochi|coimbatore|vadodara|rajkot|patna|"
               r"kanpur|ludhiana|amritsar|visakhapatnam|vijayawada|madurai|mysuru|mysore|guwahati|bhubaneswar|raipur|ranchi|dehradun|"
               r"aurangabad|solapur|kolhapur|amravati|akola|nanded|jalgaon|navi mumbai|panvel|kalyan|vasai|"
               r"maharashtra|gujarat|karnataka|tamil nadu|kerala|telangana|andhra pradesh|west bengal|rajasthan|madhya pradesh|"
               r"uttar pradesh|bihar|odisha|punjab|haryana|goa|assam|jharkhand|chhattisgarh|uttarakhand|himachal pradesh")
_DIGIT_WORD = r"(?:zero|oh|one|two|three|four|five|six|seven|eight|nine)\b"
_DIGIT_VALUE = {"zero": "0", "oh": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
                "eight": "8", "nine": "9"}
# strict mode only (client text): never applied to law text, which must stay exactly as published
STRICT_PATTERNS = [
    # a birth word, then (within a few words, no digit between) the date: "DOB: 7 Jan 1990", "his birthday is 07/01/1990"
    ("DOB", r"(?P<pre>(?i:\b(?:date of birth|birth ?date|birth ?day|b'?days?|d\.? ?o\.? ?b\.?|dob|born(?: on)?)|जन्म ?दिन|"
            r"जन्म(?: ?(?:तिथि|तारीख|दिनांक))?)[^\d\n]{0,25}?)(?P<v>" + DATE + r")"),
    # the date first, a birth word after it: "07.01.1990 is his DOB", "7 January 1990, the day he was born" (S1, 12 Dec 2026)
    ("DOB", r"(?<![\w.,/-])" + DATE + r"(?=[^\d\n]{0,30}?(?i:\b(?:date of birth|birth ?date|birth ?day|b'?day|d\.? ?o\.? ?b\b|dob\b|"
            r"born\b)|जन्म))"),
    # a driving licence: state code, RTO code, year of issue, seven digits ("MH3120110012345", "MH-31-2011-0012345", and with slashes
    # or dots, "MH31/2011/0012345": final check round 3, M-l, where the state and RTO prefix was left in clear)
    ("DL", r"(?<![A-Za-z0-9])(?i:" + _STATES + r")[ ./-]?\d{2}[ ./-]?(?:19|20)\d{2}[ ./-]?\d{7}(?![A-Za-z0-9])"),
    # a ten-digit phone number written in digit words ("nine eight four five zero ..."); _real counts the words (M-l)
    ("PHONE", r"(?i)(?<![A-Za-z])" + _DIGIT_WORD + r"(?:[ ,-]+" + _DIGIT_WORD + r"){9,11}(?![A-Za-z])"),
    ("DL", r"(?P<pre>(?i:\b(?:driving licen[cs]e|d\.? ?l\.?)(?:\s*(?:no\.?|number|#))?)\s*[:#.\-]?\s*)"
           r"(?P<v>[A-Za-z]{0,2}[ -]?\d(?:[ /-]?\d){6,15})(?![A-Za-z0-9])"),
    # a PAN with a space, dot or dash between every character, or between its three parts ("A B C P S 1 2 3 4 K", "ABCPS-1234-K")
    ("PAN", r"(?<![A-Za-z0-9])(?:[A-Z](?P<s>[ .\-])(?:[A-Z](?P=s)){4}(?:\d(?P=s)){4}[A-Z]|[A-Z]{5}(?P<g>[ .\-])\d{4}(?P=g)[A-Z])"
            r"(?![A-Za-z0-9])"),
    ("VEHICLE", r"(?<![A-Za-z0-9])(?:(?:" + _STATES + r")[ -]?\d{1,2}[ -]?[A-Z]{1,3}[ -]?\d{4}|\d{2}[ -]?BH[ -]?\d{4}[ -]?[A-Z]{1,2})(?![A-Za-z0-9])"),
    ("VOTER", r"\b[A-Z]{3}\d{7}\b"),
    ("PASSPORT", r"\b[A-Z][1-9]\d{6}\b"),
    ("LLPIN", r"\bA[A-Z]{2}-\d{4}\b"),
    ("AADHAAR", r"(?<![\w.,/-])[2-9]\d{3}[ .\-/]\d{4}[ .\-/]\d{4}(?![\w,/-]|\.\d)"),       # any separator: only when the Verhoeff check holds
]
# a PIN code labelled as one, or after a city or state name (strict mode; run after the address line, which takes a whole line first)
PIN = re.compile(r"(?P<pre>(?i:\b(?:pin ?code|pincode|pin|postal code|zip(?: ?code)?)\b(?:\s*no\.?)?\s*[:#.-]?\s*|\b(?:" + _PIN_PLACES +
                 r")\s*[-–,]?\s*))(?P<v>[1-9]\d{2} ?\d{3})(?!\d|[,.]\d|/-| ?(?i:rupees|lakh|crore))")
# a date on a line that is about a person's identity document (the date there is a date of birth or the document's own)
_IDENTITY_LINE = re.compile(r"(?i)\b(?:aadhaa?r|passport|voter|epic|driving licen[cs]e|pan card|age proof|kyc|identity card)\b")
_DATE_RX = re.compile(DATE)
# an address line: address words with a PIN code on the same line
ADDRESS = re.compile(r"(?im)^[^\n]*\b(?:road|rd\.?|street|st\.|marg|nagar|lane|gali|chowk|sector|plot|flat|floor|bldg|building|tower|society|"
                     r"apartments?|colony|near|opp\.?|behind|village|taluka|tehsil|dist\.?|district|block|phase|house|h\.? ?no\.?|shop|"
                     r"complex|park|vihar|enclave|bazar|bazaar|pune|mumbai|delhi|bengaluru|bangalore|chennai|kolkata|hyderabad|ahmedabad|"
                     r"jaipur|surat|lucknow|nashik|nagpur|thane|indore|bhopal)\b[^\n]*"
                     # a PIN code, not an amount: no rupee mark (₹, `, Rs, INR) before it, no "rupees" or "/-" after it
                     r"(?<![\d,.])(?<!₹)(?<!₹ )(?<!`)(?<!` )(?<!Rs)(?<!Rs )(?<!Rs\.)(?<!Rs\. )(?<!INR)(?<!INR )"
                     r"[1-9]\d{2} ?\d{3}(?![\d,.]|/-| ?(?:rupees|lakh|crore)|\s+\d{3,})[^\n]*$")
# client text: the same, but a full stop after the PIN (the end of a sentence) does not hide the line (final check, 12 Dec 2026)
ADDRESS_STRICT = re.compile(ADDRESS.pattern.replace(r"(?![\d,.]|/-|", r"(?!\d|[,.]\d|/-|"), ADDRESS.flags)   # nor a comma (S1)
assert ADDRESS_STRICT.pattern != ADDRESS.pattern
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
KINDS = list(dict.fromkeys([k for k, _ in PATTERNS] + [k for k, _ in STRICT_PATTERNS] + ["PIN", "ADDRESS", "NAME", "NUMBER"]))
_COMPILED = [(k, re.compile(p)) for k, p in PATTERNS]
_STRICT = [(k, re.compile(p)) for k, p in STRICT_PATTERNS]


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
    if kind == "AADHAAR":
        seps = set(re.findall(r"\D", value))
        if seps and (seps - {" ", "-"} or len(seps) > 1):
            return verhoeff(value)                    # written with dots, slashes or mixed separators: an Aadhaar only when it checks
    if kind == "CARD":
        groups = re.split(r"[ -]", value)
        if all(re.fullmatch(r"(?:19|20)\d\d", g) for g in groups):
            return False
        return strict or _luhn("".join(groups))
    if kind == "PHONE" and re.search(r"[A-Za-z]", value):
        # digit words: a phone number only when they read as one (ten digits from 6-9, after an optional 0 or 91 / +91)
        d = "".join(_DIGIT_VALUE.get(w.lower(), "") for w in re.split(r"[ ,-]+", value) if w)
        d = d[1:] if len(d) == 11 and d[0] == "0" else d[2:] if len(d) == 12 and d[:2] == "91" else d
        return len(d) == 10 and d[0] in "6789"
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


def verhoeff(digits: str) -> bool:
    """The Verhoeff check digit Aadhaar numbers carry (UIDAI): True when the last digit checks."""
    c = 0
    for i, ch in enumerate(reversed(re.sub(r"\D", "", str(digits or "")))):
        c = _VD[c][_VP[i % 8][int(ch)]]
    return c == 0


_VD = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 0, 6, 7, 8, 9, 5], [2, 3, 4, 0, 1, 7, 8, 9, 5, 6], [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
       [4, 0, 1, 2, 3, 9, 5, 6, 7, 8], [5, 9, 8, 7, 6, 0, 4, 3, 2, 1], [6, 5, 9, 8, 7, 1, 0, 4, 3, 2], [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
       [8, 7, 6, 5, 9, 3, 2, 1, 0, 4], [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]]
_VP = [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 5, 7, 6, 2, 8, 3, 0, 9, 4], [5, 8, 0, 3, 7, 9, 6, 1, 4, 2], [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
       [9, 4, 5, 3, 1, 2, 6, 8, 7, 0], [4, 2, 8, 6, 5, 7, 3, 9, 0, 1], [2, 7, 9, 3, 8, 0, 6, 4, 1, 5], [7, 0, 4, 6, 9, 1, 3, 2, 5, 8]]


def _known_rx(value: str):
    """A known value as a pattern: digits may be written with spaces, dashes, dots or slashes between them; words in any case and
    spacing. None for a value too short to mask safely."""
    v = re.sub(r"\s+", " ", str(value or "")).strip()
    digits = re.sub(r"[\s\-./+]", "", v)
    if digits.isdigit():
        if len(digits) < 6:
            return None
        return re.compile(r"(?<![\w])" + r"[ \-./]?".join(digits) + r"(?![\w])")
    if len(v) < 4:
        return None
    # words in any case, with a hyphen or a space allowed between any two letters and between words, so a profile's "Dharampeth" or
    # "Dharam peth" also takes "Dharam-peth" and "DHARAM PETH" (final check round 3, M-l). Only the same letters in the same order match.
    def word(w: str) -> str:
        return "".join(re.escape(ch) + (r"[ -]?" if ch.isalpha() and i + 1 < len(w) and w[i + 1].isalpha() else "")
                       for i, ch in enumerate(w))
    return re.compile(r"(?<![\w])" + r"[\s-]*".join(word(w) for w in v.split(" ")) + r"(?![\w])", re.I)


def _known(known) -> list:
    """(kind, compiled pattern) for each known value, longest first, so "Shanti Kunj Road" is taken before "Shanti Kunj"."""
    out = []
    for kind, value in sorted({(str(k), str(v)) for k, v in (known or []) if v}, key=lambda kv: -len(kv[1])):
        rx = _known_rx(value)
        if rx is not None:
            out.append((kind, rx))
    return out


def _identity_dates(text: str):
    """Each date on a line about an identity document (Aadhaar, passport, voter id, driving licence, PAN card, KYC)."""
    pos = 0
    for line in text.split("\n"):
        if _IDENTITY_LINE.search(line):
            for m in _DATE_RX.finditer(line):
                yield pos + m.start(), pos + m.end()
        pos += len(line) + 1


def redact(text: str, names: list | None = None, keep: set | None = None, mapping: dict | None = None, strict: bool = True,
           outbound: bool = False, known: list | None = None) -> tuple:
    """(masked text, mapping {placeholder: original}). keep: kinds the task needs in clear (e.g. {'GSTIN'} for a GSTIN check).
    strict=True (default, anything leaving a firm): also names by shape and long numbers. strict=False (law text): identifiers,
    contacts, addresses and secrets only. outbound=True (with strict: client text sent to an AI model): also amounts, identifiers in
    any letter case, passport numbers, every run of 8 or more digits, and names in any form _outbound() knows (audit 11 Dec 2026).
    known: (kind, value) pairs this machine knows from the client profiles (known_values(): address parts, PIN, date of birth, phone,
    email), masked in strict mode wherever they appear. Strict mode also masks dates of birth, dates on an identity-document line,
    vehicle numbers, voter ids, passport numbers, LLPINs, an Aadhaar with any separator that passes the Verhoeff check, and a PIN code
    after a city, state or PIN label (final check, 12 Dec 2026)."""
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
    if strict:                                          # client text only: law text stays exactly as published
        for kind, rx in _STRICT:
            if kind not in keep:
                out = _outside_placeholders(rx, out, lambda m, k=kind: m.group(0) if not _real(k, m.group("v") if "v" in m.re.groupindex
                                            else m.group(0), strict, m) else (m.group("pre") + ph(k, m.group("v"))) if "v" in m.re.groupindex
                                            else ph(k, m.group(0)))
        if "DOB" not in keep:
            for a, b in reversed(list(_identity_dates(out))):
                if not _PLACEHOLDER.fullmatch(out[a:b]):
                    out = out[:a] + ph("ID_DATE", out[a:b]) + out[b:]
    if strict and outbound and "NUMBER" not in keep:    # every long digit run whole, before a shorter pattern takes only part of it
        out = _outside_placeholders(_O_DIGITS, out, lambda m: m.group(0) if _O_DATE.fullmatch(m.group(0)) else ph("NUMBER", m.group(0)))
    if "AADHAAR" not in keep:                           # a number labelled Aadhaar/UID is one, whatever its shape says
        out = _LABELLED_AADHAAR.sub(lambda m: m.group("pre") + ph("AADHAAR", m.group("v")), out)
    if "ADDRESS" not in keep:
        out = (ADDRESS_STRICT if strict else ADDRESS).sub(lambda m: ph("ADDRESS", m.group(0).strip()) if _is_address(m.group(0), strict)
                                                          else m.group(0), out)
    if strict:
        for kind, rx in _known(known):
            if kind not in keep:
                out = _outside_placeholders(rx, out, lambda m, k=kind: ph(k, m.group(0)))
        if "PIN" not in keep:
            out = _outside_placeholders(PIN, out, lambda m: m.group("pre") + ph("PIN", m.group("v")))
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
    if strict and outbound:
        out = _outbound(out, ph, keep)
    return out, mapping


# ---------- outbound mode: client text that is about to be sent to an AI model (audit 11 Dec 2026) ----------
# The chart's claim is "strips PAN, names, accounts and amounts before anything leaves". The gateway then checks the result with
# neurotrom/leakscan.py, whose rules are written separately, and refuses to send anything it still finds.
_PLACEHOLDER = re.compile(r"\[[A-Z_]+-\d+\]")
_O_CODES = [
    ("GSTIN", re.compile(r"(?<![A-Za-z0-9])\d{2}[A-Za-z]{5}\d{4}[A-Za-z][A-Za-z0-9][Zz][A-Za-z0-9](?![A-Za-z0-9])")),
    ("CIN", re.compile(r"(?<![A-Za-z0-9])[LUlu]\d{5}[A-Za-z]{2}\d{4}[A-Za-z]{3}\d{6}(?![A-Za-z0-9])")),
    ("UDIN", re.compile(r"(?<![A-Za-z0-9])\d{8}[A-Za-z]{6}\d{4}(?![A-Za-z0-9])")),
    ("ARN", re.compile(r"(?<![A-Za-z0-9])[Aa][A-Za-z]\d{8}[A-Za-z0-9]{5,7}(?![A-Za-z0-9])")),
    ("PAN", re.compile(r"(?<![A-Za-z0-9])[A-Za-z]{5} ?\d{4} ?[A-Za-z](?![A-Za-z0-9])")),
    ("PAN", re.compile(r"(?<![A-Za-z0-9])(?:[A-Za-z](?P<s>[ .\-])(?:[A-Za-z](?P=s)){4}(?:\d(?P=s)){4}[A-Za-z]|"
                       r"[A-Za-z]{5}(?P<g>[ .\-])\d{4}(?P=g)[A-Za-z])(?![A-Za-z0-9])")),
    ("DL", re.compile(r"(?i)(?<![A-Za-z0-9])(?:" + _STATES + r")[ ./-]?\d{2}[ ./-]?(?:19|20)\d{2}[ ./-]?\d{7}(?![A-Za-z0-9])")),
    ("TAN", re.compile(r"(?<![A-Za-z0-9])[A-Za-z]{4}\d{5}[A-Za-z](?![A-Za-z0-9])")),
    ("IFSC", re.compile(r"(?<![A-Za-z0-9])[A-Za-z]{4}0[A-Za-z0-9]{6}(?![A-Za-z0-9])")),
    ("PASSPORT", re.compile(r"(?<![A-Za-z0-9])[A-Za-z] ?\d{7}(?![A-Za-z0-9])")),
    ("VEHICLE", re.compile(r"(?i)(?<![A-Za-z0-9])(?:(?:" + _STATES + r")-?\d{1,2}-?[A-Za-z]{1,3}-?\d{4}|\d{2}-?BH-?\d{4}-?[A-Za-z]{1,2})(?![A-Za-z0-9])")),
    ("VOTER", re.compile(r"(?<![A-Za-z0-9])[A-Za-z]{3}\d{7}(?![A-Za-z0-9])")),
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
]
# 8 or more digits however they are spaced: account, card, Aadhaar, phone, acknowledgement. A date or a year range is not one.
_O_DIGITS = re.compile(r"(?<![\w\[])\+?\d(?:[ \-./]?\d){7,}(?![\w\]])")
_O_DATE = re.compile(r"\d{1,2}[\-./]\d{1,2}[\-./](?:19|20)?\d{2}|(?:19|20)\d{2}[\-./]\d{1,2}[\-./]\d{1,2}|(?:19|20)\d{2} ?[\-/] ?(?:19|20)?\d{2}")
_O_RUPEE = r"(?:₹|`|\b[Rr][Ss]\.?|\bINR|\binr|\b[Rr]upees?)"
_O_AMOUNT = re.compile(
    _O_RUPEE + r"\s*\d[\d,]*(?:\.\d+)?"
    r"|(?<![A-Za-z0-9.,])\d[\d,]*(?:\.\d+)?\s*(?:/-|(?i:rupees?|rs|inr|lakhs?|lacs?|crores?|cr|thousand|k|paise)\b)"
    r"|(?<![\w.,/\[-])\d{1,3}(?:,\d{2,3})+(?:\.\d+)?(?![\w,\]])"
    r"|(?<![\w.,/\[-])\d{4,}(?:\.\d+)?(?![\w,/\]])"
    r"|(?<![\w.,/\[])\d+\.\d{2}(?![\w,\]])")
_O_NUMWORD = (r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|"
              r"nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|lakhs?|lacs?|crores?|and)")
_O_AMOUNT_WORDS = re.compile(r"(?i)\b(?:" + _O_NUMWORD + r"[\s-]+)+(?:thousand|lakhs?|lacs?|crores?|hundred)\b"
                             r"(?:[\s-]+(?:" + _O_NUMWORD + r"\b|rupees?\b))*")
_O_NUMBER_LABEL = re.compile(r"(?i)(?:section|sec\.?|s\.|rule|form|notification|circular|no\.?|order|clause|schedule|chapter|article|"
                             r"item|entry|para(?:graph)?|page|f\. ?no\.?|hsn|sac|code|version|v)\s*$")
_O_LABEL = re.compile(r"(?i)(?P<pre>\b(?:name|client|assessee|employee|employer|deductee|deductor|landlord|tenant|director|partner|"
                      r"proprietor|father|mother|husband|wife|spouse|son|daughter|guardian|nominee|payee|payer|customer|buyer|seller|"
                      r"sender|s/o|d/o|w/o|c/o|dear|attn|attention)\b(?:'s)?(?: +(?:name|of))? *[:\-–] *)"
                      r"(?P<v>[A-Za-z][A-Za-z.']*(?: [A-Za-z][A-Za-z.']*){0,4})")
_O_JSON = re.compile(r'(?i)(?P<pre>"(?:[a-z_]*_)?(?:name|client|party|employer|deductor|deductee|landlord|tenant|payee|payer|customer|'
                     r'supplier|vendor|buyer|seller|director|partner|proprietor|sender|recipient|to|from)"\s*:\s*")(?P<v>[^"]{2,})(?=")')
_O_HONORIFIC = re.compile(r"(?i)\b(?:mr|mrs|ms|miss|shri|smt|sri|shrimati|kumari|dr|ca|adv|late)\.? +[A-Za-z][A-Za-z.]*"
                          r"(?: +[A-Z][A-Za-z.]*){0,3}")
_O_CAPS = re.compile(r"\b[A-Z][a-z]{2,}(?: +[A-Z][a-z]{2,}){1,4}\b")


def _outside_placeholders(rx, text: str, fn) -> str:
    """rx.sub on the text between placeholders only, so a placeholder's own digits are never masked again."""
    parts = _PLACEHOLDER.split(text)
    marks = _PLACEHOLDER.findall(text)
    out = [rx.sub(fn, parts[0])]
    for mk, part in zip(marks, parts[1:]):
        out += [mk, rx.sub(fn, part)]
    return "".join(out)


def _outbound(out: str, ph, keep: set) -> str:
    from . import leakscan                    # the name list and the dictionary only (data, not the check's rules)
    common, words = leakscan.common_names(), leakscan.english_words()

    def name_like(w: str) -> bool:
        lw = w.lower()
        if lw in common:
            return True
        if lw in _O_TRADE or not words:
            return False
        return lw not in words and lw.rstrip("s") not in words

    if "NAME" not in keep:
        for rx in (_O_JSON, _O_LABEL):
            out = _outside_placeholders(rx, out, lambda m: m.group("pre") + ph("NAME", m.group("v").strip())
                                        if m.group("v").strip().lower() not in _O_TRADE else m.group(0))
        out = _outside_placeholders(_O_HONORIFIC, out, lambda m: ph("NAME", m.group(0)))
        out = _outside_placeholders(_O_CAPS, out, lambda m: ph("NAME", m.group(0)) if any(name_like(w) for w in m.group(0).split())
                                    else m.group(0))
        out = _outside_placeholders(re.compile(r"(?<![A-Za-z])[A-Za-z]+(?![A-Za-z])"), out,
                                    lambda m: ph("NAME", m.group(0)) if m.group(0).lower() in common else m.group(0))
    for kind, rx in _O_CODES:
        if kind not in keep:
            out = _outside_placeholders(rx, out, lambda m, k=kind: ph(k, m.group(0)))
    if "NUMBER" not in keep:
        out = _outside_placeholders(_O_DIGITS, out, lambda m: m.group(0) if _O_DATE.fullmatch(m.group(0)) else ph("NUMBER", m.group(0)))
    if "AMOUNT" not in keep:
        dates = {"s": None, "spans": []}

        def in_date(m) -> bool:
            """A match inside a whole date ("07.01" of 07.01.1990): the date stays whole, never cut into an amount and a year."""
            if dates["s"] is not m.string:
                dates.update(s=m.string, spans=[d.span() for d in _DATE_RX.finditer(m.string)])
            return any(a < m.end() and m.start() < b for a, b in dates["spans"])

        def amount(m):
            v = m.group(0)
            if in_date(m):
                return v
            if re.fullmatch(r"\d{4}", v) and 1900 <= int(v) <= 2099:
                return v                                                         # a year
            if re.fullmatch(r"\d{4,}(?:\.\d+)?", v):
                if _O_NUMBER_LABEL.search(m.string[max(0, m.start() - 24):m.start()]):
                    return v                                                     # "Notification No. 4500": a number, not an amount
                if re.match(r" ?[\-/] ?(?:19|20)?\d{2}\b", m.string[m.end():m.end() + 6]) and 1900 <= int(v[:4]) <= 2099:
                    return v                                                     # "2025-26"
            return ph("AMOUNT", v)
        out = _outside_placeholders(_O_AMOUNT_WORDS, out, lambda m: ph("AMOUNT", m.group(0)))
        out = _outside_placeholders(_O_AMOUNT, out, amount)
    return out


_O_TRADE = {"goods", "services", "tax", "taxes", "income", "central", "state", "integrated", "union", "territory", "act", "rules", "rule",
            "section", "form", "return", "returns", "credit", "input", "output", "invoice", "bank", "limited", "private", "ltd", "pvt",
            "llp", "company", "india", "indian", "government", "ministry", "finance", "board", "direct", "indirect", "customs", "excise",
            "gst", "gstr", "tds", "tcs", "itr", "ais", "tis", "annual", "monthly", "quarterly", "statement", "certificate", "assessment",
            "year", "financial", "deduction", "salary", "house", "property", "capital", "gains", "business", "profession", "other",
            "sources", "chapter", "schedule", "part", "notification", "circular", "tally", "prime", "zoho", "books", "excel", "ledger",
            "journal", "voucher", "sales", "purchase", "purchases", "register", "reconciliation", "summary", "exhibit", "client",
            "current", "account", "savings", "fixed", "deposit", "interest", "dividend", "rent", "rental", "commission", "professional",
            "fees", "fee", "contract", "contractor", "payment", "payments", "receipt", "receipts", "expense", "expenses", "total",
            "january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december",
            "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday", "please", "thanks", "regards", "dear", "kindly",
            "compute", "computation", "working", "draft", "review", "approve", "reject", "check", "verify", "file", "filing", "due",
            "date", "dates", "new", "regime", "old", "standard", "rebate", "surcharge", "cess", "advance", "self", "audit", "report",
            "tribunal", "court", "high", "supreme", "commissioner", "officer", "appeals", "notice", "reply", "order", "penalty", "late"}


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
    for _ in range(4):                     # a value may itself hold a placeholder (an address line around a known locality)
        before = text
        for p, v in sorted(mapping.items(), key=lambda x: -len(x[0])):
            text = text.replace(p, v)
        if text == before or not _PLACEHOLDER.search(text):
            break
    return text


def leaks(text: str, names: list | None = None, keep: set | None = None, strict: bool = True, known: list | None = None) -> list:
    """Identifiers still present in a text that should have been masked ([] = clean). Placeholders are not leaks."""
    keep = {k.upper() for k in (keep or set())}
    t = str(text or "")
    found = []
    if strict:
        for kind, rx in _STRICT:
            if kind not in keep:
                found += [f"{kind}: {m.group('v') if 'v' in m.re.groupindex else m.group(0)}" for m in rx.finditer(t)
                          if _real(kind, m.group("v") if "v" in m.re.groupindex else m.group(0), strict, m)]
        if "DOB" not in keep:
            found += [f"ID_DATE: {t[a:b]}" for a, b in _identity_dates(t)]
        for kind, rx in _known(known):
            if kind not in keep:
                found += [f"{kind}: {m.group(0)}" for m in rx.finditer(t)]
        if "PIN" not in keep:
            found += [f"PIN: {m.group('v')}" for m in PIN.finditer(t)]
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
        found += [f"ADDRESS: {m.group(0).strip()[:60]}" for m in (ADDRESS_STRICT if strict else ADDRESS).finditer(t)
                  if _is_address(m.group(0), strict)]
    if "NAME" not in keep:
        found += [f"NAME: {n}" for n in _clean_names(names) if re.search(r"(?<!\w)" + re.escape(n) + r"(?!\w)", t, re.I)]
        if strict:
            found += [f"NAME: {m.group(0)}" for m in ENTITY.finditer(t)] + [f"NAME: {m.group(0)}" for m in HONORIFIC.finditer(t)]
    if strict and "NUMBER" not in keep:
        found += [f"NUMBER: {m.group(0)}" for m in LONG_NUMBER.finditer(t)
                  if not _NUMBER_CONTEXT.search(m.string[max(0, m.start() - 30):m.start()])]
    return found


# profile fields that hold a personal value of a known kind (the client profile: folder meta, matter.json)
_PROFILE_FIELDS = {"dob": "DOB", "date_of_birth": "DOB", "birth_date": "DOB", "mobile": "PHONE", "phone": "PHONE", "email": "EMAIL",
                   "aadhaar": "AADHAAR", "passport": "PASSPORT", "voter_id": "VOTER", "pin": "PIN", "pincode": "PIN", "pin_code": "PIN",
                   "locality": "ADDRESS", "street": "ADDRESS", "road": "ADDRESS", "area": "ADDRESS", "building": "ADDRESS",
                   "premises": "ADDRESS", "flat": "ADDRESS", "landmark": "ADDRESS", "vehicle": "VEHICLE"}
_ADDRESS_KEYS = {"flat", "building", "premises", "road", "street", "locality", "area", "landmark", "village", "post_office", "line1",
                 "line2", "address1", "address2"}
_PIN_ONLY = re.compile(r"(?<!\d)([1-9]\d{2} ?\d{3})(?!\d)")
_CITY_OR_STATE = re.compile(r"(?i)^(?:" + _PIN_PLACES + r"|india|bharat)$")


def _address_parts(text: str) -> list:
    """The personal parts of an address written as one string: each comma-separated part, without the PIN (returned as its own kind),
    without a city or state alone (not personal, and masking one would blank law text that names it), and without a part made only of
    ordinary words or digits ("Flat 12", "Ring Road": too common to mask everywhere)."""
    from . import leakscan
    words = leakscan.english_words()
    out = []
    for part in re.split(r"[,;\n]+", str(text or "")):
        for pin in _PIN_ONLY.findall(part):
            out.append(("PIN", pin))
        part = re.sub(r"\s+", " ", _PIN_ONLY.sub(" ", part)).strip(" -.:")
        if len(part) < 4 or _CITY_OR_STATE.match(part):
            continue
        tokens = re.findall(r"[^\W\d_]+", part)
        rare = [w for w in tokens if len(w) >= 3 and w.lower() not in words and w.lower() not in _O_TRADE]
        if rare:
            out.append(("ADDRESS", part))
        out += [("ADDRESS", w) for w in rare if len(w) >= 5 and len(tokens) > 1      # "Dharampeth" alone, as people write it,
                and not _CITY_OR_STATE.match(w)]                                     # but never a city or state alone
    return out


def profile_values(meta: dict) -> list:
    """(kind, value) pairs of one client profile that masking must catch wherever they appear: the address's personal parts and PIN,
    the date of birth, phone and email, and other personal fields."""
    out = []
    m = meta if isinstance(meta, dict) else {}
    addr = m.get("address")
    if isinstance(addr, dict):
        for k, v in addr.items():
            v = str(v or "").strip()
            if not v:
                continue
            if k in ("pin", "pincode", "pin_code") and _PIN_ONLY.fullmatch(v):
                out.append(("PIN", v))
            elif k in _ADDRESS_KEYS:
                out += [x for x in _address_parts(v) if x[0] == "ADDRESS"]
    elif addr:
        out += _address_parts(str(addr))
    for k, v in m.items():          # any other address field ("residential_address", "registered_address", "residence")
        if k != "address" and isinstance(v, str) and v.strip() and re.search(r"(?i)address|residence|^addr", str(k)) \
                and "mail" not in str(k).lower():
            out += _address_parts(v)
    for k, kind in _PROFILE_FIELDS.items():
        v = m.get(k)
        if isinstance(v, (str, int)) and str(v).strip():
            v = str(v).strip()
            if kind == "ADDRESS":
                out += [x for x in _address_parts(v) if x[0] == "ADDRESS"]
            else:
                out.append((kind, v))
    return list(dict.fromkeys(out))


def known_values() -> list:
    """Every client profile's personal values on this machine (profile_values of each client folder's details). Optional: a fresh
    install has none."""
    out: list = []
    try:
        from .desk import learn
        for m in learn.folder.list_matters():
            try:
                out += profile_values(learn.folder.meta(m["name"]))
            except Exception:      # noqa: BLE001 - one unreadable client must not stop masking of the others
                continue
    except Exception:      # noqa: BLE001 - no client folders yet
        pass
    return list(dict.fromkeys(out))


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
