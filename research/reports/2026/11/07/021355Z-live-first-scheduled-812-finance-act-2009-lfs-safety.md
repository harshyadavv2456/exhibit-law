# NeuroTrom live-first run report — 7 November 2026, 02:13 UTC

## Executive result

- No new, previously unrepresented official Indian tax-law publication or substantive judgment was confirmed in the 00:07:42–02:04:35 UTC discovery interval.
- Scheduled ingestion workflow #812 completed successfully but performed **zero download attempts**, verified **zero new PDFs** and added **zero new LFS payload bytes**.
- Its priority audit reverified **33 existing LFS objects** representing **36,369,157 existing payload bytes**, with zero failures. This is existing-media verification, not new ingestion.
- One historical metadata-only candidate was added for the enacted Finance (No. 2) Act, 2009 (Act 33 of 2009). The exact original Act binary remains unresolved.
- A destructive LFS-pointer cleanup rule was identified and corrected: an unmanifested pointer is now preserved pending materialization and identity audit.

## 1. New official-release discovery

No new, previously unrepresented instrument was confirmed.

- Income Tax e-Filing: latest dated item observed 06-Nov; Notification 141/2026 remains queued; Notification 139/2026 remains archived.
- CBIC-GST and CBIC Courier: runner pages responded; no new candidate. Existing HSNS Notification 03/2026 and current CBIC instruments remain represented.
- GST Council: 57th meeting recommendations dated 08-Oct remain the latest visible release; recommendations are nonbinding until implemented by operative instruments.
- DGTR: 06-Nov findings/procedural notices remain represented; no new candidate. Ten selected investigation-node requests timed out.
- Supreme Court: 18 listing candidates examined, zero new queue IDs and zero direct PDF URLs resolved. Eight previously discovered tax/customs case candidates are already in the queue; substantive order bodies remain unresolved.
- ITAT: 06-Nov pronouncement lists surfaced for Mumbai, Ahmedabad, Jodhpur and Delhi. These are indexes only; no individual order body or PDF was resolved.
- GSTAT: Latest Updates table/detail/homepage dates conflict for BharatKosh and Reconstitution items; attachments and version identity remain unresolved. Four runner catalogue endpoints failed strict TLS.
- eGazette: strict-TLS recent-upload discovery returned the official listing; no new eligible tax-law PDF was queued.
- GSTN advisories 681–687 remain metadata-only queue records; direct official detail content remains unverified.

Official source links:
- [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news)
- [CBIC-GST](https://cbic-gst.gov.in/)
- [GST Council press releases](https://gstcouncil.gov.in/press-release)
- [DGTR](https://dgtr.gov.in/en)
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/)
- [ITAT Notice Board](https://itat.gov.in/judicial/notice_board)
- [GSTAT Latest Updates](https://www.gstat.gov.in/Whats-new)
- [eGazette Recent Uploads](https://egazette.gov.in/RecentUploads.aspx?Category=1)

## 2. Historical candidate added

**Finance (No. 2) Act, 2009 (Act No. 33 of 2009)**

- Candidate ID: `central-finance-no-2-act-2009-act-33-2009-original-text-pending`
- Official metadata source: [CBDT Circular No. 05/2010, India Code-hosted PDF](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_5_2010_dated_3_6_2010.pdf&type=circular).
- The official explanatory circular states that the Finance (No. 2) Act, 2009 received Presidential assent on 19-Aug-2009 and was enacted as Act No. 33 of 2009.
- The circular is explanatory material, not the enacted Act. The original Gazette/Act binary, Gazette publication date and section-specific commencement remain unresolved.
- `pdf_url` is blank; `primary_source_verified=false`; reproduction terms remain pending; no PDF was downloaded or archived.
- This is distinct from the existing Finance (No. 2) Bill, 2009 Chapter III component and the CBDT explanatory circular.

## 3. Current queue and manifest

| Metric | Live value |
|---|---:|
| Queue records | 486 |
| Unique queue IDs | 486 |
| Duplicate/blank IDs | 0 / 0 |
| Queue UTF-8 bytes | 1,868,224 |
| Populated `pdf_url` fields | 312 |
| Candidate-only PDF URLs | 10 |
| Neither direct nor candidate PDF URL | 164 |
| Manifest records | 2706 |
| Downloaded-status records | 2705 |
| Pending records | 1 |
| Manifest-declared bytes | 1,815,976,514 |
| Downloaded-status declared bytes | 1,815,154,646 |
| Pending declared bytes | 821,868 |
| `media_verification.status=verified` records | 33 |

The one pending manifest record remains Titanium Dioxide Gazette 277401 (821,868 declared bytes), with unresolved first-page identity.

The persisted manifest `last_run_summary` still has timestamp 01:39:50Z. It was not refreshed by #812 because the run produced no media and summary-only changes are stripped from the workflow commit. Current-run metrics are taken from the Actions log, not the stale persisted summary. The manifest blob was unchanged.

## 4. Scheduled Actions #812

[Open Actions #812](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42326881733)

- Event: `schedule`; conclusion: `success`.
- Started: 2026-11-07 01:59:21 UTC; completed: 02:05:44 UTC.
- Source pages checked: 50; pages responding: 36; index failures: 14 (four GSTAT strict-TLS certificate-chain failures; ten DGTR individual-node timeouts).
- Income Tax headless API: checked=true; failures=0, after the prior host cooldown expired at 01:47:53 UTC.
- Download attempts: 0; download failures: 0; new verified PDFs: 0; actual new LFS bytes: 0.
- Permission skips: 378; per-item cooldown skips: 10; source cooldown skips: 0.
- Existing priority LFS objects reverified: 33; existing priority payload bytes reverified: 36,369,157; priority LFS failures: 0.
- Pending constituent-document mappings: 2; pending explicit rechecks: 1.

The 36,369,157 bytes are previously archived payloads. They are not new uploads.

## 5. Pipeline safety correction: preserve unmanifested LFS pointers

The previous `scripts/reconcile_archive_metadata.py` deleted an unmanifested LFS pointer when its declared payload size was at most 1,024 bytes, on the assumption that it could not be a PDF. This is unsafe: an LFS pointer is metadata, not the underlying payload, and a small valid PDF is possible.

During #812, the first reconciliation pass reported the Circular 257 pointer as removed before LFS materialization; a later runner reconciliation observed a `%PDF-` signature and left it for manual identity audit. The exact path is absent from the live main tree and no manifest record exists, so this remains an unresolved runner-workspace/tree discrepancy—not an archive claim.

The reconciler now preserves unmanifested pointers pending LFS materialization and first-page identity audit. The regression test was changed to assert preservation, and the workflow step label now reflects the safe behavior. The new push-triggered Actions test result is pending.

## 6. Source blockers

| Host/source | Current observation |
|---|---|
| Income Tax e-Filing | Responded; Notification 141/2026 queued, no new candidate |
| Legacy Income Tax API | Headless check succeeded after cooldown; zero failures |
| CBIC-GST | Responded; no new candidate |
| CBIC Courier | Responded; no new candidate |
| eGazette | Strict-TLS listing responded; no new eligible tax PDF |
| GSTAT | Four strict-TLS certificate-chain failures |
| DGTR | Ten selected catalogue-node timeouts; general pages responded |
| ITAT | 06-Nov indexes visible; direct page retrieval timed out |
| CESTAT | CAPTCHA-gated; no bypass |
| India Code | Runner homepage responded but zero parseable links; official web catalogue/circular used for metadata only |
| CBIC Tax Information Portal | Circular 47/2026-Customs view-pdf returned HTTP 502 in separate retrieval |

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party mirror was promoted.

## 7. Schedule and historical coverage

- Repository workflow YAML still declares `21 * * * *` UTC. Scheduled run #812 fired and succeeded; the workflow metadata endpoint was not exposed by the connected reader.
- The separate hourly automation is directly verified enabled, hourly and without an end date.
- Historical gaps remain: original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills/memoranda 2009–2013; original GST Acts and amendments; CBIC instruments; treaties/protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and full LFS payload/hash/path reconciliation.
- No subject/year catalogue is complete.

## 8. Live repository state before this report commit

- Main SHA: `40324a4dba2504da10406fecebdca16d8af83653`
- Queue blob: `fc7d8b1640825bcd24033ec995aa13a099333c7a`
- Manifest blob: `ce1370dec53984988f69032d6662afc2b2b93254` (unchanged)
- Source registry blob: `b98d3052759f2f052d57a0efdd988d95229c5d1d`
- Latest blob: `8a74373de0a80904b7983f1fd12a3ae7d6b19439`
- Coverage blob: `56b54e3a257bae1f503a746d7b6cb1c93acc446b`
- Backfill plan blob: `cdcf28e59ef735c6386ff8a538ef4679fdcf245b`
- Workflow blob: `0b2bd8aa3e9bbd31e5501d12abb225698820f39e`

No new PDF or LFS payload is claimed by this report.
