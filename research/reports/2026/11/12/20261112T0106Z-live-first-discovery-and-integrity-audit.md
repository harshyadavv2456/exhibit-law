# Live-first discovery and integrity audit — 12 November 2026, 01:06 UTC

## Executive result

**No new official Indian tax-law publication or substantive tax judgment/order body was verified in the 11-Nov 20:17 UTC to 12-Nov 01:06 UTC discovery window.** No new queue ID, PDF binary, or LFS payload was added in this pass. Historical backfill remains incomplete.

The official-source checks found four 11-Nov DGTR customs/trade-remedy procedural notices, but all four were already in the live queue and remain subject to DGTR's prior-reproduction-permission requirement. They are not new queue additions and no binary was downloaded.

## Live repository state at check start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit: `ffd89e008b4caac295d475663957e4fdbef2edbb`.
- Main tree: `405afed063cb9bb84a1558e50aab7fb4419b7dcf`; recursive tree fetch was complete (4,327 entries, not truncated), with 2,718 PDF-named paths.
- Live blob SHAs:
  - `research/download-queue.json`: `41524e50cd8157e35777a2f1f778d737535fb343`
  - `research/download-manifest.json`: `bab5bdac12dc5a0b21fee1cd97f5e0c96cacdc42`
  - `research/source-registry.json`: `98e147929fefefb84bc3afb5df8a67ebee8adbe2`
  - `research/LATEST.md`: `a21ac5564137daf6a0b94afc5367c1462ed288ec`
  - `research/COVERAGE.md`: `6a75c10bf976b2172ccd9b076f9fd6bf9ac67faf`
  - `research/backfill-plan.md`: `5663cbc9ca46f51420f179421ea515cd32577870`
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

The current main commit after the last report changed the queue/manifest refresh timestamps and evaluation result files; it did not change PDF paths or document records.

## New-release discovery

| Official source | Current observation | Triage |
|---|---|---|
| Income Tax e-Filing | Latest dated statutory items remain Notification 141/2026 (instrument dated 04-Nov; portal listing 06-Nov; effective 01-Apr-2026) and Notification 139/2026 (instrument dated 30-Oct; portal listing 03-Nov). Both are already represented. FADS 2026 rollout and the integrated payment module are operational portal announcements without a new dated instrument or separately versioned PDF in this check. | No new candidate. |
| CBIC / CBIC-GST | The visible HSNS Cess notifications 01–03/2026 and Advisory 09/2026 are already represented. | No new candidate. |
| CBIC Tax Information Portal | Search surface still exposes the 28-Oct-2026 10/2026-Central Tax (Rate) item; direct portal open timed out. | No new candidate or binary verified. |
| GST Council | Latest substantive press-release catalogue entry remains the 57th Meeting recommendations dated 08-Oct-2026; related FAQ is already represented. Recommendations remain nonbinding until implemented through operative instruments. | No new candidate. |
| eGazette | Search results show 11-Nov IDs 277843–277846 as Ministry of Road Transport and Highways items. The 10-Nov Ministry of Finance ID 277814 is a government-securities auction item, not tax law. ID 277819 has a generic Ministry of Finance listing title; its direct PDF timed out, so instrument identity and legal classification remain unknown. | No tax-law identity established; 277819 was not queued or classified. |
| Supreme Court | Latest visible judgments remain dated 06-Nov; latest visible orders remain dated 05-Nov/uploaded 10-Nov. No new tax-relevant substantive body was identified in the displayed latest lists. | No new case candidate. |
| ITAT | 11-Nov uploads are pronouncement/cause lists and administrative notices; no individual signed substantive order body was verified. | Lists are not treated as judgments. |
| GSTAT | The official home/search surface shows the BharatKosh payments circular dated 03-Nov and older announcements; the E-Journal announcement reports judgments through 31-Aug-2026. No new substantive judgment body was verified. | No new case candidate. |
| High Courts / treaties | No new official substantive tax decision body or treaty/protocol was verified in the current search window. Existing access and primary-PDF blockers remain documented below. | No new candidate. |

The four 11-Nov DGTR records already in the queue are:
- Ceramic Tablewares extension;
- DCC PUC/PCN and questionnaire-response extension;
- Persulphates PUC/PCN and questionnaire-response extension;
- Sodium Cyanide PUC/PCN and questionnaire-response extension.

All four are marked `permission_required_before_reproduction`. No permission was recorded and no PDF was fetched.

## Queue and manifest

**Queue:** 894 records / 894 unique IDs / 0 duplicate IDs; 344 direct PDF URLs; 58 candidate/alternate PDF URL records (53 candidate-only); 497 records without any direct or candidate PDF URL.

The persisted portal-discovery summary at 00:39:10 UTC reports 50 pages checked, 0 new candidates queued, 1 existing metadata candidate enriched, and 4 index failures. All four failures are official GSTAT paths reporting an SSL handshake failure. The legacy Income Tax headless API was skipped under the active manual cooldown.

**Manifest:** 2,708 records (2,707 `downloaded`, 1 `pending_identity_verification)); 2,697 PDF paths (2,696 downloaded, 1 pending). Declared bytes: 1,816,515,074 overall and 1,811,249,274 for PDF paths. Structured media-verification records: 33, representing 36,369,157 recorded actual bytes.

The manifest's current `last_run_summary` (00:39:37 UTC) records:
- attempted entries: 0;
- failures: 0;
- new files: 0;
- bytes downloaded / archived: 0 / 0;
- permission skips: 770;
- item retry-cooldown skips: 15, for eGazette and NAA/GSTAT items;
- active manual source cooldown: `www.incometaxindia.gov.in` through 2026-11-12 19:21 UTC after 11 HTTP 403 responses.

**This pass added 0 verified PDFs and 0 actual LFS payload bytes.** Manifest-declared bytes and LFS pointer-text bytes are not new payload uploads.

## Protected notification checks

Neither protected notification was requeued.

- **Notification 121/2026:** live manifest record remains `media_verification.status=verified`; `%PDF-` signature and first-page identity are recorded; actual byte count 421,278; SHA-256 / LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size 421,278. Current pointer blob SHA: `cd61e18ad863141661ab7238091f61e42a061fd5`.
- **DGIT(Systems) Notification 3 of 2026:** live manifest record remains `media_verification.status=verified`; `%PDF-` signature and first-page identity are recorded; actual byte count 929,515; SHA-256 / LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size 929,515. Current pointer blob SHA: `3bc7db17bcd420a878545d2899ceeaee2df54d09`.

These are existing verified records and matching LFS pointers, not new downloads in this run.

## Integrity and search-index audit

The repository's local integrity result at 00:40:03 UTC reports:
- 2,707 downloaded manifest documents;
- 2,707 SHA-256 checks with `full_hash=true`;
- 2,499 Git-LFS tracked files and 0 pointer-only document files after materialization;
- 2,434 indexed documents, 278 not yet indexed, and 0 stale index entries;
- no size/hash mismatch or missing-file error was reported.

The integrity result still has three warnings:
1. the pending eGazette 277401 Titanium Dioxide ADD candidate is present on disk but remains pending identity verification;
2. an extra Finance Act 2025 official-Gazette alias path is present without its own manifest path;
3. 278 archived documents are not yet in the search index.

This local integrity check is a size/hash and LFS-materialization check. It does **not** convert legacy manifest claims into first-page identity verification, nor does it represent new ingestion.

The last complete PDF/LFS tree crosswalk remains: 2,451 LFS pointer-text paths (321,223 Git bytes), 267 ordinary-Git PDFs (258,143,183 bytes), 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes, and 21 unmanifested pointer paths. The current tree still has 2,718 PDF paths; the latest main commit did not modify PDF paths. The 21-path reconciliation and full first-page/media audit remain open.

## Actions and runner status

- [Actions run #933](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43114443024) (scheduled) failed before visible workflow steps. Attempt 2 job `130849262233` reports no steps; log retrieval returned HTTP 404 `BlobNotFound`. No collector execution or runner-side source probes are evidenced. The exact pre-step platform cause is not exposed.
- [Actions run #932](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43095365985) (push) remains queued from 11-Nov 20:19:46 UTC.
- The workflow YAML still declares hourly cron `21 * * * *` UTC and discovery-before-ingestion. The separate hourly automation remains enabled. No manual rerun or alternate dispatch path was used.

A failed run with no visible steps is not a successful ingestion attempt; its collector attempts and failures are unknown/not executed, not a source-host failure.

## Source access and exact blockers

- `www.incometax.gov.in`: official latest-news page accessible in web research; no new dated statutory release. This is not a GitHub Actions runner reachability test.
- `cbic-gst.gov.in`: official homepage accessible in web research; visible items already represented.
- `gstcouncil.gov.in`: official press-release catalogue accessible; latest substantive item 08-Oct-2026.
- `sci.gov.in`: official latest-information page accessible; no new tax body in displayed latest lists.
- `itat.gov.in`: official search/notice-board results visible; direct page open timed out; visible 11-Nov material is lists/notices, not signed individual decisions.
- `gstat.gov.in`: official homepage/announcement results visible via web search, but the persisted portal-discovery script records four strict-TLS handshake failures on announcement, What's New, explore-service and orders paths. No TLS bypass; no current GitHub Actions runner probe.
- `taxinformation.cbic.gov.in`: search surface visible; direct open timed out. Earlier runner issuer-chain TLS/502 issue remains unresolved; no current runner probe.
- `egazette.gov.in`: search-index rows visible; direct 277819 PDF retrieval timed out. Prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; no current runner probe and no TLS bypass.
- `www.incometaxindia.gov.in`: manual HTTP 403 cooldown remains active until 19:21 UTC on 12-Nov; no retry during cooldown.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no bypass.
- `mea.gov.in`: prior 403/redirect-to-error-page access issue remains; no new treaty/protocol verified.
- `indiacode.nic.in`: existing Act metadata remains a discovery lead; the original Income-tax Act 1961 binary and source/terms validation remain unresolved.

Web accessibility and repository metadata are not claims of GitHub Actions runner reachability.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Original/as-enacted Income-tax Act, 2025 and its commencement/version history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Complete Income-tax Rules, 1962 and 2026, including amending notifications and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU texts and protocols with signed/publication/effective dates.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgment/order bodies; the GSTAT E-Journal announcement currently reports coverage only through 31-Aug-2026.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointer paths, the pending 277401 identity record, the Finance Act 2025 alias path, and the 278-document search-index gap.

**Coverage remains incomplete. No subject/year catalogue family is declared complete.**
