# Live-first tax-law discovery and historical catalogue audit — 8 November 2026

**Checked:** 2026-11-08 05:40 IST (2026-11-08T00:10:16Z).
**Discovery window:** from the previous checkpoint at 2026-11-07T23:10:25Z through this check.
**Main at start of this run:** `7002d049527c1cff073b84df9344c2e4b3366ad9`.
**Main after collector/test changes:** `1abe0a6c15b1b8ba6f690640f5b88b1a007720b2`; tree `e0b4aa22f8a5016565f73b45d0cc779f09350ed0` (4,220 entries, not truncated).

## Executive result

- No new enacted Act, Finance Act, CBDT/CBIC statutory notification, or new substantive tax-judgment body was verified in the bounded current-release window.
- One existing metadata-only DGTR candidate was materially advanced: the exact official PDF for the 6-Nov-2026 Pentaerythritol questionnaire-response extension was resolved, and the PDF text reader exposed a matching first page. It is still not archive-grade media: no raw binary, byte count, SHA-256 or LFS object was obtained.
- CPVC's 5-Nov-2026 extension was reconfirmed as already represented. Montelukast's SETU 7-Nov listing date still maps to the same DGTR PDF dated 4-Nov; it is not a second publication.
- The official NAA/GSTAT page-8 catalogue was inventoried: 30 entries, with one known overlap with the page-7 batch and 29 potential non-overlap records. They were not inserted into the queue because the 2.89-MB live queue JSON could not be retrieved for safe item-level deduplication.
- New verified PDFs: **0**. Actual new LFS payload bytes: **0**. Collector download attempts: **0**, because Actions did not execute a runner step.

## 1. Current-release discovery

### Income Tax Department

The official News & e-Campaigns page currently shows 6-Nov-2026 as its latest dated item: Notification 141/2026, instrument dated 4-Nov and effective 1-Apr-2026. The next entries are Notification 139/2026 (3-Nov; instrument dated 30-Oct) and the 27-Oct draft Seventh Amendment Rules proposal. These are already represented; the proposal remains a draft, not enacted rules. Source: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC and GST Council

- CBIC-GST homepage is reachable. Its visible HSNS items remain Notifications 03/2026, 02/2026 and 01/2026; the newest visible general HSNS advisory is 11/2026 dated 24-Jun-2026. No new November CBIC instrument was established. Source: https://cbic-gst.gov.in/
- Direct access to https://taxinformation.cbic.gov.in timed out in this web-side check. This is not a runner-side TLS test.
- GST Council press-release index remains on the 57th Meeting recommendations dated 8-Oct-2026. Recommendations remain nonbinding until implemented by the competent legal instrument. Source: https://www.gstcouncil.gov.in/press-release

### DGTR / SETU

SETU's official Notifications page was updated 8-Nov-2026 at 03:40 AM. Its dated rows were reconciled against the individual DGTR case pages and linked PDF text:

| Case | SETU row date | Case-page/PDF evidence | Treatment |
|---|---:|---|---|
| AD/OI/062/2026 — Pentaerythritol | 06-Nov | DGTR case page has a direct PDF; first page identifies F. No. 6/61/2026-DGTR, case AD/OI/062/2026, date 6-Nov and response deadline 25-Nov | Existing metadata-only candidate; direct PDF URL now resolved; no new queue ID |
| AD/AC/006/2026 — CPVC | 05-Nov | First page identifies F. No. 7/29/2026-DGTR, date 5-Nov and further deadline 2-Dec | Already represented; no duplicate |
| AD/OI/053/2026 — Montelukast | 07-Nov | Linked DGTR PDF is dated 04-Nov and extends responses to 21-Nov | Same existing 4-Nov document; SETU listing/synchronization date is not a second publication |
| AD/OI/057/2026 and AD/OI/059/2026 | 08-Nov | Earlier case-page checks found the linked letters dated 04-Nov | Do not infer a new 8-Nov document from the SETU row date alone |
| AD/OI/063/2026 — IPA | 12-Nov | Future-dated relative to this check | Not treated as published |

**Pentaerythritol direct official PDF:** https://dgtr.gov.in/sites/default/files/2026-11/Extension%20of%20Timeline_%20Pentaerythritol%20%281%29.pdf

**Pentaerythritol case page:** https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-pentaerythritol-originating-or-0

The PDF text identifies a procedural questionnaire-response extension to 25-Nov-2026. It is not a duty-imposition notification. DGTR's website policy requires prior email permission before reproduction; the item remains permission-gated. No raw binary was downloaded and no archive claim is made.

### Supreme Court and ITAT

The Supreme Court Latest Orders page was refreshed. The current tax/customs/GST matches (including Arbin Taj v. DGGI, CIT v. City Managers Association Orissa, ITO Ward 1 Nalgonda v. Veeravelly Srinivas, Commissioner of Customs v. Pepsico, Commissioner of Customs v. Provimi, DCIT v. Flowmore, Kishin S. Loungani, Wipro and Blackberry) are already represented in the queue according to the prior live candidate reconciliation. Arbin Taj remains metadata-only because its official viewer returned a JavaScript loading shell rather than a PDF binary. No new substantive tax-order body was verified.

ITAT search results remain pronouncement/cause-list indexes rather than individual judgment bodies; no new judgment PDF was established.

### eGazette

Direct https://egazette.gov.in retrieval timed out. No new constituent tax instrument or binary PDF was established. TLS verification was not disabled.

## 2. Historical GSTAT/NAA catalogue inventory — page 8

Official catalogue: https://www.naa.gov.in/news.php?cat=2&page=8&pagesize=30. Its footer says last updated 04-11-2026. It lists 30 final-order/corrigendum entries:

- NAA 08/2022 — Dreamhome Infrastructures Pvt Ltd
- NAA 07/2022 — S R Lifesciences (overlap with the preceding page-7 catalogue batch)
- NAA 06/2022 — Piccadilly Square Movie Complex
- NAA 05/2022 — GLS Infraprojects Pvt Ltd
- NAA 04/2022 — Anutone Acoustics Limited
- NAA 03/2022 — Sri Rana Electronics and Home Appliances
- NAA 02/2022 — Darshan Joshi v. Lodha Developers Ltd.
- NAA 01/2022 — Alton India Pvt Ltd
- NAA 01/2021 — Dough Makers India Pvt Ltd
- NAA 99/2020 — Subwest Restaurant Pvt Ltd
- NAA 98/2020 — Caroa Properties Pvt Ltd
- NAA 97/2020 — Theco India Pvt Ltd
- NAA 96/2020 — Lodha Developers Pvt Ltd
- NAA 95/2020 — Inox Leisure Pvt Ltd
- NAA 94/2020 — Excel Rasayan Pvt Ltd
- NAA 93/2020 — Raj & Company Pvt Ltd
- NAA 92/2020 — Dev Snacks Pvt Ltd
- NAA 91/2020 — Cloudtail India Pvt Ltd
- NAA 90/2020 — Win Win Appliances-reg. Pvt Ltd
- NAA 89/2020 — Lifestyle International Pvt Ltd
- NAA 88/2020 — Sharma Trading Company Pvt Ltd
- NAA 87/2020 — Aster Infrahome Pvt Ltd
- NAA 86/2020 — Caroa Properties LLP Pvt Ltd
- NAA 85/2020 — Elan Pvt Ltd
- NAA 84/2020 — Navkar Associates-reg Pvt Ltd
- NAA 83/2020 — Fusion Buildtech-reg Pvt Ltd
- NAA 82/2020 — Hungry Eyes Pvt Ltd
- Corrigendum to NAA 81/2020 — Suncity Pvt Ltd
- NAA 81/2020 — Suncity Pvt Ltd
- NAA 80/2020 — Signature Builders Millenia 37D Pvt Ltd

One entry, NAA 07/2022 (S R Lifesciences), overlaps with the preceding page-7 batch. The other 29 are potential non-overlap metadata candidates, **not confirmed absent from the live queue** because the queue JSON was too large for the connected file reader. No queue write was made.

The catalogue links to detail pages; no raw PDF binary or complete direct-attachment inventory was obtained in this pass. The official Copyright Policy permits accurate reproduction with prominent source acknowledgement but expressly excludes third-party-copyright material and requires authorization from the relevant copyright holder. All media therefore remains held for item-level rights review. Source: https://www.naa.gov.in/page.php?id=copyright-policy

Page 9 begins with NAA orders 74/2020 through 45/2020 and remains a later historical catalogue batch; it was not queued in this run.

## 3. Collector change committed

The live portal crawler now includes the Pentaerythritol case-detail page as a live seed. It adds the verified file number/case ID context omitted by the page title and has a conservative merge helper for an existing metadata-only DGTR questionnaire-extension candidate. The helper requires matching investigation identity, document family and publication date; it only enriches exactly one unambiguous metadata-only record, preserves its existing document ID and listing URL, and keeps media/identity flags false and permission held. Archive/queue URL deduplication runs before enrichment.

Added a unit test for the Pentaerythritol case-page seed and safe metadata-record enrichment. **The test suite has not run** because the Actions jobs below failed before exposing any steps.

Code commits:
- `ef6be141d0562e48a4e8f15c3eec478f86aad4ed` — add Pentaerythritol case-page seed and metadata enrichment.
- `d0737805a96ac117856bc53ecf5b8d34830a6426` — correct the case-identifier regex.
- `5ec62b6622cc56671b0706d4dce2610ef69213ac` — add the unit test.
- `1abe0a6c15b1b8ba6f690640f5b88b1a007720b2` — run archive/queue dedup before enrichment.

The next runner-reaching collector pass should enrich the existing AD/OI/062/2026 record rather than create a second queue ID. The queue itself was not rewritten in this run.

## 4. Live repository and archive snapshot

The final tree at the end of the collector-code changes is complete: 4,220 entries, not truncated. Queue and manifest blobs are unchanged from the last fully parsed snapshot:

| File | Blob SHA | Git blob size | Last fully parsed content snapshot |
|---|---|---:|---|
| research/download-queue.json | `c5bc50a3acc5cf7e07855eceda94a1a6a741fe33` | 2,893,005 bytes | 690 unique records; 319 direct PDF URLs; 46 candidate-only URLs; 325 without either URL |
| research/download-manifest.json | `e238eb461c60365066294b7d55cb9f8f06e3770e` | 5,221,302 bytes | 2,708 records; 2,707 downloaded-status; 1 pending identity; 1,816,515,074 manifest-declared bytes |

The connector did not return the full contents of either large JSON file. Counts above are carried forward from the last successfully parsed content snapshot because the live blob SHAs are unchanged; they are not represented as a fresh full JSON parse in this run.

Pending manifest identity remains Titanium Dioxide Gazette 277401 (821,868 declared bytes), with first-page identity unresolved.

### Protected LFS pointer checks

The three pointer files were fetched from live main and their OIDs/sizes match the last parsed manifest records:

| Document | Pointer SHA-256 / OID | Pointer size |
|---|---|---:|
| Notification 121/2026 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | 421,278 bytes |
| DGIT(Systems) Notification 3 of 2026 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | 929,515 bytes |
| Notification 141/2026 | `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` | 323,675 bytes |

No protected document was requeued. The payload binaries were not rematerialized in this run; pointer checks are not new downloads.

## 5. GitHub Actions and source health

Latest scheduled run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42426303152 (run #854, attempt 2). It failed at 00:08:31Z with no step summaries or runner identity; the job-log endpoint returned 404 BlobNotFound.

Push-triggered runs #855, #856, #857 and #858 also failed within seconds, with `steps: null` and job-log retrieval returning 404 BlobNotFound. The latest authoritative ingestion workflow run is https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42428836880 (#858). The separate regulatory-refresh push run #159 also failed before steps.

GitHub Status currently reports All Systems Operational and no incidents on 7 or 8 November. Its 5–6 November Actions incidents are marked resolved. Public status therefore does not explain these individual pre-step failures; the exact cause remains unknown. Source: https://www.githubstatus.com/

Because no runner step executed, this run made zero collector download attempts and performed no runner-side source reachability tests. Web-side source results: Income Tax e-Filing, CBIC-GST, GST Council, DGTR, SETU, Supreme Court and NAA/GSTAT responded; eGazette and the CBIC Tax Information Portal timed out. These observations must not be presented as runner reachability.

The workflow file still declares `21 * * * *` UTC. Its enabled-state flag was not exposed by the available read endpoint. The separate NeuroTrom hourly automation was directly checked and remains enabled with no end date; it was not paused or cancelled.

## 6. Final delta

- New enacted statutory tax instruments: 0.
- New substantive tax-judgment bodies: 0.
- Existing official DGTR metadata candidate with direct PDF URL resolved: 1 (AD/OI/062/2026).
- New historical NAA/GSTAT catalogue inventory: 30 entries, 1 known overlap, 29 potential non-overlap metadata candidates pending safe queue dedup.
- New queue IDs written: 0.
- New raw PDF binaries verified for archive: 0.
- Actual new LFS payload bytes: 0.
- Collector download attempts: 0; Actions jobs failed before steps.
- Historical coverage remains incomplete; no subject/year family is declared complete.