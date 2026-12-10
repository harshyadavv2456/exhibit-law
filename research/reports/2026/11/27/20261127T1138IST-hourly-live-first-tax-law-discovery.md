# Hourly live-first tax-law source check — 27 November 2026, 11:38 IST

## Previously surfaced candidate rechecked

**CBIC Notification No. 97/2026-Customs (N.T.), S.O. 6393(E)** was already surfaced in the prior 10:33 IST report; it is not counted as a newly discovered publication in this interval. The current official eGazette listing now corroborates its publication entry:

- Issued: 26 November 2026
- Gazette publication: 27 November 2026
- Effective: 27 November 2026
- Gazette ID: `CG-DL-E-27112026-278190`
- Subject: substitutes Tables 1–3 in Notification 36/2001-Customs (N.T.) under Customs Act, 1962, section 14(2), prescribing tariff values.
- Official Gazette listing: https://egazette.gov.in/ (Recent Extraordinary Gazettes; Ministry of Finance row, Gazette ID 278190)
- Official binary endpoint, not retrieved/validated: https://egazette.gov.in/WriteReadData/2026/278190.pdf

A secondary index identifies the instrument number, S.O. number, issue date, tables and commencement date. The official Gazette PDF itself could not be opened by the available web reader. CBIC Tax Information Portal's latest indexed update remains 28-Oct-2026; no matching CBIC portal binary URL was found.

## Verification and delta

- Newly discovered in-scope publications since the prior 10:33 checkpoint: **0**
- Existing publication candidates rechecked/corroborated: **1**
- Official PDF binary downloaded and validated: **0**
- New verified archive PDFs: **0**
- Actual LFS payload bytes added: **0**
- Queue IDs / manifest records added: **0 / 0**
- Historical catalogue families reconciled: **0**

The official Gazette listing is accessible through the search reader; direct official PDF retrieval returned an inaccessible/internal error. No runner-side TLS probe was performed. Web-reader accessibility is not evidence that a host works from GitHub Actions.

## Live repository state

Fetched current `main` blobs at the start of this run:
- `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`

The connector returned empty content for the large queue and manifest JSON files, including a bounded line fetch. Therefore, neither current queue size nor current manifest totals could be freshly parsed. Previous counts must not be represented as live verified counts. No candidate was written to the queue because a safe idempotent merge could not be performed from the full live queue.

## Actions and workflow

Workflow YAML was fetched from live `main`. It declares:
- Hourly cron: `21 * * * *` UTC
- Strict TLS; no verification bypass
- New-release discovery before queue processing
- Git LFS for media

An authenticated rerun of failed jobs for prior run #1023 (run ID 45931119045) was accepted. This confirms request acceptance only; completion, logs and ingestion results have not yet been verified.

## Historical coverage

No catalogue family was reconciled this run. Open high-value gaps remain the original Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) amendment chain; Finance Acts/Bills/memoranda by year; Income-tax Act, 2025 and Rules, 2026 transition; post-2017 GST law and CBIC instruments; treaties/protocols; annual forms/schema/validation rules; substantive signed tax judgments; and duplicate/unmatched manifest/LFS reconciliation.

No completeness claim. New-release discovery remains first; historical backfill remains secondary.
