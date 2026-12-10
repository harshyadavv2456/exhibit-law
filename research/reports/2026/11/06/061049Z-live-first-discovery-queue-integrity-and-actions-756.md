# Live-first discovery, queue integrity and Actions #756 reconciliation — 6 November 2026, 11:40 IST

Checked at 2026-11-06T06:10:49Z. This report is based on the live `main` tree, the current queue and manifest blobs, the latest available Actions run list/logs, and fresh official-source checks.

## Executive delta

- New official tax-law instruments since the prior manifest/queue checkpoint at 05:56:01 UTC: **0**.
- New substantive tax judgment bodies verified: **0**.
- New queue IDs from this discovery window: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- Existing priority media reverified in Actions #756: **31 objects / 35,470,260 payload bytes**. This is re-verification, not new ingestion.

## Official-source discovery

### Income Tax

The official e-Filing portal's Latest Updates still shows 03-Nov-2026 as the latest dated statutory item: Notification No. 139/2026, dated 30-Oct-2026, notifying the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A. It is already represented in the archive. The 27-Oct portal item for Notification 137/2026 remains labelled “proposed”, but its linked official PDF is the final G.S.R. 901(E), dated 19-Oct-2026, notifying the Seventh Amendment Rules, Rule 281A and Form 173A. The final instrument is already archived; it was not requeued. Source: https://www.incometax.gov.in/iec/foportal/ (Latest Updates section).

### CBIC and GST Council

The CBIC Tax Information Portal search result still identifies 28-Oct-2026 Notification 10/2026-Central Tax (Rate) as the latest visible update. Direct web retrieval of the portal timed out in this pass. The runner's CBIC-GST and CBIC Courier index checks completed in Actions #756 and found no new candidates. Notification 10/2026 and the related 2026 rate notifications are already represented in the queue/permission-review set.

The GST Council's latest substantive material remains the 57th-meeting recommendations and FAQs dated 08-Oct-2026. Recommendations are not independently operative law; they remain classified as nonbinding until implemented by the competent legal instrument. Source: https://www.gstcouncil.gov.in/what-s-new?page=0.

### Supreme Court and tribunals

The Supreme Court Latest Orders page now shows uploads through 06-Nov-2026 11:11:54 IST. Twenty visible entries were reviewed. No tax, GST, customs or excise matter was identifiable from the visible titles. Two generic entries—C. Selvakumar v. Union of India (W.P.(C) 1467/2026; Diary 36737/2026) and Union of India v. Gurgaon One Residents Welfare Association (SLP(C) 31788/2026; Diary 47772/2026)—opened dynamic viewer pages that did not expose the order text. They were not classified or queued as tax judgments on title alone. Source: https://www.sci.gov.in/latest-orders/.

ITAT cause/pronouncement lists are procedural schedules, not substantive judgments. No new direct judgment PDF was verified in this pass.

### Gazette

The eGazette host remained under its existing cooldown through 07:05:12 UTC. Direct web retrieval timed out. No retry was attempted and no TLS verification was disabled. The candidate for Gazette ID 277668 remains permission-held/unverified; no title-based legal classification was made.

## Actions #756 — actual workflow evidence

[Actions #756](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42169297747) completed successfully, but it was triggered by `workflow_dispatch`, not by the repository schedule.

| Metric | Result |
|---|---:|
| Source pages checked | 50 |
| Index failures | 15 |
| Pages responding | 35 |
| New candidates from discovery | 0 |
| Direct Supreme Court PDF URLs resolved | 0 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Existing priority LFS payloads verified | 31 |
| Existing priority payload bytes verified | 35,470,260 |
| Priority media/first-page failures | 0 |
| Constituent-instrument mappings still pending | 2 |
| Explicit identity rechecks still pending | 1 |
| Permission skips | 359 |
| Source/manual cooldown skips | 8 |
| Per-item retry cooldown skips | 1 |

The 15 index failures were four GSTAT endpoints failing strict TLS certificate-chain verification and eleven individual DGTR case-node timeouts. Other pages on the DGTR host responded. The job's successful conclusion means its configured checks passed; it does not mean new documents were ingested.

The 31-object audit included the protected Notification 121/2026 and DGIT(Systems) Notification 3/2026, as well as Notification 137/2026. Their existing manifest records and LFS pointers match:

| Document | Actual PDF bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |
| Notification 137/2026 / G.S.R. 901(E) | 2,070,763 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` |

None was requeued. The 131-byte Git LFS pointer is pointer metadata, not PDF payload size.

## Live main, queue and manifest

Main at read: `6af773ed8053a9e451298bea9734af400c1521a0`; recursive tree SHA: `84084c30074e686ecb36f9946465073697022fdb`. The tree was untruncated and contained 4,158 entries.

| Archive metric | Live value |
|---|---:|
| Manifest records | 2,706 |
| Downloaded records | 2,705 |
| Pending manifest records | 1 |
| Manifest-declared total bytes | 1,815,976,514 |
| Downloaded records' declared bytes | 1,815,154,646 |
| Pending record's declared bytes | 821,868 |
| Queue records | 448 |
| Unique queue IDs | 448 |
| Duplicate / blank IDs | 0 / 0 |
| Direct `pdf_url` fields | 301 |
| Candidate-only `candidate_pdf_url` leads | 10 |
| Records with neither URL field | 137 |
| Records without a direct `pdf_url` | 147 |

The one pending manifest record remains Titanium Dioxide Gazette 277401, with first-page identity verification pending. Its manifest bytes/hash are not promoted to a verified archive claim.

The queue integrity audit contained two stale claims: an unsupported `queue_ids_added` ID (`dgtr-pty-rescheduled-oral-hearing-2026-10-23-6-57-2025`) absent from the live `documents[]` array, and a note still saying 438 records. The live array independently parses to 448 unique IDs. Both stale claims have been corrected. The distinction between 301 direct `pdf_url` fields and 10 separate `candidate_pdf_url` leads is now explicit; the 147 “without pdf_url” count includes those 10 candidate-only leads.

## Tree and LFS crosswalk

- PDF paths: 2,715; official PDF paths under `documents/official/`: 2,428.
- Manifest PDF records: 2,695; JSON-schema records: 11.
- Missing manifest paths: 0; unindexed official PDF paths: 0.
- Unmanifested sample PDF paths outside the official archive: 20.
- Pointer-sized PDF Git blobs: 2,448; official pointer-shaped PDF Git blobs: 2,428.
- Raw Git PDF blobs: 267, totaling 258,143,183 Git-blob bytes. These are not LFS payload bytes.
- Full LFS payload/hash/path reconciliation: **incomplete**. Only the 31 priority payloads above were actually pulled and verified in Actions #756.

## Historical backfill lead

The official Central Secretariat Library Gazette page says Gazette issues from 1950–2002 have been digitized and uploaded to the Department of Publication for online search. The page is a promising official route for the 1961 Act's original Gazette publication, but the page returned 502 in this pass. It is a source lead only; no direct catalogue result or PDF binary was obtained. Source: https://csl.nic.in/page/innerpage/gazette-of-india.php.

India Code confirms Act 43 of 1961 was enacted on 13-Sep-1961 and generally commenced on 01-Apr-1962. The already-known alternate official upload-domain PDF extraction remains incomplete: 200 printed pages / 9,633 lines, ending mid-section 35AD; its first page says it is subject to departmental verification. It contains later amendment footnotes and is not the original as-enacted text or a complete consolidation. No raw PDF signature, byte count, SHA-256 or LFS pointer was verified by the collector. Keep the candidate pending. Sources: https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search and https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile.

The Income Tax Department also exposes year-specific section pages (including 1963, 1979, 1994, 2007, 2009, 2013, 2017, 2018 and 2024 versions). These are section-level HTML, not a complete as-enacted Act; some carry third-party copyright notices. Use them only as version-discovery leads after item-level rights review, not as substitute PDFs.

## Source blockers

- `egazette.gov.in`: cooldown through 2026-11-06 07:05:12 UTC; direct web fetch timed out.
- `www.incometaxindia.gov.in`: cooldown through 2026-11-07 01:47:53 UTC after 11 HTTP 403 responses.
- `www.incometax.gov.in`: index pages respond; one ITR-7 FAQ per-item retry cooldown remains.
- `taxinformation.cbic.gov.in`: web timeout; prior runner strict-TLS issuer-chain failure remains.
- `gstat.gov.in`: four strict-TLS certificate-chain failures in Actions #756.
- `dgtr.gov.in`: host partially responds; eleven selected case nodes timed out.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no bypass attempted.
- `naccustoms.gov.in`: catalogue candidates remain subject to item-level rights review; runner reachability has not been established.

No TLS verification was disabled, no CAPTCHA was bypassed, no cooldown was circumvented and no third-party mirror was used as an official archive source.

## Repository workflow schedule

The workflow file remains unchanged and declares cron `21 * * * *` UTC. The latest observed scheduled event is #744 at 00:22:56 UTC. The latest Actions run, #756, is a manual dispatch at 05:35:14 UTC. No scheduled event after #744 appears in the latest 30 run records; expected slots 01:21, 02:21, 03:21, 04:21 and 05:21 UTC were not observed. The workflow's enabled-state API flag remains unavailable through the connected GitHub actions, so its enabled state is **unverified**, not asserted disabled.

The separate hourly automation is independently confirmed enabled, hourly and without an end date. No schedule changes were made.

## Remaining high-value gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date histories.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. NAC CAAR/AAAR corpus and item-level reproduction-rights review.
10. Full LFS payload/hash/path reconciliation.

No subject/year catalogue is declared complete. No manifest or PDF/LFS media was modified in this checkpoint.
