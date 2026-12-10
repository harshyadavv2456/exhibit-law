# NeuroTrom hourly live-first tax-law report — 28 November 2026, 16:38 IST / 11:08 UTC

## Live repository state

- Fetched live `main` tree: commit/tree SHA `8b4c7dd8b952dad089f9142417d0f590f538bd7e`.
- Current blob SHAs:
  - `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes)
  - `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes)
  - `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4` (3,558,710 bytes)
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- Authenticated connector returned valid blob metadata but no parseable content for the large queue/manifest JSON. Therefore their live counts, queue size, manifest byte totals and LFS object inventory could not be independently recalculated. Last reconciled carry-forward snapshot (not fresh): queue 1,038 unique candidates; manifest 2,716 records / 2,714 unique IDs / 2 duplicates / 2,715 downloaded-status / 1 pending; manifest-declared bytes 1,820,669,294.

## Official publication discovery

- New official eGazette issue-level listings dated **28-Nov-2026**: weekly issues **278240, 278241, 278242** (multi-ministry/multi-subject) and **278239** (Part I, Section 1). Direct official PDF opening failed in the research reader. Contents not inspected; none classified as tax material or counted as a verified tax publication.
- The latest specific tax-related Gazette listings still surfaced are dated **27-Nov-2026** and were already staged in existing candidates: **278237** (Income-tax (Ninth Amendment) Rules, 2026) and **278238** (Ministry of Finance, Common Adjudication Authority; prior cross-reference to Customs Notification 98/2026 (N.T.) remains identity-unverified). Also earlier leads **278212** (Income-tax Act 2025 notification) and **278190** (Customs tariff values). No duplicate queue entries were created.
- Income-tax Ninth Amendment Rules 2026 remains a high-priority pending official PDF identity check; no first-page validation, binary hash or archive claim was made.
- Supreme Court latest-orders listing surfaced no newly confirmed substantive tax judgment body in this interval; the previously surfaced PCIT Central 4 v Citron Infra Projects Ltd. order remains pending signed-PDF retrieval.
- Official Income Tax Department latest-updates panel and CBIC Tax Information portal showed no newer specific dated tax instrument than prior checks (ITD panel: 06-Nov; CBIC visible latest: 10/2026-Central Tax (Rate), 28-Oct). These are visible-panel observations, not exhaustive catalogue reconciliation.

## Ingestion / Actions

- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download attempts/failures: **0 / 0**; no runner-side source or TLS tests occurred.
- Scheduled workflow run [#1027](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46105302324), latest attempt 5, failed with a job containing **0 steps**, runner ID 0 and no runner allocation. An authorized rerun of that job was accepted; attempt 6 also failed before runner allocation, with 0 steps. This indicates a runner/startup blocker, not a document-host download failure.
- Workflow YAML still declares hourly cron `21 * * * *` UTC, discovery before ingestion, `cancel-in-progress: false`, and strict TLS. The scheduled workflow was not disabled.

## Source and coverage status

- Official eGazette listings: research-reader access worked; direct PDF opens for 278237/278238 and weekly 278239–278242 returned access errors. Prior documented runner-side eGazette certificate failure remains unresolved; this run did not reach a runner.
- CBIC Tax Information and Income Tax Department pages: listing pages were readable through web research; no Actions-runner connectivity was measured.
- Historical catalogue families reconciled this run: **0**. Priority gaps remain the Income-tax Act 1961 and Rules 1962 amendment chain; Income-tax Act 2025/Rules 2026 versions; annual Finance Acts/Bills/memoranda; GST/CBIC notifications, circulars and corrigenda; treaties/protocols; forms/schema/validation versions; and signed substantive tax judgments/orders.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain previously reported as verified media records; neither was requeued. Their binaries/LFS objects were not revalidated in this run.

No queue/manifest mutation was attempted because the complete current JSON could not be read safely; this avoids overwriting a large live file with partial state. Coverage remains incomplete.
