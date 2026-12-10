import unittest
from datetime import datetime, timezone
from scripts import refresh_egazette_live_discovery as gazette
from scripts import queue_gazette_backfill as backfill

class GazetteDiscoveryTests(unittest.TestCase):
    def test_explicit_official_pdf_href_is_extracted(self):
        html="""<table><tr><td>Ministry of Finance</td><td>Income-tax Rules amendment</td><td>30-Oct-2026</td><td>CG-DL-E-30102026-277540</td><td><a href="/WriteReadData/2026/277540.pdf">PDF</a></td></tr></table>"""
        rows=gazette.parse_gazette_rows(html)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]["pdf_url"],"https://egazette.gov.in/WriteReadData/2026/277540.pdf")
        c=gazette.candidate_from_row(rows[0],"2026-10-31T04:06:44Z")
        self.assertTrue(c["official_pdf_url_resolved"])
        self.assertFalse(c["direct_pdf_binary_verified"])
        self.assertEqual(c["effective_date"],"")
    def test_off_domain_and_non_pdf_links_are_rejected(self):
        html="""<table><tr><td>Ministry</td><td>Tax</td><td>30-Oct-2026</td><td>CG-DL-E-30102026-277540</td><td><a href="https://example.com/x.pdf">PDF</a></td></tr><tr><td>Ministry</td><td>Tax</td><td>30-Oct-2026</td><td>CG-DL-E-30102026-277541</td><td><a href="/ViewPDF.aspx?id=1">PDF</a></td></tr></table>"""
        rows=gazette.parse_gazette_rows(html)
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[0]["pdf_url"],"")
        self.assertEqual(rows[1]["pdf_url"],"")
    def test_manual_cooldown_expires(self):
        q={"manual_source_cooldowns":{"egazette.gov.in":{"until_utc":"2026-11-01T03:35:00Z","reason":"strict TLS"}}}
        self.assertIsNotNone(gazette.active_manual_source_cooldown(q,datetime(2026,10,31,4,6,tzinfo=timezone.utc)))
        self.assertIsNone(gazette.active_manual_source_cooldown(q,datetime(2026,11,1,4,0,tzinfo=timezone.utc)))

    def test_weekly_multi_subject_issue_is_scope_review_only(self):
        html="""<table><tr><td>This Gazette may contains Multiple Ministries</td><td>This Gazette may contains Multiple Subjects</td><td>02-Nov-2026</td><td>CG-DL-W-02112026-277581</td><td>1.82 MB</td></tr></table>"""
        rows=gazette.parse_gazette_rows(html)
        self.assertEqual(len(rows),1)
        self.assertTrue(gazette.is_weekly_issue_row(rows[0]))
        self.assertTrue(gazette.is_relevant_row(rows[0]))
        candidate=gazette.candidate_from_row(rows[0],"2026-11-02T12:07:00Z")
        self.assertEqual(candidate["document_class"],"official-weekly-gazette-issue-candidate-pending-scope-review")
        self.assertEqual(candidate["category"],"unclassified")
        self.assertEqual(candidate["priority"],"scope-review")
        self.assertEqual(candidate["publication_date"],"2026-11-02")
        self.assertEqual(candidate["issue_date"],"")
        self.assertEqual(candidate["pdf_url"],"")
        self.assertFalse(candidate["instrument_identity_verified"])
        self.assertFalse(candidate["direct_pdf_binary_verified"])
        self.assertEqual(candidate["collection_permission"],"terms_review_pending")

    def test_weekly_issue_candidate_is_deduplicated_by_gazette_id(self):
        html="""<table><tr><td>This Gazette may contains Multiple Ministries</td><td>This Gazette may contains Multiple Subjects</td><td>02-Nov-2026</td><td>CG-DL-W-02112026-277581</td><td>1.82 MB</td></tr></table>"""
        rows=gazette.parse_gazette_rows(html)
        candidate=gazette.candidate_from_row(rows[0],"2026-11-02T12:07:00Z")
        added,stats=gazette.select_new_candidates(rows,[candidate],[], "2026-11-02T12:07:00Z")
        self.assertEqual(added,[])
        self.assertEqual(stats["skipped_already_queued"],1)
        self.assertEqual(stats["new_candidates"],0)

    def test_existing_gazette_candidate_is_enriched_without_claiming_binary_or_permission(self):
        existing={
            "document_id":"egazette-cg-dl-e-18112026-278035",
            "gazette_id":"CG-DL-E-18112026-278035",
            "document_class":"official-gazette-candidate-pending-identity",
            "collection_permission":"terms_review_pending",
        }
        row={
            "title":"Corrigenda to CGST Amendment rules 2026 dated 26 October 2026",
            "publisher":"Ministry of Finance / CBIC",
            "document_type":"CGST (Amendment) Rules, 2026 corrigendum",
            "document_class":"official-corrigendum",
            "category":"gst",
            "publication_date":"2026-11-18",
            "publication_date_verified":True,
            "issue_date":"2026-11-18",
            "effective_date":"",
            "pdf_url":"https://egazette.gov.in/WriteReadData/2026/278035.pdf",
            "source_page_url":"https://egazette.gov.in/",
            "primary_source_verified":True,
            "official_listing_verified":True,
            "official_pdf_url_resolved":True,
            "collection_permission":"terms_review_pending",
            "collection_permission_note":"Copyright review pending.",
            "identity_terms":["CG-DL-E-18112026-278035","G.S.R. 1001(E)"],
            "is_historical_reference":False,
            "priority":"high",
            "legal_status_note":"Corrigendum; no separate effective date stated.",
            "publication_date_evidence":"Official PDF text identifies Gazette ID and date.",
            "publication_time_status":"Exact posting time unavailable.",
            "source_resolution_status":"official_pdf_url_resolved_binary_pending_terms_review",
            "recheck_reason":"Verify raw binary, final URL, signature, bytes, hash and rights.",
            "scope_review_required":False,
        }
        self.assertTrue(backfill.enrich_existing_candidate(existing,row))
        self.assertEqual(existing["pdf_url"],row["pdf_url"])
        self.assertEqual(existing["document_class"],"official-corrigendum")
        self.assertEqual(existing["collection_permission"],"terms_review_pending")
        self.assertFalse(existing["permission_granted"])
        self.assertFalse(existing["instrument_identity_verified"])
        self.assertFalse(existing["direct_pdf_binary_verified"])
        self.assertEqual(existing["effective_date"],"")

    def test_generic_unclassified_title_does_not_suppress_distinct_gazette_id(self):
        archived_text = [backfill.norm("CG-DL-E-29062026-273926 Tariff value notification")]
        self.assertFalse(
            backfill.archived_title_duplicate(
                "Tariff Value Notification", archived_text, "unclassified_recent"
            )
        )
        distinctive = "Notification under section 10(46) of the Income-tax Act in case of Example Board"
        self.assertTrue(
            backfill.archived_title_duplicate(
                distinctive, [backfill.norm(distinctive)], "cbdt"
            )
        )

    def test_completed_gazette_record_is_never_downgraded_by_enrichment(self):
        existing={
            "status":"downloaded",
            "path":"documents/official/gst/example.pdf",
            "bytes":123,
            "sha256":"a"*64,
            "gazette_id":"CG-DL-E-18112026-278035",
        }
        row={"pdf_url":"https://egazette.gov.in/WriteReadData/2026/278035.pdf"}
        self.assertFalse(backfill.enrich_existing_candidate(existing,row))
        self.assertNotIn("pdf_url",existing)

    def test_enrichment_preserves_previously_granted_reproduction_permission(self):
        existing={
            "gazette_id":"CG-DL-E-18112026-278035",
            "permission_granted":True,
            "collection_permission":"permission_granted",
            "collection_permission_note":"Approved for this document.",
        }
        row={
            "pdf_url":"https://egazette.gov.in/WriteReadData/2026/278035.pdf",
            "collection_permission":"terms_review_pending",
            "collection_permission_note":"Generic Gazette rights note.",
        }
        self.assertTrue(backfill.enrich_existing_candidate(existing,row))
        self.assertTrue(existing["permission_granted"])
        self.assertEqual(existing["collection_permission"],"permission_granted")
        self.assertEqual(existing["collection_permission_note"],"Approved for this document.")

if __name__=="__main__":
    unittest.main()
