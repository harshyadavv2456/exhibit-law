# Live-first official release sweep and historical gap audit — 13 November 2026, 15:48 IST

**Discovery window:** 2026-11-13T07:06:54Z–2026-11-13T10:18:02Z (13 November 2026).  
**Result:** no newly verified in-scope Indian tax-law publication, substantive tax judgment/order body, or new dated official guidance candidate. No new queue IDs, verified PDFs or LFS payload bytes were added.

## New-release discovery

- **CBDT / Income Tax e-Filing:** the latest dated statutory news items remain Notification 141/2026 (instrument dated 4-Nov; portal listing 6-Nov) and Notification 139/2026 (instrument dated 30-Oct; portal listing 3-Nov). Both are already represented. The 27-Oct Seventh Amendment Rules card remains a proposal, not enacted Rules. The homepage's 2026 forms rollout is undated and references existing Notification 22/2026; it did not establish a new dated instrument. [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news).
- **CBIC:** the CBIC-GST visible updates remain HSNS Cess Notifications 01–03/2026, Advisory 09/2026 and the HSNS Act, 2025. The Tax Information Portal's latest visible notification remains 10/2026-Central Tax (Rate), dated 28-Oct; direct binary retrieval was not established. [CBIC-GST](https://cbic-gst.gov.in/) · [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/).
- **GST Council:** the latest substantive catalogue item remains the 57th Meeting recommendations dated 8-Oct-2026. These recommendations are nonbinding until implemented through operative instruments. [Official press-release catalogue](https://gstcouncil.gov.in/press-release).
- **DGTR / Customs trade remedies:** eight 11–12 Nov procedural releases were already present in the live queue (four dated 12-Nov and four dated 11-Nov). They include PUC/PCN and questionnaire-deadline notices and an interested-party list; they do not themselves impose duties. DGTR's website policy requires prior written permission before reproducing its material, so these remain permission-gated and were not downloaded. [Official DGTR listing](https://www.dgtr.gov.in/en).
- **eGazette:** the 13-Nov index item inspected concerns an MHA declaration, not tax; 12-Nov BIS, Communications and Ports items are outside scope. No tax instrument identity or PDF was established. The search index responded, but direct page/binary opening was unavailable. [eGazette](https://egazette.gov.in/).
- **Courts and tribunals:** no new substantive tax decision body was verified. ITAT's visible 13-Nov Cuttack cause list and 11-Nov Mumbai pronouncement list are listings, not signed decision bodies. GSTAT's homepage reports e-Journal decisions through 31-Aug-2026; no newer order body was verified. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted. [ITAT notice board](https://itat.gov.in/judicial/notice_board) · [GSTAT](https://www.gstat.gov.in/) · [Supreme Court](https://www.sci.gov.in/).

## Live repository state

- **main:** `0f4219804ec38b32f6e242337562ca30bebb8f84`; recursive tree `dda0c132ff9dcb79944453c6e68a2cd096aead12` with 4,363 entries.
- **Queue:** 902 records / 902 unique / 0 duplicates; 352 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 with no direct or candidate PDF URL. The eight recent DGTR records are already queued; no new IDs were added.
- **Manifest:** 2714 records / 2712 unique IDs / 2 duplicate IDs; 2713 downloaded-status; 1 pending identity; 2703 PDF records. Manifest-declared total bytes: **1,819,848,171**; PDF-path declared bytes: **1,814,582,371**. Explicit structured media-verification records: 33, recording 36,369,157 actual bytes. These are manifest claims/recorded prior checks, not a fresh archive-wide binary rehash.
- **PDF tree/LFS crosswalk:** 2724 PDF paths; 2457 LFS pointer-text paths (322,010 Git bytes); 2436 manifest-matched pointer paths; 21 unmanifested pointer paths; 267 ordinary-Git PDF files (258,143,183 Git bytes). All 2703 manifest PDF paths exist in the current tree. No archive-wide LFS payload rehash was performed. Pointer-text size is not LFS payload size.
- **New media this run:** **0 verified PDFs; 0 actual LFS payload bytes uploaded.** The latest manifest collector summary is timestamped 2026-11-13T09:20:58Z and records 0 attempts, 0 item-level failures, 0 new files and 0 bytes archived; 784 permission skips and 9 item cooldown skips. This summary predates the latest Actions failure.
- **Protected notifications:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and are absent from the queue. Their live LFS pointer OIDs and sizes match their manifest SHA-256/byte-count records; neither was requeued or rematerialized in this pass.
- **GitHub Actions:** [run #939](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963) failed before visible steps. The job has no step list and log retrieval returned HTTP 404 `BlobNotFound`; no collector execution or runner-side host probe is evidenced. The exact platform cause is not exposed. The workflow YAML still schedules hourly at `21 * * * *` UTC and orders discovery before ingestion.

## Source reachability and blockers

Web-only observations: `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `dgtr.gov.in`, `gstat.gov.in` and the eGazette search index responded. These are **not** GitHub Actions runner reachability tests. No runner host can be marked working in this pass because Actions #939 never reached a step.

- `egazette.gov.in`: prior runner `SSL: CERTIFICATE_VERIFY_FAILED`; direct page/binary unavailable in this pass. Keep candidates pending; do not weaken TLS.
- `taxinformation.cbic.gov.in`: direct open timed out/search surface only; prior runner issuer-chain TLS failure/502.
- `gstat.gov.in`: homepage responded; prior runner strict-TLS chain failure remains untested.
- `www.incometaxindia.gov.in`: active HTTP 403 cooldown through **2026-11-13 20:19:55 UTC** after 11 failures; do not retry before expiry. This is separate from the responsive e-Filing host `www.incometax.gov.in`.
- `cestat.gov.in`: CAPTCHA gate; no bypass.
- `mea.gov.in`: treaty database prior 403; no new treaty/protocol verified.
- DGTR reproduction remains permission-gated; direct links are not a blanket reproduction licence.

## Historical backfill recheck

- The existing queue already contains separate candidates for the original as-enacted Income-tax Act, 1961 and for the official India Code consolidated copy. The official [India Code PDF](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf) identifies Act 43 of 1961 but includes later amendment footnotes through at least Act 7 of 2019 and says it is subject to Department verification. It is a consolidated amended text, **not** the original as-enacted Gazette text; no raw binary, first-page parser validation, byte count, SHA-256 or rights clearance was performed.
- The existing Finance Act, 2010 candidate remains unresolved. The official India Code-hosted `noti_cst_act_2010.pdf` is only a Central Sales Tax amendment extract (Finance Act, 2010 sections 78–79), not the complete enacted Finance Act. Do not substitute it for Act No. 14 of 2010. The queue already contains the original Finance Act candidate; no new historical ID was added.
- Highest-value remaining gaps: original Income-tax Act, 1961 and amendment/commencement history; Finance Act, 2010 and 2009–2014 annual series; Income-tax Act, 2025 version/commencement history; complete Income-tax Rules 1962/2026 amendment and corrigendum chains; consolidated GST Acts and post-2017 amendments/CBIC instruments; DTAA/TIEA/MoU treaty texts and protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; annual forms/schemas/validation rules; 278 last-known search-index gaps (not recomputed); 21 unmanifested LFS pointer paths and archive-wide payload rehash.

**No completeness claim.** No queue or manifest mutation was made. This run records source discovery and live-state evidence only.

## Live blob identifiers at run start

- main: `0f4219804ec38b32f6e242337562ca30bebb8f84`
- `research/download-queue.json`: `140f1cfac8942910f0bffa372668e2388438b29c`
- `research/download-manifest.json`: `e0abfc0361e46f32c2a6b66a4c31bdf01b5a2ec7`
- `research/source-registry.json`: `18247a7acde49f75bc5bfe3a6065e18ce1d54734`
- `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

Full machine-readable observations: [source-check addendum](../../source-registry-addenda/2026-11-13-101802Z-live-first-official-source-check.json).
