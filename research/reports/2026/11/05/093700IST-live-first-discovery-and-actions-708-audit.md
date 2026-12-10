# Live-first discovery and Actions #708 audit — 5 November 2026, 09:37 IST

## Scope and interval

Discovery interval: 2026-11-05 03:29:08–04:07:03 UTC. The previous completed automation result was recorded at 03:29:08 UTC. This report distinguishes official publication discovery, historical indexing, PDF media and workflow status.

## Live GitHub state at start

Latest repository commit returned by repository commit search: `01cbcc0415da2980b4dfe68b7aa4a813a8032ad1`.

Current blob SHAs fetched from `main`:
- `research/download-queue.json`: `766f95a39f9a6cc3b15121ece52097c4651d8f3e`
- `research/download-manifest.json`: `21dbed3f4cefc2550f903896658f7578996fa3e9`
- `research/source-registry.json`: `baca0720f228faa67cf3f5a1756e5d69ba8e8434`
- `research/LATEST.md`: `1f9ee28ab5d0494e9e061cb0d7bda65ab8119a57`
- `research/COVERAGE.md`: `43859f9d37c54cdcab297a1146862d5c4a9aabd0`
- `research/backfill-plan.md`: `a19395c608b326b23b794ffa128c2e366509d566`
- `.github/workflows/ingest-official-pdfs.yml`: `a22d9ce90950876d916e6e5de9695d65ccb3a2fa`

The connector returned empty content for the large queue, manifest and source-registry JSON files despite returning their blob SHAs. It also exposes no recursive tree-list endpoint. Therefore the full JSON bodies and current recursive tree could not be independently enumerated in this run. The most recent committed summaries/diffs still support 382 queue entries (253 with PDF URLs, 129 without) and 2,704 manifest records (2,703 downloaded, one pending; 1,814,974,366 declared bytes). These are carried-forward committed counts, not freshly parsed JSON.

## Official-source discovery

No new primary-verified tax-law instrument, individually verified substantive tax judgment or queue ID was found.

- Income Tax Department Latest News: latest dated item remains 03-Nov-2026, describing Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026. It introduces Rule 189A and Form 112A under the Income-tax Act, 2025.
- CBIC Tax Information Portal: latest dated batch remains 28-Oct-2026.
- GST Council: latest visible press release remains 57th-meeting recommendations dated 08-Oct-2026. Recommendations are not operative law until implemented through instruments.
- DGTR/SETU: 02–04 November listings already exist in the queue; no later publication date was verified. Hearing dates were not treated as publication dates.
- Delhi High Court: official page lists a 05-Nov daily pronouncement PDF (681.41 KB), but it is a listing rather than an individually identified tax judgment. No PDF was fetched.
- Supreme Court: no new substantive tax judgment was identified in latest-orders discovery.
- ITAT: current items are cause/pronouncement schedules, not individually verified judgments.
- eGazette targeted search produced no 05-Nov Ministry of Finance tax publication.
- GSTAT: four runner-side TLS handshake failures remain. CESTAT remains CAPTCHA-gated; no bypass was attempted.
- CBIC Circular 47/2026-Customs: exact official candidate endpoint previously timed out; circular identity and operative text remain unverified.

## Actions and media results

Latest ingestion workflow run independently inspected: [Actions #708](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41960824887).

Job log confirms:
- Download attempts: 1.
- Failed attempts: 1.
- New verified PDFs: 0.
- Actual new LFS payload bytes: 0.
- Permission skips: 310.
- Per-item cooldown skips: 9.
- Priority LFS verification: success.
- Existing priority PDFs verified: 30.
- Existing payload bytes reverified: 34,807,855 (not new uploads).
- Priority media failures: 0.

The failed retrieval was the Income Tax headless notification API returning an empty response. The final reporting step correctly failed the workflow after the one failed attempt. The queue was committed by the workflow before its final reporting step failed.

The latest queue discovery summary (03:39:13 UTC) reports 40 pages checked, zero new candidates and four index failures, all GSTAT endpoints with `SSLV3_ALERT_HANDSHAKE_FAILURE`. TLS verification remained enabled.

[Validation Actions #126](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41960824996) completed successfully: 247 tests passed, zero failures, 27 skipped. This validates the earlier GST Council scope-classification correction; it does not convert the failed ingestion run into a success.

## Queue, manifest and protected records

Last committed queue summary: 382 unique candidates; 253 with PDF URLs and 129 without. Two recently added candidates remain pending:
1. Income Tax Department ITR-7 post-processing FAQ — historical official guidance; page review date is 05-Nov, but the PDF path indicates 2023-11 and the PDF's own publication date is not established.
2. GST Council Consultant Grade-1 vacancy circular — first-page identity unverified; `scope-review`; prior reproduction permission required.

Last committed manifest summary: 2,704 records; 2,703 downloaded; one pending; 1,814,974,366 declared bytes. Pending record remains Titanium Dioxide Gazette 277401, identity-unverified.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain protected existing downloaded records under the last verified manifest/pointer checks and Actions #708 priority verification. Neither was requeued.

Notification 139/2026 remains unarchived. Its separately verified binary is 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. Next eligible retry: 05-Nov-2026 10:33:31 UTC (16:03:31 IST). No premature retry occurred.

## Rights and historical coverage

GST Council Copyright Policy requires prior email permission for reproduction. Two native 57th-meeting documents still have legacy permission labels that are not proof of authorization. The prior run's rights-metadata correction was blocked; no rights metadata was changed in this run.

Six 2009–2013 Finance Bill/direct-tax components remain candidate-URL-only with reproduction terms pending. Existing India Code GST consolidated-version candidates remain pending rights/media review. No historical PDF was added.

Highest-value gaps remain:
- Original Income-tax Act 1961 and complete amendment/commencement history.
- Income-tax Act 2025 and Income-tax Rules 1962/2026.
- Year-wise Finance Acts, Bills and memoranda.
- Original GST Acts and post-2017 amendments.
- CBIC notifications, circulars and orders.
- DTAA/TIEA/MoU texts and protocols.
- Annual forms, schemas and validation rules.
- Substantive SC/HC/ITAT/CESTAT/GSTAT judgments, subject to source terms.
- Full LFS pointer/payload/hash/path/manifest reconciliation.

Last full tree/LFS audits are historical, not fresh: previous tree audit 4,130 entries and 2,713 PDF paths; last full LFS audit 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed records. The 267 legacy raw Git PDF blobs total 258,143,183 Git blob bytes and are not LFS payload bytes. No subject/year family is declared complete.

## Automation

The separate hourly automation was privately checked and remains enabled with no end date; its current execution was recorded in progress. The repository workflow YAML retains cron `21 * * * *` UTC. The workflow enabled-state API flag was not exposed by the available connector.

## Final media delta

**Zero new verified PDFs; zero actual new LFS bytes.** No PDF binaries, manifest records, queue records, LFS objects or workflow YAML were changed in this checkpoint. This report records a no-new-publication interval, the failed one-item retrieval, the successful 247-test validation run, current source blockers and the outstanding rights/LFS integrity work.
