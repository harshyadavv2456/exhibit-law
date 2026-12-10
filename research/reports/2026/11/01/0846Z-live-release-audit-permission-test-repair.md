# NeuroTrom live release and historical catalogue audit — 2026-11-01T08:46:40.062Z

## Executive result

- New unrepresented official tax-law releases verified: **0**.
- New PDF queue entries: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Historical metadata-only scope-review additions: **5** (four CESTAT final-order records and one GSTAT E-Journal catalogue announcement).
- Current queue: **283**.
- Current manifest: **2700 records**, **2689 PDF records**, **1,81,20,55,070 declared bytes**.
- Current main before this commit: `01f9c2cf9dda4512f507db386f610541c9457ab8`.

## Live repository state

| Metric | Value |
|---|---:|
| Main tree entries | 4026 |
| Tree truncated | No |
| PDF paths in tree | 2709 |
| Manifest PDF paths | 2689 |
| Missing manifest PDF paths | 0 |
| Extra sample/fixture PDF paths | 20 |
| Unmanifested non-sample PDF paths | 0 |
| Manifest records | 2700 |
| Downloaded records | 2699 |
| Pending records | 1 |
| PDF records | 2689 |
| Downloaded PDFs | 2688 |
| Declared PDF-path bytes | 1,80,67,89,270 |
| Downloaded PDF-path bytes | 1,80,59,67,402 |
| Total declared bytes | 1,81,20,55,070 |
| Queue candidates | 283 |

Manifest blob: `e498f405f9ff4a9700527d9e15a6336b57daaa14` (5158677 bytes). Queue blob: `fcd450661b15779d835cd8f0939168a74bd184c4` (891515 bytes).

The 11 non-PDF manifest records are JSON e-filing schemas. Two legacy Colab document IDs each appear at two paths with identical bytes and SHA-256; these are path aliases, not new content. The recursive path crosswalk passes, but the full LFS corpus hash audit remains incomplete.

## Official release sweep

The interval checked was after the last successful scheduled discovery checkpoint, 2026-11-01 06:18:52 UTC, through this audit.

- eGazette search results: Gazette 277559 (31-Oct, Central Excise) remains queued; 277560, 277554 and 277553 remain unclassified pending content inspection. No new candidate.
- Income Tax Department: latest visible news remains 27-Oct-2026. Notification 137/2026 is already archived; no duplicate.
- CBIC-GST: 01-Nov maintenance notice is operational. Circulars 257/03/2026-GST through 266/12/2026-GST were already represented in the queue; 257–264 remain secondary-only leads, 265–266 have official Tax Information Portal URLs but no new binary verification during cooldown.
- GST Council: 57th-meeting recommendations dated 08-Oct remain the latest visible release; nonbinding until implemented.
- ITAT: 30-Oct uploads are pronouncement/cause lists, not substantive judgments.
- Supreme Court: no new substantive tax judgment PDF found.
- No new PDF binary or legal-status classification was inferred from a Gazette title alone.

## Historical catalogue discovery

Four CESTAT final-order metadata leads were added to `research/source-registry.json` pending scope review:

| Final order | Date | Case / party | Official case detail |
|---|---|---|---|
| 76171/2026 | 14-Sep-2026 | Diamond Beverages Pvt Ltd; EXCISE/0075881/2022 | https://cestat.gov.in/casedetailreport/1931510760152022/kolkata |
| 51258/2026 | 15-Jul-2026 | Rajasthan State Road Development & Construction Corporation Ltd v Commissioner CGST & CE, Jodhpur | https://cestat.gov.in/casedetailreport/0707910515762019/delhi |
| 85821/2026 | 30-Jun-2026 | Intertek Testing Services India Ltd v Commissioner CGST & CE, Navi Mumbai | https://cestat.gov.in/casedetailreport/2748210899472018/mumbai |
| 60176–60177/2026 | 17-Feb-2026 | Commissioner CGST Gurugram v Eltek SGS Pvt Ltd | https://cestat.gov.in/casedetailreport/0404410507012015/chandigarh |

The CESTAT final-order search page is CAPTCHA-gated and the copyright-policy page timed out. No direct PDF URL was resolved; no CAPTCHA bypass, download, byte count, hash or LFS pointer is claimed. These are metadata-only leads and were not added to the PDF queue.

The official GSTAT announcements index lists an E-Journal launch on 24-Sep-2026, reporting judgments through 31-Aug-2026, with no attachment shown: https://www.gstat.gov.in/announcements. Direct retrieval timed out. This is a source-catalogue lead only.

## Actions evidence and test repair

### Latest successful scheduled ingestion run

[Run #599](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41279949269) completed successfully on an earlier main SHA.

- Official HTML pages checked: 30.
- New candidates: 0.
- Download attempts/failures: 0 / 0.
- New PDFs: 0.
- Actual new LFS bytes: 0.
- Existing priority LFS payloads fetched and verified: 27 objects, 32,385,973 bytes; zero failures.
- One pending priority recheck: Gazette 277401.
- Permission skips: 37.
- Source cooldown skips: 83.
- Per-item retry cooldown skips: 85.
- Backfill tests: 9 passed.
- Permission-guard tests: 6 passed.
- Eligible downloadable backlog: 0 of 283; bounded historical catalogue expansion continued but added no new queue item.

Notification 121/2026 (421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and DGIT(Systems) Notification 3/2026 (929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`) were among the verified existing payloads. Neither was requeued.

### Failed post-change runs

- [Run #600 — push](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41289103678): failed at the pre-discovery test gate.
- [Run #601 — manual](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41289477262): same failure.
- [Validation run #99](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41289103774): 212 tests, 1 failure, 27 skipped; same test.

Root cause: `test_permission_evidence_allows` set `permission_granted=True` and supplied an evidence URL but omitted `permission_basis="written_permission"`. The production permission guard correctly refuses to treat an unsupported grant flag as sufficient evidence. This was a stale test fixture, not a reason to weaken the guard.

This commit updates the fixture to include the explicit written-permission basis and adds a negative test proving that a grant flag/evidence URL without a basis remains blocked. The production permission logic is unchanged. Post-fix Actions results are pending; no test pass is claimed yet.

## Source blockers

- `taxinformation.cbic.gov.in`: strict TLS issuer verification failure; cooldown through 2026-11-02 01:17:20 UTC. Not retried.
- `www.incometaxindia.gov.in`: HTTP 403; cooldown through 2026-11-01 14:49:00 UTC. Not retried.
- `egazette.gov.in`: queued PDF candidates remain under per-item cooldown; TLS verification stays enabled.
- `cestat.gov.in`: final-order search CAPTCHA-gated; copyright-policy page timed out.
- `gstat.gov.in`: direct page retrieval 502/timeout.

Web observations are not runner connectivity tests; this audit performed zero runner-side source probes.

## Historical gaps and rights

- 278 archived-but-unindexed documents.
- 2,485 tracked LFS objects; 80 hash-checked; `full_hash=false`.
- Priority gaps: original/as-enacted Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Income-tax Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; post-2017 GST Acts/Rules/CBIC instruments; DTAA/TIEA treaties and protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments.
- Existing rights audit remains: DGTR 85 manifest/62 queued; GST Council 636/9; ECCS 28/10; SETU 5 queued; Income Tax e-Filing 143 manifest/1 queued; separate Income Tax India 523/48; CBIC-GST 673/7; CBIC Tax Information 53 queued; India Code 2 queued; eGazette 525 manifest/14 queued. No new permission grant was established.

## Final delta

No new legal PDF media was ingested. Five historical metadata-only source leads were added. The manifest and LFS binaries were not modified by this collector audit. The test fixture is corrected; verify the push-triggered Actions run before treating the pipeline as healthy. Historical coverage remains incomplete.
