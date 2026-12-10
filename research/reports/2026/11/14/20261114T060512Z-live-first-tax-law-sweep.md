# 14-Nov-2026 06:05:12 UTC — live-first tax-law sweep and Finance Bill 2010 backfill

## Executive delta

- **New in-scope tax-law releases verified in 04:12:58–06:05:12 UTC:** 0 binding instruments, 0 dated legal-guidance versions, 0 substantive tax judgment/order bodies, and 0 new current-release queue IDs.
- **New Gazette index leads:** three weekly Gazette issues dated 14-Nov-2026 — CG-DL-W-14112026-277905, 277906 and 277907. The homepage labels them as multiple-ministry/multiple-subject weekly issues but does not expose tax-specific subjects in the search-rendered listing. The direct eGazette page timed out; no binary or first page was inspected. They remain unclassified and were not added as tax candidates.
- **Historical backfill:** 21 idempotent, metadata-only Finance Bill 2010 component candidates were added from the official Ministry of Finance 2010-11 archive. These are explicitly Bill-stage/explanatory materials, not enacted law. All remain rights-gated with `pdf_url` blank.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0. The queue-only commit did not add media.
- **Live queue after update:** 934 records, 934 unique IDs, 0 duplicates; 360 direct PDF URLs, 79 candidate PDF URLs (74 candidate-only), 500 with neither URL.
- **Live manifest:** unchanged at 2,714 records / 2,712 unique IDs / 2 duplicate IDs; 2,713 downloaded-status records, 1 pending identity record; 2,703 PDF paths; 1,819,848,171 declared bytes (1,819,026,303 downloaded-status; 821,868 pending).
- **Actions:** [run #942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), attempt 6, job 132341485303, failed before visible steps. Job step list is empty and log retrieval returned 404 `BlobNotFound`. No runner-side collector attempt, source probe, or LFS upload occurred. Exact startup cause is not exposed.
- Coverage remains **incomplete**; no subject/year catalogue is marked complete.

## Live repository state

Main at start of this pass: `beb4d922d6a06059af9277a7a98ebbd51065f026`.

Queue update commit: `ca08affeea8f35b756f9bce193efb6e2763d7bbd`.

Blob SHAs at start:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `ed7ab0c9bdd4dceee38b215ec4a44c3f530589e5` |
| `research/download-manifest.json` | `50a3816943eac53ebe135797ced79f8890dbed5b` |
| `research/source-registry.json` | `b950ad858211b31c962858b9f86c437b92809b4e` |
| `research/COVERAGE.md` | `7367db89a6a68a9bb33e1c98b1d6cb9aacf95861` |
| `research/backfill-plan.md` | `5e07bd30405de07b43415f94ff42a967c9e45316` |
| `research/LATEST.md` | `089e3bccebf24e90a4de30d29e0b53361635dd8f` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |

After the queue update, the live queue blob is `c07f96d27d6ff5d77c5700d9d29ab1439030af0b`; the manifest blob remains `50a3816943eac53ebe135797ced79f8890dbed5b`. The queue update added 21 candidates only; it did not alter the manifest or PDF tree.

## New-release discovery

| Official surface | Current observation | Result |
|---|---|---|
| Income Tax e-Filing | Latest News still shows Notifications 141/2026 (06-Nov) and 139/2026 (03-Nov). Notification 121/2026's page update dated 13-Nov refers to the already archived/verified instrument. Three help/tutorial pages show 14-Nov review timestamps, but they are generic portal tutorials, not new legal instruments or PDF guidance versions. | 0 new tax-law candidates |
| CBIC-GST | Homepage and advisory listing responded; visible HSNS Act 35/2025 and Notifications 01/02/03 of 2026 are already represented. | 0 new candidates |
| CBIC Tax Information Portal | Search-visible latest item remained 10/2026-Central Tax (Rate), dated 28-Oct; direct catalogue open timed out. | No new binary |
| GST Council | Latest substantive press-release material remains the 57th GST Council meeting recommendations dated 08-Oct; recommendations remain nonbinding until implemented by operative instruments. | 0 new candidates |
| DGTR | Official site responded; latest visible customs trade-remedy procedural items are dated 13-Nov. These are not themselves duty-imposition instruments and are already represented in the queue under prior-permission restrictions. | 0 new IDs |
| eGazette | Search-rendered homepage exposed weekly issues 277905/277906/277907 dated 14-Nov. The direct page timed out and no issue PDF/first page was inspected. Prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS was not weakened. | 3 untriaged index leads; 0 tax classifications |
| Supreme Court | Latest Orders surface responded; latest visible order date remained 05-Nov and no new tax decision body was identified. | 0 new judgments |
| ITAT | Search results exposed 13-Nov pronouncement/cause-list material; direct notice-board retrieval timed out. Lists are not decision bodies. | 0 new judgments |
| CESTAT / GSTAT | CESTAT final-order search remains CAPTCHA-gated; GSTAT direct access remains unavailable under prior strict-TLS/timeout observations. No bypass attempted. | No new judgment bodies |
| India Code | Search result confirms the Income-tax Act, 1961 catalogue record (Act 43 of 1961; enactment date 13-Sep-1961); direct page retrieval timed out. This is a historical catalogue lead, not the original as-enacted PDF. | 0 new release candidates |
| MEA treaty database | Direct treaty database access returned 403 in prior checks; no new treaty/protocol was surfaced in this search window. | 0 new treaty candidates |

The three 14-Nov weekly Gazette IDs are **index-only, scope-unknown leads**. No title-based tax classification or PDF-media claim is made.

## Historical backfill added: Finance Bill, 2010

The official 2010-11 Union Budget archive page `https://www.indiabudget.gov.in/budget_archive/ub2010-11/fb/bill.htm` was rechecked. Its linked PDFs identify Finance Bill No. 10 of 2010 as introduced in Lok Sabha on 26-Feb-2010. The archive separates the Bill into chapter/schedule PDFs and separately lists explanatory materials. Existing queue entries for Chapters I–II, Chapter III direct taxes, and Memorandum Parts 1–3 were retained.

**21 new candidates added** (all candidate URLs only; no media archive):

- Chapter III direct-tax continuation: Wealth-tax amendments (`bill32.pdf`).
- Chapter IV indirect taxes: Customs (`bill41.pdf`), Central Excise continuations (`bill42.pdf`, `bill5.pdf`), and Service Tax continuation (`bill6.pdf`).
- Chapter VII Clean Energy Cess (`bill7.pdf`).
- First through Twelfth Schedules (`bill91.pdf` through `bill912.pdf`).
- Statement of Objects and Reasons (`bill10.pdf`), Notes on Clauses (`bill11.pdf`), and Memorandum Regarding Delegated Legislation (`bill12.pdf`).

The linked PDF text previews were inspected where retrievable. `bill11.pdf` returned `UnexpectedStatusCode`; its official index link is retained but its first-page identity is unverified. `bill1.pdf` is a one-page text fragment overlapping the already queued `bill2.pdf` preview; `bill8.pdf` has the same first-page text as `bill7.pdf`. Neither was added as a separate candidate pending binary/hash deduplication. These observations are not SHA-based duplicate determinations.

**Rights and media status:** the legacy terms page `https://www.indiabudget.gov.in/budget_archive/ub2010-11/terms.asp` was inaccessible in this pass. No express reproduction licence or written permission was established. All 21 new candidates have `collection_permission=terms_review_pending`, `permission_granted=false`, `pdf_url=""`, and no raw-binary, `%PDF-`, byte-count, SHA-256 or LFS verification. They are not eligible for automatic archival until the reuse basis is resolved.

## Manifest, queue and LFS reconciliation

- Manifest last-run summary timestamp: 05:25:34 UTC. It reports 0 attempted entries, 0 failures, 0 new files and 0 bytes archived; 795 permission skips and 9 item retry-cooldown skips. The summary's queue count is 913 and is now stale by 21 after this queue-only historical update.
- Manual source cooldown for `www.incometaxindia.gov.in` remains active until 2026-11-15 04:20:21 UTC following 11 prior HTTP 403 failures. This legacy host was not retried. `www.incometax.gov.in` is a separate host and its public pages responded.
- Current recursive tree: 4,377 entries, not truncated; 2,724 PDF paths, 2,457 pointer-sized PDF blobs (322,010 bytes of pointer text), and 267 ordinary-Git PDF blobs (258,143,183 bytes).
- 2,436 pointer paths match manifest paths; 21 pointer paths do not. The one official unmatched path `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf` contains an LFS pointer with OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size 1,280,178 bytes. These exactly match the already manifest-verified Finance Act, 2025 record at the separate `finance-act-2025-enacted-gazette` path. This is a duplicate alias path, not a second unique document claim.
- The other 20 unmatched pointer paths are sample/fixture PDFs outside the official archive manifest. They remain separate from legal-document coverage.
- Manifest PDF paths missing from the tree: 0. Matched LFS payload size declared by the manifest: 1,556,439,188 bytes. Full LFS payload materialization/rehash was **not** performed; pointer-declared sizes are not fresh payload downloads.
- Notification 121/2026 remains `downloaded` / `media_verification.status=verified`, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, 421,278 bytes; its pointer OID/size match the manifest.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded` / `media_verification.status=verified`, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, 929,515 bytes; its pointer OID/size match the manifest.
- Neither protected notification was requeued. Their underlying LFS payloads were not rematerialized or rehashed in this pass.

## Actions and source blockers

- Run [#942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), attempt 6, failed before visible steps. Job 132341485303 has an empty step list; log retrieval returns 404 `BlobNotFound`. Collector attempts/failures attributable to this attempt are 0/0. Runner-side source reachability is unknown.
- The workflow file still declares `21 * * * *` UTC and strict TLS. No later scheduled run at the 05:21 UTC slot was visible in the latest run listing; this is not proof the workflow is disabled. The repository workflow enabled-state flag is not exposed by the available API. The separate hourly automation remains enabled and was not changed.
- eGazette: direct open timeout plus prior runner certificate-verification failure; keep candidates queued/cooldown and seek exact official alternatives. Never disable TLS.
- CBIC Tax Information Portal: direct timeout; prior runner issuer-chain failure remains. No runner probe this pass.
- Income Tax India legacy host: active 403 cooldown until 15-Nov 04:20:21 UTC; do not retry during cooldown.
- CESTAT: CAPTCHA-gated; no bypass.
- GSTAT: prior strict-TLS/timeout blocker; no fresh runner probe.
- MEA treaty database: direct 403; no new treaty claim.
- India Code: search/index lead only; direct page timed out.
- India Budget 2010-11: official PDF text previews responded, but archive terms were not established and raw binaries were not downloaded.

## Highest-value gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original and versioned Income-tax Act, 2025 text and commencement history.
3. Year-wise Finance Acts/Bills/memoranda, including the complete Finance Bill 2010 component set and enacted Finance Act 2010 binary.
4. Income-tax Rules, 1962 and 2026; amendments, corrigenda, forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, CBIC notifications/circulars/orders and commencement instruments.
6. DTAAs, TIEAs, protocols and MoUs with signature, notification and effective-date history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions/orders.
8. Full LFS payload rehash and audit of all manifest/pointer relationships.

No subject/year catalogue is complete. The current-release sweep remains the first priority on the next run.
