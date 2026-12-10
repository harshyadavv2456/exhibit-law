# NeuroTrom — live-first official tax-law discovery checkpoint

**Checked:** 25 November 2026, 14:05 IST  
**Window:** after the last repository checkpoint at 2026-11-24T13:40Z through this check  
**Priority:** current official releases first; historical catalogue work second

## Verified delta

- **New official tax-law listing leads:** 1 metadata-only Supreme Court order listing, *M/s Anantraj Ltd. v. Union of India*, SLP(C) No. 20661/2023, Diary 35305/2023, shown by the Supreme Court as uploaded 25-Nov-2026 10:34:08. The official homepage listing was observed, but the signed order body/direct PDF, instrument identity, first-page match and final binary URL were not verified. Do not infer its legal issue or holding from the party name. Official source: https://www.sci.gov.in/
- **New verified in-scope instruments:** 0; **new verified PDF binaries:** 0; **actual LFS payload bytes added:** 0; **confirmed queue IDs or manifest records added:** 0.
- The Income Tax e-Filing Latest News page still lists Notification 141/2026 (04-Nov; posted 06-Nov) and Notification 139/2026 (30-Oct; posted 03-Nov) as its latest dated statutory cards. No later CBDT statutory publication was verified. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal latest update still surfaced 10/2026-Central Tax (Rate), dated 28-Oct-2026. No newer dated CBIC tax instrument was verified. Source: https://taxinformation.cbic.gov.in/
- GST Council press-release index still shows 57th Meeting recommendations dated 08-Oct-2026. Treat recommendations as nonbinding unless implemented by operative legislation/notification. Source: https://www.gstcouncil.gov.in/press-release
- Supreme Court homepage is updating order listings on 25-Nov. The Anantraj item is relevant for triage, not yet a verified substantive judgment. Other surfaced listings were not established as tax-law material.
- Prior Gazette candidates 278150 and 278152 remain unclassified metadata-only items per the last parsed repository checkpoint; no official direct PDF was verified in this pass. Do not promote third-party-only title guesses into legal classification or queue.

## Live repository and pipeline evidence

- Repository: `harshyadavv2456/NeuroTrom-legal`, private, default branch `main`, authenticated account has admin/push permission.
- Current `main` observed from the latest report: `31edf780c9b9ccefadffce61fdc5dac2fbc7b9a9`.
- Current fetches returned blob SHAs:
  - `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
  - `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
  - `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- The current queue and manifest are too large for the connected GitHub file reader to return parseable content (including line-range/base64 reads). Last parsed claims remain: queue 1,038 unique IDs; manifest 2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending / 1,820,669,294 declared bytes. These are **not fresh binary or LFS verification**.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain protected from requeue based on prior pointer checks. Their LFS payloads were not re-downloaded in this check.
- Workflow YAML continues to specify hourly cron `21 * * * *` UTC, strict TLS, discovery-before-ingestion, LFS and identity validation. The connector does not expose a repository-wide Actions run listing or workflow-dispatch action, so no new run could be triggered or verified here. Last retrievable run #1009 failed before its first step; job logs returned 404 BlobNotFound. No collector attempt/failure metrics are available for this check.

## Source reachability

- Official Income Tax e-Filing latest-news/homepage: readable in web search.
- Official CBIC Tax Information Portal: index/latest-update entry readable; direct PDF retrieval has previously timed out.
- GST Council press-release index: readable; latest substantive meeting recommendation remains 08-Oct.
- Supreme Court homepage/order listing: readable; signed body/PDF not verified.
- eGazette direct PDF retrieval and GitHub Actions runner-side TLS status: not tested by the web reader in this pass. Previously documented runner TLS certificate verification failure remains unresolved; verification was not weakened.

## Historical backfill

No subject/year catalogue family was reconciled and no historical PDF was ingested in this pass. Highest-value gaps remain: original Income-tax Act, 1961 and amendment/commencement chain; original Income-tax Rules, 1962/S.O. 969(E) and amendments/corrigenda; year-wise Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Act, 2025 and Rules, 2026 transition history; post-2017 GST/CBIC and state GST; treaty/protocol versions; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms/schemas/validation rules; unmatched LFS pointers, duplicate IDs and unindexed media.

**Coverage remains incomplete.** This checkpoint records discovery only; it does not claim archival success or a successful Actions run.
