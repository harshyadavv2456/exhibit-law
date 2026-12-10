# Official source migration and GSTAT listing audit — 2 November 2026, 02:07 UTC

## Executive result

- New primary-verified tax-law instruments: **0**.
- New official listing candidate added: **1** (GSTAT procedural notice, not a judgment or enacted rule).
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Queue: **306 → 307 unique candidates**.
- Manifest: **2,703 records**, 2,702 downloaded, 1 pending; 2,692 PDFs, 2,691 downloaded; total declared bytes **1,814,315,486**.

## New GSTAT official listing

The official GSTAT What's New index displays “Reconstitution of Benches and revised classification of categories of cases in GSTAT” dated **01-11-2026**. Official listing: https://www.gstat.gov.in/Whats-new ; detail route: https://www.gstat.gov.in/whats-new/35.

The Public Announcements index separately lists the same title dated **01-08-2026** with a **749 KB** attachment: https://www.gstat.gov.in/announcements ; detail route: https://www.gstat.gov.in/announcement/20.

This may be a repost, revised notice or duplicate card. The attachment URL and binary were not resolved because the detail routes timed out in web retrieval and the last Actions runner probe recorded strict-TLS issuer failures for GSTAT pages. The queue record is explicitly listing-only, marks the possible duplicate, leaves issue/effective dates blank, and sets reproduction terms to pending. It is not classified as a judgment or an enacted rule. No PDF or legal effect is claimed.

## India Code migration — source registry and crawler

The official legacy homepage now states: “India Code Website Migration” and says the site has migrated from https://www.indiacode.nic.in to https://indiacode.gov.in, with automatic redirection. This supersedes the previous source-registry note that no official migration notice had been verified.

Evidence:
- Legacy official migration notice: https://www.indiacode.nic.in/
- New official portal: https://indiacode.gov.in/

The new portal root produced no readable lines in web retrieval. No catalogue API or reproduction licence was verified. The crawler now makes indiacode.gov.in a live-first seed and retains the .nic.in search route only as a historical/redirect fallback. Media remains held pending rights review; standalone Acts require separate Copyright Act section 52(1)(q)(ii) analysis.

## Other official-source checks

- Income Tax e-Filing latest dated item remains 27-Oct-2026. FADS and integrated-payment announcements are operational/HTML guidance, not new statutory publications. https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC-GST homepage is accessible; its 01-Nov ACES-GST maintenance notice is operational, not a tax-law instrument. https://cbic-gst.gov.in/
- GST Council 57th-meeting recommendations dated 08-Oct-2026 remain latest visible; nonbinding until implemented through operative instruments. https://gstcouncil.gov.in/press-release
- Supreme Court official latest page shows updates dated 26-Oct-2026 and no records in the currently displayed Decisions/Orders sections. https://www.sci.gov.in/hi/
- CESTAT homepage is accessible; Final Order Search remains CAPTCHA-gated. https://cestat.gov.in/
- Gazette 277574 remains already queued as a listing-only candidate; exact direct PDF URL unresolved. No duplicate was added.

## Live archive and media

Manifest blob at start: `e0f37670db4cbe9c32a16e097a8e80a3f6357f51`.
Queue blob at start: `ebe9b7688115bf8e24bc600c63c199a8fb398817`.
Source-registry blob at start: `4f6a3e14d658f0572f09854a14ace24707804a73`.
Main at start: `2333c7a67cc3171476c09643eee76eb00a30979d`.

Freshly parsed manifest counts:

| Metric | Value |
|---|---:|
| Records | 2703 |
| Downloaded | 2702 |
| Pending | 1 |
| PDF records | 2692 |
| Downloaded PDFs | 2691 |
| Declared PDF-path bytes | 1809049686 |
| Downloaded PDF-path bytes | 1808227818 |
| Total declared bytes | 1814315486 |

The pending manifest PDF remains Gazette 277401, Titanium Dioxide, 821,868 declared bytes, first-page identity unverified. Its retry window begins 03:37:42Z.

Latest completed ingestion whose logs were inspected: [Actions #627](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41367935356), manual workflow_dispatch. It made 0 download attempts, verified 0 new PDFs, uploaded 0 new LFS bytes and had 0 download failures. It materialized 30 existing priority LFS objects totalling 34,807,855 bytes with zero priority verification failures. Those bytes are existing objects, not new uploads. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remained downloaded and were among the verified objects.

The manifest's latest stored collector summary at 01:18:50Z likewise reports 0 attempts, 0 new files, 0 downloaded/archived bytes and 0 failures. It records 238 permission skips, 2 source cooldown skips, 2 manual source cooldown skips and 9 per-item retry skips.

Last full tree audit (01:08:30Z) reported 4,041 entries, 2,712 PDF paths, zero missing manifest paths, 20 sample/fixture extras, zero unmanifested non-sample PDFs. A fresh recursive tree was not available through the connector in this pass; these are prior audit figures, not a new tree count.

## Source blockers and cooldowns

- `taxinformation.cbic.gov.in`: previous strict-TLS issuer cooldown expired 01:17:20Z and was removed from the active map; no post-expiry runner probe yet. Web retrieval timed out. Do not bypass TLS.
- `www.incometaxindia.gov.in`: 11 HTTP 403 responses; cooldown until 19:42:39Z.
- `www.mea.gov.in`: HTTP 403; cooldown until 23:30:05Z.
- `egazette.gov.in`: per-item retry windows for 277540/277542 begin 03:36:44Z/03:36:52Z; 277401 begins 03:37:42Z. Do not retry early.
- `gstat.gov.in`: 3 strict-TLS issuer failures in the last runner sweep; current web search index surfaces What's New but detail pages timed out.
- `dgtr.gov.in`: 4 case-page timeouts in the last runner sweep; other index pages worked.
- `cestat.gov.in`: final-order search CAPTCHA-gated.

Web research results are not runner connectivity tests. TLS and CAPTCHA restrictions were respected.

## Historical coverage

Latest recorded integrity figures: 2,488 tracked LFS objects, 80 files hash-checked, full hash audit false, 278 archived-but-unindexed documents. Remaining gaps: original Income-tax Act 1961 and amendments; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills/memoranda by year; post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA treaties/protocols; annual forms/instructions/FAQs/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; 278 unindexed files; full LFS hashing.

No subject/year catalogue is declared complete.

## Automation

The separate NeuroTrom hourly automation was directly checked and remains enabled, hourly, with no end date; current run was in progress. The repository workflow YAML retains cron `21 * * * *` UTC. The GitHub workflow enabled-state flag and a newer repository Actions run listing were not directly exposed in this pass; the last scheduled run independently identified remains #623, while #627 is manual.
