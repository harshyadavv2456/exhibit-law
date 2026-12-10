"""Daily discovery's entry point: only well-formed official candidates are queued; duplicates and bad items are not."""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import queue_add as qa

GOOD = {"document_id": "cbdt-notification-no-150-2026-test", "title": "CBDT Notification No. 150/2026 dated 2 December 2026",
        "publisher": "Central Board of Direct Taxes", "document_type": "notification", "publication_date": "2026-12-02",
        "pdf_url": "https://incometaxindia.gov.in/communications/notification/notification-150-2026.pdf",
        "source_page_url": "https://incometaxindia.gov.in/Pages/communications/notifications.aspx",
        "identity_terms": ["Notification No. 150/2026"], "collection_permission": "public_official_document",
        "collection_permission_basis": "published by CBDT on its official host incometaxindia.gov.in"}


class QueueAdd(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        (self.dir / "research").mkdir()
        self.q, self.m = self.dir / "research/download-queue.json", self.dir / "research/download-manifest.json"
        self.q.write_text(json.dumps({"schema_version": 1, "documents": [dict(GOOD, document_id="already-queued", pdf_url="https://cbic-gst.gov.in/x.pdf")]}))
        self.m.write_text(json.dumps({"documents": []}))
        self.saved = (qa.QUEUE, qa.MANIFEST, qa.ADDENDA)
        qa.QUEUE, qa.MANIFEST, qa.ADDENDA = self.q, self.m, self.dir / "research/download-queue-addenda"

    def tearDown(self):
        qa.QUEUE, qa.MANIFEST, qa.ADDENDA = self.saved
        shutil.rmtree(self.dir, ignore_errors=True)

    def run_with(self, items):
        f = self.dir / "c.json"
        f.write_text(json.dumps(items))
        return qa.main([str(f)])

    def test_good_candidate_is_queued_and_recorded(self):
        self.assertEqual(self.run_with([GOOD]), 0)
        ids = [d["document_id"] for d in json.loads(self.q.read_text())["documents"]]
        self.assertIn(GOOD["document_id"], ids)
        self.assertEqual(len(list(qa.ADDENDA.rglob("*-daily-discovery.json"))), 1)

    def test_bad_and_duplicate_candidates_are_not_queued(self):
        bad = [dict(GOOD, document_id="blog-copy", pdf_url="https://taxguru.in/x.pdf"),
               dict(GOOD, document_id="no-identity", pdf_url="https://cbic-gst.gov.in/y.pdf", identity_terms=[]),
               dict(GOOD, document_id="no-basis", pdf_url="https://cbic-gst.gov.in/z.pdf", collection_permission_basis=""),
               dict(GOOD, document_id="plain-http", pdf_url="http://cbic-gst.gov.in/w.pdf"),
               dict(GOOD, document_id="dup-url", pdf_url="https://cbic-gst.gov.in/x.pdf")]
        before = self.q.read_text()
        self.assertEqual(self.run_with(bad), 1)
        self.assertEqual(self.q.read_text(), before)                     # nothing written when nothing is accepted


if __name__ == "__main__":
    unittest.main()
