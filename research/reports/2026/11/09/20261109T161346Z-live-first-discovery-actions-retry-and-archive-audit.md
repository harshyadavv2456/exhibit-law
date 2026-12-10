# Live-first discovery, Actions retry and archive audit — 9 November 2026, 16:13:46 UTC (21:43:46 IST)

## Executive result

- **Current-release discovery:** 0 newly unrepresented statutory tax instruments and 0 newly unrepresented substantive tax-judgment bodies. Two 9-Nov DGTR entries were re-confirmed on the official listing and were already present in the live queue: the Aluminium Extrusion Profiles initiation (File No. 6/67/2026-DGTR; SETU AD/OI/079/2026) and the second Clavulanic Acid PUC/PCN deadline extension. These are customs/trade-remedy investigation/procedural notices, not enacted tax legislation or duty-imposition orders.
- **Queue delta:** 0 new queue IDs. The two DGTR records were not duplicated. No historical candidates were added in this pass.
- **Media delta:** 0 new verified PDF binaries; 0 actual LFS payload bytes uploaded.
- **Collector execution:** the latest manifest summary is timestamped 15:57:49Z and records 0 attempted entries, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 failures, 764 permission skips and 15 item-level retry-cooldown skips. This is manifest-reported state, not a successful Actions run.
- **Actions:** workflow run #912 attempt 2 failed before visible steps. The job exposed `steps: null`; log retrieval returned HTTP 404 `BlobNotFound`. No collector code or runner-side source checks executed. The retry was accepted by GitHub but did not reach a visible job step.

## Official-source discovery

- DGTR's official listing shows the 9-Nov Aluminium Extrusion Profiles initiation and the 9-Nov second extension in the Clavulanic Acid investigation. The live queue already contains both exact candidate records. The Aluminium Extrusion case page identifies File No. 6/67/2026-DGTR and SETU case AD/OI/079/2026.
- Income Tax e-Filing's latest dated items remain Notification 141/2026 (6-Nov) and Notification 139/2026 (3-Nov). Both are already in the manifest as downloaded records; neither is a new release for this check.
- The GST Council archive's latest press release remains the 57th-meeting recommendations dated 8-Oct-2026. Recommendations are nonbinding until implemented through operative instruments; the material is already represented.
- ITAT's latest relevant "What's New" item is a pronouncement list for orders dated 5- and 6-Nov, uploaded 6-Nov. A pronouncement list is not the substantive order body; no new individual decision PDF was verified.
- The Supreme Court latest-updates page showed dated entries through 6-Nov; no new tax judgment/order body was identified in this check.
- Web-side listing responses were obtained from Income Tax e-Filing, DGTR, GST Council, ITAT and the Supreme Court. These are web-research observations only; they do not establish GitHub Actions runner reachability.

## Live repository state

- Main at start: `f48d5f83216fd10b97dc5d248db69eecce4d0223`; full recursive tree: 4281 entries, not truncated.
- Queue: 888 records, 888 unique IDs, 0 duplicates; 338 direct PDF URLs; 58 candidate-URL records (53 candidate-only); 497 with neither URL type; 143 recent-release-priority records.
- Queue blob: `7c12479c86df268d128e0c3bb89a62b0e92d0104`, updated 2026-11-09T15:57:21Z; manifest blob: `1fe4327870f8992e791cfbbd1489c89f4107933b`, updated 2026-11-09T15:57:49Z.
- Manifest: 2708 records; 2707 downloaded-status; 1 pending; 2697 PDF-path records; 1,816,515,074 total manifest-declared bytes (1,811,249,274 PDF-path-declared bytes).
- Structured media audit: 33 PDF records currently carry `media_verification.status=verified`; 2664 do not carry that modern verified status. These are manifest fields, not a fresh full payload rehash.
- Tree PDF crosswalk: 2718 PDF-named paths; 2451 LFS-pointer text blobs (321,223 pointer-text bytes) representing 1,553,106,091 manifest-declared LFS payload bytes; 267 ordinary-Git PDF blobs (258,143,183 bytes); 0 manifest PDF paths missing from tree; 21 unmanifested PDF paths (1 Finance Act 2025 pointer and 20 sample/e-tutorial/synthetic paths). Pointer sizes are not payload sizes; no full LFS payload rehash occurred.
- The only manifest record not marked downloaded remains the Titanium Dioxide Gazette 277401 candidate with pending identity verification.

## Protected notifications

- CBDT Notification 121/2026 remains `downloaded` and `media_verification.status=verified`: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded` and `media_verification.status=verified`: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
- Neither record was requeued. Their manifest hashes and LFS pointer OID/size values remain matched; the payloads were not freshly downloaded in this run.

## Blockers and cooldowns

- Actions run #912 attempt 2: failure before visible steps; job logs return 404 `BlobNotFound`. No runner-side source tests or collector attempts.
- Prior documented runner/source blockers remain: `egazette.gov.in` TLS certificate verification failure (TLS remains enabled); `taxinformation.cbic.gov.in` HTTP 502 / issuer-chain issues; GSTAT TLS handshake failure; CESTAT CAPTCHA gate (no bypass); and `www.incometaxindia.gov.in` HTTP 403 manual cooldown through 2026-11-09 17:51:15Z. The latest manifest also records 15 per-item cooldown skips involving `egazette.gov.in` and `www.naa.gov.in`.
- No host was tested from a GitHub Actions runner in this run. Do not infer that a web-side response means runner access works.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history; the consolidated India Code text is not a substitute.
2. Income-tax Act, 2025 version and commencement history.
3. Primary enacted Finance Acts, Bills and memoranda by year, especially 2009–2014, with 2015–2026 catalogue reconciliation.
4. Income-tax Rules 1962/2026, amendments, corrigenda, forms, instructions, FAQs, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and amendments; complete year-wise CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU protocols, Indian notified counterparts, versions and effective-date history.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; separate judgments/orders from cause lists and pronouncement indexes. Resolve the Arjun Flour Mills official PDF and older NAA/GSTAT catalogue pages subject to rights review.
8. Full LFS payload/hash/first-page audit and controlled migration of the 267 ordinary-Git PDF blobs through an authorized Git LFS workflow. Reconcile the unmanifested Finance Act 2025 pointer.

Historical coverage remains incomplete. No completion claim is made.

## Evidence links

- [DGTR official listing](https://dgtr.gov.in/en)
- [DGTR Aluminium Extrusion case page](https://dgtr.gov.in/en/anti-dumping-cases/suo-moto-anti-dumping-investigation-concerning-imports-aluminium-extrusion)
- [Income Tax e-Filing latest news](https://www.incometax.gov.in/iec/foportal/latest-news)
- [GST Council press-release archive](https://gstcouncil.gov.in/archive-press-release)
- [ITAT What's New](https://itat.gov.in/page/whatsnew)
- [Supreme Court latest updates](https://www.sci.gov.in/latest-updates/)
- [Actions run #912](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42648849248)
- [Main at start](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/f48d5f83216fd10b97dc5d248db69eecce4d0223)
