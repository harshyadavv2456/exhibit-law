from __future__ import annotations

import json
import ssl
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.refresh_egazette_live_discovery import (
    candidate_from_row,
    is_relevant_row,
    parse_gazette_rows,
    strict_tls_context,
)
from scripts.reconcile_archive_metadata import reconcile


class LiveGazetteDiscoveryTests(unittest.TestCase):
    def test_parse_official_row_and_keep_media_unresolved(self):
        html = """
        <html><body><h2>Recent Extra Ordinary Gazettes</h2><table>
        <tr><td>Ministry of Finance</td><td>Exemption from Tax Deducted/Collected at Sour...</td>
        <td>28-Oct-2026</td><td>CG-DL-E-28102026-277478</td><td><input value="Input"></td><td>0.37 MB</td></tr>
        <tr><td>Ministry of Road Transport and Highways</td><td>Publication of notification under Section 3D</td>
        <td>28-Oct-2026</td><td>CG-DL-E-28102026-277475</td><td><input value="Input"></td><td>1.4 MB</td></tr>
        </table></body></html>
        """
        rows = parse_gazette_rows(html)
        self.assertEqual(len(rows), 2)
        tax_row = rows[0]
        self.assertEqual(tax_row["gazette_id"], "CG-DL-E-28102026-277478")
        self.assertEqual(tax_row["publication_date"], "2026-10-28")
        self.assertEqual(tax_row["displayed_size_label"], "0.37 MB")
        self.assertTrue(is_relevant_row(tax_row))
        self.assertFalse(is_relevant_row(rows[1]))
        candidate = candidate_from_row(tax_row, "2026-10-28T17:03:17Z")
        self.assertEqual(candidate["pdf_url"], "")
        self.assertEqual(candidate["effective_date"], "")
        self.assertEqual(candidate["source_resolution_status"], "official_catalogue_verified_direct_pdf_unresolved")
        self.assertEqual(candidate["identity_groups"], [])

    def test_tls_context_keeps_hostname_and_certificate_verification_enabled(self):
        context = strict_tls_context()
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        partial_chain = getattr(ssl, "VERIFY_X509_PARTIAL_CHAIN", 0)
        if partial_chain:
            self.assertEqual(context.verify_flags & partial_chain, 0)


class ArchiveMetadataReconciliationTests(unittest.TestCase):
    def _verified_record(self, document_id, path, size, digest, source_url, identity, **extra):
        record = {
            "document_id": document_id,
            "status": "downloaded",
            "path": path,
            "bytes": size,
            "sha256": digest,
            "media_verification": {
                "status": "verified",
                "actual_pdf_signature": "%PDF-",
                "actual_byte_count": size,
                "sha256": digest,
                "lfs_pointer_sha256": digest,
                "lfs_pointer_size_bytes": size,
                "first_page_identity": identity,
                "source_url": source_url,
                "final_url": source_url,
            },
        }
        record.update(extra)
        return record

    def _make_root(self, root: Path, orphan_pointer: bool = True, manifest_mentions_orphan: bool = False,
                   verified_media: bool = True):
        (root / "research").mkdir(parents=True)
        orphan = root / (
            "documents/official/gst/2026/"
            "cbic-circular-no-257-03-2026-gst-guidelines-for-gst-registration-applications-a9a6269ff667.pdf"
        )
        orphan.parent.mkdir(parents=True)
        if orphan_pointer:
            orphan.write_bytes(
                b"version https://git-lfs.github.com/spec/v1\n"
                b"oid sha256:8cae5f549f88e0e59a76f6862c0ce768762b729a915c5c19a19cfb4f373c3d29\n"
                b"size 100\n"
            )
        notification_137 = self._verified_record(
            "income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288",
            "documents/official/income-tax/2026/notification-137.pdf",
            2070763,
            "5" * 64,
            "https://egazette.gov.in/WriteReadData/2026/277288.pdf",
            "Gazette ID CG-DL-E-19102026-277288, Rule 281A/Form 173A",
            publication_date="2026-10-19",
        )
        notification_3 = self._verified_record(
            "dgit-systems-notification-3-2026-form-98-registration",
            "documents/official/notifications/income-tax/2026/notification-3-2026.pdf",
            929515,
            "3" * 64,
            "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-09/Notification-3-of-2026.pdf",
            "DGIT(Systems) Notification No. 3 of 2026, Form 98",
            publication_date="2026-09",
        )
        if not verified_media:
            notification_137.pop("media_verification", None)
            notification_3.pop("media_verification", None)
        docs = [notification_137, notification_3]
        if manifest_mentions_orphan:
            docs.append({
                "document_id": "circular-257",
                "status": "pending",
                "path": orphan.relative_to(root).as_posix(),
            })
        (root / "research/download-manifest.json").write_text(
            json.dumps({"updated_at_utc": "2026-10-28T13:09:03Z", "documents": docs}, indent=2) + "\n",
            encoding="utf-8",
        )
        (root / "research/source-registry.json").write_text(
            json.dumps({"documents": []}, indent=2) + "\n",
            encoding="utf-8",
        )
        return orphan

    def test_corrects_verified_dates_and_preserves_unmanifested_lfs_pointer_pending_identity_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            orphan = self._make_root(root)
            result = reconcile(root, now="2026-11-01T01:19:39Z")
            manifest = json.loads((root / "research/download-manifest.json").read_text(encoding="utf-8"))
            docs = {record["document_id"]: record for record in manifest["documents"]}
            notification_137 = docs["income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288"]
            notification_3 = docs["dgit-systems-notification-3-2026-form-98-registration"]
            self.assertEqual(notification_137["issue_date"], "2026-10-19")
            self.assertEqual(notification_137["publication_date"], "2026-10-19")
            self.assertEqual(notification_137["effective_date"], "2026-10-19")
            self.assertEqual(notification_137["effective_date_source_url"], "https://egazette.gov.in/WriteReadData/2026/277288.pdf")
            self.assertEqual(notification_3["issue_date"], "2026-09-15")
            self.assertEqual(notification_3["publication_date"], "2026-09-21")
            self.assertEqual(notification_3["effective_date"], "2026-09-15")
            self.assertEqual(notification_3["publication_date_source_url"], "https://www.incometax.gov.in/iec/foportal/latest-news")
            self.assertTrue(orphan.exists())
            self.assertIn("notification_137_issue_date", result["changes"])
            self.assertIn("notification_137_effective_date", result["changes"])
            self.assertIn("notification_3_issue_date", result["changes"])
            self.assertIn("notification_3_publication_date", result["changes"])
            self.assertIn("notification_3_effective_date", result["changes"])
            self.assertEqual(
                result["orphan_circular_257_pointer_status"],
                "unmanifested_lfs_pointer_pending_payload_identity_audit; left untouched",
            )
            self.assertNotIn("orphan_circular_257_lfs_pointer_removed", result["changes"])

    def test_does_not_reconcile_dates_without_full_pdf_and_lfs_verification(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            orphan = self._make_root(root, orphan_pointer=False, verified_media=False)
            orphan.write_bytes(b"%PDF-1.7\nreal PDF, manual identity audit required")
            result = reconcile(root, now="2026-11-01T01:19:39Z")
            manifest = json.loads((root / "research/download-manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["documents"][0].get("effective_date", ""), "")
            self.assertEqual(manifest["documents"][1].get("publication_date"), "2026-09")
            self.assertEqual(result["notification_137"]["status"], "target_record_not_fully_media_verified")
            self.assertEqual(result["notification_3"]["status"], "target_record_not_fully_media_verified")
            self.assertTrue(orphan.exists())
            self.assertEqual(result["changes"], [])

    def test_does_not_remove_pointer_referenced_by_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            orphan = self._make_root(root, manifest_mentions_orphan=True)
            result = reconcile(root, now="2026-11-01T01:19:39Z")
            self.assertTrue(orphan.exists())
            self.assertEqual(result["orphan_circular_257_pointer_status"], "referenced_by_manifest_or_registry; left untouched")

    def test_does_not_remove_real_pdf_signature(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            orphan = self._make_root(root, orphan_pointer=False)
            orphan.write_bytes(b"%PDF-1.7\nnot a complete test PDF")
            result = reconcile(root, now="2026-11-01T01:19:39Z")
            self.assertTrue(orphan.exists())
            self.assertEqual(
                result["orphan_circular_257_pointer_status"],
                "real_pdf_signature_found; left untouched for manual identity audit",
            )

    def test_rebase_retry_replays_metadata_reconciliation(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ingest-official-pdfs.yml").read_text(encoding="utf-8")
        loop_start = workflow.index("for attempt in 1 2 3; do")
        retry_start = workflow.index("git reset --hard origin/main", loop_start)
        retry_end = workflow.index("done", retry_start)
        retry_block = workflow[retry_start:retry_end]
        self.assertIn("python scripts/reconcile_archive_metadata.py", retry_block)


if __name__ == "__main__":
    unittest.main()
