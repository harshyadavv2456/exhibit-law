# Live-first official release sweep — Notification 139/2026 source resolution

**Run time:** 3 November 2026, 15:35 IST (2026-11-03T10:05:02Z)  
**Discovery window:** 2026-11-03T09:11:12Z–2026-11-03T10:05:02Z  
**Main SHA at start:** a0e23387ae615ffc7d6a78be7ac793461296bab1  
**Tree SHA at start:** 049d071da309e957aeb5358b791ba5a21b0a4131

## Executive delta

One new official Income Tax e-Filing news row dated **3 November 2026** surfaced **CBDT Notification No. 139/2026**, dated **30 October 2026**. The linked official PDF text view was parsed as four pages. Page 1 identifies G.S.R. 961(E), the Income-tax (Eighth Amendment) Rules, 2026 and Rule 189A. The full PDF text contains Notification No. 139/2026 and Form No. 112A. Rule 1(2) says the Rules commence on publication in the Official Gazette, so the effective date is 30 October 2026.

The candidate already existed in the queue but had been misclassified as historical because the portal crawler retained the generic link text “Click here” and no publication date. It was promoted to recent-official-release and given the verified issue/publication/effective date. A same-date/same-subject eGazette 277540 candidate was consolidated into it as a high-confidence catalogue match; the eGazette URL is retained as an alternate official URL. The eGazette binary itself was not independently retrieved or byte-compared, so the Gazette association remains explicitly marked as a catalogue/date/subject match.

**No new PDF was archived.** A raw-binary download attempt from the orchestration container failed without returning bytes. There is no %PDF- signature check, actual byte count, SHA-256 or LFS pointer for Notification 139/2026. It is not in the manifest and must not be described as archived.

## Notification 139/2026 — primary-source details

- Official listing: [Income Tax Department latest news](https://www.incometax.gov.in/iec/foportal/latest-news), row dated 03-Nov-2026.
- Official PDF: [Notification-No-139-2026.pdf](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf).
- Official reproduction policy: [Website policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies). It permits accurate reproduction with source acknowledgement and excludes third-party material.
- Instrument: CBDT Notification No. 139/2026, G.S.R. 961(E), New Delhi, 30-Oct-2026.
- Rules: Income-tax (Eighth Amendment) Rules, 2026; amends the Income-tax Rules, 2026 by inserting Rule 189A and Form No. 112A.
- Statutory basis visible in the PDF: sections 533, 352(4) (Table Sl. No. 8) and 354A of the Income-tax Act, 2025 (30 of 2025).
- Commencement: Rule 1(2) says the Rules come into force on publication in the Official Gazette; publication date 30-Oct-2026.
- First-page text view: Ministry of Finance / Department of Revenue / CBDT; G.S.R. 961(E); Income-tax (Eighth Amendment) Rules, 2026; Rule 189A.
- Full-document text view: Notification No. 139/2026 and Form No. 112A.
- Media status: raw binary not obtained; byte count/hash/LFS pointer pending; manifest unchanged.

### Cooldown

The existing queue candidate's last_attempt_at_utc was preserved at **2026-11-03T09:23:34Z**. Actions #657 reported 10 per-item retry-cooldown skips on egazette.gov.in and www.incometax.gov.in. The candidate's next eligible time is recorded as **2026-11-04T09:23:34Z**. No timestamp was reset and no cooldown was bypassed.

## Other official-source checks

- **CBIC-GST:** Homepage and [Notification No. 03/2026-HSNS Cess PDF](https://cbic-gst.gov.in/pdf/Notification%20No%2003_2026%20-%20HSNS%20CESS.pdf) were accessible. The two-page PDF identifies G.S.R. 381(E), dated 20-May-2026, Health Security se National Security Cess (Second Amendment) Rules, 2026; effective on Gazette publication. This is already downloaded in the manifest: 578,866 bytes, SHA-256 062a8542511a587b2c778af42ac3955591b83365c5834da095273375edb90cd7; LFS pointer OID and size match. It was not requeued or reuploaded.
- **CBIC Tax Information Portal:** root retrieval timed out; no new 03-Nov item verified.
- **GST Council:** 57th-meeting recommendations dated 08-Oct remain latest visible press release; recommendations remain nonbinding until implemented by operative instruments.
- **DGTR:** 02-Nov Copolymer Polyol PUC/PCN methodology communication is already queued; procedural, not a duty-imposition notification.
- **GSTAT:** official search result confirms the 24-Sep E-Journal announcement reporting judgments through 31-Aug-2026; the index candidate is already queued. Direct GSTAT page timed out; no case-level judgment PDF verified.
- **Delhi High Court:** official combined pronouncement schedules for 02-Nov (6 pages) and 03-Nov (14 pages) were text-inspected. Searches for tax, GST, customs and excise returned no matches. These are schedules, not judgment bodies; no tax case candidate was added.
- **Supreme Court:** 03-Nov cause list is a listing, not a judgment; no new latest-order tax body was verified.
- **ITAT:** cause/pronouncement lists are procedural; no individual substantive order body verified.
- **CESTAT:** final-order search remains CAPTCHA-gated; no bypass.
- **India Code / MEA:** no new Act/treaty identified; MEA direct access returned HTTP 403. Original/as-enacted Income-tax Act 1961 remains an open historical gap.

## Actions and ingestion

[Actions run #657](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41612215328) was a manual workflow_dispatch, conclusion success, not a scheduled event.

| Metric | Result |
|---|---:|
| Workflow download attempts | 0 |
| Workflow failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 256 |
| Per-item retry-cooldown skips | 10 |
| Existing priority PDFs verified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/first-page failures | 0 |

The 34,807,855 bytes are existing payloads, not new uploads. Notification 121/2026 and DGIT(Systems) Notification 3/2026 were among the 30 verified payloads. Their current Git LFS pointer OIDs/sizes match the manifest:

- Notification 121/2026: 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.

## Live repository state

- Manifest: 2,704 records; 2,703 downloaded; 1 pending identity review; 2,693 PDF records; 2,692 downloaded PDFs; **1,814,974,366 declared bytes**.
- Pending identity review: Gazette 277401 (Titanium Dioxide).
- Queue after metadata dedup: **326 candidates, 326 unique IDs, 0 duplicate IDs**; 214 populated PDF URLs, 112 blank.
- The manifest's #657 summary remains timestamped 09:43:37Z and records 327 queued at that time. The live queue was subsequently deduplicated to 326. The manifest was not edited because no PDF media was added.
- Full recursive tree at start: 4,077 entries, not truncated. The last recorded inventory identified 278 archived-but-unindexed documents. The last full LFS hash audit checked 80 of 2,488 tracked objects.

## Source blockers and limits

- eGazette direct 277540 PDF remains unresolved; alternate official e-Filing PDF text is now available.
- www.incometax.gov.in raw binary download from the orchestration container failed; workflow item cooldown until 2026-11-04T09:23:34Z.
- www.incometaxindia.gov.in prior 11 HTTP 403 failures; source cooldown through 2026-11-03T20:15:24Z.
- taxinformation.cbic.gov.in root timeout.
- gstat.gov.in direct timeout; E-Journal index candidate already queued.
- www.mea.gov.in HTTP 403.
- itat.gov.in individual order PDF retrieval remains unresolved after prior HTTP 502.
- cestat.gov.in CAPTCHA-gated.
- DGTR prior catalogue timeouts and reproduction-permission holds remain.

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party PDF was added to the official archive.

## Historical work remaining

No new historical candidate or PDF was added this run. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment chains/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially unresolved 2010–2014 originals.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year family is complete.

## Scheduling

The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled hourly with no end date; its current run was marked in progress. The repository workflow YAML declares cron 21 * * * * UTC. Latest observed scheduled Actions run remains #651 at 02:55:57Z; #657 was manual. Repository workflow enabled-state API was not directly verified.

No workflow YAML, manifest or LFS media was changed in this run. Main SHA at start: a0e23387ae615ffc7d6a78be7ac793461296bab1.
