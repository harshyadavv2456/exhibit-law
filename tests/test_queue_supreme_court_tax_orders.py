import unittest

from scripts.queue_supreme_court_tax_orders import (
    merge_candidates,
    parse_tax_order_links,
    parse_tax_order_rows,
    summary_mapping,
)


class SupremeCourtTaxOrderDiscoveryTests(unittest.TestCase):
    def test_summary_mapping_accepts_objects_and_legacy_json_strings(self):
        expected = {"checked_at_utc": "2026-11-20T13:10:18Z"}
        self.assertEqual(summary_mapping(expected), expected)
        self.assertEqual(
            summary_mapping('{"checked_at_utc":"2026-11-20T13:10:18Z"}'),
            expected,
        )

    def test_summary_mapping_safely_rejects_invalid_and_non_object_values(self):
        for value in (None, "", "not-json", "[]", 123):
            with self.subTest(value=value):
                self.assertEqual(summary_mapping(value), {})

    def setUp(self):
        self.html = """
        <html><body>
          <a href="/view-pdf/?diary_no=431702026&amp;from=latest_judgements_order&amp;order_date=2026-10-26&amp;type=o">
            COMMISSIONER OF INCOME TAX (INTERNATIONAL TAXATION) 2 VS. GENPACT CONSULTING (SINGAPORE) PTE LTD
            - Diary Number 43170 / 2026 - 26-Oct-2026 (Uploaded On 26-10-2026 16:39:29)
          </a>
          <a href="/view-pdf/?diary_no=123452026&amp;from=latest_judgements_order&amp;order_date=2026-10-26&amp;type=o">
            RAM AGYA VS. UNION OF INDIA - Diary Number 12345 / 2026 - 26-Oct-2026 (Uploaded On 26-10-2026 16:40:00)
          </a>
        </body></html>
        """

    def test_only_tax_related_official_viewer_is_queued(self):
        items = parse_tax_order_links(
            self.html,
            "2026-10-26T14:37:47Z",
            "2026-10-26T15:20:00Z",
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["diary_number"], "43170/2026")
        self.assertEqual(item["publication_date"], "2026-10-26")
        self.assertEqual(item["pdf_url"], "")
        self.assertEqual(
            item["source_page_url"],
            "https://www.sci.gov.in/view-pdf/?diary_no=431702026&from=latest_judgements_order&order_date=2026-10-26&type=o",
        )
        # The 26-Oct listing is inside the 48-hour catch-up window, although it predates previous_check.
        self.assertEqual(item["priority"], "recent-official-release")

    def test_upload_after_previous_check_is_prioritized_as_recent(self):
        items = parse_tax_order_links(
            self.html,
            "2026-10-26T10:00:00Z",
            "2026-10-26T15:20:00Z",
        )
        self.assertEqual(items[0]["priority"], "recent-official-release")

    def test_madras_race_club_tax_case_is_queued_from_official_docket_context(self):
        html = """
        <html><body>
          <a href="/view-pdf/?diary_no=334232024&amp;from=latest_judgements_order&amp;order_date=2026-11-06&amp;type=o">
            MADRAS RACE CLUB VS. UNION OF INDIA
            - Diary Number 33423 / 2024 - 06-Nov-2026 (Uploaded On 06-11-2026 17:23:19)
          </a>
        </body></html>
        """
        items = parse_tax_order_links(
            html,
            "2026-11-06T12:39:52Z",
            "2026-11-06T14:31:21Z",
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["document_id"], "sc-order-diary-33423-2024-2026-11-06")
        self.assertEqual(item["case_number"], "")
        self.assertEqual(item["priority"], "recent-official-release")
        self.assertEqual(item["listing_uploaded_at_utc"], "2026-11-06T11:53:19Z")
        self.assertEqual(item["tax_relevance_status"], "official_sci_cause_list_confirms_connected_tax_case_context; exact_diary_mapping_and_order_body_pending")
        self.assertEqual(item["case_specific_source_urls"], ["https://api.sci.gov.in/jonew/cl/2025-05-07/M_J_2.pdf"])
        self.assertEqual(item["pdf_url"], "")
        self.assertFalse(item["official_pdf_binary_verified"])
        queue = {"documents": []}
        manifest = {"documents": []}
        self.assertEqual(merge_candidates(queue, manifest, items), (1, 0))
        self.assertEqual(merge_candidates(queue, manifest, items), (0, 0))
        self.assertEqual(len(queue["documents"]), 1)

    def test_merge_repairs_party_name_misparsed_as_case_number(self):
        html = """
        <html><body>
          <a href="/view-pdf/?diary_no=334232024&amp;from=latest_judgements_order&amp;order_date=2026-11-06&amp;type=o">
            MADRAS RACE CLUB VS. UNION OF INDIA
            - Diary Number 33423 / 2024 - 06-Nov-2026 (Uploaded On 06-11-2026 17:23:19)
          </a>
        </body></html>
        """
        items = parse_tax_order_links(
            html,
            "2026-11-06T12:39:52Z",
            "2026-11-06T14:31:21Z",
        )
        self.assertEqual(items[0]["case_number"], "")
        malformed = dict(items[0])
        malformed["case_number"] = "MADRAS"
        malformed["identity_terms"] = [*items[0]["identity_terms"], "MADRAS"]
        queue = {"documents": [malformed]}
        manifest = {"documents": []}
        self.assertEqual(merge_candidates(queue, manifest, items), (0, 1))
        self.assertNotIn("case_number", queue["documents"][0])
        self.assertEqual(queue["documents"][0]["identity_terms"], items[0]["identity_terms"])

    def test_merge_is_idempotent(self):
        items = parse_tax_order_links(
            self.html,
            "2026-10-26T14:37:47Z",
            "2026-10-26T15:20:00Z",
        )
        queue = {"documents": []}
        manifest = {"documents": []}
        added, enriched = merge_candidates(queue, manifest, items)
        self.assertEqual((added, enriched), (1, 0))
        added_again, enriched_again = merge_candidates(queue, manifest, items)
        self.assertEqual((added_again, enriched_again), (0, 0))
        self.assertEqual(len(queue["documents"]), 1)
        self.assertEqual(queue["documents"][0]["pdf_url"], "")



    def test_homepage_discovers_new_customs_order_and_historical_sales_tax_judgment(self):
        homepage_html = """
        <html><body>
          <a href="/view-pdf/?diary_no=612122026&amp;from=latest_judgements_order&amp;order_date=2026-11-05&amp;type=o">
            GX INDIA PVT. LTD VS. PRINCIPAL COMMISSIONER OF CUSTOMS
            - Diary Number 61212 / 2026 - 05-Nov-2026 (Uploaded On 06-11-2026 19:17:50)
          </a>
          <a href="/view-pdf/?diary_no=718521994&amp;from=latest_judgements_order&amp;order_date=2026-11-04&amp;type=j">
            ARJUN FLOUR MILLS VS. THE STATE OF ODISHA FINANCE DEPARTMENT SECRETARY
            - C.A. No. 8763/1994 - Diary Number 71852 / 1994 - 04-Nov-2026 (Uploaded On 04-11-2026 20:21:38)
          </a>
        </body></html>
        """
        items = parse_tax_order_links(
            homepage_html,
            "2026-11-06T12:39:52Z",
            "2026-11-06T14:05:07Z",
            source_url="https://www.sci.gov.in/",
        )
        self.assertEqual(len(items), 2)
        by_id = {item["document_id"]: item for item in items}
        gx = by_id["sc-order-diary-61212-2026-2026-11-05"]
        arjun = by_id["sc-judgment-diary-71852-1994-2026-11-04"]
        self.assertEqual(gx["priority"], "recent-official-release")
        self.assertEqual(gx["listing_uploaded_at_utc"], "2026-11-06T13:47:50Z")
        self.assertEqual(gx["pdf_url"], "")
        self.assertEqual(gx["document_class"], "court-order-pending-classification")
        self.assertEqual(arjun["priority"], "recent-official-release")
        self.assertTrue(arjun["is_historical_reference"])
        self.assertEqual(arjun["listing_uploaded_at_utc"], "2026-11-04T14:51:38Z")
        self.assertEqual(arjun["document_class"], "court-judgment-pending-classification")
        self.assertEqual(arjun["pdf_url"], "")
        self.assertTrue(arjun["source_page_url"].startswith("https://www.sci.gov.in/view-pdf/"))


    def test_tax_recovery_officer_case_is_discovered_from_official_listing(self):
        html = """
        <html><body>
          <a href="/view-pdf/?diary_no=580202026&amp;from=latest_judgements_order&amp;order_date=2026-11-05&amp;type=o">
            THE TAX RECOVERY OFFICER VS. JSR INFRA PROJECTS PVT. LTD.
            - Diary Number 58020 / 2026 - 05-Nov-2026 (Uploaded On 06-11-2026 16:49:55)
          </a>
        </body></html>
        """
        items = parse_tax_order_links(
            html,
            "2026-11-07T02:36:15Z",
            "2026-11-07T03:04:00Z",
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["document_id"], "sc-order-diary-58020-2026-2026-11-05")
        self.assertEqual(item["diary_number"], "58020/2026")
        self.assertEqual(item["publication_date"], "2026-11-05")
        self.assertEqual(item["listing_uploaded_at_utc"], "2026-11-06T11:19:55Z")
        self.assertEqual(item["priority"], "recent-official-release")
        self.assertEqual(item["pdf_url"], "")
        self.assertFalse(item["official_pdf_binary_verified"])
        self.assertEqual(
            item["source_page_url"],
            "https://www.sci.gov.in/view-pdf/?diary_no=580202026&from=latest_judgements_order&order_date=2026-11-05&type=o",
        )
        queue = {"documents": []}
        manifest = {"documents": []}
        self.assertEqual(merge_candidates(queue, manifest, items), (1, 0))
        self.assertEqual(merge_candidates(queue, manifest, items), (0, 0))
        self.assertEqual(len(queue["documents"]), 1)



    def test_unlinked_tax_recovery_order_row_is_queued_without_fabricated_viewer_url(self):
        html = """
        <table>
          <tr>
            <td>THE TAX RECOVERY OFFICER VS. JSR INFRA PROJECTS PVT. LTD.</td>
            <td>Diary Number 58020 / 2026 - 05-Nov-2026 (Uploaded On 06-11-2026 16:49:55)</td>
          </tr>
        </table>
        """
        items = parse_tax_order_rows(
            html,
            "2026-11-07T02:36:15Z",
            "2026-11-07T03:11:57Z",
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["document_id"], "sc-order-diary-58020-2026-2026-11-05")
        self.assertEqual(item["diary_number"], "58020/2026")
        self.assertEqual(item["publication_date"], "2026-11-05")
        self.assertEqual(item["listing_uploaded_at_utc"], "2026-11-06T11:19:55Z")
        self.assertEqual(item["priority"], "recent-official-release")
        self.assertEqual(item["pdf_url"], "")
        self.assertFalse(item["official_pdf_binary_verified"])
        self.assertEqual(item["source_page_url"], "https://www.sci.gov.in/latest-orders/")
        self.assertEqual(item["source_resolution_status"], "official_latest_orders_unlinked_table_row_direct_pdf_unresolved")
        queue = {"documents": []}
        manifest = {"documents": []}
        self.assertEqual(merge_candidates(queue, manifest, items), (1, 0))
        self.assertEqual(merge_candidates(queue, manifest, items), (0, 0))
        self.assertEqual(len(queue["documents"]), 1)

    def test_unlinked_row_parser_ignores_rows_with_links_and_non_tax_rows(self):
        html = """
        <table>
          <tr><td><a href="/view-pdf/?diary_no=580202026&amp;from=latest_judgements_order&amp;order_date=2026-11-05&amp;type=o">THE TAX RECOVERY OFFICER VS. JSR INFRA PROJECTS PVT. LTD. - Diary Number 58020 / 2026 - 05-Nov-2026 (Uploaded On 06-11-2026 16:49:55)</a></td></tr>
          <tr><td>THE STATE OF MADHYA PRADESH VS. SOME PARTY - Diary Number 11111 / 2026 - 05-Nov-2026 (Uploaded On 06-11-2026 16:49:55)</td></tr>
        </table>
        """
        self.assertEqual(
            parse_tax_order_rows(html, "2026-11-07T02:36:15Z", "2026-11-07T03:11:57Z"),
            [],
        )






    def test_sterling_and_wilson_gst_judgment_is_queued_as_pending_official_pdf(self):
        html = """
        <html><body>
          <a href="/view-pdf/?diary_no=436312025&amp;from=latest_judgements_order&amp;order_date=2026-11-16&amp;type=j">
            M/S STERLING AND WILSON PVT LTD VS. UNION OF INDIA
            - C.A. No. 14228/2026 - Diary Number 43631 / 2025 - 16-Nov-2026 (Uploaded On 16-11-2026 18:29:09)
          </a>
        </body></html>
        """
        items = parse_tax_order_links(
            html,
            "2026-11-16T22:06:00Z",
            "2026-11-17T00:10:00Z",
        )
        self.assertEqual(len(items), 1)
        item = items[0]
        self.assertEqual(item["document_id"], "sc-judgment-diary-43631-2025-2026-11-16")
        self.assertEqual(item["case_number"], "C.A. No. 14228/2026")
        self.assertEqual(item["priority"], "recent-official-release")
        self.assertEqual(item["pdf_url"], "")
        self.assertEqual(
            item["candidate_pdf_url"],
            "https://api.sci.gov.in/supremecourt/2025/43631/43631_2025_7_1501_75985_Judgement_16-Nov-2026.pdf",
        )
        self.assertTrue(item["official_pdf_url_resolved"])
        self.assertFalse(item["official_pdf_binary_verified"])
        self.assertFalse(item["actual_pdf_binary_downloaded"])
        self.assertFalse(item["pdf_signature_verified"])
        self.assertTrue(item["first_page_identity_observed"])
        self.assertFalse(item["first_page_identity_verified"])
        self.assertEqual(item["neutral_citation"], "2026 INSC 1222")
        self.assertTrue(item["substantive_judgment_verified"])
        self.assertEqual(item["collection_permission_status"], "public_reproduction_licence")
        self.assertTrue(item["permission_granted"])
        self.assertEqual(item["third_party_copyright_review_status"], "pending_item_level_review")
        self.assertFalse(item["item_level_reproduction_cleared"])
        self.assertEqual(item["document_class"], "court-judgment-pending-classification")
        self.assertEqual(
            item["tax_relevance_status"],
            "official_supreme_court_judgment_body_confirms_gst_dispute_raw_binary_pending",
        )
        self.assertIn("70:30", item["legal_status_note"])
        self.assertIn("raw binary", item["legal_status_note"])
        self.assertEqual(
            item["source_page_url"],
            "https://www.sci.gov.in/view-pdf/?diary_no=436312025&from=latest_judgements_order&order_date=2026-11-16&type=j",
        )
        self.assertEqual(
            item["secondary_discovery_source_urls"],
            ["https://vidhipandit.com/case/sc-2026-insc-1222"],
        )
        queue = {"documents": []}
        manifest = {"documents": []}
        self.assertEqual(merge_candidates(queue, manifest, items), (1, 0))
        self.assertEqual(merge_candidates(queue, manifest, items), (0, 0))
        self.assertEqual(len(queue["documents"]), 1)


if __name__ == "__main__":
    unittest.main()
