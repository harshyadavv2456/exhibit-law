# NeuroTrom live-first collector checkpoint — 29 November 2026, 13:38 IST

**Run time:** 2026-11-29T08:08:03Z  
**Live-first priority:** official releases since the 08:34 IST checkpoint; historical work secondary.

## New publication discovery

- **New distinct tax-law instrument published since the prior checkpoint: 0 confirmed.**
- eGazette's current recent-exceptional listing continues to identify the 27-Nov Ministry of Finance instruments already staged:
  - Gazette 278190 — Customs Notification 97/2026-Customs (N.T.), S.O. 6393(E).
  - Gazette 278212 — CBDT Notification 154/2026, S.O. 6394(E).
  - Gazette 278237 — Income-tax (Ninth Amendment) Rules, 2026, G.S.R. 1011(E), Notification 155/2026.
  - Gazette 278238 — Customs Notification 98/2026-Customs (N.T.), S.O. 6428(E), appointment of common adjudicating authority.
  Their official text identity was recorded in the 08:34 checkpoint; this run did not add duplicate candidates.
- eGazette now lists multi-subject weekly issues dated 28-Nov (IDs 278240, 278241, 278242 and 278254). These are review leads only. Their complete contents were not parsed, so no tax instrument is inferred from the weekly index.
- The 29-Nov GSTAT What's New listing for bench reconstitution conflicts with the archive's 1-Aug date for Office Order 4/GSTAT/PB/2026. It is a listing refresh/repost until the actual attachment is compared.
- Supreme Court's official Latest Orders and homepage Judgments sections confirm the previously staged 28-Nov case **CGST and Central Excise v. Indore Treasure Market City Pvt. Ltd.**, C.A. 14942/2026, Diary 55662/2024. This is additional official index evidence, not a newly published item in this checkpoint. The signed judgment PDF locator and binary remain unresolved.

## Queue and media status

- Candidate metadata shard updated: `research/download-queue-addenda/2026-11-29T0705Z-sci-gst-judgment-and-gstat-listing-recheck.json`.
- It remains `merge_on_main:false` and `canonical_queue_updated:false`; the judgment is not claimed as canonically queued.
- Newly verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- New manifest records: **0**.
- Collector download attempts/failures: **0 confirmed**.
- Historical catalogue families reconciled: **0**.

## Live repository state

- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`.
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`.
- The authorized GitHub connector returned empty content for both large JSON files, so their current membership/counts could not be freshly parsed. Carry-forward only: queue 1,038 unique candidates; manifest 2,716 records / 2,714 unique; declared bytes 1,820,669,294. These are not freshly verified totals or actual LFS payload size.
- Notifications 121/2026 and 3/2026 were not requeued; their binaries were not re-materialized or re-hashed in this run.

## Actions and source access

- Authorized failed-job rerun for [Actions run #1031](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46214713486) failed before workflow steps (latest job 141278251303, no runner steps exposed). Log retrieval returned Azure `BlobNotFound` 404. A further authenticated rerun was accepted; it is pending, and no collector/LFS activity is confirmed.
- Official eGazette, Income Tax Department, CBIC Tax Information Portal, ITAT, Supreme Court and GSTAT listings were accessible through web research. This is web-reader access only; **runner-side host connectivity was not tested**.
- eGazette's known GitHub Actions TLS certificate verification failure remains unresolved. TLS verification was not disabled.

## Historical gaps

No subject/year catalogue family was reconciled. Highest-value gaps remain the Income-tax Act 1961 and Rules 1962 amendment/commencement chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition; post-2017 GST/CBIC instruments; treaty/protocol versions; annual forms/schemas/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS object reconciliation.

## Commit

- Metadata refresh commit: `1d4952c1854227c25603e08627389733368ef4d9`.
- No PDF media or LFS payload was added. Coverage remains incomplete.
