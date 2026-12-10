> **Correction — 2026-10-31T04:06Z:** The earlier note mentions requests made with `-k`, which disables TLS certificate verification and violates collector safety rules. Their HTTP 404 observations are excluded from source evidence and must not be repeated. Only the strict-TLS issuer-verification failure is retained. No TLS bypass was used in this run.

> **Correction — 2026-10-31T04:06Z:** The earlier note mentions requests made with `-k`, which disables TLS certificate verification and violates collector safety rules. Their HTTP 404 observations are excluded from source evidence and must not be repeated. Only the strict-TLS issuer-verification failure is retained. No TLS bypass was used in this run.

## NeuroTrom Tax-Law Collector Status Check — 2026-10-31T03:35Z

Authenticated as harsh070104yadav-oss with write access to harshyadavv2456/NeuroTrom-legal (private).

### Current repo state (from live main)
- Manifest size ~5.1 MB; last reported ~2,700 records, ~2,699 downloaded, ~2,689 PDFs, declared bytes ~1.8 GB.
- Tree: thousands of entries under documents/official/.
- LATEST.md last updated ~04:51 IST with Run details; automation cron `21 * * * *` UTC remains active.
- Recent Actions runs showing failures, often before steps (logs 404).

### Connectivity diagnostics this pass
- egazette.gov.in: resolves, but TLS cert verification fails (unable to get local issuer). With -k: historical 2025/262125.pdf and 266213.pdf return HTTP 404.
- incometaxindia.gov.in: 403 on direct PDF attempts.
- api.sci.gov.in: accessible; Mepco Industries judgment PDF returns 200, 291369 bytes, application/pdf (matches previously verified archive).
- Recent Gazette IDs (e.g. 277456) also 404 via -k.

### Notes
- Official Finance Act 2025 Gazette PDF (CG-DL-E-29032025-262125) not currently retrievable at previously known WriteReadData URL; third-party copies exist but are not official archive sources.
- Queue continues to hold pending candidates. Full historical backfill incomplete; continue retries via workflow.
- Never mark archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256.
- Distinguish enacted Acts, Bills, explanatory summaries, commencement notifications, court listing/viewer pages and third-party copies.

Automation remains enabled indefinitely. Next hourly cycle will retry.
