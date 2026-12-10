# Live-first official tax-law discovery and Actions runner retry

**Run window:** 2026-11-14T23:11:25Z to 2026-11-15T00:09:31Z UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `28371d0eb657e3886902a6c2644639ef2afb4af5`  
**Root tree at start:** `b80742938d948f0a28db68c8035c43fa6e91abbd` (recursive tree: 4387 entries; not truncated)

## Executive delta

- **New verified official releases:** 0 binding tax instruments, 0 dated statutory guidance versions, 0 substantive tax-decision bodies.
- **New queue IDs:** 0. No Gazette issue title was converted into a tax-law classification without constituent-document verification.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0.
- **Historical backfill:** 0 new candidates this pass. Existing high-value Supreme Court candidate 2026 INSC 536 remains queued pending raw binary and LFS validation.
- The authoritative workflow did not reach any step in either observed attempt; no collector execution or runner-side source probe occurred.

## Official release discovery

| Official source | Result in this window |
|---|---|
| [Income Tax e-Filing latest news](https://www.incometax.gov.in/iec/foportal/latest-news) | Page accessible. Latest dated statutory items remain Notification 141/2026 (dated 4-Nov; listed 6-Nov; effective 1-Apr-2026) and Notification 139/2026 (dated 30-Oct; listed 3-Nov). The 27-Oct Seventh Amendment Rules item remains a proposal, not notified Rules. |
| [GST Council press releases](https://gstcouncil.gov.in/press-release) | Page accessible; latest substantive entry remains the 57th Meeting recommendations dated 8-Oct-2026. These are recommendations, nonbinding until implemented by operative instruments. |
| [CESTAT notice index](https://cis.cestat.gov.in/noticestatus) | Page accessible. 13-Nov uploads are weekly dispatch/administrative reports; visible 2026 orders include Tour Order 96 (11-Nov) and Order 155 (9-Nov). No substantive tax judgment body was verified. |
| [CESTAT final-order search](https://cestat.gov.in/final-order-status-all) | Search page accessible but CAPTCHA-gated. No CAPTCHA bypass was attempted; no individual order body was retrieved. |
| [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/) and [latest judgments](https://www.sci.gov.in/latest-judgements/) | Latest Orders shows Rita Tikku v. State of Haryana, W.P.(C) 640/2026, order dated 5-Nov and uploaded 12-Nov; it is not a tax matter. Latest Judgements reports “No Documents found.” No new tax decision body was verified. |
| [eGazette](https://egazette.gov.in/) | Direct homepage timed out. No new 15-Nov tax instrument or PDF was verified. The prior GitHub Actions TLS certificate failure remains; certificate verification was not bypassed. |
| [CBIC-GST What's New](https://cbic-gst.gov.in/whatsnew.html) | Direct web open unavailable in this pass; no new instrument verified. Existing HSNS items remain represented. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Direct web open unavailable. Latest search-visible item remains Notification 10/2026-Central Tax (Rate), dated 28-Oct; no PDF binary/final URL verified. |
| [GSTAT](https://gstat.gov.in/) | Direct homepage returned 502 Bad Gateway; prior strict-TLS handshake failures remain unresolved. |
| ITAT, MEA treaty database and India Code | Not fully retested in this window. Previous direct blockers remain: ITAT notice-board timeout; MEA HTTP 403; India Code catalogue/PDF timeout. The legacy Income Tax India domain remains under its active HTTP 403 cooldown through 04:20:21 UTC; no retry was made. |

**Triage result:** 0 new queue candidates were added. Search/index rows without verified instrument identity or accessible official media remain leads only.

## Live repository state at start

- **Queue:** 938 records / 938 unique IDs / 0 duplicates; 361 direct PDF URLs; 79 candidate-PDF-URL records; 503 with neither.
- **Manifest:** 2714 records / 2712 unique IDs; {"downloaded":2713,"pending_identity_verification":1}; **1,819,848,171 manifest-declared bytes**. This is a manifest total, not a fresh binary rehash.
- Last stored collector summary timestamp: `2026-11-14T20:17:38Z`; it predates this pass and is not evidence that the present workflow job ran.
- The latest complete pointer crosswalk (14-Nov 22:10 UTC) recorded 2,457 LFS pointer texts (322,010 Git bytes), 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes, 267 ordinary-Git PDFs (258,143,183 Git bytes), and 21 unmatched pointer paths. Only 33 records carried structured media-verification objects (36,369,157 recorded bytes). No full LFS payload rehash was performed in this pass.
- Protected Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` with `media_verification.status=verified`. Their current pointer files match the manifest OID and size:
  - Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
  - DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
  - Both manifest verification records include the prior verified `%PDF-` signature and first-page identity. A separate constituent-instrument mapping is not configured for these two records. Neither was requeued.

## Actions and ingestion

- **Workflow:** `.github/workflows/ingest-official-pdfs.yml` still declares `schedule: 21 * * * *` UTC, `workflow_dispatch`, and push triggers. Scheduled run [#947](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43651118067) was observed.
- Attempt 1 (23:01:40–23:01:44 UTC) failed before visible steps.
- One manual rerun was made. Attempt 2 (00:08:47–00:08:50 UTC), job `132636737942`, also failed before visible steps: `runner_id=0`, empty `runner_name`, zero steps, and log retrieval returned `404 BlobNotFound`.
- **Exact blocker:** GitHub exposed no allocated runner and no job steps/logs. The underlying startup cause is not exposed; no unsupported attribution to billing, quota, TLS, or source-host failure is made.
- **Collector attempts/failures:** 0 / 0 (collector did not execute). **New verified PDFs:** 0. **Actual LFS bytes uploaded:** 0. No runner-side host probes occurred.
- No further manual retry was made after the second pre-runner failure; the scheduled automation remains enabled for later runs.

## Historical backfill status

No new historical candidate was added this pass. The existing official Supreme Court candidate remains metadata-only:

- **2026 INSC 536**, *Commissioner of Customs, Kandla v. M/s Reliance Industries Limited*, Civil Appeal 569/2012, judgment dated 25-May-2026.
- Official PDF URL: https://api.sci.gov.in/supremecourt/2011/36041/36041_2011_15_1501_71505_Judgement_25-May-2026.pdf
- PDF text was parsed in the prior discovery pass, but raw `%PDF-` signature, final URL, actual byte count, SHA-256 and LFS pointer/payload remain pending.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 provenance and amendment/commencement history.
3. Year-wise Finance Acts/Bills/memoranda, especially 2009–2014 and the enacted Finance Act, 2010 binary.
4. Income-tax Rules, 1962 and 2026, amendments/corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendment chains; CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU/protocol texts and amendment history.
7. Substantive signed Supreme Court/High Court/ITAT/CESTAT/GSTAT decisions.
8. Full LFS payload rehash and reconciliation of 21 unmatched pointer paths.

**Coverage remains incomplete. No subject/year catalogue is marked complete.**

## Automation status

The separate hourly automation was checked and remains enabled, with an hourly recurrence and no end date. It was left unchanged.
