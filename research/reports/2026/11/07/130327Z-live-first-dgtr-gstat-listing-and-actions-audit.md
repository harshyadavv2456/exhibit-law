# NeuroTrom live-first run — 7 November 2026, 18:33 IST / 13:03:27 UTC

No new statutory tax instrument or substantive tax judgment body was confirmed in the 12:03–13:03 UTC window. Six existing queue records received new official listing observations; no new queue IDs, PDFs or LFS bytes were added.

## DGTR / SETU findings

- **PTBP, File 6/47/2024-DGTR:** official case page displays 07-Nov-2026 for Postponement of Oral Hearing, but its linked PDF `https://dgtr.gov.in/sites/default/files/2025-09/Postponement.pdf` has a first page dated 09-Sep-2025. This is a listing/media mismatch, not verified 2026 media.
- **R-134a, File 6/30/2024-DGTR:** case page displays 06-Nov-2026, but linked PDF `https://dgtr.gov.in/sites/default/files/2025-07/Postponed%20OH%20R134a.pdf` has a first page dated 09-Jul-2025. No 2026 replacement binary found.
- **Plastic Processing Machines, File 6/09/2024-DGTR:** case page displays a 07-Nov-2026 Corrigendum Notification row, but the linked PDF `https://dgtr.gov.in/sites/default/files/2025-06/PPM_NCV_Corrigendum%2026.06.25.pdf` first page is dated 26-Jun-2025 and identifies Case No. ADD (O.I.) 08/2024. No 2026 corrigendum binary verified.
- **Montelukast Sodium, AD/OI/053/2026:** SETU table displays 07-Nov-2026, while DGTR case page and linked 116.72 KB PDF first page show 04-Nov-2026. It is the already-queued 04-Nov letter, not a separate 07-Nov instrument.
- **Radial Tyres:** DGTR page shows a 07-Nov row but File No., Product, Country and Details are blank. Not queued because no instrument is identifiable.

Official sources: [PTBP](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-para-tertiary-butyl-phenol), [R-134a](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-duty-concerning-imports-1112-tetrafluoroethane-or-r-134a-china-pr), [PPM](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-plastic-processing-machines-0), [Montelukast](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-montelukast-sodium-originating-or), [SETU](https://setu.dgtr.gov.in/Notifications). DGTR reproduction-permission requirements remain; no media was copied.

## GSTAT

- **BharatKosh circular:** Latest Updates table search result shows 07-Nov; detail search result 04-Nov; homepage tile 03-Nov. Direct detail fetch timed out; no attachment, circular number or issue/effective date verified.
- **Reconstitution of Benches:** Latest Updates table/detail search result shows 07-Nov; Public Announcements archive/homepage still shows 01-Aug-2026 with a 749 KB attachment. Direct detail fetch timed out; possible repost/revision is unresolved.

Sources: [GSTAT Latest Updates](https://www.gstat.gov.in/Whats-new), [BharatKosh detail](https://gstat.gov.in/whats-new/36), [Reconstitution detail](https://gstat.gov.in/whats-new/35), [Public Announcements](https://gstat.gov.in/announcements). Existing candidates updated; no duplicates.

## Other discovery

- Supreme Court Latest Orders shows newer 07-Nov uploads at 17:43:33 and 17:43:28 IST; both are criminal appeals. Tax/customs matches are already queued; no new substantive tax order body/PDF resolved. [Latest Orders](https://www.sci.gov.in/latest-orders/).
- Income Tax: Notifications 141/2026 and 139/2026 remain archived; FADS Form 3 manual remains queued as HTML guidance, with no direct PDF attachment.
- CBIC-GST: no new instrument confirmed. GST Council: 57th-meeting recommendations dated 08-Oct remain latest visible substantive release; nonbinding until implemented.
- ITAT: 06-Nov pronouncement lists are indexes; direct notice-board retrieval timed out. eGazette: no new tax instrument confirmed; weekly issues 277773, 277774 and 277776 remain scope-review candidates.
- India Code search still resolves the existing Income-tax Act, 1961 PDF at `https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf`; consolidated cutoff unknown. Existing historical candidate only.

## Live repository state

| Metric | Value |
|---|---:|
| Queue records / unique IDs | 498 / 498 |
| Duplicate IDs | 0 |
| Direct PDF URLs | 310 |
| Candidate-only URLs | 10 |
| No direct/candidate URL | 178 |
| Manifest records | 2,708 |
| Downloaded-status records | 2,707 |
| Pending identity verification | 1 |
| Manifest-declared bytes | 1,816,515,074 |

Pending manifest item: Titanium Dioxide Gazette 277401, 821,868 declared bytes, first-page identity unresolved. Manifest was not modified.

## Ingestion and Actions

Latest runner-reaching collector execution [#825](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42351899842): 4 attempts, 4 failures, 0 new verified PDFs, 0 new LFS bytes; 382 permission skips; 5 cooldown skips; 33 existing priority LFS objects reverified (36,369,157 existing payload bytes), zero priority failures. One explicit failure was an empty Income Tax headless API response; the other three causes were not individually exposed.

Manual dispatches [#835](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42373393001) and [#834](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42373113873) failed with no steps/logs. Latest scheduled event [#828](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42357391715) also has no visible steps/logs. No further manual retry was launched.

Workflow YAML still declares `21 * * * *` UTC. No schedule-triggered run later than #828 appears in the latest schedule-filtered API response. Workflow-enabled-state API flag remains unverified.

## Protected notifications

Live manifest and LFS pointers match: Notification 121/2026 (421,278 bytes; OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`), DGIT(Systems) Notification 3 of 2026 (929,515 bytes; OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`), and Notification 141/2026 (323,675 bytes; OID `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`). First two retain nested `%PDF-`/first-page/byte/hash verification; 141 retains first-page verification and a matching pointer but its binary was not rematerialized this run. None requeued.

## Source blockers and historical coverage

Last runner sweep (#825): 50 pages checked, 36 responded, 14 failed. GSTAT had four strict-TLS certificate-chain failures; ten DGTR catalogue nodes timed out; general DGTR/SETU pages responded; India Code returned zero parseable links; legacy Income Tax headless API cooldown runs until 08-Nov 02:36:15 UTC after eleven HTTP 403s; CESTAT remains CAPTCHA-gated. eGazette listing succeeded with strict TLS. No TLS/CAPTCHA bypass.

Last full legacy audit: 267 PDFs without modern per-file verification metadata; 187 exact SHA matches with current official archive PDFs and 80 distinct hashes requiring source, rights, identity, byte, SHA and LFS review. Priority gaps: Income-tax Acts/amendment history; Finance Acts/Bills 2009–2013; GST Acts/amendments; CBIC instruments; treaties; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions. No subject/year catalogue declared complete. COVERAGE.md and backfill-plan.md unchanged because no catalogue reconciliation was completed.

## Repository changes

- Six existing queue records updated with official listing-date and stale-attachment observations; zero IDs added/removed.
- Queue integrity metadata recomputed from live document array.
- Source registry updated with web-side observations while preserving the last runner snapshot from #825.
- LATEST.md refreshed; detailed report added.
- Manifest unchanged because no new media passed validation.

Main at run start: `6847a6b12b0a9c48f9c4010ffc8de2ffaa46fa62`; tree: `896d56b60b4f93a70ddbaae295b66946f8621524`; queue before: `c22d873b46d97bbef08aee02dd8a140556ca566d`; manifest unchanged: `b9090a4787e39c9863b5107fa882da97dd6679f2`.

## Automation

Separate NeuroTrom automation remains enabled hourly with no end date; current execution was in progress at 13:03:26 UTC. No pause/cancellation. Repository workflow cron remains `21 * * * *` UTC; latest scheduled event #828 failed without visible steps and no later scheduled event appears in the current run list. Workflow-enabled-state API flag not directly verified.

**Outcome:** 0 new queue IDs, 0 new verified PDFs, 0 new LFS payload bytes; six existing candidates received new listing observations. Queue 498; manifest 2,708 / 1,816,515,074 declared bytes. Historical coverage incomplete.
