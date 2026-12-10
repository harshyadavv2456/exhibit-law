# Hourly live-first tax-law collector report — 1 December 2026, 12:39 IST

Run timestamp: 2026-12-01 07:09 UTC. This is a live-source and repository audit, not a completeness declaration.

## New-release discovery

- Newly confirmed official Indian tax-law publication since the last live checkpoint: **0**.
- New verified PDF binaries / new manifest records / actual LFS bytes uploaded: **0 / 0 / 0**.
- Official sources rechecked: Income Tax e-Filing latest updates, CBIC Tax Information Portal, GST Council What's New, Supreme Court latest information, and ITAT What's New.
- The Income Tax e-Filing latest-updates index currently shows 06-Nov-2026 as its newest displayed tax update; CBIC Tax Information Portal displays 28-Oct-2026 as its latest update. GST Council currently surfaces the 57th-meeting press release and FAQs (recommendations/guidance, not enacted law). Supreme Court's 01-Dec latest-information entries are listing notices; no new substantive tax judgment was confirmed. ITAT shows 30-Nov pronouncement lists and cause lists; these are candidate/order-list sources, not proof that individual substantive orders have been ingested.
- No index listing was treated as a verified PDF archive item.

## Latest completed ingestion evidence

Workflow [#1045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46574490331) (01-Dec 04:16–04:20 UTC) completed with **failure**, despite successful discovery and download steps.

- Queue summary: 1,054 pending; 4 attempted; 4 failures; 919 permission skips.
- Newly archived PDFs: **0**; newly uploaded LFS bytes: **0**.
- Failure set: two eGazette PDF identity mismatches (G.S.R./notification identity groups not present on first page for Customs Notification 37/2026 and 94/2026-Customs (N.T.)); one Supreme Court order endpoint returned non-PDF content (Diary 10607/2023); one NAA order URL returned non-PDF content (Bollineni Developers).
- The priority-LFS audit independently verified **33 existing PDF objects**, totaling **36,369,157 payload bytes read for verification**, with 0 media/first-page failures. This is not newly uploaded content. Two constituent-instrument mappings and one explicit recheck remain pending. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were included in the priority verification; neither was requeued.
- The preceding scheduled run [#1039](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46561097535) failed at collector tests before discovery; its post-run step correctly refused to use a stale summary.

## Live repository state

Fetched live `main` tree and current blobs:

- `main`: `db1c3e42582a8498c9a06dd13f068c790ab35950`
- `research/download-queue.json`: blob `fddcf7b1264a0afbcbb2eb38f8d716461878479b` (4,627,688 bytes)
- `research/download-manifest.json`: blob `112f004e24afe797c43fa0ffde008b11fba70928` (5,312,188 bytes)
- `research/source-registry.json`: blob `7b164880eb5a55d87ef77d8dd49fad4a789867f4` (3,558,710 bytes)
- Tree contains 2,439 paths ending in `.pdf`; corresponding Git blob pointer text totals 319,680 bytes. Pointer text is not LFS payload size.

The canonical queue/manifest are multi-megabyte; the authorized GitHub file-read interface returned empty/oversized responses, so this run could not independently parse their full current bodies or recompute the manifest's unique-record and declared-byte totals. The last reconciled snapshot remains 2,716 manifest records / 2,714 unique records / 1,820,669,294 declared bytes; these are **carried-forward manifest claims**, not fresh current totals or actual LFS bytes. The latest manifest run summary reports 1,054 pending.

## Source reachability and blockers

- **Worked in this runner:** GitHub authenticated API/tree and Actions logs; eGazette strict-TLS discovery and PDF retrieval for two candidates (media obtained but identity validation failed); Income Tax/CBIC/GST Council/SC/ITAT discovery steps completed.
- **Failed or blocked:** `wm.incometaxindia.gov.in` RSS returned HTTP 403; GSTAT listings `gstat.gov.in/announcements`, `/Whats-new`, `/explore-service`, `/orders` failed strict TLS certificate verification; Income Tax Department headless search returned HTTP 403 for 11 queries; the SCI order route and NAA order URL returned non-PDF responses.
- TLS verification was not disabled. Failed items remain retryable; no third-party mirror was substituted.

## Historical backfill

Catalogue families reconciled this run: **0**. No historical PDF binaries verified. Highest-value open gaps remain:
1. Income-tax Act 1961 and Act 2025 original/as-enacted texts, amendment and commencement chains; Income-tax Rules 1962/2026 and corrigenda.
2. Finance Acts, Bills and memoranda year-by-year.
3. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC rules, notifications, circulars, orders and corrigenda.
4. Treaty/protocol/TIEA/MoU versions and effective dates.
5. Annual forms, instructions, FAQs, schemas and validation rules.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions and manifest-to-LFS object reconciliation.

The workflow file retains its hourly cron. At 07:09 UTC, the Actions run list had no later scheduled event than #1039 (02:26 UTC); the absence of a later schedule-triggered run is a scheduling-delivery gap to monitor, not a reason to disable the task.

Official listings checked:
- https://www.incometax.gov.in/iec/foportal/
- https://taxinformation.cbic.gov.in/
- https://gstcouncil.gov.in/what-s-new
- https://www.sci.gov.in/
- https://itat.gov.in/page/whatsnew

No full-coverage claim is made.
