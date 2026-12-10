# 12 November 2026 — live-first release sweep and Actions runner retry

**Checked:** 2026-11-12T17:10:43Z (22:40 IST, approximately)  
**Previous successful discovery checkpoint:** 2026-11-12 16:37:02 UTC  
**Repository:** [harshyadavv2456/NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Main at start:** `10bd02addb880092c7e842b319c69703fc2c24f4`  
**Git tree:** `8cf1c13e5ba5886cca222d4d74cba00840dc5585`

## Executive delta

- **New dated binding tax-law publications verified:** 0.
- **New dated official guidance versions verified:** 0.
- **New substantive tax judgment/order bodies verified:** 0.
- **New queue IDs:** 0. One existing DGTR record had a direct-PDF URL reconciliation at 16:36:47 UTC; no document was added or removed.
- **New historical HTML guidance reference:** one official Income-tax Act, 2025 “Appeals and Revisions FAQs” page was newly observed. It has no displayed publication/revision date and no PDF attachment. It is a source-registry-only HTML reference, not a PDF queue or manifest item.
- **New verified PDFs:** 0. **Actual LFS payload bytes uploaded:** 0. **PDF download attempts/failures in this orchestration:** 0/0.
- **Workflow:** Actions run [#935](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43221705551), attempt 4, failed before any visible workflow step. The job exposed 0 steps; log retrieval returned `404 BlobNotFound`. No runner-side host probe or ingestion execution occurred. The authenticated rerun was attempted once; no further immediate retries are warranted after the repeated pre-step failures.

## Live state fetched from main

Blob SHAs at run start:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `5e4cd6c5fc71d05832a0be7fc277f21cd1f82adf` |
| `research/download-manifest.json` | `74108f4993b4fd6ca13ce3369cdea6e46dade6b6` |
| `research/source-registry.json` | `6f6de09419ed7735ab53edbf018a416b391e7c84` |
| `research/COVERAGE.md` | `093b911ef4cbb7cee04450c519be0519625c6065` |
| `research/backfill-plan.md` | `cfd88ba57e395d44cfb53a9eddf45738743f7300` |
| `research/LATEST.md` | `7e7658b0820e9fc321d6bf744b4505f55cd7e86f` |

### Queue

- 908 records; 908 unique IDs; 0 duplicate IDs.
- 358 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 records without any PDF URL.
- Last updated: 2026-11-12T16:37:02Z.
- The 16:37 portal discovery pass checked 50 pages, added 0 candidates, enriched 1 existing metadata record, and recorded four GSTAT strict-TLS handshake failures. The headless Income Tax API was skipped during the active legacy-host cooldown through 19:21 UTC.

### Manifest

- 2708 records; 2706 unique IDs (2 duplicate IDs).
- 2707 downloaded-status records; 1 pending identity verification; 2697 PDF-path records.
- Total declared bytes: **1,816,515,074**.
- PDF-path declared bytes: **1,811,249,274**.
- Last updated: 2026-11-12T16:38:10Z.
- Latest manifest summary: 0 attempted entries, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 media failures, 784 permission skips and 15 item retry-cooldown skips. These are manifest/workflow summary fields, not new work performed by this orchestration.

## Official release discovery

1. **Income Tax Department:** The latest dated listing remains Notification 141/2026 (instrument date 4-Nov, portal listing 6-Nov, effective 1-Apr-2026), followed by Notification 139/2026 (30-Oct; listed 3-Nov). The 27-Oct Seventh Amendment Rules entry remains a proposal, not enacted law. Notification 141/2026 is already in the manifest. Its official two-page e-Filing PDF was re-opened and its first-page identity (S.O. 6016(E), 4-Nov-2026) and deemed commencement (1-Apr-2026) reconfirmed. The manifest record is 323,675 bytes, SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`; the current LFS pointer OID and size match. The separate eGazette candidate `CG-DL-E-04112026-277668` remains metadata-only: the Gazette primary PDF was not retrieved and the Gazette-ID mapping is still only probable. Do not mark that Gazette media archived.
2. **FADS / e-Filing guidance:** Form 3 online availability and the integrated payment module are operational announcements without a displayed publication date. The Form 3 manual remains HTML-only. The newly observed Appeals and Revisions FAQs page is also HTML-only and has no publication date/PDF. Keep guidance separate from enacted law and PDF media.
3. **CBIC:** The official search surface still exposes the 28-Oct-2026 rate-notification batch (including Central Tax (Rate) 10/2026 and corresponding Integrated/UT series). Direct Tax Information Portal access has timed out in earlier checks; no later instrument or verified binary was found.
4. **GST Council:** The latest substantive catalogue item remains the 57th meeting recommendations dated 8-Oct-2026. Recommendations remain nonbinding until implemented by operative notifications/circulars.
5. **DGTR / SETU:** The official DGTR page's 12-Nov case/procedural entries are already represented in the queue. SETU currently flags AD/OI/079/2026, AD/OI/067/2026, CVD/SSR/001/2026 and AD/OI/054/2026 as “New”, but the inspected table did not expose individual publication dates or direct PDF identities. They remain discovery leads, not verified new tax-law releases. DGTR reproduction remains permission-gated.
6. **Courts and tribunals:** The Supreme Court's latest visible judgment uploads remain 6-Nov; the latest visible order dates are 5-Nov/uploaded 10-Nov. ITAT's 11-Nov items are pronouncement/cause lists and administrative notices, not signed substantive order bodies. No new substantive tax judgment PDF was verified.

## PDF and LFS reconciliation

The current main tree contains 2718 PDF paths: 2451 LFS pointer-text files (321,223 Git bytes) and 267 ordinary Git PDFs (258,143,183 Git bytes). The PDF path/SHA/size inventory is unchanged from the parent commit.

The last full pointer crosswalk records 2,430 manifest-matched LFS pointers declaring 1,553,106,091 payload bytes and 21 unmanifested pointer paths. The pointer text itself is not the payload; no full LFS payload rehash was performed this run. Actual new LFS payload bytes uploaded: **0**.

Protected items were not requeued:
- Notification 121/2026: manifest status downloaded; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer OID/size match.
- DGIT(Systems) Notification 3 of 2026: manifest status downloaded; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer OID/size match.
- Notification 141/2026: manifest status downloaded; 323,675 bytes; SHA-256 and current pointer match as stated above.

Pointer equality is not a fresh re-download or rehash of the LFS payload.

## Source availability and blockers

- **Responded in official web research:** `incometax.gov.in`, `dgtr.gov.in`, `setu.dgtr.gov.in`; official search surfaces also returned results for `cbic-gst.gov.in`, `taxinformation.cbic.gov.in`, `gstcouncil.gov.in`, `sci.gov.in` and `itat.gov.in`.
- **eGazette:** strict-TLS certificate-verification failure on the Actions runner remains unresolved; direct retrieval timed out. No TLS bypass.
- **GSTAT:** four strict-TLS `SSLV3_ALERT_HANDSHAKE_FAILURE` errors were recorded for announcements, What's New, explore-service and orders paths.
- **Legacy Income Tax host:** `www.incometaxindia.gov.in` remains on HTTP 403 cooldown until 19:21 UTC; no retry during cooldown.
- **CBIC Tax Information Portal:** search surface only; direct access previously timed out/returned HTTP 400.
- **CESTAT:** final-order search remains CAPTCHA-gated; no bypass.
- **MEA treaty source:** prior 403/error-redirect restriction remains.
- **India Code:** the official Income-tax Act, 1961 candidate remains an amended/consolidated text with unknown cutoff; original as-enacted binary and terms review are unresolved.
- **Runner:** the latest Actions attempt failed before visible steps, so no current runner-side host reachability was established.

## Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 and exact amendment cutoff.
2. Income-tax Act, 2025 original text, amendments and commencement/version history.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014 and Finance Act 2010.
4. Income-tax Rules, 1962 and 2026, amendments and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC notifications, circulars, orders and forms.
6. Indian-notified DTAAs, TIEAs, MoUs and protocols.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT tax judgments/orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile 21 unmanifested pointer paths, 278 unindexed archived documents and the full LFS payload hash audit.

**Coverage remains incomplete. No subject/year family is declared complete.** No historical media backfill ran because Actions did not allocate a runner. The hourly workflow remains configured at `21 * * * *` UTC with discovery before ingestion and strict TLS; this run did not change the schedule or disable the task.
