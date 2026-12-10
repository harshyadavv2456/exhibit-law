# 1034Z live status refresh and manual workflow dispatch — 7 November 2026, 16:04 IST / 10:34 UTC

**Authenticated actor:** harsh070104yadav-oss (contributor).
**Action taken:** Queued fresh `workflow_dispatch` of `.github/workflows/ingest-official-pdfs.yml` on `main`. Response: 204 No Content — Workflow run has been queued.
**Latest completed runs observed:** #829 (failure, runner_id=0, no steps), #828 (schedule, failure, runner allocation), #825/#824 (reached collector, 4 attempts/4 failures, 0 new PDFs).

## Current verified live counts (from last successful manifest/queue persistence ~08:44Z)

| Metric | Value |
|---|---:|
| Queue records / unique IDs | 499 / 499 |
| Direct PDF URLs / candidate-only | 311 / 10 |
| Manifest records | 2,707 |
| Downloaded-status / pending | 2,706 / 1 |
| Manifest-declared bytes | 1,816,191,399 |
| Pending item | Titanium Dioxide Gazette 277401 (first-page identity unresolved) |

Finance Act 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125) remains verified archived: 1,280,178 bytes, SHA-256 `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, path `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf`. No TLS bypass used in verification.

## Blockers and historical gaps

Recent Actions runs failed at runner allocation (runner_id=0, no job logs) or at final reporting after limited attempts. Legacy Income Tax host under cooldown until 2026-11-08T02:36:15Z. GSTAT TLS chain failures, DGTR node timeouts, CESTAT CAPTCHA remain.

Historical coverage incomplete: original Income-tax Act 1961 + amendments, Income-tax Act 2025 + Rules, year-wise Finance Acts (esp. 2009–2013), GST Acts/amendments, CBIC instruments, treaties, annual forms/schemas, substantive SC/HC/ITAT/CESTAT/GSTAT decisions. Legacy audit: 267 PDFs without modern media_verification (187 hash matches, 80 requiring review).

Hourly cron `21 * * * *` UTC remains active. Separate automation remains enabled indefinitely. No new verified PDFs or LFS bytes claimed in this checkpoint. No item marked archived without %PDF-, final URL, path, bytes and SHA-256.

Next scheduled run expected around 21 minutes past the hour UTC. Manual dispatch queued for immediate attempt.
