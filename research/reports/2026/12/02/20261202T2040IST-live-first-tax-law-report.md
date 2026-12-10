# NeuroTrom Tax-Law Collector — live-first check
**Checkpoint:** 2 December 2026, 20:40 IST (15:10 UTC)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`

## New official releases and candidate triage

- **No tax-specific Gazette publication dated 2-Dec-2026 was verified** in the official recent-upload listings checked. The latest tax-relevant Ministry of Finance Gazette entries surfaced were dated **1-Dec-2026**.
- Re-verified six 1-Dec Gazette candidates previously surfaced in the 01:37 IST shard but **still absent from the canonical queue**: (1) Gazette 278355, CBDT corrigendum to G.S.R. 1016(E), secondary transcript identifies G.S.R. 1022(E)/Notification 160/2026 and says Notification 155/2026 is null and void; (2) 278347, Income-tax (Tenth Amendment) Rules, 2026, G.S.R. 1020(E); (3) 278344, Notification 159/2026, S.O. 6507(E), Statue of Unity Authority under Schedule VII; (4) 278345, S.O. 6506(E), Statue of Unity Authority under the 1961 Act saving provisions; (5) 278349, Notification 31/2026-Customs (ADD), G.S.R. 1023(E), aluminium flat-rolled products from China; (6) 278352, Notification 38/2026-Customs, G.S.R. 1021(E), fish harvested beyond territorial waters Rules (secondary transcript states commencement 1-Jan-2027).
- One new Supreme Court GST order-listing surfaced on the official Latest Orders page: **Assistant Commissioner of State Tax, Ballygunge Charge v. Suncraft Energy Pvt. Ltd.**, Diary 12168/2024, order date 25-Nov-2026, uploaded 2-Dec-2026 10:19:57 IST. Signed order body, disposition and ratio not verified.
- **P.I. Polymers v. Commercial Tax Officer**, Diary 52894/2026, is already in the live queue; not duplicated.
- Metadata shard staged: `download-queue-addenda/2026-12-02/20261202T2040IST-tax-law-new-release-triage.json`, commit `d99e2cade8e929f5cd1152fb8d54fe67a6901aa5`. It is explicitly `merge_on_main:false`; canonical queue additions **0**. The shard is not a substitute for queue ingestion and no PDF is claimed.

## Media / ingestion delta

- This check performed **0** new download attempts and archived **0** new PDFs.
- Since the last documented scheduled checkpoint (#1047), collector commit [e37787e](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/e37787e5cf002c1c37bfb57f591841f2930d5942) added **Notification 153/2026** from the official Income Tax portal: strict-TLS retrieval, PDF signature/first-page identity verified, **219,317 bytes**, SHA-256 `9cd6529b7e3b0c6a79bba2a27672f94d1039225b60699ceea6f2d1733c503aad`. The live LFS pointer matches that OID and size. Workflow commit records the actual archived bytes; this check did not independently download the LFS payload.
- Latest live manifest `last_run_summary` is **2026-12-02T13:59:49Z**: 0 attempts, 0 new files, 0 bytes downloaded/archived, 0 failures; queue 1,095; 958 permission skips; 5 item retry-cooldown skips; 1 source cooldown skip; 1 manual cooldown skip. This is manifest summary evidence, not an Actions conclusion.
- The earlier scheduled run [#1047](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46748383309) completed successfully with no-progress ingestion: 0 new PDFs/bytes, 33 existing LFS objects (36,369,157 bytes) re-downloaded and verified, not uploaded. Current run ID/URL corresponding to the 13:59Z manifest summary was not exposed by the available Actions connector.

## Live repository state

- Main SHA at check start: `d69bc9b50853cbd209fd39666f84a2dbc8127cb1`; main advanced by the candidate-shard commit above.
- Queue blob SHA: `035ebcc2bfa6638166b3231884af6fa5625c42d5` (4,758,051 bytes); live queue: **1,095 entries**. Queue body was parsed from the authenticated live fetch.
- Manifest blob SHA: `64b0f9c8cd907adf435838371f230c8b3bd442db` (5,279,282 bytes); **2,717 records / 2,715 unique document IDs / 2 duplicate IDs; 2,716 downloaded-status / 1 pending**.
- Manifest-declared byte sum: **1,820,888,611 bytes** across records; downloaded-status declared bytes also 1,820,888,611. Distinct-content SHA sum: **1,729,373,330 bytes**. These are manifest declarations, not a complete fresh LFS payload audit.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded with their existing SHA-256 values and sizes; not requeued.

## Source hosts / blockers

- **Income Tax portal:** runner successfully fetched Notification 153/2026 with strict TLS and verified identity. Notification 155/2026 failed first-page identity; do not treat it as archived or operative without resolving the 1-Dec corrigendum.
- **eGazette:** official listing accessible. Earlier runner attempts for Gazette PDFs 278098 and 278058 returned media but failed required first-page identity groups; item cooldowns currently skip eGazette candidates. Prior certificate failures remain; TLS verification was not disabled.
- **Supreme Court:** official Latest Orders listing accessible; Suncraft order body/PDF URL unresolved. Current manifest records SCI item retry cooldown skips; no runner probe in this check.
- **CBIC Tax Information portal:** visible in web check; latest dated portal entry remains 28-Oct-2026. No runner-side CBIC binary test in this check.
- **MCA:** HTTP 403; cooldown through 2026-12-03T09:32:12Z. `www.incometaxindia.gov.in` manual cooldown through 2026-12-03T09:31:16Z after 11 prior HTTP 403 failures. `www.naa.gov.in` and a prior SCI endpoint returned non-PDF content for specific candidates.

## Historical coverage

Catalogue families reconciled this check: **0**. Highest-value gaps remain as-enacted Income-tax Acts 1961/2025 and amendment/effective-date chains; Rules 1962/2026 and corrigenda; year-wise Finance Acts/Bills/memoranda; post-2017 GST/CBIC legislation and instruments; treaties/protocols; annual forms/schemas/validation; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/hash reconciliation. Coverage remains incomplete.

Sources checked: [official eGazette](https://egazette.gov.in/), [SCI Latest Orders](https://www.sci.gov.in/latest-orders/), [Income Tax e-Filing](https://www.incometax.gov.in/iec/foportal/), [CBIC Tax Information](https://taxinformation.cbic.gov.in/). Gazette item identities above are cross-checked with secondary transcriptions linked in the metadata shard; those are discovery aids, not official archive media.
