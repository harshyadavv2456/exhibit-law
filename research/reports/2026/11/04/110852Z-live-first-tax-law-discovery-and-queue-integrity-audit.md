# Live-first tax-law discovery and queue-integrity audit — 4 November 2026, 16:38 IST

**Checkpoint:** 2026-11-04T11:08:52Z (16:38:52 IST)  
**Main at start:** 8ad2a2edcff6dd7f4085a4a3a3e5cb328cc4c377  
**Queue integrity update:** a32285c6937abdcabf33fac653bf9a1a0fd2d1b2.

## Executive delta

- New primary-verified current tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New queue candidates added in this checkpoint: **0**.
- New verified PDFs: **0**.
- Actual new Git LFS bytes: **0**.
- Existing priority PDFs reverified by the latest Actions jobs: **30 objects / 34,807,855 existing payload bytes**. These are not new uploads.
- The live Income Tax Department Latest News catalogue was reconciled against the manifest: Notification 139/2026 remains queued/not archived; Notification 137/2026 and the listed 133/134, Circular 07, 121/120, DGIT(Systems) 3 and 114 instruments are already downloaded.
- The queue's stale unique-count field was corrected from 341 to **367**, matching 367 records, 367 distinct document IDs and zero duplicate IDs.
- Nine per-item retry timestamps were reconciled to the actual last-attempt timestamp plus the ingester's 24-hour cooldown. No retry was made.
- Notification 139/2026's first-page identity group was corrected: the official first page prints **“189A.”**, not the contiguous phrase “Rule 189A”.

## 1. Official current-release discovery

### Income Tax Department / CBDT

Official catalogue: https://www.incometax.gov.in/iec/foportal/latest-news

The current page lists Notification 139/2026 as the latest dated item (listed 3 November; instrument dated 30 October). The official PDF is:

https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf

The four-page PDF was text-inspected and its first page visually inspected. Page 1 identifies:

- G.S.R. 961(E), New Delhi, 30 October 2026;
- Income-tax (Eighth Amendment) Rules, 2026;
- insertion of “189A. Conditions for the merger…” immediately after rule 189.

The instrument is final delegated legislation, not a Bill or draft. Rule 1(2) says it comes into force on publication in the Official Gazette. The official first page contains “189A.”, so the prior literal identity requirement “Rule 189A” was too strict. The queue identity group now accepts either “Rule 189A” or “189A”, while retaining the G.S.R. and instrument-title groups. Form No. 112A remains a full-document identity term; it is not required on page 1.

**Archive status:** still queued, not archived. The manifest has no downloaded record or LFS pointer for Notification 139/2026.

The e-Filing Latest News entry dated 27 October describes Notification 137/2026 as “proposed”. Its linked Gazette text is actually an operative final notification:

- Notification 137/2026, G.S.R. 901(E), dated 19 October 2026;
- Income-tax (Seventh Amendment) Rules, 2026;
- Rule 281A and Form No. 173A;
- effective on Gazette publication, 19 October 2026.

It is already archived in the live manifest. Its record states that the actual LFS PDF passed %PDF- signature, parsed first-page identity, source/final URL, byte-count and SHA-256 checks. The live LFS pointer was independently read and matches:

- Path: documents/official/income-tax/2026/income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288-58905c33fa44.pdf
- Bytes: **2,070,763**
- SHA-256: 58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b
- Gazette ID: CG-DL-E-19102026-277288

The following other entries on the official Latest News page were also matched to downloaded manifest records:

| Instrument | Live archive status |
|---|---|
| Notification 133/2026 | Downloaded |
| Notification 134/2026 | Downloaded |
| Circular 07/2026 | Downloaded |
| Notification 121/2026 | Downloaded; pointer OID/size match |
| Notification 120/2026 | Downloaded |
| DGIT(Systems) Notification 3 of 2026 | Downloaded; pointer OID/size match |
| Notification 114/2026 | Downloaded |

Protected pointer checks:

- Notification 121/2026: 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; 131-byte LFS pointer matches OID and size.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; 131-byte LFS pointer matches OID and size.

Neither protected record was requeued.

### CBIC / GST / Customs

- Official CBIC Tax Information Portal latest dated batch remains 28 October 2026. No newer primary-verified notification, circular or order was found in this window.
- Direct portal retrieval has previously timed out or failed strict TLS. No TLS bypass was used.
- The queued Circulars 265/2026 and 266/2026 and other CBIC portal candidates remain subject to primary-source and reproduction-terms review. A listing or third-party anchor is not treated as a verified primary PDF.
- GST Council's 57th-meeting recommendations dated 8 October remain the latest visible meeting release. Recommendations/FAQs remain nonbinding until implemented through operative instruments.

### eGazette

Official listing: https://egazette.gov.in/RecentUploads.aspx?Category=5

The two weekly issue containers dated/listed 4 November remain in the queue as **unclassified scope-review candidates only**:

- CG-DL-W-04112026-277634: listing 4 November; catalogue label 6.26 MB; issue date/section unresolved.
- CG-DL-W-04112026-277635: issue date 31 October, published 4 November; Weekly Part II, Section 3, Sub-section (i); catalogue label 1.89 MB.

Neither has a resolved direct PDF URL, verified binary, first-page identity or reproduction permission. Catalogue size labels are not actual PDF byte counts. No tax-law constituent has been established.

The eight older eGazette candidates described in the retry section below had actual download attempts, but their first-page identity checks failed. Direct PDF opens from the research browser now return timeouts, 502s or inaccessible responses. No alternate unofficial media source was substituted.

### GSTAT

Official index: https://www.gstat.gov.in/Whats-new  
Detail lead: https://gstat.gov.in/whats-new/36

The “Circular regarding payments on BharatKosh” remains a metadata-only candidate. Latest Updates/detail indexing shows 4 November while the homepage tile shows 3 November. Circular number, actual issue date, attachment, operative text and effective date remain unresolved. Prior runner checks recorded four strict-TLS certificate failures on GSTAT pages and one timeout on the NIC e-Filing Orders/Judgement route.

### Courts and tribunals

- Supreme Court 4 November updates checked: procedural/listing material only; no new substantive tax judgment body verified.
- ITAT 4 November cause/revised and pronouncement lists checked: schedules, not individual judgment bodies.
- Delhi High Court's 4 November CUSAA pronouncement schedule is a schedule, not a judgment. Targeted post-14:30 searches did not locate individual official decision PDFs. Systematic DHC media collection remains subject to written permission/legal review.
- CESTAT display board is accessible, but case-law search remains CAPTCHA-gated. No bypass attempted.
- DGTR catalogue nodes had three runner-side timeouts; 4 November leads already represented in the queue remain separately classified and are not treated as new enacted customs-duty instruments.
- No new DTAA, TIEA or protocol was verified.

## 2. Actions: actual job-log results

### Latest scheduled run #675

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41786660926

- Conclusion: success.
- Attempts: 0.
- Failures: 0.
- New PDFs: 0.
- New LFS bytes: 0.
- Permission skips: 262.
- Source cooldown skips: 8.
- Per-item retry skips: 1.
- Existing priority PDFs reverified: 30 / 34,807,855 existing bytes.

This is a successful workflow execution, not ingestion progress.

### Manual run #677

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41815099257

The first pass recorded 1 attempt and 1 failure, with zero new PDFs/bytes. Its repository rebase then conflicted on both the manifest and queue. The workflow reset to the newly fetched main and reran discovery/ingestion. The second pass recorded 0 attempts, 0 failures, 9 per-item cooldown skips and zero new PDFs/bytes. The final published manifest summary reflects the second pass only; the first-pass failed candidate and exact exception were not retained in the final manifest. No attribution is inferred.

The job completed successfully after conflict recovery, but it produced no media progress.

### Manual run #678

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41815163313

- Conclusion: failure in the commit/push step.
- Attempts: 0.
- Failures: 0.
- New PDFs: 0.
- New LFS bytes: 0.
- Permission skips: 297.
- Per-item retry skips: 9.
- Existing priority PDFs reverified: 30 / 34,807,855 existing bytes.
- Three push attempts failed: fatal commit_refs error followed by two HTTP 500 Internal Server Errors.

The local commit was not published by #678. A later main commit 8ad2a2edcff6dd7f4085a4a3a3e5cb328cc4c377 updated the live queue/manifest snapshot. No LFS media was added.

## 3. Retry and identity reconciliation

The live manifest's recent attempt log contains nine failures:

- Eight eGazette PDFs downloaded at approximately 06:19Z on 4 November but failed first-page identity checks:
  - Gazette 277542: required Customs/cotton terms absent from extracted first page.
  - Gazette 277456: expected 57th GST Council services-recommendation wording absent.
  - Gazette 277441: expected CGST Act/Finance Act 2026 identity groups absent.
  - Gazette 277451: expected CGST Rules/e-invoice groups absent.
  - Gazette 277454: expected 57th GST Council/recommendations groups absent.
  - Gazette 277401: expected titanium dioxide/customs ADD groups absent.
  - Gazette 277417: expected seamless-tubes/anti-dumping groups absent.
  - S.O. 6153(E): expected Cess Act/commencement identity groups absent.
- Notification 139/2026 downloaded at approximately 10:33:32Z and failed the literal “Rule 189A” group. The official first page visibly prints “189A.”, so the queue identity group was corrected to accept that exact printed form.

The ingester uses RETRY_COOLDOWN_HOURS = 24 and checks last_attempt_at_utc. The queue's next_eligible_retry_at_utc values were earlier than their recorded last attempts. They were corrected to last-attempt plus 24 hours:

- Eight eGazette candidates: 5 November 2026, 06:19:04–06:19:23 UTC.
- Notification 139/2026: 5 November 2026, 10:33:31 UTC.

No cooldown was shortened, reset or bypassed. No retry was made in this checkpoint.

The workflow YAML mentions a local macOS LaunchAgent may also run. GitHub Actions' concurrency group does not coordinate with a local process. The nine recent attempt timestamps are present in the manifest attempt log, but their process attribution is not established by the final #677/#678 Actions summaries. This is an unresolved concurrent-writer/observability risk; the local agent's actual runtime was not accessible in this run.

## 4. Live archive and queue

| Metric | Live main value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| PDF manifest records | 2,693 |
| Downloaded PDF records | 2,692 |
| Queue records | 367 |
| Distinct queue document IDs | 367 |
| Duplicate queue IDs | 0 |
| Queue records with PDF URLs | 246 |
| Queue records without PDF URLs | 121 |
| Recursive tree entries | 4,110 |
| PDF paths in tree | 2,713 |

Queue metadata correction: queue_count was already 367, but unique_candidate_count was stale at 341. It is now 367. The live queue blob before this correction was f1f7ec013f3d45d15e987df7154e5dbcda170636; the updated blob is f7263f07f9afd9a4225581d51b052fc4e10679a6.

LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed records. The full LFS payload-hash audit is not complete. No completeness claim is made.

## 5. Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 version history.
3. Year-wise Finance Acts, Bills and memoranda, especially 2010–2014.
4. Original IGST, UTGST and GST Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, instructions, orders and customs instruments, subject to source terms.
6. Indian-notified DTAA/TIEA/protocol texts and primary Gazette implementation/corrigendum instruments.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

Historical subject/year catalogue reconciliation remains incomplete.

## 6. Scheduling and finalization

- Separate NeuroTrom hourly automation: enabled, recurring, no end date.
- Repository workflow YAML cron: 21 * * * * UTC.
- Latest observed scheduled GitHub Actions run: #675 at 06:36:34Z.
- No later scheduled run was visible in the latest 100-run list; the 07:21, 08:21, 09:21 and 10:21 UTC slots were not observed.
- Repository workflow enabled-state API flag remains unverified. The configured cron is present in the live YAML; uninterrupted GitHub Actions scheduling is not claimed.

The queue integrity/retry metadata update was published through the normal authenticated GitHub Contents API. No PDF binary, LFS object, manifest record or workflow file was changed in this checkpoint.

**Queue update commit:** a32285c6937abdcabf33fac653bf9a1a0fd2d1b2.  
**Main at queue update:** a32285c6937abdcabf33fac653bf9a1a0fd2d1b2.
