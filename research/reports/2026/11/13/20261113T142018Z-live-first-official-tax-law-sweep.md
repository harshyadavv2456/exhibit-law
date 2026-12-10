# Live-first official tax-law sweep — 13 November 2026, 14:20 UTC

## Scope and window

Discovery window: **2026-11-13T13:26:13Z–2026-11-13T14:20:18Z**. The 13:26:13Z checkpoint is the latest live portal-discovery timestamp in the queue. This pass checked official tax, treaty, court and tribunal listing surfaces first; historical work remained secondary.

**Result:** no new binding Indian tax-law instrument, dated official tax-guidance version, or substantive tax judgment/order body was verified in this window. No new queue ID was justified. CESTAT's newly surfaced weekly dispatch report is an index/dispatch record, not a judgment body, and was not queued as one.

## Live repository state at start

- Main commit: **f8a05eaa4586ffd893a311cc0173460b85c1bcee** — Autopilot: refresh source archive and model results (13:29:05Z).
- The connected private-repository reader returned the current main commit and file blobs, but did not expose the recursive Git tree endpoint. **No current tree SHA or tree entry count is claimed.** Last full tree/LFS crosswalk remains the 12:08Z snapshot (tree fe15102f37687ea87b892abe5f0e2e852e42589e, 4,365 entries); that is carry-forward evidence, not a fresh tree read.
- Live blob SHAs:
  - research/download-queue.json: 2b12c197e6cc3c833b21e72620e46600514ba43a
  - research/download-manifest.json: c8d65cfb7d74f553bf7027fb36b047960f8a2202
  - research/source-registry.json: 270d78212f21f05edc2ebc24547b1e4b6c46ad8d
  - research/COVERAGE.md: fa42e04a333d833d786fb2a34a72f64fe4f2e1ba
  - research/backfill-plan.md: e2eaa0c63ef63273ba91571216a39b84e45b2f9a
  - research/LATEST.md: ecb18dd66f3ab143f6b7f2d790b891e282fef35b
  - .github/workflows/ingest-official-pdfs.yml: 0739c35bcdef02cc511fc8e47218dba91e8b0df8
  - scripts/ingest_official_pdfs.py: 0bea4f6a245ffe4257df69cff4cd38361c2d3a5d

## New-release discovery

| Official source | Current observation | Triage |
|---|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Page responded. Latest dated entries remain 06-Nov-2026 (Notification 141/2026, dated 04-Nov and effective 01-Apr-2026), 03-Nov-2026 (Notification 139/2026, dated 30-Oct), and the 27-Oct Seventh Amendment Rules card. The linked Notification 137/2026 PDF was already corrected as an issued notification and is already media-verified. | No new release; do not requeue 137, 139 or 141. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Search surface still exposes the 28-Oct-2026 rate-notification batch. Direct portal open timed out. The official endpoints for Circulars 265/11/2026-GST and 266/12/2026-GST also timed out. | No newer instrument verified. Both circulars remain existing unresolved official URL candidates; no alternate official binary was found. Third-party search results were excluded. |
| [CBIC](https://www.cbic.gov.in/) | Direct homepage request timed out. | No current source-body check possible. |
| [GST Council What's New](https://www.gstcouncil.gov.in/what-s-new) | Page responded. Latest substantive items remain the 57th Meeting recommendations and related FAQs dated 08-Oct-2026. | Recommendations are nonbinding until implemented by operative instruments; already represented. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Page responded with Rita Tikku v. State of Haryana, W.P.(C) 640/2026, order dated 05-Nov and uploaded 12-Nov. It is not tax-related. | No new tax order. |
| [Supreme Court Latest Judgements](https://www.sci.gov.in/latest-judgements/) | Page responded “No Documents found.” The official SCR search UI loads but is CAPTCHA-gated. | No new judgment body verified; no CAPTCHA bypass. Arjun Flour Mills (2026 INSC 1192, 04-Nov) remains an unresolved official-PDF lead. |
| [ITAT What's New](https://itat.gov.in/page/whatsnew) and [Notice Board](https://itat.gov.in/judicial/notice_board) | Search surfaces show 13-Nov uploads consisting of cause lists, bench constitution, pronouncement lists and administrative notices. Direct page opens timed out. | Listing-only records; no signed individual decision body verified or queued. |
| [CESTAT Notice Status](https://cis.cestat.gov.in/noticestatus) | Official page responded. It lists a Service Tax weekly dispatch report for 09–13 Nov uploaded 11-Nov; the notice list's latest notices remain dated 14-Oct. | Dispatch report is an index, not a substantive order. CESTAT final-order search pages load but require CAPTCHA; no bypass. |
| [eGazette](https://egazette.gov.in/) | Direct open returned 502. Prior GitHub Actions strict-TLS certificate-verification failure remains documented. | No Gazette PDF identity verified. TLS verification was not disabled. |
| GSTAT | Prior runner observations show SSLV3_ALERT_HANDSHAKE_FAILURE on /announcements, /Whats-new, /explore-service and /orders; current official-domain search produced no new judgment body. | Keep affected records pending; do not retry during an active cooldown. |
| India Code / MEA treaty sources | No new current tax Act or tax treaty/protocol surfaced in this bounded search. India Code's four queued consolidated GST Act snapshots remain subject to terms review; MEA's prior direct database access returned 403. | No new candidate or permission basis. |

Three 13-Nov DGTR email-ID update notices remain represented in the queue as procedural, permission-gated records; they are not duty-imposition notifications. No new DGTR candidate was added in this window.

## Queue and manifest

- Queue: **905 records / 905 unique IDs / 0 duplicates**; 355 direct PDF URLs; 58 candidate-PDF URL records (53 candidate-only); 497 records without any PDF URL. Status counts: 897 with no explicit status, 3 pending, 4 queued, 1 pending source resolution.
- Manifest: **2,714 records / 2,712 unique IDs / 2 duplicate records**; 2,713 downloaded-status records; 1 pending_identity_verification; 2,703 PDF records; **1,819,848,171 manifest-declared bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending).
- Latest manifest summary (13:26:41Z): **0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 item failures**, 787 permission skips and 9 per-item retry-cooldown skips. This summary is not evidence of a successful Actions run.
- The 13:26:13Z portal-discovery summary reports 50 pages checked, 0 new candidates, 1 existing metadata enrichment and 4 GSTAT TLS handshake failures. The old www.incometaxindia.gov.in headless API remains on cooldown until **20:19:55Z** after 11 prior HTTP 403 responses.
- **New verified PDFs: 0. Actual LFS payload bytes added this run: 0.** No queue or manifest media record was changed in this pass.

### LFS evidence (last full crosswalk: 12:08Z; not rehashed in this pass)

- 2,457 LFS pointer-text paths (322,010 Git bytes); 2,436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes.
- 267 ordinary-Git PDF paths (258,143,183 Git bytes).
- 21 unmanifested pointer paths, including the official Finance Act 2025 path; zero manifest PDF paths were missing from that last tree snapshot.
- 33 structured verified-media records (36,369,157 recorded bytes) and 202 first-page identity flags. These evidence classes are not interchangeable, and no full archive-wide LFS payload rehash was performed.

### Protected notifications rechecked against the live manifest

- Notification 121/2026: downloaded; 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; %PDF- signature, parsed first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, and matching LFS pointer SHA/size.
- DGIT(Systems) Notification 3 of 2026: downloaded; 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; %PDF- signature, parsed first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, and matching LFS pointer SHA/size.
- Neither document is in the live queue. Neither was requeued.

## Workflow and retry status

- The live workflow YAML still declares workflow_dispatch and hourly cron 21 * * * * UTC. Its order is discovery first (eGazette, official portals and Supreme Court), then metadata reconciliation, priority-LFS verification and the collector. The collector sorts explicit recent releases first, then recent non-historical items, then other candidates, and explicit historical backfill last.
- scripts/ingest_official_pdfs.py retains strict certificate verification, an explicit official-host allowlist, source-permission guards, 24-hour cooldowns, %PDF- signature checks, parsed first-page identity checks, byte-count/SHA-256 validation and LFS pointer consistency checks.
- A retry of the latest accessible job for [Actions run #939](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963) was accepted, but the new job failed before visible steps: **0 steps**, log retrieval returned **404 BlobNotFound**, and the run has no artifacts. No collector execution is evidenced. The YAML schedule remains configured; the workflow enabled-state flag was not directly exposed by the available reader.
- No TLS bypass, alternate write route, third-party PDF mirror, empty commit or LFS-through-Contents-API operation was used.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment/commencement history; original Income-tax Act, 2025 and section-wise commencement/version history.
2. Annual Finance Acts, Bills and memoranda, especially 2009–2014. The official 2010–11 Budget archive exposes Finance Bill 2010 components, but the full enacted Finance Act 2010 binary remains unresolved; the India Code file found for that Act contains only sections 78–82.
3. Complete Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, annual forms, instructions, schemas and validation rules.
4. As-enacted and consolidated CGST/IGST/UTGST/Compensation Acts with complete post-2017 amendment chains. Four India Code consolidated snapshots are queued, but collection_permission_status=terms_review_pending and permission_granted=false; no raw binary, hash or LFS media is claimed.
5. DTAA/TIEA/MoU/protocol versions with signature, notification, commencement and effective dates.
6. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decision bodies; prioritize judgments over pronouncement lists, cause lists and dispatch reports.
7. Last-known 278 search-index gaps and 21 unmanifested LFS pointers require a fresh catalogue/tree reconciliation; neither count was recomputed in this pass. One manifest record remains pending identity verification.

**Coverage remains incomplete.** No historical family/year catalogue sweep is declared complete.
