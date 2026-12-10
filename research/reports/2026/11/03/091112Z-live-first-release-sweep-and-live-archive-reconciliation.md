# NeuroTrom AI Tax-Law Collector — live-first release sweep and archive reconciliation

**Checked:** 3 November 2026, 14:41 IST (2026-11-03T09:11:12Z)  
**Previous persisted checkpoint:** 2026-11-03T08:16:07Z  
**Main at start:** `4e18557759f843f855dc2fb5e69e9a1800e77a1c`  
**Tree at start:** `d40c1f982cfbe02b4571048b3700a96224771369`

## Executive result

No new primary-verified Indian tax-law instrument was identified in this discovery window. No new queue candidate, historical candidate, verified PDF or LFS byte was added. The queue and manifest were left unchanged.

One existing source-resolution record was improved: visual inspection of the official Income Tax Department-hosted Notification 137/2026 PDF confirms the first-page date and G.S.R. number that the text extraction omitted. This is a metadata/source-evidence correction for an already archived item, not a new archive object.

## Official-source discovery

| Source | Current finding | Disposition |
|---|---|---|
| Income Tax e-Filing | Latest dated news row: 27-Oct-2026. Linked official PDF is Notification 137/2026, G.S.R. 901(E), dated 19-Oct-2026; it comes into force on Gazette publication. | Existing Gazette 277288 record retained; no requeue or duplicate media. |
| CBIC Tax Information Portal | Latest visible dated batch remains 28-Oct-2026, including Notification 10/2026-Central Tax (Rate). | Existing candidates already queued; direct retrieval/terms remain blockers. |
| GST Council | Latest press release remains 57th-meeting recommendations dated 08-Oct-2026. | Nonbinding recommendations; no new item. |
| DGTR | 02-Nov Copolymer Polyol PUC/PCN methodology communication is the latest dated new item on the official homepage. | Already queued; procedural trade-remedy material, not a duty notification; prior permission required before reproduction. |
| eGazette | Direct homepage retrieval timed out in this web pass. Actions #656 strict-TLS discovery queued zero new candidates. | Gazette 277588 remains unclassified; direct PDF was previously HTTP 502 and cooldown remained active at checkpoint. |
| Supreme Court | Official 03-Nov cause list exists, but cause lists are not judgments. Latest Orders page returned “No records found”. | No new substantive tax judgment/order verified. |
| High Courts / ITAT / CESTAT / GSTAT | No new substantive tax judgment body verified. Existing retrieval blockers remain. | No new candidate or media. |

Official source links:
- Income Tax latest news: https://www.incometax.gov.in/iec/foportal/latest-news
- Notification 137/2026 PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council press releases: https://www.gstcouncil.gov.in/press-release
- DGTR: https://dgtr.gov.in/en
- Supreme Court cause list: https://www.sci.gov.in/cause-list/
- Supreme Court latest orders: https://www.sci.gov.in/latest-orders/

## Notification 137/2026 — corrected source evidence

The current Income Tax e-Filing latest-news row is dated 27-Oct-2026 and describes the change as “proposed”. Its linked official two-page PDF is a final Gazette notification. Visual inspection of page 1 confirms:
- Notification No. 137/2026;
- G.S.R. 901(E);
- New Delhi, 19 October 2026;
- Income-tax (Seventh Amendment) Rules, 2026;
- Rule 281A and Form 173A;
- commencement on the date of publication in the Official Gazette.

The existing manifest record is Gazette 277288, already downloaded at 2,070,763 bytes with SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`. The alternate e-Filing PDF was inspected for identity but was not separately downloaded, hashed or added to LFS. No requeue.

## Actions #656 — actual log metrics

[Actions run #656](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41597286675)

- Event: `workflow_dispatch` (manual), not scheduled.
- Conclusion: success.
- Download attempts: 0.
- Download failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 256.
- Source cooldown skips: 9.
- Manual source cooldown skips: 9 (same skipped candidates, not additive).
- Existing priority PDFs reverified: 30.
- Existing payload bytes reverified: 34,807,855.
- Priority media/first-page failures: 0.

The 34,807,855 bytes are existing archive media, not new uploads. Workflow success here means the job completed; it does not mean ingestion progressed.

## Live main / tree / queue / manifest

| Item | Live value |
|---|---|
| Main SHA at start | `4e18557759f843f855dc2fb5e69e9a1800e77a1c` |
| Root tree SHA | `d40c1f982cfbe02b4571048b3700a96224771369` |
| Tree entries | 4,076, not truncated |
| PDF paths in tree | 2,713 |
| Manifest PDF paths | 2,693; 0 missing from tree |
| Extra sample/fixture PDF paths | 20 |
| Queue records / unique IDs | 326 / 326 |
| Duplicate queue IDs | 0 |
| Queue nonempty `pdf_url` fields | 214 |
| Queue blank `pdf_url` fields | 112 |
| Populated URLs ending literally in `.pdf` | 132 |
| Manifest records | 2,704 |
| Downloaded / pending records | 2,703 / 1 |
| PDF records / downloaded PDFs | 2,693 / 2,692 |
| Total manifest-declared bytes | 1,81,49,74,366 |
| Declared PDF-path bytes | 1,80,97,08,566 |
| Downloaded PDF-path bytes | 1,80,88,86,698 |

Queue blob: `db4fe45d2f2f43949b69b78057cf0e66d8c39afa` (updated 07:44:48Z).  
Manifest blob: `5f1aa78a51755bbc375f4aee80296b386343245d` (updated 08:19:51Z).

A populated `pdf_url` field is not proof of a direct PDF binary. Only 132 of the populated URLs have a literal `.pdf` suffix; viewer endpoints may still return PDFs, but each must be tested and validated.

The previous checkpoint reported 213/113 for populated/blank `pdf_url` fields. Recounting the live queue blob gives 214/112; total queue size and IDs are unchanged. This corrects the count, not the queue.

## Protected notifications and pending identity

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. Current LFS pointer OID and size match the manifest; actual payload and first page passed Actions #656.
- DGIT(Systems) Notification 3/2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Current LFS pointer OID and size match the manifest; actual payload and first page passed Actions #656.
- Neither protected notification was requeued.
- Gazette 277401 (Titanium Dioxide) remains the single pending manifest identity review; it is not counted as verified media.

## Source blockers

- Reproduction permission remains the largest gate: 256 queue candidates were skipped.
- eGazette: active source cooldown through 09:35:39Z at this checkpoint; direct 277588 retrieval previously returned HTTP 502; strict TLS remains enabled.
- Legacy `www.incometaxindia.gov.in`: 11 prior HTTP 403 responses; cooldown through 20:15:24Z.
- GSTAT: four prior strict-TLS issuer/handshake failures and current web timeouts.
- DGTR: three runner catalogue timeouts; PUC/PCN candidate requires prior permission before reproduction.
- CBIC Tax Information Portal: direct retrieval timeouts and reproduction-terms review.
- ITAT: direct listing HTTP 502; individual Special Bench PDFs unresolved.
- CESTAT: CAPTCHA-gated case-law search; no bypass.
- Supreme Court: latest-orders page had no records; case-level searches may be CAPTCHA-gated.
- No TLS verification, CAPTCHA or source permission control was bypassed.

## Historical backfill priorities

The last recorded inventory identified 278 archived-but-unindexed documents. The last full LFS audit checked 80 of 2,488 tracked objects. Full LFS hash reconciliation and subject/year catalogue reconciliation remain incomplete.

Highest-value gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 amendment chain and corrigenda.
3. Finance Acts, Bills and memoranda by year, including unresolved 2010–2014 originals.
4. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year family is complete.

## Scheduling and repository changes

The live workflow file `.github/workflows/ingest-official-pdfs.yml` still declares cron `21 * * * *` UTC. Latest observed scheduled event is #651 (02:55:57Z); latest run overall is #656 (manual, 07:35:07Z). No scheduled event after #651 appears in the latest run list through 07:35Z; scheduled slots 03:21–08:21Z are not observed and the 09:21Z slot had not yet arrived. The repository workflow enabled-state flag remains unverified.

The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled, hourly and without an end date.

This reconciliation changes only:
- `research/LATEST.md`
- `research/COVERAGE.md`
- `research/source-registry.json`
- this report

Queue, manifest, backfill plan, workflow, PDF media and LFS objects are unchanged. No new PDF is claimed.
