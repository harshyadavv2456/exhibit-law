import unittest
from datetime import datetime, timedelta, timezone
from scripts import ingest_official_pdfs as ingest
from scripts import queue_official_portal_backfill as portal

# Notices in the live-update tests are dated a few days before today, so the 30-day "recent" window never ages them out
# (the fixed date 13.11.2026 made the hourly collector fail from 13 Dec 2026 on).
RECENT = datetime.now(timezone.utc).date() - timedelta(days=5)

class CollectionPermissionGuardTests(unittest.TestCase):
    def test_missing_permission_blocks(self):
        self.assertIn("collection_permission is missing",ingest.collection_permission_block_reason({"document_id":"x"}))
    def test_permission_required_blocks(self):
        self.assertTrue(ingest.collection_permission_block_reason({"collection_permission":"permission_required_before_reproduction","collection_permission_status":"permission_required"}))
    def test_terms_review_and_not_authorized_block(self):
        self.assertTrue(ingest.collection_permission_block_reason({"collection_permission":"terms_review_pending"}))
        self.assertTrue(ingest.collection_permission_block_reason({"collection_permission":"not_authorized_for_automated_collection_under_source_terms"}))
    def test_public_official_document_allowed(self):
        self.assertEqual("",ingest.collection_permission_block_reason({"collection_permission":"public_official_document"}))
    def test_permission_evidence_allows(self):
        self.assertEqual("",ingest.collection_permission_block_reason({"collection_permission":"permission_required_before_reproduction","permission_granted":True,"permission_basis":"written_permission","permission_evidence_url":"https://example.gov.in/permission.pdf"}))
    def test_permission_evidence_without_basis_does_not_allow(self):
        self.assertTrue(ingest.collection_permission_block_reason({"collection_permission":"permission_required_before_reproduction","permission_granted":True,"permission_evidence_url":"https://example.gov.in/permission.pdf"}))

    def test_pending_third_party_copyright_review_blocks_reproduction(self):
        item = {
            "pdf_url":"https://www.naa.gov.in/docs/order.pdf",
            "collection_permission":"public_reproduction_licence_subject_to_third_party_exclusion",
            "collection_permission_status":"public_reproduction_licence",
            "permission_granted":True,
            "third_party_copyright_review_required":True,
        }
        self.assertIn("third-party copyright review is pending", ingest.collection_permission_block_reason(item))

    def test_cleared_third_party_copyright_review_allows_reproduction(self):
        item = {
            "pdf_url":"https://www.naa.gov.in/docs/order.pdf",
            "collection_permission":"public_reproduction_licence_subject_to_third_party_exclusion",
            "collection_permission_status":"public_reproduction_licence",
            "permission_granted":True,
            "third_party_copyright_review_required":True,
            "third_party_copyright":False,
        }
        self.assertEqual("", ingest.collection_permission_block_reason(item))

    def test_courier_candidate_marked_permission_required(self):
        c=portal.collect_candidate({"href":"/documents/advisory-01.pdf","text":"Download PDF","context":"ECCS Advisory No. 01/2026"},"https://courier.cbic.gov.in/advisories.jsp","ECCS Advisory")
        self.assertIsNotNone(c)
        self.assertEqual(c["collection_permission"],"permission_required_before_reproduction")
        self.assertEqual(c["collection_permission_status"],"permission_required")
        self.assertTrue(ingest.collection_permission_block_reason(c))


    def test_policy_page_is_not_a_written_permission_grant(self):
        item = {"pdf_url":"https://dgtr.gov.in/test.pdf","permission_granted":True,"permission_basis":"written_permission","collection_permission_evidence_url":"https://dgtr.gov.in/en/website-policy"}
        self.assertIn("DGTR Website Policy", ingest.collection_permission_block_reason(item))

    def test_dgtr_host_blocks_public_official_metadata(self):
        self.assertIn("DGTR Website Policy", ingest.collection_permission_block_reason({"pdf_url":"https://dgtr.gov.in/test.pdf","collection_permission":"public_official_document"}))

    def test_gst_council_host_requires_permission(self):
        self.assertIn("GST Council Copyright Policy", ingest.collection_permission_block_reason({"pdf_url":"https://www.gstcouncil.gov.in/test.pdf","collection_permission":"public_official_document"}))

    def test_setu_host_terms_pending(self):
        self.assertIn("SETU reproduction policy", ingest.collection_permission_block_reason({"pdf_url":"https://setu.dgtr.gov.in/test.pdf","collection_permission":"public_official_document"}))

    def test_income_tax_india_host_terms_pending(self):
        self.assertIn("all-rights-reserved", ingest.collection_permission_block_reason({"pdf_url":"https://www.incometaxindia.gov.in/test.pdf","collection_permission":"public_official_document"}))

    def test_cbic_host_terms_pending(self):
        self.assertIn("no general reproduction licence", ingest.collection_permission_block_reason({"pdf_url":"https://cbic-gst.gov.in/test.pdf","collection_permission":"public_official_document"}))

    def test_cestat_host_requires_permission_for_commercial_reproduction(self):
        for host in ("cestat.gov.in", "www.cestat.gov.in"):
            item = {"pdf_url":f"https://{host}/final-order.pdf","collection_permission":"public_official_document"}
            self.assertIn("CESTAT Copyright Policy", ingest.collection_permission_block_reason(item))

    def test_mea_host_requires_written_permission(self):
        for host in ("mea.gov.in", "www.mea.gov.in"):
            item = {"pdf_url":f"https://{host}/Portal/LegalTreatiesDoc/protocol.pdf","collection_permission":"public_official_document"}
            self.assertIn("MEA Copyright Policy", ingest.collection_permission_block_reason(item))
            self.assertEqual(ingest.source_host_key(f"https://{host}/protocol.pdf"), "www.mea.gov.in")

    def test_mea_portal_candidate_metadata_requires_permission(self):
        for host in ("mea.gov.in", "www.mea.gov.in"):
            meta = portal.collection_permission_metadata_for_host(host)
            self.assertEqual(meta["collection_permission"], "permission_required_before_reproduction")
            self.assertFalse(meta["permission_granted"])
            self.assertIn("MEA Copyright Policy", meta["collection_permission_note"])

    def test_indiacode_new_domain_terms_pending(self):
        for host in ("indiacode.gov.in", "www.indiacode.gov.in"):
            item = {"pdf_url":f"https://{host}/bitstream/act.pdf","collection_permission":"public_official_document"}
            self.assertIn("India Code", ingest.collection_permission_block_reason(item))

    def test_efiling_public_reproduction_licence(self):
        u="https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies"
        item={"pdf_url":"https://www.incometax.gov.in/test.pdf","permission_granted":True,"permission_basis":"public_reproduction_licence","permission_evidence_url":u,"third_party_copyright":False}
        self.assertEqual("",ingest.collection_permission_block_reason(item))

    def test_efiling_licence_excludes_third_party_material(self):
        u="https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies"
        item={"pdf_url":"https://www.incometax.gov.in/test.pdf","permission_granted":True,"permission_basis":"public_reproduction_licence","permission_evidence_url":u,"third_party_copyright":True}
        self.assertIn("third-party exclusion",ingest.collection_permission_block_reason(item))

    def test_verified_gazette_exception_for_non_act(self):
        u="https://egazette.gov.in/WriteReadData/2026/277559.pdf"
        item={"pdf_url":u,"document_class":"notification","official_gazette_publication_verified":True,"official_gazette_pdf_url":u,"legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_i"}
        self.assertEqual("",ingest.collection_permission_block_reason(item))

    def test_gazette_exception_does_not_cover_standalone_act(self):
        u="https://egazette.gov.in/WriteReadData/2026/finance-act.pdf"
        item={"pdf_url":u,"document_class":"finance-act","official_gazette_publication_verified":True,"official_gazette_pdf_url":u,"legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_i"}
        reason=ingest.collection_permission_block_reason(item)
        self.assertTrue(reason)                               # blocked: the s.52(1)(q)(i) exception does not cover an Act
        self.assertIn("excludes Acts",reason)

    def test_gazette_exception_accepts_www_official_host(self):
        u="https://www.egazette.gov.in/WriteReadData/2026/277559.pdf"
        item={"pdf_url":u,"document_class":"notification","official_gazette_publication_verified":True,"official_gazette_pdf_url":u,"legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_i","collection_permission":"terms_review_pending"}
        self.assertEqual("",ingest.collection_permission_block_reason(item))

    def test_gazette_exception_rejects_mirrors_and_noncanonical_urls(self):
        urls=(
            "https://mirror.example/WriteReadData/2026/277559.pdf",
            "https://egazette.gov.in/download/277559.pdf",
            "http://egazette.gov.in/WriteReadData/2026/277559.pdf",
            "https://egazette.gov.in/WriteReadData/2026/277559.pdf?download=1",
        )
        for u in urls:
            item={"pdf_url":u,"document_class":"notification","official_gazette_publication_verified":True,"official_gazette_pdf_url":u,"legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_i","collection_permission":"terms_review_pending"}
            with self.subTest(url=u):
                reason=ingest.collection_permission_block_reason(item)
                self.assertTrue(reason)                       # blocked: only the exact canonical Gazette PDF qualifies

    def test_gazette_exception_requires_download_url_to_match_official_pdf_url(self):
        item={"pdf_url":"https://egazette.gov.in/WriteReadData/2026/277559.pdf","document_class":"notification","official_gazette_publication_verified":True,"official_gazette_pdf_url":"https://mirror.example/WriteReadData/2026/277559.pdf","legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_i","collection_permission":"terms_review_pending"}
        reason=ingest.collection_permission_block_reason(item)
        self.assertTrue(reason)
        self.assertIn("exact canonical Gazette PDF",reason)

    def test_verified_court_order_exception(self):
        item={"pdf_url":"https://api.sci.gov.in/order.pdf","legal_exception_verified":True,"legal_exception_basis":"copyright_act_52_1_q_iv","court_prohibition_verified":False}
        self.assertEqual("",ingest.collection_permission_block_reason(item))

    def test_permission_metadata_helper_does_not_use_dgtr_policy_as_grant(self):
        meta=portal.collection_permission_metadata_for_host("dgtr.gov.in")
        self.assertFalse(meta["permission_granted"])
        self.assertEqual("",meta["permission_evidence_url"])
        self.assertIn("permission_required",meta["collection_permission_status"])

    def test_permission_metadata_helper_uses_efiling_public_licence(self):
        meta=portal.collection_permission_metadata_for_host("www.incometax.gov.in")
        self.assertTrue(meta["permission_granted"])
        self.assertEqual("public_reproduction_licence",meta["permission_basis"])

    def test_verified_dgtr_recruitment_record_is_excluded_by_exact_url_and_page(self):
        url = "https://dgtr.gov.in/sites/default/files/2026-11/Result%20LEGAL_0001.pdf"
        page = "https://dgtr.gov.in/en/career/result-interview-held-22102026-and-23102026-engagement-independent-consultants-contract"
        self.assertTrue(portal.is_verified_non_tax_dgtr_url(url))
        self.assertTrue(portal.is_verified_non_tax_dgtr_page(page))
        candidate = portal.collect_candidate(
            {"href": url, "text": "Download PDF"},
            page,
            "Result of interview for Young Professional/Associate",
        )
        self.assertIsNone(candidate)
        kept, removed = portal.remove_verified_non_tax_dgtr_items([
            {"document_id": "dgtr-recruitment", "pdf_url": url, "source_page_url": page}
        ])
        self.assertEqual(kept, [])
        self.assertEqual(len(removed), 1)

    def test_uninspected_gst_council_vacancy_url_remains_scope_review(self):
        url = "https://gstcouncil.gov.in/sites/default/files/2026-08/vacancy-circular-and-procedure-guidelines-for-engangement_0.pdf"
        self.assertFalse(portal.is_verified_non_tax_gstcouncil_url(url))
        candidate = portal.collect_candidate(
            {
                "href": url,
                "text": "Download PDF",
                "row_text": "Vacancy Circular to engage Consultant Grade-1 on contractual basis",
            },
            "https://www.gstcouncil.gov.in/what-s-new?page=0",
            "What's New",
        )
        self.assertIsNotNone(candidate)
        self.assertEqual(candidate["document_class"], "scope-review")
        self.assertFalse(candidate["permission_granted"])
        self.assertEqual(candidate["collection_permission_status"], "permission_required")
        kept, removed = portal.remove_verified_non_tax_gstcouncil_items([
            {"document_id": "gstcouncil-vacancy", "pdf_url": url}
        ])
        self.assertEqual(len(kept), 1)
        self.assertEqual(removed, [])

    def test_jnch_host_requires_written_permission(self):
        for host in ("jawaharcustoms.gov.in", "www.jawaharcustoms.gov.in"):
            meta = portal.collection_permission_metadata_for_host(host)
            self.assertEqual(meta["collection_permission"], "permission_required_before_reproduction")
            self.assertEqual(meta["collection_permission_status"], "permission_required")
            self.assertFalse(meta["permission_granted"])
            self.assertIn("all-rights-reserved", meta["collection_permission_note"])
            item = {"pdf_url": f"https://{host}/pdf/PN-2026/pn%20143.pdf", "collection_permission": "public_official_document"}
            self.assertIn("all-rights-reserved", ingest.collection_permission_block_reason(item))

    def test_jnch_public_notice_143_is_recent_customs_guidance_but_not_archivable(self):
        candidate = portal.collect_candidate(
            {
                "href": "https://jawaharcustoms.gov.in/pdf/PN-2026/pn%20143.pdf",
                "text": "Subject: Status of filing of Annual RoDTEP Return (ARR) for FY 2023-24",
                "row_text": "PN 143/2026 | Subject: Status of filing of Annual RoDTEP Return (ARR) for FY 2023-24 and revocation of alerts in ICES 1.5 for generation of eligible RoDTEP scrolls | " + RECENT.strftime("%d.%m.%Y"),
            },
            "https://jawaharcustoms.gov.in/information.aspx?PageID=3899",
            "Public Notice 2026",
        )
        self.assertIsNotNone(candidate)
        self.assertTrue(candidate["document_id"].startswith("jnch-"))
        self.assertEqual(candidate["document_type"], "CBIC Customs public notice (administrative guidance)")
        self.assertEqual(candidate["document_class"], "official-guidance")
        self.assertEqual(candidate["category"], "customs")
        self.assertEqual(candidate["publication_date"], RECENT.isoformat())
        self.assertIn("PN 143/2026", candidate["identity_terms"])
        self.assertTrue(portal.jnch_candidate_in_live_scope(candidate))
        self.assertTrue(ingest.collection_permission_block_reason(candidate))

    def test_jnch_live_filter_excludes_routine_egm_error_lists(self):
        candidate = {
            "pdf_url": "https://jawaharcustoms.gov.in/pdf/PN-2026/pn%20142.pdf",
            "title": "PN 142/2026 Public Notice containing list of EGM Errors for October 2026",
            "publication_date": RECENT.isoformat(),
            "identity_terms": ["PN 142/2026"],
        }
        self.assertFalse(portal.jnch_candidate_in_live_scope(candidate))


    def test_supreme_court_public_reproduction_licence_requires_attribution_and_no_third_party(self):
        policy = "https://www.sci.gov.in/website-policies/"
        for host in ("www.sci.gov.in", "sci.gov.in", "api.sci.gov.in", "webapi.sci.gov.in"):
            item = {
                "pdf_url": f"https://{host}/supremecourt/2026/test.pdf",
                "collection_permission": "public_reproduction_licence_subject_to_third_party_exclusion",
                "collection_permission_status": "public_reproduction_licence",
                "permission_granted": True,
                "permission_basis": "public_reproduction_licence",
                "permission_evidence_url": policy,
                "collection_permission_evidence_url": policy,
                "third_party_copyright_review_required": True,
                "third_party_copyright": False,
            }
            with self.subTest(host=host):
                self.assertEqual("", ingest.collection_permission_block_reason(item))

    def test_supreme_court_public_licence_does_not_cover_identified_third_party_material(self):
        policy = "https://www.sci.gov.in/website-policies/"
        item = {
            "pdf_url": "https://www.sci.gov.in/supremecourt/2026/test.pdf",
            "collection_permission": "public_reproduction_licence_subject_to_third_party_exclusion",
            "collection_permission_status": "public_reproduction_licence",
            "permission_granted": True,
            "permission_basis": "public_reproduction_licence",
            "permission_evidence_url": policy,
            "collection_permission_evidence_url": policy,
            "third_party_copyright_review_required": True,
            "third_party_copyright": True,
        }
        self.assertIn("third-party copyright review is pending", ingest.collection_permission_block_reason(item))

    def test_delhi_high_court_requires_written_permission_for_reproduction(self):
        for host in ("delhihighcourt.nic.in", "www.delhihighcourt.nic.in"):
            item = {
                "pdf_url": f"https://{host}/app/showFileJudgment/test.pdf",
                "collection_permission": "permission_required_before_reproduction",
                "collection_permission_status": "permission_required",
                "permission_granted": False,
                "collection_permission_evidence_url": "https://delhihighcourt.nic.in/web/copyright-policy",
            }
            with self.subTest(host=host):
                self.assertIn("High Court of Delhi Copyright Policy", ingest.collection_permission_block_reason(item))

    def test_delhi_high_court_terms_prevent_unverified_court_judgment_exception(self):
        item = {
            "pdf_url": "https://delhihighcourt.nic.in/app/showFileJudgment/test.pdf",
            "collection_permission": "permission_required_before_reproduction",
            "collection_permission_status": "permission_required",
            "legal_exception_verified": True,
            "legal_exception_basis": "copyright_act_52_1_q_iv",
            "court_prohibition_verified": True,
        }
        self.assertIn("High Court of Delhi Copyright Policy", ingest.collection_permission_block_reason(item))

    def test_megpns_reproduction_licence_requires_item_level_third_party_review(self):
        for host in ("megpns.gov.in", "www.megpns.gov.in"):
            item = {
                "pdf_url": f"https://{host}/gazette/2012/02/16-02-12-VII.pdf",
                "collection_permission": "public_reproduction_licence_subject_to_third_party_exclusion",
                "collection_permission_status": "public_reproduction_licence",
                "permission_granted": True,
                "permission_basis": "public_reproduction_licence",
                "permission_evidence_url": "https://megpns.gov.in/terms.html",
                "third_party_copyright_review_required": True,
            }
            with self.subTest(host=host):
                self.assertIn(host, ingest.EXPLICIT_HOSTS)
                self.assertIn(
                    "third-party copyright review is pending",
                    ingest.collection_permission_block_reason(item),
                )
                item["third_party_copyright"] = False
                self.assertEqual("", ingest.collection_permission_block_reason(item))

    def test_megpns_identified_third_party_material_remains_blocked(self):
        item = {
            "pdf_url": "https://megpns.gov.in/gazette/2012/02/16-02-12-VII.pdf",
            "collection_permission": "public_reproduction_licence_subject_to_third_party_exclusion",
            "collection_permission_status": "public_reproduction_licence",
            "permission_granted": True,
            "permission_basis": "public_reproduction_licence",
            "permission_evidence_url": "https://megpns.gov.in/terms.html",
            "third_party_copyright_review_required": True,
            "third_party_copyright": True,
        }
        self.assertIn(
            "third-party copyright review is pending",
            ingest.collection_permission_block_reason(item),
        )

    def test_egazette_requires_verified_reuse_authority(self):
        for host in ("egazette.gov.in", "www.egazette.gov.in"):
            # Synthetic canonical path fixture only; it is not a real Gazette URL.
            url = f"https://{host}/WriteReadData/2026/123456.pdf"
            item = {
                "pdf_url": url,
                "collection_permission": "public_official_document",
            }
            with self.subTest(host=host):
                reason = ingest.collection_permission_block_reason(item)
                self.assertIn("No blanket reproduction licence", reason)

                # A verified Official Gazette notification may pass the
                # narrow section 52(1)(q)(i) exception only for its exact URL.
                item.update({
                    "collection_permission": "terms_review_pending",
                    "legal_exception_verified": True,
                    "legal_exception_basis": "copyright_act_52_1_q_i",
                    "official_gazette_publication_verified": True,
                    "official_gazette_pdf_url": url,
                    "document_class": "gazette-notification",
                })
                self.assertEqual("", ingest.collection_permission_block_reason(item))

                # The same exception must never be used for an Act of a Legislature.
                item["document_class"] = "act"
                self.assertIn("No blanket reproduction licence", ingest.collection_permission_block_reason(item))

if __name__=="__main__":
    unittest.main()

    def test_nac_host_terms_review_pending(self):
        for host in ("naccustoms.gov.in", "www.naccustoms.gov.in"):
            item = {"pdf_url":f"https://{host}/uploads/annexureB/test.pdf","collection_permission":"public_official_document"}
            self.assertIn("NAC policy", ingest.collection_permission_block_reason(item))
            meta = portal.collection_permission_metadata_for_host(host)
            self.assertEqual(meta["collection_permission"], "terms_review_pending")
            self.assertFalse(meta["permission_granted"])
            self.assertIn("appropriate permission wherever required", meta["collection_permission_note"])

    def test_nac_court_order_statutory_exception_overrides_host_terms_hold(self):
        item = {
            "pdf_url":"https://naccustoms.gov.in/uploads/annexureC/test.pdf",
            "collection_permission":"terms_review_pending",
            "collection_permission_status":"terms_review_pending",
            "legal_exception_verified":True,
            "legal_exception_basis":"copyright_act_52_1_q_iv",
            "court_prohibition_verified":False,
        }
        self.assertEqual("", ingest.collection_permission_block_reason(item))
