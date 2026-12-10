# Live-first official-source sweep — 23 November 2026, 01:05 IST

**Checked:** 2026-11-22T19:35:54Z UTC (2026-11-23 01:05:54 IST)  
**Discovery window:** 2026-11-22T18:42:45Z UTC to 2026-11-22T19:35:54Z UTC  
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Main at start:** `02c614ffdbb10d470ba2757928498797f9d8b660`

## Executive result

- **New verified official tax-law instruments:** 0.
- **New substantive tax judgment/order bodies verified:** 0.
- **New queue IDs added:** 0.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / document-download failures:** 0 / 0. The collector did not run because the latest Actions job failed before its first step.

This is a source-discovery and integrity checkpoint, not an ingestion-success claim.

## Current-release discovery

### Statutory and administrative sources

- **Income Tax Department:** the official Latest News surface still shows Notification 141/2026 (dated 04-Nov; displayed 06-Nov; effective 01-Apr-2026) and Notification 139/2026 (dated 30-Oct; displayed 03-Nov) as its newest dated statutory entries. The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted Rules. The homepage also displays undated FADS 2026 and integrated-payment-module guidance; existing FADS FAQ/manual candidates are already queued, and the payment-module notice has no dated instrument or PDF identity. [Official latest news](https://www.incometax.gov.in/iec/foportal/latest-news).
- **GST Council:** the latest press release remains the 57th-meeting recommendations dated 08-Oct-2026. These recommendations are nonbinding until implemented through an operative instrument. [Official press-release index](https://gstcouncil.gov.in/press-release).
- **CBIC:** the official Tax Information search surface did not reveal a dated item later than the 28-Oct batch. Direct opening of the portal timed out, so no new notification or circular was verified.
- **eGazette:** targeted 22/23-Nov searches surfaced no new in-scope tax instrument. Direct opening returned 502; the previously recorded GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. Strict TLS was retained.
- **Treaties:** no new DTAA/TIEA/MoU tax treaty or protocol was found in the official MEA treaty search surface.

### Courts and tribunals

- **Supreme Court:** the latest visible order date is 20-Nov-2026, with uploads on 21-Nov. Nine tax/customs-related 20-Nov order-listing candidates are already in the queue. Direct `view-pdf` routes returned a JavaScript loading shell; no signed order body or PDF binary was verified. [Latest Orders](https://www.sci.gov.in/latest-orders/).
- **Delhi High Court:** the 23-Nov pronouncement schedule PDF (11 pages) was accessible. Its listed matters did not show a tax-law decision; it is a schedule, not a judgment body. [Official listing](https://delhihighcourt.nic.in/web/announcements) · [PDF](https://delhihighcourt.nic.in/files/2026-11/announcements/j_23112026.pdf).
- **ITAT:** the official What's New/Notice Board surfaces 21-Nov WebEx details and 20-Nov pronouncement/cause-list PDFs. No new signed individual order body was verified; these lists were not classified as decisions. [What's New](https://itat.gov.in/page/whatsnew) · [Notice Board](https://itat.gov.in/judicial/notice_board).
- **CESTAT:** the latest surfaced 20-Nov item is procedural adjournment/notice material, not a substantive tax judgment. Final-order search remains CAPTCHA-gated; no bypass was attempted.
- **GSTAT:** the official E-Journal announcement still reports judgments through 31-Aug-2026; no later signed decision body was verified. [Official site](https://gstat.gov.in/).

## Queue and repository integrity

The live queue was re-fetched and fully parsed from main:

- **Queue:** 1,037 records; 1,037 unique IDs; 0 duplicates; updated `2026-11-22T19:08:45Z`; blob `880b90f12d6b012efac0a3b7ab075131d27ee766`.
- Compared with the previous queue blob `55bbfe9a57a72e90191f09f8208aa02da95f9ea4`, there were **0 added IDs, 0 removed IDs, and 1 changed record**. The existing Gazette 278058 candidate was enriched to identify **CBIC Notification 94/2026-Customs (N.T.), S.O. 6293(E)** and its official PDF URL. This was committed separately at `02c614ffdbb10d470ba2757928498797f9d8b660` on 22-Nov 19:27:28Z; it is metadata enrichment, not archived media.
- The nine Supreme Court tax/customs order listings dated 20-Nov are already represented in the queue. The existing FADS supplementary-FAQ/manual candidates are also queued; the legacy Income Tax host returned 403, so the date and binary identity remain unresolved.

The live manifest was re-fetched and fully parsed:

- **Manifest records:** 2,716; unique IDs: 2,714; duplicate IDs: 2.
- **Downloaded status:** 2,715; **pending identity verification:** 1.
- **Manifest-declared bytes:** 1,820,669,294.
- Pending item: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate`, still `pending_identity_verification`; the first-page identity mismatch remains unresolved.

The recursive main tree contains 4,470 entries and 2,726 PDF paths: 2,459 pointer-sized PDF blobs and 267 ordinary Git PDF blobs. These are tree/pointer counts, not a measurement of LFS payload bytes transferred this run.

### Protected notification checks

- **Notification 121/2026:** LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes; manifest status, SHA-256 and declared size match.
- **Notification 3/2026:** LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes; manifest status, SHA-256 and declared size match.

Neither raw LFS payload was fetched and rehashed in this run. Neither item was requeued.

## Historical backfill: next high-value gaps

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment/commencement chain.
2. Original Income-tax Rules, 1962, especially **S.O. 969(E), 26-Mar-1962**, and the full amending/corrigendum chain.
3. Finance Acts, Finance Bills and memoranda by year, particularly 2009–2014.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 transition/version history.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. Treaty/protocol versions and entry-into-force/effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or pronouncement schedules.
8. Annual forms, instructions, schemas and validation rules; then unmatched LFS pointers and legacy paths.

A useful historical cross-reference was confirmed: official Income Tax Department Notification 31/2016 dated 05-May-2016 cites S.O. 969(E), 26-Mar-1962 as the principal Income-tax Rules. It does **not** provide the original 1962 text; the original binary and full amendment chain remain unresolved. [Official 2016 notification PDF](https://www.incometaxindia.gov.in/documents/20117/6507198/Notification31_2016.pdf/c681a186-0feb-5c3a-237e-20a087b05e2a?t=1765418843920&version=1.0).

## Workflow and automation status

- Latest Actions run **[#1005](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45055914272)** was a manual `workflow_dispatch`, attempt 2, and failed before the first step. Job `137312698748` had zero steps; log retrieval returned `404 BlobNotFound`. The exact infrastructure cause was not exposed.
- Latest scheduled Actions run **[#1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084)**, attempt 3, also failed before steps. No collector, source probe, PDF validation or LFS upload ran.
- Workflow YAML still declares `21 * * * *` UTC. The GitHub workflow enabled-state API could not be independently verified.
- The separate hourly automation was directly confirmed enabled, with no end date, not paused or cancelled. Its current run is recorded in progress. No schedule setting was changed.

**Runner-side host checks:** none. All source observations above are web-reader/search-layer observations only; no host is claimed as runner-tested.

## Safety and disposition

No TLS verification was disabled; no alternate write route or third-party mirror was used; no PDF media was fabricated or uploaded; queue and manifest were not modified by this run. The source registry, coverage notes, backfill plan and run report are being reconciled with this evidence. Coverage remains incomplete.
