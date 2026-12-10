# Official-release sweep — 3 November 2026, 01:35 IST

**Check window:** 2026-11-02 19:04:07 UTC to 2026-11-02 20:05:29 UTC  
**Main at start:** `b9971babc3e64d96ad2a8eb90a947d03339f06b1`  
**Previous checkpoint:** 2026-11-02 19:04:07 UTC

## Executive result

- Newly published, primary-verified in-scope tax-law instruments: **0**.
- New official candidates queued: **0**.
- New historical candidates: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS bytes: **0**.
- Queue: **323 documents / 323 unique IDs / 0 duplicates**.
- Manifest: **2,703 records**, **2,702 downloaded**, **1 pending**; **2,692 PDF records**, **2,691 downloaded PDFs**.
- Manifest-declared bytes: **1,814,315,486**; downloaded PDF-path bytes: **1,808,227,818**.
- No queue or manifest change was warranted. The latest manifest timestamp was refreshed by the separate Autopilot commit, not by a new archive download.

## 1. Official publication discovery

### Income Tax / CBDT

The current Income Tax Department landing page exposes the Income-tax Act 2025, Income-tax Rules 2026, forms, circulars/notifications and FAQs, but no newly dated 3 November instrument surfaced. The 27 October e-Filing news lead for Notification 137/2026 (G.S.R. 901(E), Income-tax (Seventh Amendment) Rules, 2026) is already manifested and was not requeued. The current landing page is an index, not evidence of a new instrument. Sources: https://www.incometax.gov.in/iec/foportal/latest-news and https://www.incometaxindia.gov.in/.

### CBIC / GST

The CBIC Tax Information Portal's latest visible dated entry remains 28 October 2026: Notification 10/2026-Central Tax (Rate), describing a special procedure under section 148 for toll-operate-transfer supplies. This is already represented in the queue. Direct portal retrieval timed out during this research pass; no new binary or effective date was asserted. Source: https://taxinformation.cbic.gov.in/.

### eGazette

The search-visible Recent Uploads listing includes:
- Gazette 277575, 2 November 2026 — Rural Development Grievance Redressal Rules 2026; out of scope.
- Gazette 277451, published 27 October 2026 — Ministry of Finance / Department of Revenue / GST Policy Wing, CGST Rules and e-invoice material; already represented in the queue.

No new tax instrument was established. The direct catalogue open returned a disabled-fetch error; the previously recorded eGazette per-item cooldown was respected. Source: https://egazette.gov.in/.

### GST Council

No newer dated Council publication was verified than the 57th-meeting recommendations/FAQ already represented in the archive and queue. Recommendations remain nonbinding unless implemented by operative notifications, rules or other legal instruments.

### DGTR

The official DGTR homepage was accessible and displayed existing investigation topics, including Copolymer Polyol, Amoxycillin Trihydrate and Glycine. The dated What's New entries visible in this pass were 30 September; upcoming 5–6 November oral-hearing entries are procedural scheduling material, not new duty-imposing instruments. Existing DGTR reproduction-permission holds remain in place. Source: https://dgtr.gov.in/en.

### Courts and tribunals

**Delhi High Court — 3 November pronouncement schedule:** the official 14-page PDF was opened and text-reviewed. It contains no matches for income tax, GST, customs, tax or assessment. It is a schedule, not judgment text.  
PDF: https://delhihighcourt.nic.in/files/2026-11/announcements/combined_pro_03.11.2026.pdf

**Delhi High Court — targeted matters:** the official 35-page list contains *Commissioner of Income Tax (Central) v. M/s Technofab Engineering Ltd.*, W.P.(C) 5734/2004, shown for 1 December 2026. This is a future case-listing lead only, not a judgment or order. It was deliberately **not** added to the substantive case-law archive or download queue.  
PDF: https://delhihighcourt.nic.in/files/2026-11/cause-list/combined_targetted_03.11.2026.pdf

**Supreme Court:** the 3 November cause-list index is accessible, but its linked daily-list PDF endpoint timed out. A cause list is not a judgment; no new substantive tax order was verified. Source: https://www.sci.gov.in/cause-list/

**ITAT:** no new substantive judgment PDF was verified. Search-visible material included procedural/bench or cause-list content, which was not promoted into the judgment corpus.

**CESTAT:** no new case-specific order was verified; the official final-order search remains CAPTCHA-gated. No CAPTCHA bypass was attempted.

**GSTAT:** no new judgment PDF surfaced. Direct web retrieval timed out; the previously recorded strict-TLS issuer-chain failures remain unresolved.

### Treaties / India Code

The MEA Indian Treaties Database search result describes a searchable treaty catalogue and states its page was last updated 10 March 2025. No newly dated DTAA/TIEA/protocol publication surfaced. The India–USA Indian-notified treaty candidate remains an HTML-only historical lead with reproduction terms and date conflict unresolved.  
Source: https://www.mea.gov.in/treaty.htm

No new India Code tax Act or amendment publication was identified in this window.

## 2. Live repository state

Current file/blob reads from `main`:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `3e2e84fbd38e5b7f3e211cc0b547cc9bc4d66560` |
| `research/download-manifest.json` | `6469a91fce325a3b542db9ae424ed3e2cc0240c1` |
| `research/source-registry.json` | `42ac30df2df95f8049ff0dd770b73a9ca408ed5e` |
| `research/LATEST.md` | `c000b04c7c554d197c11f340127e32fc52fa0ac0` |
| `research/COVERAGE.md` | `81f877824096c2bc1c586e3a912ee929dee9a495` |
| `research/backfill-plan.md` | `1c717fa7f9ce8f53f5079f2144d10470db4eab12` |
| `.github/workflows/ingest-official-pdfs.yml` | `c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a` |

Queue last updated: 19:04:07 UTC; 323 unique candidates.  
Manifest last updated: 19:15:27 UTC; 2,703 records and 1,814,315,486 declared bytes.

The separate Autopilot commit `b9971babc3e64d96ad2a8eb90a947d03339f06b1` changed the manifest's `updated_at_utc` and `last_run_summary.time_utc` to 19:15:27 UTC. Its diff did not add document records or PDF media. The summary reports 0 attempts, 0 new files, 0 bytes, 0 failures, 253 permission skips and 9 per-item cooldown skips.

The single pending manifest PDF remains Gazette 277401 (Titanium Dioxide), status `pending_identity_verification`, declared 821,868 bytes. Its path existing in the manifest is not treated as proof of verified archive media.

## 3. Protected LFS pointers

Current pointer files were fetched and compared with the live manifest:

| Document | Pointer SHA-256 OID | Pointer size | Match |
|---|---|---:|---|
| CBDT Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 | Yes |
| DGIT(Systems) Notification 3/2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 | Yes |
| Notification 137/2026 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` | 2,070,763 | Yes |

Pointer OIDs and sizes match manifest SHA-256/byte values. This pass did **not** download or rehash the underlying LFS payloads. Earlier Actions #641 evidence records full media verification; Actions #643's configured priority-LFS step also concluded successfully. The three documents were not requeued.

## 4. Actions and workflow

Inspected run: [Actions #643](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41492556109), `workflow_dispatch`, conclusion `success`.

Actual job summary:
- Download attempts: 0.
- Retrieval/validation failures: 0.
- New verified PDFs: 0.
- New LFS bytes: 0.
- Permission skips: 253.
- Source cooldown skips: 0 (manual cooldown hosts were recorded, but manual skips were 0).
- Per-item retry cooldown skips: 9, all eGazette.
- Priority LFS verification step: success.
- Remaining queue: 323.

This was a successful workflow execution but a **no-ingestion** run. The 253 permission skips reflect source-specific reproduction restrictions (including DGTR, ECCS, CBIC-GST, Income Tax, MEA and GST Council); direct-link permission is not treated as reproduction permission.

The live workflow YAML still contains `schedule: 21 * * * *` UTC and runs discovery before queue processing. Its push-path filter excludes research-only report/coverage updates. The latest scheduled Actions run directly recorded in the current source-registry snapshot is #638 at 11:17 UTC; the connected GitHub actions do not expose a run-list endpoint in this pass, so later scheduled events cannot be confirmed. The workflow enabled-state API flag remains unverified. Do not infer that the repository workflow is disabled.

## 5. Source access and blockers

**Opened successfully in web research:** Delhi High Court homepage and its two PDFs; DGTR homepage; Supreme Court cause-list page.

**Search-index results accessible but direct retrieval limited:** Income Tax Department, CBIC Tax Information Portal, eGazette, GST Council, MEA treaty database, ITAT and India Code.

**Direct retrieval failures/limitations:** CBIC Tax Information Portal timed out; GSTAT direct open timed out; Supreme Court daily-list PDF timed out; eGazette direct page returned a disabled-fetch error; CESTAT final-order search is CAPTCHA-gated.

No new runner-side source probes were executed by this orchestration. Actions #643 discovery steps passed, but its logs do not provide a fresh per-host connectivity matrix. Prior runner diagnostics still include GSTAT TLS issuer-chain failures and DGTR timeouts. No TLS verification was disabled and no CAPTCHA was bypassed.

Cooldowns recorded in the live manifest: eGazette per-item retries were skipped in #643; MEA HTTP 403 cooldown remained through 23:30:05 UTC; the old Income Tax India HTTP 403 cooldown expired at 19:42:39 UTC, but no retry was made in this pass.

## 6. Historical coverage

No historical PDF was added. The checked coverage/backfill files remain materially accurate:
- 278 archived-but-unindexed documents.
- 2,488 tracked LFS objects; 80 hash-checked in the last recorded audit.
- Full LFS hash audit incomplete.
- Subject/year catalogues not reconciled.

Highest-value remaining gaps: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA/protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders. No coverage family is declared complete.

## 7. Tree-read limitation and repository actions

The previous run's final recursive tree audit reported 4,061 entries, 2,712 PDF paths, zero missing manifest paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. This pass could read the current main commit and all key files/blobs but could not re-enumerate the private repository's recursive tree: the connected GitHub interface exposes file/blob reads but no recursive tree-read action, and the generic fetch route rejects this private repository. Therefore the previous tree audit is not represented as a fresh audit of current main.

No queue or manifest write was made. No PDF/LFS media was added. The separate hourly automation remains enabled with no end date.
