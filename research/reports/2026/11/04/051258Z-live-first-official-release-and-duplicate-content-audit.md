# Live-first official-release sweep and manifest duplicate-content audit

**Checked:** 4 November 2026, 10:42:58 IST (2026-11-04T05:12:58Z)  
**Discovery window:** 09:33:47–10:42:58 IST (04:03:47–05:12:58Z)  
**Main at start:** fe86ef8610ddaaf8c72553a38ff96cfdd45ff06d  
**Root tree:** 2683d1512582b9e3caa3c4a0f29960ae2f94b5a1 (4094 entries; recursive result untruncated)

## 1. New official publications

**No new primary-verified tax-law instrument and no new substantive tax judgment/order were identified in this discovery window.** No new queue candidate was added.

- **Income Tax Department/CBDT:** [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) still lists 03-Nov-2026 as its latest dated substantive update: Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026. It introduces Rule 189A and Form 112A under the Income-tax (Eighth Amendment) Rules, 2026. This is already queued, not newly discovered or archived. The next eligible retry remains 09:23:34Z (14:53:34 IST), so it was not eligible at this check.
- **CBIC:** The [Tax Information Portal](https://taxinformation.cbic.gov.in/) search result still shows 28-Oct-2026 as its latest dated batch. Direct page retrieval timed out. No newer dated CBIC notification or circular was verified.
- **eGazette:** Visible 03-Nov extraordinary entries include Railways, FSSAI, Petroleum, IFSC Authority, Road Transport, Health and Chemicals material; the visible 02-Nov Ministry of Finance item is a government-securities auction. No tax-law instrument was identified among those visible entries. Direct web opening timed out. The prior Actions #673 strict-TLS listing check parsed five rows, three relevant, all already represented.
- **GST Council:** The [press-release index](https://www.gstcouncil.gov.in/press-release) remains at the 57th-meeting recommendations dated 08-Oct-2026. Related FAQs are nonbinding explanatory material and already represented.
- **Supreme Court:** The 04-Nov All Updates page shows procedural/oral-mentioning and listing notices; no new substantive tax judgment/order was identified.
- **ITAT:** The official index shows 04-Nov revised cause lists and 03–04 Nov pronouncement lists. These are schedules, not judgment bodies. No new substantive order PDF was verified.
- **Delhi High Court:** The [04-Nov pronouncement list](https://delhihighcourt.nic.in/files/2026-11/announcements/j_04112026.pdf) identifies 22 CUSAA customs appeals scheduled for 14:30 IST. At this checkpoint they remain future pronouncements, not judgments. Current DHC Terms & Conditions and Copyright Policy require written permission for systematic reproduction/storage. No case-level queue entries or judgment media were created.
- **GSTAT:** Actions #673 recorded four strict-TLS certificate-verification failures (unable to get local issuer certificate). No TLS bypass.
- **DGTR:** Actions #673 recorded three official catalogue timeouts.
- **CESTAT:** Final-order search remains CAPTCHA-gated; no bypass.
- **Treaties:** No newly dated DTAA/TIEA/MoU protocol was verified.

## 2. Historical backfill: false-positive prevention

An official India Code upload titled “THE FINANCE ACT, 2010 [ACT NO. 14 OF 2010]” was inspected:

[Official India Code-hosted file](https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification)

Its text identifies the Finance Act 2010 and Gazette publication date (10-May-2010), but the opened document contains only sections 78–82 amending the Central Sales Tax Act. It is an excerpt, not the complete Finance Act. It has **not** been promoted to the Finance Act 2010 candidate's PDF URL or treated as an archived Act.

The existing original-as-enacted Finance Act candidates for 2010–2014 remain unresolved. The four original-as-enacted GST Act candidates remain metadata-only. No new historical candidate or PDF media was added.

## 3. Live repository and archive state

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes (all records) | 1,81,49,74,366 |
| Downloaded-record declared bytes | 1,81,41,52,498 |
| Unique queue candidates | 332 |
| Duplicate queue IDs | 0 |
| Candidates with PDF URLs | 216 |
| Candidates without PDF URLs | 116 |
| Queue UTF-8 bytes | 11,82,568 |
| Recursive tree entries | 4,094 |
| PDF paths in tree | 2,713 |
| Manifest PDF paths present in tree | 2693 |
| Missing manifest PDF paths | 0 |
| Extra sample PDF paths | 20 |

All 2,693 manifest PDF paths are present in the live tree. The 20 extra sample paths comprise 16 synthetic fixtures and four official instructional sample PDFs; they are not missing manifest archive records.

### Duplicate-content audit

A SHA-256 grouping of the live manifest found:

- 2,516 distinct SHA-256 values across 2,704 records.
- 186 duplicate-hash groups, containing 188 extra duplicate records.
- Zero duplicate groups with inconsistent declared byte counts.
- Manifest sum: 1,81,49,74,366 declared bytes.
- One-record-per-SHA sum: 1,72,42,80,953 declared bytes.
- 9,06,93,413 declared bytes are repeated across duplicate records.

These are duplicate content records across different paths, including legacy raw archive copies. They are not new PDFs or new LFS uploads. The manifest was not modified and no files were deleted. The current main commit also updated two tree-derived raw-archive record IDs whose hashes already exist in canonical manifest records; this did not add new media.

The current tree contains 2,209 PDF path blobs with Git blob sizes between 131 and 133 bytes (pointer-shaped files). This is a heuristic count, **not** a complete LFS pointer/OID audit. The last full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents; full reconciliation is incomplete.

## 4. Protected notifications and Notification 139/2026

The current manifest and pointer files were checked for both protected documents:

| Document | Manifest bytes | Pointer OID / size |
|---|---:|---|
| Notification 121/2026 | 421,278 | Exact SHA-256 and size match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | Exact SHA-256 and size match |

Neither was requeued. Their payload bytes were not independently rehashed by this orchestration; Actions #673's priority-LFS step completed successfully for its 30-object / 34,807,855-byte existing-media batch.

Notification 139/2026 remains queued, not archived. Its prior separate-sandbox report records a 320,031-byte binary and SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, but it still has no repository LFS pointer or manifest archive record. Its next eligible retry is 09:23:34Z (14:53:34 IST), after this check. No cooldown reset or download attempt was made.

## 5. Actions evidence and schedule health

- [Run #673](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41761708661) was a **manual** dispatch: 0 download attempts, 0 failures, 0 new verified PDFs, 0 actual new LFS bytes; 262 permission skips and 9 per-item cooldown skips. Thirty existing priority PDFs / 34,807,855 existing bytes were reverified.
- [Run #671](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41743501242) is the latest observed **schedule** event: 0 attempts, 0 failures, 0 new PDFs and 0 new LFS bytes; 258 permission skips and 9 cooldown skips. Thirty existing priority PDFs / 34,807,855 existing bytes were reverified.
- The live workflow file still declares cron `21 * * * *` UTC. The latest 100-run list contains no schedule-triggered event after #671 at 00:00:14Z; the expected 01:21, 02:21, 03:21 and 04:21Z slots are not represented. The workflow enabled-state API flag is not exposed by the connected GitHub read surface, so it is not claimed to be disabled or enabled.
- The manifest's own `last_run_summary` is timestamped 04:15:17Z and reports 0 attempts, 0 new files, 0 failures, 262 permission skips and 9 item cooldown skips. This timestamp is later than Actions #673 and is not attributed to that run.

Source blockers remain: GSTAT TLS issuer-chain failure; DGTR timeouts; CBIC Tax Information Portal direct timeout; CESTAT CAPTCHA; and the existing 11x HTTP 403 cooldown on www.incometaxindia.gov.in through 20:29:16Z. No TLS, CAPTCHA or permission bypass was attempted.

## 6. Automation and next priorities

The separate NeuroTrom hourly automation remains enabled with no end date; this run was recorded as in progress when checked. It was not paused or cancelled.

Highest-value historical gaps remain:
1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendment/corrigendum history.
3. Original Finance Acts, Bills and explanatory memoranda by year, especially 2010–2014.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC instruments.
5. DTAA/TIEA/MoU texts and protocols, with rights and effective-date reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC, HC, ITAT, CESTAT and GSTAT decisions, subject to source-specific access and reproduction terms.

**No new official PDF was verified, no new LFS bytes were uploaded, and no manifest or queue entry was changed in this checkpoint.** Historical coverage and full LFS reconciliation remain incomplete.
