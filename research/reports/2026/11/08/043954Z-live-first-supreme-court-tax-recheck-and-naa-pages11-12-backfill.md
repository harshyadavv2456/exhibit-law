# Live-first Supreme Court tax recheck and NAA pages 11–12 backfill

**Run check:** 2026-11-08 10:09:54 IST (2026-11-08T04:39:54Z)  
**Repository main at start:** `01067a41a41e95aa4a3dedefc62921899f34eee2`  
**Tree at start:** `fa31ab8372608de1ea63f302cafe7cc6d826c55d` (4,230 entries; not truncated)

## Executive delta

- New current binding tax instruments: **0**
- New substantive tax judgment bodies: **0**
- New historical NAA candidates: **30**
- New verified PDF binaries: **0**
- Actual new LFS payload bytes: **0**
- Collector download attempts/failures: **0 / 0** (Actions did not allocate a runner)
- Queue: **807 → 837 unique records**
- Manifest: **2,708 records; 1,816,515,074 declared bytes** (unchanged)

## 1. Current official release sweep

### Income Tax Department

The official e-Filing latest-news listing shows Notification 141/2026, dated 4 November and published 6 November, and Notification 139/2026. Both are already represented. The Seventh Amendment Rules proposal remains a proposal, not enacted law. No later statutory release was verified in this window.

### CBIC / GST

The official CBIC Tax Information Portal index surfaces 28 October 2026 rate notifications 09/2026 and 10/2026 Central Tax (Rate), together with the corresponding Integrated and Union Territory series. All six candidates already exist in the live queue. Direct view-pdf retrieval did not expose verifiable binary content; no PDF was promoted to archived.

The 57th GST Council meeting recommendations dated 8 October remain recommendations/nonbinding until implemented by operative instruments.

### Supreme Court

The official [Latest Orders](https://www.sci.gov.in/latest-orders/) page currently shows uploads from 7 November. Tax/customs/GST entries identified include:

- ITO Ward 1 Nalgonda v. Veeravelly Srinivas — Diary 48662/2026; M.A. 3337/2026; order date 6 November; uploaded 7 November 13:42:20 IST.
- Commissioner of Income Tax v. City Managers Association, Orissa — Diary 7607/2019; order date 6 November; uploaded 7 November 13:41:47 IST.
- Sahani Electricals v. CBIC.
- Deputy Commissioner of Income Tax v. Flowmore Limited.
- Maharaja Ranjit Singh War Museum Society v. Commissioner of Income Tax.
- Commissioner of Customs v. Pepsico India Holding.
- Commissioner of Customs v. Provimi Animal Nutrition India.
- Commissioner of Customs, Cochin v. Kishin S. Loungani.
- Pr. Commissioner of Income Tax v. G.J. Trading.
- Arbin Taj A v. Director General of GST Intelligence.

All identified in-scope entries were already present in the live queue. The Supreme Court viewer is not yet a verified PDF binary/holding source for these candidates; no legal conclusion was inferred from the case title.

## 2. NAA/GSTAT live pagination correction

Fresh official catalogue pages show the following current ranges (footer last updated 4 November 2026):

| Page | Current range | Entries |
|---|---|---:|
| 10 | 49/2020–20/2020 | 30 |
| 11 | 19/2020–70/2019 | 30 |
| 12 | 69/2019–40/2019 | 30 |
| 13 | 39/2019–10/2019 | 30 |

The prior 14-Aug-2026 page-11 snapshot that listed 76/2019–66/2019 is stale. Current page 11 contains 70/2019 but not 76/2019–71/2019; current page 12 contains 69/2019–66/2019. Orders 76/2019–71/2019 remain anchored to individual official detail pages without a current catalogue-page attribution. Queue metadata for 70/2019 and 69/2019–66/2019 was corrected.

## 3. Historical candidates added

### Page 11 — four new records

- 19/2020 — M/s N Rai Pvt. Ltd.
- 18/2020 — M/s Cilantro Diners Pvt. Ltd.
- 17/2020 — official listing title “NAA Order issued for case no. 17/2020”; linked official PDF filename references Bonne Sante, but party identity remains unverified.
- 16/2020 — M/s Patanjali Ayurveda Ltd.; official detail page says “Posted on: March 16, 2020.”

The official listing links for 19/2020 and 18/2020 point to the third-party Nidan domain. Those links were excluded; only official NAA listing metadata was queued.

### Page 12 — 26 new records

65/2019 GLS Infratech; 64/2019 Vatika; 63/2019 Heeranandani; 62/2019 Friends Land Developers; 61/2019 Navkar Associates; 60/2019 Signature Global Developers (Synera); 59/2019 Johnson & Johnson; 58/2019 Shree Mahalakshmi Enterprises; 57/2019 Aster Infrahome; 56/2019 Horizon Projects; 55/2019 Ocean Seven Buildtech; 54/2019 GYAN BOOKS; 53/2019 Man Reality; 52/2019 Nani Resorts & Floriculture; 51/2019 Shree Infra; 50/2019 Glenmark Pharmaceuticals; 49/2019 Bhartiya City Developers; 48/2019 Lodha Developers; 47/2019 Paramount Propbuilt; 46/2019 HP Sales India; 45/2019 Signature Builders (Solera-2); 44/2019 Vatika; 43/2019 Unicharm India; 42/2019 Adarsh Marbles; 41/2019 Bhutani International Medicos; 40/2019 Pinky Sales.

The page-12 entries 69/2019–66/2019 were already in the queue and were not duplicated.

### Media and dates

- Five official direct PDF candidate URLs: 17/2020, 65/2019, 52/2019, 51/2019 and 50/2019.
- Twenty-three official detail pages expose portal-posted dates. These are stored as publication/posting dates, not order dates.
- NAA 50/2019's first-page image visually shows Case No. 50/2019 and Date of Order 21.10.2019. This is visual-only evidence; raw binary and parser verification are pending.
- NAA 65/2019 and 51/2019 PDF references opened, but first-page screenshots timed out.
- NAA 52/2019 official PDF response exceeded the web reader's content-length limit (14,511,355 bytes).
- NAA 17/2020 official PDF retrieval returned HTTP 400 OK without content.
- No raw PDF binaries were downloaded; no SHA-256, LFS object or archive-grade first-page identity was created.

The NAA [Copyright Policy](https://www.naa.gov.in/page.php?id=copyright-policy) permits accurate reproduction with prominent source acknowledgement but excludes third-party-copyright material. All 30 records remain item-level rights-review gated.

## 4. Live queue and manifest

### Queue after update

- Records: **837**
- Unique IDs: **837**
- Duplicate IDs: **0**
- Direct PDF URLs: **324**
- Candidate-only PDF URLs: **52**
- No PDF URL: **461**

The 30 new records are metadata-only. The queue was serialized with updated integrity counters and source attribution corrections.

### Manifest

- Records: **2,708**
- Downloaded status: **2,707**
- Pending identity verification: **1**
- Declared bytes: **1,816,515,074**

The remaining pending identity is Titanium Dioxide Gazette 277401 (821,868 declared bytes; first-page identity unresolved). The persisted ingestion summary is stale (7 November 14:16:57 UTC); it was not overwritten with an invented run result.

### Protected notifications

Live manifest records and Git LFS pointer text were re-fetched:

| Document | Manifest status | LFS pointer size | OID matches |
|---|---|---:|---|
| Notification 121/2026 | downloaded | 421,278 | Yes |
| DGIT(Systems) Notification 3 of 2026 | downloaded | 929,515 | Yes |
| Notification 141/2026 | downloaded | 323,675 | Yes |

Payloads were not rematerialized. No item was requeued.

## 5. GitHub Actions

[Actions run #865](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42447410604), attempt 2:

- Job: `download-and-commit`, ID `128630441412`.
- Conclusion: failure.
- Steps: null/empty.
- Runner allocated: no.
- Logs: 404 BlobNotFound.

The collector did not execute. Collector attempts = 0; collector download failures = 0. This is a pre-step Actions failure, not a source-download failure. Exact infrastructure cause remains unknown.

The workflow file still declares `21 * * * *` UTC. No scheduled event later than run #854 was visible in the latest 30-run listing; the workflow enabled-state flag was not exposed by the available read endpoint. The separate NeuroTrom automation was directly checked and remains enabled hourly with no end date.

## 6. Source-host observations

These are web-side observations, not fresh runner tests:

- Responded: Income Tax e-Filing latest-news, CBIC-GST homepage, GST Council, Supreme Court Latest Orders, NAA/GSTAT pages 10–13.
- Limited: CBIC Tax Information Portal direct PDF viewers did not expose verifiable binaries.
- NAA PDF endpoints: several timeouts/content-length limits; no raw media.
- Last known runner blocker: eGazette `SSL: CERTIFICATE_VERIFY_FAILED`; no TLS bypass attempted.
- No runner-side host probes were possible because Actions failed before steps.

## 7. Remaining high-value gaps

1. NAA/GSTAT page 13 (39/2019–10/2019), then page 14 and earlier catalogues.
2. Integrate a dedicated NAA catalogue metadata collector into the workflow; the existing portal backfill script does not yet seed NAA.
3. Resolve Titanium Dioxide Gazette 277401 first-page identity via an exact official alternative.
4. Reconcile the extra raw Finance Act 2025 PDF path (1,280,178-byte ordinary Git blob) against the canonical LFS object; the raw blob could not be decoded by the connected reader, so no deletion or equivalence claim was made.
5. Continue the 267-file legacy PDF verification audit (187 exact SHA matches and 80 distinct hashes still requiring review).
6. Continue original/as-enacted Income-tax Act 1961 and 2025 histories, Finance Acts/Bills, Income-tax Rules, GST Acts/rules/CBIC instruments, treaties, forms/schemas and substantive court/tribunal decisions.

## 8. Files and integrity

Updated:
- `research/download-queue.json`
- `research/source-registry.json`
- `research/LATEST.md`
- `research/COVERAGE.md`
- `research/backfill-plan.md`
- `research/source-registry-addenda/2026-11-08-naa-pages11-12-live-reconciliation.json`
- `research/reports/2026/11/08/043954Z-live-first-supreme-court-tax-recheck-and-naa-pages11-12-backfill.md`

Manifest unchanged. No PDF binaries or LFS payloads were added.

**Run result:** 30 historical candidates added; 0 new current-law IDs; 0 new verified PDFs; 0 new LFS bytes; queue 837 unique; manifest 2,708 records / 1,816,515,074 declared bytes. Main SHA at start: `01067a41a41e95aa4a3dedefc62921899f34eee2`.
