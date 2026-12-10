# Official-release discovery and integrity audit — 2 November 2026, 05:42 IST

## Executive delta

- Official new tax-law instruments primary-verified: **0**.
- New official catalogue-only candidate added: **1**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Queue: **305 → 306** unique candidates.
- Manifest document counts: carried forward from the last fully parsed checkpoint; see provenance below.
- Main at start: `0615f9c75428d1d389e4afbad5f31eddea44d1ef`; root tree: `b660c4b829a9d9f7aef3d5fa27dab71321573031`.

## 1. New official Gazette listing

The official eGazette home page's “Recent Extra Ordinary Gazettes” table shows:

- Ministry: Ministry of Finance.
- Subject fragment: “The Sea Cargo Manifest and Transshipment Four...”
- Publication date: 01-Nov-2026.
- Gazette ID: `CG-DL-E-01112026-277574`.
- Displayed size: 0.63 MB (catalogue label only, not a measured PDF size).

Official source: https://egazette.gov.in/

The listing title is truncated. The direct official download URL was not exposed in the indexed row or resolved by the page retrieval attempt. No PDF URL was guessed. The candidate is added as a listing-only, recent-release queue item with `pdf_url` blank, `official_listing_verified=true`, `instrument_identity_verified=false`, `direct_pdf_binary_verified=false`, and issue/effective dates blank.

A secondary source reports “Fourth Amendment Regulations”, Notification 90/2026-Customs (N.T.) and G.S.R. 965(E), but those details are not adopted as legal metadata. Secondary lead: https://www.gazettetracker.com/g/CG-DL-E-01112026-277574

Next action: resolve the exact download target using the official eGazette directory/listing controls, then retrieve with strict TLS and verify the PDF signature, first-page identity, full-text instrument, final URL, actual bytes, SHA-256 and matching LFS pointer.

## 2. Other current official-source checks

- Income Tax e-Filing: latest visible dated update is 27-Oct-2026. The Seventh Amendment Rules / Rule 281A / Form 173A item is already represented by Notification 137/2026 and Gazette 277288; no newer dated publication was found. https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC: Tax Information Portal surfaced Circular 256/02/2026-GST and 255/01/2026-GST as the latest visible circulars; CBIC-GST homepage “What's New” showed HSNS Notifications 01–03/2026. No new primary PDF was verified. https://taxinformation.cbic.gov.in/ · https://cbic-gst.gov.in/
- GST Council: 57th-meeting recommendations dated 08-Oct-2026 remain the latest visible press release. These recommendations are nonbinding until implemented through operative instruments. https://gstcouncil.gov.in/press-release
- ITAT: current Notice Board search results show uploads dated 30-Oct-2026, predominantly cause lists, pronouncement lists, bench constitutions and notices. These are not individual substantive judgments; no new case-specific judgment PDF was verified. https://itat.gov.in/judicial/notice_board
- CESTAT: homepage accessible in search results, but final-order search remains CAPTCHA-gated. No new final order was verified. https://cestat.gov.in/
- Supreme Court/High Courts/GSTAT: no new substantive tax judgment PDF was verified in this pass.

## 3. Live repository state at pre-write

| Item | SHA / value |
|---|---|
| main commit | `0615f9c75428d1d389e4afbad5f31eddea44d1ef` |
| root tree | `b660c4b829a9d9f7aef3d5fa27dab71321573031` |
| queue blob before | `46cb9552b94a16e686e1b028ea872fa919852afa` |
| manifest blob | `d2b1290e23c8051bc7ac89867e212709fa79a0cf` |
| source registry blob | `d46cefa695640591d24857dfeef0e5a14c2a2733` |
| recursive tree entries | 4039 |
| PDF paths in tree | 2712 |
| tree truncated | false |
| queue before | 305 |
| queue after candidate | 306 |

The current manifest blob is 5,181,390 bytes. The connector returned empty content for full and line-range reads. The last fully parsed checkpoint in `research/LATEST.md` (02-Nov 01:37 IST) recorded 2,703 records (2,702 downloaded, 1 pending), 2,692 PDFs (2,691 downloaded), 1,809,049,686 declared PDF-path bytes and 1,808,227,818 downloaded PDF-path bytes. Intervening commit diffs changed only top-level `updated_at_utc` and `last_run_summary`, not the document array; these are carried-forward counts, not a fresh parse.

The current recursive tree contains 4039 entries and 2712 PDF paths. The tree is not truncated. A fresh tree/manifest crosswalk was not certified because the manifest body could not be read; the last full crosswalk remains the 01:37 IST checkpoint.

## 4. Actions evidence

- [Ingestion #626](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41362823052): manual run, conclusion success; every listed job step completed. Its resulting archive commit changed `research/download-queue.json` only; no manifest or PDF-path change is evidenced. Therefore no new PDF or LFS upload is credited.
- [Scheduled ingestion #623](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41359263894): conclusion success.
- [Push ingestion #625](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41361892498): failed at the final “Report post-run progress” step; download/validation and commit steps themselves completed. Do not treat its overall conclusion as success.

Latest stored manifest summary timestamp is 2026-11-01T23:48:32Z and its visible fields record 305 queued, 0 attempted and 305 remaining. It predates this new candidate. The exact failure counters beyond the visible patch are not independently available through the connector.

## 5. Source blockers and retry windows

- `taxinformation.cbic.gov.in`: runner TLS issuer-chain cooldown until 2026-11-02T01:17:20Z; no TLS bypass.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown until 2026-11-02T19:42:39Z.
- Gazette 277540: per-item retry eligibility 2026-11-02T03:36:44Z.
- Gazette 277542: per-item retry eligibility 2026-11-02T03:36:52Z.
- GSTAT: latest runner portal sweep recorded SSL handshake failures on `/announcements`, `/explore-service` and `/orders`.
- DGTR: four case-page timeouts in the latest portal sweep; other pages had worked previously.
- CESTAT: CAPTCHA-gated final-order search.

The latest portal discovery summary checked 40 pages, found 0 new candidates and recorded 7 index failures. Web retrieval also timed out when opening eGazette, CBIC Tax Information Portal and ITAT home pages, while official search-index results remained available.

## 6. Historical coverage priorities

No historical PDF was added in this pass. Continue with:
1. Income-tax Act 1961 as-enacted text and amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendments/corrigenda.
3. Year-wise Finance Acts, Bills and memoranda.
4. Post-2017 GST Acts, Rules and CBIC instruments.
5. DTAA/TIEA treaties and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
8. Reconcile 278 archived-but-unindexed documents; expand LFS hashing beyond the last 80 checked files.

The last recorded integrity snapshot has 2,488 tracked LFS objects, 80 hash-checked files, full hash audit false, and 278 archived-but-unindexed documents. Coverage remains incomplete; no subject/year family is declared complete.

## 7. Registry and manifest read limitations

The source registry blob SHA is `d46cefa695640591d24857dfeef0e5a14c2a2733` and its size is 1,120,152 bytes. The connector returned empty content for UTF-8, base64 and line-range reads. It was not rewritten blindly. The new Gazette candidate's official listing evidence is stored in the queue and this report; a later run with safe source-registry retrieval should reconcile the registry entry.

The manifest blob SHA is `d2b1290e23c8051bc7ac89867e212709fa79a0cf`. Its 5.18 MB body was likewise unavailable through the connector; counts above are explicitly carried forward from the last parsed checkpoint.

No third-party media was downloaded. No TLS verification was disabled. No PDF was fabricated or marked archived.
