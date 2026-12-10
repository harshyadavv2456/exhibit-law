# Live-first official tax-law sweep and Delhi High Court source-rights blocker

**Checked:** 2026-11-04T04:03:47Z (2026-11-04 09:33:47 IST)  
**Discovery window:** 2026-11-04T03:03:34Z to 2026-11-04T04:03:47Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main at start:** `f95d1636dfc1f93f624ac90ce0208f664446f656`  
**Tree at start:** `95e20b1e19d2bb92aae43547d62323f40274cf67`

## 1. Current-release discovery

No new primary-verified Indian tax-law instrument, no new substantive tax judgment/order, and no new queue ID was identified in this discovery window.

### CBDT / Income Tax Department

The official [Income Tax Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) page remains dated 03-Nov-2026 for its latest substantive item: CBDT Notification No. 139/2026, G.S.R. 961(E), dated 30-Oct-2026.

The linked [official four-page PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf) was opened as a rendered PDF text view. Page 1 identifies the Ministry of Finance, Department of Revenue, CBDT, New Delhi, 30-Oct-2026, G.S.R. 961(E), and the Income-tax (Eighth Amendment) Rules, 2026. The full text inserts Rule 189A and Form No. 112A. Rule 1(2) states that the rules come into force on publication in the Official Gazette; the instrument is dated 30-Oct-2026.

This is an existing queue candidate, not a new discovery. The queue retains a prior separate-sandbox raw-binary verification of **320,031 bytes**, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, with a verified `%PDF-1.7` signature and first-page identity. That prior binary is not in repository LFS and has no manifest archive record. This run only reopened the official PDF text view; it did not download the raw binary. Its next eligible retry remains **2026-11-04T09:23:34Z** (14:53:34 IST), so no cooldown was reset and no download was attempted.

### CBIC / Customs

The official CBIC Tax Information Portal candidate URL for the reported Circular No. 47/2026-Customs — `https://taxinformation.cbic.gov.in/view-pdf/1003359/ENG/Circulars` — timed out in web retrieval. The portal's latest previously verified dated index batch remains 28-Oct-2026.

Circular 47/2026-Customs remains a secondary-only lead already in the queue. Its reported date, subject, SCMTR transition schedule and operative details have not been verified against an official CBIC publication. Its `pdf_url` remains blank; no official PDF binary was obtained. The secondary report is not archive media.

### eGazette

Actions #673 reached the official eGazette listing with strict TLS enabled, parsed five rows and identified three relevant rows. All three were already represented; zero new candidates were added. Nine per-item retry-cooldown skips remain across `egazette.gov.in` and `www.incometax.gov.in`. Direct PDF retries were not made during cooldown. No TLS verification was disabled.

### GST Council

The official [GST Council press-release index](https://www.gstcouncil.gov.in/press-release) lists the 57th-meeting recommendations dated 08-Oct-2026 as its latest press release. The associated FAQs remain queued as nonbinding explanatory guidance. No new press release was identified.

### Supreme Court / ITAT

The official [Supreme Court All Updates](https://www.sci.gov.in/all-updates/) page lists 04-Nov oral-mentioning and court-listing notices; no new substantive tax judgment/order was identified.

The official ITAT search-index result shows 04-Nov revised/cause lists and 03–04 Nov pronouncement lists. These are procedural listings, not individual judgment bodies. The 30-Sep-2026 ITAT Practice Note is already archived. Actions #673 reverified its existing LFS payload: **1,226,640 bytes**, SHA-256 `6c439c12455f01b1dc077b086349f1139eb6bd073e7dd39f440879623b4f5643`, first-page identity “ITAT Practice Note dated 30 September 2026 for e-filing of appeals”.

### Delhi High Court

The official 04-Nov pronouncement list records 22 CUSAA customs appeals scheduled for 14:30 IST. At the 09:33 IST checkpoint, this remains a schedule, not a judgment. No case-level queue records or judgment media were created.

The current official [Terms & Conditions](https://delhihighcourt.nic.in/web/term-conditions), last updated 31-Oct-2026, prohibit regular/systematic downloading and storage to create a database and prohibit reproduction/storage in another website or electronic retrieval system without prior written permission. The official [Copyright Policy](https://delhihighcourt.nic.in/web/copyright-policy), updated 04-Nov-2026, requires permission by email before reproduction and excludes third-party material. The systematic DHC case-law media workstream is therefore held pending written permission or documented legal review. This is a conservative collection-policy hold, not a legal conclusion on the scope of statutory exceptions.

### Other official sources

- **GSTAT:** Four official listing paths failed strict TLS certificate verification in Actions #673. The separate NIC e-Filing Orders/Judgement route remains timed out. No TLS bypass.
- **DGTR:** Three official catalogue nodes timed out in Actions #673; other official catalogue pages were reachable but yielded no new candidate. Existing website reproduction-permission holds remain.
- **CESTAT:** Final-order search remains CAPTCHA-gated; no bypass.
- **India Code:** No new historical catalogue candidate. Four original-as-enacted GST Act candidates from the prior run remain metadata-only.
- **Treaties:** No new DTAA/TIEA/MoU protocol verified; MEA catalogue freshness remains a limitation.

## 2. Actions evidence

[Actions #673](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41761708661) completed successfully, but it was a **manual dispatch**, not a scheduled run.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Failed attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 262 |
| Per-item cooldown skips | 9 |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Official index failures | 7 (4 GSTAT TLS, 3 DGTR timeouts) |

The 34,807,855 bytes are existing payloads reverified, not new uploads.

The latest visible scheduled Actions run remains [#671](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41743501242), created at 00:00:14Z. #672 and #673 are manual dispatches. No later schedule-triggered event appears in the latest 20 Actions runs. The workflow YAML declares `21 * * * *` UTC; its enabled-state API flag is not directly verified. The separate hourly automation is enabled without an end date.

## 3. Live archive and queue

| Metric | Live value |
|---|---:|
| Manifest records | 2704 |
| Downloaded records | 2703 |
| Pending records | 1 |
| PDF records | 2693 |
| Downloaded PDF records | 2692 |
| Manifest-declared bytes | 1,81,49,74,366 |
| Downloaded-record declared bytes | 1,81,41,52,498 |
| Unique queue candidates | 332 |
| Candidates with PDF URLs | 216 |
| Candidates without PDF URLs | 116 |
| Duplicate queue IDs | 0 |
| Queue UTF-8 bytes after checkpoint | 11,83,768 |
| Recursive tree entries | 4093 |
| PDF paths in tree | 2713 |
| Manifest PDF paths missing from tree | 0 |

The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed documents. No subject/year catalogue family is complete.

## 4. Protected notification pointer checks

The current main tree contains exact LFS pointer text matching the manifest for both protected notifications:

| Document | Actual payload bytes | Manifest SHA-256 | LFS pointer result |
|---|---:|---|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | Exact OID and size match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | Exact OID and size match |

Actions #673 independently materialized and reverified both actual payloads and first-page identities. Neither was requeued.

## 5. Repository changes in this checkpoint

- Updated `research/download-queue.json` with the completed source-check timestamp, the current Notification 139 PDF text-view observation, and the unchanged retry cooldown. No candidate IDs added; no cooldown reset.
- Updated `research/source-registry.json` with current live main/tree/blob SHAs, the latest source sweep, Actions evidence and the Delhi High Court permission blocker.
- Updated `research/LATEST.md` and `research/COVERAGE.md` with the current archive/queue/tree counts and source limitations.
- Updated `research/backfill-plan.md` with the DHC source-specific rights blocker.
- Added this report.
- Left `research/download-manifest.json`, the PDF binaries, LFS objects and workflow file unchanged.

**No media is claimed as newly archived.** The final branch update is separately verified after commit; the snapshot in this report is the pre-commit main SHA `f95d1636dfc1f93f624ac90ce0208f664446f656`.
