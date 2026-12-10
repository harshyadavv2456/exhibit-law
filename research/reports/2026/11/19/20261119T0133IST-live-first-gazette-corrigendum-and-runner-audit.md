# NeuroTrom live-first official tax-law discovery and Actions runner audit — 19 November 2026

**Checked:** 2026-11-19 20:03 UTC (01:33 IST)  
**Discovery window:** after the 18-Nov-2026 14:14 UTC checkpoint through 19-Nov-2026 20:03 UTC.  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`.

## Executive delta

- **New official tax-law candidate discovered:** 1 — eGazette Gazette ID `CG-DL-E-18112026-278035`, listed as “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”.
- **New enacted/binding instruments with verified operative text:** 0. The Gazette listing establishes catalogue metadata only; its PDF, instrument number, operative text and effective date remain unverified.
- **New Supreme Court tax-order candidates:** 0. The ten tax/customs/GST/excise listing-only candidates added in the 18-Nov 13:56 UTC check remain the latest tax-title matches; no later tax-title entry was found.
- **New substantive judgment/order bodies verified:** 0.
- **New PDF binaries verified:** 0.
- **Actual LFS payload bytes added:** 0.
- **Queue mutations:** 0. The Actions job failed before its first step; no discovery or ingestion script ran.
- **Collector/download attempts:** 0. This is not a PDF-download failure count.

## New official Gazette discovery

Official source: [eGazette of India](https://egazette.gov.in/) — Recent Extra Ordinary Gazettes / Recent Gazette(s) listing, Ministry of Finance.

| Field | Official listing evidence |
|---|---|
| Gazette ID | `CG-DL-E-18112026-278035` |
| Ministry / office | Ministry of Finance, Department of Revenue, GST Policy Wing, CBIC |
| Subject | Corrigenda to CGST Amendment rules 2026 dated 26 October 2026 |
| Issue date | 18-Nov-2026 |
| Publication date | 18-Nov-2026 |
| Displayed catalogue size | 0.73 MB (not an actual downloaded byte count) |
| Direct official PDF URL | Not exposed by the listing result available in this check |
| Instrument number / operative text | Not verified from an official PDF |
| Effective date | Not established |

This is a **metadata-only Gazette candidate**, not an archived document and not a verified operative-law record. No PDF URL was synthesized from the Gazette ID. The third-party text/index was not used to fill the missing instrument number or legal effect. The official listing page could be surfaced by search, but direct web-reader opening returned `DisabledError`; no runner-side connection test occurred.

An exact-ID repository code search for `CG-DL-E-18112026-278035` returned no indexed hit. The live queue JSON is approximately 4.39 MB and its full content was not returned by the exposed file reader, so duplicate membership cannot be certified from a complete queue parse. No queue write was made. The next successful Actions discovery step should perform the authoritative idempotent duplicate check and add the candidate if absent.

## Official source checks

| Source | Result in this check |
|---|---|
| [Income Tax e-Filing — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Official page surfaced. Latest dated statutory updates remain Notification 141/2026 (dated 04-Nov; portal update 06-Nov; stated effect 01-Apr-2026) and Notification 139/2026 (dated 30-Oct; portal update 03-Nov). The Form 1/FADS and integrated-payment-module portal notices are operational availability items already represented in prior research, not newly dated legal instruments. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Official page surfaced in web search. Its latest-update list shows the 28-Oct-2026 batch, including Central Tax (Rate), Integrated Tax (Rate) and Union Territory Tax (Rate) notifications 10/2026 and Central Tax (Rate) notification 09/2026. No later CBIC instrument was surfaced. |
| [GST Council — Press Releases](https://gstcouncil.gov.in/press-release) | The catalogue still lists the 57th-meeting recommendations press release dated 08-Oct-2026 as the latest entry. These recommendations remain nonbinding until implemented by operative instruments. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Official page responded. The ten tax-title orders listed in the 18-Nov 13:56 UTC report remain the latest relevant matches; no additional tax-title case appeared after the Joint Commissioner of Income Tax v. Ashok Kumar Manish Kumar HUF listing uploaded 18-Nov at 18:23:57 IST. Viewer pages tested previously still did not expose decision bodies/PDF binaries. |
| [Delhi High Court — Latest Judgments](https://www.delhihighcourt.nic.in/web/judgement/fetch-data) | Latest 18-Nov entries surfaced, but the displayed newest entries were bail/criminal/commercial matters; no new tax judgment body was identified. This was not a full sweep of every High Court. |
| [ITAT — Notice Board](https://itat.gov.in/judicial/notice_board) | Search-visible entries were cause lists and pronouncement lists, not signed substantive orders. No cause list was treated as a judgment. |
| CESTAT / GSTAT | No new signed decision body verified. CESTAT final-order search remains CAPTCHA-gated; the GSTAT e-Journal source previously reported decisions through 31-Aug-2026. |

These are web-reader/search observations only. **No host was runner-tested in this run.** The eGazette strict-TLS failure previously observed in GitHub Actions remains unresolved; TLS verification was not weakened. CBIC web visibility does not establish GitHub-runner reachability.

## Historical backfill work

The official 04-Jun-2024 eGazette PDF [254537.pdf](https://egazette.gov.in/WriteReadData/2024/254537.pdf), Notification 48/2024 / G.S.R. 309(E), Income-tax (Sixth Amendment) Rules, 2024, states that the principal Income-tax Rules, 1962 were published by S.O. 969(E), dated 26-Mar-1962, and records G.S.R. 233(E), dated 27-Mar-2024, as the then-latest amendment. The existing Gazette discovery index marks this 2024 record `archived_in_manifest=true`; it was not requeued. Its actual LFS payload was not re-downloaded or rehashed in this run. This 2024 amendment is **not** a substitute for the original 1962 Rules text.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Rules, 1962 S.O. 969(E) and complete amendment/corrigendum chain; exact 2026 Rules version history.
3. Year-wise enacted Finance Acts, Finance Bills and memoranda, especially 2009–2014.
4. CGST, IGST, UTGST and Compensation Acts and post-2017 amendment chains; CBIC Rules, notifications, circulars, orders, corrigenda, forms and validation/schema versions.
5. DTAA/TIEA/MoU/protocol texts and signature, notification, commencement and effective dates.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or viewer shells.
7. The 21 previously unmatched LFS pointer paths, 278 unindexed archived documents, and full payload-level signature/first-page/byte-count/SHA-256 reconciliation.

No subject/year catalogue family is complete.

## Live repository state at start of this check

- Main SHA: `994be9ee2df0ab196fefe1f67bc12d9b5257d188`.
- Recursive tree: 4,429 entries.
- `research/download-queue.json`: blob `d35cde6986b48d7c579182f3a2f6525b598a0aae`, 4,389,169 bytes. Its latest embedded integrity audit (18-Nov 18:43:20 UTC) reports **997 records / 997 unique IDs / 0 duplicates**, 369 direct PDF URLs, 97 candidate-only PDF URLs and 530 records with neither a direct nor candidate URL.
- `research/download-manifest.json`: blob `05a81f7d71e9f88a2f83a8bec8a5e523d9c19db9`. Its last fully reconciled document count remains **2,715 records / 2,713 unique IDs**, 2,714 downloaded-status records and 1 pending identity record; declared bytes remain **1,820,048,742**. The latest main-branch manifest update changed run-summary/cooldown metadata, not the document records.
- Latest recorded manifest run summary (18-Nov 18:43:50 UTC): 997 queued, 0 attempted, 997 remaining, 865 permission skips, and no active source cooldown recorded in that summary.
- Current tree PDF crosswalk: **2,726 PDF paths**, 2,459 pointer-sized LFS text files (322,272 Git-tree bytes of pointer text) and 267 ordinary Git PDF blobs (258,143,183 bytes). Pointer-text bytes are not LFS payload bytes. No archive-wide payload rehash occurred.
- Notification 121/2026 remains downloaded; its LFS pointer OID/size match the manifest: 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026 / Form 98 remains downloaded; its LFS pointer OID/size match the manifest: 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Neither was requeued. Actual LFS payloads were not re-downloaded.

## GitHub Actions

The existing workflow remains `.github/workflows/ingest-official-pdfs.yml`; its YAML still declares `21 * * * *` UTC and runs discovery before queue processing/ingestion.

- Workflow run [#977](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44371309527), attempt 4: **failure**.
- Latest job: `135097282130`; zero visible steps.
- Job-log retrieval: HTTP 404 `BlobNotFound`.
- The authenticated retry was accepted, but the retry again failed before the first workflow step. The collector, discovery scripts and downloader therefore made zero attempts; there were zero downloader failures because no download was attempted.
- No queue, manifest, source-registry or LFS mutation occurred.

## Run totals

- New official releases discovered: **1 metadata-only Gazette candidate** (18-Nov publication date; exact publication time unavailable).
- New candidates persisted to queue: **0**.
- New verified PDFs: **0**.
- Actual LFS bytes added: **0**.
- Queue: **997 records** (last embedded live integrity audit).
- Manifest: **2,715 records; 1,820,048,742 declared bytes** (last reconciled document counts, unchanged by the latest metadata-only update).
- Actions collector attempts: **0**; downloader attempts: **0**; downloader failures: **0**.
- No source host was runner-tested.

Next run: fetch the live main tree, queue and manifest again; retry the scheduled workflow without weakening TLS; add Gazette 278035 only after the live idempotent duplicate check; process new verified candidates before historical backfill; preserve the 121/2026 and 3/2026 records; and continue the subject/year catalogue reconciliation.
