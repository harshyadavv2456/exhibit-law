# Live-first tax-law discovery and Actions retry audit — 13 November 2026, 23:08 UTC (14 November, 04:38 IST)

## Executive result

- New in-scope official publications verified since the 22:35 UTC checkpoint: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New dated official guidance versions verified: **0**.
- New queue IDs: **0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector attempts / collector failures: **0 / 0**. The GitHub Actions job did not reach a runner step.
- No queue or manifest write was made.

This is a no-ingestion discovery checkpoint, not a successful collector execution.

## 1. Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main/tree SHA at start: `5f1d9ec595427805c5409c10403f128e91f04d2e`.
- Recursive tree entries: **4,371**.
- Current blob SHAs at start:
  - `research/download-queue.json`: `aa58b37358a42f9b4c3234c59b9bf0a9f3315b66`
  - `research/download-manifest.json`: `d6257839648bb2369a4d1ceaee7a24eb9493c968`
  - `research/source-registry.json`: `5270903c0a38bda8bdbf216a51f80e232fb6a15c`
  - `research/COVERAGE.md`: `40bf190677728b79e958e6f6a341f2622ead3878`
  - `research/backfill-plan.md`: `41f53f62cbc657b310c13d703a5e7bda05a30037`
  - `research/LATEST.md`: `d0d34498639a75b9423fee8722e71dbb02729e76`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
  - `scripts/ingest_official_pdfs.py`: `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d`

The authenticated GitHub connector returns the live queue and manifest blob SHAs, but returns empty file content for these multi-megabyte JSON files, including when requesting UTF-8 or base64 and line ranges. The exact counts below are therefore carried forward from the 22:35 UTC full checkpoint because both current blob SHAs are unchanged. A fresh complete JSON parse is **not** claimed.

## 2. New-release discovery — first priority

**No new official release was verified in the 22:35–23:08 UTC window.**

- **Income Tax e-Filing:** the official Latest News page still shows 06-Nov-2026 as its latest dated statutory update (Notification 141/2026). Notification 139/2026 is dated 30-Oct and was portal-posted 03-Nov. The Notification 121/2026 detail page identifies its release date as 24-Sep-2026; its 13-Nov page-review timestamp is not a new instrument publication. Notification 121/2026 remains protected and was not requeued.
- **CBIC:** the Tax Information Portal search result still exposes a 28-Oct-2026 entry for Notification 10/2026-Central Tax (Rate). Direct opening of the portal timed out in web research; no newer instrument or PDF was verified.
- **eGazette:** the three Ministry of Finance entries dated 13-Nov-2026 — Gazette IDs `CG-DL-E-13112026-277899`, `277893` and `277892` — remain the already-queued metadata-only candidates from the prior checkpoint. Their direct PDF URLs, instrument identities and first-page media remain unverified. No new 14-Nov tax item was found in targeted official-domain searches; the eGazette homepage itself timed out, so this is not an exhaustive live-index fetch. Adjacent rows 277890/277891 were not classified from titles alone.
- **GST Council:** the latest substantive meeting material still surfaced is the 57th Meeting recommendations/press release dated 08-Oct-2026 and related FAQs. Recommendations remain nonbinding until implemented by operative instruments.
- **ITAT:** the official notice board shows 13-Nov pronouncement/cause lists and administrative notices. These are listings, not signed individual judgment/order bodies; no substantive decision was verified.
- **GSTAT:** the official E-Journal announcement still reports decisions only through 31-Aug-2026. The current page retrieval timed out; no newer decision body was verified.
- **Supreme Court / High Courts / CESTAT:** targeted official-domain searches surfaced no new substantive tax decision body in this window. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.

Official discovery links: [Income Tax Latest News](https://www.incometax.gov.in/iec/foportal/latest-news), [Notification 121/2026 page](https://www.incometax.gov.in/iec/foportal/latest-news/11951), [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/), [eGazette](https://egazette.gov.in/), [GST Council press releases](https://www.gstcouncil.gov.in/press-release), [ITAT notice board](https://itat.gov.in/judicial/notice_board), [GSTAT](https://www.gstat.gov.in/).

## 3. Queue, manifest and LFS crosswalk

Because the queue and manifest blob SHAs are unchanged from the 22:35 UTC checkpoint, its last complete counts remain the current evidenced snapshot:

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

**Tree/media crosswalk (last full audit; no PDF/tree changes since that audit)**
- 2,724 PDF-named paths.
- 2,457 LFS pointer paths, occupying 322,010 Git bytes as pointer text.
- 2,436 manifest-matched pointer paths; 21 unmatched pointer paths.
- 267 ordinary-Git PDFs, totalling 258,143,183 Git bytes.
- No manifest PDF path was missing from the tree.
- 33 structured verified-media records and 202 first-page identity flags.
- Full archive-wide LFS payload rehash was not performed. Pointer text size is not payload size; manifest-declared bytes are not independently rehashed bytes.

**Protected items rechecked in the current main tree; neither requeued**
- CBDT Notification 121/2026 pointer: OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 pointer: OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Both live pointers match the values in the unchanged manifest as recorded in the 22:35 checkpoint. This is a pointer-to-manifest check, not a fresh payload download or rehash.

## 4. Historical coverage workstream

The current tree contains LFS pointers for several important Income-tax source versions:

- Original Income-tax Act, 2025 Gazette pointer: OID `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`, declared payload size 6,428,678 bytes.
- Income-tax Act, 1961 consolidated through Finance Act 2026 pointer: OID `ecdd7ea6ef58415848a0bca8f88854c23f52dcb830e9ce7eb42b4520f30db2fc`, declared size 6,212,350 bytes.
- Income-tax Act, 2025 as amended by Finance Act 2026 pointer: OID `d54a0ed6a91673d1a4fbcef9b5e472c3efe441139fae38f85a5a0c5b2cfc998b`, declared size 3,299,341 bytes.
- Final Income-tax Rules, 2026 pointer: OID `f565e0f5ff3bf8f717daeb507f5e8569e720abc3309e6719f6f085889c9b802f`, declared size 10,111,559 bytes.

The 8-Nov and 11-Nov repository reports state that the original 2025 Act PDF was downloaded and matched to its LFS pointer, but those retrievals explicitly used disabled TLS verification because the eGazette issuer chain failed. Under the current strict-TLS requirement, the pointer remains present but the source-to-binary verification must be repeated through trusted TLS or an exact alternate official government endpoint before counting it as newly verified in this workflow. The Income Tax Department's official current consolidation is available [here](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf); it is the Act as amended by Finance Act 2026, not a substitute for the original as-enacted version.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history. The India Code copy previously reviewed is a later consolidated text, not proof of the original Gazette version; its exact amendment cutoff and reuse terms remain unresolved.
2. Strict-TLS re-verification and section-wise commencement history for the original Income-tax Act, 2025, despite the existing LFS pointer.
3. Finance Act 2010 and the annual Finance Acts/Bills/memoranda series, especially the 2009–2014 range; distinguish enacted Acts from Bills and explanatory documents.
4. Income-tax Rules 1962/2026 amendment notifications, corrigenda, forms, instructions, FAQs, schemas and validation-rule versions.
5. CGST/IGST/UTGST/Compensation Acts and amendment chains; State GST Acts/Rules/notifications across all States and UTs.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective-date/version reconciliation.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies, not cause or pronouncement lists.
8. Reconciliation of 21 unmatched LFS pointer paths and a full archive-wide payload rehash.

Coverage remains incomplete.

## 5. Source reachability and exact blockers

These are web-research observations, **not** GitHub Actions runner tests.

| Official host | Observation in this pass | Limitation / blocker |
|---|---|---|
| `incometax.gov.in` | Latest News and Notification 121 detail pages responded. | Latest dated statutory entry remains 06-Nov; Notification 121 itself dates 24-Sep. |
| `incometaxindia.gov.in` | Official sitemap and current Income-tax Act 2025 consolidation search result responded. | Current consolidation is not the original as-enacted PDF. |
| `gstcouncil.gov.in` | Press-release and What's New listings responded. | Latest substantive meeting material remains dated 08-Oct. |
| `itat.gov.in` | Notice board responded with 13-Nov lists/notices. | No signed individual decision body was verified. |
| `egazette.gov.in` | Targeted search surfaced prior 13-Nov index rows. | Homepage/direct retrieval timed out; prior runner error is `SSL: CERTIFICATE_VERIFY_FAILED`. |
| `taxinformation.cbic.gov.in` | Search result surfaced the 28-Oct update. | Direct page retrieval timed out; prior runner timeout/issuer-chain TLS failure/502 remains unresolved. |
| `gstat.gov.in` | Search result surfaced E-Journal status. | Direct retrieval timed out; prior runner TLS handshake failure remains unresolved. |
| `cestat.gov.in` | No final-order body retrieved. | CAPTCHA-gated; no bypass attempted. |

No runner-side host test occurred because the Actions job never reached a visible step.

## 6. GitHub Actions status

- Latest relevant run: [#941](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43484054669), `workflow_dispatch`, attempt 4.
- The authorized rerun request was accepted, but attempt 4 completed with failure at 23:07:47 UTC. Job `132227544899` had `runner_id=0`, an empty step list, and log retrieval returned HTTP 404 `BlobNotFound`.
- Attempts 1–3 of #941 and scheduled run [#940](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43476652557) also failed before collector steps.
- Workflow-level failures are runner/startup failures; collector attempts and collector failures remain 0/0 because the collector never executed. No source probe, PDF download, manifest update or LFS upload occurred.
- The authoritative workflow YAML still contains discovery-first ordering and hourly cron `21 * * * *` UTC. The separate hourly automation was not paused or disabled.

No TLS verification was weakened, no third-party mirror was used, no PDF was fabricated, and no queue/manifest write was attempted.

## 7. Next run

Continue live-release discovery first; keep the 13-Nov Gazette candidates metadata-only until exact official binary URLs and first-page identities are verified. Retry through the scheduled workflow when a runner is allocated, respect host cooldowns, and use remaining capacity for the original 1961 Act, strict-TLS 2025 Act provenance, Finance Act 2010, Rules/forms, GST amendment chains, treaty versions and substantive decisions. Do not mark coverage complete until subject/year catalogues and all outstanding pointer/media gaps are reconciled.
