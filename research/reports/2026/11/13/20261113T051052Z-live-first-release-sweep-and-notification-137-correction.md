# 13-Nov-2026 10:40 IST / 05:10 UTC — live-first release sweep and Notification 137 classification correction

## Executive result

**No newly published in-scope tax-law instrument or substantive tax judgment was verified in the discovery window 01:08–05:10 UTC. No new queue IDs were added.** One important classification error was corrected: the Income Tax e-Filing portal's 27-Oct news card describes the Seventh Amendment Rules as “proposed”, but its linked official PDF is **CBDT Notification No. 137/2026, G.S.R. 901(E), dated 19-Oct-2026**, making the Income-tax (Seventh Amendment) Rules, 2026. The rules came into force on Gazette publication. The existing manifest record is already downloaded and media-verified, so it was **not** requeued and no duplicate media was created.

**New PDFs verified this run: 0. Actual LFS payload bytes added this run: 0.** No collector download attempt occurred.

## Live state at run start

- Repository: harshyadavv2456/NeuroTrom-legal, branch main.
- Main commit: 141787a7b7b6a539cf439dc505b26210dee172b5
- Main tree: 7fab925494412caa61547d4e8b86d5c58fa50d18 (4360 entries; recursive result not truncated).
- Live blob SHAs:
  - download queue: 1523312dabbe7036faf15b17bf9958011c964bf8
  - download manifest: 7e3eed331d3a052ef4a26ec682579c9931067e7a
  - source registry: 32435176f0ff1ae031c9f69f162e373145f6b3b6
  - LATEST.md: 4881db6fcee3ff656481775758129bcb2592457a
  - COVERAGE.md: 12494c3a1e7410bfc19b4867bd1c9ce5f9d12879
  - backfill-plan.md: bd05c91774596cd7a208eebafc1737d7f1ce25fa
  - ingest workflow: 0739c35bcdef02cc511fc8e47218dba91e8b0df8

## New-release discovery and legal classification

- **Income Tax Department/e-Filing:** the official Latest News page shows 06-Nov-2026 for Notification 141/2026, 03-Nov-2026 for Notification 139/2026, and a 27-Oct-2026 card for the Seventh Amendment Rules. The 141/2026 and 139/2026 instruments are already represented in the manifest. The 27-Oct card links to the official PDF at https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf.
- **Notification 137/2026 correction:** the linked PDF's first page identifies G.S.R. 901(E), New Delhi, 19-Oct-2026, and the Income-tax (Seventh Amendment) Rules, 2026. It inserts Rule 281A and Form 173A for information supporting exemptions on interest and capital gains from Government securities. This is an issued rule notification, not a draft/proposal. The live manifest already records the Gazette instrument as published/effective 19-Oct-2026, document ID income-tax-rules-notification-2026-rule-281a-form-173a-gazette-277288, with source/final URL https://egazette.gov.in/WriteReadData/2026/277288.pdf, a parsed first-page Gazette identity (CG-DL-E-19102026-277288), %PDF- signature, 2070763 actual bytes, SHA-256 58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b, and matching LFS pointer SHA/size. The e-Filing PDF is an alternate official content locator; its bytes were not downloaded or hash-compared against the archived Gazette binary. No queue entry was added.
- **Protected records:** Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded with explicit verified media records, parsed first-page identities, actual byte counts, SHA-256 values and matching LFS pointer metadata. Both remain absent from the queue. Neither was requeued.
- **Other recent direct-tax items:** Notifications 139/2026 and 141/2026 are already represented as downloaded in the manifest; no new release was found after the prior 01:08 UTC check.
- **CBIC/GST:** the legacy CGST Circulars/Orders page responds but exposes only the original 2017 list. The two queued current leads—Circular 265/11/2026-GST and Circular 266/12/2026-GST—still resolve to official Tax Information Portal URLs, but both direct opens timed out. Their publication/effective dates and first-page binary identities remain unverified; terms review remains pending. No alternate official binary was verified.
- **GST Council:** the official What's New page still lists the 57th Meeting recommendations and related FAQs for the 08-Oct-2026 meeting. These recommendations remain nonbinding until implemented by an operative instrument; both materials are already represented. No newer substantive GST Council release was identified.
- **Courts and tribunals:** the Supreme Court Latest Orders page shows Rita Tikku v. State of Haryana (order dated 05-Nov; uploaded 12-Nov 20:37), which is not tax-related; its Latest Judgements page says “No Documents found”. ITAT search results show recent cause/pronouncement lists, not a signed substantive order body. GSTAT detail pages timed out. CESTAT's official final-order search page is accessible but CAPTCHA-gated; no CAPTCHA bypass was attempted. Its home page reports last updated 14-Oct-2026. No new substantive tax decision body was verified.
- **Gazette and treaties:** the eGazette home page timed out in web research; the prior GitHub Actions strict-TLS certificate-verification failure remains unresolved. No TLS bypass was used. A bounded official-domain search did not surface a new November 2026 tax-treaty/protocol publication.

## Workflow and runner status

The latest identified GitHub Actions run is [#938, attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43348226656). It concluded **failure before visible steps**. The only job, download-and-commit (job ID 131684301819), exposed no steps; log retrieval returned HTTP 404 BlobNotFound. The collector did not execute, so this Actions run provides no runner-side source connectivity or download evidence.

Separately, the live manifest's last-run summary is timestamped 04:30:07 UTC and reports 902 queued, **0 attempted**, 0 new files, 0 bytes downloaded/archived, 0 failures, 784 permission skips and 9 item-level retry-cooldown skips. The queue's portal-discovery summary at 04:29:40 UTC reports 48 pages checked, 0 new candidates, 0 metadata enrichments and 40 index failures. The first 20 failure samples are DNS resolution errors (Errno 8) affecting Income Tax e-Filing, India Code, CBIC-GST, CBIC courier, GST Council and DGTR hosts. This is manifest-side discovery metadata, not a fresh Actions runner probe. The legacy Income Tax Department host www.incometaxindia.gov.in remains on cooldown until 20:19:55 UTC after 11 prior HTTP 403 responses; it was not retried.

## Queue, manifest and media evidence

- Queue: 902 records; 902 unique IDs; 0 duplicates; 352 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 with no direct/candidate PDF URL.
- Manifest: 2714 records / 2712 unique IDs; 2713 downloaded-status and 1 pending identity verification; 2703 PDF records.
- Manifest-declared bytes: 1,819,848,171 total; 1,819,026,303 downloaded-status; 821,868 pending.
- Recursive tree: 4360 entries; 2724 PDF paths; 2457 pointer-sized PDF paths using 322,010 Git pointer-text bytes; 2436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes; 267 ordinary Git PDFs using 258,143,183 Git bytes.
- Unmanifested pointer paths: 21 (1 official Finance Act 2025 path and 20 sample paths); manifest PDF paths missing from the tree: 0.
- Explicit manifest media-audit records with verified status, %PDF- signature and matching pointer SHA/size: 33. First-page identity flags: 202. Full archive-wide LFS payload rehash was not performed; these evidence levels must not be conflated with every downloaded-status record.

## Highest-value historical gaps still open

1. Original as-enacted Income-tax Act, 1961 (Act 43 of 1961) and its amendment/commencement history; do not substitute a later consolidation.
2. Finance Act 2010 (Act 14 of 2010) and the 2009–2014 Finance Act/Bill/memorandum series, with Bills and explanatory material kept distinct from enacted Acts.
3. Full versioned Income-tax Rules, 1962 and 2026, with annual amendment notifications, corrigenda, forms, instructions, schemas and validation rules.
4. Consolidated CGST, IGST, UTGST and Compensation statutes and the complete post-2017 amendment chain.
5. DTAA/TIEA/MoU/protocol text/versioning, including signature, notification, commencement and effective dates.
6. A searchable corpus of substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders. Prefer decision bodies over cause lists, display boards and pronouncement lists.
7. Reconcile the last-known 278 search-index gaps and the 21 unmanifested pointer paths; the gap count was not recomputed in this pass.

Coverage remains incomplete. The scheduled automation was not changed or disabled. No repository media, queue or manifest record was modified in this pass.
