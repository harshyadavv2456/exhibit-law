# Live-first official-release sweep and Customs/court-order source resolution

**Run time:** 3 November 2026, 06:42 IST (01:12:27 UTC)  
**Discovery window:** 2026-11-03T00:08:26Z to 2026-11-03T01:12:27Z  
**Main at start:** `51a56b94938384fefb8d32ec902275bad664b100`

## Executive delta

- New primary-verified tax-law instruments: **0**.
- New primary-verified recent releases: **0**.
- New queue candidates: **2** (one official Customs public notice; one court-order lead pending official court copy).
- New PDFs verified by this orchestration: **0**.
- Actual new LFS bytes uploaded by this orchestration: **0**.
- Current queue after update: **326 documents, 326 unique IDs, 0 duplicates**.
- Manifest unchanged: **2,704 records; 2,703 downloaded; 1 pending identity review; 1,814,974,366 declared total bytes** (last independently reconciled totals; current live manifest summary shows no new files/bytes).

## 1. New official-source checks

### eGazette

The latest visible official search result surfaced Gazette 277575 dated 2 November 2026 (Rural Development Rules; outside tax scope). Gazette 277574 (Ministry of Finance, 1 November) remains in the manifest with an unresolved constituent instrument identity. No new 3-Nov tax instrument was verified. The direct eGazette host remains subject to known strict-TLS/time-out issues; no verification bypass was used.

### CBDT / Income Tax

The official Income Tax notifications route rendered as a dynamic shell without independently dated new rows. The latest previously verified item remains Notification 137/2026 (27 October), already represented by the archived Gazette 277288 record. It was not requeued.

### CBIC / GST

The official CBIC Tax Information Portal still shows 28 October 2026 as the latest dated batch, including Notification 10/2026-Central Tax (Rate), already queued. Direct portal retrieval timed out in prior runner checks. No newer dated CBIC instrument was independently verified.

The GST Council homepage continues to list the 57th-meeting recommendations and FAQ dated 8 October 2026. These recommendations remain nonbinding until implemented by operative instruments.

### DGTR — existing candidate rechecked, not requeued

The official DGTR homepage and linked official PDF identify the already-queued communication dated 2 November 2026:
- File No. 6/66/2026-DGTR.
- SETU Case ID AD/OI/067/2026.
- Anti-dumping investigation concerning Copolymer Polyol of hydroxyl value >= 23.5 from China PR.
- Polyester Polyol with hydroxyl value >= 23.5 is excluded from the PUC scope.
- No PCN methodology was proposed.
- Questionnaire response deadline: 17 November 2026.

This is procedural trade-remedy material, not a duty-imposition notification or core tax-law instrument. DGTR's reproduction-permission hold remains; no binary was downloaded.

Official sources:
- https://www.dgtr.gov.in/en
- https://dgtr.gov.in/sites/default/files/2026-11/PUC%20PCN%20Notification%20%285%29.pdf
- https://dgtr.gov.in/en/website-policy

## 2. New queue work — JNCH Public Notice 136/2026

The official JNCH Public Notice 2026 catalogue lists PN 136/2026 dated **27 October 2026**:

**Subject:** Interim stay by the Bombay High Court of Suspension Order No. 05/2026 dated 10 August 2026 and Public Notice No. 96/2026 in the case of Aegon Shipping India Pvt. Ltd.

Official catalogue:
https://www.jawaharcustoms.gov.in/information.aspx?PageID=3899

Official PDF link:
https://www.jawaharcustoms.gov.in/pdf/PN-2026/PN%20136.pdf

The two-page PDF text was parsed from the official URL. Its first page identifies:
- F. No. CUS/SU/MISC/91/2026-SCMTR.
- Aegon Shipping India Pvt. Ltd.
- Interim Application No. 6232 of 2026 in Customs Appeal No. 61 of 2026.
- Bombay High Court order dated 16 October 2026.

Page two carries PN 136/2026 and 27.10.2026.

The notice states that the Bombay High Court stayed the operation/effect of Suspension Order 05/2026 and JNCH PN 96/2026. It expressly says this is not a merits cancellation or final determination; the stay applies only while and to the extent the Court order remains operative.

**Rights and media status:** the JNCH page footer says “All rights reserved.” No reproduction licence or written permission was located. The candidate is therefore metadata/direct-link only. The PDF was not downloaded as a raw binary, and no byte count, SHA-256 or LFS pointer exists for it.

## 3. Separate Bombay High Court interim-order lead

The JNCH official notice references the underlying Bombay High Court order dated **16 October 2026** in:
- Aegon Shipping India Pvt. Ltd. v. Commissioner of Customs, Nhava Sheva (General).
- Interim Application No. 6232 of 2026.
- Customs Appeal No. 61 of 2026.
- CNR lead: HCBM020343272026.

The official court copy was not located through official Bombay High Court/eCourts domain searches. The notice itself is primary evidence that an order exists and describes the interim relief, but it is not the Court's signed order. A separate court-order lead was added with **no PDF URL** and `primary_source_verified=false`.

No third-party mirror was used as an official source or archived.

## 4. Court and tribunal checks

- Delhi High Court 3-Nov pronouncement schedules are listing documents, not judgment bodies; no tax matter was identified.
- Supreme Court: no new substantive tax judgment/order body verified.
- ITAT: current cause/pronouncement list material is not itself a substantive judgment; no new tax order body verified.
- CESTAT: case-law retrieval remains CAPTCHA-gated; no bypass attempted.
- GSTAT: no new primary record verified; the latest runner source sweep recorded four strict-TLS issuer/handshake failures.

## 5. Actions and actual media

Latest Actions run for which job logs were directly available: [#648](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41546563130), workflow conclusion success. It made:
- Download attempts: **0**.
- Retrieval/validation failures: **0**.
- New verified PDFs: **0**.
- New bytes downloaded/archived: **0**.
- Permission skips: **254**.
- eGazette individual retry-cooldown skips: **9**.
- Priority LFS verification: success; 30 existing PDFs and 34,807,855 existing payload bytes checked, with zero media/first-page failures.

These 34,807,855 bytes were existing archive media, not new uploads.

The live manifest's latest recorded run summary at 2026-11-03T00:44:49Z records 324 queued, 0 attempts, 0 new files and 0 bytes downloaded/archived. The current manifest blob is `573a434308f884e4777a4243597a1024ca949e4d`; the latest two manifest diffs changed only run timestamps/queue-summary fields, not document entries.

## 6. Live archive and queue

Last independently reconciled manifest totals, unchanged by the live diffs:
- Manifest records: 2,704.
- Downloaded records: 2,703.
- Pending manifest records: 1 (Gazette 277401, Titanium Dioxide, identity review).
- PDF records: 2,693.
- Downloaded PDFs: 2,692.
- Declared PDF-path bytes: 1,809,708,566.
- Downloaded PDF-path bytes: 1,808,886,698.
- Total declared bytes: **1,814,974,366**.

Queue before this update: 324 unique candidates.  
Queue after this update: **326 unique candidates, 0 duplicates**.  
Candidates with PDF URLs: 213. Candidates without PDF URLs: 113.

The 20 extra PDF paths from the last complete recursive tree audit were all sample/fixture PDFs; no unmanifested non-sample PDFs were found. No new PDF paths were added in this run.

## 7. Historical gaps

- 278 archived-but-unindexed documents.
- 2,489 tracked LFS objects; only 80 hash-checked in the last recorded full audit.
- Full LFS hash audit incomplete.
- Subject/year catalogue reconciliation incomplete.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC rules, notifications, circulars and orders.
5. DTAA/TIEA/MoU texts and protocols, including the India–USA Indian-notified text.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year family is declared complete.

## 8. Pipeline and source-health notes

The live workflow YAML is unchanged at blob `c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a`. It runs eGazette discovery and official portal queue discovery before priority-LFS verification and PDF ingestion. The cron remains `21 * * * *` UTC.

The latest runner portal sweep recorded 40 pages checked and 7 failures: four GSTAT strict-TLS issuer/handshake failures and three DGTR timeouts. The Income Tax headless API remains under its recorded HTTP 403 cooldown through 2026-11-03T20:15:24Z. No TLS, CAPTCHA, permission or rights bypass was used.

The source registry was subsequently retrieved in full through the authenticated GitHub blob API and reconciled. It now records this run, the freshly parsed manifest counts, queue integrity, source blockers, the two new leads and preserved prior treaty-backfill checkpoints. Final source-registry blob SHA: `ddace99f767ed5cc70ea8df54a7c90012f36f42d`. The initial Contents-style fetch returned an empty body for this large JSON, but full blob retrieval succeeded; no partial reconstruction was used.

## 9. Repository state

- Queue candidate update commit: `6c76e9aa1bcd4e5e27e96903d1b04b296731744e`.
- Queue integrity/history correction commit: `c1d5e0ce1cf2f5eb87ce7308e1320072d0cb4fe2`.
- Source registry reconciliation commit: `7b634a536417eafb8686f1eb19b43feb35b009c6`.
- Source-registry historical checkpoint preservation commit: `a913bf5002bfc9293fd011bbcd86a796c1d0c61d`.
- Final source-registry blob SHA after reconciliation: `ddace99f767ed5cc70ea8df54a7c90012f36f42d`.

Main at start: `51a56b94938384fefb8d32ec902275bad664b100`  
Queue blob at start: `694106256a2c53199261fd4f218d540324fc72df`  
Manifest blob at start: `573a434308f884e4777a4243597a1024ca949e4d`  
Source registry blob at start: `65cd5e09969dafb07a728c92fb3bc0cebd5a082b`

No manifest or LFS media was changed. The queue additions are metadata-only.  
