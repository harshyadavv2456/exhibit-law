# Live-first official tax-law sweep and archive-state audit

**Checked:** 2026-11-13 22:35:23 UTC  
**Window:** 2026-11-13 22:08:04–22:35:23 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main SHA at start:** `580de52738ce0186ccd2aecbd9a8745510023088`  
**Recursive tree:** `580de52738ce0186ccd2aecbd9a8745510023088` (4,370 entries; not truncated)

## 1. New-release discovery — first priority

**New in-scope official publications verified in this window: 0.**  
**New substantive tax judgment/order bodies verified: 0.**  
**New dated official guidance versions verified: 0.**  
**New queue IDs added: 0.**

- The official [eGazette index](https://egazette.gov.in/) continues to show three Ministry of Finance extraordinary entries dated 13-Nov-2026: `CG-DL-E-13112026-277899` (“ADD Met coke amending Notification”), `277893` (“Amendment in the notification No 4 2018 Customs dated the 18th January 2018”), and `277892` (“Tariff Value Notification”). All three are already in the live queue as metadata-only candidates. Their `pdf_url` fields are blank; instrument identity, direct PDF binary, first-page identity and media/archive flags remain false. No PDF URL was inferred from a Gazette ID.
- Adjacent eGazette rows `277890` and `277891` also appear on the 13-Nov index. Their titles alone do not establish a tax-law nexus, and no official PDF identity was retrieved; they were not added or classified.
- The official [Income Tax Department Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) responded. Its latest dated statutory entries remain Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov); no later dated release surfaced.
- The official [CBIC-GST homepage and sitemap](https://cbic-gst.gov.in/) responded. The visible HSNS series includes Notifications 01/2026, 02/2026 and 03/2026, Advisory 09/2026 and the HSNS Act 35 of 2025. Notifications 01/02/03 are already manifest-downloaded; Notification 03 has `media_verification.status=verified`. Advisory 09/2026 is already queued as terms-review-pending. No duplicate was added.
- The official [GST Council What's New catalogue](https://gstcouncil.gov.in/what-s-new) still lists the 57th Meeting press release and related FAQs dated 08-Oct-2026 as its latest substantive meeting materials. Council recommendations remain nonbinding until implemented by operative instruments.
- The official [ITAT notice board](https://itat.gov.in/judicial/notice_board) shows 13-Nov pronouncement/cause lists and administrative notices. These are listings, not signed individual decision bodies; no new substantive order was verified.
- The official [GSTAT orders page](https://www.gstat.gov.in/orders) returned an empty order table. Its [announcements page](https://www.gstat.gov.in/announcements) lists the 24-Sep-2026 E-Journal launch reporting judgments only up to 31-Aug-2026; no new judgment body was verified.
- Three DGTR 13-Nov procedural email-address updates (Acetone, HRC and Phenol investigations) are already represented in the queue and remain permission-gated. They are not duty-imposition instruments.
- No new Supreme Court, High Court or CESTAT substantive tax decision body was verified in this search window. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.

## 2. Ingestion and Actions

- **New verified PDFs:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / collector failures:** 0 / 0. The collector did not execute because no Actions runner reached visible steps.
- **Latest Actions run:** [#941](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43484054669), `workflow_dispatch`, attempts 1–3, completed with failure before visible steps. The latest job had runner ID 0 and zero visible steps; log retrieval returned HTTP 404 `BlobNotFound`. No source probe or downloader attempt occurred. Exact platform startup cause is not exposed.
- **Latest scheduled Actions run:** [#940](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43476652557), failed about four seconds after creation. No later scheduled run was visible for the expected 18:21, 19:21, 20:21, 21:21 or 22:21 UTC slots.
- The live workflow YAML still declares discovery-first ordering and hourly cron `21 * * * *` UTC. The repository workflow's enabled/disabled state is not exposed by the available authenticated read endpoint; do not infer it from the YAML. The separate hourly automation remains enabled with no end date. No pause or disable action was taken.

## 3. Live queue, manifest and media crosswalk

Starting live blob SHAs:

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `aa58b37358a42f9b4c3234c59b9bf0a9f3315b66` |
| `research/download-manifest.json` | `d6257839648bb2369a4d1ceaee7a24eb9493c968` |
| `research/source-registry.json` | `6dab61b75f0fd206851a8f1f5671c0ce7722e82d` |
| `research/COVERAGE.md` | `40bf190677728b79e958e6f6a341f2622ead3878` |
| `research/backfill-plan.md` | `41f53f62cbc657b310c13d703a5e7bda05a30037` |
| `research/LATEST.md` | `5f25264afac7dadf2d818de4d90b2c4488519fe6` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |

**Queue:** 913 records / 913 unique IDs / 0 duplicates; 360 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 500 records without either direct or candidate PDF URLs. No queue mutation occurred.

**Manifest:** 2,714 records / 2,712 unique IDs / 2 duplicate IDs; 2,713 downloaded-status records and 1 pending identity-verification record; 2,703 PDF-path records; 1,819,848,171 manifest-declared bytes (1,819,026,303 downloaded-status declared bytes). These are manifest claims, not a fresh payload rehash.

**Live tree/media crosswalk:** 2,724 PDF-named paths; 2,457 pointer-sized paths (322,010 Git bytes); 2,436 manifest-matched pointer paths; 21 pointer paths not matched to manifest paths (one Finance Act 2025 path and 20 sample fixtures); 267 ordinary-Git PDFs (258,143,183 Git bytes); no manifest PDF path is missing from the tree. The manifest contains 33 structured `media_verification.status=verified` records and 202 first-page identity flags. Pointer text size is not LFS payload size. A full archive-wide LFS payload rehash was not performed.

**Protected records rechecked; neither was requeued:**

- CBDT Notification 121/2026 remains manifest status `downloaded`, with media verification recorded as `verified`. Its current LFS pointer contains OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` and size 421,278 bytes, matching the manifest.
- DGIT(Systems) Notification 3 of 2026 remains manifest status `downloaded`, with media verification recorded as `verified`. Its current LFS pointer contains OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` and size 929,515 bytes, matching the manifest.

These are current pointer-to-manifest checks; the LFS payload binaries were not rematerialized or rehashed in this pass.

## 4. Source reachability and blockers

These are web-reader observations unless explicitly identified as prior runner evidence; none is a fresh GitHub Actions runner-side probe.

| Official host | Current observation | Limitation |
|---|---|---|
| `egazette.gov.in` | Search-index listing responded with the 13-Nov entries. | Direct page/PDF retrieval did not complete in this pass. Prior Actions runner error remains `SSL: CERTIFICATE_VERIFY_FAILED`; TLS verification was not bypassed. |
| `www.incometax.gov.in` | Latest News page responded; no later dated statutory release surfaced. | No new release to ingest. |
| `cbic-gst.gov.in` | Homepage, sitemap, What's New links and linked HSNS PDFs responded. | No new release; no runner-side reachability test. |
| `gstcouncil.gov.in` | What's New catalogue responded. | Latest substantive meeting materials remain dated 08-Oct-2026. |
| `itat.gov.in` | Notice board responded with 13-Nov lists/notices. | Listing-only; no signed individual decision body verified. |
| `gstat.gov.in` | Orders page responded with zero records; announcements page responded. | No new judgment body surfaced; prior Actions strict-TLS handshake failure remains untested this pass. |
| `taxinformation.cbic.gov.in` | No direct binary was verified in this pass. | Prior direct retrieval timeout and runner issuer-chain TLS failure/502 remain documented; no runner probe occurred. |
| `cestat.gov.in` | No final-order body retrieved. | Final-order search remains CAPTCHA-gated; no bypass attempted. |

## 5. Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 (Act 43 of 1961) and complete amendment/commencement history. The [India Code copy](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf) is a consolidated text, not proof of the original as-enacted version.
2. Original Income-tax Act, 2025 and section-by-section commencement/version history.
3. Full enacted Finance Act 2010 and year-wise Finance Acts, Bills and explanatory memoranda, especially the 2009–2014 series; keep Bills and memoranda separate from enacted Acts.
4. Income-tax Rules, 1962 and 2026, all amending notifications/corrigenda, annual forms, instructions, FAQs, schemas and validation-rule versions.
5. As-enacted CGST/IGST/UTGST/Compensation Acts and full post-2017 central amendment chains; State GST Acts/Rules/notifications across every State and UT. Tamil Nadu remains an initial source only; its four current candidates remain terms-review-pending.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective-date/version reconciliation.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders, rather than cause lists, pronouncement lists, display boards or dispatch reports.
8. Reconcile the 21 unmanifested pointer paths and complete the archive-wide LFS payload rehash before making any full-coverage claim.

**Coverage remains incomplete.** No subject/year catalogue family is declared reconciled. No archive-completeness claim is made.

## 6. Run delta

- Newly published in-scope items verified: **0**.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Collector attempts/failures: **0 / 0** (collector not executed).
- Queue and manifest unchanged; no PDF media was added or removed.
