# NeuroTrom AI Tax-Law Collector — live-first official release sweep

**Checked:** 3 November 2026, 02:34 IST (2 November 2026, 21:04:14 UTC)  
**Run:** automation turn 11  
**Discovery window:** 2 November 2026, 20:05:29 UTC to 21:04:14 UTC

## Executive result

- New primary-verified Indian tax-law instruments: **0**
- New official listing candidates: **0**
- New historical candidates: **0**
- Existing candidates materially enriched: **1** (official India Code alternate bitstream URL for the consolidated Income-tax Act 1961 candidate)
- New verified PDF binaries: **0**
- Actual new LFS bytes: **0**
- Queue: **323 unique candidates**, zero duplicate IDs
- Manifest: **2,703 records**, 2,702 downloaded, one pending identity verification
- Manifest-declared bytes: **1,814,315,486**
- Full recursive tree: **4,062 entries**, 2,712 PDF paths, not truncated

No document was classified as tax law from a title, search snippet or cause list alone.

## 1. New-release discovery

### Delhi High Court — 3 November pronouncement material

Reviewed the official [combined pronouncement schedule](https://delhihighcourt.nic.in/files/2026-11/announcements/combined_pro_03.11.2026.pdf) (14 pages) and [supplementary pronouncement schedule](https://delhihighcourt.nic.in/files/2026-11/announcements/03112026.pdf) (one page).

Text searches of the 14-page schedule for “Income Tax”, “Commissioner of Income Tax”, “GST”, “Customs”, “Excise” and “Revenue” returned no matches. The supplementary schedule concerns W.P.(C) 13167/2025 and is not tax-related. Both files are pronouncement schedules, not judgment bodies. Neither was added to the substantive judgment queue.

### Supreme Court

The official [Supreme Court homepage](https://www.sci.gov.in/) now shows the 3 November oral-mentioning list under Latest Information. Its Judgments and Orders panels displayed “No records found” in this retrieval. This is not a judgment publication and no tax order was identified. No new case candidate was added.

### CESTAT integrity recheck

The official [case-detail page for diary 87549/2018](https://cestat.gov.in/casedetailreport/2748210875492018/mumbai) directly shows **Case Status: Pending**. A cached official-domain search-index snippet had suggested disposal under Final Order 86223-86232/2026; the current direct page conflicts with that snippet. The existing Sodexo batch candidate remains unresolved. Do not infer that the batch order covers this diary.

The official [Final Order Search](https://cestat.gov.in/final-order-status) exposes a CAPTCHA. No bypass was attempted; the order PDF and reproduction permission remain unresolved.

### Other official listings

- [GST Council](https://www.gstcouncil.gov.in/): “What’s New” still leads with the 57th-meeting recommendations and related FAQ dated 8 October 2026. Recommendations remain nonbinding until implemented through operative notifications/rules.
- [CBIC-GST](https://cbic-gst.gov.in/): homepage accessible; visible notices are older operational advisories. No new 3 November tax instrument surfaced.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): official search result still showed 28 October 2026 Notification 10/2026-Central Tax (Rate), already represented in the queue. Direct page retrieval returned HTTP 502.
- [Income Tax Department](https://www.incometaxindia.gov.in/): homepage, circulars and notifications routes opened, but extracted listing pages were dynamic shells without dated result rows. No new 3 November notification was verified. Notification 137/2026 is already in the manifest and was not requeued.
- [ITAT](https://itat.gov.in/): direct homepage retrieval timed out with HTTP 400; no new substantive judgment PDF verified.
- [eGazette](https://egazette.gov.in/): no new 3 November tax result surfaced in search. Direct retrieval remains unavailable here; runner TLS certificate-verification failures and item cooldowns remain.
- GSTAT direct retrieval timed out; prior runner-side strict-TLS issuer-chain failures remain.
- DGTR prior runner probes recorded three timeouts; no new dated instrument was verified. Existing reproduction-permission holds remain.

## 1A. Historical backfill enrichment — Income-tax Act 1961

The existing consolidated Act candidate now uses this direct official India Code URL as its primary `pdf_url`/ `direct_document_url` for future authorized runner retrieval:

https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf

The official India Code catalogue identifies Act ID 196143, Act 43 of 1961, enactment date 13 September 1961 and enforcement date 1 April 1962. The PDF text identifies “THE INCOME-TAX ACT, 1961”, “ACT No. 43 OF 1961” and “13th September, 1961”; section 1(3) states commencement on 1 April 1962. The latest positive amendment reference located in this PDF is Act 7 of 2019, section 8 (effective 1 April 2020). This supersedes the earlier Act 13 of 2018 reference as the latest positive match found. The exact last amendment incorporated remains unknown; no consolidated cutoff is asserted. The PDF contains the caveat “Subject to verification and confirmation by the Department.”

This is a consolidated amended text, **not** the original as-enacted Act. The original Gazette binary remains unresolved. Web text extraction is discovery evidence only: no raw PDF bytes, `%PDF-` signature, actual byte count, SHA-256, runner final URL or LFS pointer was verified. Reproduction terms remain `terms_review_pending`; no archival status was changed.

The existing queue candidate was enriched with the direct URL and the previous upload-host URL was preserved as an alternate. The ingestion script consumes `pdf_url` or `direct_document_url`, not `alternate_official_pdf_url` alone. Rights remain `terms_review_pending`, so no download was attempted. No new candidate was created and no PDF/LFS bytes were added.

## 2. Live repository state

**main at run start:** `fdcd697e0b477f98d626a472dc81de2ddccafac8`  
**main tree:** `1d0c0e103df3678a70400ecf4482fd94f5dff6f5`  
**tree entries:** 4062 (not truncated)  
**PDF paths:** 2712

### Manifest

| Metric | Value |
|---|---:|
| Records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,80,90,49,686 |
| Downloaded PDF-path bytes | 1,80,82,27,818 |
| Total declared bytes | 1,81,43,15,486 |

The one pending manifest record remains Gazette 277401, Titanium Dioxide, with 821,868 declared bytes but status `pending_identity_verification`. It is not counted as a verified archived PDF.

### Queue

- 323 documents, 323 unique IDs, 0 duplicates.
- 211 entries have a direct PDF URL; 112 do not.
- The next known eGazette per-item retry window begins at 03:47:11 UTC on 3 November (09:17:11 IST). Nine eGazette items were skipped under cooldown in Actions #645; do not retry before their individual timestamps.

### Tree-to-manifest crosswalk

- Manifest PDF paths: 2692
- Missing manifest PDF paths in tree: 0
- Extra PDF paths: 20
- Extra sample/fixture PDF paths: 20
- Unmanifested non-sample PDF paths: 0

All manifest PDF paths are present in the current recursive tree. This is a path crosswalk, not a fresh hash of all LFS payloads.

## 3. GitHub Actions — actual ingestion result

[Scheduled workflow run #645](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41522687174)  
Run ID: `41522687174` · Job ID: `125542433562` · Head: `1ff5c051f6911fc44cb02800e194bd3d121470f7`

**Workflow conclusion: success**

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Retrieval/validation failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 253 |
| Source cooldown skips | 0 |
| Manual source cooldown skips | 0 |
| Per-item retry cooldown skips | 9 |
| Priority LFS step | Success |
| Remaining queue | 323 |

The nine per-item retry skips were for `egazette.gov.in`. Manual cooldown hosts recorded by the script were `www.incometaxindia.gov.in` and `www.mea.gov.in`, but manual cooldown skips were zero. The 253 permission skips are rights holds, not download failures.

This was a successful workflow execution but **not** a successful media-ingestion run: no candidate was attempted and no new media was added.

## 4. Protected notification LFS pointers

The three pointer blobs were fetched from the live tree. Their SHA-256 OIDs and sizes match the manifest:

| Document | Bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |
| Notification 137/2026 | 2,070,763 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` |

The underlying LFS payloads were not freshly downloaded and rehashed in this pass. Prior first-page/media validation evidence remains recorded. None was requeued.

## 5. Source blockers and cooldowns

| Host | Exact current observation |
|---|---|
| `taxinformation.cbic.gov.in` | Direct web retrieval HTTP 502; latest visible official search result is 28-Oct Notification 10/2026 CT(R), already queued. |
| `egazette.gov.in` | Direct retrieval unavailable; known runner TLS certificate-verification failures; nine per-item cooldown skips in #645. |
| `gstat.gov.in` | Direct retrieval timeout; prior runner strict-TLS issuer-chain failures on four paths. |
| `dgtr.gov.in` | Three prior runner timeouts; reproduction permission still required for held material. |
| `www.incometaxindia.gov.in` | Runner HTTP 403 cooldown through 3-Nov 20:15:24 UTC. |
| `www.mea.gov.in` | Runner HTTP 403 cooldown through 2-Nov 23:30:05 UTC. |
| `cestat.gov.in` | Case-status page accessible; final-order search CAPTCHA-gated. |
| `itat.gov.in` | Direct homepage returned HTTP 400 timeout. |

Web-research access worked for the Delhi High Court PDFs, GST Council homepage, CBIC-GST homepage, Supreme Court homepage, Income Tax Department pages and CESTAT case-status/search pages. These are not runner-side binary-ingestion tests. No new per-host runner probes were executed in this orchestration.

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party mirror was used for official archive media.

## 6. Historical coverage remains incomplete

Last recorded full audit:
- 278 archived-but-unindexed documents.
- 2,488 tracked LFS objects; only 80 hash-checked.
- Full LFS hash audit incomplete.
- Subject/year catalogues not reconciled.

Highest-value gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols, including India–USA Indian-notified PDF, terms and effective-date reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

No historical PDF was added. No subject/year family is declared complete.

## 7. Scheduling and operational state

- Repository workflow YAML cron: `21 * * * *` UTC.
- Latest observed scheduled event: Actions #645 at 20:49:16 UTC, completed successfully at 20:52:45 UTC. This proves the scheduled workflow ran; the independent workflow-state API flag remains unavailable.
- The separate **NeuroTrom Tax-Law Updates** automation is enabled, hourly and has no end date. It was not paused or cancelled.

## 8. Repository changes in this checkpoint

- `research/download-manifest.json`: unchanged; no new PDF media.
- `research/download-queue.json`: unchanged; no new candidate and no duplicate.
- `research/source-registry.json`: this sweep, full tree audit, Actions #645 evidence, current host observations and schedule observation recorded.
- `research/LATEST.md`: refreshed.
- `research/COVERAGE.md`: current manifest/tree metrics and unresolved gaps refreshed.
- `research/backfill-plan.md`: live-release monitoring remains primary; historical backfill remains secondary and incomplete.
- New Markdown and JSON run reports added.

No workflow code or LFS media was changed.
