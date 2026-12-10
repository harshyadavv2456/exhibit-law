"""Build, validate, publish and roll back the law bundle (the only thing firms fetch).

Layout of bundle/ (every content file is named by its own hash, so a file never changes once written, unchanged sources give the same
file, and every retained version stays complete for rollback):

  shards/<aa>/<doc sha256>.json.gz          one per source document: its extracted page text (law-mode masked) and extraction record.
                                            Depends only on the document's bytes and the builder; reused for as long as the bytes do not change.
  summaries/<aa>/<doc sha256>-<h12>.json    the deterministic summary of one document: provenance (title, type, issuer, dates, URL, hash),
                                            jurisdiction, coverage, identity in the instrument registry and its amendment relations.
  tables/<name>/<h>.json.gz                 catalog (provenance of every document), instruments, amendments, sections, section_coverage,
                                            cgst_amendments (the Finance-Act overlay on the CGST Act).
  versions/<version>.json + .sig            the version manifest (every file with its sha256, counts, coverage, changes) and its Ed25519 signature.
  latest.json + latest.sig                  the pointer firms read first; written last, only after the new version validates.

One build, one version. A build whose content equals the live version publishes nothing (stable output). Anything that fails before the
pointer moves leaves the previous version live and removes what this build wrote. Builds are serialised by a lock (and in GitHub Actions
by the shared concurrency group of the hourly ingest and the daily refresh).

    python -m lawkit.build [--import-db PATH] [--as-of YYYY-MM-DD]     build and publish a new version if anything changed
    python -m lawkit.build validate [VERSION]                           check a version (default: latest) against the public key
    python -m lawkit.build rollback VERSION                             point latest at an earlier complete version (signed, seq + 1)
    python -m lawkit.build prune [KEEP]                                 delete files no retained version references (default keep 10)
    python -m lawkit.build needs                                        comma-separated source paths that still need extracting
"""
from __future__ import annotations

import contextlib
import datetime as dt
import gzip
import hashlib
import importlib.util
import io
import json
import os
import re
import sqlite3
import sys
from pathlib import Path
from urllib.parse import urlparse

from . import config, mask, sign

BUILDER = "exhibit-lawkit/1"
SCHEMA = 1
ELIGIBLE_PERMISSIONS = ("public_official_document",)
TABLES = ("instruments", "amendments", "sections", "section_coverage", "cgst_amendments")
PROVENANCE = ("document_id", "title", "publisher", "document_type", "category", "publication_date", "effective_date", "url", "final_url",
              "source_page_url", "path", "bytes", "sha256", "is_historical_reference", "legal_status_note", "collection_permission",
              "collection_permission_basis")
TEXT_FIELDS = ("title", "publisher", "document_type", "legal_status_note")       # law-mode masked; URLs, paths, hashes and dates stay exact


class BuildError(Exception):
    pass


# ------------------------------------------------------------------ deterministic bytes
def canon(obj) -> bytes:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def pretty(obj) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode("utf-8")


def gz(data: bytes) -> bytes:
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0, compresslevel=9) as f:
        f.write(data)
    return buf.getvalue()


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def file_sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


class Writer:
    """Writes content-addressed files and remembers which ones this build created, so a failed build can remove exactly those."""

    def __init__(self, root: Path):
        self.root, self.created = root, []

    def put(self, rel: str, data: bytes) -> dict:
        p = self.root / rel
        if p.exists():
            if file_sha(p) != sha(data):
                raise BuildError(f"{rel} exists with different bytes: content-addressed files never change")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            tmp = p.with_name(p.name + ".tmp")
            tmp.write_bytes(data)
            os.replace(tmp, p)
            self.created.append(p)
        return {"path": rel, "sha256": sha(data)}

    def undo(self) -> None:
        for p in reversed(self.created):
            with contextlib.suppress(OSError):
                p.unlink()
        self.created = []


@contextlib.contextmanager
def writer_lock():
    import fcntl
    config.WORK.mkdir(parents=True, exist_ok=True)
    with open(config.WORK / "writer.lock", "w") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise BuildError("another build or ingest holds the writer lock; this run stops and changes nothing") from None
        yield


# ------------------------------------------------------------------ sources
def _indexer():
    spec = importlib.util.spec_from_file_location("exhibit_indexer", Path(__file__).resolve().parents[1] / "scripts" / "build_regulatory_search_db.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def manifest_docs() -> list:
    m = json.loads(config.MANIFEST.read_text(encoding="utf-8"))
    return [d for d in m.get("documents", []) if isinstance(d, dict)]


def not_eligible(rec: dict) -> str | None:
    """Why a manifest record is not in the public bundle (None = it is eligible)."""
    if rec.get("public_withheld"):
        return "withheld: " + str(rec["public_withheld"].get("reason"))
    if rec.get("status") != "downloaded":
        return f"status {rec.get('status')}"
    if rec.get("collection_permission") not in ELIGIBLE_PERMISSIONS:
        return f"permission {rec.get('collection_permission')}"
    if not re.fullmatch(r"[0-9a-f]{64}", str(rec.get("sha256") or "")) or not rec.get("path"):
        return "no verified hash or path"
    return None


def provenance(rec: dict) -> dict:
    out = {}
    for k in PROVENANCE:
        v = rec.get(k)
        if v in (None, "", []):
            continue
        out[k] = mask.mask(v, strict=False) if (k in TEXT_FIELDS and isinstance(v, str)) else v
    return out


def jurisdiction(rec: dict) -> str:
    host = (urlparse(str(rec.get("final_url") or rec.get("url") or "")).hostname or "").lower()
    text = f"{rec.get('publisher') or ''} {rec.get('title') or ''} {rec.get('document_type') or ''}".lower()
    if "sci.gov.in" in host or "supreme court" in text:
        return "India: Supreme Court"
    if "high court" in text or "highcourt" in host or host.startswith("hc") or host in ("thc.nic.in",):
        return "India: High Court"
    if "itat" in host or "appellate tribunal" in text:
        return "India: Tribunal"
    union = ("cbic", "gst", "incometax", "egazette", "finmin", "indiabudget", "dgtr", "mea.gov.in", "naa.gov.in", "naccustoms", "ibbi",
             "mca.gov.in", "rbi.org.in", "sebi.gov.in", "indiacode", "legislative")
    if any(u in host for u in union) or any(u in text for u in ("cbdt", "cbic", "gazette of india", "central board", "government of india")):
        return "India: Union"
    return "India"


# ------------------------------------------------------------------ shards
def shard_rel(doc_sha: str) -> str:
    return f"shards/{doc_sha[:2]}/{doc_sha}.json.gz"


def shard_bytes(doc_sha: str, pages: list, extraction: dict) -> bytes:
    return gz(canon({"schema": SCHEMA, "builder": BUILDER, "sha256": doc_sha, "extraction": extraction,
                     "pages": [[int(n), mask.mask(t, strict=False)] for n, t in sorted(pages, key=lambda x: int(x[0]))]}))


def read_shard(p: Path) -> dict:
    return json.loads(gzip.decompress(p.read_bytes()))


def json_pages(p: Path) -> tuple:
    """An official JSON file (the e-filing ITR schemas): its canonical text in ~3,000-character pages, so field names and rules are searchable."""
    try:
        txt = json.dumps(json.loads(p.read_text("utf-8-sig")), ensure_ascii=False, sort_keys=True, indent=1)
    except (ValueError, OSError) as e:
        return "error", 0, [], 0, [f"JSON {p.name}: {type(e).__name__}: {str(e)[:200]}"]
    chunks, i = [], 0
    while i < len(txt):
        j = min(len(txt), i + 3000)
        k = txt.rfind("\n", i + 1500, j) if j < len(txt) else -1
        j = k + 1 if k > 0 else j
        chunks.append(txt[i:j].strip())
        i = j
    pages = [(n, c) for n, c in enumerate(chunks, start=1) if len(c) >= 20]
    return ("indexed" if pages else "error"), len(chunks), pages, sum(len(c) for _, c in pages), []


def ensure_shards(docs: list, w: Writer, import_db: Path | None = None, log=print) -> dict:
    """Make sure every eligible document has its shard. Returns {doc sha: 'kept'|'imported'|'extracted'|'missing: why'}."""
    out = {}
    idx = None
    imp = sqlite3.connect(f"file:{import_db}?mode=ro", uri=True) if import_db and Path(import_db).exists() else None
    for rec in docs:
        s = rec["sha256"]
        if s in out:
            continue
        if (w.root / shard_rel(s)).exists():
            out[s] = "kept"
            continue
        if imp is not None:
            row = imp.execute("SELECT sha256, page_count, pages_with_text, extracted_characters, extraction_status FROM documents WHERE path = ?",
                              (rec["path"],)).fetchone()
            if row and row[0] == s and row[4] in ("indexed", "needs_ocr"):
                pages = imp.execute("SELECT page_no, content FROM pages WHERE path = ? ORDER BY CAST(page_no AS INTEGER)", (rec["path"],)).fetchall()
                ext = {"status": row[4], "page_count": row[1], "pages_with_text": len(pages), "characters": sum(len(t or "") for _, t in pages),
                       "method": "imported from the Exhibit index (pypdf text layer; on-device OCR for scans)"}
                w.put(shard_rel(s), shard_bytes(s, pages, ext))
                out[s] = "imported"
                continue
        p = config.ROOT / rec["path"]
        if not p.exists():
            out[s] = "missing: file not in this checkout"
            continue
        if p.read_bytes()[:60].startswith(b"version https://git-lfs"):
            out[s] = "missing: LFS pointer not materialised"
            continue
        if file_sha(p) != s:
            out[s] = "missing: file bytes do not match the manifest sha256"
            continue
        if p.suffix.lower() == ".json":
            status, page_count, pages, chars, errs = json_pages(p)
            method = "json schema text"
        else:
            idx = idx or _indexer()
            status, page_count, pages, chars, errs = idx.extract_document(p, rec["path"])
            method = "html" if p.suffix.lower() == ".html" else ("pypdf" if status == "indexed" else "pypdf (no text layer)")
        ext = {"status": status, "page_count": page_count, "pages_with_text": len(pages), "characters": chars, "method": method}
        if errs:
            ext["errors"] = [str(e)[:200] for e in errs[:3]]
        w.put(shard_rel(s), shard_bytes(s, pages, ext))
        out[s] = "extracted"
        log(f"EXTRACTED {rec['path']}: {status}, {len(pages)} page(s)")
    if imp is not None:
        imp.close()
    return out


# ------------------------------------------------------------------ the working index and its tables
def materialise(db: Path, docs: list, root: Path) -> None:
    """A fresh SQLite index (the same schema firms use) from the shards, then the instrument and section builders over it."""
    if db.exists():
        db.unlink()
    for ext in ("-wal", "-shm"):
        with contextlib.suppress(OSError):
            Path(str(db) + ext).unlink()
    conn = _indexer().configure_db(db)
    for rec in docs:
        sh = read_shard(root / shard_rel(rec["sha256"]))
        e = sh["extraction"]
        pv = provenance(rec)
        conn.execute("INSERT OR REPLACE INTO documents(path, sha256, title, authority, source_url, document_type, category, publication_date, "
                     "effective_date, page_count, pages_with_text, extracted_characters, extraction_status, indexed_at_utc) "
                     "VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                     (rec["path"], rec["sha256"], pv.get("title") or Path(rec["path"]).stem, pv.get("publisher") or "", rec.get("url") or "",
                      pv.get("document_type") or "", str(rec.get("category") or Path(rec["path"]).parent.name),
                      str(rec.get("publication_date") or ""), str(rec.get("effective_date") or ""), int(e.get("page_count") or 0),
                      int(e.get("pages_with_text") or 0), int(e.get("characters") or 0), e.get("status") or "error", "bundle"))
        for n, t in sh["pages"]:
            conn.execute("INSERT INTO pages(path, sha256, page_no, title, authority, source_url, content) VALUES(?,?,?,?,?,?,?)",
                         (rec["path"], rec["sha256"], n, pv.get("title") or "", pv.get("publisher") or "", rec.get("url") or "", t))
    conn.commit()
    conn.close()
    prev = os.environ.get("EXHIBIT_REGULATORY_DB")
    os.environ["EXHIBIT_REGULATORY_DB"] = str(db)
    try:
        from . import legal_status, sections
        legal_status.config.SEARCH_DB = db
        sections.config.SEARCH_DB = db
        legal_status.build()
        sections.build()
        sections.build_overlay()          # later Finance-Act changes to the CGST Act, quoted verbatim
    finally:
        if prev is None:
            os.environ.pop("EXHIBIT_REGULATORY_DB", None)
        else:
            os.environ["EXHIBIT_REGULATORY_DB"] = prev


def table_rows(db: Path, name: str) -> list:
    c = sqlite3.connect(str(db))
    try:
        cols = [r[1] for r in c.execute(f"PRAGMA table_info({name})")]
        rows = [dict(zip(cols, r)) for r in c.execute(f"SELECT * FROM {name}")]
    except sqlite3.OperationalError:
        rows = []
    c.close()
    return sorted(rows, key=lambda r: canon(r))


# ------------------------------------------------------------------ summaries
def summary_for(rec: dict, ext: dict, inst: dict | None, rel_out: list, rel_in: list, cov: dict | None, first_text: str) -> dict:
    pv = provenance(rec)
    kind = pv.get("document_type") or "document"
    words = [f"{kind[:1].upper() + kind[1:]}: {pv.get('title') or rec['path']}."]
    if pv.get("publisher"):
        words.append(f"Issued by {pv['publisher']}.")
    if rec.get("publication_date"):
        words.append(f"Published {rec['publication_date']}" + (f", effective {rec['effective_date']}." if rec.get("effective_date") else "."))
    words.append(f"{ext.get('pages_with_text', 0)} of {ext.get('page_count', 0)} page(s) carry searchable text ({int(ext.get('characters') or 0):,} characters).")
    if inst and inst.get("number"):
        words.append(f"Registered as {inst.get('kind') or 'instrument'} {inst['number']}" + (f" dated {inst['issue_date']}" if inst.get("issue_date") else "")
                     + f"; status: {inst.get('status')}.")
    if rel_out:
        words.append("It " + "; ".join(f"{r['relation']} {r['target_number']} of {r['target_date']}" for r in rel_out[:6]) + ".")
    if rel_in:
        words.append("Later instruments: " + "; ".join(f"{r['source_path'].rsplit('/', 1)[-1]} {r['relation']} it" for r in rel_in[:6]) + ".")
    if cov:
        words.append(f"Section index: {cov['found']} of {cov['expected']} expected provisions parsed ({cov['code']}).")
    if rec.get("is_historical_reference"):
        words.append("Historical reference copy: not the law in force after its consolidation date.")
    return {"schema": SCHEMA, "builder": BUILDER, "provenance": pv, "jurisdiction": jurisdiction(rec),
            "coverage": {"pages": ext.get("page_count", 0), "pages_with_text": ext.get("pages_with_text", 0), "characters": ext.get("characters", 0),
                         "extraction": ext.get("status"), "method": ext.get("method"), "section_index": cov},
            "identity": inst, "amends_or_supersedes": rel_out, "amended_or_superseded_by": rel_in,
            "summary": " ".join(words), "opening_text": mask.mask(re.sub(r"\s+", " ", first_text or "")[:400], strict=False)}


# ------------------------------------------------------------------ versions
def latest(root: Path | None = None) -> dict | None:
    p = (root or config.BUNDLE) / "latest.json"
    return json.loads(p.read_text()) if p.exists() else None


def load_version(version: str, root: Path | None = None) -> dict:
    return json.loads(((root or config.BUNDLE) / "versions" / f"{version}.json").read_text())


def content_id(man: dict) -> str:
    return sha(canon({k: v for k, v in man.items() if k not in ("version", "seq", "previous", "created_utc", "content_id", "changes")}))


def next_version(prev: dict | None, today: str) -> tuple:
    seq = int(prev["seq"]) + 1 if prev else 1
    n = 1
    if prev and str(prev["version"]).startswith(today + "."):
        n = int(str(prev["version"]).rsplit(".", 1)[1]) + 1
    return f"{today}.{n}", seq


def changes(prev_man: dict | None, docs: list, insts: list) -> dict:
    if not prev_man:
        return {"added": len(docs), "changed": [], "removed": [], "superseded": []}
    old = {d["document_id"]: d["sha256"] for d in prev_man.get("documents", [])}
    new = {r.get("document_id") or r["path"]: r["sha256"] for r in docs}
    old_super = set(prev_man.get("superseded_paths", []))
    now_super = {i["path"] for i in insts if str(i.get("status") or "").startswith("superseded")}
    return {"added": sorted(k for k in new if k not in old), "changed": sorted(k for k in new if k in old and old[k] != new[k]),
            "removed": sorted(k for k in old if k not in new), "superseded": sorted(now_super - old_super)}


def build(import_db: Path | None = None, as_of: str | None = None, root: Path | None = None, private_pem: bytes | None = None,
          public_pem: bytes | None = None, log=print, fail_after=None) -> dict:
    """One build. fail_after: test hook, raises after the named phase to prove an interrupted build changes nothing."""
    root = root or config.BUNDLE
    root.mkdir(parents=True, exist_ok=True)
    public_pem = public_pem or config.PUBLIC_KEY.read_bytes()
    w = Writer(root)
    with writer_lock():
        try:
            all_docs = manifest_docs()
            withheld = {}
            docs = []
            for r in all_docs:
                why = not_eligible(r)
                if why:
                    withheld[why.split(":")[0]] = withheld.get(why.split(":")[0], 0) + 1
                else:
                    docs.append(r)
            seen, uniq = set(), []
            for r in sorted(docs, key=lambda r: r["path"]):          # one entry per path; identical bytes under two paths stay two entries
                if r["path"] not in seen:
                    seen.add(r["path"])
                    uniq.append(r)
            status = ensure_shards(uniq, w, import_db, log)
            missing = {s: v for s, v in status.items() if v.startswith("missing")}
            docs = [r for r in uniq if r["sha256"] not in missing]
            if fail_after == "shards":
                raise BuildError("test: interrupted after shards")
            db = config.WORK / "build.sqlite3"
            materialise(db, docs, root)
            tables = {n: table_rows(db, n) for n in TABLES}
            insts = {r["path"]: r for r in tables["instruments"]}
            rel_out, rel_in = {}, {}
            for a in tables["amendments"]:
                rel_out.setdefault(a["source_path"], []).append(a)
                if a.get("target_path"):
                    rel_in.setdefault(a["target_path"], []).append(a)
            cov = {r["path"]: r for r in tables["section_coverage"]}
            entries, catalog = [], []
            for r in docs:
                sh = read_shard(root / shard_rel(r["sha256"]))
                first = next((t for n, t in sh["pages"]), "")
                summ = pretty(summary_for(r, sh["extraction"], insts.get(r["path"]), rel_out.get(r["path"], []), rel_in.get(r["path"], []),
                                          cov.get(r["path"]), first))
                srel = w.put(f"summaries/{r['sha256'][:2]}/{r['sha256']}-{sha(summ)[:12]}.json", summ)
                shf = root / shard_rel(r["sha256"])
                entries.append({"document_id": r.get("document_id") or r["path"], "path": r["path"], "sha256": r["sha256"],
                                "shard": shard_rel(r["sha256"]), "shard_sha256": file_sha(shf), "summary": srel["path"], "summary_sha256": srel["sha256"]})
                catalog.append(dict(provenance(r), jurisdiction=jurisdiction(r), extraction=sh["extraction"]))
            tab = {}
            for name, rows in list(tables.items()) + [("catalog", sorted(catalog, key=lambda x: x["path"]))]:
                data = gz(canon(rows))
                tab[name] = w.put(f"tables/{name}/{sha(data)}.json.gz", data)
                tab[name]["rows"] = len(rows)
            if fail_after == "tables":
                raise BuildError("test: interrupted after tables")
            dates = sorted(str(r.get("publication_date"))[:10] for r in docs if re.match(r"\d{4}-\d{2}-\d{2}", str(r.get("publication_date") or "")))
            today = as_of or dt.datetime.now(dt.timezone.utc).date().isoformat()
            man = {"schema": SCHEMA, "builder": BUILDER, "as_of": today, "covers": {"from": dates[0] if dates else None, "to": today},
                   "counts": {"documents": len(entries), "pages": 0, "instruments": len(tables["instruments"]),
                              "sections": len(tables["sections"]), "withheld": withheld, "not_built": len(missing)},
                   "documents": sorted(entries, key=lambda e: (e["path"])), "tables": tab,
                   "superseded_paths": sorted(p for p, i in insts.items() if str(i.get("status") or "").startswith("superseded"))}
            man["counts"]["pages"] = sum(int(c.get("extraction", {}).get("pages_with_text") or 0) for c in catalog)
            man["content_id"] = content_id(man)
            prev = latest(root)
            prev_man = load_version(prev["version"], root) if prev else None
            if prev_man and prev_man.get("content_id") == man["content_id"] and prev_man.get("as_of") == today:
                w.undo()
                return {"published": False, "reason": "nothing changed since the live version", "version": prev["version"], "shards": _count(status)}
            version, seq = next_version(prev, today)
            man.update({"version": version, "seq": seq, "previous": prev["version"] if prev else None,
                        "created_utc": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
                        "changes": changes(prev_man, docs, tables["instruments"])})
            body = pretty(man)
            sig = sign.sign(body, private_pem)
            w.put(f"versions/{version}.json", body)
            w.put(f"versions/{version}.sig", (sig + "\n").encode())
            if fail_after == "version":
                raise BuildError("test: interrupted before the pointer moved")
            problems = validate(version, root, public_pem)
            if problems:
                raise BuildError("the new version does not validate: " + "; ".join(problems[:5]))
            _point(root, version, seq, sha(body), man, private_pem, rollback_of=None)
            return {"published": True, "version": version, "seq": seq, "documents": len(entries), "shards": _count(status),
                    "not_built": missing, "changes": man["changes"]}
        except BaseException:
            w.undo()
            raise


def _count(status: dict) -> dict:
    out = {}
    for v in status.values():
        k = v.split(":")[0]
        out[k] = out.get(k, 0) + 1
    return out


def _point(root: Path, version: str, seq: int, man_sha: str, man: dict, private_pem: bytes | None, rollback_of: str | None) -> None:
    ptr = {"schema": SCHEMA, "version": version, "seq": seq, "manifest": f"versions/{version}.json", "manifest_sha256": man_sha,
           "content_id": man["content_id"], "as_of": man["as_of"], "covers": man["covers"], "rollback_of": rollback_of,
           "published_utc": dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")}
    body = pretty(ptr)
    sig = sign.sign(body, private_pem)
    for name, data in (("latest.sig.tmp", (sig + "\n").encode()), ("latest.json.tmp", body)):
        (root / name).write_bytes(data)
    os.replace(root / "latest.sig.tmp", root / "latest.sig")
    os.replace(root / "latest.json.tmp", root / "latest.json")        # the pointer moves last


def validate(version: str | None = None, root: Path | None = None, public_pem: bytes | None = None) -> list:
    """Every problem with a version ([] = complete and authentic)."""
    root = root or config.BUNDLE
    public_pem = public_pem or config.PUBLIC_KEY.read_bytes()
    out = []
    if version is None:
        lp = root / "latest.json"
        if not lp.exists():
            return ["no latest.json"]
        body = lp.read_bytes()
        sp = root / "latest.sig"
        if not sp.exists() or not sign.verify(public_pem, body, sp.read_text().strip()):
            out.append("latest.json signature does not verify")
        version = json.loads(body)["version"]
        if file_sha(root / "versions" / f"{version}.json") != json.loads(body)["manifest_sha256"]:
            out.append("latest.json names a manifest whose sha256 differs")
    mp, sp = root / "versions" / f"{version}.json", root / "versions" / f"{version}.sig"
    if not mp.exists() or not sp.exists():
        return out + [f"version {version} manifest or signature missing"]
    body = mp.read_bytes()
    if not sign.verify(public_pem, body, sp.read_text().strip()):
        out.append(f"version {version} signature does not verify")
    man = json.loads(body)
    if content_id(man) != man.get("content_id"):
        out.append("content_id does not match the manifest")
    files = [(e["shard"], e["shard_sha256"]) for e in man["documents"]] + [(e["summary"], e["summary_sha256"]) for e in man["documents"]]
    files += [(t["path"], t["sha256"]) for t in man["tables"].values()]
    for rel, h in files:
        p = root / rel
        if not p.exists():
            out.append(f"missing {rel}")
        elif file_sha(p) != h:
            out.append(f"hash differs {rel}")
    for e in man["documents"][:: max(1, len(man["documents"]) // 50) or 1]:        # a sample is opened and checked against its document
        p = root / e["shard"]
        if p.exists() and read_shard(p).get("sha256") != e["sha256"]:
            out.append(f"shard {e['shard']} is for another document")
    return out


def rollback(to_version: str, root: Path | None = None, private_pem: bytes | None = None, public_pem: bytes | None = None) -> dict:
    root = root or config.BUNDLE
    with writer_lock():
        problems = validate(to_version, root, public_pem)
        if problems:
            raise BuildError(f"cannot roll back to {to_version}: " + "; ".join(problems[:5]))
        cur = latest(root)
        man = load_version(to_version, root)
        body = (root / "versions" / f"{to_version}.json").read_bytes()
        _point(root, to_version, int(cur["seq"]) + 1, sha(body), man, private_pem, rollback_of=cur["version"])
        return {"version": to_version, "seq": int(cur["seq"]) + 1, "rolled_back_from": cur["version"]}


def prune(keep: int = 10, root: Path | None = None) -> int:
    root = root or config.BUNDLE
    with writer_lock():
        versions = sorted((json.loads(p.read_text()) for p in (root / "versions").glob("*.json")), key=lambda m: m["seq"])
        live = latest(root)
        kept = versions[-keep:] + [m for m in versions if live and m["version"] == live["version"]]
        refs = set()
        for m in kept:
            refs |= {e["shard"] for e in m["documents"]} | {e["summary"] for e in m["documents"]} | {t["path"] for t in m["tables"].values()}
        n = 0
        for sub in ("shards", "summaries", "tables"):
            for p in (root / sub).rglob("*"):
                if p.is_file() and p.relative_to(root).as_posix() not in refs:
                    p.unlink()
                    n += 1
        for m in versions:
            if m not in kept:
                for ext in (".json", ".sig"):
                    with contextlib.suppress(OSError):
                        (root / "versions" / f"{m['version']}{ext}").unlink()
        return n


def main(argv: list) -> int:
    try:
        if argv[:1] == ["validate"]:
            probs = validate(argv[1] if len(argv) > 1 else None)
            print("valid" if not probs else "\n".join(probs))
            return 0 if not probs else 1
        if argv[:1] == ["rollback"]:
            print(json.dumps(rollback(argv[1])))
            return 0
        if argv[:1] == ["needs"]:
            # the source files a build must read (eligible, no shard yet): CI pulls exactly these from LFS, nothing else
            root = config.BUNDLE
            print(",".join(sorted({r["path"] for r in manifest_docs() if not not_eligible(r) and not (root / shard_rel(r["sha256"])).exists()})))
            return 0
        if argv[:1] == ["prune"]:
            print(f"removed {prune(int(argv[1]) if len(argv) > 1 else 10)} unreferenced file(s)")
            return 0
        imp = argv[argv.index("--import-db") + 1] if "--import-db" in argv else None
        as_of = argv[argv.index("--as-of") + 1] if "--as-of" in argv else None
        res = build(Path(imp).expanduser() if imp else None, as_of)
        print(json.dumps({k: v for k, v in res.items() if k != "not_built"}, indent=1))
        if res.get("not_built"):
            print(f"{len(res['not_built'])} document(s) not built (see bundle report)")
        return 0
    except (BuildError, sign.SigningKeyMissing) as e:
        print(f"BUILD REFUSED: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
