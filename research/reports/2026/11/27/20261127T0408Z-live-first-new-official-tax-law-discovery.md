# Live-first official tax-law discovery — 27 November 2026, 04:08 IST

## New-release sweep

One newly surfaced, in-scope official tax-law publication was text-identity checked from the official eGazette PDF endpoint:

- **Income-tax (Removal of Difficulties) Order, 2026**, Notification No. **153/2026**, **S.O. 6385(E)**, dated **25 November 2026**, Gazette ID **278168**.
- Official source/PDF: https://egazette.gov.in/WriteReadData/2026/278168.pdf
- It is made under sections 535(1) and (2) of the Income-tax Act, 2025. For AY 2026–27 (tax year ending 31 March 2026), the tolerance range is 1% for wholesale trading and 3% in other cases; the order states commencement on Gazette publication.
- The official PDF text was returned and identity-matched by the web reader. **This is source/text verification only—not archive verification**: the collector has not downloaded the binary, checked its raw `%PDF-` signature, independently parsed the first page, verified final redirect, measured bytes, computed SHA-256, or confirmed an LFS payload. It must not be reported as archived.

Additional current official Gazette listing candidates, discovered after the previous checkpoint, need exact binary/text validation before legal classification or ingestion:

- Gazette ID **278173**, published 25-Nov-2026, Ministry of Finance: “Notification no 08 by 2026 dated 25 November ...”; the official Gazette home lists a 1.23 MB download. Search indexing describes it as the **Central Goods and Services Tax (Second Amendment) Rules, 2026**, but this description is secondary metadata pending official PDF text validation.
- Gazette ID **278172**, published 25-Nov-2026, Ministry of Finance: corrigendum to Notification 5/2026 dated 26-Oct-2026; official Gazette listing shows 1.23 MB. Exact corrigendum contents remain pending.
- Gazette ID **278035**, published 18-Nov-2026, Department of Revenue / GST Policy Wing / CBIC: corrigenda to CGST Amendment Rules 2026 dated 26-Oct-2026; official eGazette recent-upload listing shows 0.73 MB. Direct official PDF endpoint timed out in the web reader.
- Gazette IDs **278175** (Home Affairs) and **278176** (Law and Justice), dated 26-Nov, visible in the latest Gazette listing, were not classified as tax publications based on their titles.

## Official source checks

- eGazette home/listing responded through web search and lists 25-Nov Finance Ministry records; direct PDF open for 278173 and 278172 failed in the current web reader. Do not infer runner-side connectivity from this.
- Income Tax e-Filing Latest News still displays 141/2026 (posted 06-Nov) and 139/2026 (posted 03-Nov) as latest dated statutory cards. No newer dated CBDT statutory card was surfaced.
- CBIC Tax Information Portal latest visible updates remain dated 28-Oct-2026 (including 09/2026 and 10/2026 Central Tax (Rate)); no alternate official CBIC text for Gazette 278173 was surfaced in this search.
- GST Council press-release archive still shows the 57th Meeting recommendations dated 08-Oct-2026; recommendations are nonbinding until implemented.
- No new substantive signed tax judgment body was identity-verified in this sweep.

## Live repository state and run limitations

At the start of this pass, the authenticated GitHub file reads returned these current blob SHAs:
- `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`

The large queue and manifest reads returned empty content through the connector, so this pass could not safely parse or idempotently edit them. The last successfully parsed checkpoint (25-Nov 12:11:52Z) reported 1,038 queue IDs and 2,716 manifest records (2,714 unique; 2 duplicates), with 2,715 downloaded-status and 1 pending. Those are **previous checkpoint counts and manifest claims**, not freshly revalidated counts or LFS media. Declared bytes and current queue length could not be recomputed from the current content reads.

No workflow run could be dispatched or listed through the connected GitHub Actions functions in this pass. The last recorded run, #1016 attempt 4, failed before runner assignment; no collector run or LFS upload was evidenced. Workflow YAML still declares hourly cron and strict TLS, with live discovery before ingestion.

## Delta

- Newly surfaced official in-scope publication text-verified: **1** (Notification 153/2026 / S.O. 6385(E)).
- Other official tax-law Gazette listing candidates identified: **3** (278173, 278172, 278035), awaiting exact PDF identity.
- New verified archive PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Queue IDs/manifest records added in this pass: **0**; current queue was not safely writable through available file-read interface.
- Historical catalogue families reconciled: **0**.

Coverage remains incomplete. High-value historical gaps remain the original Income-tax Act 1961 and Rules 1962/S.O.969(E), year-wise Finance Acts/Bills/memoranda (especially 2009–2014), Income-tax Act 2025 and Rules 2026 transition chain, GST Acts and post-2017 amendments, treaties/protocols, annual forms/schema/validation rules, and signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
