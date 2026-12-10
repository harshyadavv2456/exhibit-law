# Live-first official-index and runner-allocation audit — 7 November 2026, 15:09 IST

## Live repository state at run start

- Repository: `harshyadavv2456/NeuroTrom-legal`
- Main commit: `e2e950bcd4109d2bee0c3a40795d263815b949d8`
- Recursive tree SHA: `e2e950bcd4109d2bee0c3a40795d263815b949d8`
- Tree entries: 4,196; `truncated=false`.
- Queue blob: `e1c31e11e1b2dc5b0bc0a2f4aa5fd4db7fe6f713`; queue updated 2026-11-07T08:39:16Z.
- Manifest blob: `e073e39603cf6e24ede3a300c897fcd14f8544f4`; manifest updated 2026-11-07T08:44:20Z.
- LATEST blob at run start: `09ee196f94e5272e4133df87a8abff8ccff00926`.
- Source registry blob: `7169436ad9e3c03fd9151ff08a1b87c9cc325f8a`.
- Coverage blob: `de1c12ea15df77f3bf7ed0d89159adddb4eca8b6`.
- Backfill plan blob: `17f4d715bcd4e316262c47c880442257e1154613`.
- Workflow blob: `61c0968cde5001f7bba0e2ddeae02926a46642f3`.

## Official-source discovery

No new, previously unrepresented statutory tax instrument or substantive tax judgment body was confirmed in this check. No queue IDs were added.

### Income Tax / CBDT

The official Income Tax e-Filing Latest Updates page currently shows Notification 141/2026 (dated 4 November, published 6 November, effective 1 April 2026) and Notification 139/2026 (dated 30 October, published 3 November). Both are already represented in the live archive state. No 7 November notification was surfaced.

Official page: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST Council

The runner's latest full discovery logs (Actions #824/#825) show:
- CBIC-GST sitemap: 88 links / 22 PDF links; no new candidates.
- CBIC-GST homepage: 83 links / 21 PDF links; no new candidates.
- CBIC HSNS advisories: 76 links / 23 PDF links; no new candidates.
- CBIC Courier advisory: 123 links / 78 PDF links; no new candidates.
- CBIC Courier news: 78 links / 24 PDF links; no new candidates.
- GST Council press releases: 51 links / 5 PDF links; no new candidates.
- GST Council What's New: 63 links / 14 PDF links; no new candidates.
- GST Council homepage: 95 links / 19 PDF links; no new candidates.

The GST Council's latest visible substantive press release remains the 57th-meeting recommendations dated 8 October 2026. These recommendations remain nonbinding until implemented through operative instruments.

Official page: https://www.gstcouncil.gov.in/press-release

### eGazette

The official eGazette homepage currently lists the 7 November weekly issues:
- CG-DL-W-07112026-277773
- CG-DL-W-07112026-277774
- CG-DL-W-07112026-277776

All three are already present in the live queue as multi-ministry/multi-subject scope-review candidates. They have not been classified as tax instruments or as verified PDF media. The homepage's visible recent extraordinary items are Road Transport and Highways notices 277768–277770, not tax instruments.

The official Recent Uploads page continues to identify Gazette 277451 as a Department of Revenue / GST Policy Wing item seeking to amend the CGST Rules and notify supplies for e-invoicing (issue 26 October; published 27 October; listed size 6.33 MB). It remains an existing candidate with unresolved binary identity. No exact alternate official PDF endpoint on CBIC-GST or another government domain was found in this check.

Official pages:
- https://egazette.gov.in/
- https://egazette.gov.in/(S(l0cv3z0co5shsbn0mbzm3sbw))/RecentUploads.aspx?Category=5

### Supreme Court

The official Latest Orders listing was checked. The latest visible uploads after the prior checkpoint include non-tax titles at 14:24 and 14:13 IST. Clear income-tax/customs matches around 13:42 IST and earlier are already in the live queue, including:
- Income Tax Officer, Ward 1 Nalgonda v. Veeravelly Srinivas — Diary 48662/2026.
- Commissioner of Income Tax v. City Managers Association Orissa — Diary 7607/2019.
- Commissioner of Customs, Cochin v. Kishin S Loungani — Diary 9652/2024.
- Principal Commissioner of Income Tax 2 v. G.J. Trading — Diary 16151/2023.
- Maharaja Ranjit Singh War Museum Society v. Commissioner of Income Tax — Diary 20996/2020.
- Deputy Commissioner of Income Tax v. Flowmore Limited — Diary 42365/2026.
- Commissioner of Customs v. Provimi Animal Nutrition India Pvt Ltd — Diary 45078/2026.
- Commissioner of Customs v. Pepsico India Holding — Diary 40314/2026.

No new tax case ID was added. The order-viewer pages for several queued cases still return HTML/loading shells rather than direct PDF binaries; no substantive holding is inferred from a case title.

Official page: https://www.sci.gov.in/latest-orders/

### ITAT

The official ITAT search index currently surfaces 6 November uploads including:
- Mumbai pronouncement list for orders dated 5 and 6 November (137.231 KB).
- Ahmedabad pronouncement list-2 for 6 November (504.936 KB).
- Jodhpur pronouncement list for 6 November (219.564 KB).
- Delhi pronouncement list for cases dated 6 November (82.863 KB).
- Kolkata pronouncement list for cases dated 5 November (179.662 KB).

These are case/order indexes, not the substantive orders themselves. The direct ITAT What's New page timed out in web retrieval; search-index content was available. No individual order PDF was resolved and no index PDF was queued as substantive case law.

Official pages:
- https://itat.gov.in/page/whatsnew
- https://itat.gov.in/judicial/notice_board

## Live queue and manifest

The live queue parses as:
- 499 records / 499 unique document IDs.
- 0 duplicate IDs.
- 311 direct PDF URLs.
- 10 candidate-only PDF URLs.
- 178 records with neither direct nor candidate PDF URL.
- Queue updated 2026-11-07T08:39:16Z.

The live manifest parses as:
- 2,707 records.
- 2,706 downloaded-status records.
- 1 pending record.
- 1,816,191,399 manifest-declared bytes.
- 33 records with `media_verification.status=verified`.

The one pending manifest item remains Titanium Dioxide Gazette 277401, declaring 821,868 bytes, with unresolved first-page identity.

The persisted manifest `last_run_summary` is timestamped 08:44:20Z and reports 0 attempts, 0 new files, 0 downloaded bytes, 0 failures, 382 permission skips, 9 per-item cooldown skips, and a manual source cooldown entry for `www.incometaxindia.gov.in`. This summary predates the later failed Actions #828 and #829 attempts; those runs never reached a runner and did not update the manifest.

## Actions workflow reconciliation

### Full pipeline executions

Actions #824 and #825 each reached the collector and completed discovery, LFS audit, download/validation and manifest commit steps, but failed at the final reporting step because the downloader recorded 4 attempts and 4 retrieval/validation failures in each run.

- #824: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42351898848
- #825: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42351899842

For each:
- New verified PDFs: 0.
- New LFS payload bytes: 0.
- Attempts: 4.
- Failures: 4.
- Permission skips: 382.
- Per-item retry cooldown skips: 5.
- Priority LFS step: success.
- The post-run report step failed because `failures_this_run > 0`.

The runner logs explicitly record `ITD-HEADLESS FAIL notification p1: ValueError: empty response from headless API`. They do not expose distinct per-document error messages for all four attempted downloads; no exact HTTP/TLS reason is assigned to those four failures. Queue timestamps show eight eGazette candidates were attempted across the two runs, but the stale per-item `next_eligible_retry_at_utc` fields remain earlier than the recorded 7 November attempt timestamps. The downloader's runtime cooldown summary separately reports 5 skipped items for eGazette and www.incometax.gov.in. This metadata inconsistency should be reconciled before any manual retry.

The runner's source checks in these runs reported:
- Income Tax latest-news page: 225 links / 14 PDF links / 0 new candidates.
- Income Tax downloads pages: 252 links / 15 PDF links / 0 new candidates.
- India Code homepage: 0 links / 0 PDF links.
- GSTAT: 4 strict-TLS certificate-chain failures.
- DGTR: 10 individual catalogue-node timeouts; general DGTR and SETU pages responded.
- eGazette live listing: checked successfully with strict TLS.

### Runner-allocation failures

Actions #828 was the latest schedule-triggered run:
- Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42357391715
- Event: `schedule`.
- Created 08:53:42Z; final attempt completed 09:13:13Z.
- Attempt 1 job: 08:53:43–08:53:45Z; runner_id=0, blank runner_name, no steps.
- Attempt 2 job: 09:13:10–09:13:13Z; runner_id=0, blank runner_name, no steps.

Actions #829 was a manual dispatch:
- Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42360359248
- Created 09:35:09Z.
- Attempt 1 completed 09:35:13Z with runner_id=0, blank runner_name, no steps.
- An authorized rerun of failed jobs was accepted; attempt 2 completed 09:41:02Z with runner_id=0, blank runner_name, no steps.

Actions #826 and #827 also failed within seconds without step execution. For #828 and #829, no job logs are available because no runner was allocated. This is consistent with a GitHub-hosted runner allocation/service problem, not evidence of a collector code failure. The scheduled event itself did fire at #828. No repository workflow or automation setting was changed.

Workflow YAML still declares `21 * * * *` UTC. The separate ChatGPT automation was privately checked and remains enabled, hourly, with no end date. Its current run was in progress at the time of this audit.

## Protected media

The live manifest confirms:
- Notification 121/2026: 421,278 bytes; SHA-256 and LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 and LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both have `status=downloaded`, `media_verification.status=verified`, `%PDF-` signature, parsed first-page identity, and matching LFS pointer OID/size. Neither was requeued. CBIC Notification 03/2026-HSNS Cess is a separate instrument.

## Historical coverage

No historical PDF was added in this run. The latest prior legacy audit remains:
- 267 legacy PDFs without modern per-file verification metadata.
- 187 exact SHA matches with current official archive content.
- 80 distinct hashes requiring source, rights, first-page identity and LFS review.

Highest-value gaps remain original Income-tax Act 1961 and amendment/commencement history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; GST Acts and amendments; CBIC instruments; treaties/protocols; annual forms/schemas; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments. No subject/year catalogue is declared complete.

## Outcome

- Newly verified tax-law publications: 0.
- New queue IDs: 0.
- New verified PDFs: 0.
- New LFS payload bytes: 0.
- Queue: 499 unique records.
- Manifest: 2,707 records / 1,816,191,399 declared bytes.
- Latest scheduled Actions run #828 failed before runner allocation.
- Latest manual run #829 and its rerun also failed before runner allocation.
- Latest full collector runs #824/#825 reached the pipeline but failed at final reporting after 4/4 download failures each.
- The separate hourly automation remains enabled indefinitely.
- No TLS bypass, CAPTCHA bypass, permission override, empty commit or LFS-through-Contents-API operation was used in this audit.
