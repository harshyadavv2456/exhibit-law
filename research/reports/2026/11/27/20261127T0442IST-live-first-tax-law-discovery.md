# NeuroTrom — live-first tax-law collector run, 27-Nov-2026 04:42 IST

## Official release discovery

- Official eGazette PDF 278172, G.S.R. 1005(E), corrigendum dated 25-Nov-2026 to Notification 05/2026-Central Tax: official text changes “10A.” to “10A; or” and inserts clauses (f) and (g) in Rule 21 of the CGST Amendment Rules 2026 (business not conducted at declared premises; invoice without actual supply). No separate commencement date stated. https://egazette.gov.in/WriteReadData/2026/278172.pdf
- Gazette 278173, Notification 08/2026-Central Tax, G.S.R. 1006(E), dated 25-Nov-2026: official Gazette listing confirms Finance Ministry release; indexed transcript identifies CGST (Second Amendment) Rules, 2026 amending CGST Rules rule 20 cancellation procedure, effective 1-Dec-2026. Primary PDF binary/first-page validation not completed. https://egazette.gov.in/WriteReadData/2026/278173.pdf
- Notification 153/2026, S.O. 6385(E), Gazette 278168, Income-tax (Removal of Difficulties) Order 2026 dated 25-Nov: official PDF text remains confirmed; 1% wholesale-trading / 3% other transfer-pricing tolerance for AY 2026-27, effective on publication. Binary/LFS validation still pending. https://egazette.gov.in/WriteReadData/2026/278168.pdf
- Supreme Court tax judgment surfaced for queue-membership review: M/s Sterling and Wilson Pvt. Ltd. v. Union of India, 2026 INSC 1222, judgment dated 16-Nov-2026, CGST demand/alternate-remedy issue. Official PDF: https://api.sci.gov.in/supremecourt/2025/43631/43631_2025_7_1501_75985_Judgement_16-Nov-2026.pdf. Not asserted to be newly delivered since the last check.
- Official Gazette 26-Nov listing shows 278175 (Home Affairs) and 278176 (Law and Justice), not identified as tax-law releases. Gazette index: https://egazette.gov.in/

## Repository and workflow status

- Latest commit discovered on main: 52904a5ee5903a6484cc53073af04ba219251558 (27-Nov 04:09 IST).
- Queue blob SHA b9a1c4519618373d9d3a99e660603f16ebf1cdde; manifest blob SHA 5a430f0357cffd7fc773a3e4df1f08ffd103b866; source-registry SHA 7b164880eb5a55d87ef77d8dd49fad4a789867f4.
- Contents API returned empty content for the large queue/manifest. I therefore could not parse, confirm candidate membership, safely idempotently update the queue, recompute current queue size/manifest count/declared bytes, or reconcile LFS.
- Latest recorded Actions run #1020: attempt 1 and authenticated retry attempt 2 failed before runner execution; job steps=null. No collector run, PDF attempts, verified PDFs or LFS payload transfer evidenced. Exact platform startup cause unavailable. https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45793910458
- Workflow file was re-fetched: hourly cron 21 * * * * UTC remains configured, TLS verification remains enabled, and release discovery precedes ingestion. Schedule was not changed.

## Delta

- Official new tax-law text verified: 1 (G.S.R. 1005(E), Gazette 278172).
- Official listing / secondary-transcript corroborated candidate: 1 (G.S.R. 1006(E), Gazette 278173; primary PDF validation pending).
- Previously verified order re-confirmed: 1 (Notification 153/2026, Gazette 278168).
- New official SC tax judgment candidate surfaced for queue review: 1 (2026 INSC 1222).
- Archive-verified new PDFs: 0. Actual LFS bytes added: 0. Queue IDs/manifest records safely added: 0/0. Historical catalogue families reconciled: 0.
- Last parsed checkpoint totals remain stale: 1,038 queue IDs; 2,716 manifest records (2,714 unique, 2 duplicates; 2,715 downloaded-status, 1 pending). These are not fresh counts or LFS validation.

Highest-value historical gaps remain original Income-tax Act 1961 and Rules 1962/S.O. 969(E) amendment chain; annual Finance Acts/Bills/memoranda (especially 2009–2014); 2025 Act/2026 Rules transition; GST Acts and post-2017 amendments; treaties/protocols; forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; duplicate manifest IDs and unverified LFS payloads.

Coverage remains incomplete.