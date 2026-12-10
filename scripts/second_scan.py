"""The second scanner for samples/ and knowledge/: written separately from the masking module (it imports nothing from lawkit/mask.py
and uses its own patterns), so one scanner's blind spot is not the other's.

  python scripts/second_scan.py FILE...          exit 1 and one line per finding if anything personal or hidden is found

Office files (.xlsx .xlsm .docx .pptx) are opened as zip archives: every part is read, and parts that can hide content (comments,
drawings, media, embedded objects, external links, macros, custom XML, named ranges, hidden sheets, revisions) are findings in themselves.
Text files are read as text. Any other file type is a finding. EXHIBIT_PRIVATE_NAMES may name a file of private names, one per line."""
from __future__ import annotations

import os
import re
import sys
import zipfile
from pathlib import Path

CHECKS = [
    ("PAN", r"(?<![A-Za-z0-9])[A-Za-z]{3}[ABCFGHLJPTKabcfghljptk][A-Za-z][0-9]{4}[A-Za-z](?![A-Za-z0-9])"),
    ("GSTIN", r"(?<![A-Za-z0-9])[0-3][0-9][A-Za-z]{5}[0-9]{4}[A-Za-z][0-9A-Za-z][Zz][0-9A-Za-z](?![A-Za-z0-9])"),
    ("TAN", r"(?<![A-Za-z0-9])[A-Za-z]{4}[0-9]{5}[A-Za-z](?![A-Za-z0-9])"),
    ("CIN", r"(?<![A-Za-z0-9])[LUlu][0-9]{5}[A-Za-z]{2}[0-9]{4}[A-Za-z]{3}[0-9]{6}(?![A-Za-z0-9])"),
    ("IFSC", r"(?<![A-Za-z0-9])[A-Z]{4}0[A-Z0-9]{6}(?![A-Za-z0-9])"),
    ("AADHAAR", r"(?<![0-9])[2-9][0-9]{3}[ -]?[0-9]{4}[ -]?[0-9]{4}(?![0-9])"),
    ("MOBILE", r"(?<![0-9])(?:\+?91[ -]?)?[6-9][0-9]{4}[ -]?[0-9]{5}(?![0-9])"),
    ("LANDLINE", r"(?<![0-9])0[1-9][0-9]{1,3}[ -][0-9]{6,8}(?![0-9])"),
    ("EMAIL", r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    ("UPI", r"(?<![A-Za-z0-9.])[A-Za-z0-9._-]{3,}@(?:ok[a-z]+|ybl|ibl|axl|upi|paytm|apl|icici|sbi|hdfcbank)(?![A-Za-z])"),
    ("PIN", r"(?i)(?:pin|pincode|pin code|postal)\W{0,3}[1-9][0-9]{2} ?[0-9]{3}(?![0-9])|(?<![0-9])[1-9][0-9]{5}(?![0-9])"),
    ("LONG_DIGITS", r"(?<![0-9])[0-9]{9,}(?![0-9])"),
    ("STREET", r"(?i)\b(?:flat|house|plot|door|shop)\s*(?:no\.?|number)?\s*[0-9]+|\b[0-9]+\s*,?\s*(?:main road|cross road|street|nagar|colony|layout|marg|lane)\b"),
    ("PERSON", r"\b(?:Mr|Mrs|Ms|Shri|Smt|Kum|Dr)\.?\s+[A-Z][a-z]{2,}"),
    ("COMPANY", r"\b(?!(?:Local|Body|Artificial|Juridical|Association|Government|Hindu|Undivided|Family|Firm|Trust|Company|Individual|Person|Persons|Public|Private|Foreign|Domestic|Indian|Authority|Partnership|Liability|Sole|Proprietor|Proprietorship|Society|Cooperative|Co-operative)\b)"
                r"[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z]+){0,4}\s+(?:Pvt|Private|Ltd|Limited|LLP)\b(?!\s+Liability)"),
    ("KEY", r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}\b|\bsk-[A-Za-z0-9-]{20,}\b|\bxox[bpas]-[A-Za-z0-9-]{10,}"),
]
CHECKS = [(k, re.compile(v)) for k, v in CHECKS]
OFFICE = {".xlsx", ".xlsm", ".docx", ".pptx"}
TEXT = {".md", ".txt", ".csv", ".json", ".yml", ".yaml"}
HIDING_PARTS = re.compile(r"(?i)comments|threadedcomments|persons/|drawings/|media/|embeddings/|externallinks/|vbaproject|customxml/|"
                          r"activex|ctrlprops|people\.xml|revisions/|printersettings")
HIDING_XML = [("hidden sheet", re.compile(r'state="(?:hidden|veryHidden)"')), ("named range", re.compile(r"<definedName\b")),
              ("tracked change", re.compile(r"<w:(?:ins|del)\b")), ("hidden row or column", re.compile(r'hidden="(?:1|true)"')),
              ("data validation list", re.compile(r"<dataValidation\b"))]
PEOPLE_PROPS = re.compile(r"<(?:dc:creator|cp:lastModifiedBy|Manager|Company)(?:\s[^>]*)?>([^<]*)<")      # attributes (xmlns) allowed
ALLOWED_AUTHORS = {"", "exhibit", "openpyxl"}


def names() -> list:
    p = os.environ.get("EXHIBIT_PRIVATE_NAMES")
    if not p or not Path(p).exists():
        return []
    return [n.strip() for n in Path(p).read_text(encoding="utf-8").splitlines() if len(n.strip()) >= 4]


def _office(path: Path) -> tuple:
    found, texts = [], []
    with zipfile.ZipFile(path) as z:
        for part in z.namelist():
            if HIDING_PARTS.search(part):
                found.append(f"part that can hide content: {part}")
                continue
            if not part.endswith((".xml", ".rels")):
                found.append(f"non-XML part: {part}")
                continue
            xml = z.read(part).decode("utf-8", "ignore")
            for what, rx in HIDING_XML:
                if rx.search(xml):
                    found.append(f"{what} in {part}")
            for m in PEOPLE_PROPS.finditer(xml):
                if m.group(1).strip().lower() not in ALLOWED_AUTHORS:
                    found.append(f"a person or company in the file properties ({part})")
            if part.startswith(("xl/theme/", "word/theme/", "ppt/theme/")) or part.endswith(("styles.xml", ".rels", "[Content_Types].xml")):
                continue
            for f in re.findall(r"<f(?:\s[^>]*)?>([^<]*)</f>", xml):
                for n in re.findall(r"(?<![A-Za-z$0-9.])[0-9]{5,}(?![0-9.])", f):
                    if int(n) % 1000:
                        found.append(f"formula constant {n[:2]}…{n[-1:]} in {part} (a law threshold is a round figure; this is not)")
            xml = re.sub(r"<f(?:\s[^>]*)?>[^<]*</f>", " ", xml)        # formulas checked above: round law thresholds (5,00,000) are not PINs
            texts.append(re.sub(r"<[^>]+>", " ", xml))
    return found, "\n".join(texts)


def scan(path: Path, private: list) -> list:
    suf = path.suffix.lower()
    if suf in OFFICE:
        found, text = _office(path)
    elif suf in TEXT:
        found, text = [], path.read_text(encoding="utf-8", errors="ignore")
    else:
        return [f"{path.name}: file type {suf or '(none)'} is not allowed"]
    for kind, rx in CHECKS:
        for m in rx.finditer(text):
            v = m.group(0)
            found.append(f"{kind} {v[:3]}…{v[-2:]}" if len(v) > 6 else f"{kind} …")
    low = text.lower()
    for n in private:
        if re.search(r"(?<!\w)" + re.escape(n.lower()) + r"(?!\w)", low):
            found.append(f"private name {n[:2]}…")
    return [f"{path.name}: {f}" for f in dict.fromkeys(found)]


def main(argv: list) -> int:
    private = names()
    findings = []
    for a in argv:
        findings += scan(Path(a), private)
    if findings:
        print(f"SECOND SCAN: {len(findings)} finding(s)")
        for f in findings[:200]:
            print("  " + f)
        return 1
    print(f"second scan: {len(argv)} file(s) clean")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
