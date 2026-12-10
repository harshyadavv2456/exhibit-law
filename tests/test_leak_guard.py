"""The leak guard catches what must never be published (seeded with made-up values), and passes clean files."""
import gzip
import importlib.util
import json
import os
import shutil
import tempfile
import unittest
import zipfile
from pathlib import Path

spec = importlib.util.spec_from_file_location("leak_guard", Path(__file__).resolve().parents[1] / "scripts" / "leak_guard.py")
lg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lg)

CORE = ('<?xml version="1.0"?><cp:coreProperties xmlns:cp="x" xmlns:dc="y"><dc:creator>{a}</dc:creator>'
        '<cp:lastModifiedBy>{a}</cp:lastModifiedBy></cp:coreProperties>')


class Guard(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix="leak-guard-"))
        self.saved = lg.ROOT
        lg.ROOT = self.dir

    def tearDown(self):
        lg.ROOT = self.saved
        shutil.rmtree(self.dir, ignore_errors=True)

    def put(self, rel, data):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data if isinstance(data, bytes) else data.encode())
        return rel

    def xlsx(self, rel, author, cell="Sales 1,20,000", comments=None, hidden=False):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(p, "w") as z:
            z.writestr("docProps/core.xml", CORE.format(a=author))
            z.writestr("xl/workbook.xml", '<workbook><sheets><sheet name="S" ' + ('state="hidden"' if hidden else "") + "/></sheets></workbook>")
            z.writestr("xl/sharedStrings.xml", f"<sst><si><t>{cell}</t></si></sst>")
            if comments:
                z.writestr("xl/comments1.xml", f"<comments><comment><text>{comments}</text></comment></comments>")
        return rel

    def test_clean_files_pass(self):
        files = [self.put("knowledge/tds/194-I.md", "# Rent\nTDS on rent under section 194-I: see the engine for the rate."),
                 self.xlsx("samples/gst/gstr3b-format.xlsx", "Exhibit"),
                 self.put("bundle/shards/ab/x.json.gz", gzip.compress(json.dumps({"sha256": "a" * 64, "pages": [[1, "Section 16(4) of the CGST Act."]]}).encode()))]
        self.assertEqual(sum((lg.scan(f, []) for f in files), []), [])

    def test_identifiers_in_samples_and_knowledge_are_caught(self):
        f1 = self.put("knowledge/notes.md", "Client PAN ABCDE1234F, GSTIN 27ABCDE1234F1Z5, email a.b@example.com, mobile 9819679289")
        kinds = " ".join(lg.scan(f1, []))
        for k in ("PAN", "GSTIN", "EMAIL", "PHONE"):
            self.assertIn(k, kinds)
        self.assertTrue(lg.scan(self.put("samples/x.csv", "Party,Amount\nSharma Traders,1000\n"), []))      # a business name shape

    def test_office_file_properties_comments_hidden_sheets(self):
        out = " ".join(lg.scan(self.xlsx("samples/a.xlsx", "Ramesh Kumar", comments="check with client", hidden=True), []))
        self.assertIn("dc:creator", out)
        self.assertIn("comments present", out)
        self.assertIn("hidden sheet", out)

    def test_scans_and_photos_refused(self):
        self.assertTrue(lg.scan(self.put("samples/bill.jpg", b"\xff\xd8\xff"), []))
        self.assertTrue(lg.scan(self.put("knowledge/notice.pdf", b"%PDF-1.4"), []))

    def test_bundle_identifier_caught_but_hashes_are_not(self):
        shard = {"sha256": "7fe3fe2cb43fa7229109808a23737c55f424c45a9c2236a85b9e01752d1b9013", "pages": [[1, "Assessee PAN ABCPE1234F"]]}
        out = lg.scan(self.put("bundle/shards/7f/y.json.gz", gzip.compress(json.dumps(shard).encode())), [])
        self.assertEqual(len(out), 1)
        self.assertIn("PAN", out[0])
        self.assertNotIn("ABCPE1234F", out[0])                                         # the report never repeats the value

    def test_private_names_file(self):
        names = self.put("names.txt", "Shantiniketan Holdings\n")
        os.environ["EXHIBIT_PRIVATE_NAMES"] = str(self.dir / names)
        try:
            private = lg.names()
            self.assertTrue(lg.scan(self.put("knowledge/a.md", "Worked example for shantiniketan holdings."), private))
            self.assertTrue(lg.scan(self.put("scripts/x.py", "# shantiniketan holdings\n"), private))
        finally:
            del os.environ["EXHIBIT_PRIVATE_NAMES"]

    def test_code_secrets(self):
        planted = "DB_PASS" + 'WORD = "' + "Hunter" + '2024x"\n'          # assembled here so this file itself holds no literal
        self.assertTrue(lg.scan(self.put("scripts/a.py", planted), []))
        self.assertTrue(lg.scan(self.put("scripts/b.py", 'k = "ghp_' + "a" * 36 + '"\n'), []))
        self.assertEqual(lg.scan(self.put("scripts/c.py", "load(pass" + "word=None)\nif parsed.pass" + "word:\n    pass\n"), []), [])


if __name__ == "__main__":
    unittest.main()
