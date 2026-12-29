# Generated from the Exhibit code repo by scripts/sync_lawkit.py (neurotrom/agent/ocr.py); edit it there, not here.
"""Read any document the way a person would: digital PDFs by text layer, scanned PDFs and photos by on-device OCR (Apple Vision).

Physical copies that were scanned are the norm in practice, so every page is judged on its own: a page whose text layer is empty or
garbled is rendered at high resolution and recognised; table rows are rebuilt from word positions so columns survive. Each page returns
a confidence, and low-confidence pages are flagged for a human rather than trusted silently."""
from __future__ import annotations

import io
import re
from pathlib import Path

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".heic", ".webp"}
MIN_TEXT = 60          # characters of real text before we trust a page's text layer
LOW_CONF = 0.62


def _garbled(text: str) -> bool:
    """Text layers from some scanners/print-to-PDF are mostly glyph codes or symbols."""
    if len(text) < MIN_TEXT:
        return True
    letters = sum(c.isalnum() or c.isspace() for c in text)
    if letters / max(1, len(text)) < 0.7 or bool(re.search(r"(?:/c\d{1,3}){6,}", text)):
        return True
    return _unreadable_words(text)


COMMON = set("the of and to in for on or by is as at an be with from this that which under section income tax act total amount paid name address employer employee certificate "
             "salary deducted deposited details period assessment year gross deduction chapter rules form part date number permanent account pan tan any other rs quarter receipt "
             "statement limited private india new delhi mumbai bank signed place designation full whether opting out taxation provisions contained value perquisites".split())


_DICT = None


def _dictionary() -> set:
    global _DICT
    if _DICT is None:
        try:
            with open("/usr/share/dict/words", errors="ignore") as fh:
                _DICT = {w.strip().lower() for w in fh}
            _DICT |= {"tds", "pan", "tan", "challan", "gstin", "igst", "cgst", "sgst", "itc", "traces", "rupees"}
        except OSError:
            _DICT = set()
    return _DICT


def _unreadable_words(text: str) -> bool:
    """A text layer can look clean (letters and spaces) yet be noise left by an earlier poor scan ('Gros .\\ Salary', 'lnc.o,n•'). Real pages are mostly ordinary
    words; a layer where fewer than ~62% of the longer words are dictionary words is re-read by OCR from the page image."""
    words = [w.lower() for w in re.findall(r"[A-Za-z]{4,}", text)]
    if len(words) < 40:
        return False
    d = _dictionary()
    if d:
        return sum(w in d or w.rstrip("s") in d for w in words) / len(words) < 0.62
    return sum(w in COMMON for w in words) / len(words) < 0.08


def _rows_from_boxes(items: list, slope: float = 0.0, aspect: float = 1.0) -> str:
    """items: (text, conf, (x, y, w, h)) with y measured from the bottom (Vision). Rebuild lines, then separate columns with ' | '.
    slope: the page's tilt (tan of the skew angle, see skew_angle) — each box's height on the page is corrected by it before rows are
    grouped, so the cells of one row of a tilted photo stay on one line (Round 5: a 2° tilt read a 26AS table column by column).
    aspect: page width / height, because the boxes are in page fractions."""
    if not items:
        return ""
    yfix = lambda it: it[2][1] + it[2][3] / 2 + slope * aspect * (it[2][0] + it[2][2] / 2)     # noqa: E731
    items = sorted(items, key=lambda t: -yfix(t))
    lines, cur, cur_y = [], [], None
    for it in items:
        yc, h = yfix(it), it[2][3]
        if cur_y is None or abs(yc - cur_y) <= max(0.012, h * 0.6):
            cur.append(it)
            cur_y = yc if cur_y is None else (cur_y + yc) / 2
        else:
            lines.append(cur)
            cur, cur_y = [it], yc
    if cur:
        lines.append(cur)
    out = []
    for ln in lines:
        ln.sort(key=lambda t: t[2][0])
        parts, prev_end = [], None
        for t in ln:
            x, w = t[2][0], t[2][2]
            gap = (x - prev_end) if prev_end is not None else 0
            parts.append((" | " if gap > 0.035 else " ") + t[0] if parts else t[0])
            prev_end = x + w
        out.append("".join(parts))
    return "\n".join(out)


def _vision(img, min_height: float, correction: bool) -> list:
    """Apple Vision text recognition, called directly so numbers are not 'corrected' into words and small print is not ignored.
    Returns [(text, confidence, (x, y, w, h))] in normalised page units, origin bottom-left."""
    import Vision
    from Foundation import NSData
    buf = io.BytesIO()
    img.save(buf, "PNG")
    raw = buf.getvalue()
    handler = Vision.VNImageRequestHandler.alloc().initWithData_options_(NSData.dataWithBytes_length_(raw, len(raw)), {})
    req = Vision.VNRecognizeTextRequest.alloc().init()
    req.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    req.setUsesLanguageCorrection_(correction)
    req.setMinimumTextHeight_(min_height)
    req.setRecognitionLanguages_(["en-US"])
    ok, err = handler.performRequests_error_([req], None)
    if not ok:
        raise RuntimeError(f"Vision failed: {err}")
    out = []
    for obs in req.results() or []:
        cand = obs.topCandidates_(1)
        if not cand:
            continue
        box = obs.boundingBox()
        a, b = obs.topLeft(), obs.topRight()                  # the direction the words run in: tells a page lying on its side or its head
        out.append((str(cand[0].string()), float(cand[0].confidence()), (box.origin.x, box.origin.y, box.size.width, box.size.height),
                    ((b.x - a.x) * img.width, (b.y - a.y) * img.height)))
    return out


def page_turn(res: list) -> int:
    """How far to turn the page (90, 180, 270 degrees anticlockwise) for its words to run left to right; 0 when they do. Decided by the
    longer pieces of text together, never by one (29 Dec 2026: a sideways Form 16 or an upside-down bank statement gave nothing or rows in
    the wrong order)."""
    votes: dict = {}
    for r in res:
        if len(r) > 3 and len(r[0].strip()) >= 4:
            x, y = r[3]
            way = (0 if x > 0 else 180) if abs(x) >= abs(y) else (270 if y > 0 else 90)
            votes[way] = votes.get(way, 0) + len(r[0])
    if not votes:
        return 0
    way = max(votes, key=votes.get)
    return way if votes[way] > 0.7 * sum(votes.values()) else 0


def _tessdata() -> Path:
    """The data folder's tessdata, chosen as neurotrom/sysdeps.app_data() does. Stdlib only: this file is also copied verbatim into the
    public law repo's lawkit/, which has no neurotrom package."""
    import os
    import sys
    if os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local") / "Exhibit"
    elif sys.platform == "darwin":
        o, n = Path.home() / "Library/Application Support/NeuroTrom", Path.home() / "Library/Application Support/Exhibit"
        base = o if (o.exists() and not n.exists()) else n
    else:
        base = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "Exhibit"
    return base / "tessdata"


TESSDATA = _tessdata()     # eng + mar + hin (tessdata_best) + osd; owner's no-limits instruction, 7 Dec 2026
INDIC = "mar+hin+eng"


def _tess_args() -> list:
    return ["--tessdata-dir", str(TESSDATA)] if (TESSDATA / "eng.traineddata").exists() else []


def _tess_env() -> dict:
    """Tesseract's explicit environment (final build, A1; the same list as sysdeps.child_env("tesseract"), kept here because this
    file is stdlib-only): the base names and its own two, never the parent's whole environment."""
    import os
    keep = ("PATH", "HOME", "TMPDIR", "TEMP", "TMP", "LANG", "LC_ALL", "LC_CTYPE", "SYSTEMROOT", "WINDIR", "SYSTEMDRIVE", "COMSPEC",
            "PATHEXT", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "TESSDATA_PREFIX", "OMP_THREAD_LIMIT")
    env = {k: v for k, v in os.environ.items() if k in keep}
    # one OpenMP thread unless the machine sets its own: Tesseract's threads busy-wait, so with anything else running a page took
    # 26-70 s instead of under 1 s (triage, 12 Dec 2026; Tesseract's own advice for running beside other work)
    env.setdefault("OMP_THREAD_LIMIT", "1")
    return env


@__import__("functools").lru_cache(maxsize=1)
def tesseract_langs() -> frozenset:
    import shutil
    import subprocess
    exe = shutil.which("tesseract")
    if not exe:
        return frozenset()
    out = subprocess.run([exe, *_tess_args(), "--list-langs"], env=_tess_env(), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60).stdout
    return frozenset(ln.strip() for ln in out.splitlines()[1:] if ln.strip())


def script_of(img) -> str:
    """'Devanagari', 'Latin', … or '' when it cannot tell."""
    m = re.search(r"Script:\s*(\w+)", _osd(img))
    return m.group(1) if m else ""


def _osd_turn(img) -> int:
    """page_turn where Tesseract is the engine; only a confident answer turns a page."""
    t = _osd(img)
    m, sure = re.search(r"Rotate:\s*(\d+)", t), re.search(r"Orientation confidence:\s*([\d.]+)", t)
    return (360 - int(m[1])) % 360 if m and sure and float(sure[1]) >= 2 else 0


def _osd(img) -> str:
    """Tesseract's own words on the page's orientation and script, or '' (needs osd.traineddata)."""
    import shutil
    import subprocess
    import tempfile
    exe = shutil.which("tesseract")
    if not exe or "osd" not in tesseract_langs():
        return ""
    with tempfile.TemporaryDirectory() as td:          # a closed file in a folder of its own: Windows cannot reopen an open temp file by name
        png = str(Path(td) / "page.png")
        img.save(png, "PNG")
        out = subprocess.run([exe, *_tess_args(), png, "-", "--psm", "0"], env=_tess_env(), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    return out.stdout + out.stderr


def _tesseract(img, langs: str = "eng") -> list:
    """Tesseract (any OS) in the same shape as _vision: [(text, confidence 0..1, (x, y, w, h))], normalised, origin bottom-left.
    Words are grouped into Tesseract's own lines so _rows_from_boxes can rebuild columns the same way."""
    import shutil
    import subprocess
    import tempfile
    exe = shutil.which("tesseract")
    if not exe:
        raise RuntimeError("no OCR engine: Apple Vision (macOS) or Tesseract is needed to read scans and photos")
    W, H = img.size
    with tempfile.TemporaryDirectory() as td:          # see script_of: Windows cannot reopen an open temp file by name
        png = str(Path(td) / "page.png")
        img.save(png, "PNG")
        tsv = subprocess.run([exe, *_tess_args(), png, "-", "--psm", "6", "-l", langs, "-c", "tessedit_create_tsv=1"], env=_tess_env(), capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600).stdout
    lines = {}
    for row in tsv.splitlines()[1:]:
        c = row.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        try:
            conf = float(c[10])
        except ValueError:
            continue
        if conf < 0:
            continue
        key = (c[2], c[3], c[4])                      # block, paragraph, line
        x, y, w, h = (int(c[6]), int(c[7]), int(c[8]), int(c[9]))
        lines.setdefault(key, []).append((c[11], conf / 100.0, x, y, w, h))
    out = []
    for words in lines.values():                       # one item per run of words without a column-sized gap
        words.sort(key=lambda t: t[2])
        run = [words[0]]
        for wd in words[1:]:
            if wd[2] - (run[-1][2] + run[-1][4]) > 0.03 * W:
                out.append(run)
                run = [wd]
            else:
                run.append(wd)
        out.append(run)
    res = []
    for run in out:
        x0, x1 = run[0][2], max(t[2] + t[4] for t in run)
        y0, y1 = min(t[3] for t in run), max(t[3] + t[5] for t in run)
        res.append((" ".join(t[0] for t in run), sum(t[1] for t in run) / len(run), (x0 / W, 1 - y1 / H, (x1 - x0) / W, (y1 - y0) / H)))
    return res


def engine() -> str:
    try:
        import Vision  # noqa: F401
        return "vision"
    except ImportError:
        import shutil
        return "tesseract" if shutil.which("tesseract") else ""


def start_problem(cfg: dict) -> str:
    """Why a firm install must not start: "" when it may (end-to-end gap, 11 Dec 2026). Windows refuses to install without Tesseract;
    a Mac firm install had no check at all and only failed when a scan or a photo came in. ocr_not_needed is set on the firm's own
    machine (the Windows installer's -NoTesseract), never by a pushed config, for a computer that will never read a scan or a photo."""
    from .. import config
    if not config.is_firm(cfg) or cfg.get("ocr_not_needed") is True or engine():
        return ""
    return ("No OCR engine is installed, so scans and phone photos could not be read. On a Mac, install Apple Vision for Python "
            "(the pyobjc-framework-Vision package, which the installer adds); on Windows or Linux, install Tesseract. Then start again. "
            'If this computer will never read a scan or a photo, set "ocr_not_needed": true in its settings file.')


def ocr_image(img, min_height: float = 0.004, correction: bool = False) -> tuple:
    """(text, mean_confidence) for a PIL image. Language correction is OFF by default: tax documents are numbers and identifiers, not prose.
    Apple Vision on a Mac; Tesseract elsewhere (same output shape, same confidence flags)."""
    res = _vision(img, min_height, correction) if engine() == "vision" else _tesseract(img)
    turn = page_turn(res) if engine() == "vision" else _osd_turn(img) if not res or sum(r[1] for r in res) / len(res) < 0.8 else 0
    if turn:
        img = img.rotate(turn, expand=True)
        res = _vision(img, min_height, correction) if engine() == "vision" else _tesseract(img)
    import math
    try:
        ang = skew_angle(img)
    except Exception:      # noqa: BLE001
        ang = 0.0
    slope = math.tan(math.radians(ang)) if abs(ang) >= 0.3 else 0.0
    text, conf = (_rows_from_boxes(res, slope, img.width / max(1, img.height)), round(sum(r[1] for r in res) / len(res), 3)) if res else ("", 0.0)
    # Indian-language pages (a Marathi sale deed, a Hindi notice): Apple Vision has no Devanagari, so such a page is re-read with
    # Tesseract's Marathi + Hindi + English models whenever the script detector says Devanagari or Vision's own reading is weak.
    if {"mar", "hin"} <= tesseract_langs() and (conf < LOW_CONF or len(text.strip()) < MIN_TEXT or _unreadable_words(text) or script_of(img) == "Devanagari"):
        alt = _tesseract(img, INDIC)
        if alt:
            t2, c2 = _rows_from_boxes(alt), round(sum(r[1] for r in alt) / len(alt), 3)
            if re.search(r"[\u0900-\u097F]", t2) and (c2 >= conf or len(re.findall(r"[\u0900-\u097F]", t2)) > len(t2) * 0.2):
                return t2, c2
    return text, conf


def skew_angle(g) -> float:
    """The page's tilt in degrees, from its own text lines: the rotation (within ±8°) that makes the rows of dark pixels sharpest
    (largest variance of the row sums). 0.0 for a straight page. A phone photo of a table is usually a few degrees off, and a tilt of even
    2° makes a long table row drift by more than a line height, so rows were read as columns (Round 5, 26AS photo, 9 Dec 2026)."""
    from PIL import Image
    small = g.convert("L")
    small = small.resize((800, max(1, int(small.height * 800 / small.width)))) if small.width > 800 else small
    px = list(small.getdata())
    cut = sum(px) / len(px) * 0.8
    ink = small.point(lambda v: 255 if v < cut else 0)

    def sharp(a):
        r = ink.rotate(a, resample=Image.BILINEAR, fillcolor=0)
        w, h = r.size
        data = r.tobytes()
        sums = [sum(data[y * w:(y + 1) * w]) for y in range(h)]
        m = sum(sums) / h
        return sum((s - m) ** 2 for s in sums) / h
    best, best_s = 0.0, sharp(0.0)
    for step, span in ((1.0, 8.0), (0.2, 1.0)):            # coarse then fine
        centre = best
        a = centre - span
        while a <= centre + span + 1e-9:
            s = sharp(a)
            if s > best_s * 1.0001:
                best, best_s = a, s
            a += step
    return round(best, 2)


def _prep(img):
    """Cheap clean-up that helps photographed/scanned pages: greyscale, autocontrast, straighten a tilted page, mild upscale of small images."""
    from PIL import ImageOps
    g = ImageOps.autocontrast(img.convert("L"), cutoff=0)   # cutoff>0 erases text on sparse pages (text < 1% of pixels)
    if max(g.size) < 1600:
        g = g.resize((g.width * 2, g.height * 2))
    return g


def read_pdf(path: Path, force_ocr: bool = False, dpi: int = 300) -> list:
    """[{page, text, method: 'text'|'ocr', confidence}] for every page."""
    from pypdf import PdfReader
    out = []
    try:
        reader = PdfReader(str(path), strict=False)
        layer = [(p.extract_text() or "") for p in reader.pages]
    except Exception:
        layer = []
    pdf = None
    n = len(layer)
    if not layer or force_ocr or any(_garbled(t) for t in layer):
        import pypdfium2 as pdfium
        pdf = pdfium.PdfDocument(str(path))
        n = len(pdf)
    for i in range(n):
        txt = layer[i] if i < len(layer) else ""
        if pdf is None or (not force_ocr and not _garbled(txt)):
            out.append({"page": i + 1, "text": txt, "method": "text", "confidence": 1.0})
            continue
        img = pdf[i].render(scale=dpi / 72).to_pil()
        text, conf = ocr_image(_prep(img))
        out.append({"page": i + 1, "text": text, "method": "ocr", "confidence": conf})
    return out


def read_image(path: Path) -> list:
    from PIL import Image
    img = Image.open(path)
    try:
        from PIL import ImageOps
        img = ImageOps.exif_transpose(img)      # phone photos carry their rotation in EXIF
    except Exception:
        pass
    text, conf = ocr_image(_prep(img))
    return [{"page": 1, "text": text, "method": "ocr", "confidence": conf}]


def read_document(path: Path, force_ocr: bool = False) -> dict:
    """Uniform result for any PDF or image: pages, joined text, overall confidence, and the pages that need a human look."""
    path = Path(path)
    pages = read_image(path) if path.suffix.lower() in IMAGE_EXT else read_pdf(path, force_ocr)
    conf = min((p["confidence"] for p in pages), default=0.0)
    return {"file": path.name, "pages": pages, "text": "\n\f\n".join(p["text"] for p in pages), "confidence": conf,
            "ocr_pages": [p["page"] for p in pages if p["method"] == "ocr"], "needs_review": [p["page"] for p in pages if p["confidence"] < LOW_CONF or not p["text"].strip()]}


def _variants(img):
    """Different clean-ups of the same page. Each fails differently, so their disagreement is informative."""
    from PIL import ImageFilter, ImageOps
    g = img.convert("L")
    base = ImageOps.autocontrast(g, cutoff=0)
    yield "base", _prep(img)
    den = ImageOps.autocontrast(g.filter(ImageFilter.MedianFilter(3)), cutoff=0)          # kills salt-and-pepper speckle from photocopies
    yield "denoised", den.resize((den.width * 3 // 2, den.height * 3 // 2))
    mean = sum(i * n for i, n in enumerate(den.histogram())) / (den.width * den.height)   # once: point() calls its function per grey level
    thr = den.point(lambda p: 255 if p > mean * 0.78 else 0)   # crude binarisation
    yield "binarised", thr
    yield "sharpened", base.filter(ImageFilter.UnsharpMask(radius=2, percent=180, threshold=3)).resize((base.width * 2, base.height * 2))


def read_variants(path: Path, dpi: int = 300) -> list:
    """Full-document text under several image treatments: [{name, text, confidence}]. For scanned PDFs / images only."""
    import pypdfium2 as pdfium
    path = Path(path)
    if path.suffix.lower() in IMAGE_EXT:
        from PIL import Image, ImageOps
        images = [ImageOps.exif_transpose(Image.open(path))]
    else:
        pdf = pdfium.PdfDocument(str(path))
        images = [pdf[i].render(scale=dpi / 72).to_pil() for i in range(len(pdf))]
    per_variant: dict = {}
    for img in images:
        for name, im in _variants(img):
            text, conf = ocr_image(im)
            d = per_variant.setdefault(name, {"texts": [], "conf": []})
            d["texts"].append(text)
            d["conf"].append(conf)
    return [{"name": n, "text": "\n\f\n".join(d["texts"]), "confidence": round(min(d["conf"]), 3)} for n, d in per_variant.items()]
