# 13 November 2026 16:14 UTC — live-first official release and Actions audit

## Executive delta

- New binding Indian tax instruments verified in the 14:20:18–16:14:30 UTC window: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New official DGTR SETU listing-only customs trade-remedy procedural notices discovered: **4**. These are not operative duty-imposition instruments. Their exact PDF URLs were not exposed on the current case pages and DGTR's policy requires prior email permission before reproduction. They were **not** archived.
- New PDFs verified by this run: **0**. Actual LFS payload bytes added: **0**. Collector download attempts/failures: **0 / 0** because the Actions runner did not reach workflow steps.
- The four candidate queue additions were prepared, but the authenticated GitHub Contents API update returned an HTTP/2 transport error. A fresh read confirmed that `main` and `research/download-queue.json` did not change. The four records are therefore **discovered but not queued**.

## Live repository snapshot at start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main/tree SHA: `3548ee2184e9cf36eafa6206476418f7a74e212d`.
- Blob SHAs:
  - `research/download-queue.json`: `84d7e3745a8a260de59e727617b63e79bee9fddb`
  - `research/download-manifest.json`: `c1c08e7933731bd79f5a74445d102f06d4831bd5`
  - `research/source-registry.json`: `2b4f4e316c3d1de494c2f96999b4d62bf1341e05`
  - `research/COVERAGE.md`: `695ec61a496ff0af4f5075158afa2d723d9e2cd7`
  - `research/backfill-plan.md`: `93861183e146471469078cb1f75cb525ee35fea2`
  - `research/LATEST.md`: `51c1c7be3e8266e434c99cb2a6a894a93dd39fb0`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## Queue and manifest

- Queue: **905 records / 905 unique IDs / 0 duplicate IDs**.
- Queue URL counts from a live document recount: **355 direct PDF URLs**, **58 candidate PDF URLs** (53 candidate-only), and **497 with neither direct nor candidate PDF URL**. A stale top-level `queue_without_any_pdf_url_count` alias says 496; the nested integrity recount says 497. The queue also reports 550 records without a direct PDF URL. This counter inconsistency remains unresolved because the queue update did not commit.
- Manifest: **2,714 records / 2,712 unique document IDs / 2,713 downloaded-status / 1 pending identity verification**; 2,703 PDF-path records.
- Manifest-declared total: **1,819,848,171 bytes**; downloaded-status records declare **1,819,026,303 bytes**; the pending record declares **821,868 bytes**. These are manifest declarations, not fresh payload rehashes.
- Latest manifest ingestion summary (15:35:06 UTC): 905 queued, **0 attempted**, **0 new files**, **0 bytes downloaded/archived**, **0 failures**, 787 permission skips, 9 item retry-cooldown skips, and one manual source cooldown skip for `www.incometaxindia.gov.in`. No collector retrieval was performed by that summary.
- Tree: 4,367 entries and 2,724 PDF-named paths. There are 2,457 pointer-sized PDF blobs (322,010 bytes of pointer text); 2,436 are matched to manifest records. The remaining 21 are one unmanifested official Finance Act 2025 path plus 20 sample paths. 267 ordinary-Git PDF blobs total 258,143,183 bytes. The manifest declares 1,556,439,188 bytes for matched LFS payloads. Pointer-text bytes are not payload bytes; the full LFS payload hash audit was **not** performed.
- The unmanifested Finance Act 2025 path remains a 132-byte pointer declaring 1,280,178 payload bytes. Its association, PDF binary, first-page identity and manifest record remain unresolved.

## Protected notifications

- CBDT Notification 121/2026 remains `downloaded`: 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. Its current pointer is 131 bytes and declares the same payload size/OID.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`: 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Its current pointer is 131 bytes and declares the same payload size/OID.
- Neither was requeued. This pass verified their manifest-to-pointer OID/size correspondence, not a fresh full-payload download or rehash.

## New official listing leads — metadata only

All four are on the official [SETU Notifications listing](https://setu.dgtr.gov.in/Notifications). They must remain clearly classified as procedural trade-remedy notices, not operative tax/duty instruments:

1. **AD/OI/055/2026**, Internally Grooved Copper Tubes and Pipes — extension/clarification row published **13-Nov-2026**. [DGTR case page](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-internally-grooved-copper-tubes). The case page currently exposes the earlier 12-Nov letter, not the separate 13-Nov row.
2. **AD/SSR/011/2026**, Toluene Di-Isocyanate — extension/clarification row published **13-Nov-2026**. [DGTR case page](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-toluene-diisocyanate-tdi). The case page exposes the earlier 12-Nov letter, not the separate 13-Nov row.
3. **AD/OI/079/2026**, Aluminium Extrusion Profiles — post-initiation intimation row published **11-Nov-2026**. [DGTR case page](https://www.dgtr.gov.in/en/anti-dumping-cases/suo-moto-anti-dumping-investigation-concerning-imports-aluminium-extrusion). The case page currently exposes the 09-Nov initiation notification only.
4. **AD/OI/063/2026**, Isopropyl Alcohol — extension/clarification row published **12-Nov-2026**. [DGTR case page](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-isopropyl-alcohol-european-union). The case page currently exposes the earlier 06-Nov letter only.

Exact new PDF URLs, document dates and revised deadlines were not established. Do not reuse earlier case PDFs or infer legal effect. DGTR's [website policy](https://www.dgtr.gov.in/en/website-policy) requires prior email permission for reproduction; direct linking is permitted. The 14-Nov and 15-Nov SETU rows are future-dated relative to this check and were excluded.

Three DGTR e-mail-update PDFs for Acetone, Hot Rolled Flat Products and Phenol dated 13-Nov, plus the 12-Nov IGT/TDI letters and Rock Breaker interested-party list, were already represented in the live queue with reproduction-permission gating. They were not re-added.

## Official source checks

| Official source | Result in this pass |
|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Responded. Latest dated items visible: Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov), already represented/downloaded. The 27-Oct Seventh Amendment Rules entry is a proposal, not enacted law. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Responded. Visible HSNS notification/advisory series already represented; no new instrument identified. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/content-page/explore-circulars) | Direct catalogue open timed out. Circulars 265/11/2026-GST and 266/12/2026-GST remain metadata-only candidates; no binary identity was verified. |
| [GST Council What's New](https://www.gstcouncil.gov.in/what-s-new) | Responded. 57th Meeting recommendations and FAQs dated 08-Oct remain latest visible substantive release; recommendations are nonbinding until implemented by operative instruments. |
| [DGTR](https://dgtr.gov.in/en) and [SETU](https://setu.dgtr.gov.in/Notifications) | Responded. Four new SETU rows recorded above; exact PDFs unresolved and reproduction permission required. |
| [eGazette](https://egazette.gov.in/) | Search-index results responded through 12-Nov; visible latest Extraordinary Gazette entries were Road Transport and Highways items. The 10-Nov Ministry of Finance auction was not a tax instrument. Direct open timed out; prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Responded. Latest visible order was Rita Tikku v State of Haryana (05-Nov; uploaded 12-Nov); no tax nexus established. |
| [ITAT notice board](https://itat.gov.in/judicial/notice_board) | Search index exposed 13-Nov pronouncement/cause lists. Direct page open timed out; no individual substantive order body was verified. Lists were not classified as judgments. |
| [India Code](https://www.indiacode.gov.in/) | Direct open not accessible through the web reader; no new Act or amendment verified. |
| [MEA treaty database](https://www.mea.gov.in/treaty.htm) | HTTP 403; no new DTAA/TIEA/protocol verified. |

These are web-reader observations, **not** runner-reachability tests. The Actions runner could not be tested.

## GitHub Actions execution

- Latest observed workflow run: [#939](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963), schedule event, head SHA `0f4219804ec38b32f6e242337562ca30bebb8f84`.
- Authorized rerun attempt **7** completed with failure before visible steps. Job `132004347369` had **0 visible steps**; log retrieval returned HTTP 404 `BlobNotFound`; no artifacts were available.
- No runner-side source probes, queue discovery script, PDF downloads, LFS uploads or collector attempts occurred. Exact infrastructure root cause is not exposed by the available job metadata.
- The workflow YAML still declares `cron: '21 * * * *'` UTC and `workflow_dispatch`. The workflow-enabled state was not directly exposed by the available API surface; no disable/pause action was taken.
- The queue update attempt in this orchestration returned an HTTP/2 transport error. A subsequent live read confirmed the main SHA and queue blob SHA were unchanged, so the four SETU candidates above are **not in the queue** yet.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and a complete amendment-by-amendment history; complete original text, commencement and version history for the Income-tax Act, 2025.
2. Finance Acts, Finance Bills and memoranda by year, with enacted Acts separated from Bills and explanatory material; the unmanifested Finance Act 2025 pointer still needs identity/hash/manifest reconciliation.
3. Income-tax Rules, 1962 and 2026, all amending notifications and corrigenda; annual forms, instructions, FAQs, schemas and validation rules.
4. CGST/IGST/UTGST and Compensation Acts with post-2017 amendments; CBIC notifications, circulars, instructions and orders; annual GST forms/guides/schema/validation materials.
5. DTAAs/TIEAs/protocols/MoUs and their amendment histories; MEA direct access remains 403.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decision bodies. ITAT is presently exposing lists rather than individual order bodies; CESTAT has a prior CAPTCHA gate; GSTAT has a prior strict-TLS failure. Supreme Court viewer shells and some court terms/PDF routes remain unresolved.
7. Historical source-year catalogues before 2024 remain unreconciled by subject. No full-coverage claim is warranted.

## Run conclusion

New official tax-law instruments: **0**. New substantive tax judgment bodies: **0**. New verified PDFs: **0**. Actual LFS bytes added: **0**. Collector attempts/failures: **0 / 0** (collector not executed). Four new DGTR listing-only procedural leads discovered but not queued because the queue write did not commit. Historical coverage remains incomplete.
