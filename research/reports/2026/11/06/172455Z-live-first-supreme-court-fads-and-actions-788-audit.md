> **Correction (2026-11-06 17:31:24 UTC):** I re-read the raw Actions #788 job log. It contains 36 successful PAGE entries and 14 INDEX FAIL entries: 4 GSTAT certificate-verification failures and 10 DGTR node timeouts. This corrected version supersedes the earlier 35/15 and 11-timeout figures.

# Live-first official-release sweep and Actions audit

Run check: 2026-11-06T17:24:55Z (2026-11-06 22:54:55 IST)
Main at start: 2e5715b7192a850a773583db809cbed14489713c
Tree at start: 4a4276a978d1d9a80b5a0503fad78c015a58f32d
Report path: research/reports/2026/11/06/172455Z-live-first-supreme-court-fads-and-actions-788-audit.md

## Executive result

- Newly unrepresented official tax-law publications: **0**.
- Newly added queue IDs: **0**.
- Newly verified PDFs: **0**.
- Actual new Git LFS payload bytes: **0**.
- The latest Supreme Court batch contained 16 tax-related listing candidates; all 16 were already present in the queue.
- The official Income Tax e-Filing portal exposes the Notification 141/2026 news entry and its linked two-page PDF text. Identity is confirmed, but runner-side binary signature, hash and LFS validation remain pending, so it is **not archived**.

## Live repository snapshot

| Item | Live value |
|---|---:|
| Queue records | 477 |
| Unique queue IDs | 477 |
| Duplicate IDs | 0 |
| Blank IDs | 0 |
| Direct PDF URLs | 312 |
| Candidate PDF URLs | 10 |
| Supreme Court HTML viewer URLs | 41 |
| Listing-page-only URLs | 114 |
| No official document link | 0 |
| Queue UTF-8 bytes after metadata update | 1810149 |
| Manifest records | 2706 |
| Downloaded-status records | 2705 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1815976514 |
| Downloaded-record declared bytes | 1815154646 |
| Pending-record declared bytes | 821868 |
| Recursive tree entries | 4,178 |
| PDF paths in tree | 2,715 |
| Official PDF paths | 2,428 |
| Sample PDF paths | 20 |

The manifest byte totals are declarations, not a claim that every PDF has been independently revalidated in this run. Full LFS payload/hash/path reconciliation remains incomplete.

## Official release discovery

### Supreme Court

Official source: https://www.sci.gov.in/latest-orders/

The latest visible listing upload was 6 November 2026 at 19:20:34 IST. Actions #788 examined 18 listing candidates, 16 tax-related. All 16 already had queue records; no new IDs were needed and no direct official PDF URL was resolved.

Reconciled queue set:
- Income-tax matters: CIT (Judicial)-3 v. Standard Operating Procedure of the Income Tax Department; DCIT v. Daiwa Portfolio Advisory; PCIT v. Sunil Babulal Doshi; ITO Ward 1, Eluru v. Bala Sreenivasa Rao; PCIT v. Cholamandalam MS General Insurance; and PCIT Valsad v. Maheshwari Logistics.
- Connected tax matters: Madras Race Club v. Union of India and Arjun Flour Mills v. State of Odisha Finance Department.
- Customs matters: GX India; ABB India; Sindhu Lakshmi Impex; Savita Oil Technologies; HP India Sales; A.S. Chattha Exim; MLA Metals; and S. Gugan v. Commissioner of Customs.

The sampled Supreme Court viewer returns an HTML loading shell, not PDF media. No substantive holding is inferred from a title.

### Income Tax Department / CBDT

Official source: https://www.incometax.gov.in/iec/foportal/latest-news

The portal lists Notification 141/2026 as published on 6 November, dated 4 November 2026. The linked official two-page PDF identifies S.O. 6016(E) under the Income-tax Act, 2025. It provides no-TDS treatment for qualifying dividends paid by an IFSC aircraft-leasing unit to another such unit, subject to Form 1(N), with deemed effect from 1 April 2026.

Official PDF: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf

This is an existing queue record. The raw runner binary must still pass PDF signature, first-page identity, final URL, actual byte count, SHA-256 and Git LFS pointer checks. The item cooldown remains until 7 November 2026 at 08:46:29 UTC.

The official FADS Form 1 User Manual is an HTML guidance page. It describes the 16 August–31 December 2026 declaration window and Forms 1–4. The guidance candidate is already queued; no new PDF candidate was added. Notification 114/2026 is already represented in the archive.

Notification 139/2026 remains in the manifest. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain protected and were not requeued.

### CBIC / HSNS

Official source: https://cbic-gst.gov.in/advisories-hsns.html

The page lists Advisory 11/2026 dated 24 June 2026 and the HSNS Chartered Engineer Certificate. The HSNS check observed 76 links and 23 PDF links, with no new queue candidates. Form HSNS CE-01 is already a metadata-only candidate; reproduction permission has not been established.

### GST Council, DGTR, Gazette and other sources

- GST Council press releases: latest listed release remains 8 October 2026; no new candidate.
- DGTR / SETU: 6 November final findings and procedural notices remain queued; no new candidate. Reproduction restrictions remain.
- eGazette: strict-TLS listing succeeded; 7 rows examined, 3 relevant, 0 new candidates, 3 already queued. Binary retries under item cooldown were skipped.
- India Code: homepage responded but returned zero parseable links; no new candidate.
- ITAT: current official index material is procedural cause/pronouncement scheduling through 5 November; no substantive tax judgment PDF verified.
- MEA treaty database: not retrieved in this web check; last recorded accessible page update is 10 March 2025. No new tax treaty verified.

## Actions and actual ingestion

### Latest completed manual run — #788

URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42253763927

| Metric | Result |
|---|---:|
| Pages checked | 50 |
| Pages responding | 36 |
| Index failures | 14 |
| GSTAT strict-TLS handshake failures | 4 |
| DGTR individual-node timeouts | 10 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| New LFS payload bytes | 0 |
| Permission skips | 371 |
| Per-item cooldown skips | 10 |
| Existing priority LFS objects reverified | 31 |
| Existing payload bytes reverified | 35,470,260 |
| Priority LFS verification failures | 0 |

The 35,470,260 bytes are previously archived payloads reverified, not new uploads. Two constituent-instrument mappings remain pending and one explicit Titanium Dioxide Gazette 277401 recheck remains pending.

### Latest observed scheduled run — #783

URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42248031597

Run #783 completed successfully with 0 download attempts, 0 failures, 0 new PDFs and 0 new LFS bytes. It reverified 31 priority objects / 35,470,260 existing payload bytes. Its queue checkpoint was 475; the later live main queue is 477.

The workflow YAML continues to declare hourly cron 21 * * * *. The GitHub workflow enabled-state API flag was not independently exposed by the connector in this pass.

## Source health and exact blockers

- GSTAT: four TLS certificate-verification failures (CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate). TLS verification remained enabled.
- DGTR: ten individual catalogue/case-node timeouts; this is a partial-node failure, not a claim that the whole host is down.
- IncomeTaxIndia legacy host: manual cooldown until 7 November 2026, 01:47:53 UTC after eleven HTTP 403 responses and an empty response.
- Notification 141/2026 binary: per-item retry cooldown until 7 November 2026, 08:46:29 UTC; listing and official PDF text are accessible.
- eGazette: listing worked with strict TLS; affected binary candidates remain under item cooldown.
- CESTAT: CAPTCHA-gated; no bypass attempted.
- CBIC Tax Information Portal: current runner access not confirmed; prior 502/TLS issues remain open.
- India Code: homepage returned no parseable links; legacy document media and reproduction status remain unresolved.
- DGTR, CBIC HSNS and GST Council materials: reproduction permission must be checked per item; public availability is not a blanket licence.

## Historical backfill

No historical candidates or historical PDFs were added in this pass. Highest-value unresolved work remains:

1. Original/as-enacted Income-tax Act, 1961 and full amendment history.
2. Income-tax Act, 2025 and Income-tax Rules, 1962/2026, including corrigenda.
3. Finance Acts, Bills and memoranda by year, especially 2009–2013.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST, customs and central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
9. Full LFS payload/hash/path reconciliation, including the separate HSNS audit.

No subject/year catalogue is declared complete. COVERAGE.md and backfill-plan.md require no change from this run because no historical catalogue gap was closed.

## Automation state

The separate NeuroTrom hourly automation was directly checked and remains enabled, with an hourly recurrence and no end date. Its current run was recorded as in progress from 17:12:44 UTC. It was not paused or cancelled.

The repository workflow still declares the hourly cron; its last observed schedule-triggered run #783 succeeded. The workflow enabled-state API flag was not independently verified.

## Files reconciled

- research/download-queue.json — discovery cursor, Supreme Court reconciliation and precise queue URL categories updated.
- research/source-registry.json — current runner/source observations, blockers, Actions run links and archive snapshot updated.
- research/LATEST.md — current checkpoint appended.
- research/reports/2026/11/06/172455Z-live-first-supreme-court-fads-and-actions-788-audit.md — this report.
- research/download-manifest.json — deliberately unchanged because no new PDF passed binary/LFS validation.
- research/COVERAGE.md and research/backfill-plan.md — reviewed; no historical coverage claim changed.

**No archival completeness claim is made.**
