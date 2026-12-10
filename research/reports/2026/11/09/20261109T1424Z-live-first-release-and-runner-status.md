# Live-first release and runner-status checkpoint — 9 November 2026, 14:24:05 UTC (19:54:05 IST)

## Scope and result

This checkpoint covers the interval after the last successful source sweep at **2026-11-09 11:50:44 UTC**. It is a read-only research and live-state audit; no queue or manifest item was added, no PDF was downloaded, and no LFS object was uploaded.

- **New unrepresented official tax-law releases identified:** 0.
- **New substantive tax judgment/order bodies identified:** 0.
- **New dated guidance candidates identified:** 0.
- **New queue IDs:** 0. The two DGTR publications dated 9 November and the FADS 2026 filing guides were already present in the live queue.
- **New verified PDFs:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / collector failures:** 0 / 0. The Actions job never reached a runner, so this is not a successful zero-failure ingestion run.

## New-release discovery

### Direct-tax / Income Tax Department

The official e-Filing portal's latest-update surface was reachable in web research. Its latest dated tax instruments remained Notification No. 141/2026 (notification date 4 November; portal update 6 November) and Notification No. 139/2026 (30 October; portal update 3 November); both already have manifest records. FADS 2026 Form 1 FAQ/user-guide material and the Form 3 user manual are already represented in the queue. The portal also showed an integrated-payment-module announcement, but it had no verified publication date and no official PDF was located; it was not treated as a new legal instrument or added as a queue item.

Source: https://www.incometax.gov.in/iec/foportal/

### CBIC / GST

The CBIC-GST public site was reachable. No later dated notification/circular/order than the already represented 28 October 2026 Notification No. 10/2026-Central Tax (Rate) surfaced in the targeted sweep. The CBIC Tax Information Portal direct open timed out; its search surface did not establish a newer publication. No new candidate was added.

Sources: https://cbic-gst.gov.in/ and https://taxinformation.cbic.gov.in/

### GST Council

The latest relevant Council material surfaced remained the 57th GST Council meeting material dated 8 October 2026 and its explanatory FAQ. These are recommendation/explanatory materials and remain **nonbinding until implemented by the competent government through the appropriate legal instrument**. They are already represented.

Source: https://www.gstcouncil.gov.in/

### DGTR / customs-related trade-remedy material

The official DGTR listing and direct official PDF URLs were reachable. Two 9 November publications were confirmed in the live queue already:

1. **Aluminium extrusion profiles** — initiation notification, F. No. 6/67/2026-DGTR, investigation AD/OI/079/2026, dated 9 November 2026. This is an initiation/procedural instrument, not a final anti-dumping duty imposition. Queue ID: `dgtr-eng-initiation-notification-aluminium-extrusion-09-11-2026-fa46a121`. Official PDF: https://dgtr.gov.in/sites/default/files/2026-11/Eng%20Initiation%20Notification%20Aluminium%20Extrusion%2009.11.2026.pdf
2. **Clavulanic Acid** — second procedural extension notification, dated 9 November 2026. Queue ID: `dgtr-notification-2nd-extension-clavulanic-acid-tracked-1-4145ad5d`. Official PDF: https://dgtr.gov.in/sites/default/files/2026-11/Notification_2nd_Extension_Clavulanic_acid_tracked%20%281%29.pdf

The collector's source-permission guard marks DGTR reproduction as requiring prior written permission. Both items therefore remain queued and permission-gated; direct-link discovery is not an archive. No PDF media was copied.

Source: https://dgtr.gov.in/en

### Courts and tribunals

- **Supreme Court:** the official latest-decision/order page still showed uploads dated 6 November 2026. No new tax decision/order body after the previous sweep surfaced. *Arjun Flour Mills* (4 November) remains an existing queue candidate; its official viewer loaded a page shell but did not expose the judgment PDF body in this check. No new case was queued.
- **ITAT:** the latest surfaced entries were 6 November lists/pronouncement-list material, not a verified substantive order body. The direct What's New page timed out. No new order was queued.
- **High Courts:** targeted official searches did not surface a new dated tax judgment/order body in this interval. Existing 5–6 November tax candidates remain in the queue; no new case identifier was verified.

Sources: https://www.sci.gov.in/ and https://itat.gov.in/page/whatsnew

## Historical backfill progress and blockers

No new historical queue ID or verified historical PDF URL was added in this run. One high-value source was rechecked:

- India Code's official PDF for **Income-tax Act, 1961 (Act 43 of 1961)** is available at https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf. Its first page identifies Act No. 43 of 1961 and 13 September 1961; section 1 states commencement on 1 April 1962. The document body contains later inserted/substituted provisions and amendment footnotes, so it is a **consolidated historical text, not the original as-enacted Gazette version**. The existing candidate `indiacode-income-tax-act-1961-official-text-version-status-pending` remains correctly classified as version-cutoff-unverified and terms-review-pending. The separate original-Gazette candidate `indiacode-income-tax-act-1961-original-as-enacted-gazette-text-pending` remains unresolved. No archive claim is made.
- Finance Acts/Bills/memoranda for 2009–2014 remain incomplete. Existing Budget-archive Bill components are not substitutes for the complete enacted Finance Acts.
- Income-tax Rules 1962/2026 and amendments/corrigenda, the GST Act/Rules and CBIC instrument catalogue, treaty/protocol history, and a substantive searchable SC/HC/ITAT/CESTAT/GSTAT corpus remain incomplete.

Catalogue-by-subject-and-year reconciliation is not complete. No coverage-completion claim is made.

## Live repository state at check start

- Repository: `harshyadavv2456/NeuroTrom-legal`, private, default branch `main`.
- Main commit: `f8e10343b97a4c7bd5a039404fea6c349636f643`.
- Live tree: 4,278 entries; not truncated.
- Queue blob: `56046b92babd205a3edf7ad6b227653e517ac40e`.
  - 888 records / 888 unique IDs / 0 duplicate IDs.
  - 338 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 records with neither URL.
  - 399 records are marked permission/terms gated; 143 have recent-release priority.
- Manifest blob: `a8b54f3108ca4eab1187b6e503da8a4642473e20`.
  - 2,708 records; 2,707 downloaded-status; 1 pending identity verification.
  - 2,697 manifest PDF paths.
  - 1,816,515,074 total declared bytes; 1,811,249,274 declared PDF-path bytes.
  - The latest manifest summary was timestamped 13:48:11 UTC and recorded 0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived, and 0 failures. It is a metadata refresh, not evidence that the collector ran in this checkpoint. The same stored summary records 15 item-retry cooldown skips for `egazette.gov.in` and `www.naa.gov.in`; the manifest also carries an active source cooldown for `www.incometaxindia.gov.in` until 2026-11-09 17:51:15 UTC after 11 prior HTTP 403 responses. These are stored prior-run cooldown records, not attempts in this checkpoint; no retry was made.
- Git tree/LFS crosswalk:
  - 2,718 PDF paths: 2,451 LFS pointer-text files (321,223 bytes of pointer text) and 267 ordinary-Git PDF files (258,143,183 bytes).
  - 2,430 pointer paths match manifest PDF paths; 21 pointer paths are not in the manifest; no manifest PDF path is missing from the tree.
  - At least one unmanifested official pointer is the Finance Act 2025 Gazette PDF. The full LFS payload audit remains incomplete. Pointer text size is not payload size; manifest and pointer claims do not prove the underlying LFS object was freshly downloaded and rehashed.
- Protected records checked:
  - Notification No. 121/2026 remains manifest status `downloaded`, declared size 421,278 bytes, SHA-256 `068796bd3285...`; its live LFS pointer OID and size match the manifest.
  - DGIT(Systems) Notification No. 3 of 2026 remains manifest status `downloaded`, declared size 929,515 bytes, SHA-256 `309139f3b8b1...`; its live LFS pointer OID and size match the manifest.
  - Neither is in the live queue. Neither was requeued. The LFS payload bytes were not materialized or rehashed in this run, so this is a manifest/pointer cross-check only.

## Actions and transport status

The live workflow file is `.github/workflows/ingest-official-pdfs.yml` (blob `61c0968cde5001f7bba0e2ddeae02926a46642f3`). It still declares `workflow_dispatch` and cron `21 * * * *` UTC. Its steps discover eGazette and official portal releases, Supreme Court tax orders, and historical Gazette candidates before reconciliation, priority-LFS verification and ingestion. The collector retains strict TLS (`CERT_REQUIRED`, hostname checking enabled, certifi trust store plus an additional intermediate-chain file); no TLS verification bypass was found. The script limits a run to 35 new files and 50 item attempts.

- Latest visible run: [#911](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42618455482), workflow-dispatch, failure.
- Job `download-and-commit` ID 129164142422: runner ID 0, 0 steps, failure within seconds.
- Fetching the job log returned HTTP 404 `BlobNotFound`; no runner log blob was created. No collector or source probe executed.
- Previous scheduled run [#910](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42611372683) also failed before useful collector execution (attempt 2).
- No later run was visible in the live Actions list at this checkpoint. The cron declaration is present in YAML, but the workflow enabled-state/billing API was not available through the connected read surface; do not infer that state from the YAML alone.

**Web-side source observations only — not GitHub Actions runner tests:** Income Tax e-Filing, CBIC-GST, GST Council, DGTR, Supreme Court and India Code pages/PDF text were reachable. Direct web opens of `taxinformation.cbic.gov.in`, `egazette.gov.in` and the ITAT What's New page timed out. The known eGazette runner certificate-verification issue remains unresolved because this run had no runner; the strict-TLS intermediate-chain change was not tested by Actions here.

## Exact run delta

| Metric | Result |
|---|---:|
| New official queue IDs | 0 |
| New verified PDF binaries | 0 |
| Actual LFS payload bytes added | 0 |
| Collector attempts | 0 |
| Collector retrieval failures | 0 (collector did not execute) |
| Remaining queue | 888 |
| Manifest records | 2,708 |
| Manifest-declared total bytes | 1,816,515,074 |
| Manifest-declared PDF bytes | 1,811,249,274 |

The scheduled research task was not modified or disabled. The repository's historical coverage remains incomplete.
