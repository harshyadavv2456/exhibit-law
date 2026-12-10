# Live-first Indian tax-law discovery and Actions retry audit — 14 November 2026, 00:12 UTC (05:42 IST)

## Executive delta

- New in-scope official publications verified since the 13-Nov 23:08 UTC checkpoint: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New dated official guidance versions verified: **0**.
- New queue IDs: **0**.
- New verified PDF binaries: **0**; actual LFS payload bytes added: **0**.
- Collector download attempts / retrieval or validation failures: **0 / 0**. The Actions job never reached a runner, so these are not successful collector attempts.
- The scheduled workflow run #942 failed twice before steps. Attempt 2 was explicitly retried through the authorized GitHub API and again ended with runner ID 0, an empty step list and a missing log blob.
- No queue or manifest content was changed. The hourly automation was not paused or disabled.

This is a verified no-ingestion checkpoint, not a successful collector execution.

## 1. Live repository snapshot

- Repository: harshyadavv2456/NeuroTrom-legal; branch: main.
- Main SHA at start: ec1e72eb2c8de6446d8f01f3796ee0c550fee4a6.
- Recursive tree: 4372 entries; not truncated.
- Current blob SHAs and sizes:
  - research/download-queue.json: aa58b37358a42f9b4c3234c59b9bf0a9f3315b66 (3486617 bytes)
  - research/download-manifest.json: d6257839648bb2369a4d1ceaee7a24eb9493c968 (5279253 bytes)
  - research/source-registry.json: 5270903c0a38bda8bdbf216a51f80e232fb6a15c (3654293 bytes)
  - research/COVERAGE.md: 40bf190677728b79e958e6f6a341f2622ead3878 (637026 bytes)
  - research/backfill-plan.md: 41f53f62cbc657b310c13d703a5e7bda05a30037 (193263 bytes)
  - research/LATEST.md: 3d5e675808a4c2d8ad5b90dd51b45d2e885b6864 (101425 bytes)
  - .github/workflows/ingest-official-pdfs.yml: 0739c35bcdef02cc511fc8e47218dba91e8b0df8 (19260 bytes)

The authenticated connector exposes the current multi-megabyte queue/manifest blob SHAs but returns empty file content for those files, including line-range requests. Their SHAs are unchanged from the last fully parsed checkpoint, so the counts below are carried forward from that checkpoint; this report does **not** claim a fresh full JSON parse.

## 2. New-release discovery — first priority

### Central government sources

- **eGazette:** current search-index results still show 13-Nov-2026 Ministry of Finance rows: Gazette IDs CG-DL-E-13112026-277899 (ADD Met coke amending notification), 277893 (amendment to Customs Notification 4/2018), and 277892 (Tariff Value Notification). These three metadata-only candidates were already in the queue. Their index rows do not establish full instrument identity, legal effect, or a verified PDF binary. Adjacent commodity-trading rows 277891/277890 were not treated as tax-law releases. No 14-Nov Finance tax row was surfaced. Direct web opening of the eGazette session page failed; the known GitHub Actions runner TLS failure remains untested in this run.
- **Income Tax e-Filing:** the official Latest News listing still shows 06-Nov-2026 as the latest dated statutory update (Notification 141/2026, dated 04-Nov, effective 01-Apr-2026) and 03-Nov-2026 for Notification 139/2026 (dated 30-Oct). No 13/14-Nov instrument or dated guidance version was verified. The 20-Mar-2026 Notification 22/2026/forms rollout is older, not a new release.
- **CBIC:** the Tax Information Portal search result still exposes 28-Oct-2026 Notification 10/2026-Central Tax (Rate). Direct opening returned HTTP 502 Bad Gateway; no newer notification/circular/order PDF was verified.
- **GST Council:** the official press-release page opened successfully; its latest substantive material remains the 57th Meeting recommendations dated 08-Oct-2026. Council recommendations remain nonbinding until implemented by operative instruments.
- **Treaties:** the MEA Indian Treaties Database page surfaced no new treaty/protocol entry. Its page metadata says last updated 10-Mar-2025, so that page is not sufficient evidence of a complete current treaty sweep.

### Courts and tribunals

- **Supreme Court:** the official Latest Orders page currently lists an order dated 05-Nov-2026 uploaded 12-Nov-2026; the homepage judgment list is dated through 06-Nov-2026. No new tax-relevant Supreme Court order/judgment body was identified in the interval.
- **ITAT:** official notice-board/search results show 13-Nov pronouncement lists, cause lists and administrative notices, not new signed decision bodies. An official ITAT PDF for ITA No.3936/Del/2025 surfaced with an internal date conflict (hearing 13-Nov-2026, pronouncement 06-Feb-2026); it was not treated as a new November decision or queued as a new release pending date reconciliation.
- **CESTAT:** the official daily-order and final-order search pages load, but both require CAPTCHA input before results. No CAPTCHA bypass was attempted and no new official order PDF was resolved.
- **GSTAT:** direct official-site retrieval timed out; no new decision body was verified.
- **High Courts:** targeted official-domain searches did not verify a new substantive tax decision body in this interval.

### State-GST spot checks

- Tamil Nadu’s official Gazette catalogue surfaced Issue 45 dated 11-Nov-2026; no later 14-Nov tax/GST issue was found in the targeted check.
- Gujarat’s official Commercial Tax notification listing surfaced a latest GST entry dated 08-Oct-2026; no later state-GST notification was found in the targeted check.
- These spot checks are not a completed all-State/UT Gazette sweep.

**Discovery result: no new candidate was sufficiently verified to add.** No queue write was made; the three 13-Nov eGazette candidates remain queued as metadata-only items.

## 3. Queue, manifest and media crosswalk

Because the queue and manifest blob SHAs are unchanged from the 23:08 UTC full checkpoint, its last fully parsed counts remain the current evidenced snapshot:

**Queue**
- 913 records / 913 unique IDs / 0 duplicate IDs.
- 360 direct PDF URLs.
- 58 candidate PDF URL records (53 candidate-only).
- 500 records have neither a direct nor candidate PDF URL.

**Manifest**
- 2,714 records / 2,712 unique IDs / 2 duplicate IDs.
- 2,713 downloaded-status records; 1 pending identity-verification record.
- 2,703 PDF-path records.
- 1,819,848,171 total manifest-declared bytes; 1,819,026,303 downloaded-status declared bytes.

**Current tree/media crosswalk**
- 2,724 PDF-named paths.
- 2,457 LFS pointer paths, occupying 322,010 Git bytes as pointer text.
- 2,436 manifest-matched pointer paths, declaring 1,556,439,188 payload bytes; 21 pointer paths remain unmatched.
- 267 ordinary-Git PDFs, totalling 258,143,183 Git bytes.
- No manifest PDF path was missing from the last full crosswalk.
- 33 structured verified-media records and 202 first-page identity flags.
- Full archive-wide LFS payload rehash was not performed. LFS pointer-text bytes and pointer-declared payload sizes are not actual bytes uploaded in this run.

**Protected records rechecked**
- Notification 121/2026 LFS pointer was re-read: SHA-256/OID 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; declared size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 LFS pointer was re-read: SHA-256/OID 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; declared size 929,515 bytes.
- Both pointer values match the values recorded in the last fully parsed, unchanged manifest snapshot. Neither item was requeued. This is a pointer/manifest cross-check, not a fresh payload download or archive-wide rehash.

## 4. Workflow and runner status

- Workflow file: [ingest-official-pdfs.yml](https://github.com/harshyadavv2456/NeuroTrom-legal/blob/main/.github/workflows/ingest-official-pdfs.yml). Its YAML retains hourly cron 21 * * * * UTC and discovery-before-ingestion ordering.
- The workflow first checks live eGazette with strict TLS, then runs official Income Tax/CBIC/GST Council/DGTR discovery, Supreme Court discovery, historical Gazette backfill, metadata reconciliation, priority LFS verification, and finally PDF ingestion.
- Code review confirms the portal crawler keeps LIVE_SEED_PAGES active when historical backlog expansion is paused; the backlog pause suppresses historical catalogue seeds only. The eGazette script honors active cooldowns and explicitly leaves other official-source discovery to continue. This is a code/configuration review, not proof of a successful runner execution.
- [Actions run #942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529): scheduled attempt 1 failed at startup; authorized rerun attempt 2 was accepted, started 14-Nov-2026 00:10:18 UTC, and failed at 00:10:23 UTC. The job reported runner_id=0, no runner name and zero steps. Log retrieval returned HTTP 404 BlobNotFound.
- Therefore: workflow startup failures **2 attempts**; collector attempts **0**; collector retrieval/validation failures **0**; verified new PDFs **0**; actual LFS bytes added **0**. No runner-side host reachability test, download, manifest update or LFS upload occurred.
- The latest retry is an infrastructure/startup failure, not evidence that the collector or any particular source host failed.

## 5. Source reachability and blockers

These are web-research observations, **not GitHub Actions runner tests**:

| Official host | Web observation | Exact limitation |
|---|---|---|
| incometax.gov.in | Latest News listing/search results responded. | Latest dated statutory update shown is 06-Nov; no 13/14-Nov item. |
| egazette.gov.in | Search-index results expose 13-Nov Gazette rows. | Direct page opening failed; prior runner TLS error is SSL: CERTIFICATE_VERIFY_FAILED. |
| taxinformation.cbic.gov.in | Search result exposes 28-Oct update. | Direct page open returned 502 Bad Gateway; prior runner timeout/issuer-chain TLS/502 remains unresolved. |
| gstcouncil.gov.in | Press-release page opened. | Latest substantive material is dated 08-Oct. |
| sci.gov.in | Latest Orders and homepage pages opened. | Latest surfaced order is dated 05-Nov; latest judgments dated through 06-Nov; no new tax item identified. |
| itat.gov.in | Search results responded. | Direct page open timed out; 13-Nov entries are listings/notices rather than signed decision bodies. |
| cestat.gov.in | Home and order-search pages opened. | Daily/final-order searches require CAPTCHA; no bypass attempted. |
| gstat.gov.in | Direct page open timed out. | No current decision body verified; prior runner TLS handshake issue remains untested. |
| stationeryprinting.tn.gov.in | Official catalogue search result responded. | Latest surfaced issue is 11-Nov; only a spot check. |
| commercialtax.gujarat.gov.in | Official notification listing search result responded. | Latest surfaced GST notification is 08-Oct; only a spot check. |
| mea.gov.in | Treaty database page surfaced. | Page metadata last updated 10-Mar-2025; current treaty completeness cannot be inferred. |

No official host was tested from a runner during this pass.

## 6. Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Strict-TLS source-to-binary provenance and section-wise commencement history for the original Income-tax Act, 2025.
3. Finance Act 2010 and the annual Finance Acts/Bills/memoranda series, especially 2009–2014.
4. Income-tax Rules 1962/2026 amendment notifications, corrigenda, forms, instructions, FAQs, schemas and validation-rule versions.
5. CGST/IGST/UTGST/Compensation Acts and amendment chains; State/UT GST Acts, Rules and notifications across all jurisdictions.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective-date/version reconciliation.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies, not cause or pronouncement lists.
8. Reconciliation of 21 unmatched LFS pointer paths and a full archive-wide payload rehash.

Coverage remains incomplete. No historical candidates were added in this pass because no new official catalogue item was fully verified beyond the already queued candidates. research/source-registry.json, research/COVERAGE.md and research/backfill-plan.md were left unchanged: no runner host tests or new catalogue evidence justified changing their status.

## 7. Safety and integrity

- Verified TLS remains enabled.
- No third-party mirror was used as an archival source.
- No PDF was claimed archived without binary, first-page, source/final-URL, byte-count, SHA-256 and LFS-pointer evidence.
- Notification 121/2026 and Notification 3 of 2026 were not requeued.
- No queue/manifest/media content was written. The only repository content writes in this run were this audit report and the corresponding LATEST.md entry.
