# Live-first tax-law collector report — 14 November 2026, 13:23:02 UTC

## Executive delta

- Discovery window used for this checkpoint: after the live manifest's 12:42:53 UTC checkpoint through 13:23:02 UTC.
- **New verified in-scope tax-law instruments: 0.** New dated legal-guidance versions: 0. New substantive tax judgment/order bodies: 0. New queue IDs: 0.
- **New official index leads:** the official eGazette homepage lists three 14-Nov weekly issues (CG-DL-W-14112026-277905/277906/277907), each described as multiple-ministry/multiple-subject. Their contents could not be retrieved, so none was tax-classified or promoted to the tax queue. The visible 14-Nov extraordinary entries were Bureau of Indian Standards, Road Transport and Highways, Railways and Rajya Sabha Secretariat; no Ministry of Finance tax row appeared in the surfaced recent list.
- **GSTAT recheck:** the existing BharatKosh administrative-circular candidate now appears in the official Latest Updates search result with 14-Nov-2026, while its detail-page result displays 13-Nov-2026 and the homepage tile displays 03-Nov-2026. The existing reconstitution notice also appears as 14-Nov in the Latest Updates/detail search results, while the Public Announcements archive/homepage still show the 01-Aug-2026 record and a 749 KB attachment. These are listing/UI observations only; the circular issue date, attachment, and any reconstituted notice version remain unverified. Both items were already queued; no duplicate IDs were added.
- The three 13-Nov eGazette Ministry of Finance candidates (IDs 277892, 277893 and 277899) remain in the live queue as metadata-only, unclassified candidates. No first page or direct binary was verified.
- New verified PDF binaries: **0**. Actual LFS payload bytes added this pass: **0**.

## Live GitHub state at start of write attempt

- Repository: `harshyadavv2456/NeuroTrom-legal`
- Main SHA: `5df1717bacaed70eedf3ad4774fac102855c57fa`
- Recursive tree SHA: `d9c0b4f922a40a129d833af281f044480c8ae358` (4,378 entries; not truncated)
- `research/download-queue.json`: blob `bc40dd5729d1ba104788cc51fbaf9a74cd65dc72`, 934 records / 934 unique IDs / 0 duplicates; 360 direct PDF URLs; 79 candidate PDF URLs (74 candidate-only); 500 records without either URL.
- `research/download-manifest.json`: blob `e1124358885c33bb35a1b7c141aae9af62b5eb28`, 2,714 records / 2,712 unique IDs / 2 duplicate IDs; 2,713 downloaded-status records and 1 pending record; 2,703 PDF paths; 1,819,848,171 total declared bytes (1,819,026,303 downloaded-status bytes; 821,868 pending bytes).
- The 11 non-PDF manifest paths are official JSON form/validation schemas, not missing PDFs; they declare 5,265,800 bytes. The 2,703 PDF paths all exist in the current tree.
- Manifest last-run summary at 12:42:53 UTC: 0 attempted entries, 0 failures, 0 new files, 0 bytes downloaded/archived, 816 permission skips and 9 per-item retry-cooldown skips. The legacy `www.incometaxindia.gov.in` manual cooldown remains active until 2026-11-15 04:20:21 UTC after 11 prior HTTP 403 responses.

## LFS/tree reconciliation

- Current tree: 2,724 PDF paths; 2,457 LFS-pointer-sized PDF blobs (322,010 bytes of pointer text in Git); 267 ordinary-Git PDF binaries (258,143,183 Git bytes).
- 2,436 pointer paths match manifest PDF paths; the manifest declares 1,556,439,188 payload bytes for those matched LFS objects. The other 21 pointer paths are one Finance Act 2025 alias and 20 sample/fixture PDFs.
- All 2,703 manifest PDF paths exist in the tree. Pointer text sizes are not media payload sizes. A full LFS payload materialization/rehash was not performed in this pass; therefore the 1,556,439,188 figure is manifest-declared payload size, not a fresh byte-transfer measurement.
- Notification 121/2026 remains `downloaded` with structured `media_verification.status=verified`: 421,278 bytes, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, `%PDF-` signature and first-page identity recorded.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded` / verified: 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, `%PDF-` signature and first-page identity recorded.
- Both pointer OIDs and sizes match their manifest records. Neither was requeued. The binaries were not re-materialized or rehashed in this pass.

## Official-source checks

- [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated statutory items still surfaced are Notification 141/2026 (dated 04-Nov, effective 01-Apr-2026; listed 06-Nov) and Notification 139/2026 (dated 30-Oct; listed 03-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted rules. No 13/14-Nov instrument surfaced.
- [CBIC-GST](https://cbic-gst.gov.in/): the visible HSNS notifications/advisories remain represented in the archive/queue. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search results still expose Notification 10/2026-Central Tax (Rate), dated 28-Oct; direct portal retrieval timed out/returned 502 in prior checks. Existing Notification 10/2026 candidates and Circulars 265/11/2026-GST and 266/12/2026-GST remain queued with primary-media/terms review pending.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release): the latest substantive material remains the 57th GST Council meeting recommendations dated 08-Oct-2026. Recommendations are nonbinding until implemented by operative instruments.
- [GSTAT Latest Updates](https://www.gstat.gov.in/Whats-new): current search-indexed listing shows the BharatKosh circular and bench-reconstitution notice as 14-Nov updates; detail results show 13-Nov for the BharatKosh circular and 14-Nov for reconstitution. [GSTAT Public Announcements](https://www.gstat.gov.in/announcements) still shows the older 01-Aug reconstitution entry with a 749 KB attachment. Direct detail pages timed out; no attachment URL or PDF binary was resolved.
- [Official eGazette](https://egazette.gov.in/): search-rendered homepage exposes 14-Nov weekly issue IDs 277905/277906/277907 and recent extraordinary rows. Direct weekly PDF opens were inaccessible. Prior GitHub Actions history records `SSL: CERTIFICATE_VERIFY_FAILED` for eGazette; TLS was not bypassed.
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/): no new tax-specific decision body was verified in this sweep. ITAT searches surfaced 12/13-Nov pronouncement/cause lists and administrative notices only; no signed individual tax decision body was verified.
- CESTAT final-order search remains CAPTCHA-gated (no bypass). GSTAT's E-Journal search result reports decisions only through 31-Aug-2026. MEA treaty database has returned HTTP 403 in prior checks. India Code's Act No. 43 of 1961 catalogue result is visible, but direct page retrieval timed out and does not establish the original as-enacted Gazette binary.
- **Runner reachability:** no source-host runner test occurred because the latest GitHub Actions job never allocated a runner. Web/search responses above are not evidence of GitHub Actions runner reachability.

## Actions / workflow status

- Latest scheduled Actions run: [#943](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43567229662), run ID `43567229662`, attempt 3, job `132415036786`.
- Attempts 1, 2 and 3 all failed before any visible step; the latest job has 0 visible steps and no runner allocation. Log retrieval returned 404 `BlobNotFound`. The exact platform-side startup cause is not exposed.
- Collector execution: false. Collector attempts/failures attributable to this run: 0 / 0. New verified PDFs: 0. Actual LFS bytes added: 0.
- The workflow YAML remains unchanged; it still orders live discovery before queue ingestion, keeps TLS verification enabled, and uses Git LFS for media.

## Historical backfill and unresolved blockers

- The 21 Finance Bill 2010 chapter/schedule/explanatory-document candidates added in the 06:05 UTC checkpoint remain metadata-only, `terms_review_pending`, and `candidate_pdf_url`-only. The official 2010-11 Budget index identifies them as Bill-stage/explanatory material, not the enacted Finance Act. The legacy terms page is inaccessible; no express reproduction licence or written permission was established.
- Highest-value remaining gaps: (1) original/as-enacted Income-tax Act 1961 and complete amendment/commencement history; (2) Income-tax Act 2025 provenance, original text and commencement/amendment history; (3) year-wise enacted Finance Acts, Bills and memoranda, including the enacted Finance Act 2010 binary and full Bill component set; (4) Income-tax Rules 1962/2026 and amending notifications/corrigenda, annual forms/schemas/validation rules; (5) CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; (6) treaties/protocols; (7) substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments/orders; and (8) full LFS payload rehash and reconciliation of unmatched pointer aliases.
- Coverage is incomplete; no subject/year catalogue is marked complete.

## Repository write attempt

A single Contents-API update was attempted to append the 13/14-Nov official GSTAT listing observations to the two existing queue records without changing their legal classification or setting a publication/effective date. The request ended with an HTTP/2 transport error before a commit response. A subsequent live read confirmed that main remained `5df1717bacaed70eedf3ad4774fac102855c57fa` and the queue blob remained `bc40dd5729d1ba104788cc51fbaf9a74cd65dc72`; **the queue update did not commit**. No alternate write route was used.
