# NeuroTrom AI Tax-Law Collector — live-first discovery and case-law source audit

**Checked:** 2 November 2026, 01:08:30 UTC (06:38:30 IST)  
**Run-start main:** `81b10f0fbe8d70c4d46c4d7f823a724ef4fbb78b`  
**Root tree:** `cd8c413436ffc719f81b88a6311343cf1d27d422`  
**Manifest blob:** `da65a6c9e8bfc1dcdcf73136d6a99b257a304afb`  
**Queue blob:** `efb856027e341a2d0e9ce4fce25e8739c5ef7c6e`  
**Source-registry blob before update:** `d46cefa695640591d24857dfeef0e5a14c2a2733`

## Executive result

- New unrepresented, primary-verified tax-law publications: **0**.
- New queue candidates: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes uploaded: **0**.
- Current live queue: **306 unique candidates**, no duplicate IDs.
- The official Gazette listing candidate 277574 (dated 1-Nov-2026) was already in the queue; no direct PDF URL was guessed.
- A CESTAT search-index/live-page conflict was investigated. It was not promoted to a judgment candidate because the live official case pages still report Pending and the final-order search requires CAPTCHA.

## Live manifest and full tree reconciliation

The complete manifest was retrieved through the Git blob API and parsed; this is a fresh count, not a carried-forward estimate.

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,80,90,49,686 |
| Downloaded PDF-path bytes | 1,80,82,27,818 |
| Total declared bytes | 1,81,43,15,486 |
| Queue candidates | 306 |

Manifest last updated: `2026-11-02T00:43:41Z`.

A fresh recursive tree/manifest path crosswalk passed:

- Tree entries: **4,041** (not truncated).
- PDF paths in tree: **2,712**.
- Manifest PDF paths: **2,692**.
- Missing manifest paths: **0**.
- Extra PDF paths: **20**, all sample/fixture files.
- Unmanifested non-sample PDFs: **0**.

Queue composition: 204 historical-reference flags; 185 historical-priority records; 226 in their union; 65 records with a recent-release priority and 3 new-release-triage records.

## New-release discovery

### eGazette

Actions #627 parsed four official Recent Uploads rows and found no new eligible candidate. Gazette `CG-DL-E-01112026-277574` dated 1-Nov-2026 remains the already-queued listing-only lead. Its exact direct PDF URL, full instrument identity, effective date and binary remain unresolved. Do not guess the numeric PDF path or promote secondary reports of Notification 90/2026-Customs (N.T.) / G.S.R. 965(E).

Official catalogue: https://egazette.gov.in/RecentUploads.aspx?Category=1

### Income Tax

The official e-Filing homepage/latest-news page still shows 27-Oct-2026 as its latest dated tax update. Notification 137/2026 (Seventh Amendment Rules, Rule 281A/Form 173A) is already archived. FADS 2026 Form 1/Form 3 availability and manuals are HTML guidance/operational updates, not newly promulgated PDF instruments.

Official page: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC and GST Council

- CBIC Tax Information Portal's latest visible circulars remain 256/02/2026-GST (25-Jul-2026) and 255/01/2026-GST (25-Jun-2026). Circulars 257–266 and related notifications remain queued for primary retrieval.
- CBIC-GST's homepage continues to surface HSNS Notification 03/2026, already archived.
- GST Council's latest visible press release remains the 57th-meeting recommendations dated 8-Oct-2026. Recommendations are nonbinding until implemented by competent instruments.

Sources: https://taxinformation.cbic.gov.in/ · https://cbic-gst.gov.in/ · https://gstcouncil.gov.in/press-release

### Courts and tribunals

ITAT's 30-Oct notice-board uploads include 2–5 November cause lists and pronouncement lists. These are procedural listings, not individual substantive judgment PDFs.

No new Supreme Court, High Court, ITAT, CESTAT or GSTAT judgment PDF was verified in this run.

## CESTAT source discrepancy — not queued

Official-domain search results for Sodexo service-tax diaries **87540/2018** and **87549/2018** display a cached status of Disposed, Final Order Date 08-Oct-2026 and Final Order No. **86223-86232/2026**.

However, the live official case pages opened on 2-Nov-2026 show **Pending**, no final-order date/number, and a next hearing date of 18-Aug-2026:

- https://cestat.gov.in/casedetailreport/2748210875402018/mumbai
- https://cestat.gov.in/casedetailreport/2748210875492018/mumbai

The official Final Order Search page requires CAPTCHA: https://cestat.gov.in/final-order-status. No CAPTCHA was bypassed. The conflicting search snippet is not sufficient to establish a judgment or its identity. The prior backfill decision to keep this out of the queue remains unchanged.

CESTAT policy review:
- https://cestat.gov.in/copyright
- https://cestat.gov.in/terms

The copyright policy allows viewing/downloading/printing for personal or official use with attribution and requires permission for misleading or commercial use. Terms state case-status/order pages are informational and not certified copies unless issued through Tribunal procedure. Reproduction/AI-commercial-use rights remain under review.

## Actions #627 — actual workflow evidence

[Actions #627](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41367935356) was a **manual workflow_dispatch** run, not a scheduled run. It completed successfully.

| Metric | Result |
|---|---:|
| Portal pages checked | 40 |
| Portal index failures | 7 |
| — GSTAT strict-TLS issuer failures | 3 |
| — DGTR timeouts | 4 |
| New portal candidates | 0 |
| eGazette listing rows parsed | 4 |
| New eGazette candidates | 0 |
| Download attempts | 0 |
| Failed download attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 238 |
| Source-cooldown skips | 2 (host list spans CBIC Tax Information, Income Tax India and MEA) |
| Per-item eGazette cooldown skips | 9 |
| Existing priority LFS PDFs verified | 30 |
| Existing LFS bytes materialized | 34,807,855 |
| Priority LFS verification failures | 0 |
| Constituent mappings pending | 1 |
| Explicit pending rechecks | 1 |

The **34,807,855 bytes are existing LFS payloads materialized and verified**, not new uploads.

The priority payload audit independently verified the two protected records:
- CBDT Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both remain `downloaded` in the live manifest and were not requeued.

The same 30-object audit verified Gazette 277478's Notification 138/2026/IRRI full-document mapping and Gazette 277530's Notification 89/2026-Customs (N.T.) full-document identity. Gazette 277559 remains issue-level verified only; constituent notification mapping is pending.

## Runner connectivity and cooldowns

Runner-accessible during #627: eGazette listing, Income Tax e-Filing, CBIC-GST homepage/sitemap, Courier CBIC advisory/news indexes, GST Council press releases, DGTR general indexes and SETU DGTR.

Current blockers:
- `taxinformation.cbic.gov.in`: strict-TLS missing local issuer; cooldown until **2026-11-02 01:17:20 UTC**.
- `www.incometaxindia.gov.in`: 11 HTTP 403 responses; cooldown until **2026-11-02 19:42:39 UTC**.
- `www.mea.gov.in`: HTTP 403; cooldown until **2026-11-02 23:30:05 UTC**.
- `egazette.gov.in`: nine per-item retry skips; next recorded retry window **03:36:44–03:38:06 UTC**.
- `gstat.gov.in`: three strict-TLS issuer failures on announcements/explore-service/orders.
- `dgtr.gov.in`: four case-page timeouts; other pages worked.
- `cestat.gov.in`: final-order search CAPTCHA-gated; case-status discrepancy above.

TLS verification remained enabled. No CAPTCHA bypass or third-party media was used.

## Historical coverage

Latest recorded integrity snapshot: **2,488 tracked LFS objects; 80 hash-checked files; full LFS hash audit false; 278 archived-but-unindexed records**. These are the last reported integrity counts, not a fresh full-payload audit in this run.

Highest-value gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, amendments and corrigenda.
3. Finance Acts, Bills and memoranda by year, especially pre-2024 years.
4. Post-2017 GST Acts, Rules and CBIC notifications/circulars/orders.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
8. Reconciliation of the 278 archived-but-unindexed documents.
9. Full LFS payload hashing beyond the last 80 files.

Coverage remains incomplete; no subject/year family is declared complete.

## Schedule and next actions

- Repository workflow YAML still declares cron `21 * * * *` UTC.
- Latest observed scheduled run: [#623](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41359263894), success, 1-Nov 22:52:05 UTC.
- Latest observed run: #627, manual, success. No later scheduled event appears in the latest 50 Actions runs; the next cron slot after this check is 2-Nov 01:21 UTC.
- Repository workflow enabled-state API flag is not directly exposed; do not claim independent verification.
- The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled hourly with no end date.

Next priorities: keep the live Gazette/CBIC/Income Tax/court discovery first; after the CBIC cooldown expires, probe only with verified TLS; wait for Gazette item cooldowns; resolve the CESTAT status discrepancy without CAPTCHA bypass; then continue historical Act/Rules/Finance Act and judgment catalogues.
