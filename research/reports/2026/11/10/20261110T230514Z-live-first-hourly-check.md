# Live-first hourly discovery and archive audit

**Check time:** 2026-11-11 04:35:14 IST (2026-11-10T23:05:14Z)  
**Discovery window:** 2026-11-10T21:06:45Z to 2026-11-10T23:05:14Z  
**Repository:** https://github.com/harshyadavv2456/NeuroTrom-legal  
**Live main SHA at start:** c4084933e84823507e4157bf4e81b8775b49dcbc  
**Tree read:** 4,304 entries; current queue and manifest blob SHAs are recorded below.

## Executive delta

- New unrepresented binding tax instruments: **0**.
- New substantive tax judgment/order bodies: **0**.
- New current-release queue IDs: **0**.
- New historical queue IDs / newly resolved complete official historical PDF URLs: **0 / 0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes uploaded: **0**.
- The two 10-Nov DGTR items already in the queue remain permission-gated: the Copolymer Polyol questionnaire-response timeline extension (AD/OI/067/2026) and the Copper Tubes and Pipes CVD PUC/PCN methodology notice (CVD/SSR/001/2026). They are procedural investigation documents, not duty-imposition notifications. The 09-Nov Aluminium Extrusion initiation and Clavulanic Acid timeline extension are also already queued. No duplicate IDs were added.
- The 10-Nov eGazette Ministry of Finance row CG-DL-E-10112026-277819 remains generic index metadata only; it was not classified as a tax instrument. The older 05-Nov “Provisional Assessment” lead CG-DL-E-05112026-277715 remains unresolved after the official PDF returned 502 in the prior check.
- No repository queue or manifest mutation was made in this discovery pass. A metadata-only audit report and coverage/source-registry checkpoints were written separately; no PDF media was written.

## Official new-release discovery

| Official source | Current result |
|---|---|
| Income Tax Department e-Filing Latest News — https://www.incometax.gov.in/iec/foportal/latest-news | Latest dated entries remain 06-Nov Notification 141/2026 (notification date 04-Nov; stated effect from 01-Apr-2026) and 03-Nov Notification 139/2026 (notification date 30-Oct). Both are already represented. The 27-Oct Seventh Amendment Rules item is a proposal, not an enacted rule. |
| CBIC Tax Information Portal — https://taxinformation.cbic.gov.in/ | Search surface still exposes the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) batch. Direct open returned 502; no 09–11 November instrument was verified. |
| GST Council — https://gstcouncil.gov.in/press-release and https://gstcouncil.gov.in/hi/faq | Latest substantive press release and FAQs remain the 57th Meeting recommendations dated 08-Oct-2026. Recommendations remain nonbinding until implemented through operative instruments. |
| eGazette — https://egazette.gov.in/ | The 10-Nov Ministry of Finance row CG-DL-E-10112026-277819 is generic/index-only and was not classified. The prior 05-Nov PDF lead returned 502; the previously recorded GitHub Actions strict-TLS failure remains unresolved. No TLS bypass was used. |
| Supreme Court — https://www.sci.gov.in/ | Latest visible judgment uploads remain dated 06-Nov. Orders uploaded on 10-Nov include Preeti Bansal (order date 29-Oct); the title does not establish a tax nexus and the linked viewer returned a loading shell. No new substantive tax order body was verified. |
| ITAT — https://itat.gov.in/page/whatsnew and https://itat.gov.in/judicial/notice_board | 10-Nov uploads include 11-Nov pronouncement/cause lists and bench notices. These are listing records, not individual substantive order bodies. |
| CESTAT — https://cestat.gov.in/noticestatus | Latest visible upload is a 09-Nov weekly customs dispatch report. It is not an individual final order. The final-order search remains CAPTCHA-gated; no bypass attempted. |
| Historical statutory sources — India Code / Legislative Department | The official Legislative Department repeal table identifies the Income-tax Act, 1961 as Act 43 of 1961 and records its repeal by the Income-tax Act, 2025, but it is not the original 1961 Act text. The India Code Circular No. 1/2011 explains the Finance Act, 2010; it is explanatory guidance, not the enacted Finance Act. No original as-enacted Income-tax Act, 1961 or complete official Finance Act, 2010 PDF was resolved. |

## Live repository snapshot

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 890 / 890 / 0 |
| Queue records with direct PDF URL | 340 |
| Candidate PDF URL records / candidate-only | 62 / 55 |
| Records with neither direct nor candidate PDF URL | 495 |
| Queue records without a direct PDF URL | 550 |
| Manifest records | 2,708 |
| Manifest status: downloaded / pending identity | 2,707 / 1 |
| Manifest PDF-path records | 2,697 |
| Manifest declared bytes, all records | 1,816,515,074 |
| Manifest-declared PDF bytes | 1,811,249,274 |
| Structured media-verification records / recorded actual bytes | 33 / 36,369,157 |

The sole pending manifest record remains `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` with `pending_identity_verification`.

### Tree and LFS crosswalk

- Live tree: 2,718 PDF paths; 2,451 LFS pointer-text files (321,223 pointer-text bytes); 267 ordinary-Git PDFs (258,143,183 bytes).
- Manifest-tracked LFS pointers: 2,430, with 1,553,106,091 manifest-declared payload bytes.
- All 2,697 manifest PDF paths exist in the live tree.
- 21 PDF paths are unmanifested pointer-text files (one Finance Act 2025 path and 20 sample paths).
- Pointer-text bytes are not LFS payload bytes. The 1,553,106,091 figure is manifest-declared payload size, not a fresh full-payload download/rehash. A full LFS payload audit was not performed this pass.

### Protected notifications

- Notification 121/2026: manifest status `downloaded`; media verification `verified`; first page identifies “CBDT Notification No. 121/2026, G.S.R. 830(E)”; `%PDF-` signature recorded; 421,278 actual bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live pointer text OID and size match.
- DGIT(Systems) Notification 3 of 2026: manifest status `downloaded`; media verification `verified`; first page identifies “DGIT(Systems) Notification No. 3 of 2026, Form 98”; `%PDF-` signature recorded; 929,515 actual bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live pointer text OID and size match.
- Their stored media-verification records date from 2026-11-01T23:17:11Z. This pass rechecked the live manifest and pointer text, not the underlying LFS payload bytes. Neither document was requeued.

### Collector summary versus Actions

The live manifest’s latest collector summary is timestamped **2026-11-10T22:26:28Z**: 890 queued; 0 attempted; 890 remaining; 0 new files; 0 bytes downloaded/archived; 0 document-level failures; 766 permission skips; 15 per-item retry-cooldown skips; no source-cooldown skips; manual cooldown for `www.incometaxindia.gov.in` remains until **2026-11-11T18:43:38Z** after 11 HTTP 403 responses. This summary is not an Actions execution result.

The workflow `.github/workflows/ingest-official-pdfs.yml` remains configured with cron `21 * * * *` UTC and discovery steps before LFS verification and ingestion. The transport script retains strict TLS (`CERT_REQUIRED`, hostname checking, certifi trust) and first-page identity validation.

- [Actions run #918](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42899492306), attempt 1: failed before visible steps; job 130121336271 had zero steps; log retrieval returned 404 `BlobNotFound`.
- An authorized rerun was requested. Attempt 2 also completed as **failure before visible steps**; job 130195992228 had zero steps and log retrieval again returned 404 `BlobNotFound`.
- No runner was allocated in either attempt. Consequently there was no collector execution and no runner-side source-host reachability test. The rerun request being accepted is not a workflow success.
- The live Actions listing still showed #918 as the latest run; no #919 was visible at check time.

## Source-host observations and blockers

**Web/index surfaces responded:** `www.incometax.gov.in`, `gstcouncil.gov.in`, `sci.gov.in`, `itat.gov.in` (search-indexed listings), `cestat.gov.in` / `cis.cestat.gov.in` (notice listing), `dgtr.gov.in`, `setu.dgtr.gov.in`, `legislative.gov.in`, and `indiacode.nic.in`. These are web-research observations only, not runner tests.

**Limited or blocked:** `taxinformation.cbic.gov.in` direct open returned 502; `egazette.gov.in` retains the prior strict-TLS certificate-chain failure and the earlier 502 PDF response; `gstat.gov.in` retains a prior strict-TLS certificate-chain failure; `www.mea.gov.in` previously returned 403; CESTAT final-order search is CAPTCHA-gated; `www.incometaxindia.gov.in` remains on manual HTTP 403 cooldown through 2026-11-11T18:43:38Z. No TLS verification was disabled and no CAPTCHA or access control was bypassed.

## Historical coverage gaps remaining

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 as-enacted text, commencement notifications and version history.
3. Central Finance Acts, Bills and memoranda by year, especially 2009–2014.
4. Income-tax Rules, 1962 and 2026, amending notifications, corrigenda, forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, Rules, CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date reconciliation.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; cause lists, pronouncement lists and dispatch reports are discovery indexes, not decisions.
8. Full LFS payload re-download/rehash and reconciliation of 21 unmanifested PDF pointer paths.

**Coverage remains incomplete.** No completeness claim is made.