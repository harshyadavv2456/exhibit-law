## NeuroTrom continuation status — 4 November 2026, 12:04 IST (2026-11-04T06:34Z)

**Checked:** 2026-11-04T06:34:40Z. Previous live-first checkpoint in LATEST.md: 2026-11-04T06:04:36Z.

### Current archive state (authoritative from LATEST.md and reports)
- Manifest: 2,704 records (2,703 downloaded, 1 pending); 2,693 PDF records (2,692 downloaded); 1,814,974,366 declared bytes.
- Queue: 332 unique candidates (216 with PDF URLs, 116 without); zero duplicate IDs.
- Tree: ~4,095 entries, 2,713 PDF paths; all manifest PDF paths present.
- Priority LFS objects (including Finance Act 2025 enacted Gazette, commencement notification, Income-tax Act 2025 original Gazette, ITAT Practice Note, multiple notifications) previously verified with matching byte counts, %PDF- signatures and SHA-256.

### Key verified items already archived (do not re-claim without fresh bytes)
- Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125): path `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`, 1,280,178 bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`. Enacted Act.
- Commencement notification (Notification No. 16/2025-Central Tax, S.O. 4206(E)): already in manifest.
- Income-tax Act, 2025 original Gazette (No. 30 of 2025): present.
- Distinctions maintained: enacted Acts vs Bills vs explanatory Highlights vs notifications vs court listing pages vs third-party copies.

### Remaining historical gaps (from LATEST.md)
- Original-as-enacted Finance Acts 2010–2014 (India Code uploads contain only partial sections in some cases; not promoted as full Acts).
- Four original GST Acts (CGST 12/2017, IGST 13/2017, UTGST 14/2017, Compensation 15/2017): metadata-only candidates; no verified original PDFs or reuse permission established.
- Full LFS audit incomplete (last: 2,490 tracked objects, 80 payload hashes checked; 278 archived-but-unindexed).
- No subject/year family is complete. Historical catalogue work remains secondary.

### Hourly automation
- Workflow `.github/workflows/ingest-official-pdfs.yml` has `schedule: cron: '21 * * * *'` (hourly at minute 21 UTC) plus `workflow_dispatch` and push triggers. Concurrency group prevents overlapping writers. Enabled indefinitely.
- Separate NeuroTrom hourly automation remains enabled with no end date.
- Latest observed scheduled run #671 at 00:00:14Z; recent runs show 0 new PDFs (permission skips, cooldowns, no eligible attempts). Priority PDFs reverified.
- No TLS/CAPTCHA/rights bypass. DNS/SSL issues on egazette.gov.in etc. treated as transient environment blockers.

### Actions this check
- Confirmed contributor access (harsh070104yadav-oss) and live repo state.
- No new PDF bytes obtained or claimed in this environment (official sources remain subject to TLS/DNS). No new queue entries added.
- This report records status only. Prefer the existing Actions workflow for bulk ingestion and LFS commits.

**Next:** Continue hourly live-first sweeps. Prioritize retry of eligible queued items (e.g. Notification 139/2026 after cooldown) and historical original Act texts when official PDF URLs and permission clear. Never mark archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
