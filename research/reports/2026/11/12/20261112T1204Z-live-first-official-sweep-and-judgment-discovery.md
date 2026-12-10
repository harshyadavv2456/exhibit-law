# 12 November 2026 — live-first official-source sweep and tribunal-order discovery

Checked at 2026-11-12 12:04 UTC (17:34 IST). The new-release sweep was performed before historical backfill review.

## Live repository state

- Main at start: `4ba21f8bcddf16d1db2e806102981ba41915cdc2`
- Recursive tree: `5567fdc7ce38929566eab0dfa67d15d0f278b367` (4,336 entries)
- Current blob SHAs:
  - `research/download-queue.json`: `87c0a2f54df97cee25db52b975dab80f7847fc4c` (4,021,141 bytes)
  - `research/download-manifest.json`: `3132fee5e4ea8504dcbe4aca9d32691913f13c26` (5,265,970 bytes)
  - `research/source-registry.json`: `6f6de09419ed7735ab53edbf018a416b391e7c84` (3,524,862 bytes)
  - `research/COVERAGE.md`: `9911b8cabb79fc338ddbb1983bdf21fc548b45de` (592,280 bytes)
  - `research/backfill-plan.md`: `b47093ee5b3495c7c4776c0090839a71fdff0c09` (156,957 bytes)
  - `research/LATEST.md`: `7ca797c1ac8364a2f02ddd141cac610547dad0c5` (29,733 bytes)
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
  - `scripts/ingest_official_pdfs.py`: `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d`
- The connector rejected the 4.0 MB queue, 5.3 MB manifest and 3.5 MB source-registry bodies as too large. Their live blob SHAs and sizes were fetched; the JSON bodies were not fully reparsed.

## New-release discovery

No new binding Indian tax-law publication dated after the 11:16 UTC check was verified in this pass.

- Income Tax e-Filing latest-news still shows Notification 141/2026 (instrument dated 4-Nov-2026; portal listing 6-Nov-2026; effective 1-Apr-2026) and Notification 139/2026 (30-Oct instrument; 3-Nov listing). No later statutory item was visible.
- CBIC Tax Information search results still show the 28-Oct-2026 notification set, including 10/2026-Central Tax (Rate) and corresponding Integrated Tax and UT Tax (Rate) entries. Opening the portal timed out; no newer notification/circular was verified.
- GST Council's latest press-release entry remains the 57th Meeting recommendations dated 8-Oct-2026. These recommendations remain nonbinding until implemented through operative instruments.
- eGazette's visible 12-Nov extraordinary rows concern Railways and the Ministry of Road Transport and Highways. A 10-Nov Ministry of Finance listing (Gazette ID CG-DL-E-10112026-277819) also surfaced, but the official detail/PDF could not be retrieved in this pass; it was not legally classified from its generic index title and was not queued.
- Supreme Court's official latest-judgments panel still shows 6-Nov-2026 as its latest visible judgment date; no new tax judgment was identified there.
- DGTR's two 12-Nov internally grooved copper tube/pipe procedural letters remain the two records already present in the queue from the prior checkpoint. They are trade-remedy procedural notices, not tax legislation or duty-imposition notifications. No duplicate was added and no media was fetched. Their reproduction-permission restriction remains unresolved.

Official catalogues checked:
- https://www.incometax.gov.in/iec/foportal/latest-news
- https://taxinformation.cbic.gov.in/
- https://www.gstcouncil.gov.in/press-release
- https://egazette.gov.in/
- https://www.sci.gov.in/
- https://setu.dgtr.gov.in/Notifications

## Historical judgment-corpus leads — not queued or archived

Two substantive tribunal-order leads dated 11-Nov-2026 surfaced in third-party legal search results. Those results were used only for discovery; neither is an official archive source, and no third-party PDF was copied or queued.

1. **ITAT Delhi — Garima Showbiz Private Limited**, ITA 4813/DEL/2025 and CO 169/DEL/2025, reported as an order dated 11-Nov-2026. The surfaced text concerns reassessment under sections 147/148A and Explanation 3. The official ITAT site currently surfaces 11-Nov pronouncement/cause lists, but no signed order body or direct official PDF URL was resolved. The ITAT site also timed out/returned 502 when opened. Keep as a metadata-only backfill lead; do not archive from the third-party copy.
   - Third-party discovery reference: https://indiankanoon.org/doc/3050732/
   - Official catalogue: https://itat.gov.in/page/whatsnew
   - Official notice board: https://itat.gov.in/judicial/notice_board

2. **CESTAT Chennai — Commissioner of Central Goods & Service Tax v. Lux Industries Limited**, Excise Appeal No. 42394 of 2018, Final Order No. 41177/2026, decision dated 11-Nov-2026. The surfaced order concerns CENVAT credit of service tax on broadcasting services. The official CESTAT final-order search is CAPTCHA-gated and no exact official PDF URL or downloadable order body was resolved. Do not bypass the CAPTCHA and do not archive the third-party copy.
   - Third-party discovery reference: https://indiankanoon.org/doc/39744471/
   - Official final-order detail/search: https://cestat.gov.in/final-order-status and https://cestat.gov.in/final-order-status-all

These are historical/backfill leads, not publications proven to have appeared after the previous successful check. They were not added to the download queue because exact official document URLs and official binary media remain unresolved.

## Queue and manifest checkpoint

Current live queue counters carried from the 11:25:39 UTC integrity metadata:
- 907 records; 907 unique IDs; 0 duplicate IDs.
- 357 direct PDF URLs.
- 58 candidate/alternate URL records; 53 candidate-only.
- 497 records without either URL type.
- Serialized queue: 4,021,141 bytes.

The latest live manifest summary is timestamped 11:26:07 UTC:
- 907 queued; 0 attempted; 907 remaining.
- 0 new files; 0 bytes downloaded; 0 bytes archived.
- 783 permission skips.
The manifest document-record section was unchanged in the latest main commit; its large body could not be fully fetched here. Carried-forward manifest checkpoint: 2,708 records (2,707 downloaded-status; 1 pending identity verification), 2,697 PDF-path records, 1,816,515,074 total declared bytes and 1,811,249,274 PDF-path declared bytes. These are manifest claims, not a fresh full JSON recount.

## PDF and LFS accounting

A fresh recursive-tree count confirms 2,718 PDF paths:
- 2,451 LFS pointer-text PDFs, occupying 321,223 Git-tree bytes (pointer text, not media payload).
- 267 ordinary-Git PDF blobs, occupying 258,143,183 bytes.
- Prior manifest crosswalk identifies 2,430 manifest-tracked LFS pointers declaring 1,553,106,091 payload bytes and 21 unmanifested LFS pointer paths.

No PDF binary was fetched, parsed, identity-matched or added in this pass:
- New verified PDFs: **0**
- Actual LFS payload bytes added: **0**
- Candidate download attempts: **0**
- Candidate download failures: **0 evidenced**, because no candidate retrieval was attempted.

The local `eval/results/integrity.json` snapshot at 11:26:37 UTC is warning-only evidence, not a fresh remote media audit. It reports 2,499 LFS-tracked files, 2,707 manifest documents hash-checked, a local checkout six commits behind GitHub, one on-disk PDF not marked downloaded/verified, one on-disk PDF with no manifest path, and 278 documents absent from the search index. The 2,499 LFS count is not interchangeable with the 2,451 PDF pointer-text count.

## Protected records

Notification 121/2026 and DGIT(Systems) Notification No. 3 of 2026 were not requeued. The last live manifest evidence records:
- Notification 121/2026: 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- Notification 3 of 2026 / Form 98: 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.
Their payloads were not rematerialized in this pass.

## Actions and source blockers

Latest available ingestion workflow run remains [#934](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43150991795), attempt 3:
- Job 131114392039: completed with failure.
- Visible steps: 0.
- Job-log retrieval: 404 `BlobNotFound`.
- No runner allocation, collector execution, source probes, PDF attempts or LFS operations are evidenced.
The workflow file still declares `21 * * * *` UTC; this pass did not pause, disable or modify it.

Latest runner-side source failures recorded in the 11:25:39 UTC portal metadata include handshake timeouts at `cbic-gst.gov.in` and `courier.cbic.gov.in`, plus a GSTAT TLS handshake failure. The earlier eGazette strict-TLS certificate-verification failure remains unresolved. No fresh runner was allocated in this pass, so browser-side results below must not be represented as runner connectivity:
- Income Tax e-Filing and GST Council pages were surfaced successfully by search.
- CBIC Tax Information portal open timed out.
- eGazette detail page timed out.
- Supreme Court homepage opened.
- ITAT pages timed out/returned 502.
- CESTAT final-order search opened but requires CAPTCHA.

No TLS verification was disabled. No source cooldown was bypassed.

## Historical gaps remaining

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Gazette text and commencement history for Income-tax Act, 2025.
3. Finance Acts, Bills and memoranda year-by-year, especially 2009–2014 and the complete Finance Act 2010.
4. Income-tax Rules 1962 and 2026 with amending notifications/corrigenda.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and the CBIC notification/circular/instruction/order series.
6. Indian-notified DTAAs, TIEAs, MoUs and protocols, retaining signed, entry-into-force and effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions; the two 11-Nov tribunal leads above remain official-source unresolved.
8. Annual forms, instructions, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointer paths and 278 search-index gaps.

## Run delta

- New verified binding tax-law publications: **0**
- New substantive official tax judgment/order binaries: **0**
- Historical tribunal-order discovery leads: **2**, metadata-only and not queued
- New queue candidates: **0**
- New verified PDFs: **0**
- Actual LFS payload bytes added: **0**
- Queue/manifest document records: unchanged
- Coverage: incomplete; no subject/year family is declared complete
