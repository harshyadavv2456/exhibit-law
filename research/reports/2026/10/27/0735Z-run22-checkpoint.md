# Status checkpoint — 2026-10-27T07:35Z (27 October 2026, ~13:05 IST)

## Run 22 — contributor live probe, Mepco re-download verification, Actions dispatch

**Authenticated as:** harsh070104yadav-oss (write access confirmed).

**Live archive state (from LATEST.md + tree):**
- Manifest ~2,683 records; 2,672 PDF records; 2,671 downloaded; 1 pending.
- Declared PDF-path bytes ~1,798,647,267 (~1.80 GB); downloaded PDF-path bytes ~1,797,825,399.
- Queue: 163 candidates.
- Hourly cron remains `21 * * * *` UTC in `.github/workflows/ingest-official-pdfs.yml`.

**Priority items re-verified this session (actual PDF bytes, %PDF- signature, size, SHA-256, first-page identity where extracted):**
- **M/S Mepco Industries Ltd v CIT (SC C.A. 8694/2012, Diary No. 35422/2012, uploaded 2026-10-07):** Direct download from official API candidate `https://api.sci.gov.in/supremecourt/2012/35422/35422_2012_12_1501_75049_Judgement_07-Oct-2026.pdf` succeeded. 291,369 bytes, starts with `%PDF-`, SHA-256 `2249d4a0fa71f9b87a34aeec8a2cba17e81d6a861f94263965a7925c19b8ee43`. First-page text confirms title, parties, and Civil Appeal No. 8694 of 2012. Matches existing LFS path `documents/official/case-law/2026/mepco-industries-ltd-v-cit-2026-10-07-2249d4a0fa71.pdf`.
- **Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125):** Previously archived and reported as verified at `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` (1,280,178 bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`). Direct probe of source URL from this environment returned no headers (consistent with prior transient DNS/TLS issues for egazette.gov.in); status carried forward from prior verified runs. Distinguished from Highlights (explanatory) and Finance Bill.
- Commencement Notification No. 16/2025-Central Tax and official Highlights remain archived as previously verified.

**Actions:** New workflow_dispatch of `ingest-official-pdfs.yml` on main was queued (status 204). Recent scheduled/manual runs (e.g. #434, #435) continue to fail before runner assignment (`runner_id=0`, no steps, logs 404). This is an external runner startup issue, not a workflow definition problem. Hourly schedule left enabled.

**Coverage:** Incomplete. Highest-value remaining historical gaps include full Income-tax Act 1961 consolidated as amended by FA 2025, additional Finance Acts/Bills by year, Income-tax Rules, broader GST/CBIC instruments, treaties, and additional substantive SC/HC/ITAT decisions. New-release discovery continues first.

**Next:** Monitor the newly dispatched run; continue hourly automation indefinitely unless explicitly stopped. No synthetic PDFs; only verified official bytes with path/size/SHA-256/source URL.

See [LATEST.md](../../LATEST.md), [COVERAGE.md](../../COVERAGE.md), [backfill-plan.md](../../backfill-plan.md).
