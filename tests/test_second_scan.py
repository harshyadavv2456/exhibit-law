"""The independent second scanner (scripts/second_scan.py): it shares no code with lawkit/mask.py, finds every identifier kind on its
own, and treats every place an office file can hide content as a finding. All values are made up and assembled at run time."""
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import second_scan  # noqa: E402

PAN = "ABC" + "PK" + "4321" + "Q"
VALUES = {"PAN": PAN, "GSTIN": "29" + PAN + "1Z5", "TAN": "BLRK" + "12345" + "E", "AADHAAR": "8234 " + "5678 9123", "MOBILE": "98450 " + "12345",
          "EMAIL": "accounts" + "@" + "example.com", "IFSC": "SBIN" + "0001234", "LONG_DIGITS": "3021" + "45678901", "PIN": "Bengaluru " + "560041",
          "PERSON": "Shri " + "Ramesh", "COMPANY": "Kaveri Spinning " + "Private Limited", "CIN": "U17111" + "KA2001PTC012345"}


def _xlsx(path, text="", extra=None, creator="Exhibit"):
    import openpyxl
    wb = openpyxl.Workbook()
    wb.active["A1"] = text
    wb.properties.creator = creator
    wb.save(str(path))
    if extra:
        with zipfile.ZipFile(path, "a") as z:
            z.writestr(extra, "<x/>")


class SecondScan(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())

    def test_shares_no_code_with_the_mask(self):
        import re
        src = (ROOT / "scripts" / "second_scan.py").read_text()
        imports = re.findall(r"^\s*(?:from|import)\s+(\S+)", src, re.M)
        self.assertFalse([m for m in imports if "mask" in m or "lawkit" in m or "leak_guard" in m], imports)

    def test_every_kind_is_found_in_text_and_in_a_workbook(self):
        for kind, v in VALUES.items():
            t = self.d / "a.md"
            t.write_text(f"Row: {v}\n")
            self.assertTrue(any(kind in f for f in second_scan.scan(t, [])), kind)
            x = self.d / "a.xlsx"
            _xlsx(x, f"value {v}")
            self.assertTrue(any(kind in f for f in second_scan.scan(x, [])), kind + " in xlsx")

    def test_hiding_places_are_findings(self):
        for part in ("xl/comments1.xml", "xl/media/image1.png", "xl/externalLinks/externalLink1.xml", "xl/vbaProject.bin", "customXml/item1.xml"):
            x = self.d / "h.xlsx"
            _xlsx(x, "Total", extra=part)
            self.assertTrue(second_scan.scan(x, []), part)
        x = self.d / "p.xlsx"
        _xlsx(x, "Total", creator="Ramesh K")
        self.assertTrue(any("properties" in f for f in second_scan.scan(x, [])))

    def test_private_names_file_and_clean_file(self):
        x = self.d / "c.xlsx"
        _xlsx(x, "Name of the Employee")
        self.assertEqual(second_scan.scan(x, []), [])
        _xlsx(x, "Prepared for Nimbus Retail")
        self.assertTrue(second_scan.scan(x, ["Nimbus Retail"]))

    def test_round_law_thresholds_in_formulas_are_not_pins(self):
        import openpyxl
        x = self.d / "f.xlsx"
        wb = openpyxl.Workbook()
        wb.active["A1"] = "=IF(B1>500000,(B1-500000)*0.3,0)"
        wb.save(str(x))
        self.assertEqual(second_scan.scan(x, []), [])
        wb.active["A1"] = "=B1+560041"
        wb.save(str(x))
        self.assertTrue(second_scan.scan(x, []))


if __name__ == "__main__":
    unittest.main()
