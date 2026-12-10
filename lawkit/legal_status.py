# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/legal_status.py); edit it there, not here.
"""Instrument registry derived from the archive: identity (kind/number/year), issue date, consolidation family
and whether a later consolidation supersedes it. Rebuilt idempotently into the search DB (table instruments)."""
from __future__ import annotations

import re
import sqlite3

from . import config

MONTHS = {m: i for i, m in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october",
     "november", "december"], 1)}
_MONTH = r"(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)"
ID_RE = re.compile(r"^(?P<ident>.{3,90}?)\s*,?\s*(?:dated|dt)\.?\s*(?:the\s+)?(?P<date>\d{4}-\d{2}-\d{2}|\d{1,2}[./-]\d{1,2}[./-]\d{4}|"
                   r"\d{1,2}(?:st|nd|rd|th)?\s+" + _MONTH + r"\.?,?\s*\d{4})", re.I)
# the date in these titles belongs to the instrument being corrected or amended, not to this document: no identity from the title
DESCRIPTION_RE = re.compile(r"\s[—–]\s|\bseeks? to\b|\bamend|\bcorrigend|\bin supersession", re.I)
NOT_OWN_DATE_RE = re.compile(r"^\s*(?:corrigend|errat|amendment|further amendment|amendments? (?:in|to)|press[- ]release|notification with respect)", re.I)
CONSOL_RE = re.compile(r"^(?P<fam>.+?)\s+[—-]\s+(?:reference consolidation|early reference copy|consolidated).*?(?:as (?:on|at)\s+(?P<date>.+))$", re.I)


def date_variants(y: int, m: int, d: int):
    """All textual forms an answer might use for one date."""
    name = [k for k, v in MONTHS.items() if v == m][0]
    return {f"{d:02d}.{m:02d}.{y}", f"{d}.{m}.{y}", f"{d:02d}-{m:02d}-{y}", f"{d:02d}/{m:02d}/{y}",
            f"{y}-{m:02d}-{d:02d}", f"{d} {name} {y}", f"{d:02d} {name} {y}"}


def extract_dates(text: str):
    """Normalised (y, m, d) tuples for every date mentioned in text."""
    out = set()
    t = text.lower()
    for d, mo, y in re.findall(r"\b(\d{1,2})[./-](\d{1,2})[./-](\d{4})\b", t):
        out.add((int(y), int(mo), int(d)))
    for y, mo, d in re.findall(r"\b(\d{4})-(\d{2})-(\d{2})\b", t):
        out.add((int(y), int(mo), int(d)))
    for d, mon, y in re.findall(r"\b(\d{1,2})(?:st|nd|rd|th)?[\s,]+(?:of\s+)?([a-z]+)[\s,]+(\d{4})\b", t):
        if mon in MONTHS:
            out.add((int(y), MONTHS[mon], int(d)))
    return out


REF_RE = re.compile(
    r"(?P<rel>amend\w*|supersession|supersede\w*|rescind\w*|substitut\w*)[^;]{0,260}?"
    r"(?:Notification|Circular|Order)\s+No\.?\s*(?P<num>[\w/().-]+?(?:\s*[-–]\s*[A-Za-z]+(?:\s+[A-Za-z]+){0,3}(?:\s*\([A-Za-z]+\))?)?)\s*[,(]?\s*(?:dated|dt\.?)\s*(?:the\s+)?(?P<date>\d{1,2}[./-]\d{1,2}[./-]\d{4}|\d{1,2}(?:st|nd|rd|th)?\s+[A-Za-z]+,?\s+\d{4})",
    re.I)


def _norm(x: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (x or "").lower())


def build_amendments(c) -> int:
    """Edges: this instrument amends/supersedes that one (resolved when the target is in the archive)."""
    c.execute("""CREATE TABLE IF NOT EXISTS amendments (
        source_path TEXT NOT NULL, relation TEXT NOT NULL, target_number TEXT NOT NULL, target_date TEXT,
        target_path TEXT, PRIMARY KEY (source_path, relation, target_number, target_date))""")
    index = {}
    for path, number, issue in c.execute("SELECT path, number, issue_date FROM instruments WHERE issue_date IS NOT NULL"):
        index[(_norm(number), issue)] = path
    c.execute("DELETE FROM amendments")
    n = 0
    for path, in c.execute("SELECT path FROM instruments WHERE issue_date IS NOT NULL").fetchall():
        text = " ".join(r[0] for r in c.execute("SELECT content FROM pages WHERE path=? ORDER BY page_no LIMIT 2", (path,)))
        for m in REF_RE.finditer(re.sub(r"\s+", " ", text)):
            ds = extract_dates(m.group("date"))
            if not ds:
                continue
            iso = "%04d-%02d-%02d" % sorted(ds)[0]
            rel = "supersedes" if re.match(r"(supers|rescind|substit)", m.group("rel"), re.I) else "amends"
            target = index.get((_norm(m.group("num")), iso))
            if target == path:
                continue
            c.execute("INSERT OR IGNORE INTO amendments VALUES(?,?,?,?,?)", (path, rel, m.group("num").strip(), iso, target))
            n += 1
    c.commit()
    return n


def identity(title: str):
    """(kind, number, year, issue date) when the title names this document's own number and date, else None. A date that belongs to
    another instrument (a corrigendum's or amendment's target, "X — seeks to amend Y dated D") is never this document's identity."""
    m = None if NOT_OWN_DATE_RE.match(title or "") else ID_RE.match((title or "").strip())
    if not m or DESCRIPTION_RE.search(m.group("ident")):
        return None
    ds = extract_dates(m.group("date"))
    if not ds:
        return None
    y, mo, d = sorted(ds)[0]
    number = re.sub(r"^(?:CBDT|CBIC)?\s*(?:Notification|Circular|Order|Instruction)\s+No\.?\s*", "", m.group("ident"), flags=re.I).strip(" -—,")
    kind = next((k for k in ("Circular", "Order", "Instruction") if k.lower() in title.lower()[:60]), "Notification")
    return kind, number, y, f"{y:04d}-{mo:02d}-{d:02d}"


def build() -> dict:
    if not config.SEARCH_DB.exists():
        return {"instruments": 0}
    c = sqlite3.connect(str(config.SEARCH_DB), timeout=60)
    c.execute("""CREATE TABLE IF NOT EXISTS instruments (
        path TEXT PRIMARY KEY, kind TEXT, number TEXT, year INTEGER, issue_date TEXT,
        family TEXT, consolidation_date TEXT, status TEXT NOT NULL, note TEXT NOT NULL DEFAULT '')""")
    rows = c.execute("SELECT path, title FROM documents WHERE path LIKE 'documents/%'").fetchall()
    recs, fam_dates = [], {}
    for path, title in rows:
        kind = number = year = issue = fam = cdate = None
        got = identity(title)
        if got:
            kind, number, year, issue = got
        cm = CONSOL_RE.match(title)
        if cm:
            fam = cm.group("fam").strip().lower()
            ds = extract_dates(cm.group("date"))
            cdate = "%04d-%02d-%02d" % sorted(ds)[0] if ds else None
            if cdate:
                fam_dates.setdefault(fam, []).append(cdate)
        recs.append([path, kind, number, year, issue, fam, cdate, title])
    n_sup = 0
    for r in recs:
        path, kind, number, year, issue, fam, cdate, title = r
        status, note = "unresolved", "no machine-readable identity or consolidation date"
        if fam and cdate:
            latest = max(fam_dates[fam])
            if cdate < latest:
                status, note, n_sup = "superseded_consolidation", f"newer consolidation as on {latest} exists in the archive", n_sup + 1
            else:
                status, note = "latest_archived_consolidation", "newest consolidation in the archive; later amendments may exist"
        elif issue:
            status, note = "issued_instrument", f"issued {issue}"
        c.execute("INSERT INTO instruments VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(path) DO UPDATE SET kind=excluded.kind,"
                  "number=excluded.number,year=excluded.year,issue_date=excluded.issue_date,family=excluded.family,"
                  "consolidation_date=excluded.consolidation_date,status=excluded.status,note=excluded.note",
                  (path, kind, number, year, issue, fam, cdate, status, note))
    c.commit()
    edges = build_amendments(c)
    resolved = c.execute("SELECT count(*) FROM amendments WHERE target_path IS NOT NULL").fetchone()[0]
    c.execute("""UPDATE instruments SET status='amended_by_later_instrument',
                 note='amended or superseded by ' || (SELECT count(*) FROM amendments a WHERE a.target_path=instruments.path) || ' later instrument(s) in the archive'
                 WHERE status='issued_instrument' AND path IN (SELECT target_path FROM amendments WHERE target_path IS NOT NULL)""")
    c.commit()
    stats = dict(c.execute("SELECT status, count(*) FROM instruments GROUP BY 1").fetchall())
    c.close()
    return {"instruments": len(recs), "by_status": stats, "amendment_edges": edges, "edges_resolved": resolved}


def lookup_issue_date(path: str):
    with sqlite3.connect(f"file:{config.SEARCH_DB}?mode=ro", uri=True, timeout=30) as c:
        try:
            r = c.execute("SELECT issue_date, kind, number FROM instruments WHERE path=?", (path,)).fetchone()
        except sqlite3.OperationalError:
            return None
    return r if r and r[0] else None
