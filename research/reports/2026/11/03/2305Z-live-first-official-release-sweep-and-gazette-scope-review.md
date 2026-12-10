# NeuroTrom AI Tax-Law Collector — live-first official-source sweep

**Checked:** 2026-11-02T23:05:49Z (2026-11-03 04:35:49 IST)  
**Previous successful official-release checkpoint:** 2026-11-02T22:03:24Z  
**Main at start:** `d3b77b6331647d37f4cb092bb55f53e6dbd56dba`  
**Root tree at start:** `d71a8e8d159ee261665ba7a3c1f9e9821caa72bc`

## Executive delta

- New primary-verified Indian tax-law instruments: **0**.
- New official listing candidate added: **1**, Gazette 277588, retained as an **unclassified scope-review candidate**, not a verified tax-law instrument.
- Existing candidate enriched: **1**, Gazette 277574, with its exact official eGazette PDF link target discovered; direct retrieval timed out.
- New verified PDF binaries: **0**.
- Actual new LFS bytes uploaded: **0**.
- Existing priority LFS payloads verified by Actions #647: **30 PDFs / 34,807,855 bytes**, zero media/first-page failures. These are existing bytes, not uploads.
- Queue: 323 before, 324 after; 324 unique IDs; zero duplicates.
- Manifest unchanged: 2703 records and 1,814,315,486 declared bytes.

## 1. New official Gazette listing — 277588

The official eGazette recent extraordinary listing shows Gazette ID `CG-DL-E-02112026-277588`, published 2 November 2026, by the Ministry of Commerce and Industry. Its visible subject fragment is “Publication of the Notification for Fifth Ame...” and the displayed size is 0.63 MB.

The exact instrument title, number, parent Act/Rules, operative text, commencement date and tax/customs relevance could not be established from the listing. It was added as `official-gazette-candidate-pending-scope-review`, category `unclassified`, with no PDF URL and no media claim. It must not be classified as tax law based on the index fragment.

The 2-November Finance Ministry government-securities auction listing was excluded as outside tax-law scope.

## 2. Existing Gazette 277574 — official PDF link target resolved, media still pending

Gazette 277574 (Ministry of Finance; publication date 1 November 2026) was already in the queue. A secondary Gazette index page exposed an explicit **“Official source”** link that resolves to:

`https://egazette.gov.in/WriteReadData/2026/277574.pdf`

The direct fetch of that official eGazette URL timed out. The secondary page reports Notification No. 90/2026-Customs (N.T.), G.S.R. 965(E), and the Sea Cargo Manifest and Transshipment (Fourth Amendment) Regulations, 2026, but those details remain secondary-only and were not adopted as verified legal metadata.

The existing candidate's `pdf_url` now points to the exact official link target so the collector can retry after the eGazette cooldown. It remains identity-pending: no final URL, PDF signature, first page, byte count or SHA-256 was verified. No LFS object was created.

The secondary page was used only to discover the official link target. No third-party PDF or text was used as archive media.

## 3. CBIC Circular 47/2026-Customs

Circular 47/2026-Customs remains a secondary-source lead already in the queue. No primary CBIC listing or official PDF URL was found. The official Tax Information Portal's latest visible dated item remains 28 October 2026 (Notification 10/2026-Central Tax (Rate)); its root retrieval timed out. The 1-November Notification 90/2026-Customs (N.T.) is represented by the existing Gazette 277574 candidate but is not yet primary-text verified.

Do not use TaxGuru or GazetteTracker text/PDFs as official archive media.

## 4. Other official-source checks

- **CBIC-GST:** No new dated tax instrument verified.
- **GST Council:** Latest visible official press-release material remains 57th-meeting recommendations dated 8 October 2026; recommendations are nonbinding until implemented through operative instruments.
- **Income Tax e-Filing:** No new independently dated CBDT/e-Filing publication verified. The runner's legacy Income Tax headless API remains under its 24-hour HTTP 403 cooldown through 3 November 2026, 20:15:24 UTC.
- **DGTR:** The 2-November PUC/PCN Notification (5) communication is already queued. Official text identifies File No. 6/66/2026-DGTR and SETU Case AD/OI/067/2026. The official website policy requires prior permission for reproduction; no binary was archived.
- **Delhi High Court:** The 3-November main and supplementary pronouncement schedules were inspected. No tax matter was identified. They are lists, not judgment bodies.
- **Supreme Court:** 3-November cause-list/index material was visible; no new substantive tax judgment/order body or PDF was verified.
- **ITAT:** No new substantive tax judgment verified; administrative/cause-list material was not treated as judgment text.
- **CESTAT:** Case-law retrieval remains CAPTCHA-gated; no bypass attempted.
- **GSTAT:** No new primary record verified; the latest runner discovery had four strict-TLS issuer/handshake failures.
- **India Code:** No new tax Act/amendment candidate identified. The consolidated Income-tax Act 1961 candidate remains terms-review pending and distinct from the original as-enacted Act.
- **MEA treaties:** No newly dated tax treaty/protocol verified; the existing HTTP 403 cooldown was active through 2 November 2026, 23:30:05 UTC.

## 5. Actions #647 — successful execution, zero ingestion

[Actions run #647](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41538520470)

- Event: `workflow_dispatch` (manual), not `schedule`.
- Conclusion: success.
- Download attempts: 0; failures: 0.
- New verified PDFs: 0; actual LFS bytes uploaded: 0.
- Permission skips: 253.
- Source cooldown skips: 0; manual source cooldown skips: 0.
- Per-item eGazette retry-cooldown skips: 9.
- Priority LFS verification step: success.
- Existing priority PDFs verified: 30; existing payload bytes checked: 34,807,855.
- Priority media/first-page failures: 0.
- Constituent-document mappings still pending: 2.

POST-RUN summary:

`print(f"POST-RUN: pending={pending}; attempted={attempted}; verified_new_files={added}; failures={failures}; permission_skips={permission_skips}; verified_title_fixes={int(summary.get('verified_title_metadata_fixes', 0) or 0)}; verified_document_type_fixes={document_type_fixes}; source_cooldown_skips={cooldown_skips}; source_cooldown_hosts={','.join(cooldown_hosts) or 'none'}; manual_source_cooldown_skips={manual_cooldown_skips}; manual_source_cooldown_hosts={','.join(manual_cooldown_hosts) or 'none'}; item_retry_cooldown_skips={item_retry_skips}; item_retry_cooldown_hosts={','.join(item_retry_hosts) or 'none'}; priority_lfs={priority_lfs}; ingest_outcome={ingest_outcome}")`

This was a successful workflow execution, but **not a successful media-ingestion run** because no eligible download was attempted.

The 30 existing payloads included CBDT Notification 121/2026 (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3 of 2026 (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Both passed existing-payload verification and were not requeued.

## 6. Runner-side source health from Actions #647

The official portal discovery job checked 40 pages and found zero new candidates. It recorded seven index failures:
- GSTAT: four strict-TLS issuer/handshake failures; TLS verification remained enabled.
- DGTR: three request timeouts.
- Income Tax legacy headless API: skipped under its 24-hour HTTP 403 cooldown.
- eGazette: nine individual retry-cooldown skips.
- CESTAT: CAPTCHA remains a restriction; no bypass.

Runner pages successfully fetched in #647 included Income Tax e-Filing, India Code homepage, CBIC-GST, courier CBIC advisories, GST Council, DGTR (partial) and SETU. These are prior runner observations; no fresh runner-side network probes were executed by this orchestration pass.

## 7. Live archive and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2703 |
| Downloaded records | 2702 |
| Pending records | 1 |
| PDF records | 2692 |
| Downloaded PDFs | 2691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total manifest-declared bytes | 1,814,315,486 |
| Queue candidates | 324 |
| Unique queue IDs | 324 |
| Duplicate IDs | 0 |

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), pending identity verification. Its manifest path/size/hash claim is not treated as verified archive media.

Full recursive tree at run start: 4065 entries, 2712 PDF paths, not truncated. This is a path inventory, not a fresh hash of every LFS object.

## 8. Historical coverage

No historical candidate or PDF was added in this pass.

Outstanding:
- 278 archived-but-unindexed documents.
- 2,488 tracked LFS objects.
- 80 objects hash-checked in the last recorded full audit.
- Full LFS hash audit incomplete.
- Subject/year catalogue reconciliation incomplete.

Highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; Finance Acts/Bills/memoranda by year; CGST/IGST/UTGST/Compensation Acts and CBIC instruments; DTAA/TIEA/MoU texts and protocols; annual forms/schemas; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders.

No subject/year family is declared complete.

## 9. Scheduling and safety

The separate **NeuroTrom Tax-Law Hourly Updates** automation was directly inspected and is enabled, hourly, with no end date.

The repository workflow YAML declares `21 * * * *` UTC. The latest schedule-triggered Actions run visible in the latest run list is #645; #646 and #647 were manual dispatches. No later schedule event was visible in the latest 30 run records at this check. The repository workflow's independent enabled-state API flag was not directly verified; absence of a later schedule event is not proof that it is disabled.

No TLS verification was disabled, no CAPTCHA was bypassed, no reproduction-permission hold was bypassed, no third-party media was archived, and no LFS media was uploaded through the Contents API.

## 10. Live source links

- Official eGazette: https://egazette.gov.in/
- Official Gazette 277574 PDF link target (fetch timed out): https://egazette.gov.in/WriteReadData/2026/277574.pdf
- Secondary link-discovery page only: https://www.gazettetracker.com/g/CG-DL-E-01112026-277574
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- CBIC-GST: https://cbic-gst.gov.in/
- GST Council press releases: https://gstcouncil.gov.in/press-release
- DGTR: https://dgtr.gov.in/en
- DGTR website policy: https://dgtr.gov.in/en/website-policy
- Income Tax e-Filing: https://www.incometax.gov.in/iec/foportal/
- India Code: https://www.indiacode.nic.in/
- Delhi High Court: https://delhihighcourt.nic.in/
- Supreme Court latest orders: https://www.sci.gov.in/latest-orders/

## Repository state at start

- Queue blob: `e12603b3032642f7ceb79d53ef17fc45bd45688d`
- Manifest blob (unchanged): `7d5b0921b19985ee897ae70ef25bf60a8aa64a92`
- Source registry blob: `b6a90202c7db37472fe2af05d745abea03880a20`
- Latest blob: `5110681e9ddd72a9de8ffecb633ac6732c97f4a2`
- Coverage blob: `0bbb7602349788b3d2c0a8a4ce094eabdb3fbcfd`
- Backfill plan blob (unchanged): `76b4e0abb6c95fede9bfab2d01e9cafabae2e7a7`
- Workflow blob: `c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a`

The resulting repository commit contains the queue scope-review/link-resolution updates, source-registry checkpoint, latest summary, coverage snapshot and this report. The manifest and backfill plan were not modified.
