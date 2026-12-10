# Live-first tax-order and UTGST commencement reconciliation

**Run time:** 5 November 2026, 17:05:23 UTC / 22:35:23 IST  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Initial main SHA:** `a13f3992e811d45e0c578909c9f40a275bcaad76`  
**Initial recursive tree SHA:** `530ba49c6e6312c3218acfdb12d852d3cb54a8f8`  
**Queue update commit:** `f29e0db99adcc1b1d6a34f081eea3217193e0dca`

## Executive delta

- New primary-verified statutory instruments since the previous runner check: **0**.
- New substantive judgment bodies: **0**.
- New queue IDs: **0**.
- Existing queue metadata enriched: **2** (Arjun Flour Mills recent-case priority; UTGST original-text candidate's phased commencement reference).
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Download attempts in the latest Actions run inspected: **0**; failures: **0**.
- Historical progress: phased UTGST commencement dates were reconciled against the official India Code consolidated Act; the two commencement notifications were already archived.

## 1. Official publication discovery

The discovery window begins at the previous runner discovery summary, **2026-11-05 16:38:03 UTC**, and ends at **17:05:23 UTC**.

### Income Tax / CBDT

The Income Tax Department's latest dated news item remains 3 November 2026; Notification 139/2026 (G.S.R. 961(E), dated 30 October) is already archived. No newer CBDT instrument was verified in this interval.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The latest visible CBIC portal batch remains the 28 October 2026 rate-notification batch. No new 5 November notification, circular or order was primary-verified.

Official source: https://taxinformation.cbic.gov.in/

The 31 October 2026 Gazette issue 277559 is already represented by a downloaded manifest record. Actions #733 reverified the existing LFS object (see section 4). Secondary indexes report that the issue contains Notification 55/2026-Central Excise (G.S.R. 963(E)) and Notification 56/2026-Central Excise (G.S.R. 964(E)). **The manifest's existing first-page identity is only issue-level; constituent notification identity mapping remains pending.** No separate candidate was requeued, and no constituent is described as independently archived.

Official Gazette issue URL: https://egazette.gov.in/WriteReadData/2026/277559.pdf

### CBDT Notifications 140/2026 and 141/2026

Both candidates already exist in the live queue. No duplicate IDs were added. Their exact official eGazette PDF links remain pending binary retrieval under the active eGazette cooldown. No alternate official PDF endpoint was verified.

### Supreme Court / tax and customs orders

The official [Supreme Court Latest Orders page](https://www.sci.gov.in/latest-orders/) was checked. Seventeen in-scope tax, GST, customs and central-excise order-list candidates visible in the current listing were already present in the queue. No missing queue IDs were identified. These include:

- Principal Commissioner of Income Tax v. PowSol Advisoors Ltd. — Diary 52259/2024, order dated 5 November.
- Balamurugan Chemicals Pvt. Ltd. v. Commissioner of CCST and Central Excise — Diary 62361/2026, order dated 3 November.
- Airbus Group India Pvt. Ltd. v. Commissioner of Central Excise, Customs and Service Tax — Diary 33965/2026, order dated 5 November.
- Commissioner of Customs v. Face IT Systems LLP — Diary 36033/2026, order dated 5 November.
- Deputy Commissioner of Income Tax v. Naresh Aggarwal — Diary 61506/2026, order dated 5 November.
- SKG Metal Trading v. Commissioner, CGST — Diary 66074/2026, order dated 5 November.
- Commissioner of Customs v. Danish Impex — Diary 57371/2026, order dated 5 November.
- Joint Director, DGGI v. Smruti Wagh(d)hare — Diary 40402/2026, order dated 3 November.
- Commissioner of Customs, Ahmedabad v. Adani Enterprises — Diary 32471/2025, order dated 3 November.
- PCIT v. SVP South West Industries — Diary 57632/2026, order dated 3 November.
- Commissioner of Customs (Import) v. SLMG Beverages — Diary 20015/2025, order dated 3 November.
- De-Diamond Electric India v. Principal Commissioner of Customs (Import) — Diary 30593/2022, order dated 3 November.
- Jasvinder Kaur v. Commissioner of Customs — Diary 61547/2026, order dated 3 November.
- PCIT v. POSCO India — Diary 10278/2023, order dated 5 November.
- Om Siddh Vinayak Impex v. Commissioner of Customs — Diary 60425/2026, order dated 5 November.
- Mitsubishi Corporation v. Commissioner of Income Tax — Diary 32952/2011, order dated 29 October.
- Pushpa Rani v. ACIT — Diary 18165/2026, order dated 5 November.

The official viewer pages expose HTML shells rather than direct PDF binaries. These remain metadata-only queue records until a real official PDF is available and parsed.

### Arjun Flour Mills — recent judgment promoted

The Supreme Court's official homepage lists **Arjun Flour Mills v. State of Odisha Finance Department Secretary & Ors.**, Civil Appeal 8763/1994 with connected matters, judgment dated **4 November 2026**, uploaded at **20:21:38 IST**.

Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=718521994&from=latest_judgements_order&order_date=2026-11-04&type=j

The viewer returns an HTML Loading shell and does not expose a direct PDF. A secondary digest reports neutral citation **2026 INSC 1192**, a seven-judge Constitution Bench, and a sales-tax surcharge / pre-GST List II Entry 54 issue. That digest is used for discovery only, not as the legal text or classification authority.

Secondary discovery lead: https://nyayvidhan.in/judgments/arjun-flour-mills-v-state-of-odisha-surcharge-on-sales-tax-2026-insc-1192

The existing queue record was promoted from historical-backfill to recent-official-release and marked non-historical. Its document class remains pending; no holding has been imported from the secondary digest. The official judgment PDF must be obtained and identity-matched before legal classification or archival.

### GST Council / ITAT / CESTAT / GSTAT

- GST Council's latest identified press release remains the 57th meeting recommendations of 8 October; recommendations remain nonbinding until implemented through operative instruments. https://gstcouncil.gov.in/press-release
- ITAT's 5 November cause/pronouncement listings are procedural schedules, not individual judgment bodies. https://itat.gov.in/notice-board
- CESTAT case-law search remains CAPTCHA-gated; no bypass was attempted.
- GSTAT runner endpoints continue to fail strict TLS certificate verification; no certificate checks were disabled.

## 2. Historical backfill progress — UTGST commencement

The official India Code consolidated Union Territory Goods and Services Tax Act, 2017 (Act No. 14 of 2017) records the phased commencement under section 1(3):

| Instrument | Notification date | Sections commenced | Effective date |
|---|---|---|---|
| Notification No. 1/2017-Union Territory Tax, G.S.R. 616(E) | 21 June 2017 | 1–5, 17, 21, 22 | 22 June 2017 |
| Notification No. 3/2017-Union Territory Tax, G.S.R. 701(E) | 28 June 2017 | 6–16, 18–20, 23–26 | 1 July 2017 |

Official reference: https://www.indiacode.nic.in/bitstream/123456789/2252/1/A2017_14.pdf

Both notification PDFs are already downloaded in the manifest:
- `cbic-notfctn-1-utgst-english-29749aa4` — 251,178 bytes; SHA-256 `d0af6b8eb57acc49d04c7a71046628e26381f3361e6a7fac958adbd7a8a56dd7`; first-page identity matched to No. 1/2017; TLS verified.
- `cbic-notfctn-3-utgst-english-df39a37b` — 288,242 bytes; SHA-256 `8eb65b5f26554850e8b76f79882ed146a53c0d26f19b835bc976e1022bcacbc6`; first-page identity matched to No. 3/2017; TLS verified.

The original as-enacted UTGST Act PDF remains a separate unresolved gap. The consolidated text is not being substituted for the original.

A manifest-only metadata update was attempted twice to populate the publication/effective dates and section groups, but the GitHub connector returned `h2 protocol error: error reading a body from connection` both times. A fresh read confirmed that the manifest blob was unchanged and both `effective_date` fields remain blank. No further attempt was made in this run. No media hash, byte count or status was changed.

## 3. Live archive and queue state

### Manifest

| Metric | Live value |
|---|---:|
| Records | 2,705 |
| Downloaded | 2,704 |
| Pending identity verification | 1 |
| Total declared bytes | 1,815,294,397 |
| Downloaded-record declared bytes | 1,814,472,529 |
| Pending-record declared bytes | 821,868 |

The single pending record is Titanium Dioxide Gazette 277401, awaiting first-page identity verification.

### Queue

| Metric | Live value |
|---|---:|
| Candidate records | 412 |
| Unique IDs | 412 |
| Candidates with PDF URLs | 266 |
| Candidates without PDF URLs | 146 |
| Canonical UTF-8 bytes | 1,560,516 |
| Unicode code points | 1,559,038 |
| Duplicate IDs | 0 |

The queue's nested audit had been stale (414 records and 1,559,407 bytes) despite the live queue having 412 records. It was replaced with a fresh live measurement. The top-level `queue_character_count` remains a compatibility alias for UTF-8 bytes, as documented in `scripts/queue_io.py`.

### Recursive tree and manifest-path crosswalk

| Metric | Value |
|---|---:|
| Tree entries | 4,143 |
| PDF paths | 2,714 |
| Official PDF paths | 2,427 |
| Manifest PDF records | 2,694 |
| Missing manifest PDF paths | 0 |
| Unindexed official PDF paths | 0 |
| Unmanifested PDFs under samples/ | 20 |
| Pointer-sized PDF Git blobs | 2,447 |
| Raw Git PDF blobs | 267 |
| Raw Git PDF blob bytes | 258,143,183 |

This is a path crosswalk. Pointer-sized Git blobs are not counted as LFS payloads, and a full payload/hash reconciliation remains incomplete.

## 4. Actions and actual media

Latest inspected repository workflow run: [Actions #733](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42065974426)

- Conclusion: success.
- Runner discovery: 40 pages checked; 5 HTML index failures.
- New direct PDF candidates from that runner sweep: 0.
- Download attempts: 0.
- Failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 324.
- Source cooldown skips: 8 (eGazette and Income Tax legacy API).
- Per-item retry cooldown skips: 1 (Income Tax downloads host).
- Priority LFS verification: success.
- No media or manifest changes were committed by this run.

The existing Gazette issue 277559 was reverified as a real LFS payload:
- Actual payload: 1,294,625 bytes.
- SHA-256: `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572`.
- First-page identity: Gazette ID 277559 — issue-level only.
- Full-document constituent mapping for Notifications 55/2026 and 56/2026 remains pending.

The last new media addition remains Actions #719, Notification 139/2026: 320,031 actual LFS bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, matching 131-byte LFS pointer. [Actions #719](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42011933836)

## 5. Runner reachability and blockers

### Official hosts that responded during Actions #733

- `cbic-gst.gov.in`: homepage, sitemap and hierarchy pages.
- `courier.cbic.gov.in`: advisory and news pages.
- `gstcouncil.gov.in` and `www.gstcouncil.gov.in`: press releases and What's New.
- `dgtr.gov.in` and `setu.dgtr.gov.in`: investigation and notification pages.
- `www.incometax.gov.in`: contact, forms, downloads and new-download pages.
- `indiacode.gov.in`: root responded but exposed no links in this probe.

### Exact runner failures/skips

- GSTAT: four strict-TLS failures at `gstat.gov.in/announcements`, `/Whats-new`, `/explore-service` and `/orders`; error was `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`.
- CBIC HSN explorer: strict-TLS failure at `taxinformation.cbic.gov.in/explore-hsns-cess` with the same issuer-chain error.
- Income Tax headless API: not attempted; manual source cooldown active through **2026-11-06 01:38:15 UTC**.
- eGazette: source cooldown active through **2026-11-06 07:05:12 UTC**.
- CESTAT: CAPTCHA-gated; no bypass attempted.

No `curl -k`, TLS-verification bypass, CAPTCHA bypass, third-party archive mirror or LFS Contents-API write was used.

## 6. Repository state and write outcomes

Initial main SHA: `a13f3992e811d45e0c578909c9f40a275bcaad76`.

Successful queue update:
- Commit: `f29e0db99adcc1b1d6a34f081eea3217193e0dca`.
- Queue blob: `7fb99a8c03425e84998b9dcb592ee95e73270c00`.
- Queue size: 1,560,516 bytes.

Subsequent successful documentation commits:
- `research/LATEST.md`: `8709916fb426bc6963ca6d2f5d882cd4976bf7cd`.
- `research/backfill-plan.md`: `344ebb63375029f7adf1739cec7b581e092d69f0`.
- `research/COVERAGE.md`: `a6c96ac525936721e0e6ebac006c58bde15d3805`.

The source-registry update is still pending. The current source-registry blob continues to reference an older queue SHA and older checkpoint. The manifest update described in section 2 also remains pending after the connector's HTTP/2 body-read errors. The queue currently points to this report path, which is being created as part of this checkpoint.

The workflow YAML was not changed. It still declares `21 * * * *` UTC. The latest observed scheduled Actions run in the latest 100-run listing is #720 (11:05:56 UTC); no later scheduled event was observed. The workflow's independent enabled-state API flag was not exposed by the available GitHub connector.

The separate hourly automation remains enabled with no end date. No pause or cancellation was made.

## 7. Remaining high-value gaps

1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, with amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year; six 2009–2013 components remain rights-held.
4. Original/as-enacted GST Acts and amendments, including the UTGST original Act PDF.
5. CBIC notifications, circulars, customs and central-excise instruments; constituent mapping for Gazette 277559.
6. DTAA/TIEA/MoU treaty texts and protocol/effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash reconciliation and searchable case-law index.

No subject/year catalogue is declared complete.
