#!/usr/bin/env python3
"""Leak guard: nothing personal is ever published from this repository.

  bundle/       every shard, summary and table, read the way a firm reads it: no identifier may remain (law mode: contacts, PAN, GSTIN,
                Aadhaar, account and card numbers, secrets; law text itself is allowed).
  samples/      rebuilt formats with made-up values (strict mode: every identifier kind, company and person name shapes, long numbers,
  knowledge/    addresses). Office files are opened: every XML part is read, including comments, hidden sheets and properties; an
                author, last-modified-by or company property that is not the neutral "Exhibit" fails. Scans and photos are refused.
  research/     collector records (provenance, queue, reports): law mode, like the bundle.
  scripts/, lawkit/, .github/, tests/: secrets (keys, tokens, password literals) and private names.

Names that must never appear (the owner's clients, staff, firm): one per line in the file named by EXHIBIT_PRIVATE_NAMES (kept outside the
repo; the local pre-commit hook sets it). In GitHub Actions the patterns run without it.

    python scripts/leak_guard.py                 whole tree
    python scripts/leak_guard.py --staged        only files staged for commit (pre-commit hook)
    python scripts/leak_guard.py PATH...         these files

Exit 1 and a list of findings (file, kind, a short excerpt with the value hidden) when anything is found."""
from __future__ import annotations

import gzip
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from lawkit import mask  # noqa: E402

TEXT = {".md", ".txt", ".csv", ".json", ".yml", ".yaml", ".html", ".htm", ".xml", ".py", ".toml", ".ini", ".cfg", ".pem", ".sh"}
OFFICE = {".xlsx", ".xlsm", ".docx", ".pptx"}
MEDIA = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".heic", ".tif", ".tiff", ".bmp", ".pdf"}
NEUTRAL = {"", "exhibit"}
SECRETS = ("PRIVATE_KEY", "TOKEN", "BEARER", "SECRET")
CODE = {".py", ".yml", ".yaml", ".sh", ".toml"}
CODE_SECRET = re.compile(r"""(?i)(?:password|passwd|pwd|secret(?!ar)|token|api[_ ]?key)\w*["']?\s*[:=]\s*["'](?!https?:)[^"'\s${}]{6,}["']""")
PUBLIC_KEY_OK = re.compile(r"-----BEGIN PUBLIC KEY-----")


def names() -> list:
    f = os.environ.get("EXHIBIT_PRIVATE_NAMES", "").strip()
    if f and Path(f).expanduser().exists():
        return [n.strip() for n in Path(f).expanduser().read_text(encoding="utf-8").splitlines() if len(n.strip()) >= 3]
    return []


def office_parts(p: Path) -> tuple:
    """(text of every XML part, [property problems])."""
    out, problems = [], []
    with zipfile.ZipFile(p) as z:
        for info in z.infolist():
            if not info.filename.endswith((".xml", ".rels", ".vml")):
                if info.filename.lower().endswith(tuple(MEDIA)) or "/media/" in info.filename:
                    problems.append(f"embedded media {info.filename}: images may carry a scan or a signature")
                continue
            raw = z.read(info).decode("utf-8", "ignore")
            if info.filename in ("docProps/core.xml", "docProps/app.xml"):
                for tag in ("dc:creator", "cp:lastModifiedBy", "Company", "Manager"):
                    for v in re.findall(rf"<{tag}[^>]*>([^<]*)</{tag}>", raw):
                        if v.strip().casefold() not in NEUTRAL:
                            problems.append(f"document property {tag} is {v.strip()[:3]}… (must be empty or Exhibit)")
            if "comments" in info.filename or "threadedComments" in info.filename:
                if re.sub(r"<[^>]+>", "", raw).strip():
                    problems.append(f"comments present in {info.filename}")
            if 'state="hidden"' in raw or 'state="veryHidden"' in raw:
                problems.append(f"hidden sheet in {info.filename}")
            out.append(re.sub(r"<[^>]+>", " ", raw))
    return " ".join(out), problems


# fields that are identifiers of documents, not text: hashes, repository paths and official URLs
NOT_TEXT = {"sha256", "shard_sha256", "summary_sha256", "manifest_sha256", "content_id", "path", "shard", "summary", "source_path",
            "target_path", "manifest", "url", "final_url", "source_url", "source_page_url", "previous", "version", "document_id"}


def _strings(obj, key=""):
    """Every text value of a bundle file, field by field (so two fields never run together into one false match)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k not in NOT_TEXT:
                yield from _strings(v, k)
    elif isinstance(obj, list):
        for v in obj:
            yield from _strings(v, key)
    elif isinstance(obj, str):
        yield obj


def hide(v: str) -> str:
    v = str(v)
    return (v[:2] + "…" + v[-1:]) if len(v) > 4 else "…"


def scan(rel: str, private: list, base: Path | None = None) -> list:
    p = (base or ROOT) / rel
    if not p.is_file():
        return []
    top = rel.split("/", 1)[0]
    suf = p.suffix.lower()
    found = []
    if top in ("bundle", "research"):
        try:
            data = gzip.decompress(p.read_bytes()) if rel.endswith(".gz") else p.read_bytes()
            text = data.decode("utf-8", "ignore")
        except OSError as e:
            return [f"{rel}: unreadable ({e})"]
        if rel.endswith(".sig"):
            return []
        try:
            strings = list(_strings(json.loads(text)))
        except ValueError:
            strings = [text]
        full = [n for n in private if len(n.split()) > 1]      # official law text carries common surnames: only a full name counts
        for s in strings:
            for f in mask.leaks(s, full, strict=False):
                found.append(f"{rel}: {f.split(':', 1)[0]} {hide(f.split(':', 1)[1].strip())}")
        return found
    if top in ("samples", "knowledge"):
        if suf in MEDIA:
            return [f"{rel}: scans, photos and PDFs are never published from samples/ or knowledge/ (rebuild as a format with made-up values)"]
        if suf in OFFICE:
            text, problems = office_parts(p)
            found += [f"{rel}: {x}" for x in problems]
        elif suf in TEXT:
            text = p.read_text("utf-8", errors="ignore")
        else:
            return [f"{rel}: file type {suf or '(none)'} is not allowed in {top}/"]
        for f in mask.leaks(text, private, strict=True):
            found.append(f"{rel}: {f.split(':', 1)[0]} {hide(f.split(':', 1)[1].strip())}")
        import second_scan                       # the independent scanner (scripts/second_scan.py) must agree too
        found += [f"{rel}: second scan: {x.split(': ', 1)[-1]}" for x in second_scan.scan(p, private)]
        return found
    if suf in TEXT or suf == "":
        try:
            text = p.read_text("utf-8")
        except (UnicodeDecodeError, OSError):
            return []
        for f in mask.leaks(text, [], strict=False):
            kind = f.split(":", 1)[0]
            if kind == "SECRET" and suf in CODE and not CODE_SECRET.search(text):
                continue                          # code: "password=None", "parsed.password" are names, not secrets; a quoted literal is
            if kind in SECRETS and not (kind == "PRIVATE_KEY" and PUBLIC_KEY_OK.search(text) and "PRIVATE KEY" not in text):
                found.append(f"{rel}: {kind} {hide(f.split(':', 1)[1].strip())}")
        if suf in CODE:
            for m in CODE_SECRET.finditer(text):
                found.append(f"{rel}: SECRET literal {hide(m.group(0))}")
        found = list(dict.fromkeys(found))
        for n in private:
            if re.search(r"(?<!\w)" + re.escape(n) + r"(?!\w)", text, re.I):
                found.append(f"{rel}: private name {hide(n)}")
    return found


def tracked(staged: bool) -> list:
    if staged:
        out = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"], cwd=ROOT, capture_output=True, text=True).stdout
    else:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout
    return [x for x in out.splitlines() if x and not x.startswith(("documents/", "archive/"))]   # official source files are published as-is


BAD_PATH = re.compile(r"(?i)(^|/)(\.env(\..*)?|id_rsa|id_ed25519|credentials?\.json|.*\.(p12|pfx|key|kdbx)|.*private.*\.pem)$")


def history(private: list) -> tuple:
    """Every blob ever committed on any ref (not only the working tree), scanned with the same rules by its path, plus any path that
    looks like a secret file. Official source files (documents/, archive/) are published as-is and skipped, as in the tree scan."""
    import tempfile
    objs = subprocess.run(["git", "rev-list", "--objects", "--all"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
    seen, findings, n = set(), [], 0
    with tempfile.TemporaryDirectory() as d:
        for line in objs:
            sha, _, rel = line.partition(" ")
            if not rel or sha in seen or rel.startswith(("documents/", "archive/")):
                continue
            kind = subprocess.run(["git", "cat-file", "-t", sha], cwd=ROOT, capture_output=True, text=True).stdout.strip()
            if kind != "blob":
                continue
            seen.add(sha)
            if BAD_PATH.search(rel):
                findings.append(f"history {sha[:8]} {rel}: a secret-looking file was committed")
            data = subprocess.run(["git", "cat-file", "blob", sha], cwd=ROOT, capture_output=True).stdout
            f = Path(d) / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(data)
            findings += [f"history {sha[:8]} {x}" for x in scan(rel, private, base=Path(d))]
            f.unlink()
            n += 1
    return n, findings


def main(argv: list) -> int:
    if "--history" in argv:
        n, findings = history(names())
        if findings:
            print(f"LEAK GUARD (history): {len(findings)} finding(s) in {n} blob(s):")
            for f in findings[:200]:
                print("  " + f)
            return 1
        print(f"leak guard (history): {n} blob(s) on every ref clean")
        return 0
    private = names()
    files = [a for a in argv if not a.startswith("--")] or tracked("--staged" in argv)
    findings = []
    for rel in files:
        findings += scan(rel, private)
    if findings:
        print(f"LEAK GUARD: {len(findings)} finding(s); nothing may be published until each is fixed:")
        for f in findings[:200]:
            print("  " + f)
        return 1
    print(f"leak guard: {len(files)} file(s) clean" + (f" (with {len(private)} private names)" if private else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
