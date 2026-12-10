import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from scripts.queue_official_portal_backfill import (
    MAX_NEW_QUEUE_ITEMS,
    MAX_PAGES_PER_RUN,
    LIVE_SEED_PAGES,
    ITD_FEED_URLS,
    initial_page_queues,
    is_itd_rss_feed_url,
    parse_income_tax_rss,
    ManualSourceCooldownError,
    canonical_url,
    eligible_download_backlog_count,
    fetch_html,
    manual_source_cooldown_for_url,
    derive_manual_source_cooldowns,
    RETRY_COOLDOWN_HOURS,
    _parse_utc,
    should_pause_historical_discovery,
    should_run_itd_headless,
    ALLOWED_HOSTS,
    SEED_PAGES,
    collection_permission_metadata_for_host,
    collect_candidate,
    contextualize_dgtr_page_title,
    enrich_existing_dgtr_candidate,
    discovery_summary_changed,
    official_income_tax_priority_candidates,
    merge_official_income_tax_priority_candidates,
)


class OfficialPortalCanonicalUrlTests(unittest.TestCase):

    def test_headless_api_runs_when_historical_backlog_is_paused(self):
        self.assertTrue(should_run_itd_headless(backlog_paused=True, candidate_count=0))

    def test_headless_api_remains_bounded_by_candidate_limit(self):
        self.assertFalse(
            should_run_itd_headless(
                backlog_paused=True,
                candidate_count=MAX_NEW_QUEUE_ITEMS,
            )
        )

    def test_official_income_tax_rss_feeds_are_live_seeds_and_terms_held(self):
        self.assertEqual(len(ITD_FEED_URLS), 4)
        for url in ITD_FEED_URLS:
            self.assertIn(url, LIVE_SEED_PAGES)
            self.assertTrue(is_itd_rss_feed_url(url))
            self.assertIn("wm.incometaxindia.gov.in", ALLOWED_HOSTS)
        self.assertFalse(is_itd_rss_feed_url("https://example.org/notification-rss-feed/rss"))
        metadata = collection_permission_metadata_for_host("wm.incometaxindia.gov.in")
        self.assertFalse(metadata["permission_granted"])
        self.assertEqual(metadata["permission_basis"], "terms_review_pending")

    def test_income_tax_rss_parser_extracts_rss_and_atom_metadata(self):
        rss = """<?xml version="1.0" encoding="UTF-8"?>
        <rss version="2.0"><channel><item>
          <title>Notification No. 143/2026</title>
          <link>https://wm.incometaxindia.gov.in/documents/20117/notification-143-2026.pdf</link>
          <pubDate>Mon, 16 Nov 2026 00:00:00 GMT</pubDate>
          <description>CBDT notification for tax year 2026-27.</description>
        </item></channel></rss>"""
        items = parse_income_tax_rss(rss)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["title"], "Notification No. 143/2026")
        self.assertEqual(items[0]["link"], "https://wm.incometaxindia.gov.in/documents/20117/notification-143-2026.pdf")
        self.assertIn("16 Nov 2026", items[0]["publication_date_text"])
        self.assertIn("tax year 2026-27", items[0]["description"])

        atom = """<?xml version="1.0" encoding="UTF-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom"><entry>
          <title>CBDT Circular No. 12/2026</title>
          <link rel="alternate" href="https://www.incometaxindia.gov.in/circulars/12-2026" />
          <updated>2026-11-16T10:00:00Z</updated>
          <summary>Clarification on income-tax procedure.</summary>
        </entry></feed>"""
        atom_items = parse_income_tax_rss(atom)
        self.assertEqual(len(atom_items), 1)
        self.assertEqual(atom_items[0]["link"], "https://www.incometaxindia.gov.in/circulars/12-2026")
        self.assertEqual(atom_items[0]["publication_date_text"], "2026-11-16T10:00:00Z")

    def test_rss_notification_candidate_remains_metadata_only_and_terms_held(self):
        candidate = collect_candidate(
            {
                "href": "/documents/20117/notification-143-2026.pdf",
                "text": "Notification No. 143/2026",
                "row_text": "Notification No. 143/2026 dated 16 November 2026",
            },
            ITD_FEED_URLS[0],
            "Notification No. 143/2026",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["publication_date"], "2026-11-16")
        self.assertIn("notification", candidate["document_type"].lower())
        self.assertEqual(candidate["collection_permission_status"], "terms_review_pending")
        self.assertFalse(candidate["permission_granted"])
        self.assertTrue(candidate["primary_source_verified"])

    def test_encoded_and_literal_parentheses_normalize_identically(self):
        encoded = canonical_url("https://www.incometaxindia.gov.in/documents/20117/finance%20%28no.%202%29.pdf?download=true")
        literal = canonical_url("https://incometaxindia.gov.in/documents/20117/finance%20(no.%202).pdf?download=true")
        self.assertEqual(encoded, literal)

    def test_reserved_encoded_slash_is_not_decoded(self):
        encoded_slash = canonical_url("https://incometaxindia.gov.in/documents/a%2Fb.pdf")
        path_separator = canonical_url("https://incometaxindia.gov.in/documents/a/b.pdf")
        self.assertNotEqual(encoded_slash, path_separator)

    def test_www_alias_only_for_configured_official_host(self):
        self.assertEqual(canonical_url("https://www.incometaxindia.gov.in/circulars"), canonical_url("https://incometaxindia.gov.in/circulars"))
        self.assertNotEqual(canonical_url("https://www.example.org/circulars"), canonical_url("https://example.org/circulars"))

    def test_fads_guidance_pages_are_live_seeds_and_remain_html_scope_references(self):
        expected = [
                "https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers",
                "https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%2520of%2520small%2520taxpayers-um",
                "https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um",
                "https://www.incometax.gov.in/iec/foportal/newdownloads/form1%20of%20fast%20ds"
        ]
        for url in expected:
            self.assertIn(url, LIVE_SEED_PAGES)
            self.assertIn(url, SEED_PAGES)
        self.assertGreaterEqual(MAX_PAGES_PER_RUN, len(SEED_PAGES))

    def test_india_code_new_and_legacy_domains_discoverable_but_reproduction_held(self):
        self.assertIn("indiacode.gov.in", ALLOWED_HOSTS)
        self.assertIn("www.indiacode.gov.in", ALLOWED_HOSTS)
        self.assertIn("https://indiacode.gov.in/", LIVE_SEED_PAGES)
        self.assertIn("https://indiacode.gov.in/", SEED_PAGES)
        self.assertIn("https://www.indiacode.nic.in/indiacode/home.jsp", SEED_PAGES)
        self.assertNotIn("https://www.indiacode.nic.in/indiacode/home.jsp", LIVE_SEED_PAGES)
        self.assertEqual(canonical_url("https://www.indiacode.gov.in/bitstream/act.pdf"), canonical_url("https://indiacode.gov.in/bitstream/act.pdf"))
        metadata = collection_permission_metadata_for_host("indiacode.gov.in")
        self.assertFalse(metadata["permission_granted"])
        self.assertEqual("terms_review_pending", metadata["permission_basis"])

    def test_hsns_advisories_are_live_seeded_but_media_reproduction_is_held(self):
        page = "https://cbic-gst.gov.in/advisories-hsns.html"
        self.assertIn(page, LIVE_SEED_PAGES)
        self.assertIn(page, SEED_PAGES)
        metadata = collection_permission_metadata_for_host("cbic-gst.gov.in")
        self.assertFalse(metadata["permission_granted"])
        self.assertEqual(metadata["collection_permission_status"], "terms_review_pending")
        self.assertIn("reproduction licence", metadata["collection_permission_note"].lower())

    def test_hsns_advisory_and_chartered_engineer_form_are_classified_separately(self):
        page = "https://cbic-gst.gov.in/advisories-hsns.html"
        advisory = collect_candidate(
            {
                "href": "/pdf/Advisory022026.pdf",
                "text": "Download",
                "row_text": "Advisory No. 02/2026 dated 29.01.2026 - HSNS Cess - Accounting Head for Payment",
            },
            page,
            "HSNS CESS Legislation",
        )
        self.assertIsNotNone(advisory)
        self.assertEqual(advisory["publication_date"], "2026-01-29")
        self.assertEqual(advisory["document_type"], "CBIC official procedural advisory")
        self.assertEqual(advisory["document_class"], "official-guidance")
        self.assertEqual(advisory["collection_permission_status"], "terms_review_pending")
        self.assertFalse(advisory["permission_granted"])

        form = collect_candidate(
            {
                "href": "/pdf/Certificate_Chartered_Engineer_Hsns.pdf",
                "text": "Download",
                "row_text": "FORM HSNS CE-01 [See rule 10] Certificate of Chartered Engineer",
            },
            page,
            "HSNS CESS Legislation",
        )
        self.assertIsNotNone(form)
        self.assertEqual(form["document_type"], "CBIC prescribed form")
        self.assertEqual(form["document_class"], "form")
        self.assertEqual(form["collection_permission_status"], "terms_review_pending")
        self.assertFalse(form["permission_granted"])


    def test_gstat_ejournal_and_orders_are_live_discovery_sources_with_terms_hold(self):
        for host in ("gstat.gov.in", "www.gstat.gov.in"):
            self.assertIn(host, ALLOWED_HOSTS)
        expected = (
            "https://gstat.gov.in/announcements",
            "https://gstat.gov.in/Whats-new",
            "https://gstat.gov.in/explore-service",
            "https://gstat.gov.in/orders",
        )
        for url in expected:
            self.assertIn(url, LIVE_SEED_PAGES)
            self.assertIn(url, SEED_PAGES)
        metadata = collection_permission_metadata_for_host("gstat.gov.in")
        self.assertFalse(metadata["permission_granted"])
        self.assertEqual(metadata["permission_basis"], "terms_review_pending")
        self.assertEqual(metadata["collection_permission_status"], "terms_review_pending")



    def test_recent_dgtr_case_detail_pages_are_live_seeds(self):
        expected = (
            "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-para-tert-octyl-phenol-ptop",
            "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-t-shaped-elevatorlift-solid-guide",
            "https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-penicillin-g-and-its-salts-peoples",
            "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-6-amino-penicillanic-acid-6-apa",
            "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0",
        )
        for url in expected:
            self.assertIn(url, LIVE_SEED_PAGES)
            self.assertIn(url, SEED_PAGES)

    def test_pentaerythritol_extension_enriches_existing_metadata_candidate(self):
        page = "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0"
        self.assertIn(page, LIVE_SEED_PAGES)
        context = contextualize_dgtr_page_title(
            page,
            "Anti-dumping investigation concerning imports of Pentaerythritol originating in or exported from Russian Federation",
        )
        self.assertIn("AD/OI/062/2026", context)
        self.assertIn("6/61/2026-DGTR", context)
        candidate = collect_candidate(
            {
                "href": "/sites/default/files/2026-11/Extension%20of%20Timeline_%20Pentaerythritol%20%281%29.pdf",
                "text": "Download (76.48 KB)",
                "row_text": "Extension of time for filing questionnaire responses 06-11-2026",
            },
            page,
            context,
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["publication_date"], "2026-11-06")
        self.assertEqual(candidate["document_class"], "trade-remedy-procedural-notice")
        self.assertEqual(candidate["collection_permission_status"], "permission_required")
        self.assertFalse(candidate["permission_granted"])

        existing = {
            "document_id": "dgtr-setu-pentaerythritol-questionnaire-extension-2026-11-06",
            "title": "Extension for filing Questionnaire responses in the anti-dumping investigation concerning imports of Pentaerythritol originating in or exported from Russian Federation",
            "publisher": "Directorate General of Trade Remedies, Ministry of Commerce & Industry, Government of India",
            "document_type": "DGTR procedural extension notice (not a duty-imposition notification)",
            "document_class": "trade-remedy-procedural-notice",
            "category": "customs",
            "publication_date": "2026-11-06",
            "source_page_url": "https://setu.dgtr.gov.in/Notifications",
            "identity_terms": ["AD/OI/062/2026", "Pentaerythritol", "questionnaire responses"],
            "identity_groups": [["AD/OI/062/2026"], ["Pentaerythritol"], ["questionnaire responses"]],
            "collection_permission_status": "permission_required",
            "permission_granted": False,
        }
        updated = enrich_existing_dgtr_candidate([existing], candidate)
        self.assertIs(updated, existing)
        self.assertEqual(existing["document_id"], "dgtr-setu-pentaerythritol-questionnaire-extension-2026-11-06")
        self.assertEqual(existing["pdf_url"], candidate["pdf_url"])
        self.assertEqual(existing["publication_date"], "2026-11-06")
        self.assertIn("https://setu.dgtr.gov.in/Notifications", existing["source_page_urls"])
        self.assertIn(page, existing["source_page_urls"])
        self.assertFalse(existing["permission_granted"])
        self.assertEqual(existing["collection_permission_status"], "permission_required")
        self.assertFalse(existing["document_identity_verified"])
        self.assertFalse(existing["media_archived"])

    def test_pentaerythritol_direct_url_merges_metadata_alias_and_removes_duplicate(self):
        pdf_url = "https://dgtr.gov.in/sites/default/files/2026-11/Extension%20of%20Timeline_%20Pentaerythritol%20%281%29.pdf"
        case_page = "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0"
        direct = {"document_id":"dgtr-extension-url-row","document_type":"DGTR procedural extension notice","document_class":"trade-remedy-procedural-notice","publication_date":"2026-11-06","pdf_url":pdf_url,"source_page_url":case_page,"identity_groups":[["Pentaerythritol"],["questionnaire extension"]],"identity_terms":["06/11/2026"]}
        metadata = {"document_id":"dgtr-pentaerythritol-questionnaire-extension-ad-oi-062-2026-2026-11-06","document_type":"DGTR procedural extension notice","document_class":"trade-remedy-procedural-notice","publication_date":"2026-11-06","pdf_url":"","source_page_url":"https://www.setu.dgtr.gov.in/Notifications","identity_groups":[["AD/OI/062/2026"],["Pentaerythritol"],["questionnaire extension"]],"identity_terms":["AD/OI/062/2026","Pentaerythritol"],"collection_permission_status":"permission_required","permission_granted":False}
        queue_items=[direct,metadata]
        candidate={"document_id":"dgtr-new-case-page-candidate","document_type":"DGTR procedural extension notice","document_class":"trade-remedy-procedural-notice","publication_date":"2026-11-06","pdf_url":pdf_url,"source_page_url":case_page,"identity_groups":[["AD/OI/062/2026"],["Pentaerythritol"],["questionnaire extension"]],"identity_terms":["AD/OI/062/2026","Pentaerythritol"],"collection_permission_status":"permission_required","permission_granted":False}
        enriched=enrich_existing_dgtr_candidate(queue_items,candidate,allow_metadata_only=False)
        self.assertIs(enriched,metadata)
        self.assertEqual(len(queue_items),1)
        self.assertEqual(queue_items[0]["document_id"],metadata["document_id"])
        self.assertEqual(metadata["pdf_url"],pdf_url)
        self.assertIn(direct["document_id"],metadata["merged_from_document_ids"])
        self.assertIn("https://www.setu.dgtr.gov.in/Notifications",metadata["source_page_urls"])
        self.assertIn(case_page,metadata["source_page_urls"])

    def test_recent_dgtr_final_finding_case_pages_are_live_seeds_and_contextualized(self):
        rubber="https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-medical-examination-rubber-gloves-malaysia"
        silica="https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-untreated-fumed-silica-china-pr"
        self.assertIn(rubber,LIVE_SEED_PAGES)
        self.assertIn(silica,LIVE_SEED_PAGES)
        self.assertIn("6/43/2025-DGTR",contextualize_dgtr_page_title(rubber,""))
        self.assertIn("AD (OI)-38/2025",contextualize_dgtr_page_title(rubber,""))
        self.assertIn("7/09/2026-DGTR",contextualize_dgtr_page_title(silica,""))
        self.assertIn("AD (SSR)-05/2026",contextualize_dgtr_page_title(silica,""))

    def test_live_release_seeds_remain_active_when_historical_backlog_is_paused(self):
        live,historical=initial_page_queues(backlog_paused=True)
        self.assertEqual(live,LIVE_SEED_PAGES)
        self.assertEqual(historical,[])

    def test_dgtr_case_page_pdf_date_wins_over_later_setu_listing_date(self):
        candidate = collect_candidate(
            {
                "href": "/sites/default/files/2026-11/Extension%20letter%20for%20QR%20filing%20Tackifier.pdf",
                "text": "Download (180.14 KB)",
                "row_text": "Letter regarding clarification of PUC/PCN and extension of time for QR filing 05/11/2026",
            },
            "https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-para-tert-octyl-phenol-ptop",
            "Anti-dumping investigation concerning imports of Para-tert-Octyl Phenol (PTOP) Formaldehyde Tackifier Resin from China PR",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["publication_date"], "2026-11-05")
        self.assertEqual(candidate["document_class"], "trade-remedy-procedural-notice")
        self.assertEqual(candidate["collection_permission_status"], "permission_required")
        self.assertFalse(candidate["permission_granted"])
        self.assertTrue(candidate["pdf_url"].endswith("Extension%20letter%20for%20QR%20filing%20Tackifier.pdf"))

    def test_dgtr_public_hearing_index_does_not_create_false_recent_publication(self):
        # The live DGTR Public Hearing table displays 11/05/2026 for rows whose
        # linked official PDFs are actually dated in 2025. The page is an event
        # index, not a reliable publication-date catalogue.
        candidate = collect_candidate(
            {
                "href": "/sites/default/files/2025-04/OH%20%287%29_0.pdf",
                "text": "Download",
                "row_text": (
                    "Anti-dumping investigation concerning imports of Liquid Epoxy Resins "
                    "originating in China PR, Korea RP, Saudi Arabia, Taiwan and Thailand "
                    "11/05/2026"
                ),
            },
            "https://dgtr.gov.in/en/public-hearings",
            "Public Hearing",
        )
        self.assertIsNone(candidate)



class OfficialIncomeTaxPriorityCandidateTests(unittest.TestCase):
    def test_current_official_income_tax_pdfs_are_identity_matched_but_rights_held(self):
        items = official_income_tax_priority_candidates()
        self.assertEqual(len(items), 4)
        by_id = {item["document_id"]: item for item in items}
        notification_142 = by_id["egazette-live-cgdle16112026277953-candidate"]
        self.assertEqual(
            notification_142["pdf_url"],
            "https://www.incometaxindia.gov.in/documents/d/guest/notification-no-142-2026-pdf",
        )
        self.assertEqual(notification_142["official_gazette_pdf_url"], "")
        self.assertIn("direct eGazette PDF endpoint timed out", notification_142["official_gazette_id_source_note"])
        self.assertEqual(notification_142["document_date"], "2026-11-16")
        self.assertEqual(notification_142["publication_date"], "")
        self.assertFalse(notification_142["publication_date_verified"])
        self.assertIn("S.O. 6239(E)", notification_142["identity_terms"])
        self.assertEqual(notification_142["collection_permission_status"], "terms_review_pending")
        self.assertFalse(notification_142["permission_granted"])
        self.assertFalse(notification_142["media_archived"])
        self.assertFalse(notification_142["first_page_identity_verified"])

        notification_143 = by_id["income-tax-notification-143-2026-so-6240-e-joint-plant-committee"]
        self.assertEqual(notification_143["document_class"], "notification")
        self.assertIn("S.O. 6240(E)", notification_143["identity_terms"])
        notification_144 = by_id["income-tax-notification-144-2026-so-6241-e-tata-memorial-centre"]
        self.assertEqual(notification_144["document_class"], "notification")
        self.assertIn("Tata Memorial Centre", notification_144["identity_terms"])
        faqs = by_id["income-tax-fast-ds-supplementary-faqs-2026-11-20"]
        self.assertEqual(faqs["document_class"], "guidance")
        self.assertIn("Q.93", faqs["identity_terms"])
        self.assertEqual(faqs["document_date"], "2026-11-20")
        self.assertEqual(faqs["publication_date"], "")
        self.assertFalse(faqs["publication_date_verified"])
        self.assertEqual(notification_143["document_date"], "2026-11-16")
        self.assertEqual(notification_143["publication_date"], "")
        self.assertFalse(notification_143["publication_date_verified"])
        self.assertEqual(notification_144["document_date"], "2026-11-16")
        self.assertEqual(notification_144["publication_date"], "")
        self.assertFalse(notification_144["publication_date_verified"])
        for item in items:
            self.assertEqual(item["collection_permission_status"], "terms_review_pending")
            self.assertFalse(item["permission_granted"])
            self.assertFalse(item["actual_pdf_binary_downloaded"])
            self.assertFalse(item["direct_pdf_binary_verified"])
            self.assertFalse(item["first_page_identity_verified"])


    def test_existing_gazette_277953_metadata_candidate_is_enriched_without_duplicate(self):
        existing = {
            "document_id": "egazette-live-cgdle16112026277953-candidate",
            "title": "Gazette ID 277953 — Income-tax Act 2025 section 536 notification",
            "pdf_url": "",
            "source_page_url": "https://egazette.gov.in/",
            "collection_permission_status": "terms_review_pending",
            "permission_granted": False,
        }
        queue = [existing]
        new, enriched, staged = merge_official_income_tax_priority_candidates(queue, [], set())
        self.assertEqual(len(new), 3)
        self.assertEqual(enriched, 1)
        self.assertEqual(existing["pdf_url"], "https://www.incometaxindia.gov.in/documents/d/guest/notification-no-142-2026-pdf")
        self.assertIn("https://egazette.gov.in/", existing["source_page_urls"])
        self.assertIn("https://egazette.gov.in/WriteReadData/2026/277953.pdf", existing["official_gazette_pdf_url"])
        self.assertFalse(existing["media_archived"])
        self.assertFalse(existing["first_page_identity_verified"])
        queue.extend(new)

        new_again, enriched_again, staged_again = merge_official_income_tax_priority_candidates(queue, [], set())
        self.assertEqual(new_again, [])
        self.assertEqual(enriched_again, 0)
        self.assertEqual(len(queue), 4)
        self.assertEqual(len({item["document_id"] for item in queue}), 4)


class EligibleBacklogGuardTests(unittest.TestCase):
    def test_permission_cooldown_and_recent_retry_items_do_not_pause_history(self):
        now = datetime(2026, 11, 1, 6, 0, tzinfo=timezone.utc)
        items = [
            {
                "document_id": "eligible",
                "pdf_url": "https://egazette.gov.in/WriteReadData/2026/277559.pdf",
                "collection_permission": "public_official_document",
            },
            {
                "document_id": "permission-held",
                "pdf_url": "https://egazette.gov.in/WriteReadData/2026/277560.pdf",
                "collection_permission": "terms_review_pending",
            },
            {
                "document_id": "host-cooldown",
                "pdf_url": "https://taxinformation.cbic.gov.in/view-pdf/1/ENG/Notifications",
                "collection_permission": "public_official_document",
            },
            {
                "document_id": "item-retry-cooldown",
                "pdf_url": "https://egazette.gov.in/WriteReadData/2026/277561.pdf",
                "collection_permission": "public_official_document",
                "last_attempt_at_utc": "2026-11-01T05:30:00Z",
            },
            {
                "document_id": "no-binary-url",
                "collection_permission": "public_official_document",
            },
        ]
        manual_cooldowns = {
            "taxinformation.cbic.gov.in": {
                "until_utc": "2026-11-02T01:17:20Z",
                "reason": "strict TLS certificate verification failure",
            }
        }
        manifest = {"documents": [], "attempts": []}

        eligible = eligible_download_backlog_count(items, manifest, manual_cooldowns, now)

        # eGazette has an explicit terms-review hold; it is not currently
        # downloadable even though the candidate is otherwise well-formed.
        # Rights-held/cooldown/retry items must not pause historical discovery.
        self.assertEqual(eligible, 0)
        self.assertFalse(should_pause_historical_discovery(eligible))

    def test_pause_threshold_applies_to_eligible_backlog(self):
        self.assertFalse(should_pause_historical_discovery(199))
        self.assertTrue(should_pause_historical_discovery(200))


class ParseUtcMissingValueTests(unittest.TestCase):
    def test_missing_or_invalid_expiry_is_ignored(self):
        self.assertIsNone(_parse_utc(None))
        self.assertIsNone(_parse_utc(""))
        self.assertIsNone(_parse_utc("None"))
        self.assertIsNone(_parse_utc("not-a-timestamp"))

    def test_naive_timestamp_is_normalized_to_utc(self):
        parsed = _parse_utc("2026-11-01T19:00:00")
        self.assertEqual(parsed.tzinfo, timezone.utc)


class DerivedManualSourceCooldownTests(unittest.TestCase):
    def test_manifest_tls_attempt_cooldown_is_merged_for_portal_discovery(self):
        now = datetime(2026, 11, 1, 19, 49, tzinfo=timezone.utc)
        queue = {}
        manifest = {
            "documents": [],
            "attempts": [{
                "url": "https://taxinformation.cbic.gov.in/explore-hsns-cess",
                "attempted_at_utc": "2026-11-01T19:42:20Z",
                "error": "SSL: CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate",
            }],
        }
        cooldowns, provenance = derive_manual_source_cooldowns(queue, manifest, now)
        self.assertIn("taxinformation.cbic.gov.in", cooldowns)
        self.assertEqual(provenance["taxinformation.cbic.gov.in"], "manifest_attempt_history")

    def test_repeated_headless_http_403s_create_a_24_hour_cooldown(self):
        checked_at = "2026-11-01T19:42:39Z"
        queue = {
            "portal_discovery_summary": {
                "checked_at_utc": checked_at,
                "headless_api_failure_samples": [
                    {"term": f"term-{i}", "page": 1, "error": "HTTPError: HTTP Error 403: Forbidden"}
                    for i in range(11)
                ],
            }
        }
        now = datetime(2026, 11, 1, 19, 49, tzinfo=timezone.utc)
        cooldowns, provenance = derive_manual_source_cooldowns(queue, {"documents": [], "attempts": []}, now)
        expected = datetime(2026, 11, 1, 19, 42, 39, tzinfo=timezone.utc) + timedelta(hours=RETRY_COOLDOWN_HOURS)
        expected_utc = expected.replace(microsecond=0).isoformat().replace("+00:00", "Z")
        self.assertEqual(cooldowns["www.incometaxindia.gov.in"]["until_utc"], expected_utc)
        self.assertEqual(provenance["www.incometaxindia.gov.in"], "previous_headless_api_http_403:11")

    def test_single_headless_http_403_does_not_create_host_cooldown(self):
        queue = {
            "portal_discovery_summary": {
                "checked_at_utc": "2026-11-01T19:42:39Z",
                "headless_api_failure_samples": [{"error": "HTTPError: HTTP Error 403: Forbidden"}],
            }
        }
        cooldowns, _ = derive_manual_source_cooldowns(
            queue,
            {"documents": [], "attempts": []},
            datetime(2026, 11, 1, 19, 49, tzinfo=timezone.utc),
        )
        self.assertNotIn("www.incometaxindia.gov.in", cooldowns)


class ManualSourceCooldownTests(unittest.TestCase):
    def test_active_manual_cooldown_is_detected(self):
        cooldowns = {
            "taxinformation.cbic.gov.in": {
                "until_utc": "2099-11-01T00:00:00Z",
                "reason": "strict TLS certificate verification failure",
            }
        }
        record = manual_source_cooldown_for_url(
            "https://taxinformation.cbic.gov.in/explore-hsns-cess",
            cooldowns=cooldowns,
            now="2026-11-01T01:19:39Z",
        )
        self.assertIsNotNone(record)
        self.assertEqual(record["host"], "taxinformation.cbic.gov.in")

    def test_fetch_html_skips_before_network_during_active_cooldown(self):
        cooldowns = {
            "taxinformation.cbic.gov.in": {
                "until_utc": "2099-11-01T00:00:00Z",
                "reason": "strict TLS certificate verification failure",
            }
        }
        with patch("scripts.queue_official_portal_backfill.MANUAL_SOURCE_COOLDOWNS", cooldowns):
            with patch("scripts.queue_official_portal_backfill.urlopen") as urlopen:
                with self.assertRaises(ManualSourceCooldownError):
                    fetch_html("https://taxinformation.cbic.gov.in/explore-hsns-cess")
                urlopen.assert_not_called()




class DiscoverySummaryChangeTests(unittest.TestCase):
    def test_timestamp_only_change_is_ignored(self):
        previous = {"checked_at_utc": "2026-11-06T19:00:00Z", "pages_checked": 50, "new_candidates_queued": 0}
        current = {"checked_at_utc": "2026-11-06T20:00:00Z", "pages_checked": 50, "new_candidates_queued": 0}
        self.assertFalse(discovery_summary_changed(previous, current))

    def test_real_discovery_change_is_detected(self):
        previous = {"checked_at_utc": "2026-11-06T19:00:00Z", "pages_checked": 50, "new_candidates_queued": 0}
        current = {"checked_at_utc": "2026-11-06T20:00:00Z", "pages_checked": 50, "new_candidates_queued": 1}
        self.assertTrue(discovery_summary_changed(previous, current))


if __name__ == "__main__":
    unittest.main()
