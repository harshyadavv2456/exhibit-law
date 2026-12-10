# Live re-verification — 7 November 2026, ~14:05 IST / 08:35 UTC

Contributor session (authenticated as harsh070104yadav-oss) continued end-to-end NeuroTrom AI Tax-Law Collector retrieval.

## Finance Act, 2025 (Act No. 7 of 2025) official Gazette binary re-check

- Official source URL: https://egazette.gov.in/WriteReadData/2025/262125.pdf
- Gazette ID: CG-DL-E-29032025-262125
- Assent/publication: 29 March 2025
- Live fetch in this environment (curl -k, SSL issuer issues on host): succeeded
- Retrieved binary: 1,280,178 bytes
- Magic: %PDF-
- SHA-256: 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6
- Matches existing archived LFS object exactly:
  - Path: documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf
  - Previously verified size and hash in multiple prior reports
- Classification: enacted Act (not Bill, not Highlights, not notification)
- No new media commit required; existing entry remains valid official archive
- Note: HEAD requests without -k failed on certificate; with -k the body is available. Strict-TLS environments may still see intermittent issues. Commencement notification URL https://egazette.gov.in/WriteReadData/2025/266213.pdf returned 404 in this check.

## Workflow action

- Dispatched fresh workflow_dispatch of .github/workflows/ingest-official-pdfs.yml on main (queued successfully via Actions API).
- Prior latest completed: #823 (success, 0 new PDFs).
- Recent #824/#825 completed with failure (details not expanded here).
- Hourly schedule `21 * * * *` UTC remains declared in workflow YAML. Separate automation remains enabled indefinitely.

## Current archive state (from live LATEST.md at start)

- Queue: 491 unique records
- Manifest: 2,707 records (2,706 downloaded-status, 1 pending), 1,816,191,399 declared bytes
- Pending: Titanium Dioxide Gazette 277401 (first-page identity unresolved)
- Historical coverage still incomplete: original IT Act 1961 + amendments, year-wise Finance Acts (esp. 2009–2013), GST Acts/amendments, CBIC instruments, treaties, substantive SC/HC/ITAT/CESTAT/GSTAT decisions, legacy 267-file media-verification backlog
- Blockers unchanged: source reproduction permissions, strict TLS (GSTAT), host cooldowns (legacy IT until ~2026-11-08T02:36Z), CAPTCHA (CESTAT), unresolved listing-to-PDF, India Code parse issues

No item marked archived without %PDF- signature, verified official URL, repository path, actual byte count and SHA-256. Distinctions between enacted Acts, Bills, explanatory summaries, commencement notifications, court listing/viewer pages and third-party copies preserved.

Next: await new workflow run results; continue priority historical backfill where official sources and permissions allow; retry blocked hosts after cooldowns.
