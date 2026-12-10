# NeuroTrom — live-first tax-law source check

**Checked:** 26 November 2026, 11:41 IST (06:11 UTC)  
**Priority:** latest official releases first; historical catalogue work secondary.

## Discovery delta

Since the 26-Nov 08:40 IST report, **0 additional official tax-law listing records** were independently verified. Fresh official eGazette search results still surface the 25-Nov Ministry of Finance entries:

- **CG-DL-E-25112026-278173** — “Notification no 08 by 2026 dated 25 November …”
- **CG-DL-E-25112026-278172** — “Corrigenda to notification 5 2026 dated 26 October …”

Official listing: https://egazette.gov.in/

Secondary transcript/index results now corroborate that 278173 is reported as Notification No. 08/2026–Central Tax, G.S.R. 1006(E), Central Goods and Services Tax (Second Amendment) Rules, 2026, effective 1-Dec-2026, replacing CGST Rules 2017 rule 20(5)–(6): https://www.gazettetracker.com/g/CG-DL-E-25112026-278173

The same secondary source reports 278172 as G.S.R. 1005(E), a corrigendum to the English text of the CGST (Amendment) Rules, 2026 / Notification 05/2026–Central Tax, adding wording concerning non-operation from declared premises and invoices without supply: https://www.gazettetracker.com/g/CG-DL-E-25112026-278172

**Important:** these secondary texts are leads only. The eGazette listing is official, but direct official PDF retrieval for the candidate locators was inaccessible in this check. No official binary was downloaded, no first-page identity parse performed, and no final URL, PDF signature, byte count, SHA-256, rights review, or LFS payload was validated. Therefore neither instrument is classified as fully verified media or archived.

A further secondary-only lead is Gazette ID **CG-DL-E-25112026-278168**, described by nonofficial indexes as an Income-tax (Removal of Difficulties) Order, 2026 / S.O. 6385(E) concerning transfer-pricing tolerance for AY 2026-27. Its exact official eGazette listing and PDF were not independently matched in this pass; keep it unclassified and do not queue as verified law: https://www.gazettetracker.com/g/CG-DL-E-25112026-278168

## Other official catalogue checks

- Income Tax Department e-Filing Latest News is accessible; latest dated statutory cards still shown are Notification 141/2026 (4-Nov; posted 6-Nov) and Notification 139/2026 (30-Oct; posted 3-Nov). Page content also carries portal announcements reviewed 26-Nov, but no new dated statutory instrument was identified: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal is accessible; its latest visible update remains 10/2026-Central Tax (Rate), dated 28-Oct-2026: https://taxinformation.cbic.gov.in/
- GST Council official press-release archive still lists the 57th Meeting recommendations dated 8-Oct-2026. These recommendations/FAQs are nonbinding until implemented through competent instruments: https://gstcouncil.gov.in/press-release
- ITAT's official home shows 25–26-Nov cause/pronouncement/revised lists, but no signed substantive merits judgment was verified from these surfaced items: https://itat.gov.in/
- Supreme Court latest-orders index has surfaced 25-Nov uploads in prior check; no tax-relevant signed order body verified in this pass: https://www.sci.gov.in/latest-orders/

## Live repository evidence

Repository: https://github.com/harshyadavv2456/NeuroTrom-legal

Authenticated reads of current main returned:
- Queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`. File is ~3.99 MB and the connector returned an empty content body, so the queue could not be parsed or safely deduplicated/mutated.
- Manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. The large content response was empty; fresh manifest counts and media status could not be recomputed.
- Workflow blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Workflow retains hourly cron `21 * * * *` UTC, strict TLS and discovery-before-ingestion.
- LATEST blob SHA: `5df99d7fe4c329578648e881e9d9f3868d721dd0`; it still points to the 25-Nov 17:41 IST checkpoint.
- Latest authenticated commit observed before this report: `26a5b4994bc3f89b916686b3ae8310fed7176713`.

Last parsed queue/manifest snapshot remains stale: **1,038 unique queue IDs**; **2,716 manifest records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**, with **1,819,847,426** total declared downloaded bytes (1,819,348,738 unique by document ID). These are historical manifest claims, not current LFS verification.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued. Their prior pointer OID/size checks remain the latest evidence; payloads were not downloaded again.

## Run/media/backfill status

- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0 confirmed**
- New queue IDs / manifest records: **0 confirmed**
- Collector attempts/failures in this pass: **0 / 0** (no runner executed)
- Host status from this research reader: eGazette listing reachable/searchable; direct Gazette PDFs inaccessible; Income Tax Department, CBIC portal, GST Council and ITAT index pages responded. These are web-reader observations, **not runner-side connectivity tests**.
- Historical runner blocker: eGazette TLS certificate verification failure remains documented; no TLS bypass attempted.
- Last recorded Actions run: [#1016, attempt 4](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45546210699), failed before runner assignment with zero steps; exact platform cause unavailable. Actions run listing is not exposed by the connected GitHub functions in this pass, so no newer run status/URL could be confirmed.
- Historical catalogue families reconciled this pass: **0**. Highest-value gaps remain the original Income-tax Act 1961 and Rules 1962 / S.O. 969(E) amendment chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); Income-tax Act 2025 / Rules 2026 transition; GST Acts and post-2017 amendments; treaties/protocols; annual forms/schemas/validation rules; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and unmatched LFS pointers/duplicate/unindexed records.

No queue or manifest mutation was performed because the current large files could not be safely parsed. Coverage remains incomplete.
