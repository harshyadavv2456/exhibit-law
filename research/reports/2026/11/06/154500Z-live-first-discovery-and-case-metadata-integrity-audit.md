# Live-first collector checkpoint — 6 November 2026, 15:45 UTC (21:15 IST)

## Executive result

- No new, previously unrepresented official tax-law publication was confirmed in the latest source sweep. Existing recent candidates were rechecked.
- One catch-up queue record was added by the GitHub Actions bot commit `64f09ef82a8fe783b7bd7e8dbd41aa72b274e4ad`: **Madras Race Club v. Union of India**, Supreme Court Diary 33423/2024, order date 6-Nov-2026. Its official listing upload was 17:23:19 IST (11:53:19 UTC), before the preceding completed collector check; this is queue catch-up, not a newly published item in the latest interval.
- The official Income Tax e-Filing page now links directly to the two-page PDF for **CBDT Notification 141/2026, S.O. 6016(E)**. The official PDF text identifies the instrument, date and operative provisions. This resolves source-document identity, but it is **not an archive event**: the runner has not validated raw bytes, SHA-256 or an LFS pointer.
- A data-quality defect was found in the Madras Race Club queue record: the parser treated the party-name prefix “MA” in “MADRAS” as a case number. The parser and merge repair were corrected, with regression coverage, in commits `765020070932d096f008cf9025ed3bf0b99e1259` and `e37fd5a6bc91883300a9aac95f361846eaf9dcbf`. The existing queue record has not yet been rechecked after those code changes; repair is pending the next workflow execution.

## Official-source discovery

### Income Tax Department

- Official e-Filing Latest Updates page: https://www.incometax.gov.in/iec/foportal/
- The 6-Nov-2026 entry links to https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf.
- The official PDF first page states Ministry of Finance / CBDT, Notification dated 4-Nov-2026, S.O. 6016(E), under the Income-tax Act, 2025. It provides no-TDS treatment for qualifying dividend payments between IFSC units primarily engaged in aircraft leasing, subject to the prescribed Form No. 1(N) and reporting conditions. The notification is deemed effective from 1-Apr-2026.
- Notification 141/2026 is already in the queue; its identity-resolution note was updated by commit 64f09ef. It remains outside the manifest and under its existing per-item retry hold until 2026-11-07T08:46:29Z. Do not bypass that cooldown.
- Notification 139/2026, dated 30-Oct-2026, remains an already archived item; do not requeue it.

### Supreme Court of India

- Official Latest Orders page: https://www.sci.gov.in/latest-orders/
- The 15:39:50 UTC collector pass examined 18 tax-relevant listing candidates and added one queue record; it resolved zero direct PDF URLs.
- The new queue record is Madras Race Club v. Union of India, Diary 33423/2024, order date 6-Nov-2026, uploaded 17:23:19 IST. The 7-May-2025 official daily cause list shows connected Madras Race Club matters as Tax Case (Civil) proceedings, but the exact diary-to-case mapping and 6-Nov order body remain unresolved. Keep it metadata-only and do not infer a holding.
- Existing candidates such as CIT (Judicial)-3 v. Income Tax Department SOP, Diary 9871/2017, ABB India v. Commissioner of Customs, and the previously queued tax/customs orders remain separate metadata-only leads unless their order bodies are obtained and reviewed.
- The latest-orders page's later 19:20 IST uploads visible in the fresh page check did not identify a new tax case after the preceding completed collector check.

### DGTR / SETU

- Official DGTR page: https://www.dgtr.gov.in/en
- The page continues to list 6-Nov items already represented in the queue: Untreated Fumed Silica final findings, Medical Examination Rubber Gloves final findings, Isopropyl Alcohol PUC/PCN clarification and extension, Pentaerythritol questionnaire-response extension, and Ceramic Tablewares PUC/PCN methodology.
- DGTR final findings are recommendations; they are not themselves Department of Revenue duty-imposition notifications. Procedural hearing/PUC/PCN notices remain distinct from final findings.
- The 5-Nov Polyester Textured Yarn hearing event is not a 5-Nov publication: its linked rescheduling notice is dated 23-Oct-2026 and is already represented in the backfill plan.
- DGTR reproduction permission restrictions remain in force. No DGTR PDF was ingested.

### Other official sources

- CBIC Tax Information Portal: web fetch returned HTTP 502; its last visible dated update remains 28-Oct-2026. This web error is not treated as proof of runner unreachability.
- GST Council press-release page: latest visible release remains the 57th-meeting recommendations dated 8-Oct-2026; recommendations are nonbinding until implemented through a competent instrument.
- ITAT: the official homepage lists revised cause/pronouncement schedules through 5-Nov-2026. Cause lists and pronouncement schedules are not themselves substantive judgments.
- GSTAT: the official orders page returned zero entries in the public listing; the homepage describes its E-Journal as covering judgments through 31-Aug-2026. No new substantive order was verified.
- eGazette: search-indexed recent extra-ordinary Gazette rows visible in this check were dated 4-Nov-2026 and did not establish a new in-scope tax instrument. This is not a fresh runner TLS test.

## Live repository state

- Code/test fix base SHA: `e37fd5a6bc91883300a9aac95f361846eaf9dcbf`; the report and documentation commits subsequently advanced main to `7979dc434931e661ef414854fb184de361831aba`.
- The preceding GitHub Actions bot commit `64f09ef82a8fe783b7bd7e8dbd41aa72b274e4ad` added the Madras Race Club metadata record and refreshed discovery timestamps.
- Queue blob SHA: `f713a1a8d7f00c67d4c86fec236e8267394fc883`.
- Manifest blob SHA: `3c92195736c2829b74cd6385494bbc9bfcd72317` (unchanged in the latest queue/code commits).
- Source-registry blob SHA: `9872e6fc0f9a0632e325861f3f9fb5e1c91775da`.
- Latest queue integrity record: 475 records, 475 unique IDs, zero duplicate IDs and zero blank IDs. Queue JSON: 1,797,538 UTF-8 bytes / 1,795,870 Unicode code points.
- The queue's top-level `queue_count` and `unique_candidate_count` are both 475. Inside `latest_queue_integrity_check`, `queue_records` and `unique_candidate_count` are 475, but its nested `queue_count` remains stale at 450; its `queue_ids_added` list also predates the Madras Race Club addition.
- Manifest: 2,706 records (2,705 downloaded, 1 pending), 1,815,976,514 declared bytes. The one pending manifest item remains Titanium Dioxide Gazette 277401, 821,868 declared bytes, first-page identity unresolved.
- The latest manifest `last_run_summary` is timestamped 15:26:23 UTC, before the 15:39:49 portal sweep and 15:40:54 queue update: 474 queued, 0 attempted, 0 new files, 0 downloaded/archived bytes, 0 failures, 369 permission skips and 10 per-item cooldown skips. It lists the manual source cooldown for `www.incometaxindia.gov.in`. This older summary is not the final result of the later discovery pass.
- Live-manifest checks: Notification 121/2026 remains `downloaded` (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`); DGIT(Systems) Notification 3 of 2026 remains `downloaded` (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`); Notification 139/2026 remains `downloaded` (320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`). Notification 141/2026 is absent from the manifest and remains queue-only.
- Newly verified PDFs: **0**. New actual LFS payload bytes: **0**. No historical PDF was added.
- These are manifest declarations and queue metadata; a full independent LFS payload/hash/path reconciliation has not been completed.

## Workflow and runner evidence

- Actions #773: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42235533064
- #773 failed at the Supreme Court discovery regression-test step because the checked-out tests still expected the older historical-priority behavior. It failed before the Supreme Court queueing and PDF-ingestion steps; no download attempt was made by that failed run.
- The later GitHub Actions bot commit 64f09ef shows a subsequent discovery pass updated the queue: 18 Supreme Court candidates examined, one candidate added, zero direct PDF URLs resolved. Its corresponding Actions run URL/logs were not exposed by the connected reader, so do not infer its final workflow conclusion or exact ingestion-attempt count from the commit alone.
- The portal discovery summary at 15:39:49 UTC checked 50 pages, queued zero additional portal candidates and recorded 15 index failures. The failure samples include four GSTAT strict-TLS certificate-verification failures; the remaining eleven are DGTR case-node timeouts. TLS verification remained enabled.
- The two parser/test commits now on main trigger the workflow's configured push path. Their post-push Actions status was not independently available at this checkpoint. Do not claim that the new regression test has passed in CI until a run log confirms it.
- The workflow file retains its hourly cron at minute 21 UTC. The separate NeuroTrom hourly automation was independently read as enabled, with an hourly recurrence and no end date.

## Historical backfill

No historical catalogue candidate or PDF was added in this pass. Highest-value unresolved areas remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation and searchable case-law indexing.

No subject/year catalogue is declared complete. Rights, host availability, unresolved court-order bodies and catalogue gaps remain explicit blockers.
