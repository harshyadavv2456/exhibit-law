# Live-first official-source sweep and CESTAT historical case discovery — 2 November 2026, 17:06 IST

## Run integrity

- Main SHA at run start: `0c063ca93eff25f9ad000aa60b8980b1c7895405`
- Root tree SHA: `43e4fc3261a970a820580f0254145b83adc22b0a`
- Recursive tree: 4051 entries; not truncated.
- Tree/manifest PDF crosswalk: 2712 PDF paths; 2692 manifest PDF paths; 0 missing manifest paths; 20 sample/fixture extras; 0 unmanifested non-sample PDFs.
- Queue before update: 313 unique IDs, zero duplicates.
- Queue after update: 314 unique IDs, zero duplicates.
- Queue blob SHA before update: `c6fbd3062e9f887740e72c26dbf99e72efd6a099`.
- Manifest blob SHA: `65eb14f00e95fa8a3443f5bf722edbbb7b524ccf`.
- Source-registry blob SHA before update: `0b9bbcbaf2472e643aaf15f75897948b59020c04`.

## New official releases

No new primary-verified Indian tax-law publication was identified in this sweep. No new tax-law release candidate was added.

Official checks:
- eGazette: strict-TLS live discovery completed with zero new candidates. The latest extraordinary upload visible on 2 November is the Ministry of Rural Development's Viksit Bharat G RAM G grievance-redressal rules, outside tax scope. Weekly Gazette 277581 remains a multi-ministry scope-review item; its contents have not been inspected. [eGazette](https://egazette.gov.in/)
- Income Tax e-Filing: latest-news/download pages were reachable; no newer dated statutory release was identified. [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news)
- CBIC-GST: homepage and sitemap were reachable; latest visible HSNS entries are already represented. [CBIC-GST](https://cbic-gst.gov.in/)
- CBIC Tax Information Portal: 28-Oct rate-series entries remain queued; direct retrieval is unresolved and reproduction permission is not established. [Tax Information Portal](https://taxinformation.cbic.gov.in/)
- GST Council: latest visible press release remains the 57th Meeting recommendations dated 08-Oct-2026; these remain nonbinding until implemented by operative instruments. [GST Council press releases](https://www.gstcouncil.gov.in/press-release)
- Supreme Court: displayed Judgments and Orders sections show no records; latest visible items are administrative/listing notices. No new substantive tax order PDF verified. [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/)
- ITAT: 02-Nov uploads are constitution and cause lists, not individual substantive judgments. [ITAT What's New](https://itat.gov.in/page/whatsnew)
- GSTAT: runner failed strict TLS on four catalogue pages; no individual judgment PDF verified.
- DGTR: three specific runner index pages timed out; other listing pages were accessible.

## Historical case-law discovery: new CESTAT candidate

Added one metadata-only historical candidate:

- **CESTAT Final Order 51140-51143/2026**
- Case diary: 53254/2016
- Case type: SERVICE TAX/0053184/2016
- Reported order date: 02-Jul-2026
- Bench: Service Tax Division Bench 1, Delhi
- Petitioner: Commissioner, Central Excise — Jaipur I
- Respondent: Prehari Protection Systems Pvt Ltd
- Official case-status page reports Disposed and Last Action Pronounced.

Official source: [CESTAT case status — Diary 53254/2016](https://cestat.gov.in/casedetailreport/0707910532542016/delhi).

This is **case-status metadata only**. No final-order PDF URL, binary, first-page identity, operative holding, publication date, byte count, SHA-256 or LFS pointer has been verified. The official [Final Order Search](https://cestat.gov.in/final-order-status-all) is CAPTCHA-gated; no CAPTCHA was bypassed. CESTAT's [copyright policy](https://cestat.gov.in/copyright) allows personal/official use with acknowledgement but requires permission for commercial use. NeuroTrom commercial reproduction permission remains pending.

## Existing Sodexo CESTAT batch — status evidence updated

Existing candidate: `cestat-final-order-86223-86232-2026-sodexo-mumbai-batch`.

- Diary 87562/2018 directly shows Disposed, Final Order 86223-86232/2026 dated 08-Oct-2026, last action Dismissed.
- Directly opened pages for diaries 87540/2018, 87549/2018, 88219/2018, 88262/2018 and 88264/2018 still show Pending and omit final-order fields.
- Official-domain search-index snapshots for these records report Disposed and the batch order.

This remains a mixed direct-page/search-index discrepancy. Do not infer that all six matters are disposed or that the batch order's contents are verified. No order PDF, holding, publication date or LFS media is claimed. [87562/2018](https://cestat.gov.in/casedetailreport/2748210875622018/mumbai) · [87540/2018](https://cestat.gov.in/casedetailreport/2748210875402018/mumbai) · [87549/2018](https://cestat.gov.in/casedetailreport/2748210875492018/mumbai) · [88219/2018](https://cestat.gov.in/casedetailreport/2748210882192018/mumbai) · [88262/2018](https://cestat.gov.in/casedetailreport/2748210882622018/mumbai) · [88264/2018](https://cestat.gov.in/casedetailreport/2748210882642018/mumbai).

## Live manifest and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending manifest records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,80,90,49,686 |
| Downloaded PDF-path bytes | 1,80,82,27,818 |
| Total declared bytes | 1,81,43,15,486 |
| Unique queued candidates after update | 314 |

The manifest `updated_at_utc` remains 2026-11-02T10:38:21Z; it predates Actions #638. The workflow intentionally removed a timestamp/last_run_summary-only manifest delta rather than making a cosmetic commit. Current-run metrics below come from the Actions log, not the stale manifest summary.

The one pending manifest PDF remains Gazette 277401, Titanium Dioxide, with 821,868 declared bytes and unresolved first-page identity.

## Scheduled Actions #638 — actual run result

[Actions #638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511) ran on the scheduled event from 11:17:00Z to 11:20:03Z and concluded successfully.

| Metric | Actual result |
|---|---:|
| Portal pages checked | 40 |
| Index failures | 7 (4 GSTAT TLS issuer failures; 3 DGTR timeouts) |
| Manual portal cooldown skips | 1 |
| Headless Income Tax API | Skipped under legacy-host 403 cooldown; one earlier probe returned an empty response |
| New eGazette candidates | 0 |
| Supreme Court new candidates | 0 |
| Download attempts | 0 |
| Failed download attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 245 |
| Source cooldown skips | 9 |
| Per-item retry-cooldown skips | 0 |
| Existing priority LFS objects verified | 30 |
| Priority LFS failures | 0 |
| Priority LFS items still pending | 1 |
| Existing LFS payload bytes materialized | 34,807,855 |

The 34,807,855 bytes are existing LFS payloads materialized and verified, not new uploads. The one pending priority item is Gazette 277401. A successful workflow conclusion is not new-ingestion progress.

## Protected notifications

- CBDT Notification 121/2026 remains downloaded: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Neither was requeued.

## Source blockers

- `gstat.gov.in`: four runner SSL issuer-chain failures; TLS verification remains enabled.
- `dgtr.gov.in`: three specific runner index/case-page timeouts; other listing pages work.
- `www.incometaxindia.gov.in`: 11 prior HTTP 403 responses; cooldown through 19:42:39Z.
- `www.mea.gov.in`: HTTP 403 cooldown through 23:30:05Z.
- `egazette.gov.in`: strict-TLS listing discovery worked; affected downloads were skipped under source cooldowns.
- `taxinformation.cbic.gov.in`: permission hold plus prior strict-TLS issuer-chain issue; no direct-host success claimed.
- `courier.cbic.gov.in`: index access works, but reproduction requires permission.
- `cestat.gov.in`: final-order search CAPTCHA-gated; commercial reproduction permission pending.

No TLS verification was disabled, no CAPTCHA was bypassed, and no third-party media was archived.

## Historical gaps still open

1. Original/as-enacted Income-tax Act 1961 and full amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments/corrigenda.
3. Finance Acts, Bills and memoranda by year.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC subordinate instruments.
5. DTAA/TIEA treaties and protocols with Indian implementing instruments.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
8. Reconciliation of 278 archived-but-unindexed documents.
9. Full LFS hashing: 80 of 2,488 tracked objects checked; full hash audit remains incomplete.

No subject/year catalogue is declared complete.

## Automation health

- Separate NeuroTrom Tax-Law Updates automation: confirmed enabled, hourly, no end date.
- Repository workflow cron: `21 * * * *` UTC.
- Scheduled repository run #638 was observed and completed successfully, confirming the repository workflow executed on schedule.
- Workflow enabled-state API flag was not directly queried; no claim of direct state-flag verification.

## Final delta

One historical CESTAT candidate was added and one existing CESTAT batch candidate received more precise case-status evidence. No new tax-law release, PDF or LFS bytes were added. The manifest remains unchanged. The queue increases to 314 unique candidates. Historical coverage remains incomplete.
