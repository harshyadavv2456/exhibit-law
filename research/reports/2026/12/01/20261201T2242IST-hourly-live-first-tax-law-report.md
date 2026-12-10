# Hourly live-first tax-law collector report — 1 December 2026, 22:42 IST

## Live repository state at start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Live `main` SHA obtained from the latest commit search: `906ca79c8ea4c2431a2641186303a46c61abb5b0` (21:41 IST). No repository tree SHA was returned by the authorized commit wrapper in this pass.
- Current blob SHAs re-fetched from `main`:
  - `research/download-queue.json`: `fddcf7b1264a0afbcbb2eb38f8d716461878479b`
  - `research/download-manifest.json`: `112f004e24afe797c43fa0ffde008b11fba70928`
  - `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- Queue and manifest files were fetched through the authenticated GitHub file connector, but their multi-megabyte content bodies returned empty. **No live JSON parse, queue membership check, manifest reconciliation, or mutation was possible.** No values were inferred from their blob SHAs.

## New-release discovery

- **New official statutory/administrative tax publications confirmed since the 21:42 IST checkpoint: 0.**
- **New substantive signed tax judgments/orders confirmed since that checkpoint: 0.** The latest Supreme Court Latest Orders listing was rechecked. Tax/revenue docket entries shown with 1-Dec upload timestamps (including E&Y U.S. LLP v. CIT, DCIT v. Sunil Kumar Sharma, CIT-2 v. Punjabi Co-operative House Building Society, Narayan Rao Hebri v. ACIT, DGGI v. Jai Kumar Aggarwal, and other Income Tax/Customs cases) were already captured in the prior 20:00/21:36 checkpoint as listing-only metadata. They remain docket-watch candidates, not substantive verified judgments; no new signed order PDF was identity-checked in this pass.
- Official Income Tax e-Filing portal still shows its newest dated tax update as 06-Nov-2026 (Notification 141/2026; the 03-Nov entry is Notification 139/2026). CBIC Tax Information Portal still shows 28-Oct-2026 as its latest dated updates. GST Council press-release archive still shows the 57th-meeting recommendations dated 08-Oct-2026; recommendations/FAQs are guidance, not enacted law.
- eGazette official homepage currently lists 1-Dec extraordinary items 278338–278341 and other recent items; the visible titles are railways/TRAI/Delhi Medical Council/road-acquisition material, not tax. Weekly multi-subject issues 278336 and 278337 remain unscanned; tax content cannot be ruled out. No legal classification was inferred from an issue title.
- ITAT's official What's New page shows 1-Dec revised cause lists and pronouncement lists. These are procedural/listing material; no individual signed substantive order was verified as a new archival item.

## Ingestion and historical work

- Newly verified PDF binaries: **0**
- New manifest records: **0**
- Actual new LFS payload bytes uploaded: **0**
- Canonical queue insertions/mutations: **0**
- Historical PDF binaries newly verified: **0**
- Subject/year catalogue families reconciled: **0**
- No LFS payload was uploaded or re-hashed in this pass. Manifest-declared sizes and pointer-text byte counts are not actual payload measurements.

Carried-forward snapshot only (not a fresh parse): latest fully reconciled report states queue **1,054 pending**; manifest **2,716 records / 2,714 unique**, with **1,820,669,294 declared bytes**. These counts and bytes are historical manifest claims, not live-verified counts in this run. The current canonical queue/manifest blob SHAs above are live.

## Source accessibility and blockers

- Official pages accessible through the web index/reader in this pass: Income Tax e-Filing portal, CBIC Tax Information Portal, GST Council press-release page, Supreme Court Latest Orders, ITAT What's New, and eGazette homepage listing.
- Official eGazette direct PDF binary retrieval remains unavailable through the current web reader; prior runner evidence records strict-TLS certificate verification failures for `egazette.gov.in`. TLS was not disabled. The two weekly issues remain pending scan.
- **No GitHub Actions runner-side host probes occurred in this pass.** Web-reader accessibility is not evidence that a host works from the Actions runner.
- The canonical queue and manifest remain unreadable through the authorized connector at their current size, preventing safe idempotent queue insertion and exact current counts.

## Actions/workflow evidence

- Workflow blob was re-fetched. It still declares hourly cron `21 * * * *` UTC, strict TLS, discovery before ingestion, and the authoritative ingestion script.
- The last Actions evidence available in the repository's prior checkpoint is collector run [#1045](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46574490331), push-triggered: final integrity/progress step failed after ingestion. Reported summary: 4 attempts, 4 failures, 0 verified new PDFs, 0 new LFS bytes, 1,054 pending, 919 permission skips. The known failures were two Gazette first-page identity mismatches, one SCI endpoint returning non-PDF content, and one NAA endpoint returning non-PDF content.
- Last recorded scheduled run [#1039](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46561097535) failed collector tests before discovery. No newer Actions run list/logs were available through the authorized Actions tools in this pass; I do not assert whether a newer scheduled run started or completed.

## Highest-value historical gaps

Still open: original/as-enacted Income-tax Act 1961 and amendment/commencement chain; Income-tax Act 2025 and transition; Income-tax Rules 1962/2026 and amendments/corrigenda; annual Finance Acts/Bills/memoranda; post-2017 GST Acts and CBIC instruments; treaties/protocols/TIEAs/MoUs; annual forms, instructions, FAQs, schemas and validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments; and manifest-to-LFS reconciliation. Coverage remains incomplete.

No canonical queue, manifest, source-registry, LFS, or PDF write was made. This report records the source audit only; no completeness or archive-success claim is made.
