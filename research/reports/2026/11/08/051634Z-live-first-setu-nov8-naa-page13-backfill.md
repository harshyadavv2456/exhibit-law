# NeuroTrom live-first run report — 8 November 2026, 10:46 IST

## New official releases
Four newly listed official DGTR/SETU procedural extension letters were discovered on 8 November 2026:

| Case ID | File number | Product | SETU row |
|---|---|---|---:|
| AD/OI/049/2026 | 6/46/2026-DGTR | PTOP Formaldehyde Tackifier Resin | 4 |
| AD/OI/046/2026 | 6/43/2026-DGTR | T-Shaped Elevator/Lift Solid Guide Rails | 5 |
| AD/OI/057/2026 | 6/56/2026-DGTR | Penicillin G and its salts | 10 |
| AD/OI/059/2026 | 6/58/2026-DGTR | 6-Aminopenicillanic Acid (6-APA) | 11 |

Official listing: https://setu.dgtr.gov.in/Notifications

These are procedural letters, not duty-imposition notifications. The SETU page verifies the 08-11-2026 listing date. The corresponding DGTR case pages still show earlier 04/05-November timeline entries and Last Updated 04/11/2026 18:46. Exact 08-Nov PDF URLs, document dates and revised deadlines remain unresolved. Four metadata-only candidates added; no older PDF reused.

No new enacted tax instrument or substantive judgment body was verified.

## ITAT discovery leads
The official search index surfaced four pronouncement lists uploaded on 06-Nov-2026 (Mumbai, Ahmedabad, Jodhpur, Kolkata). Direct Notice Board/What's New pages timed out. These are lists, not individual judgments; no case-level order IDs or PDFs were resolved and no queue records were created.

## Historical NAA/GSTAT page 13
Official catalogue: https://www.naa.gov.in/news.php?cat=2&page=13&pagesize=30

- Range 39/2019–10/2019; 30 entries.
- 30 new unique metadata-only records added.
- 28 detail pages inspected; 27 portal-posted dates verified (not order dates).
- NAA 38/2019: official PDF title metadata identifies Sattva Developers order 38/2019, but filename contains order_37 and first-page screenshot timed out.
- NAA 39/2019: catalogue PDF anchor did not resolve to a usable URL.
- NAA 25/2019: no portal-posted date exposed.
- No raw PDF binaries downloaded; all 30 require item-level third-party-rights review.
- Next: [page 14](https://www.naa.gov.in/news.php?cat=2&page=14&pagesize=30), 09/2019–09/2018, 30 entries; observed but not processed.

## Live queue and manifest
| Metric | Final |
|---|---:|
| Queue records | **871** |
| Unique IDs | **871** |
| Duplicate IDs | **0** |
| Direct PDF URLs | 324 |
| Candidate-only PDF URLs | 53 |
| Neither direct nor candidate PDF URL | 494 |
| Queue UTF-8 bytes | 3873941 |
| Queue Unicode code points | 3870021 |
| Manifest records | 2708 |
| Manifest-declared bytes | 1816515074 |

Manifest statuses: {"downloaded":2707,"pending_identity_verification":1}. Pending identity remains Titanium Dioxide Gazette 277401 (821,868 declared bytes). Manifest unchanged.

## Protected LFS pointers
- Notification 121/2026 — OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 — OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, 929,515 bytes.
- Notification 141/2026 — OID `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061`, 323,675 bytes.
All remain marked downloaded; none requeued. Pointer checks only, not new payload downloads.

## Tree/manifest crosswalk
- Current recursive tree: 4232 entries, not truncated.
- PDF-named paths: 2718; manifest PDF records: 2697; missing manifest PDF paths: 0.
- Extra PDF-named paths: 21 (20 sample/fixture paths and one raw Finance Act 2025 Git blob).
- Extra raw path: `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`, Git blob `eef45dee1bf4d05fb32f2c4a2f91b15b2e0ea6a0`, 1280178 bytes. Not an LFS pointer; raw binary not decoded for %PDF- or SHA-256.
- Canonical Finance Act 2025 LFS pointer declares OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6`, size 1,280,178 bytes. Equivalence is not claimed.

## GitHub Actions and runner
- Workflow cron remains `21 * * * *` UTC.
- Latest manual run [#865](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42447410604), attempt 2, ran on old head `01067a41a41e95aa4a3dedefc62921899f34eee2`; failed before steps, runner not allocated, logs returned 404 BlobNotFound.
- Last scheduled run [#854](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42426303152), attempt 2, also failed before steps; runner not allocated, logs returned 404 BlobNotFound.
- No scheduled event after #854 appeared in the latest 30-run list. Workflow enabled-state flag not exposed; no enabled/disabled claim.
- Collector attempts: 0; collector failures: 0 (collector never executed).
- New verified PDFs: 0; actual new LFS bytes: 0.
- Web-side SETU, DGTR, NAA, Income Tax and GST Council metadata returned; ITAT direct pages and eGazette timed out. No runner-side probes.

## Remaining priorities
1. Resolve exact 08-Nov DGTR PDF URLs and permission.
2. Continue NAA page 14 and earlier with item-level rights review.
3. Resolve Titanium Dioxide Gazette 277401 first-page identity.
4. Reconcile extra raw Finance Act 2025 Git blob against canonical LFS payload without deletion absent binary proof.
5. Continue the 267-file legacy PDF audit (187 exact SHA matches; 80 distinct hashes pending).
6. Continue year/subject coverage for Income-tax Acts, Finance Acts/Bills, Rules, GST/CBIC, treaties, forms/schemas and substantive court/tribunal decisions.

**Result:** 4 current procedural DGTR candidates + 30 historical NAA candidates added; 0 new verified PDFs; 0 new LFS bytes. Historical coverage remains incomplete.
