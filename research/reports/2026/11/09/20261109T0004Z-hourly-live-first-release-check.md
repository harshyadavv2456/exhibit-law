# Hourly live-first release check — 9 November 2026, 00:04 UTC (05:34 IST)

## Executive result

- Newly published, previously unrepresented binding Indian tax instruments verified: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New eligible official queue IDs: **0**.
- New verified PDF binaries: **0**.
- Actual new PDF payload bytes uploaded to Git LFS: **0**.
- One future-dated SETU/DGTR listing (AD/OI/063/2026, displayed publication date 12-Nov-2026) was observed and deliberately not treated as a publication on 9-Nov. It remains a watch item, not an archived document or current queue candidate.

The live-release check covered the period after the queue's 2026-11-08T23:20:43Z update through approximately 2026-11-09T00:04:31Z. No source index title was treated as proof of a PDF or operative legal instrument.

## New-release discovery

### Income Tax / CBDT

The official e-Filing Latest News page shows:
- Notification 141/2026, dated 4-Nov and portal-published 6-Nov, already downloaded and represented.
- Notification 139/2026, dated 30-Oct and portal-published 3-Nov, already represented.
- The 27-Oct Seventh Amendment Rules item is expressly a proposal, not enacted Rules.
- The portal homepage also announces FADS 2026 rollout and a new integrated payment module, but these are undated operational announcements; the related FADS FAQ/user-manual candidates are already represented. No new dated instrument or new downloadable official document was identified.

Official listing: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The CBIC Tax Information Portal's latest visible dated batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate). Its direct page returned HTTP 502 during this check. The CBIC-GST homepage responded and its visible HSNS notices/advisories were already represented. No newer official notification, circular, instruction, order or corrigendum was verified.

Official sources:
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/

### GST Council

The latest substantive press release remains the 57th Meeting recommendations dated 8-Oct-2026, with associated FAQs. These recommendations/FAQs remain nonbinding explanatory material unless and until implemented through operative instruments. They are already represented.

Official source: https://www.gstcouncil.gov.in/press-release

### Gazette

Official search surfaces include 7-Nov and earlier weekly/extraordinary Gazette entries, but no new tax instrument was identified and first-page identity was not established. Direct eGazette retrieval timed out; the prior GitHub Actions strict-TLS certificate-verification failure remains unresolved. No TLS bypass was attempted.

Official source: https://egazette.gov.in/

### DGTR / SETU

The official SETU notifications listing responded and its homepage reports a last-updated time of 9-Nov-2026 04:01 AM. It displays the following already-queued procedural items:
- AD/OI/049/2026, AD/OI/046/2026, AD/OI/057/2026 and AD/OI/059/2026, each listed 8-Nov.
- AD/OI/053/2026 (Montelukast Sodium), listed 7-Nov.

These are procedural questionnaire/PUC-PCN communications, not duty-imposition notifications. Existing queue entries remain metadata-only where a direct official PDF was not resolved; no document was promoted to archived status.

The same listing shows AD/OI/063/2026 (Isopropyl Alcohol) with a displayed publication date of **12-Nov-2026**, which is in the future relative to this 9-Nov check. The existing 28-Sep initiation notification is already queued; the future-dated extension letter is not treated as published and was not added.

Official source: https://setu.dgtr.gov.in/Notifications

### Courts and tribunals

- Supreme Court's latest visible judgments are dated 6-Nov. Newly visible 6-Nov orders uploaded on 8-Nov concern non-tax matters. Arjun Flour Mills (4-Nov; sales-tax/revenue matter) remains an existing queue lead, but its official judgment PDF is unresolved.
- ITAT's official homepage/notice board shows 5–6 Nov pronouncement lists and 9–13 Nov cause/constitution lists. These are index/listing documents, not individual substantive orders; no new judgment body was verified.
- GSTAT's public site advertises its e-Journal covering decisions through 31-Aug-2026, already represented as an index/backfill lead; direct page retrieval timed out.
- CESTAT final-order search remains CAPTCHA-gated. No CAPTCHA was bypassed.

Official sources:
- https://www.sci.gov.in/
- https://itat.gov.in/
- https://www.gstat.gov.in/
- https://cestat.gov.in/

## Live repository and integrity snapshot

Repository: https://github.com/harshyadavv2456/NeuroTrom-legal

- Live `main` commit: `e6a8002bff3edda3a2a6ac9f7811d62547ba920b`.
- Recursive tree SHA: `e6a8002bff3edda3a2a6ac9f7811d62547ba920b`; 4,260 entries.
- `research/download-queue.json`: blob `5455f27f71fd2f89e8965f465e1dc2f69b186731`; 886 document objects; updated 2026-11-08T23:20:43Z.
- `research/download-manifest.json`: blob `2abdb9506457e47889f10d70da2b0d07687c83c9`; 2,708 records; updated 2026-11-08T23:21:09Z.
- Queue latest integrity counters show 886 records/unique IDs, zero blank IDs and zero duplicate IDs; 336 direct PDF URLs, 58 candidate PDF URLs and 550 records without a PDF URL.
- **Integrity discrepancy:** legacy `queue_integrity` / nested `records` and `unique_ids` fields still show 874, while the live document array, top-level counters and current `queue_count`/ `queue_records`/ `unique_candidate_ids` fields show 886. The queue writer in `scripts/queue_io.py` updates the newer aliases but does not synchronize every legacy alias. This is a metadata/reporting defect, not evidence of 12 missing live queue objects. A code-level fix and regression test are still needed; no queue or manifest data was fabricated or changed in this check.

### Manifest summary (claims, not fresh media verification)

- 2,708 total manifest records; 2,707 downloaded-status; 1 pending identity verification.
- 2,697 PDF records.
- Sum of manifest record-declared bytes: **1,816,515,074 bytes**.
- Latest embedded collector summary (2026-11-08T23:21:09Z): 886 queued; 0 attempted; 886 remaining; 0 new files; 0 bytes downloaded/archived; 0 failures; 762 permission skips; 15 per-item retry-cooldown skips for eGazette/NAA.
- This summary predates the current check and is not attributed to this run.

### PDF paths and LFS distinction

The live tree contains:
- 2,718 PDF-named paths.
- 2,451 LFS-pointer-sized blobs, with 321,223 bytes of pointer text.
- 267 ordinary-Git PDF blobs totalling 258,143,183 bytes.

The prior coverage crosswalk declares 1,553,106,091 bytes of LFS payload. That is a manifest/crosswalk declaration, not the pointer-text size and not a fresh download of all LFS objects. No PDF paths changed between main commits `9a49c07f7939335f59fb4c416c0e2ba046ecf9b3` and `e6a8002bff3edda3a2a6ac9f7811d62547ba920b`; the intervening commit changed evaluation history plus queue/manifest metadata only.

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and their existing media records retain `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and matching LFS pointer values. They were not requeued.

## Actions status

Latest workflow: [run #898](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42535889288).

I retried its failed job once through the authorized GitHub Actions API. Attempt 2 again completed with failure before any visible step:
- Job ID: `128907859188`.
- Visible steps: 0.
- Job-log retrieval: HTTP 404 `BlobNotFound`.
- Collector execution: not established; no runner-side source probes or downloads occurred.

The prior scheduled run [#897](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42532699837) also failed before visible steps. The workflow YAML still declares hourly cron `21 * * * *` UTC. The scheduled automation remains active; no schedule was disabled or cancelled.

## Historical priorities

1. Original as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 version history.
3. Finance Acts/Bills/memoranda by year, especially original Finance Acts 2009–2014.
4. Income-tax Rules 1962/2026, amendments, commencement dates and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts, amendments, Rules and year-wise CBIC circular/notification/order catalogue.
6. DTAA/TIEA/MoU protocol versions and effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT corpus; resolve Arjun Flour Mills and older NAA/GSTAT catalogue pages.
8. Full LFS payload/hash reconciliation and authorized migration of the 267 ordinary-Git PDF blobs.

Coverage remains incomplete. No historical backfill was claimed complete.


## Post-check repository refresh — 9 November 2026, 00:19 UTC

The live branch advanced after the source sweep:

- Autopilot commit [5f8da80](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/5f8da80a8a13468c4747088ffceb5e95bc26c94d) updated queue/manifest timestamps and evaluation-history files. It did not add queue IDs, manifest records or PDF/LFS media.
- Queue portal-discovery summary at 00:15:33Z: 50 pages checked, 0 new candidates, 2 existing metadata enrichments, 4 index failures (GSTAT SSL handshake), 1 manual source-cooldown skip. Income Tax headless API was skipped under its active cooldown through 17:51:15Z.
- Manifest summary at 00:16:01Z: 886 queued, 0 attempted, 886 remaining, 0 new files, 0 bytes downloaded/archived, 0 failures, 762 permission skips and 15 item retry-cooldown skips. This is not a successful ingestion run.
- Queue still contains 886 objects, but legacy `queue_integrity`/nested `records`/ `unique_ids` remain 874 while modern counters show 886. The fix is committed in [1761d4a](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/1761d4a4d2bdd52b9ee1c47817b1effa8189a68a); four isolated regression tests passed locally using the same logic. GitHub push run [#899](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42539180996) and validation run [#166](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42539181038) failed before visible steps, so CI did not execute and queue-data repair is still pending.
- Source-registry reconciliation commit: [c45fdbe](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/c45fdbe2811603a205b563136abe9012df8f5ac7). Current main at this checkpoint: `c45fdbe2811603a205b563136abe9012df8f5ac7`.
- Media delta remains 0 verified PDFs and 0 actual LFS bytes. Tree counts remain 2,718 PDF paths, 2,451 LFS pointer-sized blobs and 267 ordinary-Git PDF blobs. Manifest-declared bytes remain 1,816,515,074; these are not a fresh full LFS payload audit.
