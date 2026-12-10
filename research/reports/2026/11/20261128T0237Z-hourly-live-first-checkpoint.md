# NeuroTrom hourly collector checkpoint — 28 November 2026, 08:07 IST / 02:37 UTC

## New-release discovery first

- **New distinct official tax-law publications confirmed since the previous check: 0.** The official eGazette listing currently surfaces the Ministry of Finance item **Gazette ID 278237**, dated **27-Nov-2026**, titled *Income-tax (Ninth Amendment) Rules, 2026* (listing size 0.64 MB). This is a fresh identity/title confirmation for an already surfaced candidate, not a new publication this interval. The direct official PDF endpoint https://egazette.gov.in/WriteReadData/2026/278237.pdf could not be opened by the research reader; its binary, final URL, first page and hash remain unverified.
- The same official listing continues to show Gazette ID **278238** dated 27-Nov (0.57 MB). It was previously surfaced; no new publication counted. Its reported identity as Customs Notification 98/2026-Customs (N.T.) / S.O. 6428(E) remains a secondary cross-reference pending official PDF first-page verification.
- Gazette IDs **278212 / 278190** remain earlier surfaced candidates; no verified update/version was established this interval. Do not create duplicate queue records.
- Official Income Tax Department e-Filing latest-news page still shows dated items 06-Nov (Notification 141/2026) and 03-Nov (Notification 139/2026). CBIC Tax Information Portal still displays 10/2026-Central Tax (Rate), dated 28-Oct, as its latest visible notification. These are listing observations, not exhaustive source coverage.
- The official eGazette listing page is readable via web search, but direct Gazette PDF retrieval is unavailable to this reader. CBIC and ITD listings are visible. These are **not GitHub Actions runner-side connectivity tests**.

## Live repository and pipeline evidence

- Live main file blobs fetched: queue `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; manifest `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; source registry `7b164880eb5a55d87ef77d8dd49fad4a789867f4`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- Queue and manifest full contents again returned empty through the authorized connector, so their carried-forward counts are **not freshly parsed**: queue 1,038 unique candidates; manifest 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending; manifest-declared bytes 1,820,669,294. Declared bytes are not an LFS payload audit.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. Download attempts by this run: **0**. No archive success claimed.
- Workflow YAML remains scheduled hourly and runs strict-TLS Gazette discovery, portal discovery, Supreme Court discovery, Gazette backfill and metadata reconciliation before ingestion. It is not conditional on historical backfill completion.

## Actions

- Latest known run [#1026](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46074221192) is failed. Job 140830158549 is marked failed with no steps exposed; authorized log retrieval returned Azure **404 BlobNotFound**. Exact runner-side failure is unavailable; no collector or LFS activity is evidenced.
- An authenticated rerun of failed jobs was accepted during this checkpoint. It is pending a fresh status/runner check; acceptance is not a successful run.

## Historical workstream

Historical catalogue families reconciled this run: **0**. Highest-value remaining gaps: Income-tax Act 1961 and Rules 1962 amendment chains; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition; post-2017 GST/CBIC amendments and corrigenda; treaty/protocol versions; annual forms/schema/validation rules; substantive signed tax judgments; and duplicate/unmatched LFS reconciliation. Coverage remains incomplete.

## Sources checked

- Official Gazette listing: https://egazette.gov.in/
- Gazette candidate PDF endpoint (not retrieved/validated): https://egazette.gov.in/WriteReadData/2026/278237.pdf
- Income Tax Department: https://www.incometax.gov.in/iec/foportal/
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- Workflow: https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/.github/workflows/ingest-official-pdfs.yml

No queue or manifest mutation was attempted because the oversized live files could not be parsed safely.

## Post-rerun verification (08:08 IST / 02:38 UTC)

- The authenticated rerun of run #1026 did **not** reach a runner. Latest job 140837053800 is completed/failure with no steps exposed. Authorized log download again returned Azure 404 `BlobNotFound` (request time 02:38:52Z). Therefore the rerun is not pending; collector execution and LFS activity remain unobserved. The scheduled hourly workflow remains enabled for later attempts.
