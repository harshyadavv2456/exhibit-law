# NeuroTrom hourly tax-law collector — 29 November 2026, 03:35 IST

**Check time:** 2026-11-28T22:05:28Z  
**Previous successful discovery checkpoint:** 2026-11-28T21:09Z  
**Main at start:** 3739676a996501ceef67367d894f35c648f42ab3

## New-release discovery first

- **New distinct official tax-law publications confirmed since the previous checkpoint: 0.** This interval was short and the latest dated tax-specific releases surfaced remain 26–27 November. The current official eGazette recent-extraordinary listing still shows 27-Nov Ministry of Finance items: Gazette **278237** (Income-tax Ninth Amendment Rules) and **278238** (Common Adjudication Authority); earlier surfaced IDs **278212** (ONGC Energy Centre Trust) and **278190** (Customs tariff-value notification) remain pending exact binary identity. Official listing: https://egazette.gov.in/
- CBDT notification-feed discovery cross-referenced two previously staged Gazette candidates: **Notification 155/2026, G.S.R. 1011(E)** maps to 278237; **Notification 154/2026-CBDT, S.O. 6394(E)** maps to 278212. The first concerns Income-tax Rules, 2026, insertion of Rule 288A and Form 180A for New Development Bank reporting under Income-tax Act, 2025, Schedule VII Table 49; the second concerns ONGC Energy Centre Trust under sections 45(3)(a)(i) read with 45(4)(b). These are cross-reference/identity leads, not newly published distinct items this interval. Official Gazette locators: https://egazette.gov.in/WriteReadData/2026/278237.pdf and https://egazette.gov.in/WriteReadData/2026/278212.pdf. The official Income Tax Department notification RSS endpoint is https://www.incometaxindia.gov.in/notification-rss-feed/-/asset_publisher/bxhj/rss; the XML endpoint could not be fetched directly in this run. Secondary feed/search indexing supplied the notification-number cross-reference; no binary identity assertion.
- GSTAT's official What's New listing continues to display the **BharatKosh payments circular** (28-Nov) and **bench reconstitution/revised case classification** (28-Nov). The reconstitution detail search result now shows 29-Nov, while the homepage/public-announcement archive still retains 1-Aug and the 749 KB attachment. Detail pages timed out. Treat this as a listing/date refresh, not proof of a newly issued or revised instrument; both topics were already surfaced and remain pending attachment comparison. Sources: https://www.gstat.gov.in/Whats-new and https://gstat.gov.in/whats-new/36 and https://gstat.gov.in/whats-new/35.
- Income Tax Department's Latest Updates panel still shows 6-Nov (Notification 141/2026) and 3-Nov (Notification 139/2026). CBIC Tax Information Portal still shows 28-Oct (10/2026-Central Tax (Rate)) as its latest visible dated update. These are visible-panel observations, not exhaustive catalogue coverage. https://www.incometax.gov.in/iec/foportal/ and https://taxinformation.cbic.gov.in/

## Queue / manifest / repository

- Live queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- Live manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- Both large JSON files were re-fetched through the authorized GitHub connector, but returned empty content. Their full contents and current membership cannot be safely reconciled. No canonical queue or manifest write was made.
- Last reconciled snapshots, explicitly **carried forward, not freshly parsed**: queue **1,038 unique**; manifest **2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**; manifest-declared bytes **1,820,669,294** (not a fresh LFS payload audit).
- Notification 121/2026 and Notification 3 of 2026 were not requeued. Their current media validity remains unverified due the manifest read limitation.
- Updated existing candidate shard `research/download-queue-addenda/2026-11-27-1911Z-live-first-official-release-candidates.json` with notification cross-reference and GSTAT listing reconciliation. The shard remains noncanonical (`merge_on_main:false)); no new document IDs were added.

## Media and Actions

- Newly verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- New manifest records: **0**
- Queue additions persisted: **0**
- Candidate download attempts / failures this run: **0 / 0** (no runner execution or direct binary retrieval)
- LFS pointer-size delta: **0** observed; no fresh LFS object inventory was available.

Last known Actions evidence remains run **[#1026](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46074221192)**, job **141119071869**, completed/failure before runner execution with no steps. This is not a fresh status for the currently scheduled run; the Actions run-list endpoint is not exposed by the connected GitHub tool set. No runner-side source tests occurred.

## Source reachability / blockers

- eGazette listing: discoverable via official listing/search result; direct PDF opening failed in the web reader. No runner TLS test.
- Income Tax Department: official latest-news page accessible; notification RSS is discoverable but XML fetch failed; official binary for 278237/278212 not retrieved.
- CBIC Tax Information: official listing accessible; no newer dated update confirmed.
- GSTAT: official list accessible; detail pages timed out and attachment/version comparison remains pending.
- GitHub Actions: last known job failed before runner; runner-side host reachability and source cooldown behavior were not exercised.
- Rights: no media archived; reproduction/permission review remains required before LFS ingestion.

## Historical workstream

No subject/year catalogue family was reconciled. Highest-value gaps remain the Income-tax Act 1961 and Rules 1962 amendment chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025 and Rules 2026 transition; GST/CBIC post-2017 instruments and corrigenda; treaties/protocols; annual forms, schemas and validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; and duplicate/unmatched LFS payload reconciliation.

## Commit

Candidate-shard metadata update commit: **765267e31f8d576f5607e56596edcba89431e7d8**. No PDF archive commit or LFS object was created.
