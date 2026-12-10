# Live release sweep, customs secondary leads and archive crosswalk

**Checked:** 2 November 2026, 20:53 IST (15:23:38 UTC)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `89d6a091dad97b2a001673290b42d774e893ee31`  
**Root tree at start:** `96b76bf255a3215f4be919b35f2fd6c81c76b221`  
**Queue blob at start:** `b42236503c9286f0e31bb131ee21503dd68c0d0b`  
**Manifest blob:** `3680d34bbc707e7a1316405b73e1ff5fcf004cc9`

## 1. New-release discovery

The official-source sweep found no newly published, primary-verified Indian tax-law instrument in the 14:44:24–15:23:38 UTC interval. The official eGazette homepage's latest visible 2-Nov extraordinary uploads are not tax-law instruments. The Ministry of Finance listings of interest from 30-Oct and 1-Nov were reconciled against the live archive rather than duplicated.

### Existing official Gazette media reconciled

| Gazette | Official instrument identity | Live manifest/media | Current validation |
|---|---|---|---|
| 277530, published 30-Oct-2026 | Notification 89/2026-Customs (N.T.), S.O. 5914(E) | Downloaded; 734,252 bytes; SHA-256 `83b4c7554efde3453725784cdffe5277833ada14cf7e98263e01fd89eb4615c7` | Actions #641 revalidated the LFS payload, first-page issue identity and full-document text match for Notification 89/2026 and S.O. 5914(E) |
| 277559, published 31-Oct-2026 | Central Excise Notifications issue; constituent mapping pending | Downloaded; 1,294,625 bytes; SHA-256 `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572` | Actions #641 revalidated the LFS payload and issue-level first page. The reported Notifications 55/2026 and 56/2026 are not independently mapped; do not count them as separately verified |

Official eGazette catalogue: [Gazette homepage](https://egazette.gov.in/). The current manifest records the official source/final URLs for both archived issues. The Actions log independently confirms the media verification. These are existing archive records, not new downloads in this checkpoint.

### Existing queued candidates enriched, not promoted

- **Gazette 277540 — Income-tax Rules 2026 NPO merger amendment:** the official listing and direct official PDF URL are already in the queue. Secondary reporting identifies Notification 139/2026, G.S.R. 961(E), Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A, reportedly commencing on Gazette publication. The notification number, G.S.R. and operative text remain secondary-only until the official PDF is downloaded, parsed and identity-matched. [Secondary report](https://taxguru.in/income-tax/income-tax-eighth-amendment-rules-2026-cbdt-prescribes-merger-conditions-registered-non-profit-organisations.html).
- **Gazette 277574 — Sea Cargo Manifest and Transshipment:** the official listing confirms a Ministry of Finance entry dated 1-Nov-2026, but no direct official PDF URL has been resolved. Secondary reporting identifies Notification 90/2026-Customs (N.T.), G.S.R. 965(E), and a Fourth Amendment; these details remain unverified. [Secondary listing](https://www.gazettetracker.com/g/CG-DL-E-01112026-277574).
- **CBIC Circular 47/2026-Customs:** secondary sources report a circular dated 1-Nov-2026 on phased SCMTR export-message transition, with a transition schedule ending 31-Jan-2027 and no penal action during implementation. The exact official CBIC listing/PDF was not located in this sweep. One candidate was added with `primary_source_verified=false`, blank `pdf_url`, no official publication/effective date and explicit discovery-only secondary URLs. [Secondary report](https://taxguru.in/custom-duty/cbic-circular-no-47-2026-customs-phased-scmtr-export-message-transition-31-january-2027.html). This source is not used for media retrieval or archival.

Other existing queued candidates include Customs Notification 35/2026 (cotton exemption/Gazette 277542), GST Circulars 265/11/2026-GST and 266/12/2026-GST, and Notifications 10/2026-Integrated Tax (Rate) and 10/2026-Union Territory Tax (Rate). Their official URLs/identity/binary states remain as recorded in the queue; none was requeued here.

## 2. Queue delta

- Before: 321 documents, 321 unique IDs.
- Added: 1 secondary-only candidate, `cbic-circular-47-2026-customs-scmtr-secondary-lead`.
- Enriched: existing 277540 and 277574 candidates with clearly separated secondary identity leads.
- After: **322 documents, 322 unique IDs, zero duplicates**.
- Serialized UTF-8 byte count: **1,038,099**.
- No candidate was created for Gazette 277530 or 277559 because both are already downloaded in the manifest.

## 3. Live manifest and tree audit

Manifest blob `3680d34bbc707e7a1316405b73e1ff5fcf004cc9` (last updated 2026-11-02T14:58:53Z):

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

The sole pending manifest PDF remains Gazette 277401 (Titanium Dioxide), awaiting explicit first-page/identity recheck.

Recursive tree `96b76bf255a3215f4be919b35f2fd6c81c76b221`: 4,055 entries, 2,712 PDF paths, not truncated. All 2,692 manifest PDF paths exist in the tree; 20 extra PDF paths are sample/fixture files; zero unmanifested non-sample PDFs.

The 2,488 tracked LFS objects and 80 hash-checked objects are the last full integrity-audit baseline; a complete hash audit remains outstanding.

## 4. Protected records

CBDT Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded. Actions #641 fetched and verified their existing LFS payloads, PDF first-page identities, actual byte counts and SHA-256 values; the current pointer OIDs/sizes also match the manifest. Neither was requeued. This was revalidation of existing media, not a new upload.

## 5. Actions and source health

[Actions #641](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41454907294) was a manual dispatch, completed successfully. Its actual result: 0 download attempts, 0 failures, 0 new PDFs, 0 actual new LFS bytes; 251 permission skips; 9 eGazette per-item cooldown skips; 30 priority LFS objects verified; 0 media/first-page failures; 2 constituent mappings pending; 1 explicit recheck pending. The portal sweep checked 40 pages and recorded 7 index failures (4 GSTAT TLS issuer failures and 3 DGTR timeouts). A successful workflow conclusion is not ingestion progress.

[Latest scheduled repository run #638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511) was at 11:17 UTC and also had 0 attempts, 0 new PDFs, 0 LFS bytes and 0 failures; 245 permission skips and 9 source cooldown skips. The repository workflow YAML still declares `21 * * * *` UTC. Scheduled events after #638 (12:21, 13:21, 14:21 and 15:21 UTC) were not present in the current run listing. The repository workflow enabled-state API flag was not directly verified. The separate NeuroTrom hourly automation remains enabled with no end date.

This checkpoint performed web research and repository reconciliation only; it did not trigger a new Actions run or make runner-side source probes. Official listing accessibility in web research is not proof of runner connectivity.

## 6. Historical coverage

No historical media was added in this checkpoint. The highest-value gaps remain: original/as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; CGST/IGST/UTGST/Compensation Acts and amendments; CBIC rules/notifications/circulars/orders/corrigenda; treaty texts and protocols; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments. The last audit recorded 278 archived-but-unindexed documents and 2,488 tracked LFS objects with only 80 hash-checked. No subject/year catalogue family is complete.

## 7. Integrity statement

No PDF was downloaded or uploaded by this checkpoint. No manifest record was changed. No PDF URL was invented. Secondary-source details remain explicitly unverified and are excluded from the official archive. TLS verification and source permissions were not bypassed. The queue/source-registry/coverage/backfill/latest changes are research metadata only.
