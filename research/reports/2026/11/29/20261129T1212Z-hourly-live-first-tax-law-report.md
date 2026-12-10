# Hourly live-first tax-law collector report — 29 November 2026, 17:42 IST / 12:12 UTC

## Live state and changes

- Start-of-run live `main` tree SHA: `04d3a2c648b0b88086f2efed380297ab59fccb9a`.
- Live queue blob SHA: `b9a1c4519618373d9d3a99e660603f16ebf1cdde` (3,988,111 bytes); manifest blob SHA: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes); source-registry blob SHA: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`. These were re-fetched from the live tree. Authorized connector returned no usable body for the large queue/manifest/registry files, so no fresh full parse or queue-membership assertion was possible.
- Metadata follow-up committed: `25c3dd3fee1c24f1a0d48762551563fa752c9d18`. It records official identity evidence for Gazette 278237 / Notification 155/2026, previously staged as a title-only candidate. It is a separate addendum, not a canonical queue merge.

## New-release discovery and verification

- Newly published instrument discovered since the last checkpoint: **0 confirmed**. The current official-release sweep did, however, advance one previously surfaced candidate from index-only to official PDF-text identity verified:
  - **CBDT Notification 155/2026, G.S.R. 1011(E), Income-tax (Ninth Amendment) Rules, 2026**, dated **27-Nov-2026**; Gazette ID **CG-DL-E-27112026-278237**.
  - Official Gazette PDF: https://egazette.gov.in/WriteReadData/2026/278237.pdf
  - Alternate official Income Tax Department document URL: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-155-2026-pdf
  - Official PDF text identifies insertion of Rule 288A and Form 180A for New Development Bank exemption reporting under the Income-tax Act, 2025. It commences on Gazette publication, identified as 27-Nov-2026.
  - Text extraction is not raw binary validation. PDF bytes, `%PDF-` signature, local first-page parse, actual size, SHA-256 and LFS OID remain unverified. Not archived.
- Gazette 278238 (Common Adjudication Authority) remains unclassified until its exact instrument text/first page is verified. GSTAT 29-Nov listing is still only a listing-date lead; no confirmed new order/version. No new substantive signed tax judgment confirmed in this run.
- Official Income Tax portal surfaced no dated update later than 6-Nov in its visible Latest Updates list; CBIC Tax Information Portal surfaced an indexed 28-Oct batch. GST Council site surfaced FAQs/recommendations for the 57th meeting dated 8-Oct; recommendations remain nonbinding until implemented by operative instruments. No new instrument inferred from these stale/undated index views.

## Media and ingestion

- New verified PDF binaries: **0**.
- New manifest records confirmed: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download attempts/failures this run: **0 / 0**; no ingestion runner was executed by this automation turn. Therefore no host-success claim from the GitHub Actions runner is made.
- Carried-forward snapshot only (not freshly parsed): queue **1,038**; manifest **2,716 records / 2,714 unique / 2 duplicates**, **2,715 downloaded-status**, **33 explicit media-verified**; declared bytes **1,820,669,294** total and **1,820,170,606** deduplicated by document ID. These are manifest claims, not actual LFS payload totals. The prior pointer inventory (2,439 pointer-like blobs, 319,680 bytes of pointer text) is not media payload.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain present in the current tree as existing pointer files; not requeued.

## Actions and source blockers

- Latest verified Actions evidence remains [run #1032](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46253025381), attempt 2: failed before workflow steps; prior log retrieval returned Azure `BlobNotFound` (404). No runner or LFS execution was evidenced. This turn could not obtain a fresher Actions run payload from the authorized connector.
- Official eGazette 278237 PDF text was accessible via web research; official Income Tax Department PDF endpoint was surfaced by the official/portal source search but direct open returned an internal fetch error. CBIC Tax Information Portal and GST Council listings were reachable; exact CBIC Circular 50/2026 source identity not independently confirmed in the official portal response, so it was not queued.
- eGazette runner-side TLS certificate verification failure remains unresolved; TLS was not weakened. Runner source probes were not performed. Large queue/manifest/registry contents remain connector-size/response blockers.

## Historical backfill

Catalogue families reconciled: **0**. Highest-value remaining gaps: original Income-tax Act 1961 and Rules 1962 plus amendment/commencement chain; annual Finance Acts/Bills/memoranda; Income-tax Act 2025/Rules 2026 transition and forms/schema; GST Acts and post-2017 CBIC rules/notifications/circulars/orders; treaty/protocol versions; annual forms/instructions/FAQs/validation rules; signed substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and manifest-to-LFS object reconciliation. Coverage remains incomplete.

No archival or completeness claim is made.
