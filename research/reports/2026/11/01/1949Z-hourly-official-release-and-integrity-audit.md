# NeuroTrom AI Tax-Law Collector — hourly official-release and integrity audit

**Checked:** 1 November 2026, 19:49:05 UTC (2 November 2026, 01:19:05 IST)  
**Main at start:** `e4aca74c2461f70883d65c1005589ef1c5bd33ff`  
**Tree at start:** `a6c1624`  
**Live blobs at start:** queue `a09c82a09d19a3dd2d2e59350392ef5d6ac2be08`; manifest `0ca1476eda1baa0f6d57a4a9a31560e0c6799dfd`; source registry `ef75b484d7f2d8159a5962375aeb165803395fe1`.

## 1. New-release discovery

- New unrepresented **primary-verified** instruments: **0**.
- New instrument-level queue candidates added: **1**, CBDT Notification No. 138/2026 (secondary-discovery lead only; not primary-verified).
- The associated official Gazette issue CG-DL-E-28102026-277478 is already represented at issue level in the manifest: 393,005 declared bytes, SHA-256 `9d49656929fb871622d797b865620afe98b3ba2506bada2c54bcb6546a0db9c6`. The committed LFS pointer OID and size match the manifest; the actual payload still awaits independent materialization.
- Secondary sources identify Notification No. 138/2026, S.O. 5855(E), dated 28 October 2026, concerning Chapter XIX non-application to payments received by the International Rice Research Institute (IRRI), subject to the UN (Privileges and Immunities) Act, 1947 and MEA S.O. 3230(E) dated 3 October 2017. The reported commencement is publication in the Official Gazette. These details remain secondary-only until the official PDF is parsed.
- An official-domain PDF URL candidate was identified: `https://www.incometaxindia.gov.in/documents/d/guest/notification-no-138-2026-pdf`. It was not fetched; the old domain has returned HTTP 403 and its reproduction-policy text was not retrieved. The candidate is marked `primary_source_verified=false`, `direct_pdf_binary_verified=false`, and `collection_permission=terms_review_pending`. No third-party PDF was used.
- CBIC Circulars 257–266 and Notifications 02–10/2026 remain in the live queue. Their official Tax Information Portal URLs are resolved for several candidates, but primary binary verification remains blocked by the host's strict-TLS issuer error.
- The official Income Tax e-Filing page's 27 October entry describes the Seventh Amendment Rules as “proposed”, but its linked official PDF is final Notification No. 137/2026, G.S.R. 901(E), dated 19 October 2026. The PDF confirms Rule 281A and Form 173A and commencement on Gazette publication. The page label is inconsistent; the final PDF controls. [Official PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf).

## 2. Official-source discovery and cooldowns

The latest persisted portal sweep at 19:42:39 UTC checked 36 pages:
- New direct candidates: 0.
- Index failures: 1 — CBIC-GST sitemap handshake timeout.
- Income Tax India headless API failures: 11 HTTP 403 responses across 11 search terms.
- Manual cooldown skips recorded in that summary: 0.

The latest manifest collector summary at 19:42:49 UTC records 0 attempts, 0 new files, 0 bytes and 0 download failures; 238 permission skips and 11 item retry-cooldown skips. It reports zero manual cooldown skips while still listing taxinformation.cbic.gov.in in the manual-cooldown host list. That counter/host mismatch is documented rather than silently reconciled.

This checkpoint fixes a pipeline gap: the portal crawler now merges active attempt-derived cooldowns from the manifest and derives a 24-hour cooldown from repeated headless HTTP 403 failures. It will persist both in the queue and skip those hosts on the next run, while continuing discovery on other official sources. Regression tests cover the manifest TLS cooldown, repeated 403 cooldown and single-403 non-cooldown case.

## 3. Actions and actual media

- Scheduled repository workflow [Actions #614](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41339269714): **failure**.
- Manual [Actions #615](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41342472759): **failure**.
- Latest manual [Actions #616](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41342564408): **failure**.

For #616:
- Download attempts: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Download/retrieval failures: **0**.
- Permission skips: **238**.
- Per-item retry-cooldown skips: **11**.
- Priority LFS targets: **26 verified, 1 failed**.

The failure was Gazette 277530. The pointer OID/size, actual PDF signature, byte count and SHA-256 checks passed before the identity check. The old first-page groups required both Gazette ID 277530 and the catalogue subject token “tariff value” on page 1. This conflated issue identity with subject/instrument identity. The verifier is changed so page 1 must identify the Gazette issue; the full PDF text separately checks Notification 89/2026-Customs (N.T.), S.O. 5914(E) and tariff-value content. If the full text does not establish those groups, the issue-level PDF remains verified while constituent-instrument mapping stays pending.

Gazette 277478 is added to the priority LFS materialization audit. Its first-page issue ID is checked separately from full-document text groups for Notification 138/2026, S.O. 5855(E) and IRRI. A failure to map the constituent instrument will not be mislabeled as a failure of the Gazette issue media.

CBDT Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and passed the priority payload audit. Neither was requeued.

Earlier actual upload: Gazette 277559, 1,294,625 bytes, SHA-256 `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572`, uploaded by scheduled Actions #610. No new media was uploaded in #614–#616.

## 4. Live archive and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Queue before this checkpoint | 305 |
| Queue after this checkpoint | 306 |

The manifest document set and counts did not change in the Autopilot commit `e4aca74`; only the manifest summary timestamp changed to 19:42:49 UTC. The queue still had 305 document IDs; only its discovery summary and timestamp changed to 19:42:39 UTC before this checkpoint.

The last complete recursive tree audit found 4,037 entries, 2,712 PDF paths, zero missing manifest PDF paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. The intervening Autopilot commit modified existing files only, so the path counts remain unchanged.

Pointer reconciliation:
- Gazette 277478: 393,005 bytes; pointer OID/size match manifest; actual payload awaits independent materialization.
- Gazette 277530: 734,252 bytes; pointer OID/size match manifest; #616 materialized the payload and passed signature/size/SHA checks, but the prior composite first-page group failed.
- Gazette 277559: 1,294,625 bytes; pointer OID/size match manifest; prior scheduled #610 upload verified.

## 5. Source status

- `egazette.gov.in`: strict-TLS listing discovery works; four rows parsed; individual retries remain under cooldown.
- `www.incometax.gov.in`: latest-news/download pages accessible.
- `cbic-gst.gov.in`: public pages were previously accessible; latest sitemap crawl had one TLS handshake timeout.
- `courier.cbic.gov.in`, `gstcouncil.gov.in`, `dgtr.gov.in`, `setu.dgtr.gov.in`: public listings accessible in prior runner checks.
- `taxinformation.cbic.gov.in`: SSL certificate verification failure, unable to get local issuer; manifest-derived cooldown until 2 November 2026, 01:17:20 UTC. TLS verification remains enabled.
- `www.incometaxindia.gov.in`: 11 headless API HTTP 403 responses at 1 November 19:42:39 UTC; updated crawler derives a 24-hour cooldown until 2 November 19:42:39 UTC.
- CESTAT: CAPTCHA-gated final-order search; no bypass.
- GSTAT: prior 502/timeout.

## 6. Historical coverage

Coverage remains incomplete. Highest-value gaps:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, including pre-2024 years.
4. Post-2017 CGST, IGST, UTGST and Compensation Act amendments and subordinate instruments.
5. DTAA/TIEA treaty texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. 278 archived-but-unindexed records.
9. Full LFS payload hashing and duplicate-content canonicalization.

No subject/year catalogue is declared complete.

## 7. Checkpoint state

- Main at start: `e4aca74c2461f70883d65c1005589ef1c5bd33ff`.
- Manifest blob at start: `0ca1476eda1baa0f6d57a4a9a31560e0c6799dfd`.
- Queue blob at start: `a09c82a09d19a3dd2d2e59350392ef5d6ac2be08`.
- The repository workflow YAML retains cron `21 * * * *` UTC. Latest observed scheduled Actions run is #614; #615 and #616 were manual dispatches.
- The separate NeuroTrom Tax-Law Hourly Updates automation remains enabled hourly without an end date.


## Workflow follow-up — 1 November 2026, 19:54 UTC

The push-triggered ingestion run [#617](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41343999487) failed before discovery/ingestion in the compile-and-test step. Python compilation passed; the new portal cooldown tests exposed a bug: `_parse_utc(None)` passed the string `"None"` to `datetime.fromisoformat`, raising `ValueError`. The corrective patch makes missing, empty and malformed cooldown timestamps return `None`, normalizes naive timestamps to UTC, and adds regression tests. No download attempts, PDFs or LFS bytes were produced by #617 because it stopped before discovery. Validation run [#106](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41343999459) had compiled successfully and was still building its temporary index at this checkpoint; controller tests had not yet concluded.

This is a functional corrective change, not an archive-status change. Notification 138/2026 remains terms/primary-source pending; manifest and PDF media are unchanged.
