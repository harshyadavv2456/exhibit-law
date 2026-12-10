# NeuroTrom live-first tax-law collector — 14 November 2026, 21:12:04 UTC

## Discovery window and result

Previous successful source checkpoint: **2026-11-14 20:03:41 UTC**. This pass checked official listings through **21:12:04 UTC**.

- New in-scope official publications verified: **0**.
- New queue IDs: **0**.
- New dated guidance versions: **0**.
- New signed substantive tax-decision/order bodies: **0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- No queue or manifest document was promoted from a listing title or non-official text.

The live queue's 20:17:09 UTC portal-discovery summary records 50 pages checked, 0 new candidates queued and 1 existing metadata candidate enriched. The queue remains 934 unique IDs; the enrichment did not create a new document ID.

## Official-source checks

- **Income Tax Department e-Filing:** the current Latest News surface still shows Notification 141/2026 (instrument date 04-Nov-2026; listed 06-Nov; stated effective date 01-Apr-2026), Notification 139/2026 (30-Oct; listed 03-Nov), and the 27-Oct Seventh Amendment Rules proposal. No later statutory item was visible. The Seventh Amendment entry remains a proposal, not notified Rules. [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC Tax Information Portal:** the visible latest item remains Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026. The direct page open returned **502 Bad Gateway**; no new instrument or binary was verified. [Portal](https://taxinformation.cbic.gov.in/)
- **GST Council:** the Press Release page still lists only the 57th Meeting recommendations dated 08-Oct-2026. These recommendations are nonbinding until implemented through operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release)
- **eGazette:** direct open returned **502 Bad Gateway**. The prior GitHub Actions runner TLS certificate-verification failure remains unresolved. No TLS bypass, guessed Gazette-ID PDF URL or index-only classification was used. [Official Gazette](https://egazette.gov.in/)
- **Supreme Court of India:** the current visible judgments are dated through 06-Nov-2026; the latest visible order is dated 05-Nov-2026. No tax nexus was established in the displayed items. [Supreme Court](https://www.sci.gov.in/)
- **ITAT:** the official notice board search surface shows 13-Nov pronouncement/cause lists and administrative notices, not signed individual decision bodies. Direct notice-board opening timed out. Lists were not treated as judgments. [Notice board](https://itat.gov.in/judicial/notice_board)
- **CESTAT:** the official final-order detail/search surfaces are reachable in web research, but the all-orders search presents a CAPTCHA. No CAPTCHA bypass was attempted. The 13-Nov notice-status entries are weekly dispatch reports, not substantive tax decisions. [Final-order detail](https://cestat.gov.in/final-order-status) · [Notice status](https://cis.cestat.gov.in/noticestatus)
- **GSTAT:** official bench pages are visible and show November statistics, but no individual signed judgment/order body was surfaced in this pass. Prior runner-side strict-TLS handshake failures remain untested because no Actions runner was allocated. [GSTAT](https://www.gstat.gov.in/delhi)
- **MEA treaty database:** the official treaty index is accessible; its page reports last update 10-Mar-2025. No new treaty/protocol publication was identified in this window. [Treaty database](https://www.mea.gov.in/treaty.htm)
- **India Code:** no new tax-law item with a verified official binary was surfaced in this pass.

Web access to an official listing is not evidence that the same host is reachable from GitHub Actions. No runner-side host probes occurred.

## Live repository state at run start

- Main commit: `7e1510a3b5ced54b74b77e5d89c80fd33bd36a0c`
- Recursive tree SHA: `4d93c2a2933a8b01186f3789dc30edba03f2a232` (**4,384 entries; not truncated**)
- Live blob SHAs:
  - `research/download-queue.json`: `e288ace10df277aa7b52ead5f46635e1f335df29` (4,117,803 Git bytes)
  - `research/download-manifest.json`: `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2` (5,288,202 Git bytes)
  - `research/source-registry.json`: `a94f01cc950655295dd71e73362c739939d3be71`
  - `research/LATEST.md`: `ac6c9cb7b1310c8ebff700fc91a0df8817b4d061`
  - `research/COVERAGE.md`: `e01de356599dba45deb4f833696fd1b6b43a402d`
  - `research/backfill-plan.md`: `b177c3da62c7b4b8bf461e54a333f7373f1d71cf`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

### Queue

- **934 records / 934 unique IDs / 0 duplicate IDs**
- 360 direct PDF URLs
- 79 candidate PDF URLs (74 candidate-only)
- 500 records without a direct or candidate PDF URL

### Manifest

- **2,714 records / 2,712 unique document IDs**
- 2,713 downloaded-status records; 1 pending-identity record
- 2,703 PDF paths and 11 non-PDF schema records
- **1,819,848,171 manifest-declared bytes**
- Latest manifest summary timestamp: **20:17:38 UTC**; queued 934, attempted 0, remaining 934. Its unchanged fields report 0 new files, 0 bytes and 0 collector failures, with 816 permission skips and 9 item-retry-cooldown skips. This summary predates this pass and is not evidence of a current collector execution.

### PDF/LFS crosswalk

- 2,724 PDF paths in the tree
- 2,457 LFS pointer texts occupying 322,010 Git-tree bytes (pointer text, not payload)
- 2,436 manifest-matched LFS pointers declaring 1,556,439,188 payload bytes
- 267 ordinary-Git PDF binaries occupying 258,143,183 bytes
- 21 unmatched pointer paths: one duplicate Finance Act 2025 alias and 20 sample fixtures
- Only 33 manifest records have structured `media_verification.status=verified`, totalling 36,369,157 recorded bytes
- The manifest/pointer crosswalk is not a fresh LFS payload download or full SHA-256 rehash.

**Protected records:** Notification 121/2026 remains recorded as 421,278 bytes with SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. DGIT(Systems) Notification No. 3 of 2026 remains recorded as 929,515 bytes with SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Their existing manifest records and pointer texts still match the previously verified values. Neither was requeued or freshly rematerialized.

## Actions / execution

- Latest scheduled run: [#946](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43630890109), created 19:13:11 UTC.
- Attempt 1 failed before visible steps. A supported single-job retry was accepted; **attempt 2 also failed before visible steps**.
- Attempt 2 job ID: `132589928425`; step list: **0 steps**; job-log retrieval returned HTTP 404 `BlobNotFound`.
- No runner was allocated; the collector did not execute. Collector download attempts/failures for the failed workflow attempt: **0 / 0**. No current runner-side source reachability result exists.
- The workflow file still declares `schedule: 21 * * * *` UTC, `workflow_dispatch`, discovery-first ordering, strict TLS and non-cancelling concurrency. No later run #947 was visible by 21:12 UTC; the connector does not expose a reliable workflow enabled-state flag.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Act, 2025 and verified version/provenance history.
3. Year-wise Finance Acts, Finance Bills and memoranda, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Income-tax Rules, 1962 and 2026, amending notifications, corrigenda, annual forms, schemas and validation versions.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
7. Signed substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies, excluding cause lists, pronouncement lists and dispatch reports.
8. Revalidation of legacy archive records and full LFS payload rehash, including the 21 unmatched pointer paths.

Coverage remains incomplete by subject and year. No family is marked complete. No repository queue or manifest mutation was made in this pass; this report records the source checks and the Actions pre-step failure only.
