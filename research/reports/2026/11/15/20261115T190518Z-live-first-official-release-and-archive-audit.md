# Live-first official release sweep and archive audit

**Check window:** 15 November 2026, 18:24:16–19:07 UTC (23:54–00:37 IST)  
**Main at start:** `08ab5194de349733a085c4b5c04397247ceef444`  
**Tree at start:** `b18694c0a9df19e73f1faad0cc57ebee81762d0c`

## Outcome

- New binding tax instruments surfaced: **0**
- New dated statutory-guidance versions: **0**
- New substantive signed tax judgment bodies: **0**
- New queue IDs: **0**
- Historical candidates added: **0**
- New PDFs verified: **0**
- Actual LFS payload bytes added: **0**
- Collector download attempts/failures in the latest recorded manifest summary: **0 / 0**

This is a negative discovery result from the official surfaces checked, not proof that no publication exists. eGazette and the CBIC Tax Information Portal could not be fully inspected.

## Official-source checks

| Official source | Result |
|---|---|
| Income Tax e-Filing | Latest dated Latest News item is 06-Nov-2026 (Notification 141/2026); 03-Nov item is Notification 139/2026. Both official PDFs were opened and identity/date checked. They are already in the manifest. |
| CBIC-GST | Homepage and HSNS advisory index opened. Notification 03/2026-HSNS Cess PDF identifies G.S.R. 381(E), dated 20-May-2026, Second Amendment Rules, effective on Gazette publication. It is already archived in the manifest. |
| GST Council | Press-release catalogue shows 08-Oct-2026 recommendations of the 57th meeting as the latest listed release; recommendations remain nonbinding until implemented through operative instruments. |
| India Code | Official Income-tax Act, 1961 bitstream is accessible. It identifies Act 43 of 1961, enactment 13-Sep-1961 and general commencement 01-Apr-1962, but includes later amendment footnotes through at least Act 7 of 2019. Exact consolidation cutoff is unknown; it is not the original as-enacted text. Existing queue candidate remains rights/status-held. |
| eGazette | Homepage timed out in web retrieval; direct weekly issue PDFs 277905–277907 were inaccessible. These remain issue-level scope-review candidates only. No constituent tax instrument was inferred from the index. |
| CBIC Tax Information Portal | Direct portal timed out. No runner-side test was available. |
| Courts/tribunals | No new official signed tax decision body was verified in this window. SC/HC/ITAT/CESTAT/GSTAT portals were not comprehensively re-tested. |

Official source URLs:  
- https://www.incometax.gov.in/iec/foportal/latest-news  
- https://cbic-gst.gov.in/  
- https://www.gstcouncil.gov.in/press-release  
- https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf  
- https://egazette.gov.in/

## Live repository inventory

- Queue: **941 records / 941 unique IDs**, comprising 365 direct PDF URLs, 83 candidate-PDF URL records (75 candidate-only), and 501 without a direct or candidate PDF URL.
- Manifest: **2,714 records / 2,712 unique IDs**, 2,713 marked downloaded and 1 pending identity verification; **1,819,848,171 declared bytes**.
- Tree: **4,396 entries**, including 2,724 PDF paths.
- PDF crosswalk: 2,457 LFS pointer files (322,010 pointer-text bytes), 2,436 manifest matches, 21 unmatched pointer paths, and 267 ordinary Git PDF blobs (258,143,183 bytes).
- Matched-pointer manifest-declared payload bytes: 1,556,439,188. Detailed media evidence exists for 33 records / 36,369,157 bytes. **No full archive-wide LFS payload rehash was performed.** Pointer text size and manifest-declared payload size are not verified payload bytes.

The queue and manifest blobs were refreshed at the start of this run. Comparison with the previous main head shows no added or removed queue IDs and no changed manifest document records. One existing DGTR Pentaerythritol queue record had only its `direct_pdf_url_reconciled_at_utc` timestamp refreshed.

## Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded`. Their live LFS pointer text OIDs and sizes match the manifest SHA-256 and byte counts:

- Notification 121/2026: 421,278 payload bytes declared; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026: 929,515 payload bytes declared; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Each pointer text is 131 bytes and matches its manifest OID/size. The raw LFS PDF payloads were not re-fetched or rehashed in this run. Neither item was requeued.

## Collector summary and blockers

The latest manifest `last_run_summary` is timestamped 18:39:55 UTC and records 941 queued, 0 attempted, 0 new files, 0 downloaded/archived bytes, 0 download failures, 823 permission skips and 10 item-retry-cooldown skips. The item cooldown hosts are eGazette, NAA and SCI. The legacy `www.incometaxindia.gov.in` manual cooldown remains active until 16-Nov-2026 14:41:03 UTC after 11 HTTP 403 responses; it was not retried.

- Scheduled Actions run #955 (attempt 2): failed; job 132907903210; no visible steps; log retrieval returned 404 BlobNotFound.
- Manual Actions run #956 (attempt 1): failed; job 132914167314; no visible steps; log retrieval returned 404 BlobNotFound.
- The upstream Actions startup cause and runner allocation for these two jobs are not established from available records. No runner-side source reachability or TLS outcome is claimed.

Run links:  
- https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43743106772  
- https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43747578068

The workflow YAML remains configured for hourly execution at `21 * * * *` UTC and performs new-release discovery before historical backfill and media ingestion. The separate hourly automation is enabled with no end date. No TLS verification was disabled.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement chain.
2. Income-tax Act, 2025 original text and amendment/commencement provenance.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014 and the original Finance Act 2010 Gazette binary.
4. Full Income-tax Rules 1962/2026, amendments, corrigenda, forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 amendments and CBIC Rules/circulars/orders.
6. DTAA/TIEA/MoU/protocol texts with effective and commencement dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT tax decisions.
8. Reconcile 21 unmatched PDF pointer paths and perform a full LFS payload rehash.

**Coverage remains incomplete.** No document is described as newly archived in this run.
