# Live-first official tax-law release sweep — 13 November 2026, 07:06 UTC

**Window checked:** 13-Nov-2026 05:10:00–07:06:54 UTC.  
**Result:** No newly published in-scope Indian tax-law instrument, substantive tax judgment/order body, or new official guidance candidate was verified. No queue IDs, PDFs, or LFS payload bytes were added.

## New-release discovery and triage

- **eGazette:** the current extraordinary-gazette index now lists Gazette ID `CG-DL-E-13112026-277870`, published 13-Nov-2026, concerning a Ministry of Home Affairs declaration of IRF as an unlawful association. It is not a tax-law publication and was excluded. The 12-Nov entries visible beside it concern BIS, Communications, and Ports, also outside this tax-law scope. The index is discovery evidence only; no Gazette PDF was downloaded or identity-verified. Direct page opening was unavailable in this research pass.
- **Income Tax Department/e-Filing:** the official portal's “Rollout of Forms under Income Tax Rule, 2026” notice points to Notification 22/2026 and the new 2026 forms. This is already represented in the existing corpus; no new dated statutory instrument was found in the checked window. The page's “Latest Updates” list is stale/inconsistent with its “What's New” section, so no publication date was inferred from that listing.
- **CBIC/CBIC-GST:** the Tax Information Portal search surface still shows 28-Oct-2026 Notification 10/2026-Central Tax (Rate), already represented in the queue/archive. Direct opening of the portal timed out. Circulars 265/11/2026-GST and 266/12/2026-GST remain existing candidates, not new discoveries; their official PDF endpoints still have no verified first-page/binary evidence in this pass.
- **ITAT:** the official site's visible “What's New” items include a Mumbai pronouncement list dated 11-Nov-2026 and a Cuttack cause list for 13-Nov-2026. These are listing/scheduling material, not signed substantive decision bodies, and were not classified as judgments.
- **GSTAT:** the official homepage identifies its e-Journal as reporting judgments through 31-Aug-2026. No new substantive GSTAT decision body was verified in this pass.
- **Supreme Court/High Courts:** the targeted official-domain search pass did not surface a newly published tax-relevant decision body with a verifiable official PDF. No third-party mirror was used as archive media.

## Live repository snapshot

- Main commit at start: `ca3fe9677574724f8a0b7f5deee897662329434a`; commit tree: `fb99d1e9f6112f987a3bb748bdb89c137992f4ee` (4,361 entries).
- Live queue blob: `05791a98d0e032c79dd732620588e3e18e0c2d4b`; updated 06:27:57 UTC; **902 unique records, 0 duplicate IDs**. The existing inventory reports 352 direct PDF URLs and 497 candidates without a direct/candidate PDF URL.
- Live manifest blob: `78ce30cc9ede80d6ca7d1f9c9ca7941be6ce4d85`; updated 06:28:26 UTC; **2,714 records / 2,712 unique IDs**: 2,713 status=downloaded and 1 pending identity verification. It declares **1,819,848,171 bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending bytes). It contains 2,703 PDF records, 33 explicit `media_verification.status=verified` records, and 202 `first_page_identity_verified=true` flags. These evidence levels are not interchangeable; the downloaded status alone is not proof of a verified PDF binary.
- Current tree PDF crosswalk: 2,724 PDF paths; 2,457 LFS pointer files (322,010 bytes of pointer text) and 267 ordinary Git PDFs (258,143,183 Git bytes). There are 21 pointer paths not represented in the manifest. The last available pointer crosswalk declared 1,556,439,188 payload bytes across 2,436 manifest-matched pointers; a full LFS payload rehash was not performed in this pass.
- **New verified PDFs: 0. Actual LFS payload bytes added: 0. Collector attempts: 0.**

## Protected records rechecked

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain status=downloaded in the live manifest and are absent from the queue. Their existing manifest media-verification objects identify real PDF signatures and first-page identities. Their current LFS pointer text was fetched and matched the manifest SHA-256 and payload size:

| Record | Actual bytes in manifest evidence | SHA-256 | Current pointer |
|---|---:|---|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | OID and size match |
| DGIT(Systems) Notification 3/2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | OID and size match |

The binaries were not re-materialized in this pass; the existing verified media evidence and current pointer metadata were checked. Neither item was requeued.

## Actions/workflow status

The retry of Actions run [#938](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43348226656) reached attempt 3 and again concluded **failure before visible steps**. The jobs endpoint returned an empty step list; fetching the job log returned 404 `BlobNotFound`. Therefore the collector did not execute, there were no runner-side source probes, no download attempts, and no post-run ingestion. A successful retry-request response is not a successful workflow run.

Workflow file SHA at start: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Its scheduled workflow cron remains `21 * * * *` UTC and its discovery steps precede queue processing.

## Source reachability and exact limitations

These are web-research observations, **not runner connectivity tests**:

- `egazette.gov.in`: search index returned the current 13-Nov Gazette listing; direct page opening was unavailable, and no binary was fetched. The previously recorded GitHub Actions TLS certificate-verification failure remains unresolved; verification was not disabled.
- `www.incometax.gov.in`: official portal search/open returned page content, but the dated “Latest Updates” panel is stale and no new instrument was verified. This does not establish runner connectivity.
- `taxinformation.cbic.gov.in`: search index surfaced the 28-Oct item; direct open timed out. Prior runner issuer-chain TLS failure/502 remains the last runner observation.
- `itat.gov.in`: search result surfaced list material; direct open timed out. No runner probe occurred.
- `gstat.gov.in`: homepage responded and showed the e-Journal coverage statement; the prior runner strict-TLS failure was not re-tested.
- No current runner-side host can be labelled working or newly failed because Actions never reached a step.

## Highest-value historical gaps still open

1. Original as-enacted Income-tax Act, 1961 (Act 43 of 1961) Gazette text and amendment/commencement history.
2. Finance Act 2010 (Act 14 of 2010) original text and the 2009–2014 annual Finance Act/Bill/memorandum series.
3. Complete Income-tax Rules 1962 and 2026 versions, amendment notifications, corrigenda, forms, instructions, schemas, and validation rules.
4. Consolidated CGST/IGST/UTGST/Compensation Acts and complete post-2017 amendment chains.
5. DTAA/TIEA/MoU/protocol version history and commencement/effective dates.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies; cause lists and pronouncement lists remain discovery-only.
7. Annual forms/schema/validation materials, 278 last-known search-index gaps, 21 unmanifested LFS pointer paths, and the one manifest record pending identity verification.

The official India Code PDF route for the 1961 Act remains a **partial amended extract**, not the original as-enacted Act or a complete current consolidation: the web-extracted 200-page document ends mid-section 35AD, carries a Department verification caveat, and contains later amendment footnotes (including Act 7 of 2019). Exact consolidation cutoff and reproduction terms remain unresolved. It is already represented as a separate pending candidate and was not duplicated or treated as archived.

**Coverage remains incomplete.** No repository media or queue mutation was made. The next scheduled workflow run remains the authoritative opportunity for runner-side discovery and ingestion once the pre-step Actions failure clears.
