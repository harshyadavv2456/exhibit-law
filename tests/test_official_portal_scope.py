import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import queue_official_portal_backfill as crawler


class VerifiedGSTCouncilScopeTests(unittest.TestCase):
    URLS = {
        "extension": "https://gstcouncil.gov.in/sites/default/files/2025-09/document-339.pdf",
        "consultant": "https://gstcouncil.gov.in/sites/default/files/2026-02/vacancy_circular_0.pdf",
        "under_secretary": "https://gstcouncil.gov.in/sites/default/files/2025-07/vacancy_circular_1_0.pdf",
        "uninspected": "https://gstcouncil.gov.in/sites/default/files/2026-08/vacancy-circular-and-procedure-guidelines-for-engangement_0.pdf",
    }

    def test_only_three_first_page_reviewed_urls_are_excluded(self):
        for label in ("extension", "consultant", "under_secretary"):
            with self.subTest(label=label):
                self.assertTrue(crawler.is_verified_non_tax_gstcouncil_url(self.URLS[label]))
        self.assertFalse(crawler.is_verified_non_tax_gstcouncil_url(self.URLS["uninspected"]))

    def test_queue_filter_keeps_inaccessible_candidate_pending(self):
        items = [
            {"document_id": label, "pdf_url": url}
            for label, url in self.URLS.items()
        ]
        kept, removed = crawler.remove_verified_non_tax_gstcouncil_items(items)
        self.assertEqual(
            {item["document_id"] for item in removed},
            {"extension", "consultant", "under_secretary"},
        )
        self.assertEqual([item["document_id"] for item in kept], ["uninspected"])

    def test_candidate_collection_does_not_drop_uninspected_url_by_title(self):
        url = self.URLS["uninspected"]
        candidate = crawler.collect_candidate(
            {
                "href": url,
                "text": "Download",
                "row_text": "Vacancy Circular to engage Consultant Grade-1 on contractual basis",
            },
            "https://gstcouncil.gov.in/press-release",
            "GST Council",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["pdf_url"], url)


    def test_uninspected_gstcouncil_document_is_scope_review_not_nonbinding_guidance(self):
        candidate = crawler.collect_candidate(
            {
                "href": self.URLS["uninspected"],
                "text": "Download",
                "row_text": "Vacancy Circular to engage Consultant Grade-1 on contractual basis",
            },
            "https://www.gstcouncil.gov.in/what-s-new?page=0",
            "What's New",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["document_class"], "scope-review")
        self.assertEqual(
            candidate["document_type"],
            "GST Council document (scope and legal status pending first-page review)",
        )
        self.assertFalse(candidate["permission_granted"])
        self.assertEqual(candidate["collection_permission_status"], "permission_required")

    def test_live_seeds_include_current_gstc_and_itd_guidance_catalogues(self):
        self.assertIn("https://www.gstcouncil.gov.in/what-s-new?page=0", crawler.LIVE_SEED_PAGES)
        self.assertIn(
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/Filing-your-Return/ITR%207-Post-processing-queries-FAQs",
            crawler.LIVE_SEED_PAGES,
        )

    def test_itd_itr7_faq_candidate_uses_public_reproduction_policy(self):
        candidate = crawler.collect_candidate(
            {
                "href": "https://www.incometax.gov.in/iec/foportal/sites/default/files/2023-11/FAQ-%20ITR%207_Post%20processing%20queries.pdf",
                "text": "FAQ- ITR 7_Post processing queries.pdf",
                "row_text": "FAQ- ITR 7_Post processing queries.pdf",
            },
            "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/Filing-your-Return/ITR%207-Post-processing-queries-FAQs",
            "ITR 7 - Post processing queries - FAQs",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["document_class"], "guidance")
        self.assertTrue(candidate["permission_granted"])
        self.assertEqual(candidate["permission_basis"], "public_reproduction_licence")

class ArchivedQueueDedupTests(unittest.TestCase):
    def test_canonical_url_deduplicates_encoded_spaces_and_parentheses(self):
        encoded = "https://dgtr.gov.in/sites/default/files/2026-10/NCV%20English%20%281%29.pdf"
        literal = "https://dgtr.gov.in/sites/default/files/2026-10/NCV English (1).pdf"
        self.assertEqual(crawler.canonical_url(encoded), crawler.canonical_url(literal))
        self.assertEqual(
            crawler.canonical_url(encoded),
            "https://dgtr.gov.in/sites/default/files/2026-10/NCV%20English%20(1).pdf",
        )

    def test_canonical_url_does_not_decode_reserved_path_separator(self):
        encoded_separator = "https://dgtr.gov.in/a%2Fb.pdf"
        real_separator = "https://dgtr.gov.in/a/b.pdf"
        self.assertNotEqual(
            crawler.canonical_url(encoded_separator),
            crawler.canonical_url(real_separator),
        )

    def test_explicit_recheck_survives_archived_url_deduplication(self):
        url = "https://egazette.gov.in/WriteReadData/2025/262125.pdf"
        archived_keys = {crawler.canonical_url(url)}
        items = [
            {"document_id": "ordinary-duplicate", "pdf_url": url},
            {
                "document_id": "finance-act-2025-enacted-gazette",
                "pdf_url": url,
                "recheck": True,
                "recheck_reason": "Strict-TLS binary revalidation required.",
            },
        ]

        kept, removed = crawler.remove_archived_duplicate_queue_items(items, archived_keys)

        self.assertEqual([item["document_id"] for item in removed], ["ordinary-duplicate"])
        self.assertEqual([item["document_id"] for item in kept], ["finance-act-2025-enacted-gazette"])
        self.assertTrue(kept[0]["recheck"])



class DGTRDiscoveryTests(unittest.TestCase):
    def test_dgtr_official_hosts_are_allowed(self):
        self.assertTrue(crawler.allowed_url("https://dgtr.gov.in/en"))
        self.assertTrue(crawler.allowed_url("https://www.setu.dgtr.gov.in/Notifications"))

    def test_dgtr_download_context_preserves_date_subject_and_document_kind(self):
        from datetime import date, timedelta
        recent = date.today() - timedelta(days=5)          # "recent" is relative to today; a fixed date ages out of the window
        html = f"""<html><title>DGTR</title><body><div>{recent.strftime('%d %b %Y')}
        <a href="/case">Anti-dumping investigation concerning imports of “Isopropyl Alcohol”
        from the European Union, South Korea, Taiwan, and the United States of America</a>
        Extension of time for filing comments on PUC/PCNs
        <a href="/sites/default/files/2026-10/IPA_Extension_PUC_PCN.pdf">Download</a>
        113.33 KB</div></body></html>"""
        parser = crawler.LinkParser()
        parser.feed(html)
        link = next(x for x in parser.all_links() if "IPA_Extension_PUC_PCN.pdf" in x.get("href", ""))
        candidate = crawler.collect_candidate(link, "https://dgtr.gov.in/en", "DGTR")
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["publication_date"], recent.isoformat())
        self.assertEqual(candidate["priority"], "recent-official-release")
        self.assertEqual(candidate["category"], "customs")
        self.assertEqual(candidate["document_class"], "trade-remedy-procedural-notice")
        groups = candidate.get("identity_groups", [])
        flattened = [str(term).casefold() for group in groups for term in group]
        self.assertTrue(any("isopropyl alcohol" in term for term in flattened), groups)
        self.assertTrue(any("extension" in term for term in flattened), groups)
        self.assertIn("not a duty-imposition notification", candidate["document_type"].casefold())

    def test_dgtr_email_update_uses_case_page_context_for_identity(self):
        candidate = crawler.collect_candidate(
            {
                "href": "/sites/default/files/2026-10/Updation%20of%20Email%20IDs%20%281%29.pdf",
                "text": "Download",
                "row_text": "Updation of E-mail ID Download (158.56 KB) 22/10/2026",
            },
            "https://dgtr.gov.in/en/anti-dumping-cases/calcined-gypsum",
            "Anti-dumping investigation concerning imports of “Calcined Gypsum Powder” Originating in or exported from Egypt.",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["publication_date"], "2026-10-22")
        self.assertEqual(candidate["document_class"], "trade-remedy-procedural-notice")
        groups = candidate.get("identity_groups", [])
        flattened = [str(term).casefold() for group in groups for term in group]
        self.assertTrue(any("calcined gypsum powder" in term for term in flattened), groups)
        self.assertTrue(any("egypt" in term for term in flattened), groups)
        self.assertTrue(any("email id" in term for term in flattened), groups)

    def test_extract_date_handles_abbreviated_full_and_ordinal_month_dates(self):
        self.assertEqual(crawler.extract_date("22 Oct 2026"), "2026-10-22")
        self.assertEqual(crawler.extract_date("22 October 2026"), "2026-10-22")
        self.assertEqual(crawler.extract_date("22nd October 2026"), "2026-10-22")
        self.assertEqual(crawler.extract_date("22/10/2026"), "2026-10-22")

    def test_live_seed_pages_are_processed_before_historical_catalogues(self):
        live, historical = crawler.initial_page_queues(backlog_paused=False)
        self.assertEqual(live, crawler.LIVE_SEED_PAGES)
        self.assertEqual(historical, [page for page in crawler.SEED_PAGES if page not in set(crawler.LIVE_SEED_PAGES)])
        live_paused, historical_paused = crawler.initial_page_queues(backlog_paused=True)
        self.assertEqual(live_paused, crawler.LIVE_SEED_PAGES)
        self.assertEqual(historical_paused, [])

    def test_recent_trade_remedy_link_terms_include_countervailing_and_safeguard(self):
        self.assertIn("countervailing", crawler.RELEVANT_LINK_WORDS)
        self.assertIn("safeguard", crawler.RELEVANT_LINK_WORDS)

if __name__ == "__main__":
    unittest.main()
