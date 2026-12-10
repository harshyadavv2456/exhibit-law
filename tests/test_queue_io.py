from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.queue_io import has_stale_unique_candidate_alias, serialize_queue, write_queue_json


class QueueSerializationTests(unittest.TestCase):
    def test_count_and_utf8_byte_length_match_serialized_payload(self):
        queue = {
            "documents": [
                {"document_id": "gst-example", "title": "Tax café ₹ and GST"},
                {"document_id": "income-tax-example", "title": "Income-tax notification"},
            ],
            "queue_count": 99,
            "unique_candidate_count": 99,
            "queue_character_count": 0,
            "queue_utf8_bytes": 0,
        }
        payload = serialize_queue(queue)
        parsed = json.loads(payload)
        self.assertEqual(parsed["queue_count"], 2)
        self.assertEqual(parsed["unique_candidate_count"], 2)
        self.assertEqual(parsed["queue_character_count"], len(payload.encode("utf-8")))
        self.assertEqual(parsed["queue_utf8_bytes"], len(payload.encode("utf-8")))
        self.assertEqual(queue["queue_character_count"], len(payload.encode("utf-8")))
        self.assertEqual(queue["queue_utf8_bytes"], len(payload.encode("utf-8")))
        self.assertTrue(payload.endswith("\n"))

    def test_unique_candidate_count_counts_distinct_nonblank_document_ids(self):
        queue = {
            "documents": [
                {"document_id": "one"},
                {"document_id": "one"},
                {"document_id": "two"},
                {"title": "missing ID"},
            ],
            "queue_character_count": 0,
        }
        payload = serialize_queue(queue)
        parsed = json.loads(payload)
        self.assertEqual(parsed["queue_count"], 4)
        self.assertEqual(parsed["unique_candidate_count"], 2)

    def test_atomic_writer_persists_consistent_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "download-queue.json"
            queue = {"documents": [{"document_id": "one", "title": "TDS"}]}
            write_queue_json(path, queue)
            raw = path.read_bytes()
            saved = json.loads(raw.decode("utf-8"))
            self.assertEqual(saved["queue_count"], 1)
            self.assertEqual(saved["unique_candidate_count"], 1)
            self.assertEqual(saved["queue_character_count"], len(raw))
            self.assertEqual(saved["queue_utf8_bytes"], len(raw))
            self.assertFalse(path.with_suffix(path.suffix + ".tmp").exists())

    def test_nested_integrity_audit_and_pdf_counts_are_synchronized(self):
        queue = {
            "documents": [
                {"document_id": "one", "pdf_url": "https://example.gov/one.pdf"},
                {"document_id": "one", "pdf_url": "", "candidate_pdf_url": "https://example.gov/two.pdf"},
                {"title": "missing ID"},
            ],
            "queue_integrity": {
                "checked_at_utc": "old",
                "records": 0,
                "unique_ids": 0,
                "duplicate_ids": 0,
                "direct_pdf_url_count": 0,
                "candidate_pdf_url_count": 0,
                "candidate_only_pdf_url_count": 0,
                "no_pdf_url_count": 0,
                "verified": True,
            },
            "latest_queue_integrity_audit": {
                "checked_at_utc": "old",
                "records": 0,
                "unique_ids": 0,
                "queue_count": 0,
                "queue_records": 0,
                "unique_candidate_count": 0,
                "unique_candidate_ids": 0,
                "blank_document_id_count": 0,
                "duplicate_document_ids": [],
                "with_pdf_url": 0,
                "without_pdf_url": 0,
                "without_any_pdf_url_count": 0,
                "utf8_bytes": 0,
                "character_count_compatibility_alias": 0,
                "unicode_code_points": 0,
                "queue_writer_integrity_sync_pending_code_fix": True,
            },
            "latest_queue_integrity_check": {
                "checked_at_utc": "old",
                "records": 0,
                "unique_ids": 0,
                "queue_count": 0,
                "queue_records": 0,
                "unique_candidate_count": 0,
                "unique_candidate_ids": 0,
                "duplicate_document_ids": [],
                "with_pdf_url": 0,
                "without_pdf_url": 0,
                "utf8_bytes": 0,
                "character_count_compatibility_alias": 0,
                "unicode_code_points": 0,
            },
        }
        self.assertTrue(has_stale_unique_candidate_alias(queue))
        payload = serialize_queue(queue)
        parsed = json.loads(payload)
        actual_bytes = len(payload.encode("utf-8"))
        actual_code_points = len(payload)

        self.assertEqual(parsed["queue_count"], 3)
        self.assertEqual(parsed["unique_candidate_count"], 1)
        self.assertEqual(parsed["queue_with_pdf_url_count"], 1)
        self.assertEqual(parsed["queue_without_pdf_url_count"], 2)
        self.assertEqual(parsed["direct_pdf_url_count"], 1)
        self.assertEqual(parsed["candidate_pdf_url_count"], 1)
        self.assertEqual(parsed["candidate_only_pdf_url_count"], 1)
        self.assertEqual(parsed["no_pdf_url_count"], 1)
        self.assertEqual(parsed["queue_utf8_bytes"], actual_bytes)
        self.assertEqual(parsed["queue_character_count"], actual_bytes)

        for key in ("queue_integrity", "latest_queue_integrity_audit", "latest_queue_integrity_check"):
            audit = parsed[key]
            self.assertEqual(audit["records"], 3)
            self.assertEqual(audit["unique_ids"], 1)
            self.assertEqual(audit["queue_count"], 3)
            self.assertEqual(audit["queue_records"], 3)
            self.assertEqual(audit["unique_candidate_count"], 1)
            self.assertEqual(audit["unique_candidate_ids"], 1)
            self.assertEqual(audit["duplicate_ids"], 1)
            self.assertEqual(audit["direct_pdf_url_count"], 1)
            self.assertEqual(audit["candidate_pdf_url_count"], 1)
            self.assertEqual(audit["candidate_only_pdf_url_count"], 1)
            self.assertEqual(audit["no_pdf_url_count"], 1)
            self.assertEqual(audit["without_any_pdf_url_count"], 1)
            self.assertEqual(audit["utf8_bytes"], actual_bytes)
            self.assertEqual(audit["character_count_compatibility_alias"], actual_bytes)
            self.assertEqual(audit["serialized_utf8_bytes"], actual_bytes)
            self.assertEqual(audit["unicode_code_points"], actual_code_points)
            self.assertNotEqual(audit["checked_at_utc"], "old")
        self.assertFalse(parsed["queue_integrity"]["verified"])
        self.assertFalse(parsed["latest_queue_integrity_audit"]["queue_writer_integrity_sync_pending_code_fix"])
        self.assertFalse(has_stale_unique_candidate_alias(parsed))

    def test_legacy_without_any_pdf_url_alias_is_detected_and_refreshed(self):
        queue = {
            "documents": [
                {"document_id": "with-url", "pdf_url": "https://example.gov/one.pdf"},
                {"document_id": "without-url"},
            ],
            "latest_queue_integrity_audit": {
                "no_pdf_url_count": 1,
                "without_any_pdf_url_count": 0,
            },
        }
        self.assertTrue(has_stale_unique_candidate_alias(queue))
        parsed = json.loads(serialize_queue(queue))
        self.assertEqual(parsed["latest_queue_integrity_audit"]["no_pdf_url_count"], 1)
        self.assertEqual(parsed["latest_queue_integrity_audit"]["without_any_pdf_url_count"], 1)
        self.assertFalse(has_stale_unique_candidate_alias(parsed))


if __name__ == "__main__":
    unittest.main()
