# Official release sweep — 1 November 2026, 01:41 UTC (07:11 IST)

## Executive delta

- New unrepresented statutory Acts, Rules, notifications or circulars primary-verified: **0**.
- New official operational-guidance candidate primary-verified from its official listing and PDF text: **1** — ECCS Advisory No. 12/SYS/WZU/2026, dated 28 October 2026.
- New queue candidates: **1**; live queue after commit: **282 unique candidates**.
- New verified PDF binaries: **0**.
- Actual new LFS bytes: **0**.
- Manifest remains **2,700 records**, 2,699 downloaded, 1 pending; 2,689 PDF records, 2,688 downloaded PDFs.
- Manifest-declared total bytes: **1,812,055,070**; declared PDF-path bytes: **1,806,789,270**; downloaded PDF-path bytes: **1,805,967,402**.
- Historical coverage remains incomplete.

## 1. New official release: ECCS Advisory 12/2026

Official index: https://courier.cbic.gov.in/advisory.jsp

Official PDF: https://courier.cbic.gov.in/advisory/2026/SEZ%20Advisory.pdf

Official website policy: https://courier.cbic.gov.in/website-policy.jsp

The ECCS advisory index lists row 2 as **Advisory No. 12/SYS/WZU/2026**, dated **28.10.2026**, concerning processing of Special Economic Zone export consignments through courier mode and amending Advisory No. 04/SYS/WZU/2026 dated 29.04.2026. The official PDF text extraction (2 pages) identifies the same advisory number and subject. Page 1 substitutes the table in paragraph 3.4 (Airlines), directing airlines to select shipment type “T” when filing the Export General Manifest in ICEGATE.

Classification: **CBIC Customs operational advisory/public notice**, not an Act, Rule or statutory notification. The document is an administrative instruction modifying an earlier operational advisory.

Date treatment:
- Publication/listing date: **2026-10-28**, verified from the official index.
- Separate issue date: not stated on the PDF first page; left blank.
- Effective/commencement date: no express clause identified; left blank.

### Reproduction permission hold

The official ECCS website policy says direct hyperlinks are permitted without prior permission, but portal material may be reproduced only after proper permission is obtained by email. Third-party copyrighted material requires separate rights-holder permission. No written permission is recorded.

The candidate is therefore queued with:
- `collection_permission=permission_required_before_reproduction`
- `collection_permission_status=permission_required`
- `permission_granted=false`
- policy evidence URL recorded.

**No raw PDF binary was downloaded.** The web PDF text extraction is not a raw-byte validation. The candidate has no verified `%PDF-` signature, final download URL, actual byte count, SHA-256 or LFS pointer. Automated retrieval must remain skipped until written permission is documented.

Queue ID: `cbic-eccs-advisory-12-sys-wzu-2026-20261028`.

### Related Advisory 13/2026 — no requeue

ECCS Advisory No. 13/SYS/WZU/2026 is already downloaded and identity-verified in the live manifest:
- Official PDF: https://courier.cbic.gov.in/advisory/2026/Advisory%20no.13-SYS-WZU-2026.pdf
- Date: 28 October 2026.
- Size: **808,937 bytes**.
- SHA-256: `3ad22ea32eda0af68d47a822d8004eea054466abdbafbcc1bd007fbbae29b811`.
- Live LFS pointer OID and size match the manifest.

It was not requeued. Its prior archived payload is not counted as a new upload in this run.

## 2. Other official-source discovery

- **Income Tax Department/e-Filing:** The official Latest News page currently shows a 27-Oct card describing proposed Seventh Amendment Rules, 2026. This portal wording is not treated as a new enacted/operative instrument. The already archived Gazette Notification 137/2026 remains classified according to its official Gazette text and commencement clause.
  - Latest News: https://www.incometax.gov.in/iec/foportal/latest-news
  - Notification 137/2026 PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf
- **CBIC-GST:** Official homepage/search results accessible; no new dated tax instrument was verified.
- **GST Council:** Official press-release index shows the 57th-meeting recommendations dated 08-Oct-2026. Recommendations and FAQs remain explanatory/nonbinding until implemented by competent legal instruments.
  - https://gstcouncil.gov.in/press-release
- **Supreme Court:** Official homepage/search index accessible; no new substantive tax judgment PDF was verified.
  - https://www.sci.gov.in/latest-orders/
- **ITAT:** Official homepage/listing accessible; visible 30-Oct items are cause/pronouncement lists and bench schedules, not individual substantive judgment PDFs.
  - https://itat.gov.in/judicial/sborders
- **GSTAT:** Official homepage accessible; no new substantive order PDF surfaced.
- **India Code:** Targeted official-domain search did not surface a new 2026 tax Act/amendment publication; historical Act/version candidates remain open.
- **MEA:** Official Indian Treaties Database search result accessible; no new 2026 tax treaty/protocol surfaced. Its visible landing-page metadata says last updated 10-Mar-2025.
  - https://www.mea.gov.in/treaty.htm
- **CBIC Tax Information Portal:** No new official circular PDF obtained. Circular leads 257–264/2026-GST remain unresolved; no third-party copies were promoted.

## 3. Live main/tree/queue/manifest reconciliation

### Live tree

- Main SHA at the final pre-report audit: `136788adbe6fc6f9779bc5185ea09af0ef1033d0`.
- Recursive tree SHA at that audit: `cdb813468e2658ec8f69cb0a0d3db59abbd59ee4`.
- Tree entries: **4,019**, not truncated.
- PDF paths: **2,709**.
- Manifest paths missing from tree: **0**.
- Extra PDF paths: **20**, all sample/fixture PDFs.
- Unmanifested non-sample PDFs: **0**.

The path crosswalk passes. This is not a full binary/LFS payload rehash.

### Manifest

Manifest blob SHA at the audit: `2e53d779fddaaf2ea0a8487d604b9e695231bfaf`.

| Metric | Live value |
|---|---:|
| Manifest records | 2,700 |
| Downloaded records | 2,699 |
| Pending records | 1 |
| PDF records | 2,689 |
| Downloaded PDFs | 2,688 |
| Declared PDF-path bytes | 1,806,789,270 |
| Downloaded PDF-path bytes | 1,805,967,402 |
| Total declared bytes | 1,812,055,070 |

### Queue

- Queue blob SHA: `ba45f48a3897ab8e48fed4d5c46b4f17faff5c28`.
- Queue count: **282 unique IDs**.
- Before this run's Advisory 12 addition: 281.

### Stored collector summary and queue-count mismatch

The latest stored manifest collector summary is timestamped **2026-11-01T01:42:40Z**:
- Attempts: 0.
- Failures: 0.
- New files: 0.
- Bytes downloaded: 0.
- Bytes archived: 0.
- Source-cooldown skips: 92.
- Permission skips: 35.
- Item-retry cooldown skips: 76.

Its `queued_entries` field remains **281**, while the live queue is **282**. This is recorded as a stale queue-snapshot mismatch. The manifest summary was not rewritten to imply the collector processed a later queue snapshot.

## 4. Protected priority LFS pointer checks

Fresh live pointer files were fetched from the recursive tree and compared with the manifest:

| Document | Pointer size | OID/size match |
|---|---:|---|
| Notification 121/2026 | 421,278 bytes | Yes |
| DGIT(Systems) Notification 3/2026 | 929,515 bytes | Yes |
| Notification 137/2026 | 2,070,763 bytes | Yes |
| ECCS Advisory 13/2026 | 808,937 bytes | Yes |

The three tax notifications' pointer OIDs and sizes match their manifest records. The ECCS Advisory 13 pointer also matches. No underlying payload was re-downloaded in this pass.

Metadata corrections now persisted in the live manifest:
- DGIT(Systems) Notification 3/2026: issue date 2026-09-15, portal publication date 2026-09-21, effective date 2026-09-15.
- Notification 137/2026: issue/publication/effective date 2026-10-19.

Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded and were not requeued.

## 5. Source status and cooldowns

### Accessible in web research (not runner probes)

- `courier.cbic.gov.in`: official advisory index and Advisory 12 PDF text accessible.
- `www.incometax.gov.in`: homepage/latest-news accessible.
- `cbic-gst.gov.in`: homepage/search result accessible.
- `gstcouncil.gov.in`: press-release/What's New index accessible.
- `sci.gov.in`: official search index accessible.
- `itat.gov.in`: official homepage/listing accessible.
- `gstat.gov.in`: official homepage accessible.
- `indiacode.nic.in`: targeted official-domain search performed.
- `www.mea.gov.in`: Indian Treaties Database search result accessible.

### Skipped due active cooldowns

- `egazette.gov.in`: strict-TLS cooldown through **2026-11-01T03:35:00Z**.
- `taxinformation.cbic.gov.in`: runner `SSL: CERTIFICATE_VERIFY_FAILED` cooldown through **2026-11-02T01:17:20Z**.
- `www.incometaxindia.gov.in`: HTTP 403 cooldown through **2026-11-01T14:49:00Z**.

No TLS checks were disabled. No source was retried during an active cooldown. **Runner-side source probes this pass: 0.** Web-research accessibility must not be described as GitHub Actions runner connectivity.

## 6. Workflow and automation

- Workflow path: `.github/workflows/ingest-official-pdfs.yml`.
- Configured cron in live YAML: `21 * * * *` UTC.
- Latest workflow-generated commit observed: `e22901c3153da2d9657d4f152fa652fb26d21ef9`, at 2026-11-01T01:34:13Z. It updated metadata/cooldown state; its stored collector summary reports no PDF attempts or new bytes.
- No Actions run ID/URL was exposed by the available connector for that commit.
- Workflow enabled state was not independently verified through a workflow-state API.
- The separate hourly NeuroTrom automation remains enabled with no end date; no schedule change was made.

## 7. Repository commits from this pass

1. Queue Advisory 12 with permission hold: `9f0a5ca5dc3c9de01fa5468a67f1f1e9a2c1ac8b`.
2. Update source registry, host observations, terms review and full tree/manifest snapshot: `46b7599161525c11b8e1b9a8839361cc9b867415`.
3. Update `research/LATEST.md`: `6f370c7950b858d76581d8aadb2c67ef82a8d115`.
4. Update `research/COVERAGE.md`: `136788adbe6fc6f9779bc5185ea09af0ef1033d0`.

The `research/backfill-plan.md` was not changed because this pass added no new historical backfill candidate.

## 8. Highest-value historical gaps remaining

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 1995–2014.
4. Post-2017 GST Acts, Rules, CBIC notifications, circulars and orders.
5. DTAAs, TIEAs and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
8. Reconciliation of 278 archived-but-unindexed records.
9. Full-hash verification beyond 80 checked files across 2,485 tracked LFS objects; `full_hash=false`.

Coverage remains incomplete. No full-archive or ingestion-completeness claim is made.
