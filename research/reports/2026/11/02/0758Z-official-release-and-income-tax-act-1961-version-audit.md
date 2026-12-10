# Official-release and Income-tax Act 1961 version audit — 2 November 2026, 13:28 IST

## Executive result

- New primary-verified tax-law publications since the previous checkpoint: **0**.
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes uploaded: **0**.
- New recent-release queue candidates: **0**.
- Historical queue candidates added: **1**.
- Existing historical candidate version metadata corrected: **1**.
- Live manifest: **2,703 records; 2,702 downloaded; 1 pending; 2,692 PDF records; 2,691 downloaded PDFs; 1,814,315,486 declared total bytes**.
- Live queue after update: **312 candidates, 312 unique IDs, zero duplicate IDs**.

This was a metadata/version-control improvement, not a new statutory publication or media-ingestion success.

## 1. New official-release sweep

### eGazette

The official recent-gazette catalogue surfaced:

- **CG-DL-E-01112026-277574**, Ministry of Finance, catalogue date 1 November 2026. The visible subject fragment is “The Sea Cargo Manifest and Transshipment Four…”. It is already in the live queue as `egazette-live-cg-dl-e-01112026-277574-candidate`. The title remains truncated; no constituent notification number, G.S.R., issue date, effective date or direct PDF URL was verified. No `/WriteReadData/2026/<id>.pdf` URL was guessed.
- **CG-DL-E-02112026-277575**, Ministry of Rural Development, Grievance Redressal Rules, 2026. This is outside the tax-law scope and was not queued.

Official discovery source: https://egazette.gov.in/RecentUploads.aspx?Category=1

Actions #633 previously parsed four Gazette listing rows with strict TLS and found no new candidate; nine item-level retries were skipped under cooldown.

### Income Tax Department

The official e-Filing latest-news index surfaced Notifications 133/2026 and 134/2026 dated 12 October. The 27 October portal card for Notification 137/2026 maps to the already archived Gazette instrument **CG-DL-E-19102026-277288**, dated 19 October 2026. The existing manifest record has a verified PDF/LFS identity; the later portal-card wording is not a separate draft or new instrument.

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

No new 2 November CBDT notification, circular, rule or order was verified.

### CBIC and GST Council

The official CBIC Tax Information Portal search index displays 28 October entries for the 09/2026 and 10/2026 rate-notification series. These candidates are already queued. The displayed index date is not treated as an instrument date, Gazette publication date or commencement date. Direct page retrieval timed out; no binary was verified.

Official sources:
- https://taxinformation.cbic.gov.in/
- https://cbic-gst.gov.in/

The latest identified GST Council press-release remains the 57th-meeting recommendations dated 8 October 2026. These recommendations remain nonbinding until implemented through operative instruments.

Official source: https://gstcouncil.gov.in/press-release

### Courts and tribunals

- Supreme Court official search-index snapshot shows three 28–29 October tax/revenue orders already queued: GUJ.STATE COOP.MARKTG.FED.LTD. v C.I.T. (Diary 2891/2011), Commissioner Commercial Tax, UP v Dhampur Sugar Mills (Diary 1423/2011), and Principal Commissioner of Income Tax v Sangeeta Sawhney (Diary 59762/2026). A fresh open of the live official Latest Orders page returns “No records found”; the three official viewer URLs are inaccessible through web retrieval. They remain listing-only candidates; no direct PDF or order body was verified.
- ITAT: visible 30 October uploads are pronouncement/cause/constitution lists, not individual substantive judgments.
- GSTAT: homepage navigation exposes an E-Journal section and the 24 September launch announcement reports judgments through 31 August 2026. The Orders index displays zero records; the individual E-Journal destination and order PDFs remain unresolved.
- CESTAT: final-order search remains CAPTCHA-gated; no bypass attempted.

Official sources:
- https://www.sci.gov.in/latest-orders/
- https://itat.gov.in/judicial/notice_board
- https://gstat.gov.in/
- https://gstat.gov.in/orders
- https://cestat.gov.in/

## 2. Historical backfill: Income-tax Act, 1961 version separation

The official India Code PDF text was reviewed to resolve whether the queued PDF represents the original Act as enacted.

Official catalogue record:
https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search

Official PDF text:
https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile

The extracted official PDF text identifies:
- **The Income-tax Act, 1961, Act No. 43 of 1961**.
- Enactment date: **13 September 1961**.
- Section 1(3) general commencement: **1 April 1962**.

However, the body includes amendment footnotes through at least:
- Act 8 of 2011.
- Act 13 of 2018, effective 1 April 2018.

Therefore, this India Code PDF is a later amended/consolidated text, **not the original as-enacted Act**. Its exact consolidation cutoff remains unknown. The web extraction yielded text, not a raw binary. No `%PDF-` signature, actual byte count, SHA-256 or LFS pointer was verified in this run. India Code reproduction terms remain unresolved.

### Queue changes

1. Updated `indiacode-income-tax-act-1961-official-text-version-status-pending`:
   - Reclassified as `historical-consolidation-candidate`.
   - Recorded amendment evidence through at least Act 13 of 2018.
   - Left the exact cutoff unknown.
   - Kept raw-binary verification and reproduction permission pending.

2. Added `indiacode-income-tax-act-1961-original-as-enacted-gazette-text-pending`:
   - Separate original-as-enacted target.
   - Act identity, enactment date and general commencement date recorded from official text/catalogue evidence.
   - No PDF URL supplied because no exact original Gazette binary was located.
   - Strict-TLS binary, first-page identity, actual bytes, SHA-256, LFS pointer and reproduction terms remain pending.

This prevents the later consolidated copy from falsely satisfying the original-as-enacted coverage target.

The Income-tax Act, 2025 original Gazette text and the Act as amended by Finance Act 2026 remain separately represented in the manifest. The final Income-tax Rules, 2026 and the 137/2026 Seventh Amendment Rules record are also already represented.

## 3. Live manifest and protected documents

Manifest blob SHA at start: `a93b25584892648e03dd28f01c539bee3d79ab80` (unchanged).

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDF records | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Manifest last updated | 2026-11-02 07:45:15 UTC |

The one pending manifest record remains Gazette 277401, Titanium Dioxide, with 821,868 declared bytes and unresolved first-page identity.

The protected documents remain downloaded and have verified manifest media records:

| Document | Actual recorded bytes | SHA-256 |
|---|---:|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

Their manifest LFS pointer sizes and OIDs match the recorded payload hashes. Neither was requeued.

## 4. Actions and LFS

Latest inspected push run: [Actions #633](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41387936704).

- Conclusion: success.
- Download attempts: 0.
- Failed attempts: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 243.
- Item-level cooldown skips: 9.
- Source registry records 30 existing priority LFS objects verified and zero priority failures; raw job log confirms `priority_lfs=success` but does not print the object count.
- Exact existing payload bytes materialized in #633: **not exposed by the job log**.

A prior registry snapshot records 34,807,855 bytes of existing payload materialization. That historical figure is not attributed to #633 and is not counted as a new upload.

Latest scheduled run visible in the existing registry: [Actions #630](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41378399914), success without ingestion. The latest inspected push run is not a scheduled run.

## 5. Source blockers and rights

- eGazette: listing discovery works with strict TLS in runner logs; direct item retrieval/identity remains subject to cooldown and host reliability. No TLS bypass.
- Income Tax e-Filing: latest-news pages accessible; the legacy Income Tax India host remains on HTTP 403 cooldown through 19:42:39 UTC.
- MEA: HTTP 403 cooldown through 23:30:05 UTC; treaty reproduction permission remains unresolved.
- CBIC Tax Information Portal: search-index result visible, but direct page retrieval timed out; no post-cooldown runner probe is evidenced.
- India Code: legacy PDF text can be extracted in web research, but the runner's previous certificate blocker remains; the canonical .gov.in portal could not be opened in this web pass. No reproduction licence verified.
- GSTAT: runner strict-TLS failures and web detail-page timeouts; E-Journal route unresolved.
- DGTR: three runner case-page timeouts in the latest inspected summary; other index pages accessible.
- CESTAT: CAPTCHA-gated final-order search.

No TLS checks were disabled, no CAPTCHA was bypassed, no third-party mirror was archived and no PDF binary was fabricated.

## 6. Historical coverage and integrity

Remaining high-value gaps:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment history.
2. Exact cutoff/version reconciliation for historical Income-tax Act, 1961 consolidations.
3. Year-wise Finance Acts, Bills and memoranda.
4. Income-tax Rules 1962/2026 amendments and corrigenda.
5. Post-2017 GST Acts and CBIC subordinate instruments.
6. DTAA/TIEA treaty versions, protocols and Indian implementing notifications.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments, including the GSTAT E-Journal corpus.
9. Reconciliation of 278 archived-but-unindexed documents.
10. Full LFS hash audit.

Latest integrity snapshot remains 2,488 tracked LFS objects, 80 hash-checked files, and `full_hash_audit=false`. The last full recursive tree audit was at 04:40:04 UTC (4,045 entries, 2,712 PDF paths, zero missing manifest paths, 20 sample/fixture extras, zero unmanifested non-sample PDFs). A recursive tree-read action was not exposed by the connected GitHub interface in this pass, so that earlier audit is not represented as a fresh 07:58 tree audit.

## 7. Repository changes

Changes committed:
- Queue: `224fd13796669ba7949b576bfa082102b1fede3c`
- Backfill plan: `19610a6c321fe0f500bf1642e246e571f778dd1c`
- Coverage: `177018f0f3a69e2dc96051c2f2e7234771645690`
- Source registry: `3a7bd4ac6e657ac1265a4bdae72838f70db2b5d1`

Manifest was not changed. No PDF or LFS media was added.

This report was created after those changes. The latest checkpoint file is updated separately.

## 8. Automation health

The separate **NeuroTrom Tax-Law Hourly Updates** automation was privately checked and is enabled, hourly, with no end date. Its current execution was recorded as in progress. It was not paused or cancelled.

The repository workflow YAML still declares cron `21 * * * *` UTC. The latest independently inspected scheduled Actions event remains #630. The repository workflow enabled-state flag is not exposed by the available GitHub interface; do not infer that it is enabled or disabled from the YAML alone.

## Final delta

**0** new primary-verified tax-law publications; **0** new PDFs; **0** new LFS bytes; **1** historical original-as-enacted candidate added; **1** existing Act 1961 candidate reclassified as a later consolidation with cutoff unknown. Manifest unchanged at 2,703 records and 1,814,315,486 declared bytes. Queue now 312 unique candidates. The separate hourly automation remains enabled.
