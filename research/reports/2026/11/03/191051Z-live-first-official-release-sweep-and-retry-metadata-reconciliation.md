# Live-first official-release sweep and retry-metadata reconciliation

**Checked:** 4 November 2026, 00:40:51 IST (`2026-11-03T19:10:51Z`)  
**Discovery window:** `2026-11-03T18:06:25Z`–`2026-11-03T19:10:51Z`

## 1. Executive result

No new primary-verified Indian tax-law instrument, substantive tax judgment or historical candidate was identified in this discovery window. No new queue ID was required. No new PDF binary was verified and no LFS bytes were uploaded.

A real data-integrity correction was made: nine stale queue `next_eligible_retry_at_utc` values were reconciled to the collector's actual 24-hour cooldown rule, derived from each item's `last_attempt_at_utc`. The queue remains 328 unique candidates.

## 2. Official release discovery

### CBDT / Income Tax Department

The official Income Tax e-Filing Latest News search result still identifies CBDT Notification 139/2026, G.S.R. 961(E), listed on 03-Nov and dated 30-Oct-2026. The linked official PDF text view identifies the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A. Rule 1(2) makes the amendment effective on Gazette publication, 30-Oct-2026.

The candidate is already queued and is **not archived**. A separate sandbox previously verified an official raw PDF binary of 320,031 bytes with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, but the binary is not persisted in the repository, has no LFS pointer and has no manifest archive record. The next eligible retry is 04-Nov 09:23:34Z. No second attempt was made during the active cooldown.

Official listing: https://www.incometax.gov.in/iec/foportal/latest-news  
Official PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf

### CBIC / GST

The latest visible CBIC Tax Information Portal batch remains dated 28-Oct. Existing Notification 03–07/2026-Central Tax (Rate) candidates are already in the queue. In particular, Notification 07/2026-Central Tax (Rate) has the official CBIC URL:

https://taxinformation.cbic.gov.in/view-pdf/1010784/ENG/Notifications

Its publication/effective dates and subject remain reported metadata only; the primary binary and first-page identity have not been retrieved. Reproduction terms for the Tax Information Portal remain unresolved. The candidate stays pending and no third-party PDF was used.

Actions #665 successfully checked the CBIC-GST homepage and sitemap and found zero new candidates. Direct Tax Information Portal retrieval timed out in web research.

### eGazette / GST Council

Actions #665 completed strict-TLS live eGazette discovery, resolved the official session URL and found no new eligible PDFs. The 03-Nov indexed entries reviewed were outside tax scope. Weekly Gazette 277581 remains an issue-level scope-review candidate; constituent instruments and a direct official PDF URL remain unresolved.

The official eGazette PDF for issue 277456 returned HTTP 502 in web retrieval. It remains pending; secondary full-text summaries were not promoted to official instrument identity or legal dates.

The GST Council's latest visible press release remains the 57th-meeting recommendations dated 08-Oct. These are nonbinding recommendations until implemented through operative notifications, rules, orders or amendments.

### Courts and tribunals

The Supreme Court of India homepage currently displays “No records found” in the Judgments and Orders panels. Its 04-Nov oral-mentioning and listing notices are procedural material, not judgments. No new substantive tax judgment was verified.

Chetan Sabharwal v. ACIT remains queued because the official viewer has not exposed a direct judgment PDF. CESTAT case-law search remains CAPTCHA-gated; no bypass was attempted. GSTAT official listing pages failed strict TLS in the latest collector crawl. No new ITAT/High Court/CESTAT/GSTAT substantive order was verified.

Official Supreme Court: https://www.sci.gov.in/

## 3. Collector and Actions evidence

### Current local manifest summary

The live manifest was refreshed at `2026-11-03T19:10:35Z`. Its current-run summary reports:

| Metric | Result |
|---|---:|
| Queue entries | 328 |
| Download attempts | 0 |
| Download failures | 0 |
| New PDFs | 0 |
| Bytes downloaded | 0 |
| Bytes archived | 0 |
| Permission skips | 258 |
| Per-item cooldown skips | 9 |

This is the repository's local collector summary, not a GitHub Actions run.

The corresponding official portal discovery summary at `19:10:22Z` checked 40 pages, queued zero new candidates and recorded seven index failures:
- Four GSTAT strict-TLS `SSLV3_ALERT_HANDSHAKE_FAILURE` errors.
- Three DGTR catalogue-node timeouts.
- One Income Tax headless source page was skipped under a manual cooldown through `2026-11-03T20:15:24Z` because the previous sweep recorded 11 HTTP 403 responses.

### Latest inspected GitHub Actions run

[Actions #665](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41685683197) completed successfully, but it was a manual `workflow_dispatch`, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The 34,807,855 bytes are existing materialized LFS payloads reverified, not new uploads. The eGazette discovery step succeeded with no new eligible PDFs. The latest observed scheduled Actions run remains #660 (11:00:48Z–11:04:38Z on 03-Nov).

## 4. Live archive and protected records

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue candidates | 328 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 112 |
| Duplicate queue IDs | 0 |
| Queue serialized UTF-8 bytes | 1,139,859 |

Manifest-declared bytes are not a fresh rehash of all LFS payloads.

**Protected documents rechecked:**

| Document | Bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

Both manifest records and LFS pointer OIDs/sizes match. Actions #665 reverified their actual payloads and first-page identities. Neither was requeued.

## 5. Retry metadata correction

The ingester source code enforces a 24-hour per-item retry interval using `last_attempt_at_utc` and `RETRY_COOLDOWN_HOURS = 24`. The queue's advisory `next_eligible_retry_at_utc` values were stale for nine candidates and predated their most recent attempts.

The queue was corrected to `last_attempt_at_utc + 24 hours` for all nine:
- Eight eGazette candidates: next eligible 04-Nov 05:26:02Z–05:26:21Z.
- India–Mauritius protocol candidate: next eligible 02-Nov 23:30:04Z (already elapsed).
- Notification 139/2026 already had the correct next eligible time, 04-Nov 09:23:34Z, and was not changed.

The queue's canonical UTF-8 byte-count invariant was recomputed using the same pretty-JSON/trailing-newline convention as `scripts/queue_io.py`. Final `queue_count=328` and `queue_character_count=1,139,859`.

Queue metadata correction commit: `b66110b25b2c1939bf1472ca134d6d347aaaaa48`.

## 6. Historical backfill and integrity

No new historical candidate or PDF was added. Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Rules 1962/2026 with amending notifications, forms and corrigenda.
3. Year-wise Finance Acts, Bills and explanatory memoranda, especially original 2010–2014 texts.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC notifications, circulars, orders and corrigenda.
5. DTAA/TIEA/MoU texts and protocols with effective dates and verified reuse terms.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

The last recorded full tree snapshot (18:06:25Z) had 4,085 entries, was untruncated and contained all 2,693 manifest PDF paths. A new recursive tree read was not available through the connected GitHub actions in this run; no alternate route was used.

The last recorded full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Full LFS payload reconciliation and subject/year catalogue reconciliation remain incomplete. No coverage family is declared complete.

## 7. Repository updates

- Corrected nine queue retry-eligibility timestamps and recomputed the queue byte-count invariant.
- Updated `research/source-registry.json` with this live-first run, current blob SHAs, source blockers, local manifest summary, Actions evidence, protected notifications and retry correction.
- Updated `research/LATEST.md`, `research/COVERAGE.md` and `research/backfill-plan.md` with this checkpoint.
- Added this report.
- `research/download-manifest.json`, workflow YAML, PDF binaries and LFS objects were not changed.

Queue metadata correction commit: `b66110b25b2c1939bf1472ca134d6d347aaaaa48`.  
Source-registry checkpoint commit: `7e023302d80fc0db61b751618e1c0289d7c92474`.

The repository workflow YAML declares cron `21 * * * *` UTC (hourly at minute 21). Its enabled-state API flag remains unverified. The separate hourly automation is directly confirmed enabled with no end date.

## 8. Final status

No new official PDF was archived and no new LFS bytes were added. The live manifest remains at 2,704 records and 1,814,974,366 declared bytes; the queue remains 328 unique candidates. The substantive change this run was correcting nine stale retry timestamps and recording the current official-source/collector state. Historical coverage remains incomplete.
