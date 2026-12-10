# Live-first official release sweep and priority reset

**Checked:** 2 November 2026, 18:10:55 UTC (23:40:55 IST)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `b7ace4f11a5c048313f107fa5eb0c0686762ff83`  
**Root tree at start:** `4cf44f1d59199f9bdbc8005b0fe3febbef499265`

## Priority correction

Live discovery and triage of new official publications remain the first task on every run. Historical backfill is a parallel, secondary workstream and must never gate new-release monitoring. This explicitly supersedes the earlier 17:35 checkpoint wording that suggested completing the historical corpus before entering incremental mode.

## 1. New-release discovery

No new primary-verified in-scope tax-law instrument was identified between the previous checkpoint (17:06:56 UTC) and this check.

| Delta | Count |
|---|---:|
| New primary-verified tax-law instruments | 0 |
| New official listing candidates added | 0 |
| New dated official guidance candidates added | 0 |
| New historical candidates added | 0 |
| Queue candidates added | 0 |
| New verified PDF binaries | 0 |
| Actual new LFS bytes | 0 |

### Official Gazette

The official eGazette search-index results continue to show:

- **Gazette 277574** — Ministry of Finance, publish date 1 November 2026, subject fragment “The Sea Cargo Manifest and Transshipment Four...”. This is already queued as `egazette-live-cg-dl-e-01112026-277574-candidate`. Its official listing and publication date are verified, but the full title, constituent instrument number, effective/commencement date, direct official PDF URL and actual PDF binary remain unresolved. Do not promote secondary reports of Notification 90/2026-Customs (N.T.) / G.S.R. 965(E), and do not synthesize a numeric PDF URL.
- **Gazette 277581** — weekly multi-ministry/multi-subject issue, published 2 November 2026; already queued for constituent-level scope review. It is not yet a tax instrument.
- Gazette 277575 (Rural Development Rules), 277577 (Road Transport), 277578 (Railways), 277579 (Social Justice) and 277580 (draft Drugs Rules) were visible in the official listing and excluded as outside tax-law scope.

The official Gazette search result is useful listing evidence; direct session-page retrieval was unavailable in this pass. No PDF was downloaded and no binary identity is claimed.

### Other official portals

- **CBIC-GST:** Official homepage accessible. The visible “What's New” list includes HSNS CESS Notifications 01/2026–03/2026 and Advisory 09/2026; no new dated tax instrument after the prior checkpoint was verified.
- **GST Council:** Official press-release index accessible. Latest listed item remains the 57th GST Council meeting recommendations dated 8 October 2026. These recommendations are nonbinding until implemented through competent statutory instruments.
- **Income Tax e-Filing:** Search snippets marked several help pages as reviewed on 2 November, but opened pages rendered a dynamic “current time” placeholder and/or retained older article dates (25 July 2022 and 6 November 2022). No independently dated new guidance version was verified; none was queued.
- **ITAT:** The 2 November “What's New” entries were a Kolkata constitution list, Pune revised bench constitution and Pune revised cause list. These are administrative/bench materials, not substantive judgments.
- **Delhi High Court:** An official 2 November pronouncement listing identifies `combined_pro_02.11.2026.pdf`. The combined list was not available for case-level inspection in this pass; no specific tax judgment was identified. It was not queued as a substantive judgment or misclassified as one.
- **Supreme Court:** Official 2 November cause-list/index pages were visible; no new substantive tax judgment/order binary was identified in this bounded search.
- **CBIC Circular 47/2026-Customs / SCMTR:** No exact official CBIC primary listing was located. The existing queue item remains secondary-only, with blank PDF URL and no verified instrument identity/effective date.
- **GSTAT / DGTR:** No new in-scope primary record was verified in this pass. Prior runner-side GSTAT TLS/handshake failures and DGTR timeouts remain open; DGTR's 2 November PUC/PCN communication remains permission-held for reproduction.

Official source links:
- [eGazette](https://egazette.gov.in/)
- [CBIC-GST](https://cbic-gst.gov.in/)
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release)
- [Income Tax e-Filing help centre](https://www.incometax.gov.in/iec/foportal/help)
- [ITAT What's New](https://itat.gov.in/page/whatsnew)
- [Delhi High Court pronouncement listing](https://delhihighcourt.nic.in/web/pronouncement-judgement-02112026)
- [Supreme Court cause lists](https://www.sci.gov.in/cause-list/)

## 2. Latest ingestion workflow evidence

[GitHub Actions run #643](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41492556109)  
Event: `workflow_dispatch` · Created 17:35:13 UTC · Completed 17:41:48 UTC · Conclusion: success.

The job log, not the green conclusion alone, reports:

| Metric | Run #643 |
|---|---:|
| Download attempts | 0 |
| New verified PDFs | 0 |
| Actual LFS bytes uploaded | 0 |
| Retrieval/validation failures | 0 |
| Permission/reproduction skips | 253 |
| Source cooldown skips | 0 |
| Manual cooldown hosts | `www.incometaxindia.gov.in`, `www.mea.gov.in` |
| Per-item retry cooldown skips | 9 |
| Per-item retry host | `egazette.gov.in` |
| Priority LFS verification step | Success |

This was a **no-ingestion** run, not a media-progress run. The latest manifest summary snapshot (updated 17:50:24 UTC) independently records 0 attempts, 0 new files, 0 bytes, 0 failures, 253 permission skips and 9 eGazette retry-cooldown skips. The summary timestamp is later than the visible #643 job completion; it is reported as a live manifest snapshot, not silently attributed to the job.

The latest observed scheduled repository workflow run remains [#638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511), created 11:17 UTC. The workflow YAML still contains cron `21 * * * *` UTC. No later `schedule` event appears in the latest 20-run Actions listing through #643; the repository workflow's independent enabled-state API flag is not directly verified. The separate hourly automation executing this run remains enabled with no end date.

## 3. Live archive and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDF records | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total manifest-declared bytes | 1,814,315,486 |
| Queue documents | 323 |
| Unique queue IDs | 323 |
| Duplicate queue IDs | 0 |

The one pending manifest record remains Gazette 277401 (Titanium Dioxide), awaiting identity verification. The manifest was not modified because no new PDF media was verified.

### Recursive tree crosswalk

| Check | Result |
|---|---:|
| Recursive tree entries | 4,058 |
| Tree truncated | No |
| PDF paths in tree | 2,712 |
| Manifest PDF paths | 2,692 |
| Manifest paths missing from tree | 0 |
| Extra PDF paths | 20 |
| Sample/fixture extras | 20 |
| Unmanifested non-sample PDF paths | 0 |

This is a path crosswalk, not a full rehash of all LFS payloads.

### Protected notification pointers

The current Git LFS pointer text for all three protected documents matches manifest SHA-256 and byte size:

- `income-tax-notification-121-2026-fifth-amendment-rules`: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer OID/size match.
- `dgit-systems-notification-3-2026-form-98-registration`: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer OID/size match.
- `income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288`: 2,070,763 bytes; SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`; pointer OID/size match.

The underlying payloads were not re-downloaded/rehashed in this pass. Notifications 121/2026 and 3 of 2026 remain downloaded and were not requeued. Notification 137/2026 also remains downloaded and was not duplicated.

## 4. Historical backfill — secondary, still active

No new historical candidate or historical PDF was added in this pass. The existing India–USA DTAA Indian-notified text candidate remains HTML-only; direct Gazette PDF resolution, reproduction terms and the effective-date conflict remain unresolved.

Highest-value remaining gaps:

1. Original/as-enacted Income-tax Act 1961 and full amendment/version history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Finance Bills and explanatory memoranda.
4. CGST, IGST, UTGST and Compensation Acts and post-2017 amendments.
5. CBIC Rules, notifications, circulars, orders and corrigenda.
6. DTAA/TIEA/MoU texts, protocols and implementing notifications.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
9. 278 archived-but-unindexed documents.
10. Full LFS hash audit: 2,488 tracked objects, only 80 hash-checked in the last recorded audit.

Neither subject/year catalogue reconciliation nor the full LFS hash audit is complete. No coverage family is declared complete.

## 5. Repository snapshot and writes

- Main at start: `b7ace4f11a5c048313f107fa5eb0c0686762ff83`
- Root tree at start: `4cf44f1d59199f9bdbc8005b0fe3febbef499265`
- Queue blob before: `c01b2da358c970dec298c5c2ef8ff5ac803a3a6a`
- Queue checkpoint commit: `390ec7a44f8ed2c38c1a5b4d0091430478e3ecc7`
- Manifest blob, unchanged: `f7a493014f53d29d71a621aa2c6d8b4d636c215e`
- Source registry blob before: `8529486ca177d986b31202c3d6194dc6136f44ec`
- Source registry checkpoint commit: `6ea72b425f512d73d1bda69e5a98b23b327087a2`
- Coverage blob before: `1f1e2db0b3ae731a1ecf7d23ae643f09c9c17739`
- Backfill plan blob before: `e269f863379fe376c53783831698e267f0ebe215`
- Latest report blob before: `575131236a767e2e79e75632f7116c3aba63aba4`

The queue was updated only with the latest discovery checkpoint and integrity counts; no candidate was added or removed. The manifest was intentionally left byte-for-byte unchanged. No PDF or LFS object was uploaded.
