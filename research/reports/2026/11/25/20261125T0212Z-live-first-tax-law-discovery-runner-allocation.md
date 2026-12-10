# NeuroTrom — live-first official tax-law discovery report

**Checked:** 25 November 2026, approximately 07:40 IST / 02:10–02:12 UTC  
**Discovery window:** after the 24-Nov-2026 13:40 UTC official-source sweep through this check  
**Priority:** new official releases first; historical backfill secondary.

## Executive delta

- **Newly verified official tax-law instruments in this interval: 0.**
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. New queue IDs confirmed: 0. Manifest records added: 0.**
- The official eGazette recent-upload listing continues to expose the already-staged 24-Nov Gazette candidates CG-DL-E-24112026-278150 (Income-tax Act, 2025 section 536 savings-notification title) and CG-DL-E-24112026-278152 (“Tariff Value Notification”). The repository's prior discovery report says each is already present exactly once in the unclassified discovery index. Their exact instrument identities and PDF binaries remain unverified; queue insertion is not confirmed.
- Gazette 278148 remains a **secondary-only lead**. New secondary search results describe a possible Notification 152/2026 / S.O. 6349(E) under Schedule III, Table serial 36 read with section 11 of the Income-tax Act, 2025. No matching official Gazette listing or official PDF was verified, so it was not promoted, queued or archived.
- The official Income Tax Department PDF page for Notification 149/2026 / S.O. 6323(E), dated 20-Nov-2026, remains available and text-parsed. It is an existing Gazette 278096 candidate, not a new publication in this interval; no raw PDF binary was validated here.
- The official Supreme Court Latest Orders page continues to list the 23-Nov-2026 order in *The Deputy Commissioner of Income Tax, Circle 3(4), Mumbai v. Shell India Markets Private Limited*, SLP(C) 41087/2026, Diary 43531/2026. The official viewer resolves to an HTML shell with a loading state; no signed order body or PDF binary was exposed. This record was already captured in the 24-Nov discovery report.
- No new signed substantive tax judgment/order body was verified from the surfaced ITAT, CESTAT, GSTAT or High Court results. ITAT's 25-Nov items were revised cause lists / part-heard lists, not decisions. GST Council's latest surfaced press release remains the 57th Meeting recommendations dated 08-Oct-2026; recommendations are nonbinding until implemented by operative instruments.
- The authoritative Actions run #1015 was retried once after its pre-step failure. Attempt 4 also failed before runner allocation: runner_id=0, no runner name, zero steps, and log retrieval returned 404 BlobNotFound. The collector did not start. This is an Actions runner-startup failure; its precise infrastructure cause is unavailable. No runner-side source tests or document download attempts occurred.
- The hourly workflow YAML still declares cron 21 * * * * UTC, discovery before ingestion and strict TLS. No workflow schedule or TLS setting was changed.

## Official-source findings

### Gazette / CBDT / CBIC

The official eGazette recent-upload listing search result shows 24-Nov-2026 records including Gazette IDs 278150 and 278152. The direct PDF URLs for both IDs were inaccessible through the web reader. The official listing titles are metadata only and do not establish the complete notification number, operative text, effective date or PDF identity.

Secondary-only leads (not used for legal classification or archival):
- Gazette 278150 may correspond to CBDT Notification 151/2026 / S.O. 6350(E), dated 23-Nov-2026, concerning Regional Air Connectivity Fund Trust under the Income-tax Act, 1961 savings provisions. No official binary was verified.
- Gazette 278152 may correspond to CBIC Notification 96/2026-Customs (N.T.) / S.O. 6366(E), dated 23-Nov-2026, with tariff values effective 24-Nov-2026. The official CBIC Tax Information Portal search surface still displayed 28-Oct-2026 as its latest visible update; the reported exact PDF URL timed out in the web reader.
- Gazette 278148 may correspond to Notification 152/2026 / S.O. 6349(E), dated 23-Nov-2026, concerning Regional Air Connectivity Fund Trust under the Income-tax Act, 2025. This remains third-party-only and has no verified matching official Gazette listing or official PDF.

### Income Tax Department

The official Income Tax Department PDF page for Notification 149/2026 / S.O. 6323(E) identifies the Telangana Building & Other Construction Workers Welfare Board and deemed applicability for AY 2024-25 to AY 2026-27. It is an existing candidate for Gazette 278096, already represented in prior repository evidence. Its official PDF text was parsed, but this check did not obtain raw binary bytes, %PDF- signature, byte count or SHA-256.

### Supreme Court and tribunals

- Supreme Court official Latest Orders page responded and listed the Shell India Markets order dated 23-Nov-2026. Its linked viewer URL was reachable but exposed only a loading shell, not the order text or PDF.
- ITAT official homepage responded and showed 25-Nov revised cause lists / part-heard lists. These are not substantive orders.
- GST Council official press-release catalogue responded; latest surfaced substantive meeting material is the 57th Meeting recommendations dated 08-Oct-2026 (nonbinding until implemented).
- No new substantive CESTAT/GSTAT/High Court decision body was independently verified from official sources in this interval.

Web-reader reachability is not a runner-side network test. Because the Actions job never allocated a runner, the runner-working and runner-failed host lists remain **unknown**, not inferred from web-reader results.

## Live repository state at check start

Main SHA: 702e6c2a7e641e884efa5042a4ea6ff8b759ae09.

| Path | Live blob SHA | Bytes |
|---|---|---:|
| research/download-queue.json | b9a1c4519618373d9d3a99e660603f16ebf1cdde | 3,988,111 |
| research/download-manifest.json | 5a430f0357cffd7fc773a3e4df1f08ffd103b866 | 5,310,878 |
| research/source-registry.json | 7b164880eb5a55d87ef77d8dd49fad4a789867f4 | 3,558,710 |
| research/COVERAGE.md | 7739372b8544a59f7a57ea689605226fbd02849f | 846,943 |
| research/backfill-plan.md | 735044c3819efac55b4c53acf666f5675be4bead | 343,177 |
| research/LATEST.md | 18050a24728590b076138fc71943d708fb9f063d | 397,666 |
| .github/workflows/ingest-official-pdfs.yml | 0739c35bcdef02cc511fc8e47218dba91e8b0df8 | 19,260 |

The oversized queue and manifest could not be freshly parsed by the connected file reader (full-file and line-range reads returned empty content). Their blobs are unchanged from the last parsed snapshot:
- Queue last-parsed snapshot: **1,038 unique IDs**.
- Manifest last-parsed snapshot: **2,716 records / 2,714 unique IDs / 2 duplicates; 2,715 downloaded-status / 1 pending; 1,820,669,294 manifest-declared bytes**.
These are last-parsed counts and manifest claims, not fresh LFS payload verification. The current queue size is known; its current exact item count is not.

### Protected notifications

The live LFS pointer files were fetched again:
- Notification 121/2026: pointer blob cd61e18ad863141661ab7238091f61e42a061fd5; OID/SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; pointer size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026: pointer blob 3bc7db17bcd420a878545d2899ceeaee2df54d09; OID/SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; pointer size 929,515 bytes.

Prior repository reports record both as downloaded and media-verified. The manifest's full contents could not be freshly parsed and the underlying LFS payloads were not re-downloaded in this check. Neither protected item was requeued.

## Actions status

- Workflow: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45490120914
- Attempt 4 job: 138926774989
- Attempt 4 started 25-Nov-2026 02:12:08 UTC and failed at 02:12:11 UTC.
- Job fields: runner_id=0, runner_name="", steps=[].
- Authorized job-log retrieval: 404 BlobNotFound.
- Collector attempts: **0 observed**. Document-level retrieval failures: **not measurable**, because the collector step never ran.
- The workflow remains configured for hourly cron 21 * * * * UTC, with strict TLS and discovery-before-ingestion. No schedule or TLS change was made.

## Historical backfill

No historical catalogue family was reconciled and no historical PDF was verified or added in this interval. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement chain.
2. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962) and all amendments/corrigenda.
3. Year-wise Finance Acts, Finance Bills and memoranda, especially 2009–2014 and original Finance Act 2010.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, transition and amendment history.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 CBIC Rules/notifications/circulars/orders and state GST instruments.
6. Treaty / DTAA / TIEA / MoU texts, protocols and entry-into-force/effective-date versions.
7. Signed substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointer paths, duplicate manifest IDs and unindexed archive PDFs.

Coverage remains incomplete. No subject/year family is declared complete. COVERAGE.md and backfill-plan.md were not changed because this check reconciled no catalogue family and a no-change append would be cosmetic. The oversized manifest and queue were left untouched; no alternative write route was used.
