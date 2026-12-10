# Live-first official-release and Supreme Court queue reconciliation

**Initial check:** 5 November 2026, 17:33:05 UTC / 23:03:05 IST  
**Same-run guidance follow-up:** 5 November 2026, 17:48:49 UTC / 23:18:49 IST  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Discovery interval:** 17:05:23–17:33:05 UTC on 5 November 2026

## Executive result

- New primary-verified statutory instruments: **0**
- New substantive tax judgment bodies: **0**
- New queue IDs: **1** (one undated official FADS Form 3 user-manual page; metadata-only)
- New verified PDFs: **0**
- Actual new LFS payload bytes: **0**
- Download attempts in the inspected Actions run: **0**
- Download/validation failures in that run: **0**
- Historical catalogue candidates added: **0**

The Supreme Court Latest Orders page was reconciled against the queue. All 17 in-scope tax/customs/GST order-list candidates, including the Income-tax matter **Pr. Commissioner of Income Tax v. SVP South West Industries Ltd.** (SLP(C) No. 38897/2026; Diary No. 57632/2026), were already present. No Supreme Court candidate was added. The order body remains unavailable as a verified PDF. A later same-run official Income Tax portal check identified a separate FADS Form 3 user-manual page; one metadata-only guidance candidate was added without asserting a publication date or direct PDF URL.

## Official-source discovery

| Authority | Current official observation | Classification / result |
|---|---|---|
| Income Tax Department | Latest dated e-Filing update remains 3 November 2026, reporting Notification 139/2026 dated 30 October | Already archived; no newer CBDT instrument verified |
| CBIC | Latest visible dated Tax Information Portal batch remains 28 October 2026 | No new 5 November notification/circular/order verified |
| GST Council | 57th meeting recommendations dated 8 October remain the latest visible press release | Recommendations are nonbinding until implemented by operative instruments |
| Supreme Court | Latest Orders page checked; 17 in-scope tax/customs/GST listings reconcile to existing queue records | No order-body PDF verified |
| DGTR | 5 November PTY hearing rescheduling and 4 November procedural letters/finding remain visible | Existing candidates; hearing schedule is not a new statutory instrument |
| ITAT | 5 November cause/pronouncement schedules appear in the official listing/search results | Procedural lists, not individual judgment bodies |
| GSTAT | Official homepage retrieval timed out in web research; prior runner strict-TLS failures remain | No new substantive order verified |
| CESTAT | Case-law search remains CAPTCHA-gated | No CAPTCHA bypass attempted |
| Treaties / India Code | No new primary-verified treaty or historical Act publication identified in this interval | Historical coverage remains incomplete |

Official reference pages:
- [Income Tax Department e-Filing portal](https://www.incometax.gov.in/iec/foportal/)
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/)
- [GST Council press releases](https://gstcouncil.gov.in/press-release)
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/)
- [DGTR English portal](https://www.dgtr.gov.in/en)

### Supreme Court queue reconciliation

The official listing identifies:

- **Case:** Pr. Commissioner of Income Tax v. SVP South West Industries Limited
- **Proceeding:** SLP(C) No. 38897/2026
- **Diary:** 57632/2026
- **Order/listing date:** 3 November 2026
- **Listing upload:** 5 November 2026, 17:26:57 IST

The queue already contains `sc-order-diary-57632-2026-2026-11-03`. Its `pdf_url` is empty and its classification remains `court-order-pending-classification`. The official listing establishes metadata only. No holding, disposition, effective date or PDF binary is inferred from the title.

## Actions #733 — actual run-log verification

[Actions #733](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42065974426)

- Run ID: `42065974426`
- Job ID: `127380045809`
- Event: `workflow_dispatch`
- Conclusion: success
- Started: 5 November 2026, 16:35:34 UTC
- Completed: 5 November 2026, 16:38:04 UTC

The job log states:

```text
SUMMARY: 0 new PDFs archived (0 bytes); 0 bytes downloaded in total;
0 duplicate-content skips (0 bytes); 0 attempted, 0 failures,
8 skipped by source cooldown (active hosts: egazette.gov.in,
www.incometaxindia.gov.in), 1 skipped by per-item retry cooldown
(hosts: www.incometax.gov.in), 412 still queued.
```

The post-run check records:
- Pending: 412
- Attempted: 0
- Verified new files: 0
- Failures: 0
- Permission skips: 324
- Source cooldown skips: 8
- Per-item retry cooldown skips: 1
- Priority LFS verification: success

This was a successful workflow execution but a **no-progress ingestion run**. It did not ingest new media. The 324 permission skips are not downloads; the 8 source cooldown skips and 1 per-item retry skip were not retried.

## Live manifest and queue

### Manifest

| Metric | Live value |
|---|---:|
| Records | 2,705 |
| Downloaded | 2,704 |
| Pending identity verification | 1 |
| Declared bytes | 1,815,294,397 |
| Downloaded-record declared bytes | 1,814,472,529 |
| Pending-record declared bytes | 821,868 |

The remaining pending manifest item is Titanium Dioxide Gazette 277401, awaiting first-page identity verification.

The current manifest blob SHA is `5775ac24a389cff5a9d2777d4b931af684e6b797`. Its 17:43:14 UTC `last_run_summary` is a genuine time-bounded summary: 412 queued at that time, 0 attempts, 0 failures, 0 new files / 0 bytes, 324 permission skips, 8 source-cooldown skips and 1 per-item retry-cooldown skip. The queue later increased to 413 only because the undated FADS Form 3 user-manual guidance candidate was added at 17:48:49 UTC; the summary was not rewritten to pretend that later candidate had been processed.

### Queue

| Metric | Live value |
|---|---:|
| Candidates | 413 |
| Unique IDs | 413 |
| Duplicate IDs | 0 |
| Candidates with PDF URLs | 266 |
| Metadata-only candidates | 147 |
| UTF-8 serialized bytes | 1,564,039 |
| Unicode code points | 1,562,561 |

Current queue blob SHA after the 17:54:05 UTC runner update: `7886290d7b336893ed3a7857c87ef692cc9d1d5c`.

At 17:39:32 UTC, a GitHub Actions bot commit reordered the existing Arjun Flour Mills judgment candidate into the recent-priority position; a document-ID crosswalk confirms that commit added or removed no IDs. At 17:48:49 UTC, one separate FADS Form 3 user-manual guidance candidate was added. The queue's nested integrity audit was then refreshed to the exact final serialized byte and code-point lengths.

### Protected notifications and pointers

Fresh manifest records and pointer files agree:

| Document | Manifest payload size | SHA-256 | Pointer check |
|---|---:|---|---|
| Notification 121/2026 | 421,278 bytes | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | OID and size match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 bytes | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | OID and size match |
| Notification 139/2026 | 320,031 bytes | `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a` | OID and size match |

The three records remain downloaded and were not requeued. Pointer contents establish the LFS OID and declared payload size; they are not themselves the full PDF payload. The latest Actions priority-LFS check returned success.


## Same-run official guidance discovery — 17:48:49 UTC

The official [Income Tax Department Form 3 page](https://www.incometax.gov.in/iec/foportal/newdownloads/form3) identifies the FADS 2026 section, Form 3, a user manual, detailed guidance and PDF icons. The [official homepage](https://www.incometax.gov.in/iec/foportal/) says Form 3 under the Foreign Assets of Small Taxpayers Disclosure Scheme is available for online filing. The official FAQ identifies Form 3 as the intimation of payment after ITNS 289 and states that the scheme is under Chapter IV of the Finance Act, 2026; Notification 114/2026, G.S.R. 732(E), is dated 14 August 2026.

The Form 3 page does not display a publication/revision date. The web research fetch exposed the official page title and PDF icons but not the direct attachment URLs. Accordingly, candidate `incometax-fads-2026-form3-user-manual-html-pdf-unresolved` was added with:
- `publication_date` empty;
- `pdf_url` empty;
- status metadata-only;
- guidance-only classification;
- reproduction permitted only subject to the e-Filing copyright policy's accuracy, acknowledgement and third-party exclusions.

No PDF binary, first-page identity, size or SHA-256 was claimed. This is not a new statutory instrument.

## Queue-integrity writer correction

The live queue's nested integrity audit was stale after a portal-discovery write updated top-level byte counters. The writer in `scripts/queue_io.py` has now been changed to synchronize top-level and nested queue counts, duplicate IDs, PDF-URL counts, UTF-8 byte lengths and Unicode code-point counts whenever a meaningful queue write occurs. A regression test was added to `tests/test_queue_io.py`. Commits:
- Code: `fef709768d92054b1f5893ed05c753d6290ec9c1`
- Test: `2ceda0b218226ba703c1579cf24e8d41359f88ed`

The push-triggered workflow/CI result was not exposed by the connected GitHub status reader at the time of this report update. No test pass is claimed.


## Later live-state reconciliation — 17:54 UTC

### Manifest metadata-only sync

The manifest changed from blob `4b52096e6dc3cb81d7de3a776ee152049c1a5ecb` to `5775ac24a389cff5a9d2777d4b931af684e6b797` in the 17:46:20 UTC Autopilot sync. It did not add or remove any document records. Two existing Income Tax portal records had their storage paths corrected:
- Notification 120/2026: `329,260` bytes; SHA-256 `5a319ea84870e380d4a40c13c1144d90e6e7c7565464553eb0cc0112f790312d`.
- CBDT Circular 07/2026: `169,428` bytes; SHA-256 `62e34ef5e8c82fcd12342cfd0aa28ed723aa90a141620117dff7017962ab2cda`.

The new paths were fetched through the authenticated GitHub file reader as base64. Their decoded first bytes are `%PDF-1.7`, and decoded payload sizes match the manifest. These are existing files moved to canonical paths, not new downloads or new LFS bytes.

### Latest runner portal discovery

The queue's latest portal discovery summary at 17:53:24 UTC checked 40 pages, queued zero additional candidates, and recorded five strict-TLS failures: four GSTAT endpoints (`announcements`, `Whats-new`, `explore-service`, `orders`) and the CBIC HSN/cess explorer. The legacy Income Tax headless API was skipped because its manual cooldown remains active until 6 November 2026, 01:38:15 UTC. eGazette remains in cooldown until 6 November 2026, 07:05:12 UTC. No TLS checks were disabled and no cooldown was bypassed.

### Local integrity report (claim, not a fresh tree audit)

`eval/results/integrity.json`, timestamped 17:43:48 UTC, reports:
- `manifest_documents: 2704`
- `hash_checked: 2704`, `full_hash: true`
- `lfs.tracked: 2493`, `pointer_only_documents: 0`
- one pending manifest file present on disk (Titanium Dioxide Gazette 277401)
- 2,429 indexed and 278 not indexed
- overall status `warn`

The 278 unindexed count belongs to this local index audit; it is not the same scope as the earlier `documents/official/` path crosswalk. The recursive tree was not re-enumerated in this run.

### Queue-writer integrity fix

The code change in `scripts/queue_io.py` and regression test in `tests/test_queue_io.py` are committed. The 17:54:05 UTC queue write records 413 records / 413 unique IDs, 266 PDF URLs / 147 metadata-only candidates, 1,564,039 UTF-8 bytes and 1,562,561 code points in both top-level and nested integrity counters. The push-triggered CI status is still not exposed by the connected status reader; no test pass is claimed.

## Source reachability and blockers

The latest runner discovery summary at 17:53:24 UTC reports 40 pages checked, zero new candidates and five index failures:

**Hosts/pages recorded as working in the runner**
- `cbic-gst.gov.in`
- `courier.cbic.gov.in`
- `gstcouncil.gov.in` and `www.gstcouncil.gov.in`
- `dgtr.gov.in`
- `www.setu.dgtr.gov.in` and `setu.dgtr.gov.in`
- `www.incometax.gov.in`

`indiacode.gov.in` was reachable but yielded no useful links in the recorded runner check.

**Strict-TLS failures**
- Four GSTAT endpoints: announcements, What's New, explore-service and orders — `SSLV3_ALERT_HANDSHAKE_FAILURE` under strict TLS.
- CBIC HSN/cess explorer — one certificate-verification failure in the earlier 17:05 UTC probe.

**Cooldown / access holds**
- `egazette.gov.in`: cooldown until 6 November 2026, 07:05:12 UTC after repeated `CERTIFICATE_VERIFY_FAILED` and a direct retrieval timeout.
- `www.incometaxindia.gov.in`: cooldown until 6 November 2026, 01:38:15 UTC after 11 HTTP 403 responses from the legacy headless API.
- `www.incometax.gov.in`: per-item retry cooldown until 6 November 2026, 03:21:26 UTC.
- CESTAT: CAPTCHA-gated; no bypass.
- DGTR: its website policy requires prior email permission before reproduction; direct links are permitted.
- Other government portals with all-rights-reserved or prior-permission terms remain rights-held.

TLS verification stayed enabled. No CAPTCHA, source cooldown or reproduction restriction was bypassed.

## Historical backfill priorities

No new historical candidate was added in this interval. Highest-value remaining work:

1. Original as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year; six 2009–2013 components remain rights-held.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendment history.
5. CBIC notifications, circulars, customs and central-excise instruments.
6. DTAA/TIEA/MoU treaty texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash reconciliation and search-index validation.

The prior tree crosswalk at 17:05:23 UTC reported 4,143 entries and 2,714 PDF paths (2,427 under `documents/official/`). A fresh recursive tree read was not available in this run; these remain prior-snapshot figures, not a new tree audit. Full LFS payload/hash coverage is incomplete. No subject/year catalogue is declared complete.

## Repository changes in this checkpoint

- Recomputed queue integrity metadata; no candidate IDs changed.
- Updated `research/source-registry.json` with the 17:33 UTC discovery, live queue/manifest SHAs, Actions #733 metrics and source blockers.
- Updated `research/LATEST.md` and `research/COVERAGE.md` with current queue metrics and the prior-tree-snapshot limitation.
- `research/download-manifest.json` unchanged; no media delta.
- `research/backfill-plan.md` unchanged; no new historical source candidate was justified.
- `.github/workflows/ingest-official-pdfs.yml` unchanged.
- No PDF or LFS media was written.

The separate hourly automation remains enabled with no end date. The repository workflow YAML still declares its hourly cron, but its independent enabled-state API flag is not directly verified here. No automation or workflow was paused or cancelled.
