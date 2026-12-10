# 11-Nov-2026 11:48 UTC — live-first discovery, official-source checks and Actions retry

## Run result

Discovery window: 2026-11-11T11:35:25Z–11:48:47Z. **New binding tax instruments: 0; new substantive tax judgment/order bodies: 0; new official guidance candidates with a verifiable new version: 0; new queue IDs: 0; new verified PDFs: 0; actual LFS payload bytes added: 0.** No historical candidate gained a verified alternate official binary in this pass.

The official Income Tax Department legal-heir help page was inspected after a search snippet suggested an 11-Nov review date. The page's rendered update field was dynamic ("current time"), and its user-manual destination was HTML; the visible PDF icons linked to SVG assets. No new version date or PDF binary could be verified, so it was not treated as a new publication or queued.

## Live repository state at check start

- `main`: `22eb21779f5aa7a84483d465388def6f2cb1be85` (commit 2026-11-11T11:35:25Z).
- Tree SHA: `22eb21779f5aa7a84483d465388def6f2cb1be85`; 4,319 tree entries; tree response not truncated.
- `research/download-queue.json` blob: `cb00f32d64c42027ee2d121ae9bc30b48baed5fe`; `updated_at_utc=2026-11-11T08:30:43Z`.
- `research/download-manifest.json` blob: `adf350176bdc2ac02d48887046e56580573b84aa`; `updated_at_utc=2026-11-11T08:33:34Z`.
- Queue: **893 records / 893 unique IDs / 0 duplicates**; 343 direct-PDF URL records; 58 candidate-URL records (53 candidate-only); 497 records with no direct or candidate PDF URL. No queue change occurred in this pass.
- Manifest: **2,708 records** (2,707 `downloaded`, 1 `pending_identity_verification`); 2,697 PDF paths (2,696 downloaded-status, 1 pending); **1,816,515,074 total declared bytes**, including **1,811,249,274 PDF-path declared bytes**.
- Structured media-verification records: **33 records / 36,369,157 recorded actual bytes**. These are recorded audit fields, not a fresh full-payload rehash.
- Live tree crosswalk: 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 pointer-text bytes; 2,430 manifest-tracked pointers / 1,553,106,091 manifest-declared payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested LFS pointer paths. All 2,697 manifest PDF paths exist. No full LFS payload rehash was performed. Pointer-text bytes are not PDF payload bytes.

## Priority records rechecked

- CBDT Notification 121/2026 remains `downloaded`: manifest records `media_verification.status=verified`, `%PDF-` signature, first-page identity "CBDT Notification No. 121/2026, G.S.R. 830(E)", 421,278 bytes and SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer OID and size match.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`: manifest records `media_verification.status=verified`, `%PDF-` signature, first-page identity "DGIT(Systems) Notification No. 3 of 2026, Form 98", 929,515 bytes and SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer OID and size match.
- Neither was requeued. Their payloads were not freshly rematerialized in this pass; the current check verified the live manifest records and pointer-text crosswalk.

## Official-source discovery

| Official source | Result in this pass |
|---|---|
| Income Tax Department e-Filing latest news | Page responded. Latest dated statutory items remain Notification 141/2026 (portal date 06-Nov; instrument date 04-Nov; effective 01-Apr-2026) and Notification 139/2026 (portal date 03-Nov; instrument date 30-Oct); both already represented. |
| CBIC-GST | Homepage responded; visible HSNS notifications 03/2026, 02/2026 and 01/2026 are already represented. |
| CBIC Tax Information Portal | Search surface still shows the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) batch. Direct open timed out; no new binary or runner success verified. Prior issuer-chain TLS/502 blocker remains. |
| GST Council | Official press-release catalogue responded; latest substantive item remains 57th Meeting recommendations dated 08-Oct-2026. Recommendations remain nonbinding until implemented by operative instruments. |
| Supreme Court of India | Latest Orders page responded; visible orders are dated 05-Nov and uploaded 10-Nov. Latest visible judgment bodies are dated 06-Nov. No new substantive tax decision body surfaced in the displayed latest lists. |
| ITAT | Official search index shows 10-Nov uploads, including Mumbai pronouncement list for 11-Nov; these are lists/notices, not individual signed order bodies. Direct notice-board open timed out. |
| High Courts | Searches of official Delhi, Bombay, Allahabad and Patna surfaces did not verify a new 11-Nov substantive tax judgment/order body. Existing Delhi CUSAA and Bombay ITXAL leads remain permission/media pending. |
| India Code | Official Income-tax Act, 1961 page responds and confirms Act ID 196143, Act No. 43, enactment 13-Sep-1961 and enforcement 01-Apr-1962. Direct PDF open timed out; this does not establish the original as-enacted binary. |
| eGazette | No fresh runner test. The previously observed DNS/connection failure and strict-TLS certificate-verification failure remain; TLS was not bypassed. |
| Legacy Income Tax host | `www.incometaxindia.gov.in` remains on HTTP 403 cooldown through 2026-11-11T18:43:38Z; no retry was made. |
| GSTAT / CESTAT / MEA | Prior GSTAT catalogue discovery recorded four strict-TLS handshake failures (not a current runner test); CESTAT final-order search remains CAPTCHA-gated; MEA treaty page previously returned HTTP 403. No bypass was attempted. |

Web/search accessibility, queue-discovery environment observations and GitHub Actions runner reachability are separate. This pass did not obtain a runner-side source test.

## Actions execution

- Latest collector workflow run: [#923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226), event `workflow_dispatch`.
- Attempt 1: job 130497459439; zero visible steps; log retrieval returned 404 `BlobNotFound`.
- Attempt 2 (authorized retry): job 130501531101; again zero visible steps; log retrieval returned 404 `BlobNotFound`.
- No runner was allocated/visible; the collector did not execute. Collector attempts/failures attributable to these two Actions attempts: **0 / 0**; actual LFS bytes uploaded: **0**. The exact pre-step platform cause is not exposed.
- The manifest's last collector summary (08:33:34Z) separately records 0 attempts, 0 failures, 0 new files and 0 bytes archived, plus 769 permission skips and 15 item retry-cooldown skips. That summary predates this Actions run and is not an Actions execution result.
- Workflow YAML continues to declare hourly cron `21 * * * *` UTC. The separate hourly automation remains enabled with no end date; it was not paused or cancelled.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. As-enacted Income-tax Act, 2025 Gazette text and commencement/version history; the available amended text is not a substitute for the original Gazette version.
3. Finance Acts, Bills and memoranda year by year, especially 2009–2014 and the complete Finance Act, 2010.
4. Complete Income-tax Rules 1962 and 2026 with amending notifications and corrigenda.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and the CBIC notifications, circulars, instructions and orders series.
6. DTAA/TIEA/MoU treaty texts and protocols with Indian-notified counterparts.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies; catalogue/year reconciliation remains incomplete.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointer paths and perform a full payload rehash.

**Coverage remains incomplete.** No subject/year catalogue family is marked complete. No third-party mirror was used as archive media, no TLS checks were disabled, and no new binary media was written in this pass.
