# Hourly live-first tax-law collector report — 29 November 2026, 20:40 IST / 15:10 UTC

## Live repository state

- Fetched live `main` ref before the metadata write: commit `f62ec77e7cc79cfb5bc8faa54d739c482f5a3287`; tree `65fc94cd37e072030f1f1689f191a66759b67f1f`.
- Re-fetched `research/download-queue.json` and `research/download-manifest.json`: blob SHAs remain `b9a1c4519618373d9d3a99e660603f16ebf1cdde` and `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Their large bodies returned empty through the authorized GitHub connector, so no complete membership/content parse was possible.
- Last reconciled snapshot, carried forward (not a fresh parse): queue **1,038 records**; manifest **2,716 records / 2,714 unique / 2 duplicate**, 2,715 downloaded-status, 33 with explicit `media_verification.status=verified`; manifest-declared bytes **1,820,669,294** (document-ID deduplicated snapshot **1,820,170,606**). These are manifest claims, not a current actual-LFS payload audit.
- New metadata-only candidate shard commit: `44ef5caa85f868298dcfa37106bc2dc3d148d407`. Canonical queue and manifest were not modified.

## New-release discovery

- **One newly surfaced high-value official publication candidate:** DGTR Final Findings—remand proceedings in the anti-dumping investigation concerning Semi-Finished Ophthalmic Lenses from China PR. DGTR official What's New lists it dated **20-Nov-2026**; the official case catalogue lists it as item 15. Gazette ID **CG-DL-E-28112026-278266** was listed **28-Nov-2026**.
- Official DGTR PDF text indexing identifies Case IDs **AD/AA/001/2026 and AD/AA/002/2026**, original case **AD(OI)-06/2021**, and remand proceedings pursuant to CESTAT Final Orders 50782/2026 and 50783–50793/2026 dated 27-Apr-2026. Official PDF locator: https://dgtr.gov.in/sites/default/files/2026-11/NCV%20English_Semi%20Finished%20Opthalmic%20Lenses.pdf. Official Gazette PDF candidate: https://egazette.gov.in/WriteReadData/2026/278266.pdf.
- Candidate ID `dgtr-final-findings-remand-semi-finished-ophthalmic-lenses-china-2026-11-20` staged in [metadata shard](../download-queue-addenda/2026-11-29T1510Z-dgtr-ophthalmic-lenses-remand-final-findings.json). This is not claimed to be in the canonical queue.
- DGTR reproduction permission is required by the website policy and not recorded as granted. No raw PDF binary was downloaded or validated; candidate remains pending permission, binary signature, raw first-page identity, size, SHA-256 and LFS verification.
- Previously staged Gazette items 278172/278173 (CBIC corrigendum and Notification 08/2026-Central Tax, effective 1-Dec-2026), and 278237/278238/278212/278190 were cross-checked, not counted as newly discovered distinct publications in this run. They remain metadata candidates until canonical queue membership and media state can be reconciled.

## Media and Actions

- Newly verified PDF binaries: **0**.
- New manifest records confirmed: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download/identity attempts executed: **0**; no runner steps executed. This is not a zero-failure ingestion result—Actions failed before the collector started.
- Re-ran failed job for [Actions run #1032](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46253025381), attempt **3**. It failed in approximately 3 seconds with no workflow steps. Job log retrieval returned Azure `BlobNotFound` (404); no collector or LFS activity is evidenced. The scheduled workflow remains configured.

## Source reachability and blockers

- **Official DGTR listing and PDF text:** searchable/indexed successfully; case catalogue confirms the publication identity and date.
- **Official eGazette listing and PDF text for recent releases:** indexed successfully; exact PDF locator surfaced. The PDF reader timed out for some direct eGazette requests. Historical runner-side `egazette.gov.in` TLS certificate verification failure remains unresolved; TLS was not weakened.
- **GitHub Actions runner:** unavailable before runner assignment in this attempt, so host reachability from runner was not tested.
- **Canonical queue/manifest:** large JSON content unavailable through the authorized connector; no unsafe replacement was attempted.

## Historical backfill

Catalogue families reconciled this run: **0**; historical coverage remains incomplete. Highest-value gaps remain:
1. Income-tax Act 1961 and Rules 1962 original texts and amendment/commencement chain; year-wise Finance Acts, Bills and memoranda.
2. Income-tax Act 2025 / Rules 2026 transition, forms, instructions, FAQs, schemas and validation rules.
3. CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC rules, notifications, circulars, orders and corrigenda.
4. Treaty/protocol/TIEA versions and entry-into-force/effective dates.
5. Signed substantive SC/HC/ITAT/CESTAT/GSTAT judgments/orders; reconciliation of manifest records against actual LFS objects and missing/unmanifested pointers.

No coverage-completion claim is made.
