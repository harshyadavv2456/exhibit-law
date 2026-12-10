# 13 November 2026 17:18 UTC — live-first release sweep and Income-tax Rules 1962 backfill lead

## Executive delta

- New binding Indian tax instruments verified in the 16:14:30–17:18:36 UTC window: **0**.
- New dated official tax-guidance versions verified: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New current-release queue IDs: **0**.
- Historical backfill candidates added: **1** — an official Income Tax Department PDF URL for the Income-tax Rules, 1962, with exact version/cutoff, reproduction terms and binary identity pending.
- New PDFs verified: **0**. Actual LFS payload bytes added: **0**.
- Collector download attempts/failures: **0 / 0**. The latest observed Actions execution failed before visible steps, so the collector did not execute; this is not a zero-result collector run.
- The 17:18 UTC recency recheck of Income Tax, CBIC, eGazette, GST Council and Supreme Court official domains returned no new official tax-law results.

## Live repository and queue

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit at the start of this pass: `f23abcbd6948e50ed3a4b4c5b116fcf09b666a70`.
- Queue update commit: `7ccc78160a64c04264db27e385cd2673d17d7495`.
- Source-registry update commit: `7ddb4f93c27ddc656982f5f3e4d78185300236f5`.
- Coverage update commit: `4303bd1c9adc5444b3c207d6d4f515cd448f7864`.
- Backfill-plan update commit: `a44f5bbd31f061c1ef473e2f16befe87304f427e`.
- Recursive tree after the queue update: 4,368 entries, not truncated.

Queue: **906 records / 906 unique IDs / 0 duplicates**; 356 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 with neither a direct nor candidate PDF URL; 550 without a direct PDF URL. The one new record is:

- ID: `income-tax-rules-1962-official-department-pdf-version-pending`
- Official candidate URL: [Income-tax Rules, 1962 — Income Tax Department PDF](https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf)
- Status: source URL identified from the official-domain search result; exact consolidation cutoff and first-page identity not verified; publication/effective dates intentionally blank; `collection_permission_status=terms_review_pending`.
- The search result's crawl age is not a publication date. This is not the original as-enacted 1962 Rules and is not an archived PDF.
- The official portal displays an all-rights-reserved notice; no host-specific reproduction permission was verified. The manual host cooldown runs until **2026-11-13T20:19:55Z** after prior HTTP 403 responses. Do not fetch before cooldown expiry or bypass terms/TLS controls.

## Manifest and media crosswalk

The manifest blob did not change in this pass:

- **2,714 records / 2,712 unique IDs / 2 duplicate IDs**.
- 2,713 downloaded-status records and 1 pending identity-verification record.
- 2,703 PDF-path records.
- Manifest-declared total: **1,819,848,171 bytes**; downloaded-status records declare **1,819,026,303 bytes**; pending record declares 821,868 bytes. These are manifest claims, not a fresh payload rehash.

Current recursive-tree crosswalk:

- 2,724 PDF-named paths.
- 2,457 LFS pointer-text files, totaling 322,010 Git bytes of pointer text.
- 2,436 pointer paths match manifest PDF paths and declare **1,556,439,188 bytes** of LFS payload.
- 21 pointer paths are unmanifested: one official Finance Act 2025 path and 20 sample fixtures.
- 267 ordinary-Git PDF files total **258,143,183 Git bytes**.
- No manifest PDF path is missing from the tree.
- Full LFS payload rehash was **not** performed. Pointer-text bytes are not LFS payload bytes. The 21 unmanifested pointers and the difference between manifest declarations and the tree crosswalk remain reconciliation work.

## Protected notification records

Neither protected item was requeued.

- **CBDT Notification 121/2026**: manifest status `downloaded`; declared payload 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The current 131-byte LFS pointer declares the same OID and size. The manifest's verification record states `%PDF-` signature and first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”.
- **DGIT(Systems) Notification 3 of 2026**: manifest status `downloaded`; declared payload 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The current 131-byte LFS pointer declares the same OID and size. The manifest's verification record states `%PDF-` signature and first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”.

This pass verified manifest-to-pointer OID/size correspondence only; it did not rematerialize or rehash either payload.

## Official release discovery

| Official source | Observation in this pass |
|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Responded. Latest dated items remain Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov), already represented. The 27-Oct Seventh Amendment Rules entry is a proposal, not enacted law. |
| [Income Tax Department historical Rules PDF](https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf) | Official-domain search result exposes a PDF titled “INCOME-TAX RULES, 1962”. Exact version/cutoff and first-page identity are unverified; terms and host cooldown block retrieval. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Search/home surface responded; visible HSNS notifications/advisories are already represented. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Search surface exposed the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) batch; direct portal retrieval timed out. Prior runner issuer-chain TLS failure/502 remains. |
| [GST Council What's New](https://gstcouncil.gov.in/what-s-new) | 57th Meeting recommendations and FAQs dated 08-Oct remain the latest substantive items. Recommendations are nonbinding until implemented by operative instruments. |
| [eGazette](https://egazette.gov.in/) | 13-Nov recent Extraordinary entries surfaced for Home Affairs and Mines, not tax. Direct open timed out; prior Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains. TLS verification was not bypassed. |
| [DGTR SETU Notifications](https://setu.dgtr.gov.in/Notifications) | Procedural trade-remedy rows AD/OI/055/2026 and AD/SSR/011/2026 dated 13-Nov were already identified at the previous checkpoint; AD/OI/079/2026 (11-Nov) and AD/OI/063/2026 (12-Nov) were also visible. They are not operative duty-imposition instruments; exact new PDFs remain unresolved and DGTR reproduction permission is required. No new tax-law candidate was added for these rows. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Latest visible order is Rita Tikku v State of Haryana, dated 05-Nov and uploaded 12-Nov; no tax nexus established. Judgments search is CAPTCHA-gated. |
| [ITAT notice board](https://itat.gov.in/judicial/notice_board) | 13-Nov pronouncement/cause lists are visible, but no signed individual order body was verified; direct page open timed out. |
| [CESTAT](https://cestat.gov.in/) | Homepage responded; final-order search is CAPTCHA-gated. No new substantive order body verified. |
| [GSTAT](https://gstat.gov.in/) | Homepage statistics responded; no decision body surfaced. Prior runner strict-TLS handshake failure remains. |
| [India Code](https://www.indiacode.nic.in/) | Search index surfaced official Act catalogue records; direct Act-page opens timed out. No new Act or amendment verified. |
| [MEA treaty database](https://www.mea.gov.in/treaty.htm) | No new DTAA/TIEA/protocol surfaced in the bounded search; prior direct access returned HTTP 403. |

These are web-reader observations, **not** GitHub Actions runner-reachability tests. The latest workflow run did not reach source-probe steps.

## GitHub Actions and schedule

- Latest observed run: [#939](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963), schedule event, attempt **7**, head SHA `0f4219804ec38b32f6e242337562ca30bebb8f84`.
- Job `132004347369` completed with failure and zero visible steps. Log retrieval returned HTTP 404 `BlobNotFound`; no artifacts were available. No collector execution, runner-side source probes, PDF attempts or LFS uploads are evidenced. The exact infrastructure root cause is not exposed.
- The workflow YAML still declares hourly cron `21 * * * *` UTC and discovery-first steps: strict-TLS eGazette discovery, official portal discovery, Supreme Court discovery, historical queue expansion and archive reconciliation before media ingestion.
- The workflow-enabled state was not directly exposed by the available GitHub read endpoint. The separate hourly automation remains enabled with no end date; no pause or cancellation was made.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 Gazette text and complete amendment/commencement history.
2. Full enacted Finance Act, 2010 and annual Finance Acts/Bills/memoranda, especially 2009–2014. The official 2010–11 Budget archive exposes the Finance Bill and explanatory components, not the full enacted Act; the India Code file identified for 2010 contains only sections 78–82.
3. Income-tax Rules, 1962 and 2026, all amending notifications/corrigenda, and annual forms, instructions, FAQs, schemas and validation rules.
4. As-enacted CGST/IGST/UTGST/Compensation Acts and complete post-2017 CBIC amendment chains; official Circulars 265/11/2026-GST and 266/12/2026-GST still lack verified binaries.
5. DTAA/TIEA/MoU/protocol texts and their signature, notification and commencement dates; MEA direct access and reproduction rights remain unresolved.
6. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; ITAT is exposing lists rather than individual bodies, CESTAT search is CAPTCHA-gated and GSTAT has prior strict-TLS failures.
7. Reconcile the 21 unmanifested LFS pointer paths and complete a full LFS payload hash audit. Subject/year catalogues remain unreconciled.

## Run conclusion

New official tax-law instruments: **0**. New substantive tax decision bodies: **0**. Historical source candidates added: **1**. New verified PDFs: **0**. Actual LFS payload bytes added: **0**. Collector attempts/failures: **0 / 0** because the runner did not execute the collector. The queue and source registry were updated; the manifest and PDF/LFS media were not changed. Coverage remains incomplete.
