# Live-first official-source and media reconciliation — 2 November 2026, 15:40 IST

Checked at **2026-11-02T10:10:58Z**. Main at start: `29cc100f2358cdaf54b319a76d3ee5b4f0b50816`.

## 1. New-release discovery first

- New primary-verified tax-law publications: **0**.
- New tax-law queue IDs: **0**.
- New verified PDF binaries: **0**.
- Actual new LFS bytes: **0**.
- Live queue: **313 unique candidates**, zero duplicate IDs.

### eGazette

- Official Recent Uploads Category 5 listing now shows weekly issue **CG-DL-W-02112026-277581** with issue date **24-Oct-2026** and publication date **02-Nov-2026**. It is a multi-ministry/multi-subject issue. Its contents and tax relevance remain unreviewed; no direct PDF URL was resolved. It is recorded in `source-registry.json` as a scope-review lead only, not as a tax-law queue candidate.
- The same official listing identifies **CG-DL-E-27102026-277451** as the CGST Rules/e-invoice Gazette issue, issue date **26-Oct-2026**, publication date **27-Oct-2026**. The parent is already queued with the exact official URL `https://egazette.gov.in/WriteReadData/2026/277451.pdf`; direct retrieval timed out and the runner skipped it under its per-item retry cooldown. Existing child leads for Notifications **04/2026-Central Tax / G.S.R. 918(E)** and **05/2026-Central Tax / G.S.R. 919(E)** remain secondary-only. Neither constituent is promoted to primary-verified identity or operative/effective-date metadata.
- Gazette **277574** (Ministry of Finance / Department of Revenue; Sea Cargo Manifest and Transshipment regulations, 01-Nov listing) remains queued as a listing-only Customs lead. Its title is truncated and the direct PDF URL/instrument identity remain unresolved; no numeric URL was guessed.
- Gazette **277575** (Viksit Bharat G RAM G grievance-redressal rules) and the 2-Nov Drugs Rules draft entry are outside the tax-law scope. Other 2-Nov transport/land/social-justice entries did not establish tax relevance.
- **Gazette 277559 is not catalogue-only and is not in the live queue:** the manifest records it as downloaded and the current LFS pointer matches. Its issue-level identity is verified; its constituent Notifications 55/2026 and 56/2026 remain unmapped.

### Income Tax Department

The official e-Filing homepage's 27-Oct card uses the word “proposed” for the Seventh Amendment Rules/Rule 281A/Form 173A. Its linked official PDF is a final Gazette notification: page 1 shows **New Delhi, 19-Oct-2026**, **G.S.R. 901(E)** and the Income-tax (Seventh Amendment) Rules, 2026. Rule 1(2) makes it effective on Gazette publication. The live manifest already records Notification 137/2026 as downloaded, publication/effective date **19-Oct-2026**, **2,070,763 bytes**, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`. No duplicate or new instrument was created.

### CBIC / courts / tribunals

- CBIC's official Tax Information index continues to show the already-queued 28-Oct notification series. Direct retrieval timed out; reproduction permission remains unresolved.
- GST Council's latest identified press release remains the 57th-meeting recommendations of 08-Oct-2026; recommendations remain nonbinding until implemented by operative instruments.
- No new substantive Supreme Court, High Court, ITAT, CESTAT or GSTAT judgment PDF was verified in this pass. ITAT 30-Oct/02-Nov uploads are procedural lists, not individual decision binaries.

## 2. Live repository and archive reconciliation

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending manifest records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Queue candidates / unique IDs | 313 / 313 |
| Duplicate queue IDs | 0 |

Manifest last updated: `2026-11-02T09:43:35Z`. Its latest stored collector summary is `2026-11-02T09:43:35Z`: 0 attempts, 0 new files, 0 downloaded/archived bytes and 0 failures; 245 permission skips and 9 per-item retry-cooldown skips.

Fresh recursive main-tree audit at 10:10:58Z:

- 4,049 entries; 2,712 PDF paths; tree not truncated.
- 0 manifest PDF paths missing from the tree.
- 20 extra sample/fixture PDFs; 0 unmanifested non-sample PDFs.

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), with 821,868 declared bytes and unresolved first-page identity. It is not counted as verified.

## 3. Actual PDF media versus LFS pointers

Fresh GitHub-tree pointer reads were compared with the live manifest for four protected/existing documents:

| Document | Actual payload bytes | Manifest SHA-256 | LFS pointer file size | OID/size match |
|---|---:|---|---:|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 131 B | Yes |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 131 B | Yes |
| CBDT Notification 137/2026 | 2,070,763 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` | 132 B | Yes |
| Gazette 277559 | 1,294,625 | `71b19ae6e81b2f077d3b89ebdd40c8be45be7d69eac0bc8fa7a46c2675024572` | 132 B | Yes |

The 131/132-byte values are Git LFS pointer-file sizes, not PDF payload sizes. These were pointer checks; the underlying payloads were not re-downloaded in this pass. The manifest's media-verification records for these objects were last materialized/verified at **2026-11-01T23:17:11Z**.

For Gazette 277559, the manifest records `%PDF-`, the official final URL `https://egazette.gov.in/WriteReadData/2026/277559.pdf`, parsed first-page identity “Gazette ID 277559 — Central Excise Notifications”, 1,294,625 actual bytes, matching SHA-256 and matching LFS OID/size. This verifies the **Gazette issue**, not the two reported constituent notifications. Notifications 55/2026 and 56/2026 remain separately unverified.

## 4. Actions run and source cooldowns

Latest inspected repository run: [Actions #636](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41421877422), event `workflow_dispatch`, conclusion success.

- Download attempts: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Failed download attempts: **0**.
- Permission skips: **245**.
- Per-item retry-cooldown skips: **9** (eGazette).
- Priority LFS audit: **30 PDFs verified**, 0 media/first-page failures, 2 constituent mappings pending, 1 explicit recheck pending.

The run's portal-discovery summary records **one** manual source-cooldown skip for `www.incometaxindia.gov.in`; the manifest/POST-RUN summary reports zero manual cooldown skips while listing the cooldown hosts. This is a reporting undercount between the crawler-level summary and collector summary, not a download failure. The portal summary records 7 index failures: four GSTAT TLS handshake failures and three DGTR timeouts.

Active manual cooldowns: `www.incometaxindia.gov.in` through **2026-11-02T19:42:39Z** (11 prior HTTP 403s) and `www.mea.gov.in` through **2026-11-02T23:30:05Z** (HTTP 403). Nine eGazette item retries remain on cooldown until approximately **2026-11-03T03:47:11Z–03:47:31Z**. These were not retried early.

The latest observed scheduled Actions run is **#630** (02:33:52Z); #636 is manual. Workflow YAML still declares cron `21 * * * *` UTC. The GitHub workflow enabled-state flag is not exposed by the available authenticated interface, so it is not certified here. The separate NeuroTrom hourly automation is enabled with no end date.

## 5. Highest-value historical gaps

- Original/as-enacted Income-tax Act 1961 and complete amendment chain; the current consolidated India Code text must remain a separate version.
- Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments/corrigenda.
- Year-wise Finance Acts, Bills and explanatory memoranda.
- Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC instruments.
- DTAA/TIEA treaties and protocols.
- Annual forms, instructions, FAQs, schemas and validation rules.
- Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, including GSTAT E-Journal indexing.
- 278 archived-but-unindexed documents; 2,488 tracked LFS objects, only 80 hash-checked, full hash audit incomplete.

No subject/year catalogue is declared complete.

## 6. Next actions

1. Keep new-release discovery first on every run; inspect weekly Gazette 277581 through an authorized official route before deciding whether any tax instruments exist.
2. Retry Gazette 277451 only after its recorded cooldown; map Notifications 04/2026 and 05/2026 from the actual official PDF, not secondary transcription.
3. Resolve 277574's exact official PDF/title through the eGazette listing or an exact alternate official government source.
4. Map Notifications 55/2026 and 56/2026 to pages in already archived Gazette 277559; do not re-download the issue merely to repeat its verified first-page check.
5. Resolve the 278-document search-index gap and continue the full LFS hash audit.
6. Preserve TLS verification and all source/rights holds; do not requeue Notifications 121/2026 or 3 of 2026.

**Repository writes in this research pass:** source registry and research checkpoint documents only. The live queue and download manifest were intentionally left unchanged because no new tax-law instrument or PDF was verified.
