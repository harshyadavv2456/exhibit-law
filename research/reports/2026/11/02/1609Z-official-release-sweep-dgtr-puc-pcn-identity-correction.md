# Official release sweep and DGTR PUC/PCN identity correction — 2 November 2026, 16:09 UTC

## Executive result

- Discovery interval: 15:23:38–16:09:00 UTC.
- New primary-verified tax-law instruments: **0**.
- New official queue candidates: **0**.
- Existing candidate metadata corrections: **1** (DGTR Copolymer Polyol PUC/PCN communication).
- New PDF binaries verified for archive: **0**.
- Actual new LFS bytes: **0**.
- Downloader attempts/failures attributable to this research pass: **0 / 0**.
- Live queue: **322 documents, 322 unique IDs, 0 duplicates**.
- Live manifest: **2,703 records; 2,702 downloaded; 1 pending identity verification**.
- Manifest-declared total bytes: **1,814,315,486**.

## 1. Official DGTR publication — identity and classification correction

The official DGTR homepage's “What's New” list contains a 02-Nov-2026 entry for the anti-dumping investigation on imports of “Copolymer Polyol of hydroxyl value >= 23.5” from China PR, labelled “PUC/PCN Methodology”. The official download link resolves to:

- Listing page: https://dgtr.gov.in/en
- Official PDF link: https://dgtr.gov.in/sites/default/files/2026-11/PUC%20PCN%20Notification%20%285%29.pdf
- Observed redirect target: https://dgtr.gov.in/sites/default/files/2026-11/PUC%20PCN%20Notification%20(5).pdf
- Case page: https://dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-copolymer-polyol-hydroxyl-value-235

The official PDF text view exposes these first-page fields:

- File No. **6/66/2026-DGTR**
- SETU Case ID **AD/OI/067/2026**
- Date **02 November 2026**
- Subject: scope of PUC and PCN methodology for the Copolymer Polyol anti-dumping investigation.

The document text states that Polyester Polyol having hydroxyl value >= 23.5 is outside the PUC scope; no PCN methodology was proposed; interested parties were asked to submit questionnaire responses by **17 November 2026**. It describes tariff heading 3907 as indicative only and says the PUC description, not the tariff classification, determines investigation scope.

**Legal classification:** this is a procedural trade-remedy communication, not a Gazette notification and not a customs-duty-imposing instrument. It is retained as adjacent customs/trade-remedy material, separate from enacted tax law. No effective or commencement date is stated.

### Reproduction rights

DGTR Website Policy: https://dgtr.gov.in/en/website-policy

- Section 1 requires prior email permission before reproducing website material, with accurate reproduction and source acknowledgement.
- Section 2 permits direct links to DGTR-hosted information without prior permission.

Therefore the queue entry retains the official URL and verified text metadata, but remains on a reproduction-permission hold. No PDF bytes were downloaded, copied into the repository, hashed, or archived. No size, SHA-256, %PDF- signature, or LFS pointer is claimed.

The queue record was corrected from a generic “investigation notification” description to “PUC/PCN scope clarification and methodology communication”; the misleading notification classification was removed. The existing candidate ID was preserved and no duplicate was added.

## 2. Other official-source checks

| Official source | Finding in this pass | Limitation |
|---|---|---|
| eGazette | 02-Nov Gazette 277575 is Rural Development Grievance Redressal Rules 2026, outside tax-law scope. | Homepage open failed in web retrieval; no runner probe in this pass. |
| CBIC Tax Information Portal | Search result shows latest visible portal update 28-Oct-2026. | Direct page open timed out in web research; no new instrument verified. |
| Income Tax e-Filing/Department | Bounded official-domain searches produced no new dated 02-Nov instrument. | No fresh runner probe; legacy www.incometaxindia.gov.in remains on HTTP 403 cooldown through 19:42:39Z in the manifest snapshot. |
| GST Council | Latest visible press release remains 57th-meeting recommendations dated 08-Oct-2026. | Recommendations are nonbinding until implemented through operative instruments. |
| Supreme Court | 02-Nov homepage updates are administrative/listing notices. | No new substantive tax judgment/order verified. |
| ITAT | 02-Nov uploads are bench/cause-list/constitution material. | No new substantive judgment PDF verified. |
| GSTAT | Official orders page returned zero records; E-Journal announcement covers judgments through 31-Aug-2026. | Actions #641 had four strict-TLS issuer-chain failures. |
| CESTAT | Official case-status pages show selected appeals under Final Order 86223-86232/2026 dated 08-Oct-2026. | Other directly opened case pages conflict; official order search is CAPTCHA-gated; no order PDF verified. |
| India Code | No fresh historical binary retrieval in this pass. | Original/as-enacted Income-tax Act 1961 remains unresolved. |

The 02-Nov DGTR PUC/PCN item was already present in the live queue before this pass; this run enriched its exact identity and legal classification rather than adding another candidate.

## 3. Live repository state at start

- Main SHA: `0b39044a648facb77d87374c933721f1b3e8aaec`
- Root tree SHA: `aa49d2927c96da1f9216afbca8513ffa71c5883a`
- Queue blob before update: `827d982053546431cce62d99dd1e0b62c56700ec`
- Manifest blob: `f3ab4b773fd3c92ad4c8e69ec3bf3a74df72768a`
- Source-registry blob before update: `b0f28357821ad43ede39611939eee78fa2be3ad4`
- Recursive tree: 4,056 entries, 2,712 PDF paths, not truncated.
- Manifest PDF paths: 2,692; missing from tree: 0.
- Extra PDF paths: 20, all sample/fixture files.
- Unmanifested non-sample PDFs: 0.

### Manifest counts and bytes

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |

The one pending PDF record remains Gazette 277401 (Titanium Dioxide), awaiting first-page identity verification.

### Protected notifications

- CBDT Notification 121/2026 remains downloaded: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both are present in the manifest as downloaded, with verified media records; Actions #641 checked their first-page/payload integrity and matching LFS pointer OIDs/sizes. Neither was requeued.

## 4. Workflow evidence — do not confuse success with ingestion

Latest inspected Actions ingestion run:

[Run #641](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41454907294)

- Event: workflow_dispatch; conclusion: success.
- Started: 13:39:45Z; completed: 13:45:15Z.
- Download attempts: 0; failures: 0; new verified PDFs: 0; actual new LFS bytes: 0.
- Permission skips: 251; eGazette per-item retry cooldown skips: 9.
- Portal pages checked: 40; index failures: 7 (4 GSTAT strict-TLS issuer failures; 3 DGTR timeouts).
- Existing priority LFS objects verified: 30; failures: 0.
- Existing LFS payload bytes materialized: 34,807,855 (not new uploads).
- Constituent mappings pending: 2; explicit rechecks pending: 1.

Latest observed scheduled Actions run:

[Run #638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511)

- Event: schedule; conclusion: success; started 11:17:00Z; completed 11:20:03Z.
- Download attempts: 0; failures: 0; new PDFs: 0; new LFS bytes: 0.
- Permission skips: 245; source cooldown skips: 9; queue remaining: 313.

The workflow YAML still declares cron `21 * * * *` UTC. Schedule events for 12:21, 13:21, 14:21 and 15:21 UTC were not present in the current Actions listing. The next 16:21 UTC slot had not yet occurred at this checkpoint. The repository workflow's independent enabled-state API flag is not directly exposed by the available GitHub read interface; no claim is made that it is verified enabled.

The manifest's embedded summary timestamped 15:41:04Z reports 0 attempts, 0 new files, 0 archived bytes, 0 failures, 252 permission skips, 9 per-item eGazette cooldown skips, and manual cooldown hosts www.incometaxindia.gov.in/www.mea.gov.in. No corresponding visible Actions run was found, so this embedded summary is not attributed to run #641. Its permission-skip count (252) differs by one from #641's job log (251); both values are retained with their distinct provenance.

## 5. Historical backfill and integrity gaps

Historical coverage remains incomplete:

1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. CGST, IGST, UTGST and Compensation legislation/amendments.
5. CBIC notifications, circulars, orders and corrigenda.
6. DTAA/TIEA texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. 278 archived-but-unindexed documents.
10. Full LFS audit: 2,488 tracked objects; only 80 hash-checked.

No subject/year catalogue family is complete. The CESTAT Final Order 86223-86232/2026 candidate remains pending because official case pages conflict and the direct order PDF is unresolved; no CAPTCHA bypass or third-party media was used.

## 6. Automation status

The separate NeuroTrom Tax-Law Updates automation was privately checked and remains enabled with an hourly recurrence and no end date. The repository workflow cron remains present in YAML, but its independent enabled-state API flag was not directly verified.

## Final delta

No new primary-verified tax-law instrument, no new queue ID, no new PDF, and no new LFS bytes. One existing DGTR candidate was corrected using official PDF text and policy evidence; reproduction remains permission-held. Queue remains 322 unique IDs. Manifest remains 2,703 records and 1,814,315,486 declared bytes. Coverage remains incomplete.
