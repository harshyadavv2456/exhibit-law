# Live-first official release and archive recheck — 14 November 2026, 04:12:58 UTC

## Release discovery

Window checked: 03:11:10–04:12:58 UTC. No new in-scope tax instrument, dated statutory-guidance version, substantive tax judgment/order body, or new queue ID was verified from the official source surfaces checked. This is a bounded source-check result, not a claim that every Indian government/court catalogue was exhaustively reachable.

- **Income Tax e-Filing:** [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) still shows Notification 141/2026 (listing 06-Nov; instrument dated 04-Nov; stated effect from 01-Apr-2026) and Notification 139/2026 (listing 03-Nov; instrument dated 30-Oct). The 27-Oct Seventh Amendment Rules entry is a proposal, not enacted/notified law.
- **CBIC:** [CBIC-GST](https://cbic-gst.gov.in/) responds and lists HSNS Act No. 35 of 2025 and HSNS Notifications 01/02/03 of 2026, already represented in the manifest/queue. The [Tax Information Portal](https://taxinformation.cbic.gov.in/) search surface still shows 28-Oct-2026 Notification 10/2026-Central Tax (Rate); direct retrieval timed out in web research and prior runner checks recorded issuer-chain TLS/502 failures.
- **GST Council:** the [Press Release catalogue](https://www.gstcouncil.gov.in/press-release) still shows the 57th Meeting recommendations dated 08-Oct-2026 as the latest substantive release. Recommendations remain nonbinding until implemented through operative instruments.
- **eGazette:** search-index results still surface the 13-Nov Ministry of Finance rows 277899, 277893 and 277892, already queued as metadata-only candidates. Direct homepage/PDF opening timed out. Their exact instrument identity, effective date and binary first-page identity remain unresolved; do not infer classification from the index title.
- **Supreme Court:** [Latest Orders](https://www.sci.gov.in/latest-orders/) shows Rita Tikku v. State of Haryana, W.P.(C) 640/2026, dated 05-Nov and uploaded 12-Nov; no tax nexus was established.
- **ITAT:** official search results show 12/13-Nov pronouncement/cause lists and administrative notices, not signed individual decision bodies. Direct notice-board opening timed out.
- **Delhi High Court:** the [official homepage](https://delhihighcourt.nic.in/web/) reports a 14-Nov-2026 update and lists CUSAA 132/2022, Harish Goyal v. Commissioner of Customs, judgment dated 06-Nov. Its [official eight-page PDF](https://delhihighcourt.nic.in/app/showFileJudgment/75906112026CUSAA1322022_152450.pdf) was readable in the web research view; page 1 identifies the case/date and the judgment addresses section 112(b)(i) of the Customs Act, 1962. The case is already in the queue, so no duplicate ID was added. The Court's [terms and conditions](https://delhihighcourt.nic.in/web/term-conditions) restrict copying to personal/non-commercial use and require prior written permission for systematic storage/reproduction or inclusion in a retrieval system. It remains metadata-only and **not archived**.
- **CESTAT:** final-order search is CAPTCHA-gated; no bypass attempted. **GSTAT:** search surfaced statistics/navigation only; direct retrieval timed out and prior strict-TLS handshake failures remain untested.

All of these are web-research observations. They do not establish reachability from the GitHub Actions runner.

## Live repository state

- Queue blob: `9f0262b6c81a4d9e4b57dac0df84d1d7a8492723`; updated 03:25:24 UTC; **913 records / 913 unique IDs / 0 duplicates**; 360 direct PDF URLs; 58 candidate URLs (53 candidate-only); 500 with neither URL.
- Manifest blob: `3a5600e8205c7b745026c439e6be4ece5da717f8`; updated 03:25:24 UTC; **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; 2,713 downloaded-status records and 1 pending record; **1,819,848,171 declared bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending bytes).
- The manifest's last recorded `last_run_summary` is timestamped 03:25:24 UTC and reports **9 attempts, 9 failures, 0 new files and 0 bytes archived**. Its `queued_entries`/`remaining_queue_entries` values are 905, which do not reconcile to the live queue count of 913. Treat those queue counters as stale; do not rewrite historical run metrics as if they were current.
- The nine recorded failures comprise eight first-page identity mismatches (seven eGazette candidate PDFs plus the HSNS commencement candidate) and one NAA URL that did not return a PDF signature/content type. These are the last manifest-recorded collector attempts, not attempts by the Actions run described below.
- No fresh recursive tree/LFS crosswalk or full LFS payload rehash was available in this pass. The last recorded crosswalk still reports 21 unmatched LFS pointer paths; coverage is incomplete.

## Actions and media

- [GitHub Actions run #942](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43528616529), latest attempt 5: job 132310873205 completed with failure and no visible steps. Log retrieval returned HTTP 404 `BlobNotFound`. The collector did not execute in this attempt; runner-side source reachability was not tested.
- Current-pass new verified PDFs: **0**. Actual LFS payload bytes added: **0**. Current-pass collector attempts/failures: **0 / 0** because the Actions job never reached visible steps.
- Prior protected records were rechecked and neither was requeued:
  - CBDT Notification 121/2026: manifest media-verification status `verified`; LFS pointer OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; payload size 421,278 bytes; pointer text 131 bytes.
  - DGIT(Systems) Notification 3 of 2026: manifest media-verification status `verified`; LFS pointer OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; payload size 929,515 bytes; pointer text 131 bytes.
- The pointer OID/size fields match the manifest. No payload was materialized or rehashed in this pass; these checks do not constitute a fresh binary audit.

## Historical workstream and remaining blockers

No historical candidate was added because this pass did not establish a new exact official binary URL together with a lawful reproduction basis. Finance Bill 2010 components and explanatory memoranda remain separately queued as Bills/explanatory documents; they are not the enacted Finance Act, 2010. The original/as-enacted Income-tax Act, 1961 remains unresolved; the India Code result is a catalogue/consolidated-text lead, not proof of the original Gazette binary.

Highest-value open gaps remain: original Income-tax Act 1961 and full amendment/commencement history; strict-TLS provenance and commencement history for the Income-tax Act 2025; year-wise Finance Acts/Bills/memoranda, especially 2009–2014 and Finance Act 2010; Income-tax Rules 1962/2026, amendments, corrigenda, forms and schemas; GST Acts and post-2017 amendment chains; treaty texts/protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; the 21 unmatched pointer paths; and a full archive-wide LFS payload rehash.

No completeness claim is made. The separate hourly monitoring automation was not changed. The repository workflow YAML still declares cron `21 * * * *` UTC, but its enabled flag was not directly exposed by the available reader.
