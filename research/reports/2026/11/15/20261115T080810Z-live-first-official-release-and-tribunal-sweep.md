# 15-Nov-2026 08:08 UTC — live-first official release and tribunal sweep

## Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main at start of this pass: `45530deef171f6fbca1cd59459ee0658c3a8326a` (commit 07:14:25Z).
- Last complete recursive tree snapshot: root tree `b42457050e35499ef6d83b51f8ae30f0937e5c5d`, 4,390 entries, not truncated, fetched 07:09:16Z. The private tree endpoint was not exposed for a fresh recursive read in this pass. A compare from the 07:09 start commit to current main shows five research-only paths changed/added and no PDF/LFS paths changed; no path deletions. The current root tree SHA is therefore not claimed as freshly read.
- Live blob SHAs at start: queue `198d6105ac954ff242a08a1ec42e6e856d7f9be8`; manifest `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2`; source registry `d2e46e8ac54c6a73916f07faf4db88c622f1e2d3`; coverage `0f0c5b4beb9031fb89adb861a421221efbcd0054`; backfill plan `464ea7e68345867f432ba44393730230e89dd6f8`; latest `44aa411b771ece41564a0c200ef21978af709822`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; downloader `6619d7c10899a01bf2048de5d23a1e8ed56cf079`.
- Queue: **938 records / 938 unique IDs / 0 duplicates**; 361 direct PDF URLs, 79 candidate-URL records (74 candidate-only), 503 with neither. Queue blob timestamp: 04:31:28Z.
- Manifest: **2,714 records / 2,712 unique IDs**; 2,713 downloaded-status records and one pending identity-verification record; **1,819,848,171 manifest-declared bytes**. Manifest timestamp: 14-Nov 20:17:38Z; its stored collector summary is stale.
- Queue priorities still include 586 historical-backfill, 94 historical-backfill-high-value, 5 historical-backfill-high and 156 recent-official-release records. No catalogue family/year is marked complete.

## New official release discovery (07:09:16–08:08:10 UTC)

- Newly verified binding tax instruments: **0**.
- New dated statutory-guidance versions: **0**.
- New official substantive tax-judgment/order bodies: **0**.
- New queue IDs: **0**; no index-only title was promoted to a verified instrument or PDF.
- Income Tax e-Filing Latest News still surfaces Notification 141/2026 (instrument dated 04-Nov; listed 06-Nov; stated effective date 01-Apr-2026) and Notification 139/2026 (dated 30-Oct; listed 03-Nov). Both are already represented in the live manifest. Notification 121/2026 and DGIT(Systems) Notification 3/2026 were separately rechecked below.
- CBIC Tax Information search indexing still surfaces the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) series; no newer binding instrument was verified. Direct portal opening timed out. The CBIC-GST homepage responded, but its visible What's New items were already represented.
- GST Council's latest substantive press material remains the 57th Meeting recommendations dated 08-Oct-2026. These remain recommendations/nonbinding until implemented through operative instruments.
- The official eGazette homepage exposed three 13-Nov Finance Ministry index rows (277891–277893). Rows 277892 and 277893 are already represented in the queue. Row 277891 remains an index-only, unclassified item because its direct official PDF could not be retrieved; it was not classified or queued as tax law from its title alone. The previously queued 277899 Customs (ADD) item was not requeued.
- ITAT's 13-Nov official uploads are pronouncement/cause/bench lists, not individual decision bodies. CESTAT's 13-Nov visible weekly dispatch material is administrative, not a substantive final-order body. No new signed tribunal decision was verified.
- No new substantive Supreme Court tax decision body was verified in this window.

Official listing surfaces checked: [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news), [CBIC-GST](https://cbic-gst.gov.in/), [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/), [GST Council](https://www.gstcouncil.gov.in/), [eGazette](https://egazette.gov.in/), [ITAT What's New](https://itat.gov.in/page/whatsnew), [ITAT Notice Board](https://itat.gov.in/judicial/notice_board), [CESTAT](https://cestat.gov.in/), and [Supreme Court of India](https://www.sci.gov.in/).

## Historical backfill

- No new historical queue candidate was added. The official Legislative Department catalogue lists the Income-tax Act, 1961 as Act No. 43 of 1961 and records its repeal by the Income-tax Act, 2025 (30 of 2025), but that catalogue is not the original as-enacted Act binary. The Income Tax Department's versioned section pages are consolidated/version views, not a verified original Gazette text. The original Act and complete amendment/commencement chain remain open.
- Finance Act, 2010 remains unresolved: the Meghalaya Gazette republication is on written-terms clarification hold; the India Code extract covers only sections 78–82 and reuse terms remain unresolved. The original Gazette of India binary is still the target.
- The existing Supreme Court candidate **2026 INSC 536**, *Commissioner of Customs, Kandla v. Reliance Industries*, Civil Appeal 569/2012, judgment 25-May-2026, remains metadata-only pending runner-side raw `%PDF-` signature, final URL, actual byte count, SHA-256 and matching LFS payload.
- Other high-value gaps remain the original Income-tax Act, 2025 and amendment history; Finance Acts/Bills/memoranda 2009–2014; Income-tax Rules 1962/2026 and forms/schemas; GST Acts/Rules and CBIC notifications/circulars/orders; DTAA/TIEA/MoU/protocol texts; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; and 21 unmatched LFS pointer paths plus a full LFS payload rehash.

## Media, protected records and Actions

- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. No queue or manifest record was changed, and no PDF/LFS object was written.
- Latest complete media crosswalk remains the 07:09 snapshot: 2,457 LFS pointer texts (322,010 Git pointer-text bytes); 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); 21 unmatched pointer paths. No full LFS payload rehash was performed. Pointer-declared sizes are not a fresh payload verification.
- Notification 121/2026 remains `downloaded`, 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its live LFS pointer OID and size match. First-page identity is CBDT Notification 121/2026, G.S.R. 830(E).
- DGIT(Systems) Notification 3/2026 remains `downloaded`, 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its live LFS pointer OID and size match. First-page identity is DGIT(Systems) Notification No. 3 of 2026, Form 98. Neither protected record was requeued.
- Scheduled [Actions run #948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359), attempt 4, failed before runner allocation. All four observed attempts for this run failed pre-runner; latest job 132734061550 reports `runner_id=0`, zero visible steps and log retrieval 404 `BlobNotFound`.
- Push-triggered [Actions run #951](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43684907281) also failed before runner allocation (job 132729053238; runner_id 0; zero visible steps; log retrieval 404 `BlobNotFound`). The underlying GitHub startup cause is not exposed; the 404 is a log-retrieval result, not a proven cause.
- Collector attempts/failures: **0 / 0** because no runner executed the workflow. Runner-side source probes: **0**. Do not attribute the Actions startup failure to eGazette, CBIC or another source host.

## Source access and limits

- Web-research responses: Income Tax e-Filing Latest News, CBIC-GST homepage, GST Council press surface, eGazette homepage/search index, ITAT search-indexed notice surface, CESTAT administrative dispatch material and Supreme Court search surface responded.
- Direct web opens timed out or failed for eGazette PDF/open (502/DisabledError), CBIC Tax Information Portal, ITAT Notice Board and GSTAT. CESTAT final-order search remains CAPTCHA-gated; no CAPTCHA bypass was attempted.
- These are web-research observations only. Since Actions allocated no runner, no claim is made that any of these hosts worked or failed from GitHub Actions. Prior strict-TLS runner failures for eGazette/CBIC/GSTAT remain unresolved; TLS verification was not disabled.

## Repository changes and status

- The source registry was refreshed with this run's release sweep, source observations, protected-pointer checks, queue/manifest counts and Actions diagnosis (commit `1472dd25780c29a599d5d536cad01fff87234c9f`). The queue, manifest, workflow and media were left unchanged.
- `.github/workflows/ingest-official-pdfs.yml` still declares hourly cron `21 * * * *` UTC. The separate hourly automation remains enabled with no end date; no pause, cancellation or schedule change was made. The repository workflow's enabled-state flag is not directly exposed by the connected reader.
- No subject/year catalogue is complete. Coverage remains incomplete.
