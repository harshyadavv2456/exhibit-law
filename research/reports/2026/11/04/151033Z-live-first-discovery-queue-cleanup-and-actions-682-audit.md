# Live-first discovery, queue cleanup and Actions #682 audit

**Checkpoint:** 4 November 2026, 20:42 IST  
**Discovery window:** 4 November 2026 14:08:26Z–15:10:33Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main SHA at report creation:** `beba36689005c4ff746df1736cc474667963694b`

## Executive result

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- Download attempts in Actions #682: **0**.
- Download failures in Actions #682: **0**.
- Existing priority LFS PDFs reverified: **30**, totalling **34,807,855 existing payload bytes** (not new uploads).
- Queue after scope cleanup: **371 records / 371 unique IDs / 0 duplicates / 0 missing IDs**.
- Live manifest: **2,704 records / 2,703 downloaded / 1 pending / 1,814,974,366 declared bytes**.

The useful work this interval was fresh official-source discovery, correcting queue scope/integrity, verifying the protected notifications as actual LFS media, and updating the source/coverage/backfill checkpoints. No PDF media or manifest record was changed.

## 1. Official-source discovery

### Income Tax Department / CBDT

The official [Income Tax e-Filing Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) still shows 3 November 2026 as the latest dated entry. It identifies Notification No. 139/2026, G.S.R. 961(E), dated 30 October 2026, concerning the Income-tax (Eighth Amendment) Rules, 2026. The candidate remains in the queue and is not archived.

The headless API on `www.incometaxindia.gov.in` was not queried by Actions #682 because the existing manual source cooldown remained active following 11 HTTP 403 responses. The recorded cooldown ends at 2026-11-04T20:29:16Z. Do not bypass it or disable TLS verification.

### CBIC

The official [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search result still shows 28 October 2026 as the latest dated batch, including Notification 09/2026-Central Tax (Rate) and Notification 10/2026-Central Tax (Rate), with corresponding IGST/UTGST rate notifications. These leads are already represented in the queue. No later official CBIC instrument was verified in this discovery window.

### eGazette

Official eGazette search results expose:
- Weekly issues CG-DL-W-04112026-277634 and CG-DL-W-04112026-277635, published 4 November 2026.
- Extraordinary Gazette entries CG-DL-E-04112026-277646 through 277649, whose visible subjects are Ministry of Road Transport and Highways land-acquisition notifications.

The weekly issues remain unclassified scope-review containers. Their catalogue size labels are not actual PDF byte counts; no direct official PDF URL, constituent first-page identity or reproduction permission was established in this run.

Official source: [eGazette of India](https://egazette.gov.in/).

### Secondary-index lead — not verified or queued

A secondary Gazette index surfaced a possible CBDT corrigendum:
- Reported instrument: Notification No. 140/2026, S.O. 6011(E).
- Reported date: 4 November 2026.
- Reported subject: correction to the English text of Notification No. 24/2019 concerning Andhra Pradesh Electricity Regulatory Commission, Hyderabad, under section 10(46) of the Income-tax Act, 1961.
- Conflicting secondary-index Gazette IDs: `CG-DL-E-04112026-277657` and `CG-BR-E-04112026-277638`.

The current official eGazette search results did not confirm a matching Finance/CBDT listing or direct official PDF URL. No official final URL or PDF binary was resolved. This is recorded only as a secondary-source lead in the queue's latest sweep metadata; it was **not** added as a verified candidate and is not counted as an official release.

### DGTR / customs trade remedies

The official [DGTR homepage](https://www.dgtr.gov.in/en) lists 4 November procedural/final-finding materials already represented in the queue. These include the Soda Ash safeguard final finding and PUC/PCN/deadline materials concerning Caprolactam, Pentaerythritol, 6-APA, Penicillin G, Montelukast and Copper Tubes/Pipes.

These are trade-remedy investigation or procedural documents. A DGTR finding/recommendation is not itself the Central Government's operative customs-duty imposition notification. No new operative duty notification was verified. Reproduction permission remains pending for the relevant queued DGTR candidates.

### GST Council / GSTAT

The official [GST Council press-release page](https://www.gstcouncil.gov.in/press-release) still shows the 57th-meeting recommendations dated 8 October 2026 as the latest visible press release. Recommendations remain nonbinding until implemented through an applicable competent instrument.

The GSTAT BharatKosh payments circular remains unresolved: the Latest Updates index/detail and homepage tile show 4 November versus 3 November, and the attachment/instrument identity is not resolved.

### Courts and tribunals

- The [Supreme Court of India](https://www.sci.gov.in/) shows 4 November procedural updates; the current Judgments and Orders panels report no records.
- The [ITAT](https://itat.gov.in/) lists 4 November cause/revised-cause lists and a 3/4 November pronouncement schedule. These are not individual judgment bodies.
- The [CESTAT](https://cestat.gov.in/) portal is visible, but the case-law search remains CAPTCHA-gated. No bypass was attempted.

No new substantive tax judgment/order was verified.

## 2. Actions #682 — live workflow evidence

[GitHub Actions #682](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41849986839) was a **manual `workflow_dispatch`**, not a scheduled execution. It completed successfully.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 303 |
| Per-item retry cooldown skips | 9 |
| Source cooldown skips | 0 |
| Priority LFS PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |

The 34,807,855 bytes are already archived LFS payloads that were re-pulled and reverified; they are not new uploads.

The workflow's priority-LFS verifier checked PDF media, payload byte counts, SHA-256 and first-page identity. It reported 30 verified priority PDFs, zero media/first-page failures, two constituent-document mappings still pending and one explicit recheck still pending.

Runner-side discovery checked 40 pages and recorded eight index failures:
- Four strict-TLS handshake failures on `gstat.gov.in`: `/announcements`, `/Whats-new`, `/explore-service`, `/orders`.
- Four timeouts on DGTR catalogue nodes `810?blink=9322`, `1832?blink=9316`, `1834?blink=9326`, `908?blink=9320`.

The Income Tax headless API was skipped under its active manual cooldown. TLS verification remained enabled.

## 3. Protected notifications — independently verified

Both protected records were fetched from the live manifest and their actual 131-byte LFS pointer files. Actions #682 also re-pulled and verified the underlying payloads.

| Document | Manifest status | Payload bytes | SHA-256 | LFS pointer |
|---|---|---:|---|---|
| CBDT Notification 121/2026 | downloaded | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | Exact OID/size match |
| DGIT(Systems) Notification 3/2026 | downloaded | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | Exact OID/size match |

Neither was requeued. No change to their manifest records or LFS objects was made.

## 4. Queue integrity and scope correction

The live queue before cleanup contained 373 records and 373 distinct non-empty IDs, but its stored `unique_candidate_count` field was stale at 372.

Two clearly non-tax recruitment records were removed:
1. DGTR result of interviews for Independent Consultants / Young Professional / Associate in the Legal discipline.
2. GST Council Consultant Grade-1 vacancy circular and engagement procedure.

Both are recorded in `scope_exclusion_audit` with their official source/listing evidence. No tax-law candidate was removed.

Post-cleanup queue:
- Records: **371**.
- Unique non-empty IDs: **371**.
- Duplicate IDs: **0**.
- Missing IDs: **0**.
- Candidates with PDF URLs: **250**.
- Candidates without PDF URLs: **121**.
- UTF-8 size: **1,347,327 bytes**.
- Queue blob SHA: `c5d44fcfadad40a80f8e5c1aaac19da0c586b17a`.

## 5. Live manifest and LFS state

The manifest blob remains `c0e37307915f419fdee813e9fc9d04e3147dd23d`; it was not changed because no new media was archived.

- Manifest records: 2,704.
- Downloaded records: 2,703.
- Pending records: 1.
- PDF records: 2,693.
- Downloaded PDF records: 2,692.
- Manifest-declared bytes: 1,814,974,366.
- Downloaded-record declared bytes: 1,814,152,498.

The recursive Git tree contains 4,115 entries and is untruncated, with 2,713 PDF-named paths. The path-to-manifest/LFS crosswalk remains incomplete.

Last full LFS audit remains:
- 2,490 tracked objects.
- 80 payload hashes checked.
- 278 archived-but-unindexed records.
- Full payload-hash reconciliation: incomplete.

Manifest-declared bytes, LFS pointer sizes and independently re-read payload bytes are distinct measures. The 34,807,855 bytes reverified in #682 are existing payloads, not new additions.

## 6. Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 version and amendment history.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2010–2014.
4. Original CGST, IGST, UTGST and GST Compensation Acts, separately from consolidated versions, plus all post-2017 amendments.
5. CBIC GST/customs/central-excise rules, notifications, circulars, orders and instructions.
6. Primary Gazette DTAA/TIEA/protocol instruments, with signature, entry-into-force and domestic effective dates distinct.
7. Annual forms, schemas, validation rules and filing instructions.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year catalogue family is declared complete.

## 7. Repository changes made

Successfully published through normal authenticated GitHub file operations:
- `research/download-queue.json`: excluded the two non-tax recruitment records, corrected queue counts and added the latest sweep observation.
- `research/source-registry.json`: recorded live manifest/queue state, Actions #682 evidence, source blockers, protected notification checks and schedule observations.
- `research/LATEST.md`: updated the live-first checkpoint.
- `research/COVERAGE.md`: updated source and coverage status.
- `research/backfill-plan.md`: refreshed historical priorities and blockers.
- This report.

Unchanged:
- `research/download-manifest.json`.
- All PDF binaries and LFS objects.
- `.github/workflows/ingest-official-pdfs.yml`.

Key commits before this report:
- Queue cleanup: `416d2e5967f9717ea09ac703d86b31c11327ef85`.
- Source registry: `8182fefef12290189e4ccdbe5d31e8c5094cc8bb`.
- LATEST: `768bcf36f893e25b692a4e7e55509a205245f19d`.
- COVERAGE: `1b0ebe7141c4b452329a225113c8c4bd002e0f35`.
- Backfill plan: `beba36689005c4ff746df1736cc474667963694b`.

## 8. Scheduling health

The separate NeuroTrom hourly automation was checked directly and is enabled, with no end date. It was not paused, cancelled or disabled.

The repository workflow YAML still declares cron `21 * * * *` UTC. The latest observed scheduled Actions run is #675 (created 2026-11-04T06:36:34Z). #682 is manual. No later scheduled run appeared in the latest 15-run list; the next expected cron slot at the time of this checkpoint was 2026-11-04T15:21:00Z. The workflow's enabled-state API flag remains unverified. Do not claim uninterrupted GitHub Actions scheduling.

**Final media delta: 0 new verified PDFs and 0 new LFS bytes.** Historical coverage and full LFS reconciliation remain incomplete.


## Addendum — official DGTR SETU listing cross-check

**Checked:** 4 November 2026, approximately 20:47 IST.  
**Official listing:** [SETU Notifications](https://www.setu.dgtr.gov.in/Notifications) and [SETU homepage](https://setu.dgtr.gov.in/).

The official Notifications table provides publication dates and case IDs for three current trade-remedy procedural records already present in the queue:

| Case ID | Official type/title | Published | Existing queue candidate |
|---|---|---:|---|
| CVD/SSR/001/2026 | Extension for filing questionnaire responses — Plain Copper Tubes and Pipes | 04-Nov-2026 | `dgtr-extension-copper-tubes-plain-dd8c8879` |
| AD/OI/062/2026 | PUC/PCN Methodology — Pentaerythritol | 04-Nov-2026 | `dgtr-pentaerythritol-puc-pcn-notice-9aec8bec` |
| AD/OI/067/2026 | Scope of PUC/PCN methodology — Copolymer Polyol | 02-Nov-2026 | `dgtr-puc-pcn-notification-5-b7b05ae8` |

No new queue IDs were added. The five relevant existing DGTR candidates were enriched with official SETU listing provenance, case IDs and date notes. The queue remains 371 records / 371 unique IDs; after metadata enrichment its UTF-8 size is **1,352,473 bytes**. The new queue blob SHA is `ad38e31e76d5e68971eef5098e7593cb8fbc27a7`.

The SETU homepage marks `QR/OI/001/2026` “Final Findings” and `AD/OI/052/2026` Caprolactam PUC/PCN methodology as “New”. The Notifications table does not show a matching publication date for the Soda Ash final finding; for Caprolactam it lists a related extension dated 14-Oct-2026, while the DGTR homepage candidate is dated 04-Nov-2026. The exact mapping between the Caprolactam PDF and the dated table row remains unresolved. Neither “New” badge was treated as a publication date.

These records are trade-remedy procedural documents/findings relevant to customs research. A DGTR finding or PUC/PCN communication is not itself an operative Central Government customs-duty imposition notification. The candidates remain under the DGTR reproduction-permission hold; no PDF bytes were downloaded, verified or uploaded to LFS.

**Media delta remains unchanged:** 0 new verified PDFs and 0 new LFS bytes.


## Addendum — Notification 139 retry metadata and manifest distinction

The live queue's Notification 139/2026 record (`incometax-notification-no-139-2026-4b14f8d1`) remains **queued, not archived**. Its separate-sandbox binary verification record reports a 320,031-byte official PDF with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, but the binary is not persisted in the repository/LFS and no manifest archive record or LFS pointer exists. The current queue still has the exact official e-Filing PDF URL and first-page identity evidence.

The authoritative cooldown fields are:
- `last_attempt_at_utc`: 2026-11-04T10:33:31Z.
- `next_eligible_retry_at_utc`: **2026-11-05T10:33:31Z (16:03:31 IST)**.

A stale prose note incorrectly mentioned 2026-11-04T09:23:34Z. That note was corrected without changing either timestamp, resetting the cooldown or attempting a download. Actions #682 and this orchestration made zero download attempts for Notification 139.

The manifest's single pending record is **not** Notification 139; it is `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate`, status `pending_identity_verification`. Notification 139 is an additional queue-only candidate awaiting LFS ingestion and manifest registration. The manifest remains 2,704 records / 2,703 downloaded / 1 pending.

The queue now has 371 records / 371 unique IDs and is 1,352,513 UTF-8 bytes; queue blob SHA `1d809857a8230a3aa8171b3ef3009c5afc3ca80d`.
