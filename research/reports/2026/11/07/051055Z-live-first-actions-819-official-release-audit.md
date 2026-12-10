# Live-first official-release and ingestion audit — 7 November 2026, 05:10 UTC

## Run boundary and live state

- Audited the live `main` head before this report: `fb269b1a202525c565bd7b59ba4e2edede397347`.
- Live blob SHAs at audit start:
  - `research/download-queue.json`: `e2b75f4251fd3c28498654635df385a168c75233`
  - `research/download-manifest.json`: `d1d177cf479a1caf5d0ab97b0fde2545d09edb70`
  - `research/source-registry.json`: `af6a3ce9762840dbd183f0fc82defce3b30280d9`
  - `research/LATEST.md`: `f8a603042f3844b2a877d2b030e3b88ed43a0dc9`
  - `research/COVERAGE.md`: `8d177b54b6f01ae6db628f5aff539eda5611b4cd`
  - `research/backfill-plan.md`: `f74e8f7f0fe716331a7078349b5ae207e70f25b7`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
- Queue: 485 unique candidate IDs; no duplicates.
- Manifest: 2,707 records, 2,706 downloaded-status and one pending; declared total 1,816,191,399 bytes.
- Pending manifest record: Titanium Dioxide Gazette 277401, declared 821,868 bytes; first-page identity and legal classification remain unresolved.
- No queue or manifest mutation was required in this check.

## New official-release discovery (04:41–05:10 UTC)

No new, previously unrepresented official tax-law instrument or substantive tax judgment was confirmed.

- **Income Tax e-Filing:** the official Latest News page shows Notification 141/2026 (instrument dated 4-Nov, published 6-Nov, effective 1-Apr-2026) and Notification 139/2026 (published 3-Nov). Notification 141/2026 remains queue-only; Notification 139/2026 remains archived. The 27-Oct page wording for the Seventh Amendment is a proposal/index description and is not used to reclassify the separately archived final Gazette instrument.
- **CBIC:** no newer November notification/circular was surfaced in the targeted official search. The repository's latest dated CBIC Tax Information Portal batch remains 28-Oct. CBIC-GST and CBIC Courier pages responded in web research.
- **GST Council:** the latest visible press release remains the 57th-meeting recommendations dated 8-Oct. The 47-page 57th-meeting FAQ is already represented in the manifest (563,840 bytes, SHA-256 `86b1f2f492760d9f1cd21cf046e5d010af498a8f22abbb2f47abbf9787f4ea4e`) and is nonbinding explanatory guidance, not enacted law.
- **eGazette:** the current search-indexed 7-Nov extraordinary-gazette rows surfaced Road Transport and Highways, Railways, TRAI, BIS, Warehousing Development and Regulatory Authority, Environment/Forest and Culture items; no Ministry of Finance/Department of Revenue tax instrument surfaced in this bounded check. Gazette 277451 (CBIC/CGST Rules and e-invoicing catalogue title; issue 26-Oct, publication 27-Oct) remains an existing metadata-only candidate. Its exact official PDF/first-page identity and legal classification are not verified. Do not infer draft/final status from the catalogue title.
- **Supreme Court:** the official search-indexed Latest Orders results include 6-Nov uploads. Fifteen clear income-tax/customs/sales-tax title matches were already represented in the live queue; no new case ID was added. The browser-opened page returned “No records found” while the search index exposed entries, so the search-index observations are not treated as order-body retrieval. Direct official PDFs remain unresolved for the identified cases.
- **ITAT:** the official notice-board search index lists 6-Nov pronouncement lists for Mumbai, Ahmedabad, Jodhpur and Delhi, plus procedural/cause-list notices. These are indexes, not substantive orders. No individual order PDF was resolved.
- **GSTAT:** homepage search results still show the BharatKosh circular dated 3-Nov and the older bench-reconstitution notice. Conflicting listing dates remain unresolved; no new attachment was identity-matched.

No duplicate queue entries were added. Bills, proposals, nonbinding recommendations, index rows and actual enacted instruments remain separate classifications.

## Latest completed GitHub Actions ingestion — #819

[Actions #819](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42339097872) completed successfully at 04:41:08 UTC. It was `workflow_dispatch`, not a schedule-triggered run.

- Source pages checked: 50; responding: 36; index failures: 14.
- Income Tax Latest News: 225 links, 14 PDF links, zero new candidates.
- eGazette: three entries skipped because already queued; zero complete-in-manifest entries added.
- Supreme Court source checks responded; one homepage listing candidate examined; zero new candidates and zero direct PDF URLs resolved.
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Download attempts: **0**; retrieval/validation failures: **0**.
- Permission skips: **379**.
- Per-item retry-cooldown skips: **9** (eGazette and www.incometax.gov.in).
- Priority LFS audit: **33 existing PDFs verified**, zero media/first-page failures; two constituent-instrument mappings and one explicit recheck remain pending. Existing payload bytes reverified: **36,369,157**; these are not new uploads.
- Downloader-stage summary: `pending=485; attempted=0; verified_new_files=0; failures=0; permission_skips=379; source_cooldown_skips=0; manual_source_cooldown_skips=0; manual_source_cooldown_hosts=www.incometaxindia.gov.in; item_retry_cooldown_skips=9`.
- The separate portal-discovery step recorded one manual source-cooldown skip for www.incometaxindia.gov.in. This discovery-stage counter is distinct from downloader-stage skip counters; do not combine them as one count.
- Four GSTAT runner endpoints failed with `CERTIFICATE_VERIFY_FAILED` in the #819 log; ten DGTR individual catalogue nodes timed out. The later persisted 04:47 probe records the GSTAT error as `SSLV3_ALERT_HANDSHAKE_FAILURE`. Both observations occurred with TLS verification enabled.
- The legacy Income Tax headless API was not checked because its manual source cooldown was active until 2026-11-08T02:36:15Z. No bypass or premature retry was attempted.

The prior completed ingestion #818 added one historical official FAQ of 214,885 actual PDF bytes. That is separate from #819 and is already included in the current manifest. It is not a newly published law.

## Protected records

- Notification 121/2026 remains verified and was not requeued.
- DGIT(Systems) Notification 3 of 2026 remains verified and was not requeued.
- Notification 139/2026 remains archived.
- Notification 141/2026 remains queued; next eligible retry recorded as 2026-11-07T08:46:29Z. Do not retry before its cooldown expires.

## Historical coverage

The latest coverage audit still identifies 267 legacy PDFs under `archive/colab-v2.2/` marked downloaded but without modern per-item media-verification/first-page flags. Of these, 187 have exact SHA-256 matches in the current official archive and 80 distinct hashes remain for source/rights/identity review. Do not delete legacy copies or promote the 80 unique items without a real binary, official source/final URL, first-page identity, byte count, SHA-256 and matching LFS pointer.

The current `documents/official/` tree previously reconciled to 2,429 PDF paths and 2,429 manifest path records, with no missing or unindexed official paths. This does not establish subject/year completeness.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026.
2. Finance Acts/Bills/memoranda by year, including the distinct original Finance (No. 2) Act, 2009 candidate.
3. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC notifications/circulars/orders and corrigenda.
4. DTAA/TIEA/MoU texts and protocols with version/effective dates.
5. Annual forms, instructions, FAQs, schemas and validation rules.
6. Individual substantive SC/HC/ITAT/CESTAT/GSTAT orders, rather than only cause/pronouncement lists.
7. The 80 unique legacy PDF hashes and the pending Titanium Dioxide identity.

## Schedule and workflow observation

- The separate NeuroTrom automation remains enabled with hourly recurrence and no end date.
- Workflow `.github/workflows/ingest-official-pdfs.yml` still declares `21 * * * *` UTC.
- The latest schedule-triggered GitHub Actions run visible in the repository is #812 (created 01:59:03 UTC). #818 and #819 are manual dispatches; #817/#814 were push-triggered. No later schedule event was visible in the run list at this audit. This is a schedule-observation gap, not proof that the workflow is disabled.
- No schedule, automation or workflow setting was changed.

## Result

No newly published instrument or judgment was confirmed, no queue IDs were added, and no new PDF/LFS bytes were produced by #819. The current live queue/manifest counts and blob SHAs above are the verified baseline for the next run. Coverage remains incomplete.
