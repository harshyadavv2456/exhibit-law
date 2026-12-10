# NeuroTrom live-first discovery — 22-Nov-2026 19:35 IST

## Executive delta

- **Newly published in-scope releases since the 22-Nov-2026 09:42 IST checkpoint:** 0 verified.
- **Late-discovered / newly identity-enriched existing Gazette candidate:** 1 — Gazette ID `CG-DL-E-18112026-278035`, published 18-Nov-2026. This was already a metadata-only candidate in the repository; it is not a new publication or a new queue ID.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **Collector attempts / document-level ingestion failures:** 0 / 0. No runner-side collector execution was observed in the latest inspected Actions run.

## Official Gazette PDF identity evidence

The official eGazette PDF text endpoint is now readable:

- Gazette ID: `CG-DL-E-18112026-278035`
- Direct official PDF URL: https://egazette.gov.in/WriteReadData/2026/278035.pdf
- Gazette issue: No. 894, Gazette of India, Extraordinary, Part II, Section 3, Sub-section (i)
- Publication / instrument date: **18-Nov-2026**
- Issuing authority: Ministry of Finance, Department of Revenue, Central Board of Indirect Taxes and Customs (GST Policy Wing)
- Instrument: **Corrigenda, G.S.R. 1001(E)**
- Parent instrument: Central Goods and Services Tax (Amendment) Rules, 2026, published as **G.S.R. 919(E), dated 26-Oct-2026, Issue No. 846**.
- The official PDF text corrects the English and Hindi printed texts. Among the English corrections, it replaces text on page 122 to clarify that an order in FORM GST RFD-06 need not be revalidated by the proper officer, while a payment order in FORM GST RFD-05 requires revalidation where the refund was not disbursed in the same financial year in which that order was issued.
- No separate commencement/effective date is stated in the corrigendum. Preserve it as a corrigendum linked to the parent Rules; do not classify it as a substantive amendment to the Rules.

Evidence is the parsed official PDF text, including its first-page Gazette identifier, Ministry/CBIC heading, date and G.S.R. number. This is **not** a raw-binary validation. The web reader did not provide the original bytes for local inspection.

## Rights and media gate

The eGazette About Us page says Gazette documents are publicly accessible free of cost, but also states that the Controller of Publications retains copyright and warns that infringement is an offence under the Copyright Act. No explicit licence permitting redistribution of this PDF was identified in this check.

Accordingly, retain `collection_permission=terms_review_pending`. Do not archive or claim success until the applicable reproduction basis is resolved and the runner independently verifies:
1. the downloaded bytes begin with `%PDF-`;
2. the final URL remains on an official government domain;
3. the binary first page is parsed and identity-matched to Gazette ID `CG-DL-E-18112026-278035` and G.S.R. 1001(E);
4. actual byte count and SHA-256 are recorded; and
5. the matching Git LFS pointer and payload are verified.

The official direct PDF URL is now known. The prior eGazette runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS verification must stay enabled. No runner test was possible in this check.

## Other live-source checks

| Official source | Result in this check | Interpretation |
|---|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Responded; latest dated statutory entries remain Notification 141/2026 (instrument date 04-Nov, posted 06-Nov) and Notification 139/2026 (30-Oct, posted 03-Nov). | No new dated CBDT instrument. FADS 2026 HTML FAQ/manual material is already represented; no publication date or new PDF binary was established. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Search surface shows 10/2026-Central Tax (Rate), dated 28-Oct; direct open timed out/returned 502. | No later CBIC instrument verified. |
| [GST Council press releases](https://gstcouncil.gov.in/press-release) | Responded; latest listed substantive release remains the 57th-meeting recommendations dated 08-Oct. | Recommendations remain nonbinding until implemented by operative instruments. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Responded; the eight tax/revenue-related listings uploaded 21-Nov match the previous checkpoint. | No newer tax/revenue listing or substantive order body identified. Individual viewer routes remain HTML shells. |
| [ITAT What's New](https://itat.gov.in/page/whatsnew) | Responded; 21-Nov WebEx details and 20-Nov pronouncement/cause lists remain the latest visible items. | Lists and notices are not signed individual decisions. |
| [CESTAT final-order search](https://cestat.gov.in/final-order-status-all) | Search page responded as a form; no substantive order body was retrieved. | Search remains CAPTCHA-gated. |
| [eGazette](https://egazette.gov.in/) | Homepage/listing opens timed out or returned 502; official direct PDF text for 278035 was retrievable through the web reader. | Web-reader PDF text is not a runner test or raw-binary validation. The prior runner TLS failure remains. |

No new substantive Supreme Court, High Court, ITAT, CESTAT or GSTAT judgment/order body was verified.

## Live repository evidence and limitations

- Repository: `harshyadavv2456/NeuroTrom-legal`
- Current latest observed `main` commit: `bb3e482ddd1e3ee689cbe063cd0535af4fe8dd1d`.
- Queue blob: `5182bb000bbb5fd08c61481227bd74959fdf5817` (4,512,039 bytes).
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866` (5,310,878 bytes).
- Source-registry blob: `e31f6e207f5636cdde82376f8b139c5f5766ab60`.
- The authenticated file reader returned no content for the oversized queue and manifest JSON files. The latest parsed snapshots therefore remain claims, not fresh parses:
  - Queue: **1,022 records / 1,022 unique IDs / 0 duplicate IDs** (last integrity audit 21-Nov 09:34:44Z).
  - Manifest: **2,716 records / 2,714 unique IDs / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 declared bytes** (last fully parsed snapshot 21-Nov 06:19:10Z).
  - Last persisted run summary: 1,022 queued, 0 attempted, 0 new files, 0 bytes archived, 0 failures at 21-Nov 09:35:15Z. This is stale and is not a current-run result.
- The latest committed tree snapshot recorded 4,460 entries, 2,726 PDF paths, 2,459 pointer-sized PDF entries and 267 ordinary Git PDF blobs. This was not freshly enumerated in this check; pointer-text sizes are not LFS payload sizes.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain marked downloaded in the last parsed manifest and were not requeued. Their payloads were not re-downloaded or re-hashed.
- The current recursive tree could not be freshly retrieved through the connected GitHub reader for this private repository. The latest observed tree counts are therefore a prior committed snapshot.

## Actions evidence

- Workflow YAML still declares hourly schedule `21 * * * *` UTC and places current-source discovery before queue ingestion.
- Latest run independently inspected from the existing checkpoint: [Actions run #998](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44961767377), job `137116409366`, conclusion `failure`, **0 steps**. Log retrieval returned 404 `BlobNotFound`.
- The connected GitHub tools do not expose a repository-wide workflow-run listing for this private repository, so later run IDs/conclusions were not independently enumerated in this check. No claim is made about unobserved runs.
- No collector source probes, downloads, PDF validation or LFS writes occurred in the inspected run.

## Highest-value historical gaps remain

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement/savings chain.
2. Original Income-tax Rules, 1962 (including S.O. 969(E)) and year-wise amendment/corrigendum chain.
3. Finance Acts, Bills and memoranda by year, particularly unresolved 2009–2014 coverage; keep Bills and memoranda separate from enacted law.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, transition, amendment and version history.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, Rules and CBIC notifications/circulars/orders/corrigenda.
6. DTAA/TIEA/MoU texts and protocols, with signature, entry-into-force and effective dates distinguished.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; listings and cause lists do not close this gap.
8. Reconcile 21 unmatched LFS pointers, the unmanifested Finance Act 2025 PDF pointer, pending Titanium Dioxide Gazette candidate 277401, and 278 unindexed archived documents.

**Coverage remains incomplete.** No document is counted as newly archived in this check.
