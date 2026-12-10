# Live-first discovery and GSTAT/NAA first-page identity repair

**Snapshot:** 11-Nov-2026 20:17 UTC (12-Nov-2026 01:47 IST)  
**Main at snapshot:** `fc9e136e13d53c889d9152296b91206fbb4d92c2`  
**Root tree:** `5607ed40b1be136276effaee50c1b30302dc01f1`  
**Current queue blob:** `bff49e81b229dc281e9f82c8ac1146a39f997099`  
**Current manifest blob:** `2f17619f182443de096778896488684bad222c64`

## New-release discovery

Discovery window: 11-Nov-2026 19:07–20:17 UTC. **New verified official tax-law releases: 0; new queue IDs: 0.**

- The four DGTR procedural notices dated 11-Nov (Ceramic Tablewares, DCC, Persulphates and Sodium Cyanide investigations) remain the only newly surfaced DGTR set in this window and were already queued. DGTR's reproduction-permission restriction remains in force; no PDF was promoted or copied.
- The Income Tax e-Filing latest-news catalogue showed no later statutory release than the 06-Nov item already represented in the archive.
- The GST Council catalogue showed no new implementation instrument; its latest substantive recommendations remain the 57th Council meeting materials dated 08-Oct and are nonbinding until implemented.
- The Supreme Court's visible judgment listing showed no new 11/12-Nov tax judgment. ITAT search results surfaced lists/notices, not a signed substantive order. No new official treaty/protocol was found.
- CBIC direct retrieval was not reliable in this check; search-index snippets alone were not treated as verified publications. The generic 10-Nov Gazette index lead was not promoted because an official binary and tax-law identity were not verified.

## Live repository state

- **Queue:** 894 records / 894 unique IDs / 0 duplicates; 344 direct PDF URLs; 58 candidate/alternate PDF URLs (53 candidate-only); 497 without a direct or candidate URL. Remaining queue: **894**.
- **Manifest:** 2,708 records (2,707 downloaded-status; 1 pending identity); 2,697 PDF paths; 1,816,515,074 total declared bytes / 1,811,249,274 PDF-path declared bytes. Structured media verification remains 33 records / 36,369,157 recorded actual bytes.
- **New media this run:** 0 verified PDFs; **0 actual LFS payload bytes added**. The manifest totals above are declarations/previous verification records, not a fresh full-payload audit.
- **Tree/LFS crosswalk:** 2,718 PDF paths; 2,451 LFS pointer-text files / 321,223 Git bytes; 2,430 manifest-tracked pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs / 258,143,183 bytes; 21 unmanifested pointer paths. No full LFS payload rehash was performed.
- **Priority pointers rechecked:** Notification 121/2026 remains an LFS pointer to SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278. DGIT(Systems) Notification 3/2026 remains an LFS pointer to SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515. Pointer text is intact; neither item was requeued. This is not a fresh payload rehash.

## Collector and Actions evidence

The live manifest's separate collector summary records a pass at **19:21:51 UTC**: 15 attempts, 15 failures, 0 new files, 0 new bytes, 770 permission skips, 0 source-cooldown skips and 0 per-item retry-cooldown skips. The failures were 14 first-page identity mismatches (8 eGazette and 6 NAA/GSTAT) plus 1 NAA response that was not a PDF. This was not a GitHub Actions execution.

GitHub Actions run [#931](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43079192841) failed before visible steps on attempt 1. A single job retry was accepted; **attempt 2 also failed before visible steps**. The job had no visible steps, and log retrieval returned Azure storage `404 BlobNotFound`. No Actions-runner source probes or ingestion results can be inferred from this run.

In the separate 19:21 collector pass, eight eGazette items reached first-page identity validation, so transport/TLS succeeded for those particular requests; all eight were rejected on identity, not recorded as TLS failures. This does not erase prior eGazette certificate failures or prove general host availability. Six NAA PDFs also reached identity validation; the seventh response was not a PDF.

## Historical backfill finding: GSTAT/NAA summary covers

The official [GSTAT/NAA final-orders catalogue](https://www.naa.gov.in/news.php?cat=2&page=3&pagesize=30) and official NAA-hosted PDFs expose a consistent first-page format: GSTAT, the NAPA case number, respondent, order date, Form GST APL-04A, and the summary heading “Summary of the order and demand after issue of order by the GST Appellate Tribunal”. The “FINAL ORDER” heading is on a later page. Existing queue identity groups required the party with an “M/s” prefix, the words “Final Order”, and an ISO date on page 1; the actual summary cover uses the party without that prefix and a DD/MM/YYYY date. That explains the six identity mismatches without weakening the first-page requirement.

Official PDF first pages were inspected through the official NAA host for these queued historical orders:

| Case | Order date | Official PDF |
|---|---:|---|
| NAPA/105/PB/2025 — Prateek Infraprojects | 03-Feb-2026 | [PDF](https://www.naa.gov.in/docs/1770190112Prateek%20Infraprojects%20Final%20Order%20dtd%2003.02.2026.pdf) |
| NAPA/99/PB/2025 — C.G. Foods | 03-Feb-2026 | [PDF](https://www.naa.gov.in/docs/1770190453C.G%20Foods%20Final%20Order%2003.02.2026.pdf) |
| NAPA/136/PB/2025 — Shrivision Towers | 29-Jan-2026 | [PDF](https://www.naa.gov.in/docs/1769681519SHRIVISION%20TOWERS%20PVT.%20LTD.%20%28SHRIRAM%20GREENFIELD%29%20Final%20Order%20dtd.%2029.01.2026.pdf) |
| NAPA/1/PB/2025 — Shree Sai Kripa Marketing | 27-Jan-2026 | [PDF](https://www.naa.gov.in/docs/1769599840SHREE%20SAI%20KRIPA%20MARKETING%20final%20order%20dtd.%2027.01.2026.pdf) |
| NAPA/125/PB/2025 — Pan Realtors | 22-Jan-2026 | [PDF](https://www.naa.gov.in/docs/1769173370PAN%20REALTORS%20PVT.%20LTD.%20%20Final%20Order%20dtd%2022.01.2026.pdf) |
| NAPA/110/PB/2025 — Bollineni Developers | 16-Jan-2026 | [PDF](https://www.naa.gov.in/docs/1768563259BOLLINENI%20DEVELOPERS%20signed.pdf) |
| NAPA/137/PB/2025 — Pivotal Infrastructure | 14-Jan-2026 | [PDF](https://www.naa.gov.in/docs/1768483039Final%20Order%20NAPA137PB2025%20dated%2014.01.2026%20in%20Pivotal%20Infrasturcture%20Pvt.%20Ltd..pdf) |

A strict NAA-only fallback was added to first-page validation. It requires the official NAA host, the NAPA case number from the queue ID, the expected respondent, the expected order date, GSTAT, Form GST APL-04A, the summary heading, and “Date of order” on page 1. If the text layer does not match, it retries OCR on page 1 only. Regression tests cover all seven case identities, a wrong respondent, a non-official host, and the OCR fallback.

**Important:** the web parser's first-page text is not a binary archive. No NAA PDF bytes were added to LFS, and no manifest record was changed. The next successful Actions execution must still fetch the actual binary, verify its `%PDF-` signature, parse and identity-match page 1, record final URL/byte count/SHA-256, and write the real LFS object before any item can be called archived.

## Remaining high-value gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. As-enacted Income-tax Act 2025 and version/commencement history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and a complete 2010 set.
4. Income-tax Rules 1962 and 2026, amending notifications and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts, Rules and post-2017 CBIC notifications/circulars/orders.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Treaty texts/protocols and substantive SC/HC/ITAT/CESTAT/GSTAT decisions.
8. Reconciliation of 21 unmanifested LFS pointer paths and a full payload-level LFS audit.

No subject/year catalogue family is complete. `research/COVERAGE.md` and `research/source-registry.json` were left unchanged because this pass did not reconcile a full catalogue family or establish a new source host. The live tree and current queue/manifest blob SHAs were fetched, but the 3.99 MB queue and 5.27 MB manifest JSON bodies exceeded the GitHub connector's content-fetch limit. Counts above are carried forward from the 19:07 audit; the 19:24Z commit diff confirms only attempt/cooldown and `last_run_summary` changes, with no candidate/document-record additions or removals. This report/code commit did not modify either JSON file.
