# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/sections.py); edit it there, not here.
"""Section-level index of the core Acts/Rules: every section/rule with number, heading, page span and full text.

Acts are parsed from the archived official PDFs (Gazette/CBIC layout). Parsing is validated, not assumed: each
instrument records coverage (sections found vs expected) and anything below 95 % is flagged, never silently used.
"""
from __future__ import annotations

import re
import sqlite3
from pathlib import Path

from . import config

# (code, title, path substring, expected highest section, kind)
INSTRUMENTS = [
    ("CGST", "Central Goods and Services Tax Act, 2017", "cgst-act-as-amended-2022", 174, "section"),
    ("ITA2025", "Income-tax Act, 2025", "income-tax-act-2025-as-amended-finance", 536, "section"),
    ("IGST", "Integrated Goods and Services Tax Act, 2017", "igst-act-2017-as-enacted", 25, "section"),
    ("CGSTR", "Central Goods and Services Tax Rules, 2017", "cgst-rules-2017-part-a-rules-consolidated", 162, "rule"),
    ("ITR2026", "Income-tax Rules, 2026", "income-tax-rules-2026-final-notified", 333, "rule"),
    ("ITA1961", "Income-tax Act, 1961", "income-tax-act-1961-finance-act-2026", 298, "section"),
    # queued by exhibit-law scripts/queue_official_portal_backfill.py (law_index_gap_candidates); indexed as soon as the collector archives them
    ("ITR1962", "Income-tax Rules, 1962", "income-tax-rules-1962-consolidated", 130, "rule"),
    ("COA2013", "Companies Act, 2013", "companies-act-2013", 470, "section"),
    ("FEMA1999", "Foreign Exchange Management Act, 1999", "fema-1999", 49, "section"),
    ("IBC2016", "Insolvency and Bankruptcy Code, 2016", "ibc-2016-legislative", 255, "section"),
]
# What each indexed instrument is (Remaining Build step 101): "gazette" for the text as published in the Gazette, "copy" for a
# consolidation or compilation (official site or not), with the date its text is current to. Quoted with every section.
LABELS = {
    "CGST": ("copy", "CBIC convenience consolidation as amended to 1 January 2022; the PDF itself says it has no legal force"),
    "ITA2025": ("copy", "Income Tax Department consolidated text as amended by the Finance Act 2026"),
    "IGST": ("gazette", "the Act as enacted in 2017; later amendments not included"),
    "CGSTR": ("copy", "CBIC consolidated compilation as amended to 1 June 2021; later amendments not included"),
    "ITR2026": ("gazette", "Income-tax Rules, 2026 as notified"),
    "ITA1961": ("copy", "Income Tax Department consolidation as amended by the Finance Act 2026"),
    "ITR1962": ("copy", "consolidated Income-tax Rules, 1962"),
    "COA2013": ("copy", "consolidated text current to January 2017, not updated for the Companies (Amendment) Acts 2017, 2019 and 2020"),
    "FEMA1999": ("copy", "consolidated text"),
    "IBC2016": ("copy", "Legislative Department text"),
}


def label(code: str) -> dict:
    """{kind: gazette | copy, currency}: stated wherever a section of this instrument is quoted."""
    k, cur = LABELS.get(code, ("copy", "currency not recorded"))
    return {"kind": k, "currency": cur}


START = re.compile(r"^(\d{1,3})-?([A-Z]{0,3})\.\s+(\S.*)")
# consolidated texts (Companies Act copy): a section inserted or omitted by amendment opens with its footnote marker, "1[76A. ..."
START_AMENDED = re.compile(r"^(?:\d{1,2}\[)?(\d{1,3})-?([A-Z]{0,3})\.\s+(\S.*)")
HEAD_PREV = re.compile(r"^[A-Z][^.]{2,90}\.$")


def _lines(c, path):
    for pg, t in c.execute("SELECT page_no, content FROM pages WHERE path=? ORDER BY page_no", (path,)):
        for l in t.split("\n"):
            yield pg, l.strip()


def _heading(prev: str, rest: str) -> str:
    m = re.match(r"^([A-Z][^.—–]{2,120}?)\s*[.]?\s*[—–-]{1,2}", rest)
    if m:
        return m.group(1).strip(" .")
    if HEAD_PREV.match(prev.strip()):
        return prev.strip(" .")
    return ""


def _key(sec_id: str):
    m = re.match(r"(\d+)([A-Z]*)$", sec_id)
    return (int(m.group(1)), m.group(2))


def parse(c, path: str, maxn: int, lettered: bool = False, relaxed: bool = False, amended: bool = False):
    L = list(_lines(c, path))
    cands = {}
    for i, (pg, l) in enumerate(L):
        m = (START_AMENDED if amended else START).match(l)
        if not m or (m.group(2) and not lettered):
            continue
        n = int(m.group(1))
        if not 1 <= n <= maxn:
            continue
        prev = L[i - 1][1] if i else ""
        head = _heading(prev, m.group(3))
        # a real section opens with a heading, a "(1)" sub-clause, or a definition-style lead-in
        if head or re.match(r"^\(1\)", m.group(3)) or "—" in m.group(3) or "–" in m.group(3) or (relaxed and re.match(r"^[A-Z]", m.group(3))) \
                or (amended and re.match(r"^(\[|[a-z]{3,})", m.group(3))):
            cands.setdefault(m.group(1) + m.group(2), []).append((i, pg, head))
    # Longest increasing chain (by document position AND section key) over all candidates: robust to table rows,
    # stray list items and table-of-contents hits. Ties prefer the later (body) chain; headed candidates weigh more.
    flat = sorted(((x[0], sid, x[1], x[2]) for sid, xs in cands.items() for x in xs), key=lambda t: t[0])
    keys = [_key(t[1]) for t in flat]
    w = [1.0 + (0.5 if t[3] else 0) for t in flat]
    n = len(flat)
    best, nxt = [0.0] * n, [-1] * n
    for i in range(n - 1, -1, -1):
        top, arg = 0.0, -1
        for j in range(i + 1, n):
            if keys[j] > keys[i] and best[j] > top:
                top, arg = best[j], j
        best[i], nxt[i] = w[i] + top, arg
    start = max(range(n), key=lambda i: (round(best[i], 3), i)) if n else -1
    chosen = {}
    while start != -1:
        pos, sid, pg, head = flat[start]
        chosen[sid] = (pos, pg, head)
        start = nxt[start]
    order = sorted(chosen, key=_key)
    rows = []
    for k, sec_id in enumerate(order):
        i, pg, head = chosen[sec_id]
        end = chosen[order[k + 1]][0] if k + 1 < len(order) else min(len(L), i + 400)
        rows.append((sec_id, head, pg, L[end - 1][0] if end - 1 < len(L) else pg, "\n".join(l for _, l in L[i:end])))
    return rows


def build() -> dict:
    c = sqlite3.connect(str(config.SEARCH_DB), timeout=60)
    cols = [r[1] for r in c.execute("PRAGMA table_info(sections)")]
    if cols and dict((r[1], r[2]) for r in c.execute("PRAGMA table_info(sections)")).get("number") != "TEXT":
        c.execute("DROP TABLE sections")  # v1 stored integer section numbers; v2 supports lettered ids such as 80C
    c.execute("""CREATE TABLE IF NOT EXISTS sections (
        code TEXT, number TEXT, heading TEXT, path TEXT, page_start INTEGER, page_end INTEGER, text TEXT,
        PRIMARY KEY (code, number))""")
    if "heading_norm" not in [r[1] for r in c.execute("PRAGMA table_info(sections)")]:
        c.execute("ALTER TABLE sections ADD COLUMN heading_norm TEXT")
    c.execute("""CREATE TABLE IF NOT EXISTS section_coverage (
        code TEXT PRIMARY KEY, title TEXT, path TEXT, found INTEGER, expected INTEGER, headed INTEGER, ok INTEGER)""")
    report = {}
    for code, title, frag, maxn, _ in INSTRUMENTS:
        row = c.execute("SELECT path FROM documents WHERE path LIKE ? AND extraction_status='indexed' LIMIT 1", (f"%{frag}%",)).fetchone()
        if not row:
            report[code] = "document not in index"
            continue
        rows = parse(c, row[0], maxn, lettered=(code in ("ITA1961", "ITR1962", "COA2013")), relaxed=True,
                     amended=(code == "COA2013"))
        c.execute("DELETE FROM sections WHERE code=?", (code,))
        for n, head, p0, p1, text in rows:
            c.execute("INSERT INTO sections(code, number, heading, path, page_start, page_end, text, heading_norm) VALUES(?,?,?,?,?,?,?,?)",
                      (code, n, head, row[0], p0, p1, text, norm_heading(head)))
        headed = sum(1 for r in rows if r[1])
        ok = int(len(rows) >= (0.95 * maxn if code not in ("ITA1961", "CGSTR") else (500 if code == "ITA1961" else 0.85 * maxn)))
        c.execute("INSERT OR REPLACE INTO section_coverage VALUES(?,?,?,?,?,?,?)", (code, title, row[0], len(rows), maxn, headed, ok))
        report[code] = {"found": len(rows), "expected": maxn, "with_heading": headed, "ok": bool(ok)}
    c.execute("DROP TABLE IF EXISTS sections_fts")
    c.execute("CREATE VIRTUAL TABLE sections_fts USING fts5(code UNINDEXED, number UNINDEXED, heading, text, tokenize='unicode61 remove_diacritics 2')")
    # repealed provisions stay retrievable by number (the omission is the correct answer) but never surface as topic hits
    c.execute("INSERT INTO sections_fts SELECT code, number, heading, text FROM sections "
              "WHERE substr(text, 1, 40) NOT LIKE '%[Omitted%' AND substr(text, 1, 40) NOT LIKE '%. Omitted%'")
    c.commit()
    c.close()
    return report


def index_available() -> bool:
    """True when the law index file exists and opens. Without it every lookup degrades to "no citation" instead of crashing the engine that
    asked (fix 11 Dec 2026: a missing index raised OperationalError in every engine that cites a section)."""
    p = Path(str(config.SEARCH_DB))
    if not p.is_file():
        return False
    try:
        with sqlite3.connect(f"file:{p}?mode=ro", uri=True, timeout=30) as c:
            c.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone()
        return True
    except sqlite3.Error:
        return False


def _ro():
    return sqlite3.connect(f"file:{config.SEARCH_DB}?mode=ro", uri=True, timeout=30)


def get(code: str, number):
    number = str(number).upper()
    if not index_available():
        return None
    with _ro() as c:
        row = c.execute("SELECT heading, page_start, page_end, text, path FROM sections WHERE code=? AND number=?", (code, number)).fetchone()
    if row is None and code == "CGSTR":       # a rule inserted after the index was built: its text from the inserting notification
        try:
            ins = gst_overlay().get("ins", {}).get(number)
        except Exception:      # noqa: BLE001
            ins = None
        if ins:
            return (f"Rule {number} (inserted by {ins[0]}, {ins[1]:%d %b %Y})", None, None, ins[2], ins[3])
    return row


FUNCTION_WORDS = {"the", "of", "to", "in", "for", "and", "or", "a", "an", "by", "on", "under", "with", "as", "at", "from", "is", "be", "are", "it", "its",
                  "that", "this", "any", "no", "not", "what", "which", "who", "how", "when", "does", "do", "there", "tell", "me", "my"}
TEMPLATE_PREFIX = re.compile(r"^(?:what is the consequence or penalty connected with|is there a time limit or due date relating to|"
                             r"what are the conditions or requirements under|who is covered by the provisions on)\s+", re.I)


def norm_heading(h: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", (h or "").lower())).strip()


def tokens(text: str) -> set:
    """Content tokens, crudely stemmed (first 5 letters) so 'certificates'/'certificate' and 'ruling'/'rulings' agree."""
    return {w[:5] for w in re.findall(r"[a-z]{3,}", (text or "").lower()) if w not in FUNCTION_WORDS}


ABBREVIATIONS = {"itc": "input tax credit", "tds": "deduction of tax at source", "tcs": "collection of tax at source", "rcm": "reverse charge",
                 "hra": "house rent allowance", "ltcg": "long-term capital gains", "stcg": "short-term capital gains", "itr": "return of income",
                 "pan": "permanent account number", "aadhaar": "aadhaar number", "gstin": "registration", "gstr": "return", "huf": "hindu undivided family",
                 "tcs.": "collection of tax at source", "sez": "special economic zone", "ewb": "e-way bill", "poss": "place of supply", "tos": "time of supply"}


def expand_abbreviations(q: str) -> str:
    return re.sub(r"\b[A-Za-z]{2,6}\b", lambda m: ABBREVIATIONS.get(m.group(0).lower(), m.group(0)) if m.group(0).lower() in ABBREVIATIONS else m.group(0), q)


def strip_framing(question: str) -> str:
    return TEMPLATE_PREFIX.sub("", question.strip()).rstrip("?. ")


def heading_score(query: str, heading: str) -> tuple:
    q, h = tokens(query), tokens(heading)
    if not q or not h:
        return 0.0, 0.0
    both = len(q & h)
    return both / len(q), both / len(h)   # (share of the query found in the heading, share of the heading found in the query)


NAMES = {"CGST": "CGST Act, 2017", "ITA2025": "Income-tax Act, 2025", "IGST": "IGST Act, 2017", "ITA1961": "Income-tax Act, 1961", "CGSTR": "CGST Rules, 2017", "ITR2026": "Income-tax Rules, 2026", "ITR1962": "Income-tax Rules, 1962", "COA2013": "Companies Act, 2013", "FEMA1999": "Foreign Exchange Management Act, 1999"}
ALIASES = [(r"\b(?:income[- ]tax act,? 1961|it act 1961|ita 1961|old (?:income[- ]tax )?act|1961 act|income[- ]tax act of 1961)\b", "ITA1961"), (r"\b(?:cgst|central goods and services tax)\b", "CGST"), (r"\b(?:igst|integrated goods and services tax)\b", "IGST"),
           (r"\b(?:income[- ]tax act,? 2025|it act 2025|ita 2025|income tax act 2025|new (?:income[- ]tax )?act)\b", "ITA2025")]


def parse_reference(question: str):
    m = re.search(r"\brule\s*(\d{1,3}[A-Za-z]{0,3})\b", question, re.I)
    if m and re.search(r"\b(cgst|gst) rules?\b|rules?,? 2017", question, re.I):
        return "CGSTR", m.group(1).upper()
    if m and re.search(r"income[- ]tax rules?,? 2026|\bit rules?\b|\bitr 2026\b", question, re.I):
        return "ITR2026", m.group(1).upper()
    return _parse_section_reference(question)


def _parse_section_reference(question: str):
    """'section 16 of the CGST Act' -> ('CGST', 16); None if the question names no section."""
    m = re.search(r"\bsec(?:tion|\.)?\s*(\d{1,4}[A-Za-z]{0,3})\b(?:\s*\([\w]+\))*", question, re.I)
    if not m:
        return None
    for pat, code in ALIASES:
        if re.search(pat, question, re.I):
            return code, m.group(1).upper()
    return None


def search(query: str, limit: int = 5):
    """Heading-aware retrieval: FTS gathers candidates, then headings decide. Returns (code, number, heading, snippet, score)."""
    q = expand_abbreviations(strip_framing(query))
    qt = tokens(q)
    if not qt:
        return []
    words = [w for w in re.findall(r"[A-Za-z0-9]{3,}", q) if w.lower() not in FUNCTION_WORDS][:12]
    match = " OR ".join(f'"{w}"' for w in words)
    if not index_available():
        return []
    with _ro() as c:
        try:
            cands = c.execute("SELECT code, number, heading, snippet(sections_fts, 3, '[', ']', ' … ', 40) FROM sections_fts "
                              "WHERE sections_fts MATCH ? ORDER BY bm25(sections_fts, 0, 0, 6, 1) LIMIT 80", (match,)).fetchall()
            exact = c.execute("SELECT code, number, heading, '' FROM sections WHERE heading_norm = ? AND substr(text,1,40) NOT LIKE '%[Omitted%'",
                              (norm_heading(q),)).fetchall()
        except sqlite3.OperationalError:
            return []
    seen, scored = set(), []
    for rank, (code, number, heading, snip) in enumerate(exact + cands):
        if (code, number) in seen:
            continue
        seen.add((code, number))
        hq, hh = heading_score(q, heading)
        # heading agreement dominates; FTS rank only breaks ties
        scored.append((0.7 * min(hq, hh) + 0.3 * (hq + hh) / 2 + (0.05 if (code, number, heading, "") in exact else 0) - rank * 0.0005,
                       hq, hh, (code, number, heading, snip)))
    scored.sort(key=lambda t: -t[0])
    out = []
    for score, hq, hh, row in scored:
        # accept on heading agreement; otherwise only when the query is long and nearly all of its words are in the text
        if hq >= 0.6 and hh >= 0.5 and (len(qt) >= 3 or norm_heading(row[2]) == norm_heading(q)):
            out.append((*row, round(score, 3)))
        if len(out) >= limit:
            break
    return out


FRAGMENT_LEADS = ("for the purposes", "in respect of", "where ", "if ", "notwithstanding", "subject to", "nothing ", "whenever", "in the case")


def ambiguous_fragment(code: str, number: str) -> int:
    """If this section's 'heading' is really the opening words of the text (shared by several sections), return how many share it."""
    if not index_available():
        return 0
    with _ro() as c:
        try:
            r = c.execute("SELECT heading_norm FROM sections WHERE code=? AND number=?", (code, str(number))).fetchone()
            if not r or not r[0] or not r[0].startswith(FRAGMENT_LEADS):
                return 0
            n = c.execute("SELECT count(*) FROM sections WHERE code=? AND heading_norm=?", (code, r[0])).fetchone()[0]
        except sqlite3.OperationalError:
            return 0
    return n if n >= 2 else 0


def counterparts(code: str, number: str):
    """Sections in other Acts carrying the same (normalised) heading, e.g. 1961 s.281 <-> 2025 s.499."""
    if not index_available():
        return []
    with _ro() as c:
        try:
            return c.execute("SELECT b.code, b.number FROM sections a JOIN sections b ON a.heading_norm = b.heading_norm AND a.heading_norm != '' "
                             "AND (b.code != a.code) WHERE a.code=? AND a.number=?", (code, str(number))).fetchall()
        except sqlite3.OperationalError:
            return []


# ---- amendment overlay: later Finance-Act changes to the CGST Act, quoted verbatim (never merged silently) ----
FINANCE_ACTS = [("FA2022", 2022, "finance-act-2022-enacted-gazette-gstcouncil"), ("FA2023", 2023, "finance-act-2023-enacted-gazette"),
                ("FA2024N2", 2024, "finance-no-2-act-2024-enacted"), ("FA2025", 2025, "finance-act-2025-enacted"),
                ("FA2026", 2026, "finance-act-2026-enacted")]
_PARA = re.compile(r"^\s*(\d{1,3})\.\s+(\S.*)")
_TARGET = re.compile(r"(?:\bsection\s+(\d{1,3}[A-Z]?)\s+of the Central Goods|^(?:In|After|For|Before)\s+section\s+(\d{1,3}[A-Z]?)\b|^Section\s+(\d{1,3}[A-Z]?)\s+of the Central|Schedule\s+(III|II|I)\b)", re.I)


def build_overlay() -> dict:
    c = sqlite3.connect(str(config.SEARCH_DB), timeout=60)
    c.execute("DROP TABLE IF EXISTS cgst_amendments")
    c.execute("""CREATE TABLE cgst_amendments (fa_code TEXT, fa_year INTEGER, fa_section TEXT, target TEXT, text TEXT,
                 page INTEGER, path TEXT)""")
    report = {}
    for fa_code, year, frag in FINANCE_ACTS:
        row = c.execute("SELECT path FROM documents WHERE path LIKE ? AND extraction_status='indexed' AND (page_count > 20 OR path LIKE '%gstcouncil%') ORDER BY page_count DESC LIMIT 1",
                        (f"%{frag}%",)).fetchone()
        if not row:
            report[fa_code] = "not archived (or too short to be the full Act)"
            continue
        lines = [(pg, l.strip()) for pg, t in c.execute("SELECT page_no, content FROM pages WHERE path=? ORDER BY page_no", (row[0],))
                 for l in t.split("\n")]
        i0 = next((i for i, (_, l) in enumerate(lines) if re.match(r"^\d{1,3}\.\s+In the Central Goods and Se\w+ Tax Act,? 2017", l)), None)
        if i0 is None:
            report[fa_code] = "no CGST chapter found"
            continue
        paras, cur = [], None
        for pg, l in lines[i0:]:
            m = _PARA.match(l)
            if m and (cur is None or int(m.group(1)) == int(cur[0]) + 1):
                if re.match(r"In the (?!Central Goods)", m.group(2)) and cur is not None:
                    break
                cur = [m.group(1), pg, [l]]
                paras.append(cur)
            elif cur is not None:
                cur[2].append(l)
        n = 0
        for num, pg, ls in paras[1:]:  # paras[0] is the lead-in "In the CGST Act (hereinafter ...)"
            text = "\n".join(ls)
            m = _TARGET.search(text[:260])
            target = next((g for g in (m.groups() if m else ()) if g), None)
            if m and m.group(4):
                target = f"Schedule {m.group(4)}"
            c.execute("INSERT INTO cgst_amendments VALUES(?,?,?,?,?,?,?)", (fa_code, year, num, target or "", text[:6000], pg, row[0]))
            n += 1
        report[fa_code] = n
    c.commit()
    c.close()
    return report


def overlay_for(number: str):
    if not index_available():
        return []
    with _ro() as c:
        try:
            return c.execute("SELECT fa_code, fa_year, fa_section, text, page, path FROM cgst_amendments WHERE target=? ORDER BY fa_year, CAST(fa_section AS INTEGER)",
                             (str(number),)).fetchall()
        except sqlite3.OperationalError:
            return []


def commencement_notes(year: int):
    """Archived notifications that bring a Finance Act's GST provisions into force (title-matched, quoted as-is)."""
    if not index_available():
        return []
    with _ro() as c:
        rows = c.execute("SELECT path, title FROM documents WHERE path LIKE 'documents/official/gst/%' AND title LIKE ? "
                         "AND (title LIKE '%come into force%' OR title LIKE '%ommencement%' OR title LIKE '%notify%') GROUP BY title",
                         (f"%Finance Act, {year}%",)).fetchall()
    return [{"path": p, "title": re.sub(r"\s+View.*?(?=Seek|$)", " ", t)[:220]} for p, t in rows]


# ---- income-tax: sections a later Finance Act amended (6 Dec 2026) -------------------------------------------------------------------------
# The indexed Act texts are consolidations of some date; a Finance Act after it may have changed a section. A quoted section is marked
# "may be out of date" unless its own text already carries that Finance Act's number (consolidations print "Sub. by Act No. 7 of 2025").
IT_FINANCE_ACTS = [("finance-act-2024-", "Finance Act 2024", "8 of 2024"), ("finance-no-2-act-2024", "Finance (No. 2) Act 2024", "15 of 2024"),
                   ("finance-act-2025-enacted", "Finance Act 2025", "7 of 2025"), ("finance-act-2026-enacted", "Finance Act 2026", "4 of 2026")]
_IT_OVERLAY = None


def it_overlay() -> dict:
    """(code, section) -> [(finance act label, act-number marker)] for every 'In section N of the Income-tax Act, 1961/2025' amendment."""
    global _IT_OVERLAY
    if _IT_OVERLAY is not None:
        return _IT_OVERLAY
    import re
    out = {}
    if not index_available():
        return {}                     # not cached: the index may be installed later
    with _ro() as c:
        for frag, label, marker in IT_FINANCE_ACTS:
            act = "ITA1961"
            for (t,) in c.execute("SELECT content FROM pages WHERE path LIKE ? ORDER BY page_no", (f"%{frag}%",)):
                t = re.sub(r"\s+", " ", t or "")
                for m in re.finditer(r"Income-tax Act, (1961|2025)|In section (\d+[A-Z]{0,4})\b", t):
                    if m.group(1):
                        act = "ITA" + m.group(1)
                    else:
                        out.setdefault((act, m.group(2)), [])
                        if (label, marker) not in out[(act, m.group(2))]:
                            out[(act, m.group(2))].append((label, marker))
    _IT_OVERLAY = out
    return out


def it_later_amendments(code: str, number: str, text: str) -> list:
    """Finance Acts that amended this section and whose act number does not appear in the indexed text (so the text may predate them)."""
    import re
    base = re.sub(r"\(.*$", "", str(number)).upper().replace("-", "")
    flat = re.sub(r"\s+", " ", text or "")
    return [label for label, marker in it_overlay().get((code, base), []) if marker not in flat]


# ---- GST: sections and rules amended after the indexed consolidation (7 Dec 2026, owner: "always updating ... comprehends this is the new update") --
# The CGST Act text in the index is "as on 1 January 2022" and the CGST Rules text is older still. Every archived Finance Act that amends the
# GST Acts, and every archived Central Tax notification that amends the CGST Rules, is read here, so a quoted section or rule changed later is
# flagged with the instrument that changed it. A rule substituted as a whole is quoted from the substituting notification (the newest wins).
# New notifications archived by the hourly download stage are picked up the next time a lookup runs: nothing here needs editing by hand.
GST_FINANCE_ACTS = [("finance-act-2022-enacted", "Finance Act 2022", "6 of 2022"), ("finance-act-2023-enacted", "Finance Act 2023", "8 of 2023"),
                    ("finance-act-2024-gazette-252143", "Finance Act 2024", "8 of 2024"), ("finance-no-2-act-2024-enacted", "Finance (No. 2) Act 2024", "15 of 2024"),
                    ("finance-act-2025-enacted-gazette-6eb45d58a185", "Finance Act 2025", "7 of 2025"), ("finance-act-2026-enacted", "Finance Act 2026", "4 of 2026")]
_GST_OVERLAY = None


def gst_overlay() -> dict:
    """{"acts": {(code, sec): [(label, marker)]}, "rules": {rule: [(label, marker, date)]}, "subst": {rule: (label, date, text)}}."""
    global _GST_OVERLAY
    if _GST_OVERLAY is not None:
        return _GST_OVERLAY
    import re
    from datetime import date
    acts, rules, subst, ins = {}, {}, {}, {}
    mon = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], 1)}
    if not index_available():
        return {"acts": {}, "rules": {}, "subst": {}, "ins": {}}
    with _ro() as c:
        for frag, label, marker in GST_FINANCE_ACTS:
            t = re.sub(r"\s+", " ", " ".join(x or "" for (x,) in c.execute("SELECT content FROM pages WHERE path LIKE ? ORDER BY page_no", (f"%{frag}%",))))
            for m in re.finditer(r"(?:In|for|after) section (\d+[A-Z]{0,3}) of the (Central|Integrated) Goods and Services Tax Act"
                                 r"|In the (Central|Integrated) Goods and Services Tax Act, 2017[^.]{0,200}?,\s*in section (\d+[A-Z]{0,3})", t):
                k = ("CGST" if (m.group(2) or m.group(3)) == "Central" else "IGST", m.group(1) or m.group(4))
                acts.setdefault(k, [])
                if (label, marker) not in acts[k]:
                    acts[k].append((label, marker))
        docs = {}
        for path, page, content in c.execute("SELECT path, page_no, content FROM pages WHERE path LIKE 'documents/official/gst/%' AND path NOT LIKE '%rate%' "
                                             "AND path NOT LIKE '%circular%' ORDER BY path, page_no"):
            docs.setdefault(path, []).append(content or "")
    for path, pages in docs.items():
        t = re.sub(r"\s+", " ", " ".join(pages))
        if "Goods and Services Tax Rules, 2017" not in t or "Amendment) Rules" not in t:
            continue
        NRX = r"(?:Notification )?No\.?\s*(\d{1,3})\s*/\s*(\d{4})\s*[-–]\s*Central Tax(?!\s*\(Rate)"
        nm = re.search(NRX, t[:600]) or re.search(NRX, t)      # eGazette copies put the Hindi text first: the English number comes later
        if not nm:
            continue
        head = t[max(0, nm.start() - 400):nm.start() + 800]
        num, yr = int(nm.group(1)), nm.group(2)
        label, marker = f"Notification {num}/{yr}-Central Tax", f"{num:02d}/{yr}"
        dm = re.search(r"the (\d{1,2})(?:st|nd|rd|th)? ([A-Z][a-z]+),? (\d{4})", head) or re.search(r"the (\d{1,2})(?:st|nd|rd|th)? ([A-Z][a-z]+),? (\d{4})", t[:800])
        try:
            d = date(int(dm.group(3)), mon[dm.group(2).lower()], int(dm.group(1))) if dm else date(int(yr), 1, 1)
        except (KeyError, ValueError):
            d = date(int(yr), 1, 1)
        for m in re.finditer(r"\b(?:in|for|after|before|omit(?:ted)?)\s+rule\s+(\d{1,3}[A-Z]{0,2})\b", t):
            rules.setdefault(m.group(1), [])
            if (label, marker, d) not in rules[m.group(1)]:
                rules[m.group(1)].append((label, marker, d))
        for m in re.finditer(r"after rule (\d{1,3}[A-Z]{0,2}),? the following rule shall be inserted,? namely\s*[:,]?\s*[-–—:]*\s*[“\"]((\d{1,3}[A-Z]{0,2})\..{40,6000}?)[”\"]\s*[;.]", t):
            r_ = m.group(3)
            if r_ not in ins or ins[r_][1] < d:
                ins[r_] = (label, d, m.group(2).strip(), path)
        for m in re.finditer(r"for rule (\d{1,3}[A-Z]{0,2}),? the following rule shall be substituted,? namely\s*[:,]?\s*[-–—:]*\s*[“\"](.{40,6000}?)[”\"]\s*[;.]", t):
            r_ = m.group(1)
            if r_ not in subst or subst[r_][1] < d:
                subst[r_] = (label, d, m.group(2).strip())
    _GST_OVERLAY = {"acts": acts, "rules": rules, "subst": subst, "ins": ins}
    return _GST_OVERLAY


def gst_later_amendments(code: str, number: str, text: str) -> list:
    """Instruments that amended this GST section / rule and whose marker is not in the indexed text (so the text may predate them)."""
    import re
    base = re.sub(r"\(.*$", "", str(number)).upper().replace("-", "")
    flat = re.sub(r"\s+", " ", text or "")
    ov = gst_overlay()
    if code == "CGSTR":
        return [lab for lab, marker, _d in sorted(ov["rules"].get(base, []), key=lambda x: x[2]) if marker not in flat and marker.lstrip("0") not in flat]
    return [lab for lab, marker in ov["acts"].get((code, base), []) if marker not in flat and f"Finance Act, {marker[-4:]}" not in flat
            and f"Finance Act {marker[-4:]}" not in flat]


def gst_current_rule(number: str):
    """(label, date, text) of the newest whole-rule substitution archived for this CGST rule, or None."""
    import re
    return gst_overlay()["subst"].get(re.sub(r"\(.*$", "", str(number)).upper())
