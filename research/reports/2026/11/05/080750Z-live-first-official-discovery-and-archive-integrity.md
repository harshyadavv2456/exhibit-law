# Live-first official discovery and archive-integrity checkpoint

**5 November 2026 · 13:37:50 IST / 08:07:50 UTC**

## Executive delta

- New primary-verified tax-law instruments: **0**.
- New individually verified substantive tax judgments: **0**.
- New queue IDs: **0**.
- Existing candidates enriched in this interval: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Downloader attempts: **0**; failures: **0**.

This checkpoint covers official-source discovery from the previous committed research checkpoint at 07:05:12 UTC through 08:07:50 UTC.

## 1. Official-source discovery

### Income Tax Department

The official [Income Tax Department Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) opened successfully. Its latest dated entry remains **03-Nov-2026**, describing CBDT Notification 139/2026 dated 30-Oct-2026. The linked instrument is G.S.R. 961(E), the Income-tax (Eighth Amendment) Rules, 2026, introducing Rule 189A and Form 112A. The 27-Oct card describes Notification 137/2026 / Seventh Amendment Rules as “proposed”, but its linked official PDF is the already-archived final notification; no duplicate draft or new candidate was created. citeturn465920view0

Notification 139/2026 remains in the queue, not in the downloaded manifest. Its previously verified separate binary is 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; no repository LFS pointer exists. Its next item-level retry is **05-Nov-2026 10:33:31 UTC (16:03:31 IST)**. At this checkpoint it is not yet eligible. The separate headless API source cooldown on www.incometaxindia.gov.in runs until **06-Nov-2026 01:38:15 UTC**. Do not shorten either cooldown.

### CBIC

The official [Tax Information Portal](https://taxinformation.cbic.gov.in/) search result still shows **28-Oct-2026** as the latest dated batch, including 09/2026 and 10/2026 Central Tax (Rate) and related counterparts. Direct open timed out. The [CBIC homepage](https://www.cbic.gov.in/) search result still lists “Seeking comments/suggestions on the draft Warehousing Operations Regulations, 2026”. That draft is already tracked in source-registry `pending_scope_review`; secondary sources report CBIC letter F. No. 473/12/2026-LC dated 21-Sep-2026, but the date and draft contents remain secondary-only. It is a draft consultation, not notified or in-force law. No new queue candidate was added. citeturn195180search2turn301336search0turn972355search1

### eGazette

The official [eGazette home page search result](https://egazette.gov.in/) shows recent Extraordinary Gazette rows through 03-Nov-2026; the visible rows concern Railways, FSSAI, Petroleum and IFSCA, not a new tax instrument. Existing Gazette 277668 is dated 04-Nov-2026 and remains queued. Its exact official PDF URL is `https://egazette.gov.in/WriteReadData/2026/277668.pdf`, but the binary and first-page identity remain unverified. Its manual host cooldown runs until **06-Nov-2026 07:05:12 UTC**. No TLS bypass or third-party media was used. citeturn195180search3

### GST Council

The official [Press Release page](https://www.gstcouncil.gov.in/press-release) opened successfully. Its latest visible press release remains the 57th-meeting recommendations dated **08-Oct-2026**. These recommendations are nonbinding until implemented through operative instruments. citeturn356576view4

### Courts and tribunals

- **ITAT:** current search results show 05-Nov revised cause lists and a 03–05-Nov pronouncement list. These are procedural lists, not individually verified judgments. citeturn972760search0
- **Delhi High Court:** the official Latest Judgments page lists CUSAA 92/2025, *The Commissioner of Customs (Export) v. M/s G.D. Manglam Exim Pvt. Ltd. (now M/s Welldone Exim Pvt. Ltd.)*, dated **04-Nov-2026**. This case was already a metadata-only watchlist item; it is not a new discovery in this interval. Court terms restrict systematic electronic database storage without permission, so no PDF was fetched. citeturn465920view3
- **Supreme Court:** no new substantive tax judgment was individually verified in this interval.
- **GSTAT:** the latest runner discovery sweep recorded strict-TLS handshake failures on four catalogue paths.
- **CESTAT:** the previously recorded CAPTCHA-gated case-law search remains a blocker; no bypass was attempted.

## 2. Live repository and archive state

### Live blob SHAs fetched at run start

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `0d436cd3aa4327a0e4bf5e98de6326b55ed2f774` |
| `research/download-manifest.json` | `0e716659f6d445f83dd3db2c8137697e8577e3d1` |
| `research/source-registry.json` | `ac4d86eccb7656088fa86fedbdc99b9d1f280042` |
| `research/LATEST.md` | `e723cdf9759ba41bc6654cf962b96e9af9ea5f2a` |
| `research/COVERAGE.md` | `e282eceeba3a6efac3d62e023a82e71e6076933b` |
| `research/backfill-plan.md` | `2b15798f294c9862a792453baa520769ead4611c` |
| `.github/workflows/ingest-official-pdfs.yml` | `a22d9ce90950876d916e6e5de9695d65ccb3a2fa` |

The latest main commit at run start was `075c96f130e6b65364b784f447483bd6165c729b`. A recursive tree-read action was not available through the connected GitHub interface, so no current tree SHA or current tree-entry count is asserted. The last full tree audit remains 04-Nov-2026 17:11:19 UTC: 4,119 entries, 2,713 PDF paths, untruncated.

### Parsed live counts

| Measure | Live value |
|---|---:|
| Queue candidates | 384 |
| Queue with PDF URLs | 256 |
| Queue without PDF URLs | 128 |
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |

The single pending manifest record is Titanium Dioxide Gazette 277401; first-page identity remains unresolved. Declared bytes are manifest values, not a fresh download.

## 3. Latest runner and workflow evidence

The latest manifest summary is timestamped **07:42:02 UTC**:

- 384 queue entries.
- 0 download attempts.
- 0 new files.
- 0 bytes downloaded or archived.
- 0 failures.
- 8 source-cooldown skips (eGazette).
- 8 manual source-cooldown skips (eGazette and Income Tax).
- 313 permission skips.

The latest portal-discovery summary is timestamped **07:41:48 UTC**:

- 40 pages checked.
- 0 new candidates.
- 4 index failures, all on GSTAT paths with `SSLV3_ALERT_HANDSHAKE_FAILURE`.
- Headless Income Tax API not checked under its active source cooldown.
- 1 manual source-cooldown skip recorded in that portal sweep.

The latest inspectable GitHub Actions run remains [#712](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41974992285), a manual dispatch. It concluded successfully but made 0 download attempts, verified 0 new PDFs and added 0 LFS bytes. It reverified 30 existing priority PDFs totalling 34,807,855 existing payload bytes. That byte count is not a new upload.

The repository workflow YAML still declares `21 * * * *` UTC. The latest confirmed scheduled run recorded in the source registry is #705; #712 was manual. The repository workflow's enabled-state API flag remains unverified.

## 4. Protected LFS pointer checks

Live pointer files were re-read from main:

| Document | Pointer blob size | Payload OID | Declared payload size |
|---|---:|---|---:|
| Notification 121/2026 | 131 bytes | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | 131 bytes | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 bytes |
| Finance Act 2025 | 132 bytes | `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` | 1,280,178 bytes |

All pointer OIDs and sizes match their live manifest records. These are pointer checks in this run, not fresh payload downloads. Neither protected notification was requeued.

## 5. Historical backfill

No new historical candidate or PDF was added. The six 2009–2013 Finance Bill/direct-tax components remain rights-held and candidate-URL-only.

Highest-priority gaps remain:

1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise Finance Acts, Bills and memoranda.
4. Original GST Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
9. Reconciliation of 278 archived-but-unindexed documents in the last stored integrity snapshot.

No subject/year catalogue is declared complete.

## 6. Automation and next priorities

The separate hourly automation was privately checked and remains enabled, with no end date. No pause, cancellation or schedule change was made.

Next priorities:

1. Keep live discovery first; do not wait for historical backfill.
2. Retry Notification 139/2026 only when its item cooldown expires at 16:03:31 IST, using the exact official e-Filing URL, strict TLS, and LFS pointer validation.
3. Keep eGazette candidates pending until the source cooldown expires and item-level rights/identity review permits retrieval.
4. Continue seeking official alternate hosts for GSTAT and CBIC sources without weakening TLS.
5. Continue the Act/Rules/Finance Act/treaty/judgment year-wise backfill and reconcile the archived-but-unindexed corpus.

No media or manifest/queue records were changed in this interval.
