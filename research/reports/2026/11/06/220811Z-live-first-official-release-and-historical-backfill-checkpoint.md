# Live-first official release and historical backfill checkpoint

**Checked:** 6 November 2026, 03:38:11 IST (5 November 2026, 22:08:11 UTC)

## Executive result

- New primary-verified statutory instruments since the previous complete runner discovery (Actions #741, 5 November 2026, 21:36:45 UTC): **0**.
- New substantive tax judgment bodies: **0**.
- New current-release queue candidates: **0**.
- Historical backfill queue candidates added: **1**.
- New verified PDF binaries: **0**.
- Actual new LFS payload bytes: **0**.
- Manifest document records changed: **0**.

This run did not treat an official listing or a browser-extracted PDF text view as a binary archive. No new media was downloaded.

## Live GitHub state at run start

- Main SHA: `835b38fa5d8622e8d9569d294d44edeaa9b88cba`.
- Recursive tree SHA: `2f06f0d3e4f335928b727f7c4407d1a8480f0cab`.
- Tree entries: 4,151; `truncated=false`.
- Initial blob SHAs:
  - Queue: `e25cb5eecedc3f7dee55499828d426e7559ca079`.
  - Manifest: `b2c611bb282664a296b93a07f7723a1a6fda24f4`.
  - Source registry: `ff9aed461d25d1c26af5fa8f19c0fef721f0533f`.
  - LATEST: `4fb28eadc0df119441927f2a58b5563570ef77a1`.
  - COVERAGE: `d5f42f612c89ea1ab7f0053fbbbf224875f87485`.
  - Backfill plan: `0cda17407a8c2babe163d026831b4a93fb241b65`.
  - Workflow: `b091ad7107c6fbce5d71663392c9f0debdd66e4f`.

### Queue

After the queue update:

- 414 records / 414 unique IDs; zero duplicates.
- 267 candidates with PDF URLs; 147 metadata-only.
- UTF-8 size: 1,591,161 bytes.
- Unicode code points: 1,589,681.
- Queue blob SHA: `45971cd1e6fbe824fa44cefc6fd9ae21fc48cee1`.

### Manifest

The live manifest was not modified:

- 2,705 records.
- 2,704 downloaded records.
- 1 pending record.
- Declared bytes: 1,815,294,397 (downloaded 1,814,472,529; pending 821,868).
- Pending identity: Titanium Dioxide Gazette 277401.
- Manifest blob SHA: `b2c611bb282664a296b93a07f7723a1a6fda24f4`.

## New official-release discovery

### Income Tax Department

The latest dated e-Filing news item identified remains 3 November 2026. Notification 139/2026 is already archived. The Form 3 FADS 2026 page remains HTML guidance; the prior discovery did not resolve a direct attachment PDF. Official source: https://www.incometax.gov.in/iec/foportal/latest-news.

### CBIC

No newer official notification/circular was identified. The latest visible official batch remains the 28 October 2026 rate-notification batch already represented by four candidates (09/2026-Central Tax (Rate), 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-Union Territory Tax (Rate)). Direct binary PDFs and operative dates remain unverified. Official index: https://taxinformation.cbic.gov.in/.

### GST Council

The latest identified press release remains the 57th meeting recommendations dated 8 October 2026. Recommendations are nonbinding until implemented through operative instruments. Official source: https://gstcouncil.gov.in/press-release.

### Supreme Court

The latest identified in-scope order listings include tax/customs/GST matters dated or uploaded 5 November. The matching case candidates are already in the queue, including the Income Tax and customs/central-excise/GST matters. The official viewer pages remain HTML shells rather than direct PDF binaries. No new substantive judgment body was verified. Official source: https://www.sci.gov.in/latest-orders/.

### ITAT, GSTAT and CESTAT

- ITAT cause/pronouncement lists are procedural schedules, not individual judgments.
- No new substantive GSTAT judgment body was verified; the E-Journal back-catalogue remains a high-value historical gap.
- CESTAT order search remains CAPTCHA-gated. No bypass was attempted.

### DGTR

The 5 November DGTR procedural notices already in the queue were reconciled. No new current-release candidate was found in the official runner discovery. One older PTY notice, published 23 October, was found missing from the historical queue and is recorded below.

## Historical backfill progress

### 1. DGTR PTY rescheduling notice

Added queue candidate:

`dgtr-pty-rescheduled-oral-hearing-2026-10-23-6-57-2025`

- Official case page: https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-polyester-textured-yarn-pty
- Official PDF: https://dgtr.gov.in/sites/default/files/2026-10/Reschedule%20OH%20Notice%2023.10.2026.pdf
- File number: F. No. 6/57/2025-DGTR.
- Publication date: 23 October 2026.
- The official one-page PDF text identifies the Government of India / Department of Commerce / DGTR header, file number and date. It states that the hearing scheduled for 23 October was postponed to 5 November 2026 at 15:00 IST.
- Classification: procedural trade-remedy notice; it does not impose or amend a duty. The hearing has passed.
- Rights status: DGTR website policy section 1 requires prior written permission before reproduction; direct linking is permitted. Permission remains pending.
- Media status: **not archived**. The raw PDF bytes were not retrieved; no `%PDF-` signature, byte count, SHA-256 or LFS pointer is claimed.

### 2. Income-tax Act, 1961 alternate official text URL

Enriched the existing candidate `indiacode-income-tax-act-1961-official-text-version-status-pending` with:

https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile

The official India Code upload page exposes parsed text headed **THE INCOME-TAX ACT, 1961 — ACT NO. 43 OF 1961**, dated 13 September 1961; section 1 states commencement on 1 April 1962. The extracted text includes later inserted/omitted provisions and amendment footnotes, and a Department verification caveat. It is a consolidated/annotated text, **not** the original as-enacted Gazette text. The original-as-enacted candidate remains separate. No raw binary integrity or reproduction permission was verified.

## Actions and actual LFS media

Latest inspected collector run:

[Actions #741](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42113980094)

- Event: `workflow_dispatch`.
- Conclusion: success.
- Started: 5 November 2026, 21:35:12 UTC.
- Completed: 5 November 2026, 21:37:26 UTC.
- Download attempts: 0.
- Download failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 324.
- Source cooldown skips: 8 (eGazette and legacy Income Tax host).
- Per-item retry cooldown skips: 1.
- Existing priority LFS payloads re-fetched and verified: 31.
- Priority media/identity failures: 0.
- Pending priority identity: Gazette 277401.

The 31-object verification checked actual payload byte count, SHA-256, PDF parsing and first-page identity. It is re-verification, not new ingestion.

### Protected notifications

Live manifest records and 131-byte Git LFS pointers match:

| Document | Actual PDF bytes | SHA-256 |
|---|---:|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |
| CBDT Notification 139/2026 | 320,031 | `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a` |

Actions #741 explicitly reverified the first two among its 31 objects. Notification 139/2026's actual upload was previously verified in [Actions #719](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42011933836). None was requeued.

## Runner reachability and blockers

Actions #741's official portal sweep checked 40 pages:

- Income Tax e-Filing latest-news, downloads, forms and FADS pages responded.
- CBIC-GST sitemap/home, Courier advisory/news pages responded.
- GST Council press-release/updates/home pages responded.
- DGTR and SETU pages responded.
- One strict-TLS failure: `taxinformation.cbic.gov.in/explore-hsns-cess`.
- Legacy Income Tax headless API skipped under cooldown until 6 November 2026, 01:38:15 UTC.
- eGazette skipped under cooldown until 6 November 2026, 07:05:12 UTC.
- GSTAT was not retested in #741; four earlier strict-TLS issuer-chain failures remain the last recorded GSTAT observation.
- CESTAT remains CAPTCHA-gated.

No TLS verification was disabled; no CAPTCHA or cooldown was bypassed. Web-accessible pages are not evidence of GitHub Actions runner reachability.

## Repository and scheduling state

- Queue commit: `99d2ad213e37f347464637aef55f13662c5ea23b`.
- LATEST commit: `408c7e230f2bb34ebf19377d57e5a0770dbc4e87`.
- COVERAGE commit: `5c82029340672964d231079a83193ecf14c7fb58`.
- Backfill-plan commit: `5e393da952e04b011bd7149ebabf1d449280d26e`.
- The workflow file remains unchanged; its cron is `21 * * * *` UTC.
- The latest scheduled run in the current 30-run listing is #738 at 18:48:32 UTC on 5 November. #741 is a manual dispatch. The repository workflow's enabled-state API flag is not directly verified.
- The separate hourly automation remains enabled with no end date.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendments/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars, instructions and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
9. GSTAT E-Journal access and individual judgment indexing.
10. Full LFS payload/hash/path-to-manifest reconciliation and legacy raw-Git PDF review.

No subject/year catalogue is declared complete.
