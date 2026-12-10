import json
import re
import unittest

from scripts import verify_priority_lfs as verify


class PriorityLfsRecheckTests(unittest.TestCase):
    def test_only_explicit_rechecks_are_pending(self):
        queue = {"documents": [
            {"document_id": "a", "recheck": True},
            {"document_id": "b", "recheck": False},
            {"document_id": "c"},
        ]}
        self.assertEqual(set(verify.explicit_recheck_items(queue)), {"a"})

    def test_downloaded_record_is_demoted_and_positive_identity_flag_cleared(self):
        record = {"document_id": "a", "status": "downloaded", "first_page_identity_verified": True}
        item = {"recheck_reason": "First-page identity did not match."}
        changed = verify.demote_for_recheck(record, item, "2026-10-24T16:50:42Z")
        self.assertTrue(changed)
        self.assertEqual(record["status"], "pending_identity_verification")
        self.assertFalse(record["first_page_identity_verified"])
        self.assertEqual(record["identity_verification_status"], "pending_identity_verification")
        self.assertTrue(record["identity_recheck_required"])
        self.assertEqual(record["identity_recheck_queued_at_utc"], "2026-10-24T16:50:42Z")
        self.assertIn("First-page identity", record["verification_note"])

    def test_pending_record_with_stale_true_identity_flag_is_cleared(self):
        record = {"document_id": "a", "status": "pending_identity_verification", "first_page_identity_verified": True}
        item = {"recheck_reason": "Identity mismatch remains unresolved."}
        self.assertTrue(verify.demote_for_recheck(record, item, "2026-10-24T16:50:42Z"))
        self.assertFalse(record["first_page_identity_verified"])
        self.assertEqual(record["identity_verification_status"], "pending_identity_verification")

    def test_consistent_pending_record_is_not_rewritten(self):
        record = {
            "document_id": "a",
            "status": "pending_identity_verification",
            "first_page_identity_verified": False,
            "identity_verification_status": "pending_identity_verification",
            "identity_recheck_required": True,
            "identity_recheck_queued_at_utc": "2026-10-24T16:50:42Z",
            "verification_note": "Still pending.",
        }
        item = {"recheck_reason": "Still pending."}
        self.assertFalse(verify.demote_for_recheck(record, item, "2026-10-24T16:50:42Z"))
        self.assertEqual(record["status"], "pending_identity_verification")

    def test_missing_record_is_not_fabricated(self):
        self.assertFalse(verify.demote_for_recheck(None, {"recheck_reason": "Missing."}, "2026-10-24T16:41:01Z"))

    def test_recent_gazette_issue_identity_is_separate_from_subject_mapping(self):
        cases = {
            "egazette-cg-dl-e-30102026-277530-tariff-value-candidate": "CG-DL-E-30102026-277530",
            "egazette-cg-dl-e-31102026-277559-central-excise-notifications-candidate": "CG-DL-E-31102026-277559 Central Excise Notifications",
            "egazette-cg-dl-e-28102026-277478-tds-tcs-exemption-candidate": "CG-DL-E-28102026-277478",
        }
        for document_id, sample in cases.items():
            config = verify.TARGETS[document_id]
            self.assertEqual(config["official_hosts"], ["egazette.gov.in"])
            self.assertTrue(verify.identity_matches(verify.normalized(sample), config["groups"]))
            self.assertIn("issue-level", config["label"].lower())
        tariff = verify.TARGETS["egazette-cg-dl-e-30102026-277530-tariff-value-candidate"]
        self.assertEqual(tariff["groups"], [["277530"]])
        self.assertTrue(tariff["document_groups"])
        self.assertFalse(verify.identity_matches("CG-DL-E-30102026-277530", tariff["document_groups"]))
        tariff_text = "Notification No. 89/2026-Customs (N.T.) S.O. 5914(E) tariff value"
        self.assertTrue(verify.identity_matches(tariff_text, tariff["document_groups"]))

    def test_gazette_277478_full_text_maps_notification_138(self):
        config = verify.TARGETS["egazette-cg-dl-e-28102026-277478-tds-tcs-exemption-candidate"]
        self.assertEqual(config["groups"], [["277478"]])
        full_text = "Notification No. 138/2026 S.O. 5855(E) International Rice Research Institute IRRI"
        self.assertTrue(verify.identity_matches(full_text, config["document_groups"]))

    def test_mauritius_2026_protocol_requires_full_document_mapping_and_effective_date(self):
        config = verify.TARGETS["cbdt-notification-so-5611e-2026-india-mauritius-protocol"]
        self.assertTrue(config["document_mapping_required"])
        full_text = "S.O. 5611(E) sub-section (1) of section 159 of the Income-tax Act, 2025 Protocol amending the Convention Article 27B 10th day of August, 2026 7th day of March in the year 2024"
        self.assertTrue(verify.identity_matches(full_text, config["document_groups"]))
        self.assertEqual(config["verified_metadata"]["effective_date"], "2026-08-10")
        record = {"title":"old title","document_type":"notification-dtaa","legal_status_note":"old s.90 note","effective_date":""}
        changed = verify.apply_verified_metadata_labels(record, config, True)
        self.assertIn("effective_date", changed)
        self.assertEqual(record["effective_date"], "2026-08-10")
        self.assertEqual(verify.apply_verified_metadata_labels(record, config, False), [])


    def test_brazil_2026_protocol_requires_full_document_mapping_and_sets_dates_only_after_match(self):
        config = verify.TARGETS["cbdt-notification-39-2026-india-brazil-protocol"]
        self.assertTrue(config["document_mapping_required"])
        first_page = "MINISTRY OF FINANCE NOTIFICATION New Delhi the 30th March 2026 S.O. 1647(E) Brazil"
        self.assertTrue(verify.identity_matches(verify.normalized(first_page), config["groups"]))
        full_text = (
            "No. 39/2026 Protocol amending the Convention signed at Brasilia on the 24th August, 2022 "
            "date of entry into force is the 18th October, 2025 Article 22 paragraph 2 "
            "first day of April immediately following the calendar year in which the Amending Protocol enters into force"
        )
        self.assertTrue(verify.identity_matches(full_text, config["document_groups"]))
        record = {"title":"old title","document_type":"notification-dtaa","legal_status_note":"old note","effective_date":""}
        changed = verify.apply_verified_metadata_labels(record, config, True)
        self.assertEqual(record["effective_date"], "2026-04-01")
        self.assertEqual(record["protocol_signed_date"], "2022-08-24")
        self.assertEqual(record["entry_into_force_date"], "2025-10-18")
        self.assertIn("effective_date_basis", changed)
        self.assertEqual(verify.apply_verified_metadata_labels(record, config, False), [])

    def test_finance_act_identity_matches_official_title_layout(self):
        first_page = verify.normalized("THE FINANCE ACT, 2025 No. 7 OF 2025")
        groups = verify.TARGETS["finance-act-2025-enacted-gazette"]["groups"]
        self.assertTrue(verify.identity_matches(first_page, groups))


    def test_277559_constituent_mapping_is_pending_when_groups_are_not_configured(self):
        document_id = "egazette-cg-dl-e-31102026-277559-central-excise-notifications-candidate"
        config = verify.TARGETS[document_id]
        self.assertTrue(config["document_mapping_required"])
        self.assertFalse(config.get("document_groups"))
        self.assertEqual(verify.document_identity_status(None, config), "pending_not_configured")
        self.assertTrue(verify.document_mapping_is_pending(None, config))
        self.assertEqual(verify.document_identity_status(False, config), "pending")
        self.assertTrue(verify.document_mapping_is_pending(False, config))
        self.assertEqual(verify.document_identity_status(True, config), "verified")
        self.assertFalse(verify.document_mapping_is_pending(True, config))

    def test_unconfigured_optional_constituent_mapping_is_not_counted_pending(self):
        self.assertEqual(verify.document_identity_status(None, {}), "not_configured")
        self.assertFalse(verify.document_mapping_is_pending(None, {}))

    def test_full_document_verified_gazette_targets_reconcile_descriptive_labels(self):
        cases = [
            ("egazette-cg-dl-e-28102026-277478-tds-tcs-exemption-candidate", "Notification No. 138/2026", "CBDT notification"),
            ("egazette-cg-dl-e-30102026-277530-tariff-value-candidate", "Notification No. 89/2026-Customs (N.T.)", "Customs tariff-value notification"),
        ]
        for document_id, title_fragment, type_fragment in cases:
            with self.subTest(document_id=document_id):
                config = verify.TARGETS[document_id]
                record = {"title": "old pending title", "document_type": "Official Gazette catalogue candidate", "legal_status_note": "old pending note"}
                changed = verify.apply_verified_metadata_labels(record, config, True)
                self.assertIn("title", changed)
                self.assertIn("document_type", changed)
                self.assertIn(title_fragment, record["title"])
                self.assertIn(type_fragment, record["document_type"])
                self.assertNotEqual(record["legal_status_note"], "old pending note")
                self.assertEqual(verify.apply_verified_metadata_labels(record, config, False), [])

    def test_issue_level_metadata_label_keeps_constituent_mapping_pending(self):
        document_id = "egazette-cg-dl-e-31102026-277559-central-excise-notifications-candidate"
        config = verify.TARGETS[document_id]
        record = {"title": "old pending title", "document_type": "Official Gazette catalogue candidate", "legal_status_note": "old pending note"}
        changed = verify.apply_verified_metadata_labels(record, config, None)
        self.assertIn("title", changed)
        self.assertIn("document_type", changed)
        self.assertIn("issue identity verified", record["title"])
        self.assertIn("constituent mapping pending", record["title"])
        self.assertIn("not independently mapped", record["document_type"])
        self.assertNotIn("Notification 55/2026", record["title"])
        self.assertEqual(verify.apply_verified_metadata_labels(record, config, False), [])


    def test_every_downloaded_priority_target_is_materialized_by_the_lfs_pull_step(self):
        workflow_path = verify.ROOT / ".github" / "workflows" / "ingest-official-pdfs.yml"
        workflow = workflow_path.read_text(encoding="utf-8")
        match = re.search(r'git lfs pull --include="([^"]+)"', workflow)
        self.assertIsNotNone(match, "priority LFS pull include list is missing")
        included_paths = set(match.group(1).split(","))
        manifest = json.loads(verify.MANIFEST.read_text(encoding="utf-8"))
        records = {
            item.get("document_id"): item
            for item in manifest.get("documents", [])
            if isinstance(item, dict)
        }
        for document_id in verify.TARGETS:
            record = records.get(document_id)
            if record and record.get("status") == "downloaded":
                self.assertIn(
                    record.get("path"),
                    included_paths,
                    f"{document_id} is verified by the priority audit but is not materialized by git lfs pull",
                )


    def test_notification_139_2026_is_in_priority_audit_and_first_page_identity(self):
        config = verify.TARGETS["incometax-notification-no-139-2026-4b14f8d1"]
        self.assertEqual(config["official_hosts"], ["incometax.gov.in"])
        first_page = verify.normalized(
            "THE GAZETTE OF INDIA EXTRAORDINARY MINISTRY OF FINANCE "
            "G.S.R. 961(E) Income-tax (Eighth Amendment) Rules, 2026"
        )
        self.assertTrue(verify.identity_matches(first_page, config["groups"]))

    def test_hsns_notification_03_2026_separates_gazette_leaf_and_instrument_identity(self):
        config = verify.TARGETS["cbic-hsns-notification-03-2026-gsr-381e-20260520"]
        self.assertEqual(config["official_hosts"], ["cbic-gst.gov.in"])
        self.assertTrue(config["document_mapping_required"])
        first_page = verify.normalized("CG-DL-E-20052026-272740")
        full_document = verify.normalized(
            "No. 03/2026 - HSNS Cess G.S.R. 381(E) "
            "Health Security se National Security Cess "
            "Second Amendment Rules, 2026"
        )
        self.assertTrue(verify.identity_matches(first_page, config["groups"]))
        self.assertTrue(verify.identity_matches(full_document, config["document_groups"]))

if __name__ == "__main__":
    unittest.main()
