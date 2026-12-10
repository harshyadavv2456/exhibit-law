# Hourly live-first tax-law collector report — 1 December 2026, 20:00 IST

## New-release discovery

- **0 new official statutory/administrative tax publications were confirmed after the 15:40 IST checkpoint.** The Income Tax e-Filing latest-updates listing still displays 06-Nov-2026 as its newest dated tax update; the CBIC Tax Information Portal latest-updates index still displays 28-Oct-2026. GST Council's latest press release remains the 57th-meeting recommendations dated 08-Oct-2026 (recommendations/FAQs are not enacted law).
- **One new official tax-case docket listing was identified after the 15:40 checkpoint:** *Ernst and Young U.S. LLP v. Commissioner of Income Tax*, SLP(C) No. 36320/2026, Diary 56993/2026, latest-orders upload 01-Dec-2026 16:56:40 IST. The official 01-Dec daily cause list marks it **FOR ADMISSION**. No substantive order date or order PDF was verified. It is watch-only, not a judgment archive item.
- The watch candidate is recorded in [metadata-only addendum](../../download-queue-addenda/2026-12-01/20261201T2000IST-sci-tax-docket-watch.json). This is **not** a canonical queue insertion; the canonical queue could not be safely parsed through the authorized connector.
- The 15:40 checkpoint's Gazette IDs remain unresolved media candidates: 278307 (CBDT Notification 157/2026), 278319 (CBIC Notification 99/2026-Customs (N.T.)), and 278304 (Central Excise Notifications 59/2026 and 60/2026). They were not duplicated or represented as archived. Their official PDF binaries, final URLs, first-page identities, hashes and LFS objects remain unverified.

## Ingestion and workflow evidence

- New verified PDF binaries this run: **0**
- Actual new LFS payload bytes uploaded: **0**
- New manifest records / canonical queue mutation: **0 / 0**
- Historical PDF binaries newly verified / subject-year catalogue families reconciled: **0 / 0**

Latest completed ingestion run available in Actions: [#1045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46574490331), push-triggered, failed in the final integrity/progress step after its ingestion step completed. Its post-run summary reports **1,054 pending; 4 attempted; 4 failures; 0 verified new files; 0 new LFS bytes; 919 permission skips**. Failure types: two eGazette first-page identity mismatches (Customs Notifications 37/2026 and 94/2026-Customs (N.T.)); one Supreme Court order endpoint returned non-PDF content (Diary 10607/2023); one NAA order URL returned non-PDF content (Bollineni Developers). The priority-LFS audit verified 33 existing objects totaling 36,369,157 payload bytes read for verification; this is **not** new upload volume.

Latest scheduled Actions run listed: [#1039](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46561097535), created 01-Dec 02:26:39 UTC. It failed at the collector test step before discovery or download. The test suite reported 2 failures and 1 error:
- backlog eligibility expected 1 but got 0;
- existing Gazette 277953 metadata test expected the eGazette root source URL, but only the Income Tax Department URL was present;
- Notification 142/2026 test raised KeyError for missing `official_gazette_id_source_note`.
The Actions run list currently shows no scheduled run later than #1039. The workflow YAML still contains the hourly cron, but later schedule delivery/execution is not evidenced by the live Actions list. No runner-side source checks were made by #1039.

## Live repository evidence

Live `main` was fetched at the start of this run: `fa68e72a08f2087f7ede2011cfd334de0eb5e63c`.

Current pre-write blob SHAs and sizes:
- `research/download-queue.json`: `fddcf7b1264a0afbcbb2eb38f8d716461878479b`, 4,627,688 bytes
- `research/download-manifest.json`: `112f004e24afe797c43fa0ffde008b11fba70928`, 5,312,188 bytes
- `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`, 3,558,710 bytes

The queue and manifest bodies again returned empty because of their size; they were not modified. Last reconciled snapshot only: queue **1,054**; manifest **2,716 records / 2,714 unique**; declared bytes **1,820,669,294**. These are carried-forward manifest claims, not fresh counts or actual LFS payload totals.

The live tree contains **2,439** `documents/official/*.pdf` paths and **319,680 bytes** of Git pointer text. Pointer text is not PDF payload. No new media pointer or LFS object was added.

A metadata-only candidate commit was made after the live-state fetch: `11af2741f0cfe70349120a1612cfa0d62bb7cf9a`. Current `main` SHA is **`11af2741f0cfe70349120a1612cfa0d62bb7cf9a`**. No queue/manifest or PDF/LFS write was made.

## Source status

- **Official SCI:** latest-orders index and 01-Dec daily/advance cause lists accessible through indexed official results; the E&Y case is listed for admission, not as a verified new decision.
- **Income Tax Department:** portal accessible; dated latest tax update shown as 06-Nov-2026. FADS 2026 help/manual content is available, but the scheme was already operationalized in August and is not a new publication for this checkpoint.
- **CBIC Tax Information Portal:** indexed latest update 28-Oct-2026; no newer dated tax instrument confirmed.
- **GST Council:** 57th-meeting recommendations/FAQs dated 08-Oct-2026; nonbinding recommendations/guidance.
- **ITAT:** official What's New page shows 01-Dec cause/revised cause and pronouncement lists. These are procedural listing materials; individual signed substantive orders have not been verified from these entries.
- **eGazette:** latest candidate IDs were surfaced in the prior 15:40 report, but direct binary/final-URL and first-page identity validation remain pending. Last runner evidence shows some eGazette retrievals succeeded but failed identity matching; strict TLS was not disabled.
- Prior runner blockers remain: `wm.incometaxindia.gov.in` RSS HTTP 403; Income Tax headless search HTTP 403; GSTAT listing routes fail TLS certificate verification; SCI and NAA candidate endpoints returned non-PDF content. These are carried-forward runner observations, not new probes this run.

## Historical backfill

Catalogue families reconciled: **0**. Highest-value gaps remain original/as-enacted and amendment/commencement chains for Income-tax Acts 1961/2025 and Rules 1962/2026; Finance Acts/Bills/memoranda by year; GST Acts and post-2017 CBIC instruments; treaties/protocols/TIEAs/MoUs; annual forms/instructions/FAQs/schemas/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS object reconciliation.

No completeness claim. The hourly monitoring task remains ongoing; no automation was disabled.
