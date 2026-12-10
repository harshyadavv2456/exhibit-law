# Live-first tax-law sweep — 14 November 2026, 17:09:25 UTC

## Scope and live-state boundary

This pass covers the official-source discovery window from the last live queue refresh at 16:20:42 UTC through 17:09:25 UTC. New-release discovery was performed before considering historical gaps. The live queue and manifest were fetched from `main`; the current recursive tree could not be enumerated through the exposed authenticated connector for this private repository, so no new full-tree/LFS crosswalk is claimed.

Live blob SHAs fetched at the start of this pass:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `5bc74574e88bcc16be8ef7c58edb714fea1423a9` |
| `research/download-manifest.json` | `dab1385f83a3ce49150e7c2b43dededf43e19ece` |
| `research/source-registry.json` | `5f02d0561245c1687699955bae714f4f7ef84713` |
| `research/COVERAGE.md` | `93e6cfa9c1886c61ebe2a08022bb7d140560c05f` |
| `research/backfill-plan.md` | `2a6939792f190cf70c5f2765181330e8defb5a09` |
| `research/LATEST.md` | `fe0bead4f2f630c6319eef4596bf18e4f766a2dc` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |
| `scripts/ingest_official_pdfs.py` | `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d` |

The latest commit returned by the repository-scoped commit search was `e9eafa5ce1c7d803f610971c04df11f5d997e637` (14-Nov 16:25:18 UTC). Its diff updated queue/manifest timestamps and evaluation outputs; it did not add or change PDF/LFS media paths. This is the latest visible commit, not an independently re-read branch-ref SHA.

## New official publication discovery — primary workstream

**New in-scope releases verified in 16:20:42–17:09:25 UTC: 0 binding tax instruments, 0 dated legal-guidance versions, 0 substantive tax judgment/order bodies, and 0 new queue IDs.** No historical candidate was added in this pass.

- **Income Tax Department/e-Filing:** the official Latest News page still shows Notification 141/2026 (instrument dated 04-Nov, listed 06-Nov, effective 01-Apr-2026) and Notification 139/2026 (dated 30-Oct, listed 03-Nov) as the latest dated statutory items. The 27-Oct Seventh Amendment Rules entry remains a proposal, not an enacted rule. No later dated release was verified. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- **CBIC-GST:** the official homepage's visible HSNS items are Notifications 03/2026, 02/2026 and 01/2026, HSNS Act No. 35 of 2025, and Advisory 09/2026. These are already represented in the archive/queue; no new item was identified. Source: https://cbic-gst.gov.in/
- **CBIC Tax Information Portal:** the visible latest-updates surface still shows 10/2026-Central Tax (Rate), dated 28-Oct-2026. Direct retrieval returned a 502 response in web research; no new CBIC instrument was verified and no runner-side test occurred. Source: https://taxinformation.cbic.gov.in/
- **GST Council:** the latest visible substantive press release remains the 57th Meeting recommendations dated 08-Oct-2026. Those recommendations remain nonbinding until implemented through operative legal instruments. The 03-Nov officers' committee OM is administrative material, not a new statutory instrument. Source: https://gstcouncil.gov.in/press-release
- **eGazette:** the official index's visible 14-Nov extraordinary rows concern BIS, Railways, MoRTH, TRAI and parliamentary/administrative matters; none is visibly a Ministry of Finance tax instrument. Weekly issues CG-DL-W-14112026-277905, 277906 and 277907 are multi-ministry/multi-subject issues and remain unclassified until their contents are identity-checked. The three 13-Nov Ministry of Finance index leads CG-DL-E-13112026-277892, 277893 and 277899 are already in the queue as metadata-only candidates. The official PDF detail/first pages were not accessible in this pass; no legal classification, effective date, or media-verification status was promoted from index titles. Sources: https://egazette.gov.in/
- **Courts and tribunals:** Supreme Court latest-order checks did not surface a new tax decision body. ITAT's current What's New surface showed upcoming cause lists and bench/administrative notices, not a signed individual order. CESTAT's display board is a daily court-activity surface; its final-order search remains CAPTCHA-gated, and no access control was bypassed. GSTAT pages remain TLS/handshake constrained in the latest collector refresh. No new substantive tax judgment/order was verified.

No third-party mirror was used as an official source, classification basis, or archive endpoint. No candidate was requeued merely because an index title or mirror transcript existed.

## Queue and manifest snapshot

- **Queue:** 934 records, 934 unique IDs, 0 duplicate IDs; 360 direct PDF URLs, 79 candidate PDF URLs (74 candidate-only), and 500 records with no direct or candidate PDF URL. Queue blob SHA: `5bc74574e88bcc16be8ef7c58edb714fea1423a9`.
- **Manifest:** 2,714 records / 2,712 unique IDs / 2 duplicate IDs; 2,713 `downloaded` status records and 1 `pending_identity_verification`; 2,703 PDF paths and 11 non-PDF official JSON schema records. Total declared bytes: **1,819,848,171** (downloaded-status records: 1,819,026,303 bytes; pending identity record: 821,868 bytes). Manifest blob SHA: `dab1385f83a3ce49150e7c2b43dededf43e19ece`.
- The manifest's stored 16:21:34 UTC `last_run_summary` reports 0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived and 0 failures; 816 permission skips and 9 per-item retry-cooldown skips (eGazette and NAA). This stored summary is not evidence that the failed Actions job executed.
- **New verified PDFs this pass: 0. Actual LFS payload bytes added: 0.** No binary was downloaded or uploaded by this pass.
- Notification 121/2026 remains recorded in the live manifest as downloaded/media-verified: 421,278 bytes, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. DGIT(Systems) Notification 3 of 2026 remains downloaded/media-verified: 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Neither was requeued. Their stored verification records were checked; payloads were not freshly materialized or rehashed in this pass.

The last documented full tree/LFS crosswalk (14-Nov 16:14 UTC) recorded 4,377 tree entries, 2,724 PDF paths, 2,457 LFS pointer texts (322,010 Git bytes), 2,436 manifest-matched pointers with 1,556,439,188 manifest-declared payload bytes, 267 ordinary-Git PDFs (258,143,183 bytes), and 21 unmatched pointers (one Finance Act 2025 duplicate alias and 20 sample fixtures). Full LFS payload rehash was not performed. Because the live recursive tree was not readable in this pass, these remain the last audited tree figures, not a fresh tree measurement.

## Workflow, attempts, and source blockers

- Workflow YAML still declares hourly cron `21 * * * *` UTC, discovery steps before media ingestion, and `cancel-in-progress: false`. The enabled-state API flag for the repository workflow is not directly exposed by the available reader.
- Latest Actions run recorded in the live source-registry audit: [run #944](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248), attempt 3, job 132505682788. It failed before visible steps, no runner was allocated, and log retrieval returned `404 BlobNotFound`. Collector attempts attributable to that attempt: 0; collector failures: 0. The run therefore provides no runner-side host reachability evidence.
- The latest queue portal refresh (16:20:42 UTC) reports 50 pages checked, 0 new candidates, 1 existing metadata enrichment, and four GSTAT TLS handshake failures (`SSLV3_ALERT_HANDSHAKE_FAILURE`). The `www.incometaxindia.gov.in` headless API sweep was skipped under an active manual cooldown through 2026-11-15T04:20:21Z after 11 prior HTTP 403 failures. These observations are not proof of GitHub Actions runner reachability.
- **eGazette:** direct detail/PDF retrieval remains unavailable in web research; the prior GitHub Actions certificate-verification failure remains unresolved. TLS verification was not disabled.
- **CBIC Tax Information Portal:** current index surface visible, direct open 502; no runner test.
- **GSTAT:** latest collector refresh recorded four TLS handshake failures; no retry bypass.
- **MEA treaty database:** prior HTTP 403 remains an unresolved source blocker; no new treaty/protocol was verified.
- **CESTAT:** final-order search CAPTCHA-gated; no CAPTCHA bypass.
- **Income Tax Department legacy host:** manual cooldown remains active until 2026-11-15T04:20:21Z; no retry was made.
- The failed Actions attempt did not allocate a runner, so no official host can be reported as newly working from the Actions runner in this pass.

## Historical backfill — secondary workstream

No historical candidate met both exact official-source/version and lawful-reproduction thresholds in this pass. Existing leads remain unchanged:

1. **Income-tax Act, 1961:** the current Finance Act 2026 consolidation is archived, but the original as-enacted Act and complete amendment/commencement history remain missing. The India Code PDF candidate is a consolidated text with an uncertain exact cutoff, not the original as-enacted text; it remains queued for version/rights review.
2. **Income-tax Act, 2025:** the original enacted Act and 30-Jan-2026 corrigenda are already in the manifest; the Finance Act 2026 amended consolidation is also archived. Reconcile commencement and amendment/version history rather than treating the original text as missing.
3. **Finance Acts/Bills/memoranda:** year-wise coverage remains incomplete, especially 2009–2014 and the full enacted Finance Act, 2010. The 21 Finance Bill 2010 components remain Bill-stage/explanatory materials with `terms_review_pending`; they must remain distinct from enacted law. CBDT Circular 01/2011 is explanatory guidance, not the enacted Finance Act.
4. **Income-tax Rules:** the final Income-tax Rules, 2026 are archived; the 1962 Rules' original/consolidated versions, amendment chain, corrigenda, annual forms and validation versions remain incomplete. The official department Rules 1962 source candidate remains version/rights pending.
5. **GST:** the CGST Act 2017 as-enacted Gazette text and a 2022 consolidation are archived; the 2026 India Code consolidation candidate remains terms-pending. IGST/UTGST/Compensation Act and Rules amendment chains still need subject/year reconciliation.
6. **Treaties:** DTAA/TIEA/MoU/protocol texts and their signature, notification, commencement and effective-date histories remain incomplete.
7. **Case law:** build the substantive signed SC/HC/ITAT/CESTAT/GSTAT corpus; cause lists, display boards and administrative notices are not decision bodies.
8. **Media integrity:** complete the 21 unmatched-pointer review and a full LFS payload rehash before making any archive-wide integrity claim.

No subject/year catalogue is complete. No source-unavailable or rights-gated gap is marked complete.

## Pass result

| Measure | Result |
|---|---:|
| New official in-scope publications verified | 0 |
| New queue IDs | 0 |
| New verified PDF binaries | 0 |
| Actual LFS payload bytes uploaded | 0 |
| Collector PDF attempts / failures | 0 / 0 |
| Remaining queue | 934 |
| Manifest records / declared bytes | 2,714 / 1,819,848,171 |
| Latest recorded Actions attempt | #944 attempt 3 — failed before steps; no runner |

