# NeuroTrom — hourly live-first tax-law audit

**Checked:** 27 November 2026, 01:38 IST (26-Nov-2026 20:08 UTC)  
**Priority:** discover current official releases first; historical backfill remains secondary.

## Live repository state

- Branch: `main`
- Main commit SHA at start of this audit: `0d8989122e0619fd0dbe0ba5e0055673ff70adb1`; the recursive tree response reported this SHA and was complete (4,519 entries; `truncated=false`).
- Audit report commit, verified on `main` after write: `8eba48f057c09770fc8fae92e281969ebc5a4d2b`.
- Queue blob: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, 3,988,111 bytes; parsed **1,038 documents / 1,038 unique IDs / 0 duplicate IDs**, stored update timestamp 2026-11-23T11:39:52Z.
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes; parsed **2,716 records / 2,714 unique IDs / 2 duplicate records**. 2,715 records have status `downloaded`; 1 is pending. Declared bytes across downloaded records: **1,819,847,426**; deduplicated by document ID: **1,819,348,738**. These are manifest declarations, not a fresh archive-wide LFS payload audit.

## New-release discovery

Since the latest recorded source checkpoint at 26-Nov-2026 23:41 IST, **0 newly published in-scope tax-law items were verified**.

- Official eGazette's latest 26-Nov extraordinary entries are Ministry of Home Affairs Gazette 278175 and Ministry of Law and Justice Gazette 278176; neither is tax-law material based on the official listing. The latest visible Ministry of Finance entries remain 25-Nov: Gazette **278173** (“Notification no 08 by 2026 dated 25 November”) and **278172** (corrigenda to notification 5 of 2026). These are existing discovery candidates, not newly published in this interval. Listing metadata does not establish exact instrument identity or PDF media. Official listing: https://egazette.gov.in/
- The live authoritative queue does **not** contain any record mentioning 278173 or 278172, although earlier candidate addenda exist. Those candidates therefore remain staged/metadata-only and are not confirmed as queued. Their exact official PDFs, first-page identity and permission/media validation remain pending.
- CBDT's official notification page was checked; no newer dated statutory card than the already reported Notification 141/2026 (posted 6-Nov; dated 4-Nov) and 139/2026 (posted 3-Nov; dated 30-Oct) was verified in this interval.
- CBIC Tax Information Portal's latest surfaced dated tax update remains 10/2026-Central Tax (Rate), 28-Oct-2026; direct page access timed out in the research reader. Previously reported Circulars 49/50 of 2026-Customs and Notification 96/2026-Customs (N.T.) remain unverified primary-source leads and were not promoted to verified queue items.
- No new substantive signed tax judgment/order body was verified. No new GST Council recommendation was verified; recommendations remain nonbinding until implemented.

## Actions and media

Latest live scheduled Actions run: [#1022](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45885538574), attempt 1, failed at 2026-11-26T19:41:45Z. Job `download-and-commit` ID `140135199259` reports `runner_id=0`, `steps=[]`; runner was never assigned. Collector did not execute.

- Newly verified PDF binaries: **0**
- Actual LFS payload bytes added this run: **0**
- Collector document attempts / document-level failures: **0 / 0** (no runner; workflow startup failure is separate)
- Queue IDs / manifest records added: **0 / 0**
- Exact startup/platform cause: unavailable in returned Actions metadata; no executable job logs or steps.

Current workflow YAML still declares hourly cron `21 * * * *` UTC, discovery before ingestion, and strict TLS. No TLS bypass or manual write to the authoritative queue was attempted.

## Priority item cross-check

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain in the live manifest with `downloaded` status and prior verified media records. Current LFS pointer text matches each manifest OID and size:

- Notification 121/2026: SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, 421,278 bytes.
- DGIT(Systems) Notification 3/2026: SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, 929,515 bytes.

The pointer text and manifest metadata were re-fetched; the underlying LFS binaries were **not** materialized/re-hashed in this pass. Neither item was requeued.

## Source access observed

- eGazette official recent-extraordinary listing: accessible in search-reader results; 26-Nov index entries were inspected. Direct binary download/runner TLS not tested this pass.
- Income Tax Department official notifications page: accessible, but reader returned only page shell/headings; dated card state relies on previous official-page check.
- CBIC Tax Information Portal: official search result surfaced 28-Oct update; direct open timed out. No GitHub Actions runner host probe.
- Supreme Court/court portals: no new signed tax decision body verified in this interval.

## Historical backfill

Historical catalogue families reconciled: **0**. Highest-value gaps remain original Income-tax Act, 1961 and Rules, 1962 / S.O. 969(E) plus amendment/corrigendum chain; year-wise Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Act, 2025 / Rules, 2026 transition and version history; post-2017 GST Acts/amendments and CBIC instruments; treaties/protocols; annual forms/schemas/validation rules; and substantive searchable signed SC/HC/ITAT/CESTAT/GSTAT decisions. Archive-wide duplicate/unmanifested LFS pointer reconciliation remains open.

Coverage is incomplete. New-release monitoring remains first priority; historical backfill continues as a secondary workstream.
