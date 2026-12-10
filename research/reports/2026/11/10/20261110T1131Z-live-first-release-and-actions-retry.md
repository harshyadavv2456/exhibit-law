# Live-first official release sweep and Actions retry — 10 November 2026, 17:01 IST (11:31 UTC)

## Live state at run start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit: `a2fcf066311d9e715e988eae3d2ee3989f560c08`; tree: `e7f5eb5c5c4fd016f96222f2d498f848e501d1a0` (4,293 entries; not truncated).
- Live blob SHAs: queue `2cc4a4129825f2b70fb07c206347d7538030032e`; manifest `e291daf9a9bcff871b3e5a8798bcc87e37bdb4f7`; source registry `b1eb8e0ff0fb7168f3bd64d414f5279c96a04c6d`; coverage `fcb964f5487721fd0e945ed28640db53925f8986`; backfill plan `cfa2c21a1de8f5acde6b6ab2056ae9a36ed254bc`; latest `427edaf5b5edff74dc5d95ce6d2d874cf4296020`; ingestion workflow `61c0968cde5001f7bba0e2ddeae02926a46642f3`.
- Queue: **888 records / 888 unique IDs / 0 duplicates**; 338 direct PDF URLs; 53 candidate-only PDF URL records; 497 records with neither a direct nor candidate PDF URL. Remaining queue: **888**.
- Manifest: **2,708 records** (2,707 status `downloaded`, 1 `pending_identity_verification`); 2,697 PDF-path records; 1,816,515,074 total declared bytes; 1,815,693,206 downloaded-status declared bytes; 1,811,249,274 PDF-path declared bytes.
- Structured media verification in the manifest: **33 records / 36,369,157 actual bytes**. This is the sum of recorded `actual_byte_count` values, not a fresh re-download or full-LFS rehash.
- The manifest's last collector summary is timestamped 2026-11-10T10:41:11Z: 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 downloader failures, 764 permission skips and 15 item retry-cooldown skips. The active manual source cooldown for `www.incometaxindia.gov.in` runs until 2026-11-10T18:38:49Z after 11 prior HTTP 403 responses. The 15 per-item cooldown skips include `egazette.gov.in` and `www.naa.gov.in`.
- Last full PDF/tree crosswalk (15:45 IST checkpoint; the later main commit changed no PDF paths): 2,718 PDF paths; 2,430 manifest-tracked LFS pointers with 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested PDF paths (one Finance Act 2025 pointer and 20 sample fixtures). Pointer text size is metadata, not payload bytes. No payload rehash was performed in this run.

## New-release discovery since the 15:45 IST checkpoint

**New in-scope tax-law releases: 0. New queue IDs: 0. New substantive tax judgment/order bodies: 0.**

- **eGazette:** the current search-indexed home listing shows a 10-Nov Ministry of Finance item titled as an auction/re-issue of 6.94% Government Securities. That is a securities-auction publication, not a tax-law instrument, so it was excluded. Other visible 10-Nov entries are from Railways, Road Transport and Highways, and Home Affairs, with no tax instrument identified. The eGazette recent-upload listing was also inspected; direct binary retrieval remains unavailable for archive-grade verification. [Official eGazette listing](https://egazette.gov.in/).
- **CBDT / Income Tax:** the official Income Tax Department notifications route returned HTTP 403 in web retrieval. The last dated instruments already represented in the live queue/manifest remain Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov), as recorded in the prior live-first checkpoint. Income Tax e-Filing help pages reviewed as updated 10-Nov concern operational how-to material (CSI file / estimator), not new legal instruments; they were not treated as law or queued as PDF media.
- **CBIC:** the official Tax Information Portal search result still surfaces 28-Oct-2026 Notification 10/2026-Central Tax (Rate), already represented; direct portal open timed out. The CBIC homepage's visible HSNS Cess notifications are already represented. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/).
- **GST Council:** the official homepage continues to list the 57th-meeting press release and FAQs for the 08-Oct-2026 meeting. Both are already represented in the queue. Recommendations remain nonbinding explanatory material pending competent implementing instruments. [GST Council homepage](https://www.gstcouncil.gov.in/) · [Press-release archive](https://www.gstcouncil.gov.in/archive-press-release).
- **Courts / tribunals:** the Supreme Court public judgments list shows latest listed judgment uploads dated 06-Nov; no new tax-specific judgment body surfaced. The Delhi High Court page shows CUSAA 132/2022 (Harish Goyal v. Commissioner of Customs), judgment dated 06-Nov, already queued and permission-blocked; no 10-Nov tax judgment was surfaced. ITAT's visible 05/06-Nov pronouncement lists are indexes, not individual substantive judgments. CESTAT's homepage states last updated 14-Oct-2026; no new substantive order body surfaced. These negative findings are limited to the indexed pages/searches inspected, not an exhaustive case-law census.
- Official page evidence: [GST Council latest items](https://www.gstcouncil.gov.in/) · [Supreme Court latest judgments](https://www.sci.gov.in/) · [Delhi High Court](https://delhihighcourt.nic.in/) · [ITAT](https://itat.gov.in/) · [CESTAT](https://cestat.gov.in/).

## Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` and carry structured `media_verification.status=verified` records. Their live LFS pointer text was fetched and matched:

- Notification 121/2026: `%PDF-` signature and first-page identity in the existing structured record; 421,278 actual bytes; SHA-256 / LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size 421,278.
- DGIT(Systems) Notification 3 of 2026: `%PDF-` signature and first-page identity in the existing structured record; 929,515 actual bytes; SHA-256 / LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size 929,515.

The pointer texts match the manifest. Payloads were not freshly downloaded or rehashed in this run. Neither item was requeued.

## Actions and media delta

- Latest workflow run: [#914](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42757261042), attempt 4, failed. Job `129802288665` has no visible steps; log retrieval returned HTTP 404 `BlobNotFound`. The collector did not execute and no runner-side host checks occurred. The underlying startup cause is not exposed by the available job response.
- One authorized rerun of the failed job was attempted; attempt 4 also failed before visible steps. No repository media write was attempted by the workflow.
- This run's collector attempts/failures: **0 / 0 (collector never started)**. New verified PDFs: **0**. Actual LFS payload bytes added: **0**. Do not treat the stale 10:41Z manifest summary as metrics from this failed Actions attempt.
- The workflow still declares hourly cron `21 * * * *` UTC; it was not paused or disabled. The next scheduled run remains responsible for retrying the pipeline.

## TLS / false-success correction

The prior report `research/reports/2026/11/10/20261110T1036Z-verified-key-gazettes.md` described retrieval of the Finance Act 2025 and Income-tax Act 2025 using insecure TLS after certificate verification failed. A correction was committed in `d53957d853cb5d34e44593a3f5c85928a1ce93d6`. Those retrievals are **not accepted as verified official-source media**. The Finance Act 2025 LFS pointer remains unmanifested and unverified; the as-enacted Income-tax Act 2025 text and commencement/version history remain open gaps.

The current production downloader was inspected: it uses `ssl.create_default_context(cafile=certifi.where())`, hostname checking and `CERT_REQUIRED`; its additional eGazette intermediate certificates are chain-building material only, with partial-chain trust disabled. No `verify=False`, `curl -k` or unverified SSL context was found in the current production downloader. If strict verification fails, the affected item remains pending and an alternate official host is required.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original/as-enacted Income-tax Act, 2025 and complete commencement/version history.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014; keep Bills separate from enacted Acts.
4. Complete Income-tax Rules, 1962 and 2026, amendments, corrigenda, forms, instructions, FAQs, schemas and validation rules.
5. Original CGST, IGST, UTGST and Compensation Acts, post-2017 amendments, and complete CBIC notification/circular/order series.
6. DTAA/TIEA/MoU texts and protocols with Indian-notified counterparts and effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment/order bodies; do not count cause lists or pronouncement indexes as decisions.
8. Full payload-level PDF signature, first-page identity, final-URL, byte-count, SHA-256 and LFS-pointer audit across the manifest PDF paths.

Coverage remains incomplete. No third-party mirror was used, and no new archive media was claimed.
