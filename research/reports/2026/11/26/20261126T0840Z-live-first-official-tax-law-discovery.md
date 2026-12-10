# NeuroTrom — live-first tax-law discovery report

**Checked:** 26 November 2026, 08:40 IST  
**Scope:** newly published official Indian tax-law material first; historical catalogue work second.

## New official Gazette candidates

The official eGazette recent-extraordinary listing shows two Ministry of Finance / Department of Revenue entries dated **25 November 2026**:

1. Gazette ID **CG-DL-E-25112026-278173** — “Notification no 08 by 2026 dated 25 November …”
   - Official listing: https://egazette.gov.in/
   - Expected official PDF locator: https://egazette.gov.in/WriteReadData/2026/278173.pdf
   - A secondary index reports this as Notification No. 08/2026-Central Tax, G.S.R. 1006(E), the Central Goods and Services Tax (Second Amendment) Rules, 2026, effective **1 December 2026**, amending CGST Rules, 2017, rule 20(5)–(6). This substantive identity and effective date still require confirmation against the official PDF binary/parsed first page before legal classification or archival. Secondary evidence: https://www.gazettetracker.com/g/CG-DL-E-25112026-278173

2. Gazette ID **CG-DL-E-25112026-278172** — “Corrigenda to notification 5 2026 dated 26 October …”
   - Official listing: https://egazette.gov.in/
   - Expected official PDF locator: https://egazette.gov.in/WriteReadData/2026/278172.pdf
   - A secondary index reports G.S.R. 1005(E), dated 25 November 2026, correcting the English text of the CGST (Amendment) Rules, 2026 / Notification 05/2026-Central Tax (G.S.R. 919(E)); it appears to correct Rule 10A wording. Official PDF identity and exact correction remain pending. Secondary evidence: https://www.gazettetracker.com/g/CG-DL-E-25112026-278172

3. A secondary index lists Gazette ID **CG-DL-E-25112026-278168** as an Income-tax (Removal of Difficulties) Order, 2026 concerning a tolerance range for AY 2026-27. No official Gazette listing/PDF identity was independently verified in this pass; do not classify or queue it as verified until the official source is matched.

The official Gazette direct-PDF endpoint could not be opened by the web reader in this pass. No binary was downloaded; no PDF signature, first-page parse, final URL, byte count, SHA-256, LFS payload, or rights/terms clearance was checked. These are discovery leads, not archived media.

## Other source checks

- Income Tax Department e-Filing latest-news page currently surfaces Notification 141/2026 (dated 4-Nov, posted 6-Nov) and Notification 139/2026 (dated 30-Oct, posted 3-Nov) as its latest dated statutory cards: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal still shows 10/2026-Central Tax (Rate), dated 28-Oct-2026, as the latest visible portal update: https://taxinformation.cbic.gov.in/
- GST Council press-release index still shows the 57th Meeting recommendations dated 8-Oct-2026; recommendations remain nonbinding unless implemented through competent legal instruments: https://www.gstcouncil.gov.in/press-release
- Supreme Court Latest Orders lists uploads dated 25-Nov-2026, but no tax-relevant signed order body was verified from the surfaced results: https://www.sci.gov.in/latest-orders/
- ITAT surfaced current cause/pronouncement lists and administrative notices; no new signed substantive merits decision was verified: https://itat.gov.in/

## Live repository read

Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.

Fresh authenticated file reads returned:
- `research/download-queue.json`: blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; content response was empty because of the large-file retrieval limit, so this run could not safely parse/deduplicate the 3.99 MB queue or mutate it.
- `research/download-manifest.json`: blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; content response was empty because of the large-file retrieval limit, so fresh manifest totals and media status could not be independently recomputed.
- `.github/workflows/ingest-official-pdfs.yml`: blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Live workflow text retains hourly cron `21 * * * *` UTC, strict TLS, discovery-before-ingestion, and Git LFS validation.
- `research/LATEST.md` current blob SHA: `5df99d7fe4c329578648e881e9d9f3868d721dd0`. Latest checkpoint there is 25-Nov-2026 17:41 IST and reports Actions run #1016 attempt 4 failing before runner assignment.

No queue or manifest write was performed in this discovery pass. New Gazette items are not claimed queued, downloaded, verified, or archived.

## Actions / media / backfill status

The last recorded run #1016 failed before runner assignment (`runner_id=0`, no steps); the last report says four attempts failed this way and authorized logs returned 404 `BlobNotFound`, leaving the exact platform cause unavailable. No collector execution or LFS upload was evidenced. Actions run listing is not available through the connected GitHub functions in this pass, so a new run URL/status cannot be independently refreshed.

No new verified PDFs; actual LFS bytes added: **0 confirmed**. Current live manifest count/declared bytes and queue count cannot be freshly parsed from the oversized file responses; previous numbers are stale checkpoint claims only.

Historical catalogues reconciled this pass: **0**. Highest-value gaps remain the original Income-tax Rules, 1962 / S.O. 969(E) and amendment chain; annual Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Act 2025 / Rules 2026 transition; GST Acts and post-2017 amendment chain; treaties/protocols; annual forms/schemas/validation rules; and substantive searchable signed SC/HC/ITAT/CESTAT/GSTAT decisions.

**Outcome:** new official Gazette listings discovered and triaged; queue mutation, media ingestion, LFS verification, and catalogue reconciliation remain blocked/unconfirmed. Coverage is incomplete.
