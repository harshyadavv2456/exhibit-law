# Live-first checkpoint — 22-Nov-2026 22:45 IST / 2026-11-22T17:15:16Z

## Discovery first

**New official tax-law publications verified since the 16:50:09Z checkpoint: 0.** The official listings checked in this pass did not expose a later-dated in-scope instrument or substantive tax order. This is a source-scoped negative finding, not a claim that every Indian court and government catalogue was exhaustively swept.

- **CBDT / e-Filing:** the official latest-news page still shows Notification No. 141/2026 (notification date 04-Nov-2026; posted 06-Nov-2026; stated effect from 01-Apr-2026) and Notification No. 139/2026 (notification date 30-Oct-2026; posted 03-Nov-2026) as its latest dated statutory entries. No later dated statutory item was visible.
- **CBIC:** the official Tax Information portal still shows Notification No. 10/2026-Central Tax (Rate), dated 28-Oct-2026, as its latest dated notification entry. The CBIC-GST homepage's Notification No. 03/2026-HSNS Cess is an older item dated 20-May-2026, G.S.R. 381(E), and is already represented in the archive; it was not requeued.
- **GST Council:** the press-release catalogue still lists the 57th-meeting recommendations dated 08-Oct-2026. The 47-page FAQ PDF is already represented by the existing queued guidance record and existing LFS pointer. Its publication date remains unknown (08-Oct is the meeting date); treat it as nonbinding explanatory guidance, not enacted law. No duplicate was added.
- **Supreme Court:** the official Latest Orders page still shows the same 12 explicit tax/revenue-related order listings uploaded 21-Nov-2026, with order dates 17–20-Nov: Subhash Iyyappan, J.R.D. Industries, R.K. Impex, HMD Exim, Jajodia Finance, Om Siddhakala Associates, Mantola Co-operative Thrift and Credit Society, Chief General Manager BSNL, Sunil Babulal Doshi, Spice Island Apparel, Rakesh Dhamir and Dr Smitas Herbal Laboratories. These are listing metadata only; no holding or order body is inferred. The Sasmita Investments entry remains a scope-review lead. These candidates were already persisted in the queue by the preceding checkpoint.
- **ITAT:** the official What's New page shows a 21-Nov WebEx notice and 20-Nov pronouncement/cause lists; no new signed individual order body was verified.
- **CESTAT / GSTAT:** CESTAT's official home page reports last updated 14-Oct-2026; the final-order search remains CAPTCHA-gated. GSTAT's official homepage announces its E-Journal reporting judgments through 31-Aug-2026. No later signed order body was verified in this pass.
- **eGazette / treaty sources:** the eGazette root timed out in web research; no later Gazette item was verified. No new MEA treaty protocol surfaced in the targeted search. The previous runner-side eGazette TLS certificate-verification failure remains unresolved and was not bypassed.

Official source pages:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/
- https://gstcouncil.gov.in/press-release
- https://gstcouncil.gov.in/
- https://gstcouncil.gov.in/sites/default/files/2026-10/faqs_on_recommendations_made_in_57th_gst_council_meeting.pdf
- https://www.sci.gov.in/latest-orders/
- https://itat.gov.in/page/whatsnew
- https://cestat.gov.in/
- https://gstat.gov.in/
- https://egazette.gov.in/
- https://www.mea.gov.in/treaty.htm

## Live repository state

- **Main SHA:** `00d4a5b09a6cbfb4fe6be2a95c5cc8b8c2e704fa`.
- **Queue:** live blob `55bbfe9a57a72e90191f09f8208aa02da95f9ea4`, 3,975,939 bytes. The last fully parsed count, from the 22:20 IST checkpoint, is **1,037 records / 1,037 unique / 0 duplicate IDs**. The blob SHA is unchanged. The 3.98 MB JSON exceeds the connected file reader's content limit, so the count is explicitly the latest parsed snapshot, not a fresh parse in this pass.
- **Manifest:** live blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes. The last fully parsed inventory remains **2,716 records / 2,714 unique / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 manifest-declared bytes**. The blob SHA is unchanged. These are manifest claims, not a full archive payload rehash.
- **Current Git tree:** 4,467 entries; 2,726 PDF paths; 2,459 LFS pointer-text blobs (322,272 Git bytes); 267 ordinary Git PDF blobs (258,143,183 Git bytes). Pointer-text bytes are not LFS payload bytes.
- **Protected records:** live pointer text for Notification 121/2026 still declares SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` and size 421,278 bytes. Notification 3 of 2026 still declares SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` and size 929,515 bytes. These pointer values match the prior manifest snapshot; the PDF payloads were not downloaded or rehashed in this pass. Neither record was requeued.

## Media and workflow

- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / document-level failures:** 0 / 0; the collector did not start.
- I retried the failed job from scheduled run [#1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084) through the normal authenticated GitHub rerun action. The rerun was accepted, but attempt 3 failed at 17:15:16Z. Job 137287884322 reports `runner_id: 0`, empty runner name and `steps: []`; authorized log retrieval returned 404 `BlobNotFound`. No runner execution is evidenced, and the exact pre-run infrastructure cause is unavailable.
- The workflow file on main still declares hourly cron `21 * * * *` UTC and places official discovery before ingestion. The workflow-state endpoint is not exposed by the connected reader, so enabled-state is not independently verified here. No disable, pause or cancellation action was taken.

## Historical coverage

No subject/year catalogue family was reconciled in this pass. Coverage remains incomplete. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and its complete amendment/commencement chain.
2. Original Income-tax Rules, 1962, including S.O. 969(E), and amendment/corrigendum history.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement/transition history.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 Rules, CBIC notifications, circulars and orders.
6. Treaty/protocol versions and effective-date history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointers, unmanifested legacy PDFs and the pending Gazette identity-verification record.

No completeness claim is made.
