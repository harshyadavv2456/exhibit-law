import unittest
from unittest.mock import patch

from scripts import ingest_official_pdfs as ingest
from scripts import queue_official_portal_backfill as portal


class _Page:
    def __init__(self, text):
        self._text = text

    def extract_text(self):
        return self._text


class _Reader:
    def __init__(self, pages):
        self.pages = [_Page(text) for text in pages]


class OfficialCollectorIdentityTests(unittest.TestCase):
    def test_content_dedup_reuses_verified_official_path_not_raw_copy(self):
        digest = "a" * 64
        raw_copy = {
            "document_id": "raw-copy",
            "status": "downloaded",
            "path": "archive/colab-v2.2/01_raw/source.pdf",
            "bytes": 123,
            "sha256": digest,
        }
        canonical = {
            "document_id": "canonical-circular",
            "status": "downloaded",
            "path": "documents/official/gst/circulars/2018/circular.pdf",
            "bytes": 123,
            "sha256": digest,
            "first_page_identity_verified": True,
        }
        found = ingest.find_existing_official_content_duplicate(
            [raw_copy, canonical], digest, 123
        )
        self.assertIs(found, canonical)

    def test_content_dedup_rejects_pending_or_size_mismatched_records(self):
        digest = "b" * 64
        pending = {
            "document_id": "pending",
            "status": "pending_identity_verification",
            "path": "documents/official/customs/2026/pending.pdf",
            "bytes": 123,
            "sha256": digest,
        }
        wrong_size = {
            "document_id": "wrong-size",
            "status": "downloaded",
            "path": "documents/official/customs/2026/other.pdf",
            "bytes": 124,
            "sha256": digest,
        }
        self.assertIsNone(
            ingest.find_existing_official_content_duplicate([pending, wrong_size], digest, 123)
        )

    def test_customs_advisory_exact_first_page_identity_passes(self):
        item = {
            "document_id": "cbic-eccs-duty-refund-module-advisory",
            "title": "3 09/SYS/WZU/2026 30.07.2026 2026 Pan-India Roll-out of Refund Module",
            "document_type": "CBIC Customs operational advisory/public notice",
            "pdf_url": "https://courier.cbic.gov.in/advisory/2026/ECCS%20Duty%20Refund%20Module%20Advisory.pdf",
        }
        page = "Date: 30th July, 2026\nAdvisory No. 09/SYS/WZU/2026\nSubject: Pan-India Roll-out of Refund Module"
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertTrue(ok, reason)
        self.assertIn("Advisory No. 09/SYS/WZU/2026", reason)

    def test_customs_advisory_wrong_number_still_fails(self):
        item = {
            "document_id": "cbic-advisory-no-08-sys-wzu-2026",
            "title": "Advisory No. 08/SYS/WZU/2026",
            "document_type": "CBIC Customs operational advisory/public notice",
            "pdf_url": "https://courier.cbic.gov.in/advisory/2026/Advisory%20No.%2008.pdf",
        }
        page = "Date: 30th July, 2026\nAdvisory No. 09/SYS/WZU/2026\nSubject: Different advisory"
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertFalse(ok)
        self.assertIn("does not identify", reason)

    def test_portal_crawler_extracts_advisory_identity_term(self):
        terms = portal.identity_terms_for(
            "3 09/SYS/WZU/2026 30.07.2026 Pan-India Roll-out",
            "https://courier.cbic.gov.in/advisory/2026/ECCS%20Duty%20Refund%20Module%20Advisory.pdf",
        )
        self.assertTrue(any("09/SYS/WZU/2026" in term for term in terms), terms)

    def test_empty_headless_response_is_counted(self):
        failures = []
        with patch.object(
            portal,
            "fetch_html",
            return_value=("", "https://www.incometaxindia.gov.in/o/headless-delivery/v1.0/sites/20117/documents"),
        ):
            candidates = portal.itd_headless_candidates(
                set(), set(), 1, terms=("notification",), failure_log=failures
            )
        self.assertEqual(candidates, [])
        self.assertEqual(len(failures), 1)
        self.assertIn("empty response", failures[0]["error"])


    def test_gazette_identity_groups_reject_gazette_id_without_subject(self):
        item = {
            "document_id": "egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate",
            "title": "ADD on Titanium Dioxide",
            "document_type": "Customs anti-dumping notification candidate",
            "pdf_url": "https://egazette.gov.in/WriteReadData/2026/277401.pdf",
            "gazette_id": "CG-DL-E-24102026-277401",
            "identity_groups": [["titanium dioxide"], ["customs add", "anti-dumping", "antidumping"]],
        }
        page = "CG-DL-E-24102026-277401 Ministry of Finance Notification No. 21/2026-Customs (ADD)"
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertFalse(ok)
        self.assertIn("identity missing required groups", reason)

    def test_scanned_pdf_without_readable_first_page_cannot_pass_from_catalogue_metadata(self):
        item = {
            "document_id": "cbic-notification-12-2026-scanned",
            "title": "Notification No. 12/2026-Central Tax",
            "document_type": "CBIC GST notification",
            "pdf_url": "https://cbic-gst.gov.in/pdf/notification-12-2026.pdf",
        }
        with patch.object(ingest, "PdfReader", return_value=_Reader([""])), patch.object(
            ingest, "ocr_first_page", return_value=""
        ):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertFalse(ok)
        self.assertEqual(reason, "first page has no usable text; retain for manual review")

    def test_gazette_identity_groups_pass_only_when_all_groups_match(self):
        item = {
            "document_id": "egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate",
            "title": "ADD on Titanium Dioxide",
            "document_type": "Customs anti-dumping notification candidate",
            "pdf_url": "https://egazette.gov.in/WriteReadData/2026/277401.pdf",
            "gazette_id": "CG-DL-E-24102026-277401",
            "identity_groups": [["titanium dioxide"], ["customs add", "anti-dumping", "antidumping"]],
        }
        page = "Notification No. 21/2026-Customs (ADD) imposing anti-dumping duty on Titanium Dioxide"
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertTrue(ok, reason)
        self.assertIn("all 2 required first-page identity groups", reason)


    def test_dgtr_extension_first_page_requires_subject_and_extension(self):
        html = """<html><title>DGTR</title><body><div>23 Oct 2026
        <a href="/case">Anti-dumping investigation concerning imports of “Isopropyl Alcohol”
        from the European Union, South Korea, Taiwan, and the United States of America</a>
        Extension of time for filing comments on PUC/PCNs
        <a href="/sites/default/files/2026-10/IPA_Extension_PUC_PCN.pdf">Download</a>
        113.33 KB</div></body></html>"""
        parser = portal.LinkParser()
        parser.feed(html)
        link = next(x for x in parser.all_links() if "IPA_Extension_PUC_PCN.pdf" in x.get("href", ""))
        item = portal.collect_candidate(link, "https://dgtr.gov.in/en", "DGTR")
        page = (
            "F.No. 6/62/2026-DGTR\nGovernment of India\nDirectorate General of Trade Remedies\n"
            "Case No. AD/OI/063/2026\nDate: 23rd October, 2026\n"
            "Subject: Extension of the timeline for filing comments on the scope of the product under "
            "consideration and the PCN methodology in the anti-dumping investigation concerning imports "
            "of Isopropyl Alcohol originating in or exported from South Korea, Taiwan, United States and European Union."
        )
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertTrue(ok, reason)


    def test_verified_metadata_label_cleanup_handles_binary_validation_pending(self):
        self.assertEqual(
            ingest.clean_verified_metadata_label(
                "DGTR Final Findings (Case AD (SSR)-04/2026; binary validation pending)"
            ),
            "DGTR Final Findings (Case AD (SSR)-04/2026)",
        )
        self.assertEqual(
            ingest.clean_verified_metadata_label("CBIC notification; binary validation pending"),
            "CBIC notification",
        )
        self.assertEqual(
            ingest.clean_verified_metadata_label("Title (binary verification pending)"),
            "Title",
        )
        self.assertEqual(
            ingest.clean_verified_metadata_label("Title (provisional pending PDF text verification)"),
            "Title",
        )
        self.assertEqual(
            ingest.clean_verified_metadata_label("Already verified title"),
            "Already verified title",
        )

    def test_income_tax_itr7_faq_first_page_identity_groups_pass(self):
        item = {
            "document_id": "incometax-faq-20itr-207-post-20processing-20queries-b1283cde",
            "title": "FAQ- ITR 7_Post processing queries.pdf",
            "document_type": "guidance (FAQs)",
            "identity_groups": [["FAQs on ITR-7"], ["POST PROCESSING QUERIES"]],
        }
        page = "FAQs on ITR-7\\nPOST PROCESSING QUERIES\\nQuery 1"
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertTrue(ok, reason)
        self.assertIn("all 2 required first-page identity groups", reason)


    def test_gstat_naa_first_page_summary_identity_matches_official_case_party_and_date(self):
        cases = [
            (105, "M/s Prateek Infraprojects India Pvt. Ltd.", "2026-02-03", "PRATEEK INFRAPROJECTS INDIA PVT. LTD."),
            (99, "M/s C.G. Foods", "2026-02-03", "M/S C.G. FOODS"),
            (136, "M/s Shrivision Towers Pvt. Ltd. (Shriram Greenfield)", "2026-01-29", "SHRIVISION TOWERS PVT. LTD. (SHRIRAM GREENFIELD"),
            (1, "M/s Shree Sai Kripa Marketing", "2026-01-27", "SHREE SAI KRIPA MARKETING"),
            (125, "M/s Pan Realtors Pvt. Ltd.", "2026-01-22", "PAN REALTORS PVT. LTD."),
            (110, "M/s Bollineni Developers Ltd.", "2026-01-16", "BOLLINENI DEVELOPERS LTD."),
            (137, "M/s Pivotal Infrastructure Pvt. Ltd.", "2026-01-14", "PIVOTAL INFRASTRUCTURE PVT. LTD."),
        ]
        for number, party, date, page_party in cases:
            with self.subTest(case=number):
                day, month, year = date[8:10], date[5:7], date[:4]
                page = (
                    "GSTAT\n"
                    f"NAPA/{number}/PB/2025\n"
                    "DGAP Appellant\nVersus\n"
                    f"{page_party} Respondent\n"
                    "Form GST APL-04A\n"
                    "Summary of the order and demand after issue of order by the GST Appellate Tribunal\n"
                    f"Date of order : {day}/{month}/{year}\n"
                )
                item = {
                    "document_id": f"gstat-naa-final-order-napa-{number}-pb-2025-{date}",
                    "title": f"Final Order NAPA/{number}/PB/2025 in {party}",
                    "document_type": "GSTAT/NAA final order",
                    "pdf_url": "https://www.naa.gov.in/docs/official-order.pdf",
                    "identity_groups": [[party], ["Final Order"], [date]],
                }
                with patch.object(ingest, "PdfReader", return_value=_Reader([page])):
                    ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
                self.assertTrue(ok, reason)
                self.assertIn("GSTAT/NAA first-page summary identity", reason)

    def test_gstat_naa_summary_identity_does_not_pass_for_wrong_respondent(self):
        item = {
            "document_id": "gstat-naa-final-order-napa-105-pb-2025-2026-02-03",
            "title": "Final Order NAPA/105/PB/2025 in M/s Prateek Infraprojects India Pvt. Ltd.",
            "document_type": "GSTAT/NAA final order",
            "pdf_url": "https://www.naa.gov.in/docs/official-order.pdf",
            "identity_groups": [["M/s Prateek Infraprojects India Pvt. Ltd."], ["Final Order"], ["2026-02-03"]],
        }
        page = (
            "GSTAT\nNAPA/105/PB/2025\nOTHER BUILDERS PVT LTD Respondent\n"
            "Form GST APL-04A\n"
            "Summary of the order and demand after issue of order by the GST Appellate Tribunal\n"
            "Date of order : 03/02/2026"
        )
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])), patch.object(
            ingest, "ocr_first_page", return_value=""
        ):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertFalse(ok)
        self.assertIn("identity missing required groups", reason)

    def test_gstat_naa_summary_identity_is_limited_to_official_naa_host(self):
        item = {
            "document_id": "gstat-naa-final-order-napa-105-pb-2025-2026-02-03",
            "title": "Final Order NAPA/105/PB/2025 in M/s Prateek Infraprojects India Pvt. Ltd.",
            "document_type": "GSTAT/NAA final order",
            "pdf_url": "https://example.com/official-order.pdf",
            "identity_groups": [["M/s Prateek Infraprojects India Pvt. Ltd."], ["Final Order"], ["2026-02-03"]],
        }
        page = (
            "GSTAT\nNAPA/105/PB/2025\nPRATEEK INFRAPROJECTS INDIA PVT LTD Respondent\n"
            "Form GST APL-04A\n"
            "Summary of the order and demand after issue of order by the GST Appellate Tribunal\n"
            "Date of order : 03/02/2026"
        )
        with patch.object(ingest, "PdfReader", return_value=_Reader([page])), patch.object(
            ingest, "ocr_first_page", return_value=""
        ):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertFalse(ok)
        self.assertIn("identity missing required groups", reason)

    def test_gstat_naa_summary_identity_uses_first_page_ocr_after_text_layer_mismatch(self):
        item = {
            "document_id": "gstat-naa-final-order-napa-105-pb-2025-2026-02-03",
            "title": "Final Order NAPA/105/PB/2025 in M/s Prateek Infraprojects India Pvt. Ltd.",
            "document_type": "GSTAT/NAA final order",
            "pdf_url": "https://www.naa.gov.in/docs/official-order.pdf",
            "identity_groups": [["M/s Prateek Infraprojects India Pvt. Ltd."], ["Final Order"], ["2026-02-03"]],
        }
        partial_page = "GSTAT NAPA/105/PB/2025"
        ocr_page = (
            "Single Bench Court No. 3\n"
            "GSTAT\nNAPA/105/PB/2025\nPRATEEK INFRAPROJECTS INDIA PVT LTD Respondent\n"
            "Form GST APL-04A\n"
            "Summary of the order and demand after issue of order by the GST Appellate Tribunal\n"
            "Date of order : 03/02/2026"
        )
        with patch.object(ingest, "PdfReader", return_value=_Reader([partial_page])), patch.object(
            ingest, "ocr_first_page", return_value=ocr_page
        ):
            ok, reason = ingest.first_page_identity_ok(b"%PDF-test", item)
        self.assertTrue(ok, reason)
        self.assertIn("GSTAT/NAA first-page summary identity", reason)


if __name__ == "__main__":
    unittest.main()
