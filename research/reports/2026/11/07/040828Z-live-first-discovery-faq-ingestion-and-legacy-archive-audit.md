# Live-first discovery, FAQ ingestion and legacy archive audit — 7 November 2026

**Corrected checkpoint:** 2026-11-07 09:46:24 IST (2026-11-07T04:16:24Z)  
**Main at correction start:** 267397e61473ea1a54551ae1e284ac7a03f35278  
**Official discovery interval:** 2026-11-07 03:40:36Z–2026-11-07T04:16:24Z

## Executive result

- No new official Indian tax-law instrument or substantive tax judgment was confirmed as newly published since the previous successful discovery check.
- A broader official Supreme Court Latest Orders scan found fifteen clear income-tax/customs/sales-tax party-title matches. All fifteen were already present in the live queue; **zero new queue IDs were added**.
- The A.S. Chattha Exim customs order listing (Diary 62586/2026) was already queued on 6-Nov-2026 at 12:11:41Z. Its direct PDF URL remains blank and its order body is unresolved.
- The latest completed ingestion workflow, Actions #818, archived one historical official FAQ PDF: 214,885 actual bytes uploaded to Git LFS. This is not a newly published law and was completed before this discovery check.
- Live main has 2,707 manifest records, 2,706 downloaded-status records, one pending record, 1,816,191,399 manifest-declared bytes and 485 unique queue records.

## 1. Official-release discovery

### New legal publications
No newly published official tax-law instrument or substantive tax judgment was confirmed in the interval. The current Income Tax e-Filing Latest News page lists:
- Notification 141/2026, instrument dated 4-Nov, published 6-Nov, effective 1-Apr-2026 — already queued.
- Notification 139/2026, dated 30-Oct and published 3-Nov — already archived.
- Notification 137/2026 and Notification 134/2026 — existing records.
The proposed 27-Oct Income-tax (Seventh Amendment) Rules entry remains a proposal, not enacted/operative rules.

The CBIC Tax Information Portal's latest dated entries visible in the runner check are through 28-Oct-2026. The GST Council press-release page lists the 57th meeting recommendations dated 8-Oct-2026 as its latest visible substantive press release; Council recommendations remain nonbinding until implemented by operative instruments. The eGazette listing responded with strict TLS, but targeted 7-Nov tax searches found no new tax instrument.

### Supreme Court order-list audit
The official [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) page was opened and searched across its current 1,165-line listing. Fifteen clear income-tax/customs/sales-tax party-title matches were checked against the live queue. All fifteen were already queued; no new queue ID was added.

Examples included:
- GX India Pvt. Ltd. v. Principal Commissioner of Customs, Diary 61212/2026.
- M/s ABB India Ltd. v. Commissioner of Customs, Diary 61284/2026.
- Commissioner of Customs v. M/s Sindhu Lakshmi Impex, Diary 40289/2025.
- Principal Commissioner of Income Tax v. M/s Cholamandalam MS General Insurance, Diary 21533/2026.
- Commissioner of Customs/Central Excise/Service Tax v. M/s Savita Oil Technologies, Diary 29357/2022.
- M/s HP India Sales Pvt. Ltd. v. Commissioner of Customs, Diary 53009/2026.
- Commissioner of Customs (Port) v. M/s A.S. Chattha Exim Pvt. Ltd., Diary 62586/2026.
- M/s MLA Metals v. Principal Commissioner of Customs (Import), Diary 57368/2026.
- S. Gugan v. Commissioner of Customs, Diary 8241/2026.
- Principal Commissioner of Income Tax 20 v. Sunil Babulal Doshi, Diary 63566/2026.
- Commissioner of Income Tax (Judicial)-3 v. Standard Operating Procedure of the Income Tax Department, Diary 9871/2017.
- Deputy Commissioner of Income Tax v. Daiwa Portfolio Advisory (India) Pvt. Ltd., Diary 7715/2025.
- Income Tax Officer, Ward 1, Eluru v. Bala Sreenivas Rao Somisetty, Diary 65781/2026.
- Principal Commissioner of Income Tax, Valsad v. Maheshwari Logistics Ltd., Diary 35116/2026.
- Commissioner of Sales Tax, Odisha v. Adhunik Metaliks Ltd., Diary 35397/2024.

The A.S. Chattha Exim queue record was created on 6-Nov-2026 at 12:11:41Z, before this run. Its official listing row gives the case title, Diary 62586/2026, order date 6-Nov and upload time 16:58:55 IST. The queue's PDF URL is blank; the order body and direct PDF binary are not resolved. No holding is inferred.

Ambiguous rows such as Jindal Fine Industries, Naturals Dairy and a DRI criminal matter were not queued because the official order body did not establish tax/customs relevance. No classification was inferred from title alone.

Other official source checks:
- Income Tax e-Filing Latest News: responded; Notification 141/2026 already queued, Notification 139/2026 already archived.
- CBIC-GST: home/sitemap/HSNS pages responded; no new instrument confirmed.
- GST Council: 57th meeting release/FAQ dated 8-Oct remains latest visible substantive release.
- eGazette: runner listing responded with strict TLS; no new 7-Nov tax item identified.
- ITAT: 6-Nov pronouncement indexes surfaced, but no individual substantive order body/PDF was resolved.
- GSTAT: four strict-TLS certificate-chain failures.
- DGTR: ten individual catalogue-node timeouts; general pages responded.
- India Code: homepage responded with zero parseable links.

## 2. Latest completed media ingestion — Actions #818

[Actions #818](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42334688533) was a workflow_dispatch run, completed successfully at 2026-11-07 03:41:22Z.

| Metric | Result |
|---|---:|
| Download attempts | 1 |
| New verified PDFs | 1 |
| Actual new LFS payload bytes | 214,885 |
| Download failures | 0 |
| Permission skips | 379 |
| Per-item cooldown skips | 9 |
| Existing priority LFS objects reverified | 33 |
| Existing priority payload bytes reverified | 36,369,157 |
| Priority LFS failures | 0 |
| Portal pages checked/responded | 50 / 36 |
| Index failures | 14 |

The new media item was historical guidance, not a newly published law:

**FAQ- ITR 7_Post processing queries.pdf**
- Source and final URL: https://www.incometax.gov.in/iec/foportal/sites/default/files/2023-11/FAQ-%20ITR%207_Post%20processing%20queries.pdf
- Path: documents/official/income-tax/undated/incometax-faq-20itr-207-post-20processing-queries-b1283cde-24bac6c5a6eb.pdf
- Actual bytes: 214,885.
- SHA-256 and LFS OID: 24bac6c5a6eb8199ae0bb6373725ed8381a78522aaa8a8f83f8dcbb06c95bb1a.
- LFS pointer payload size: 214,885 bytes; pointer blob: 131 bytes.
- Manifest flag: first_page_identity_verified=true; verification note records strict-TLS retrieval, PDF signature, parsed identity, byte count and SHA-256.
- Manifest publication_date is blank. The URL directory contains 2023-11, but no exact publication date is inferred.

The later manifest refresh at 03:48:38Z records a separate no-attempt/no-new-file pass. The #818 FAQ record and matching LFS pointer remain present in the current live manifest/tree.

## 3. Live archive snapshot

| Metric | Live value |
|---|---:|
| Queue records | 485 |
| Unique queue IDs | 485 |
| Duplicate queue IDs | 0 |
| Manifest records | 2,707 |
| Downloaded-status records | 2,706 |
| Pending manifest records | 1 |
| Total manifest-declared bytes | 1,816,191,399 |
| Downloaded-status declared bytes | 1,815,369,531 |
| Pending declared bytes | 821,868 |
| Manifest PDF records | 2,696 |
| Manifest JSON schema records | 11 |
| Modern media_verification.status=verified records | 33 |
| Records with first_page_identity_verified or modern verified status | 207 |

The current pending item is Titanium Dioxide Gazette 277401, declaring 821,868 bytes; first-page identity remains unresolved.

### Official archive path reconciliation
- Tree contains 2,429 PDF paths under documents/official/.
- Manifest contains exactly 2,429 corresponding official PDF path records.
- Missing official PDF paths: 0.
- Unindexed official PDF paths: 0.
- Twenty sample PDFs under samples/ are intentionally outside the official archive manifest.

### Legacy archive audit
The manifest also contains 267 PDF paths under archive/colab-v2.2/:
- All 267 have status=downloaded.
- Zero have a modern media_verification object.
- Zero have first_page_identity_verified=true.
- 187 legacy SHA-256 values exactly match a current documents/official/ record.
- 80 distinct legacy SHA-256 values do not match the current official archive.
- Five legacy records lack a source/final URL; four of those five are exact SHA duplicates of official archive documents. The remaining unique item is Finance Bill No. 3 of 2026, which must remain a Bill, not enacted law.

These legacy records are included in manifest-declared bytes, but downloaded status is not modern media verification. Preserve them; do not delete or promote until source, rights, PDF signature, first-page identity, byte count, SHA-256 and LFS pointer are independently reconciled.

## 4. Protected notifications

The live manifest and LFS pointers were rechecked:
- CBDT Notification 121/2026: 421,278 bytes; SHA/LFS OID 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA/LFS OID 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.
- CBIC Notification 03/2026-HSNS Cess: 578,866 bytes; SHA/LFS OID 062a8542511a587b2c778af42ac3955591b83365c5834da095273375edb90cd7.

All remain verified; none was requeued.

Notification 141/2026 remains queued and permission-permitted. Its next eligible retry is 2026-11-07T08:46:29Z. No retry is made before cooldown expiry.

## 5. Source blockers and schedule

- GSTAT: four strict-TLS certificate-chain failures.
- DGTR: ten individual catalogue-node timeouts.
- India Code: homepage responded with zero parseable links.
- Legacy Income Tax API: cooldown until 2026-11-08T02:36:15Z after 11 HTTP 403 failures.
- Nine per-item cooldown skips in #818; 379 permission skips.
- Telemetry mismatch: runner reports zero source-cooldown skips while listing www.incometaxindia.gov.in as an active/manual cooldown host.

The separate hourly automation remains enabled with no end date. Repository workflow cron remains 21 * * * * UTC. Latest schedule-triggered Actions run observed is #812 at 01:59:03Z; no later schedule event was present through 04:08:28Z. Workflow enabled-state API was not directly verified.

## 6. Next priorities

1. Resolve the A.S. Chattha Exim order body and direct official PDF URL.
2. Retry Notification 141/2026 only after its recorded cooldown.
3. Resolve Titanium Dioxide Gazette 277401 identity mismatch.
4. Audit the 80 distinct legacy archive PDFs and reconcile 187 duplicate SHA records without deletion.
5. Resolve GSTAT through an alternate official host with normal TLS verification.
6. Build case-level ITAT extraction rather than treating pronouncement indexes as judgments.
7. Continue the original Income-tax Acts, Finance Acts/Bills, GST Acts/rules, treaties, forms/schemas and substantive court/tribunal historical backfill.

No coverage-completeness claim is made.
