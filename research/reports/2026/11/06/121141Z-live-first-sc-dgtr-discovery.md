# Live-first official release discovery — 6 November 2026, 17:41 IST

**Checked:** 2026-11-06 17:41:41 IST (2026-11-06T12:11:41Z)  
**Discovery window:** 2026-11-06T11:34:00Z–2026-11-06T12:11:41Z  
**Main SHA at start:** f96e88cf260453e1cb853cbc55bbe6ae3f03c128  
**Main SHA after queue update:** bb7bb0a2d774473abf21427e94bfd2c3c5aed4c1  
**Queue blob SHA before update:** 2f104660d18155039e60dc3c317d22a7c18df4ba  
**Queue blob SHA after update:** 6492c93cb3ac774280bbd1086b39038dbfbaebca  
**Manifest blob SHA (unchanged):** 73515a491f7d790731a043b1738340c1dfa4c475  
**Workflow blob SHA:** af2cc2dcef11e9cbecd332df238a211e47ec56ac

## Executive result

- **New official metadata candidates queued:** 9 (8 Supreme Court income-tax/customs order listings; 1 DGTR procedural extension).
- **New enacted Acts/Finance Acts/CBDT/CBIC statutory instruments:** 0.
- **New substantive tax judgments verified:** 0; order bodies remain unavailable.
- **New historical catalogue candidates:** 0.
- **New verified PDFs:** 0.
- **Actual new Git LFS payload bytes:** 0.
- **Binary download attempts by this discovery pass:** 0; retrieval/validation failures in this pass: 0.
- The queue was updated idempotently; the manifest was left unchanged because no PDF binary passed validation.

## 1. Official-source discovery

### Supreme Court of India — Latest Orders

The official Latest Orders page showed eight new tax/customs-related order listings uploaded between 16:53:28 and 17:14:20 IST on 6 November 2026. All eight were added as metadata-only candidates:

| Case | Diary no. | Order date | Uploaded (IST) |
|---|---|---:|---:|
| Deputy Commissioner of Income Tax v. Daiwa Portfolio Advisory (India) Pvt. Ltd. | 7715/2025 | 06-Nov-2026 | 17:14:20 |
| Commissioner of Customs v. M/s Sindhu Lakshmi Impex | 40289/2025 | 06-Nov-2026 | 17:01:03 |
| PCIT 4 v. M/s Cholamandalam MS General Insurance Co. Ltd. | 21533/2026 | 04-Nov-2026 | 16:59:59 |
| Commissioner of Customs, Central Excise and Service Tax v. M/s Savita Oil Technologies Ltd. | 29357/2022 | 04-Nov-2026 | 16:59:49 |
| M/s HP India Sales Pvt. Ltd. v. Commissioner of Customs, Bangalore | 53009/2026 | 04-Nov-2026 | 16:59:39 |
| Commissioner of Customs (Port) v. M/s A.S. Chattha Exim Pvt. Ltd. | 62586/2026 | 06-Nov-2026 | 16:58:55 |
| PCIT 20 v. Sunil Babulal Doshi | 63566/2026 | 06-Nov-2026 | 16:53:56 |
| M/s MLA Metals v. Principal Commissioner of Customs (Import) | 57368/2026 | 06-Nov-2026 | 16:53:28 |

The Daiwa and Sindhu viewer URLs were opened; both returned the Supreme Court HTML shell with a loading state, not an order PDF. The other six entries remain verified from the official listing only. No holding, outcome, effective date or substantive legal issue is inferred from a title. All eight queue records have blank pdf_url, document_identity_verified=false and media_archived=false.

Already-queued cases rechecked, not duplicated:
- S.Gugan v. Commissioner of Customs — Diary 8241/2026, uploaded 16:29:12 IST.
- ITO Ward 1, Eluru v. Bala Sreenivasa Rao Somisetty — Diary 65781/2026, uploaded 16:23:49 IST.
- PCIT Valsad v. Maheshwari Logistics Ltd. — Diary 35116/2026, uploaded 16:06:42 IST.

Official source: https://www.sci.gov.in/latest-orders/

### DGTR / SETU

The official SETU Notifications table lists, at row 2, an **Extension for filing Questionnaire responses** in the Pentaerythritol anti-dumping investigation, case AD/OI/062/2026, published 06-11-2026. This is a procedural deadline notice, not a duty notification. It was added to the queue with no pdf_url because the listing did not expose an exact PDF link. DGTR's published website policy requires prior email permission before reproduction; media remains held.

Already queued:
- Pentaerythritol PUC/PCN methodology, published 04-Nov-2026.
- Copolymer Polyol PUC/PCN methodology, published 02-Nov-2026.
- Aluminium Wire oral-hearing notice, published 06-Nov-2026.
- Ceramic Tablewares PUC/PCN methodology, published 06-Nov-2026.

Future-dated SETU rows for 7, 8 and 12 November were not treated as already published.

Official source: https://www.setu.dgtr.gov.in/Notifications  
DGTR policy: https://dgtr.gov.in/en/website-policy

### Income Tax, CBIC, GST Council, Gazette and India Code

- Income Tax e-Filing Latest Updates currently shows 03-Nov-2026 (Notification 139/2026 / Eighth Amendment Rules) and the 27-Oct proposal for the Seventh Amendment Rules. No newer item was identified on that index in this window.
- Notification 141/2026 remains queued from the earlier official release; raw runner binary validation remains cooldown-gated until 2026-11-07T08:46:29Z.
- The direct CBIC Tax Information Portal web fetch timed out; its last visible dated batch remains 28-Oct-2026.
- GST Council press-release index still lists 08-Oct-2026 as its latest release.
- Weekly Gazette issue CG-DL-W-06112026-277718 was already queued at 11:40:49Z as an issue-level scope-review candidate. Its constituent instruments are not yet identified; no tax-law classification is inferred.
- No new enacted Act or amendment candidate was verified from India Code in this window.

## 2. Live repository state

### Manifest (unchanged)
- Records: 2706
- Downloaded: 2705
- Pending: 1
- Manifest-declared bytes: 1815976514
- Downloaded-record declared bytes: 1815154646
- Pending declared bytes: 821868
- Pending item: egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate (821868 bytes; pending_identity_verification)

The manifest last_run_summary is timestamped 2026-11-06T11:44:34Z; it reports 450 queued entries, 0 attempts, 0 new files, 0 archived bytes and 0 failures. That summary predates the current queue and is retained as a last-run snapshot, not rewritten.

### Queue (updated)
- Records / unique IDs: 463 / 463
- Duplicates: 0
- Direct PDF URLs: 302
- Candidate-only URLs: 12
- No PDF URL: 149
- Queue UTF-8 bytes: 1767827
- Queue Unicode code points: 1766193
- New IDs in this pass: 9
- Removed IDs: 0

### Protected records
- Notification 121/2026: downloaded; 421278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f.
- DGIT(Systems) Notification 3 of 2026 / Form 98: downloaded; 929515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15.
- Notification 139/2026: downloaded; 320031 bytes; SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a.
- Notification 141/2026: not in manifest; queue record present; not requeued.

## 3. Actions, LFS and source health

Latest verifiable Actions run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42203861672 (run #766; event push; conclusion success; 10:35:39Z–10:47:42Z).

Actual run #766 metrics:
- 50 source pages checked; 35 responded; 15 index failures.
- Download attempts 0; download failures 0; new verified PDFs 0; new LFS bytes 0.
- 359 permission skips; 10 per-item cooldown skips.
- 31 existing priority LFS objects reverified, totalling 35,470,260 existing payload bytes (not new ingestion).
- Four GSTAT strict-TLS certificate-chain failures; eleven DGTR node timeouts.
- eGazette listing worked with strict TLS in that runner, with zero new candidates and three already-queued skips.

Current web checks in this pass: Income Tax e-Filing, DGTR, SETU, Supreme Court and GST Council responded. Web fetches for taxinformation.cbic.gov.in and egazette.gov.in timed out. These web observations do not establish runner reachability. No newer workflow-run list was available from the connected private-repository actions; no later run is asserted.

The workflow file (af2cc2dcef11e9cbecd332df238a211e47ec56ac) still declares hourly cron 21 * * * * UTC and workflow_dispatch. It runs eGazette, official portal and Supreme Court discovery before the ingest step. The workflow enabled-state API flag was not directly verified. The separate hourly automation was directly verified enabled with no end date.

## 4. Historical backfill

No historical candidate or PDF was added in this pass. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially missing or rights-held 2009–2013 material.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.
9. Full LFS payload/hash/path-to-manifest reconciliation.

Coverage remains incomplete. No catalogue/year family is declared complete.

## 5. Read limitations

The connected private-repository GitHub actions expose branch/commit and file/blob reads but no recursive tree-read action in this pass. Main and the target blobs were re-fetched; no current tree SHA or entry count is asserted. The last reported tree snapshot (4,167 entries / 2,715 PDF paths) was not revalidated here.

## 6. Repository changes

- Updated `research/download-queue.json` with nine metadata-only candidates.
- Updated `research/LATEST.md`, `research/COVERAGE.md` and `research/backfill-plan.md`.
- Added this run report.
- `research/download-manifest.json`, workflow YAML and all PDF/LFS objects were left unchanged.
- No binary media was downloaded or pushed.

Main SHA at start: f96e88cf260453e1cb853cbc55bbe6ae3f03c128. Queue update commit: bb7bb0a2d774473abf21427e94bfd2c3c5aed4c1. Documentation/report commits are recorded in Git history; final main SHA is returned in the run result.
