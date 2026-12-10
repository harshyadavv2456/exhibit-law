## Run 26 checkpoint — 2026-10-27T10:35:03Z (2026-10-27 16:05 IST)

### Session actions (no user manual retrieval)

- Authenticated GitHub user: `harsh070104yadav-oss` (contributor with `push: true` on private repo `harshyadavv2456/NeuroTrom-legal`).
- Live tree SHA at session start: `5e151aa7fe20cb9969bff8fa10812602fcce8e70`.
- Confirmed existing hourly automation: `.github/workflows/ingest-official-pdfs.yml` has `schedule: cron: '21 * * * *'` (minute 21 UTC) plus `workflow_dispatch` and limited `push` triggers. Concurrency group `official-pdf-ingestion`.
- Dispatched a fresh `workflow_dispatch` run of `ingest-official-pdfs.yml` on `main` (queued successfully, HTTP 204). Prior recent runs (#428–#437) have been failing (often before runner assignment or with zero steps / BlobNotFound logs). No schedule changes made.

### Archive state (unchanged from Run 25)

- Manifest: 2683 records; 2672 PDF records; 2671 downloaded; 1 pending. Declared PDF bytes ~1.798 GB; downloaded ~1.797 GB.
- Queue: 164 items (blob `34ec80a90116774cf9ab0787c8326bfa2043bc97`).
- Fresh path audit from Run 25: 0 missing manifest paths, 0 unmanifested non-sample PDFs. Path consistency ≠ verified LFS payloads.

### New official lead identified (not yet archived)

- **Income-tax Act, 2025** (No. 30 of 2025): consolidates and amends the law relating to income-tax. Assent/publication 21 August 2025; generally effective 1 April 2026. Official Gazette PDF indexed at `https://egazette.gov.in/WriteReadData/2025/265620.pdf` (Gazette ID CG-DL-E-22082025-265620). Direct sandbox probe returned no usable response (likely cert / DNS / blocker). Not queued or downloaded in this session. Distinguish from the 1961 Act as amended by Finance Act 2025 and from explanatory highlights.
- Income Tax Department continues to index the 1961 Act as amended by Finance Act 2025; direct open of the historical consolidated PDF returns 404 / 403 (cooldown previously noted until ~11:36 UTC).

### Persistent gaps (from COVERAGE.md / LATEST.md; still open)

1. Original / as-enacted Income-tax Act, 1961 (India Code candidate queued; prior timeout).
2. Central Finance Acts 1995–2014 (title inventory incomplete).
3. Full Income-tax Rules 1962/2026 catalogues, forms, effective dates.
4. Post-2017 GST/CBIC notification/circular/order full reconciliation; recent 2026 GST circulars remain secondary-only.
5. Treaties / protocols pending identity checks.
6. Substantive SC / HC / ITAT / CESTAT / GSTAT case-law corpus incomplete; viewer pages often do not yield direct PDF bytes.
7. ITR forms / schemas / validation rules version inventory incomplete.
8. Priority LFS objects and Gazette candidates (e.g. 277401 Titanium Dioxide) still need first-page identity / classification confirmation.

### Network / operational notes

- Sandbox probes: `incometaxindia.gov.in` returned HTTP 403; historical consolidated Act PDF 404; `egazette.gov.in` and `api.sci.gov.in` produced empty / unresolved responses. Treat as environment blockers, not source absence.
- Known runner issues: TLS verification failures on `egazette.gov.in`, timeouts / 502 on `taxinformation.cbic.gov.in`, 403 cooldowns on ITD.
- Actions runs continue to fail before productive downloader execution. Prefer cloud runner recovery over local manual downloads.

### Next

- Await outcome of the just-dispatched workflow run. If it succeeds, it should run discovery scripts (`queue_official_portal_backfill.py`, `queue_gazette_backfill.py`, `queue_supreme_court_tax_orders.py`) and attempt ingestion of eligible queue items.
- Do not mark any document archived without actual PDF bytes, `%PDF-` signature, verified final/source URL, repository path, byte count and SHA-256.
- Hourly schedule remains enabled indefinitely. Keep automation running; no user file retrieval requested or performed.

See prior [Run 25 report](./1010Z-run25.md), [live queue](../../download-queue.json), [live manifest](../../download-manifest.json), [source registry](../../source-registry.json), [coverage](../../COVERAGE.md).
