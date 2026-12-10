# Live-first official release sweep and CBIC PDF-link resolution

Checked: 4 November 2026, 07:03:19 UTC (12:33:19 IST). Discovery window: 06:04:36–07:03:19 UTC.

## Delta

- New primary-verified tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New queue IDs: **0**; the queue remains **332 unique IDs, zero duplicates**.
- Two existing secondary-only CBIC candidates were enriched with exact official Tax Information Portal PDF link targets. Both official endpoints returned **502 Bad Gateway** in web retrieval. The exact URLs were not tested from the Actions runner. No official PDF body or binary was retrieved; dates, G.S.R. identifiers and legal-effect details remain secondary-reported only. Both candidates remain unverified and under source-terms review.

### Existing CBIC candidates enriched — not new queue entries

1. **Notification No. 04/2026–Central Tax (not Rate)** — secondary sources report issue date 26 October 2026, G.S.R. 918(E), and commencement on 1 January 2027. The reported amendment concerns Notification 13/2020–Central Tax under rule 48(4). Official PDF link target: https://taxinformation.cbic.gov.in/view-pdf/1010781/ENG/Notifications. The endpoint returned 502 in web retrieval. Secondary provenance: https://ecomca.in/updates/gst/gst-notification-04-2026-central-tax/.
2. **Notification No. 05/2026–Central Tax (not Rate)** — secondary sources report issue date 26 October 2026, G.S.R. 919(E), and general commencement on 1 November 2026, with some provisions reportedly commencing on 1 December 2026 and 1 April 2027. The reported subject is the CGST (Amendment) Rules, 2026, including new rule 14B and amendments affecting registration, cancellation and refunds. Official PDF link target: https://taxinformation.cbic.gov.in/view-pdf/1010782/ENG/Notifications. The endpoint returned 502 in web retrieval. Secondary provenance: https://ecomca.in/updates/gst/gst-notification-05-2026-central-tax/.

These are distinct from the already queued 04/2026-Central Tax (Rate) and 05/2026-Central Tax (Rate) candidates. The non-rate candidates retain blank primary publication/effective-date fields, primary_source_verified=false, direct_pdf_binary_verified=false, media_archived=false and permission_granted=false. No third-party copy was used as archive media and no legal classification was changed.

## Official-source sweep

- **CBDT / Income Tax e-Filing:** No release newer than Notification 139/2026 (G.S.R. 961(E), instrument dated 30 October and listed 3 November) was identified. Its official PDF text confirms Rule 189A and Form 112A; it is already queued, not archived. Next eligible retry is 09:23:34 UTC (14:53:34 IST), not yet eligible.
- **CBIC:** The Tax Information Portal latest dated batch remains 28 October in the inspected index. The two direct CBIC PDF endpoints returned 502 in web retrieval. The runner's 06:41 sweep had a strict-TLS failure on a different Tax Information Portal path (/explore-hsns-cess); the exact URLs were not runner-tested. Legacy cbic-gst.gov.in homepage/sitemap and courier indexes worked in Actions but yielded no new candidates.
- **eGazette:** Actions #675 skipped live listing under active cooldown; no rows parsed. Last successful listing observation was Actions #673: five rows parsed, three relevant, all already represented. Cooldown through 08:35:47 UTC. TLS verification remains enabled.
- **GST Council:** 57th-meeting recommendations dated 8 October remain latest; recommendations and FAQs are nonbinding unless implemented through operative instruments.
- **Supreme Court:** 4 November All Updates material is procedural/listing content; no new substantive tax judgment body or direct judgment PDF verified.
- **ITAT:** 4 November cause/revised lists and 3–4 November pronouncement lists are schedules, not decision bodies; no new substantive order PDF verified.
- **Delhi High Court:** 4 November list schedules 22 CUSAA appeals for 14:30 IST. At this checkpoint they are future matters, not judgments. Systematic DHC media collection remains held pending written permission or documented legal review. No case-level queue entries or media were created.
- **GSTAT:** Four official listing paths failed strict TLS at 06:49 with SSLV3_ALERT_HANDSHAKE_FAILURE. No TLS bypass. NIC e-Filing Orders/Judgement route remains unresolved.
- **DGTR:** Three official catalogue nodes timed out at 06:49. The 2 November Copolymer Polyol PUC/PCN communication is already queued as procedural trade-remedy material, not a duty notification; prior written reproduction permission remains required.
- **CESTAT:** Official display board reachable; final-order search remains CAPTCHA-gated. No bypass.
- **India Code:** No new historical candidate. The Finance Act 2010-labelled upload contains only sections 78–82 amending the CST Act, not the complete Finance Act. Original Finance Acts 2010–2014 and four original GST Act candidates remain unresolved.
- **Treaties:** No new DTAA/TIEA/MoU protocol verified; MEA catalogue freshness and terms remain limitations.

## Actions and ingestion verification

Scheduled GitHub Actions run #675 completed successfully: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41786660926. Run ID 41786660926, job ID 126431112320, 06:36:34–06:41:56 UTC.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 262 |
| Source cooldown skips | 8 |
| Per-item retry cooldown skips | 1 |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media/identity failures | 0 |

The 34,807,855 bytes are existing payloads reverified, **not new uploads**. The runner checked 40 official portal pages and queued zero candidates. That run recorded six index failures: four GSTAT certificate-verification failures, one DGTR homepage timeout and one Tax Information Portal TLS failure on explore-hsns-cess.

A later repository/manifest refresh at 06:49:20 UTC records zero attempts, zero new files, zero bytes downloaded/archived, zero ingestion failures, 262 permission skips, eight source-cooldown skips and one per-item cooldown skip. Its 06:49:09 portal summary records seven index failures: four GSTAT TLS handshake failures and three DGTR catalogue timeouts. This is a later manifest/portal refresh, not a separate Actions run.

A successful workflow conclusion represents successful checks and skips, **not successful new ingestion**.

## Live archive and integrity snapshot

| Measure | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Total manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue candidates | 332 |
| Unique queue IDs / duplicates | 332 / 0 |
| Queue candidates with PDF URLs after enrichment | 218 |
| Queue candidates without PDF URLs | 114 |
| Queue serialized UTF-8 bytes after update | 1,198,578 |
| Recursive tree entries | 4,097 (untruncated) |
| PDF paths in tree | 2,713 |
| Missing manifest PDF paths | 0 |
| Extra sample/fixture PDF paths | 20 |

The latest integrity snapshot at 06:49:46 UTC reports **2,490 tracked LFS objects**, zero pointer-only documents, 2,437 manifest files on disk, 80 payload hashes checked, 2,428 indexed records, 278 not indexed and zero stale index records. Full LFS payload-hash audit remains incomplete. One pending manifest PDF is on disk but unverified: Gazette 277401 (Titanium Dioxide), 821,868 bytes.

### Protected notifications

- **Notification 121/2026:** downloaded; 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. Live LFS pointer OID and size match.
- **DGIT(Systems) Notification 3 of 2026:** downloaded; 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. Live LFS pointer OID and size match.
Actions #675 reverified both actual payloads and first-page identities as part of its 30-object priority batch. Neither document was requeued.

**Notification 139/2026** remains queued, not archived. Its previously separately verified binary is 320,031 bytes with SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a, but it has no manifest archive record or LFS pointer. Next eligible retry: **09:23:34 UTC (14:53:34 IST)**. No early attempt was made.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Complete year-wise Finance Acts, Bills and explanatory memoranda, especially 2010–2014.
4. Original/as-enacted CGST, IGST, UTGST and Compensation Acts, plus post-2017 amendments and CBIC Rules/notifications/circulars/orders.
5. DTAA/TIEA/MoU texts and protocols, with versions and effective dates.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders, subject to each source's terms and access controls.
8. LFS payload-hash reconciliation and indexing of 278 archived-but-unindexed records.

No subject/year catalogue family is complete.

## Repository changes in this checkpoint

- Updated two existing CBIC secondary leads with exact official PDF link targets and explicit 502/rights/identity limitations; no new IDs or media.
- Updated source registry, LATEST, COVERAGE and backfill plan.
- Download manifest unchanged.
- No PDF binary or Git LFS object added, deleted or modified.
- Ingestion workflow unchanged.

The separate hourly automation remains enabled with no end date. Latest observed schedule-triggered repository Actions run is #675; workflow YAML cron remains 21 * * * * UTC.
