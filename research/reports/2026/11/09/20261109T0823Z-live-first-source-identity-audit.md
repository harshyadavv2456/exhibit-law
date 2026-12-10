# Live-first official release and source-identity audit — 9 November 2026

**Checked:** 2026-11-09 08:23 UTC / 13:53 IST  
**Previous queue-discovery checkpoint:** 2026-11-09T07:19:14Z  
**Main before latest autopilot refresh:** 29e559fa1c86c7da2a7519fe274f04479ffb476c  
**Main after autopilot refresh, before this report:** ca5d98a1f6e13bc2206c0e78c6d65fc0a5952a8f  
**Tree:** 9a6d82bb0adf107924b6bb5856c9a742d6a64091 (4,268 entries; untruncated)

## Executive delta

- Newly confirmed binding tax instruments: **0**.
- Newly confirmed substantive tax-judgment/order bodies: **0**.
- New dated official guidance candidates: **0**.
- New queue IDs: **0**.
- Existing metadata enrichments in the 08:21:27Z portal refresh: **2**; the 50-page discovery pass queued no new candidate.
- New verified PDFs: **0**; actual new LFS payload bytes: **0**.
- Downloader attempts/failures: **0 / 0**. The latest Actions job failed before any workflow step ran, so it did not attempt retrieval.

## Official-source discovery and identity checks

### Income Tax Department / CBDT

The official e-Filing Latest News page still shows Notification 141/2026 (dated 4-Nov, listed 6-Nov), Notification 139/2026 (dated 30-Oct, listed 3-Nov), and the 27-Oct proposed Seventh Amendment Rules. The proposal remains a proposal, not notified Rules. Notification 141/2026 is already in the manifest; 139/2026 is already represented in the queue. No later dated item was found.

Sources: [Income Tax Latest News](https://www.incometax.gov.in/iec/foportal/latest-news), [CBDT portal](https://www.incometaxindia.gov.in/).

### GSTAT

The official Latest Updates table currently displays 9-Nov-2026 against:
1. “Circular regarding payments on BharatKosh”; and
2. “Reconstitution of Benches and revised classification of categories of cases in GSTAT”.

These dates do not establish two new 9-Nov instruments. The BharatKosh detail page displays 8-Nov, while the homepage tile displays 3-Nov. Its circular number, actual issue/effective date, attachment URL, PDF first page and item-level reproduction basis remain unresolved. It is already a metadata-only queue candidate and was not duplicated. The reconstitution item is the existing 1-Aug announcement (749 KB in the official Public Announcements table), not a newly issued 9-Nov order. Both remain administrative/procedural material, not substantive judgments or enacted rules.

Sources: [GSTAT Latest Updates](https://gstat.gov.in/Whats-new), [BharatKosh detail](https://gstat.gov.in/whats-new/36), [GSTAT announcements](https://www.gstat.gov.in/announcements).

### DGTR / SETU — date and binary identity reconciliation

The official SETU Notifications page lists several 5–8 November procedural items. The Pentaerythritol extension (AD/OI/062/2026, 6-Nov), CPVC extension (AD/AC/006/2026, 5-Nov), Montelukast item (AD/OI/053/2026, 7-Nov), and the 8-Nov AD/OI/049, 046, 057 and 059 rows are already represented in the existing queue or prior source reconciliation. The 12-Nov AD/OI/063/2026 row is future-dated relative to this check and was not treated as published.

The DGTR case pages also expose listing/media mismatches; these were not promoted to new documents:
- PTBP, File 6/47/2024-DGTR: the case page shows a 7-Nov row, but the linked PDF first page is dated 9-Sep-2025.
- R-134a, File 6/30/2024-DGTR: the page shows an 8-Nov row, but the linked PDF first page is dated 9-Jul-2025.
- Plastic Processing Machines, File 6/09/2024-DGTR: the page/search listing dates differ, while the linked corrigendum PDF first page is dated 26-Jun-2025.
- “Radial tyres” has a dated but empty case row: file number, product, country and document details are blank.

No 2026 PDF binary for those mismatched rows was verified. No new queue IDs were added.

Sources: [SETU Notifications](https://setu.dgtr.gov.in/Notifications), [PTBP case page](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-para-tertiary-butyl-phenol), [R-134a case page](https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-duty-concerning-imports-1112-tetrafluoroethane-or-r-134a-china-pr), [Plastic Processing Machines case page](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-plastic-processing-machines-0).

### Courts and tribunals

- Supreme Court latest-order listings show 6-Nov orders uploaded on 8-Nov, but the visible latest cases are not tax matters; no new tax order body was verified.
- ITAT’s latest visible uploads are cause lists, bench notices and pronouncement lists through 6-Nov, not new substantive order bodies.
- Delhi High Court’s CUSAA 132/2022 (judgment date 6-Nov) remains an existing queue lead; the official PDF/rights issue remains unresolved. It was not duplicated or marked archived.

Sources: [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/), [ITAT What's New](https://itat.gov.in/page/whatsnew), [Delhi High Court](https://www.delhihighcourt.nic.in/web/).

### CBIC and GST Council

CBIC-GST’s visible HSNS material remains the already-represented 2026 notifications/advisories; no new tax instrument surfaced. The GST Council’s latest visible meeting material remains the 57th-meeting recommendations dated 8-Oct; those recommendations remain nonbinding until implemented through operative instruments.

Sources: [CBIC-GST](https://cbic-gst.gov.in/), [GST Council press releases](https://gstcouncil.gov.in/press-release).

## Live repository state

The latest upstream commit before this report, `ca5d98a1f6e13bc2206c0e78c6d65fc0a5952a8f`, is an autopilot refresh. Its diff changes queue/manifest timestamps and evaluation-result timestamps; it adds no queue ID and no PDF media.

| Measure | Live value |
|---|---:|
| Main SHA before this report | `ca5d98a1f6e13bc2206c0e78c6d65fc0a5952a8f` |
| Main tree SHA | `9a6d82bb0adf107924b6bb5856c9a742d6a64091` |
| Tree entries | 4,268 |
| Queue records / unique IDs / duplicates | 886 / 886 / 0 |
| Queue direct PDF URLs | 336 |
| Candidate PDF URLs / candidate-only | 58 / 53 |
| Queue records with no PDF URL | 497 |
| Manifest records | 2,708 |
| Manifest downloaded / pending | 2,707 / 1 |
| Manifest PDF records | 2,697 |
| Manifest-declared total bytes | 1,816,515,074 |
| Manifest-declared PDF bytes | 1,811,249,274 |

Current blob SHAs:
- `research/download-queue.json`: `75e59a423693e992a2d191640ac4c2530ee3783c`
- `research/download-manifest.json`: `8e1fda87d69faf1179186b55668a45a305abe9b3`
- `research/source-registry.json`: `6bcf7ab93c499c10a9427a4240f692154a882f37`
- `research/COVERAGE.md`: `cfefa7eed345d6c57a5257c4f26f6e7420937634`
- `research/backfill-plan.md`: `42b6bfe064b34d762caddaccec7e8fb624ba71ab`
- `research/LATEST.md` before this update: `825741647717efa5ece938936c341a3040cf96a6`
- `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
- `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`

The 08:21:55Z manifest summary remains a metadata snapshot: 886 queued, 0 attempted, 886 remaining, 0 new files, 0 downloaded/archived bytes and 0 item-level failures.

## PDF/LFS distinctions

- PDF paths in the live tree: **2,718**.
- LFS pointer blobs: **2,451**, totalling **321,223 bytes of pointer text**.
- Manifest-matched pointer paths: **2,430**; unmanifested pointers: **21**.
- Ordinary Git PDF blobs: **267**, totalling **258,143,183 bytes**.
- The 2,430 matched pointers declare 1,553,106,091 payload bytes. This is pointer/manifest metadata, not actual new upload volume.
- Actual new LFS bytes in this run: **0**. The full payload/hash/first-page audit remains incomplete.

Notification 121/2026 remains downloaded at 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. DGIT(Systems) Notification 3 of 2026 remains downloaded at 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Neither was requeued. Their existing pointer/manifest checks are not a fresh binary rematerialization. Notification 141/2026 remains separately archived at 323,675 bytes, SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`.

## Actions and runner blockers

- Latest workflow run #907, attempt 4: [run link](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42568170843). Its only job had zero visible steps; the log endpoint returned 404 `BlobNotFound`. No checkout, discovery script, downloader, PDF validator or runner-side host probe executed.
- Latest scheduled run visible in the current Actions list remains #903, attempt 3, failed before visible steps: [run link](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234).
- Workflow YAML still declares `21 * * * *` UTC. The workflow enabled-state flag is not exposed by the available read endpoint. The separate NeuroTrom hourly automation is confirmed enabled with an hourly RRULE and no end date.
- Current web-side checks: Income Tax e-Filing, CBIC-GST, DGTR/SETU, Supreme Court and ITAT listings responded; direct GSTAT detail pages timed out.
- No runner-side host tests occurred in this interval. Previously recorded blockers remain: eGazette strict-TLS certificate verification failure; GSTAT strict-TLS chain failures; CBIC Tax Information Portal 502/timeouts; India Code retrieval timeouts; legacy `www.incometaxindia.gov.in` HTTP-403 cooldown through 2026-11-09T17:51:15Z; CESTAT CAPTCHA gating. TLS verification remains enabled and no access control was bypassed.

## Historical gaps

Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and amendment/commencement history; Income-tax Act 2025 and Rules 1962/2026 version history; year-wise Finance Acts/Bills/memoranda (especially 1995–2014); CGST/IGST/UTGST/Compensation Acts and amendments; CBIC Rules/notifications/circulars/orders; DTAA/TIEA/MoU protocols and effective dates; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions. The subject/year catalogues are not reconciled and coverage is not complete.

No historical queue IDs were added in this interval. No completeness claim is made.
