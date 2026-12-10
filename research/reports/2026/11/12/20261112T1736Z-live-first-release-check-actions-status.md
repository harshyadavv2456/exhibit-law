# 12 November 2026 — live-first official release check and Actions status

**Checked through:** 2026-11-12 17:36:36 UTC  
**Previous release-sweep checkpoint:** 2026-11-12 17:10:43 UTC  
**Main at start:** `a66ef9c8bbe9dceb7f0da1a9c53c141a4c20a9c9`  
**Tree:** `96330eec301f17e443008828c67fc9028c941dab` (4,344 entries; not truncated)

## Executive delta

- **New binding tax-law publications verified:** 0.
- **New dated official guidance versions verified:** 0.
- **New substantive tax judgment/order bodies verified:** 0.
- **New queue IDs:** 0. The official portal discovery metadata records 50 pages checked, 0 new candidates and 1 existing metadata candidate enriched at 17:33:40 UTC. The enrichment is a DGTR procedural candidate, not a new tax-law instrument or a verified PDF.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0. No PDF download/validation attempt ran in this orchestration.
- **Coverage remains incomplete.** No subject/year catalogue family is declared complete.

## Live main state

Current live blob SHAs:

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `1d95b44776278de3ba9e565d73e3ee75d5279440` |
| `research/download-manifest.json` | `203b546b61b19d7bcfb164eac3d36bc12027b718` |
| `research/source-registry.json` | `6f6de09419ed7735ab53edbf018a416b391e7c84` |
| `research/COVERAGE.md` | `093b911ef4cbb7cee04450c519be0519625c6065` |
| `research/backfill-plan.md` | `cfd88ba57e395d44cfb53a9eddf45738743f7300` |
| `research/LATEST.md` | `7e7658b0820e9fc321d6bf744b4505f55cd7e86f` |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` |

### Queue

- **908 records; 908 unique IDs; 0 duplicate IDs.**
- 358 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 records without any PDF URL.
- Last updated: **17:33:40 UTC**.
- The current queue blob is 4,022,961 bytes. The connector did not return its full JSON body; counts are taken from the live queue-integrity summary and the latest report. The current main commit changed queue timestamps and one existing DGTR URL-reconciliation timestamp, not the document inventory.

### Manifest

- **2,708 records**; 2,706 unique IDs (2 duplicate IDs); 2,707 downloaded-status records; 1 pending identity verification; 2,697 PDF-path records.
- Total declared bytes: **1,816,515,074**.
- PDF-path declared bytes: **1,811,249,274**.
- Structured modern media-verification cohort in the latest reconciled report: **33 records / 36,369,157 recorded actual bytes**.
- Latest summary timestamp: **17:34:09 UTC**; 908 queued, **0 attempted**, 908 remaining. The connector did not return the 5,265,965-byte JSON body. The current commit diff changes timestamps/summary metadata but no document records.
- Manifest byte totals are declarations, not a fresh payload audit.

### Git tree and LFS

- 2,718 PDF paths.
- 2,451 LFS pointer-text blobs, occupying 321,223 Git bytes.
- 267 ordinary-Git PDF blobs, occupying 258,143,183 Git bytes.
- Last reconciled crosswalk: 2,430 manifest-matched pointers declaring 1,553,106,091 payload bytes; 21 pointer paths remain unmanifested.
- Pointer-text sizes are not payload sizes. No complete LFS payload rehash or materialization was performed. **New LFS payload bytes: 0.**

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued. The latest prior pointer crosswalk showed their LFS OIDs/sizes matching their manifest records; this pass did not rematerialize their payloads.

## Official release discovery since 17:10:43 UTC

1. **Income Tax Department:** the official portal still shows Notification 141/2026 (instrument date 4-Nov; portal listing 6-Nov; effective 1-Apr-2026) and Notification 139/2026 (30-Oct; listed 3-Nov). The 27-Oct Seventh Amendment Rules item is a proposal, not enacted Rules. All are already represented. [Latest Updates](https://www.incometax.gov.in/iec/foportal/latest-news).
2. **CBIC:** the official Tax Information search surface still shows the 28-Oct-2026 batch, including 09/2026 and 10/2026 Central Tax (Rate) and corresponding Integrated/UT series. These are existing candidates; no newer instrument identity was found. Direct portal opening returned HTTP 400/timeout. [CBIC Tax Information](https://taxinformation.cbic.gov.in/).
3. **GST Council:** the latest substantive press-release catalogue entry remains the 57th Meeting recommendations dated 8-Oct-2026. Recommendations remain nonbinding until implemented by operative instruments. [Press releases](https://www.gstcouncil.gov.in/press-release).
4. **Supreme Court:** the official listing still shows judgments through 6-Nov. A newly visible order in *Rita Tikku v. State of Haryana*, W.P.(C) 640/2026, is dated 5-Nov and was uploaded 12-Nov at 20:37:27; its listing title does not indicate a tax nexus, and its viewer returned a JavaScript loading shell. It was not queued as a tax decision. The 4-Nov *Arjun Flour Mills v. State of Odisha* judgment (C.A. 8763/1994; Diary 71852/1994) remains an existing high-priority queue lead; GitHub search confirms the candidate already exists. Its official viewer still returns a loading shell, not a verified PDF binary. [Supreme Court](https://www.sci.gov.in/).
5. **ITAT:** the visible 11-Nov uploads are pronouncement/cause lists and administrative notices, not signed individual substantive orders. [ITAT](https://itat.gov.in/).
6. **eGazette:** direct opening timed out. Search/index material did not establish a new Ministry of Finance/Department of Revenue tax instrument identity. The known runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; no TLS bypass was attempted. [eGazette](https://egazette.gov.in/).
7. **High Courts:** current targeted official search surfaces did not yield a new substantive tax judgment/order body after the previous checkpoint. This is not a claim that no such decisions were issued.

No new Bill, enacted Act, amendment, Rule, CBDT/CBIC notification/circular/order, treaty/protocol, dated official guidance version or substantive tax judgment body was verified in this interval.

## Actions and source availability

- Latest visible authoritative workflow run remains [Actions #935](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43221705551), attempt 4: **failure**. Job `131351346597` has **0 steps**; log retrieval returned HTTP 404 `BlobNotFound`. No runner allocation, discovery script execution, download attempt or ingestion is evidenced.
- The workflow file remains on hourly cron `21 * * * *` UTC. Its YAML runs discovery before queue processing and retains verified TLS. No workflow or schedule change was made.
- Browser-side official surfaces that responded: `incometax.gov.in`, `gstcouncil.gov.in`, `sci.gov.in`; the ITAT homepage/search surface was visible. The CBIC search surface returned results but direct opening timed out; eGazette direct opening timed out.
- **No current runner-side host reachability test was possible** because Actions did not reach a step. Previously recorded runner blockers remain: eGazette certificate verification; CBIC/CBIC-GST connection timeouts/handshake failures; GSTAT strict-TLS handshake failures. CESTAT final-order search remains CAPTCHA-gated. No restriction was bypassed.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 original text, amendments and commencement/version history.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Income-tax Rules, 1962 and 2026, including amending notifications and corrigenda.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC Rules, notifications, circulars and orders.
6. Indian-notified DTAA/TIEA texts, MoUs and protocols with effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies, including the unresolved official *Arjun Flour Mills* PDF.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile 21 unmanifested LFS pointer paths, the 278-document search-index gap and the full LFS payload hash audit.

No historical media backfill ran because the Actions runner did not start. No completeness claim is made.
