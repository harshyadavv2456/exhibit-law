# Live-first discovery and identity-correction audit — 6 November 2026, 18:12 UTC / 23:42 IST

## Executive result

- No new unrepresented official Indian tax-law publication or substantive tax judgment was confirmed in the interval after the last completed runner discovery check (17:39:17 UTC) and this audit (18:12:12 UTC).
- GitHub Actions **#789** completed with conclusion `success`, but produced **0 download attempts, 0 failures, 0 new verified PDFs and 0 new LFS payload bytes**.
- The run reverified 31 existing priority LFS objects representing **35,470,260 existing payload bytes**, with zero priority-object failures. These are existing bytes, not new uploads.
- Two queue metadata corrections were committed: the first-page identity groups for Notification 141/2026 were corrected to match the actual first page, and the existing HSNS CE-01 form candidate was enriched with its printed first-page identity. Neither item was archived.

## 1. Official release discovery

### Income Tax Department

The official [Income Tax Department Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) currently lists:
- 06-Nov-2026: Notification No. 141/2026 dated 04-Nov-2026.
- 03-Nov-2026: Notification No. 139/2026 dated 30-Oct-2026.
- 27-Oct-2026: proposed Income-tax (Seventh Amendment) Rules, 2026.

These are already represented in the live queue or manifest; no new queue ID was required in this interval.

The official [two-page Notification 141/2026 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf) identifies S.O. 6016(E), dated 04-Nov-2026, under the Income-tax Act, 2025. It provides no-TDS treatment for qualifying dividends between IFSC units primarily engaged in aircraft leasing, subject to Form No. 1(N) and payer reporting. Clause 3 deems it effective from 01-Apr-2026. The first page contains `S.O. 6016(E)` and `Income-tax Act, 2025`; the printed Notification No. 141/2026 and Form No. 1(N) appear on page 2.

The official [Income Tax portal Copyright Policy](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies) permits free reproduction of portal material when reproduced accurately, in its true context, and with prominent source acknowledgement; third-party intellectual property is excluded. The queue records this conditional permission basis. Attribution and exact context must be preserved.

### DGTR

The official [DGTR page](https://dgtr.gov.in/en) shows current 6-Nov-2026 material including the Ceramic Tablewares PUC/PCN methodology communication and Aluminium Wire oral hearing; 5-Nov PTY/CPVC/PTOP procedural notices; and 4-Nov Soda Ash safeguard final findings. The live queue already contains the relevant current candidates. DGTR reproduction permission remains required; no DGTR PDF was copied.

### Supreme Court

The official [Latest Orders listing](https://www.sci.gov.in/latest-orders/) was checked. The newest visible uploads include 06-Nov-2026 matters, but the #789 collector examined two new homepage listing candidates, added zero new queue records, enriched zero existing records and resolved zero direct PDF URLs. Existing Supreme Court order/judgment candidates remain in the queue; viewer HTML is not PDF media.

The live queue contains **80 Supreme Court order/judgment candidates**: 74 orders pending classification, one judgment pending classification, four judgments pending PDF identity and one order candidate. This is a metadata inventory, not a verified substantive judgment corpus.

### Other official sources

- [GST Council press releases](https://gstcouncil.gov.in/press-release): latest listed press release remains 08-Oct-2026, concerning 57th-meeting recommendations; recommendations remain nonbinding until implemented through operative instruments.
- [CBIC-GST HSNS page](https://cbic-gst.gov.in/advisories-hsns.html): the existing Form HSNS CE-01 candidate is already queued.
- eGazette: live listing discovery completed with strict TLS; zero new candidates.
- India Code: homepage responded but returned zero parseable links.

## 2. Notification 141/2026 — first-page identity failure corrected

Live queue record: `incometax-notification-no-141-2026-50653d77`.

The previous runner attempt at **2026-11-06T08:46:31Z** failed because the first-page matcher required `141/2026` on page 1. The official PDF prints the notification number on page 2. This was an over-strict identity rule, not evidence that the official PDF was the wrong instrument.

The queue now requires these first-page identity groups:
1. `S.O. 6016(E)`
2. `Income-tax Act, 2025`

The full-document identity terms retain:
- `Notification No. 141/2026`
- `S.O. 6016(E)`
- `Income-tax Act, 2025`
- `Form No. 1(N)`

The existing per-item cooldown is preserved until **2026-11-07T08:46:29Z**. After expiry, the authoritative runner must retrieve the official PDF with strict TLS, validate the raw `%PDF-` signature, parse and match both first-page groups, confirm the notification number and Form No. 1(N) in the full document, record the final URL, actual byte count and SHA-256, and verify the committed Git LFS pointer OID/size. The item is **not in the manifest and is not archived**.

## 3. Historical form metadata — HSNS CE-01

Live queue record: `cbic-certificate-chartered-engineer-hsns-f05b6864`.

This candidate was already in the queue; no new candidate was added. Its title and first-page identity groups now reflect:
- `FORM HSNS CE-01`
- `See rule 10`
- `Certificate of Chartered Engineer`

The official CBIC [HSNS archives page](https://cbic-gst.gov.in/advisories-hsns.html) identifies the material as legacy archive information. The official [CBIC terms](https://cbic-gst.gov.in/terms.html) permit direct linking but do not grant a general reproduction licence. The candidate remains `terms_review_pending` with `permission_granted=false`; no PDF download or archival is allowed without written permission or a separately documented lawful basis.

## 4. Actions #789 — actual results

[GitHub Actions #789](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42262884897)

- Event: `workflow_dispatch`
- Job ID: `128047135003`
- Started: 2026-11-06T17:34:31Z
- Completed: 2026-11-06T17:39:57Z
- Conclusion: `success`

| Metric | Result |
|---|---:|
| Source pages checked | 50 |
| Pages responding | 36 |
| Index failures | 14 |
| GSTAT strict-TLS failures | 4 |
| DGTR individual node timeouts | 10 |
| Portal new candidates | 0 |
| Supreme Court new candidates | 0 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS payload bytes | 0 |
| Permission skips | 371 |
| Per-item cooldown skips | 10 |
| Manual source cooldown skips in portal discovery | 1 |
| Existing priority LFS objects reverified | 31 |
| Existing payload bytes reverified | 35,470,260 |
| Priority LFS failures | 0 |

The portal discovery step checked 50 pages. The Supreme Court collector checked the official Latest Orders page and homepage. The eGazette step used strict TLS and added zero candidates. The final downloader summary reported 477 queued, zero attempted and zero failures.

### Runner host observations

Responding page counts:
- `www.incometax.gov.in`: 10
- `indiacode.gov.in`: 1 (zero parseable links)
- `cbic-gst.gov.in`: 3
- `courier.cbic.gov.in`: 2
- `gstcouncil.gov.in`: 2
- `www.gstcouncil.gov.in`: 1
- `dgtr.gov.in`: 15
- `setu.dgtr.gov.in`: 1
- `www.setu.dgtr.gov.in`: 1

Failures:
- `gstat.gov.in`: four strict-TLS certificate-chain failures (`CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`).
- `dgtr.gov.in`: ten selected individual catalogue-node timeouts; 15 DGTR pages responded.

Other blockers:
- `www.incometaxindia.gov.in`: manual source cooldown until **2026-11-07T01:47:53Z** after 11 earlier HTTP 403 responses; headless API not retried.
- `www.incometax.gov.in`: Notification 141/2026 per-item cooldown until **2026-11-07T08:46:29Z**.
- `egazette.gov.in`: strict-TLS listing succeeded; no new candidate; per-item binary cooldowns respected.
- CESTAT remains CAPTCHA-gated; no bypass attempted.
- `taxinformation.cbic.gov.in` runner access was not confirmed.

TLS verification remained enabled. No access controls were bypassed.

## 5. Live archive state after metadata correction

| Metric | Live value |
|---|---:|
| Queue records | 477 |
| Unique queue IDs | 477 |
| Duplicate IDs | 0 |
| Blank IDs | 0 |
| Queue UTF-8 bytes | 1,814,527 |
| Populated `pdf_url` fields | 312 |
| Candidate-only URLs | 10 |
| Records with neither URL field | 155 |
| HTML `view-pdf` URLs inside populated `pdf_url` fields | 38 |
| Manifest records | 2,706 |
| Manifest downloaded-status records | 2,705 |
| Manifest pending records | 1 |
| Downloaded-record declared bytes | 1,815,154,646 |
| Pending-record declared bytes | 821,868 |
| Total manifest-declared bytes | 1,815,976,514 |

The pending manifest item is Titanium Dioxide Gazette 277401 (821,868 declared bytes), with unresolved first-page identity. Manifest-declared bytes are not a substitute for a full LFS payload/hash/path reconciliation.

Protected records remain downloaded:
- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Notification 139/2026: 320,031 bytes; SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.

Notification 141/2026 remains queue-only. No protected notification was requeued.

## 6. Historical gaps and next priorities

No historical PDF or new historical candidate was added in this run. Continue:
1. Original/as-enacted Income-tax Act, 1961 and full amendment history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, orders, customs and central-excise instruments.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Full LFS payload/hash/path reconciliation.

No subject/year catalogue is complete.

## 7. Repository state and scheduling

Repository changes:
- Queue metadata correction commit: `f23e3943ff7665e30f89eeba5174e2470f8631f9`.
- Source-registry audit commit: `7dd5e4f1665db20305164a202ce7c63533c69d43`.
- Coverage update commit: `904a11782c4e4d93bb31da4ef9962aee9acfbb8c`.
- Backfill-plan update commit: `0b640ebdd73c4b8c09de2e0c4b3b87b9320e121f`.

Blob SHAs after these updates:
- Queue: `5e6b2dbd58376bf1ed68a42f6772670499cf778c`
- Manifest (unchanged): `40ffe2010386fa40113704ce5ac0224c2aca6efb`
- Source registry: `267ffa3d86e1a799d443a3b265369af88911fee1`
- Coverage: `97c0e096818199e7345a8c92cf5025fc77c7052f`
- Backfill plan: `985a0d1547d17ee79c4c6a2f46f7007b20286956`
- LATEST before this checkpoint update: `2ec96d3730c2c79605b85e3e949cea0c08a94fb9`
- Workflow: `af2cc2dcef11e9cbecd332df238a211e47ec56ac`

The workflow YAML retains cron `21 * * * *` UTC. The latest scheduled run observed in the current repository evidence is #783 (success); #789 was a manual dispatch. The workflow enabled-state API flag was not directly available through the connected reader. The separate hourly automation remains enabled with no end date. No schedule or automation was paused or cancelled.

The connected GitHub reader did not expose recursive tree enumeration in this pass; the live main commit and key file blobs were fetched individually. No recursive-tree completeness claim is made.
