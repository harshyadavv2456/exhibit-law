# NeuroTrom AI Tax-Law Collector — live-first discovery and Actions runner checkpoint

**Checked:** 23 November 2026, approximately 00:12 IST (2026-11-22T18:42:45Z)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `af4e873cfdd2ca44ade55313806b8733fbe208c5`  
**Source-registry addendum commit:** `6ef345d649214050f2c48400b43d45f84f5c10d6`

## Executive delta

- **New official tax-law publications verified since the 22-Nov 22:45 IST checkpoint: 0.** No new dated tax-law instrument or substantive tax judgment was verified in the bounded source checks.
- **Existing queued candidates enriched from official text extraction: 2** — CBIC Notification No. 94/2026-Customs (N.T.), Gazette 278058, and Notification No. 37/2026-Customs, Gazette 278098. Both were already queued; neither was duplicated.
- **New queue candidates added: 0.** The 20-Nov Gazette candidates 278085 and 278098 were already represented in the queue from the previous checkpoint. Circular 48/2026-Customs remains an unverified secondary-source lead pending accessible official CBIC content.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0.** Web-reader text extraction is not a raw PDF download and does not satisfy the archive-validation requirements.
- **Collector attempts / document retrieval failures: 0 / 0.** Actions run #1005 failed twice before any step ran; no collector execution is evidenced.
- The source-registry JSON, queue and manifest were re-fetched by live blob SHA and size. The large queue/manifest/source-registry contents were blank in the connected reader, so their counts below are explicitly the latest parsed snapshot, not a new parse.

## Official release discovery

### Existing candidates now identity-enriched

1. **CBIC Notification No. 94/2026-Customs (N.T.) — Gazette ID CG-DL-E-19112026-278058; S.O. 6293(E); dated 19-Nov-2026.** The official eGazette PDF text extraction identifies the Ministry of Finance / Department of Revenue / CBIC, the notification number, S.O. number and date. It is made under section 14(2) of the Customs Act, 1962 and substitutes Tables 1, 2 and 3 of Notification No. 36/2001-Customs (N.T.). It takes effect on **20-Nov-2026**. Official PDF: https://egazette.gov.in/WriteReadData/2026/278058.pdf. The text layer and first-page identity were parsed, but no raw binary was downloaded; final redirect, `%PDF-` signature, actual byte count, SHA-256 and LFS pointer remain unverified. **Already queued; not archived.**

2. **CBIC Notification No. 37/2026-Customs — Gazette ID CG-DL-E-20112026-278098; S.O. 6337(E); dated 20-Nov-2026.** The official eGazette PDF text extraction identifies the Ministry of Finance / Department of Revenue / CBIC and the instrument. It is made under section 25(1) of the Customs Act, 1962 and grants a conditional customs / integrated-tax exemption for qualifying natural cut and polished diamonds imported under the Diamond Imprest Authorisation scheme. Clause 3 states commencement from publication in the Official Gazette, i.e. **20-Nov-2026**. Official PDF: https://egazette.gov.in/WriteReadData/2026/278098.pdf. The text layer and first-page identity were parsed, but no raw binary was downloaded; final redirect, `%PDF-` signature, actual byte count, SHA-256 and LFS pointer remain unverified. **Already queued; not archived.**

### Pending / secondary-only leads

- **CBIC Notification No. 95/2026-Customs (N.T.) — claimed Gazette ID CG-DL-E-20112026-278085, S.O. 6328(E), dated 20-Nov-2026.** A third-party Gazette catalogue describes a section 7 Customs Act amendment concerning the Dharchula / Chharchhum land customs route. The official direct PDF could not be opened in this pass, and the exact instrument identity has not been independently verified from official-host content. The item remains an existing identity-pending queue candidate. The third-party page is a discovery lead only; no third-party media or text was archived and no legal classification was promoted from it.

- **CBIC Circular No. 48/2026-Customs, claimed dated 20-Nov-2026, F. No. 450/73/2024-Cus IV.** A third-party page reports that it concerns implementation of the Diamond Imprest Authorisation scheme and refers to Notification 37/2026-Customs. A candidate official CBIC endpoint already recorded in the previous source addendum, https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars, timed out. The official body was not independently retrieved; it is not counted as a verified official publication in this pass and was not added to the queue.

- **CESTAT procedural notice, uploaded 20-Nov-2026:** the official notice index lists an adjournment of all Division Bench matters scheduled for 23–27 November. The attachment https://cestat.gov.in/openfile/2/10342 timed out. This is a procedural notice, not a substantive judgment, and was not prioritized ahead of substantive orders.

## Court and tribunal checks

- **Supreme Court:** the official Latest Orders page still shows the same tax/revenue-related order listings uploaded 21-Nov-2026, with order dates 17–20-Nov. The twelve previously persisted tax/revenue candidates remain listing metadata only; no new signed order body or direct PDF was verified.
- **Delhi High Court:** the official latest-judgments page responded with judgment dates through 21-Nov. No tax matter was identifiable among the newest entries. An older CUSAA 132/2022 entry dated 06-Nov is outside this window.
- **ITAT:** the official search surface still showed 20-Nov pronouncement/cause lists and a 21-Nov WebEx notice; no signed individual tax-order body was verified. Direct notice-board retrieval timed out.
- **CESTAT:** the official notice index responded; the new 20-Nov procedural notice attachment timed out. The CESTAT home page still reports last updated 14-Oct-2026.
- **GSTAT:** the official announcements page responded; the E-Journal announcement still reports judgments through 31-Aug-2026. No newer judgment body was identified.
- **MEA treaty catalogue:** not rechecked in this short interval; no new treaty/protocol claim is made.

## Official-source availability

| Official host | Observation in this pass | Runner status |
|---|---|---|
| `www.incometax.gov.in` | Latest News page responded; latest dated statutory cards remain Notification 141/2026 (posted 06-Nov) and 139/2026 (posted 03-Nov). The 27-Oct Seventh Amendment Rules card is a proposal, not enacted Rules. | Not tested; no runner |
| `egazette.gov.in` | Homepage timed out. Official PDF text extraction worked for 278058 and 278098; direct 278085 retrieval remained inaccessible. | Not tested; prior runner TLS certificate failure remains unresolved |
| `taxinformation.cbic.gov.in` | Direct portal and candidate PDF endpoints returned 502/timeouts. | Not tested; no runner |
| `www.sci.gov.in` | Latest Orders page responded; latest visible tax/revenue uploads remain 21-Nov. | Not tested; no runner |
| `www.delhihighcourt.nic.in` | Latest judgments page responded. | Not tested; no runner |
| `cis.cestat.gov.in` / `cestat.gov.in` | Notice index responded; attachment timed out. | Not tested; no runner |
| `itat.gov.in` | Direct notice-board retrieval timed out; search surface showed 20-Nov lists. | Not tested; no runner |
| `gstat.gov.in` | Official announcements page responded; E-Journal coverage still through 31-Aug. | Not tested; no runner |

Web-reader reachability is not a GitHub Actions runner test. TLS verification was not weakened.

## Live repository state

- **Main at start:** `af4e873cfdd2ca44ade55313806b8733fbe208c5`; Git tree SHA from the commit object: `49a401dbc63d1d39243ab7def7d5a80b2e3f43d9`.
- **Recursive tree:** 4,468 entries; 2,726 PDF paths; 2,459 pointer-sized PDF blobs (322,272 Git bytes); 267 ordinary Git PDF blobs (258,143,183 Git bytes). These are Git tree/blob metrics, not LFS payload totals.
- **Queue:** live blob `55bbfe9a57a72e90191f09f8208aa02da95f9ea4`, 3,975,939 bytes. Last fully parsed count: **1,037 records / 1,037 unique / 0 duplicate IDs** (22-Nov 22:20 IST). Blob SHA and size are unchanged; full content was not parsed again.
- **Manifest:** live blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes. Last fully parsed count: **2,716 records / 2,714 unique / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 manifest-declared bytes**. Blob SHA and size are unchanged; full content was not parsed again. These remain manifest claims, not a fresh payload audit.
- **Source registry:** live blob `e31f6e207f5636cdde82376f8b139c5f5766ab60`, 3,543,729 bytes; content was not returned by the connected reader. A separate source-registry addendum was committed instead.
- **Protected records:** Notification 121/2026 pointer text still declares SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278; Notification 3 of 2026 pointer text still declares SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515. Both pointer OIDs/sizes were re-fetched and match prior values. The underlying payloads were not rehashed; neither record was requeued.
- **Media delta:** 0 new verified PDF binaries; 0 actual LFS payload bytes added. LFS pointer-text Git bytes must not be reported as payload bytes.

## Actions and runner blocker

- Workflow file `.github/workflows/ingest-official-pdfs.yml` remains at blob `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. It declares hourly cron `21 * * * *` UTC and performs eGazette / official-portal / Supreme Court discovery before historical queue expansion, metadata reconciliation, priority LFS verification and ingestion.
- Latest observed run [#1005](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45055914272) was **event `workflow_dispatch`, not a scheduled event**. Attempt 1 failed before any step. One normal authenticated failed-job rerun was accepted; attempt 2 also failed before any step. Job `137312698748` returned `steps: null`; authorized log retrieval returned 404 `BlobNotFound`. The precise underlying pre-run infrastructure cause is unavailable.
- The latest observed scheduled run remains [#1004](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45038291084), attempt 3, which also failed before runner execution. No newer scheduled event was present in the current first-page run list. The workflow enabled-state API flag is not exposed by the connected reader; the cron declaration remains, but hourly scheduled firing after #1004 is not independently confirmed.
- No collector step ran: **collector attempts 0; collector failures 0; infrastructure workflow attempts failed before steps 2**. No further rerun was issued in this pass.

## Historical coverage status

No subject/year catalogue family was reconciled in this pass. Historical backfill remains incomplete. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain.
2. Original Income-tax Rules, 1962, including S.O. 969(E), and amending notifications/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Income-tax Act, 2025 as-enacted text, commencement/transition history and Income-tax Rules, 2026 versions.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 Rules, CBIC notifications, circulars, orders and corrigenda.
6. Treaty/protocol texts and entry-into-force/effective-date histories.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointers, unmanifested legacy media and the pending Titanium Dioxide Gazette identity.

No catalogue-completeness claim is made.

## Repository writes

- Created source-registry addendum: `research/source-registry-addenda/2026-11-22T1842Z-live-first-source-check.json`.
- No queue or manifest write was made because their oversized content could not be safely parsed for an idempotent mutation.
- No PDF or LFS media write was attempted.
- No empty/cosmetic commit was created.
