# NeuroTrom live-first release check and Actions runner blocker — 18 November 2026

**Checked:** 2026-11-18 14:14 UTC (19:44 IST)  
**Discovery window:** 13:56:33–14:14 UTC, following the prior live-first checkpoint.  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`.

## Executive delta

- New binding tax instruments verified: **0**.
- New dated official tax guidance/form versions verified: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New PDF binaries verified: **0**.
- Actual Git LFS payload bytes added: **0**.
- New queue records: **0**; no duplicate candidate was added.
- One targeted retry of the latest failed ingestion job was initiated through the authenticated GitHub Actions API. Attempt 4 failed before any visible job step; the job log endpoint returned `404 BlobNotFound`. The collector/downloader itself therefore made **0 document attempts** in this check.

## Official-source discovery

- **Income Tax e-Filing:** the official [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) page responded. The latest dated statutory cards still surfaced are Notification 141/2026 (instrument dated 04-Nov-2026; portal listing 06-Nov-2026; effective 01-Apr-2026) and Notification 139/2026 (instrument dated 30-Oct-2026; portal listing 03-Nov-2026). The portal also displays operational/support updates dated 18-Nov, not new tax-law instruments.
- **Supreme Court:** [Latest Orders](https://www.sci.gov.in/latest-orders/) responded. The latest tax-title entry surfaced remains Joint Commissioner of Income Tax v. Ashok Kumar Manish Kumar HUF, Diary 67250/2026, order dated 18-Nov-2026, listing upload 18:23:57 IST. Later surfaced uploads were non-tax matters. The ten tax/customs/excise/GST title-only records added in the preceding checkpoint remain metadata-only; no decision body or PDF was resolved.
- **GST Council:** the official [homepage](https://gstcouncil.gov.in/) responded and still shows the 57th-meeting recommendations and associated FAQ. These remain nonbinding Council material unless and until implemented through a competent operative instrument. Existing candidate records already represent this material; no new queue ID was needed.
- **CBIC / Tax Information Portal:** direct web-reader opens of `cbic.gov.in` and `taxinformation.cbic.gov.in` timed out. No new CBIC notification, circular or order was verified.
- **eGazette:** direct web-reader open timed out. The known GitHub Actions certificate-verification problem for `egazette.gov.in` was not bypassed.
- **India Code:** the former `indiacode.nic.in` homepage now announces migration to the official `indiacode.gov.in` host. Search-indexed official bitstream material is visible on the new host, but this check did not resolve a raw original-as-enacted Income-tax Act, 1961 PDF or the original Income-tax Rules, 1962 S.O. 969(E) Gazette binary. The existing historical candidates remain pending.

These are web-reader observations only. No GitHub Actions runner reached a visible step, so none of the above is a runner-side DNS/TLS/HTTP test.

## Live repository and archive state

The live main branch was fetched at the start of the check. The prior checkpoint's queue and manifest blob SHAs remain unchanged:

- Main SHA at start: `4d0e035051845b14bc01d2deeaf3acf57408de29`.
- `research/download-queue.json`: blob `fe85a91cc968488827622ff7c31358b8a351ac1b`; last reconciled count **996 records / 996 unique IDs**.
- `research/download-manifest.json`: blob `6fbe4447cad638495646edbc45a3b1964473dd5d`; last reconciled count **2,715 records / 2,713 unique IDs**, with 2,714 marked downloaded and 1 pending identity verification.
- Manifest-declared bytes: **1,820,048,742** (1,819,226,874 downloaded-declared; 821,868 pending-declared). These are manifest claims, not a fresh archive-wide payload rehash.
- No queue or manifest mutation was made in this check.

### Priority notification cross-check

The live manifest blob is unchanged from the prior reconciliation, which records Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 / Form 98 as downloaded. Both current Git LFS pointer text files were fetched:

- Notification 121/2026: pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer size **421,278** bytes.
- Notification 3 of 2026 / Form 98: pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer size **929,515** bytes.

Both pointer OIDs and sizes match the previously reconciled manifest records. The actual LFS payloads were not re-downloaded or rehashed in this check; neither item was requeued.

## GitHub Actions

- Workflow file: `.github/workflows/ingest-official-pdfs.yml`, unchanged at blob `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- Its YAML schedule stanza remains `21 * * * *` UTC.
- Latest ingestion workflow run: [#975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464), push event, attempt **4**, conclusion **failure**, job `134862236194`.
- The job response has no visible steps (`steps: null`); fetching the job log returned **404 BlobNotFound**. This is a runner/log artifact failure, not a recorded PDF retrieval or validation failure.
- Latest observed scheduled ingestion run remains [#974](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44237650609), created 04:29 UTC. No later scheduled ingestion run appeared in the latest 100 Actions runs fetched for this check. The workflow's enabled-state flag was not readable through the available API surface, so enabled status cannot be certified from this check; the cron declaration remains present.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 (Act 43 of 1961) and a complete year-wise amendment, commencement and savings chain.
2. Original Income-tax Rules, 1962 promulgation, S.O. 969(E), 26-Mar-1962, plus the full amendment/corrigendum history and exact 2026 Rules versioning.
3. Finance Acts, Bills and memoranda by year, especially complete enacted Acts and original Gazette texts for 2009–2014. The Finance Act, 2010 Meghalaya Gazette republication is a useful official alternate source but still awaits binary validation in the authoritative workflow.
4. Post-2017 CGST/IGST/UTGST/Compensation Act amendments; CBIC Rules, notifications, circulars, orders and corrigenda; annual forms, instructions, schemas and validation rules.
5. DTAA/TIEA/MoU treaties and protocols, with source-specific reproduction terms and effective dates.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions. Cause lists, pronouncement lists and case-title metadata are not substitutes for decision bodies.
7. Reconcile the 21 previously unmatched LFS pointer paths and complete payload-level signature, first-page, byte-count and SHA-256 checks.

**Status:** no new official tax-law publication or PDF media was verified in this interval. Discovery sources that responded are recorded above; CBIC/eGazette timeouts and the Actions runner failure remain explicit blockers. Historical coverage is incomplete.
