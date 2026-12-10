# NeuroTrom live-first run report — 19 November 2026, 07:12 UTC

## Executive result

- Discovery window: since the previous recorded checkpoint on 19-Nov-2026 at 01:33 IST.
- **New official Indian tax-law publications confirmed in this window: 0.**
- The eGazette corrigendum candidate **CG-DL-E-18112026-278035** remains a carry-forward item from the previous checkpoint, not a new release in this window. The official eGazette listing identifies the Ministry of Finance / Department of Revenue / GST Policy Wing / CBIC, title “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”, issue and publication date 18-Nov-2026, and catalogue size 0.73 MB. It does not expose a verified instrument number, direct PDF URL, operative text or effective date in the accessible listing. It remains metadata-only and is not archived.
- **New verified PDFs: 0. Actual LFS payload bytes added: 0. Collector download attempts: 0.**
- The scheduled Actions workflow failed before runner allocation on all four attempts of run #979. No collector code or source probes ran.
- No queue or manifest records were changed. The hourly monitor remains enabled.

## Live repository state

- Main commit: `f148e4e645737ab118d7071881bc7808c02ea397`
- Main tree SHA: `0f778d986d9eeebcf65d96f225a41860abd09728` (recursive tree complete; not truncated).
- `research/download-queue.json`: blob `9aad68ac1db1958235f66c1d765ddd0a8b0419a6`, 4,388,625 bytes. The latest manifest summary at 2026-11-19T06:59:23Z records 997 queued, 0 attempted and 997 remaining. The last full queue integrity snapshot recorded 997 unique IDs and 0 duplicates; the current large JSON body could not be extracted through the connected file reader, so current item-level membership is not asserted.
- `research/download-manifest.json`: blob `0feef7a7848ce955aea8e662be69b02f1357c828`, 5,308,014 bytes. The last record-level reconciliation remains 2,715 records, 2,714 downloaded and 1 pending, with 1,820,048,742 total declared bytes. The intervening manifest commits changed run timestamps/summary/cooldown metadata, not document records. The 5.3 MB minified JSON body was not independently parsed in this pass; declared totals are manifest claims, not a fresh archive-wide payload sum.
- Other live blob SHAs: source registry `96b72770254bf95828c285b3c424b55f35762fcd`; coverage `abe1b469e8fe9d316733cb4f487de355a67eaadb`; backfill plan `01d3849cee01b07771013624cbc8e84bb6e8d0a7`; LATEST `feba94bf2d5428171e7893efc722c75c1dbf9327`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- Live tree media inventory: 4,431 entries; 2,726 PDF paths; 2,459 LFS pointer-text PDF blobs (322,272 Git-tree bytes); 267 ordinary Git PDF blobs (258,143,183 bytes). Pointer-text bytes are not LFS payload bytes. There are 2,439 PDF paths under `documents/official/`.

## Integrity evidence and remaining distinction

The current `eval/results/integrity.json` is timestamped 2026-11-19T06:59:48Z and reports:

- 2,715 downloaded manifest records; `hash_checked=2715`; `full_hash=true`.
- 2,450 files under the `documents/official/` subtree; 2,507 LFS-tracked paths; 0 pointer-only document files in that local checkout.
- 2,442 indexed, 278 not indexed, 0 stale index entries.
- 1 manifest path present on disk but not marked downloaded/verified: the Titanium Dioxide ADD candidate, Gazette ID 277401 (821,868 declared bytes).
- 1 on-disk PDF with no manifest path: the Finance Act 2025 official-Gazette PDF.
- Overall integrity status remains `warn`.

The inspected `neurotrom/integrity.py` code confirms that `full_hash=true` hashes every downloaded manifest record present in the local checkout and compares it with the recorded SHA-256. This is meaningful local verification of the 2,715 manifest records; it is **not** a verification of unmanifested pointer paths, source rights, first-page identity for every record, or a new LFS upload. The 21 previously identified unmatched LFS pointer paths and the 278 search-index gaps remain open. The 2,450 figure counts files under `documents/official/`, not all manifest paths.

## Protected notifications

The live LFS pointer files were re-read:

- Notification 121/2026: OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026: OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

Their pointer OIDs/sizes remain consistent with the previously verified manifest records. Neither was requeued or re-downloaded. This pass did not rematerialize or rehash either payload.

## Official-source observations

- Income Tax e-Filing Latest News responded. Its latest dated statutory entry remains Notification 141/2026 (dated 04-Nov, displayed 06-Nov); the preceding entry is Notification 139/2026 (dated 30-Oct, displayed 03-Nov). No new dated CBDT instrument surfaced.
- CBIC-GST's official homepage responded; its “What's New” list did not show a new post-checkpoint tax instrument.
- The official eGazette listing surfaced Gazette ID 278035. The direct Gazette PDF endpoint was not accessible through the web reader; the prior GitHub Actions strict-TLS certificate-verification failure remains unresolved. No runner-side eGazette test occurred in this run.
- ITAT official search surfaces returned cause/pronouncement lists, not signed substantive orders. CESTAT's official notice-status page showed Order Nos. 156 and 157 uploaded 17-Nov and administrative/dispatch entries; no new substantive tax judgment was verified.
- The last repository-recorded portal probe (2026-11-19T05:54:53Z) checked 60 pages, queued 0 new candidates, enriched 1 existing metadata candidate and recorded 6 index failures. The failures included HTTP 403 from the legacy Income Tax RSS host, TLS handshake failures on four GSTAT endpoints, and a timeout at the DGTR contact page. The manual cooldown for `www.incometaxindia.gov.in` remains active until 2026-11-19T18:43:20Z following prior HTTP 403 responses; it was not retried.
- GSTN Advisory 688 remains an unresolved 17-Nov lead outside this discovery window: the official GST portal URL returned HTTP 403 to the research reader, and no official PDF binary was verified. It is not counted as a new publication or archived media.
- No new tax treaty/protocol or India Code amendment surfaced in the current search window. No GitHub Actions runner-side host test was possible.

## Actions and runner blocker

Workflow `.github/workflows/ingest-official-pdfs.yml` still declares hourly cron `21 * * * *` UTC and discovery-before-ingestion ordering.

Run [#979](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44452713977) failed on attempts 1, 2, 3 and 4. All four jobs had `runner_id=0`, zero workflow steps and failed before runner allocation. Each job-log request returned 404 `BlobNotFound` (job IDs 135320281210, 135332493086, 135378095375 and 135401268979). Attempt 4 was explicitly retried in this pass and failed identically. The runner failure's underlying platform cause is not exposed by the available metadata; no script-level error can be inferred. Consequently: 0 collector attempts, 0 downloader failures, 0 new PDFs and 0 LFS bytes.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and the full amendment, commencement and savings chain.
2. Income-tax Act, 2025 commencement and amendment history, including transition/version reconciliation.
3. Year-wise enacted Finance Acts and original Gazette texts; Bills and memoranda for 2011–2014 remain separate candidate records with terms review pending.
4. Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, and annual forms, instructions, FAQs, schemas and validation rules.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC Rules, notifications, circulars, orders and corrigenda; the new CGST corrigendum remains metadata-only pending official PDF retrieval.
6. DTAA/TIEA/MoU treaty texts and protocols with signature, notification and entry-into-force dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments and orders; cause lists and case-title metadata do not close this gap.
8. Reconcile the 21 unmatched LFS pointer paths, the Finance Act 2025 unmanifested PDF, the pending Titanium Dioxide candidate, and the 278 search-index gaps.

No subject/year catalogue family is complete. No historical media batch executed because the Actions runner did not start.
