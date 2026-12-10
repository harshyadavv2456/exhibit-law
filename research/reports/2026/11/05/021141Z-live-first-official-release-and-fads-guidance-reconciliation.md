# Live-first official-release and FADS guidance reconciliation — 5 November 2026, 02:41 IST

## Executive delta

**New primary-verified tax-law instruments: 0. New substantive tax judgments: 0. New PDF queue IDs: 0. New verified PDFs: 0. Actual new LFS bytes: 0.**

The current Income Tax Department homepage exposes two operational updates not previously represented as separate source-registry records:
1. Form 3 under the Foreign Assets of Small Taxpayers Disclosure Scheme (FADS), 2026 is now stated to be available for online filing. Its official user manual was opened and identity-checked as HTML.
2. The new integrated payment module announcement says payments under the Income-tax Act, 1961 (dues up to FY 2025-26) and Income-tax Act, 2025 (Tax Year 2026-27 onwards) are supported in one interface.

Neither announcement displays a publication date or a static PDF attachment. Both were catalogued as HTML-only operational guidance in the source registry; no PDF queue candidate or media claim was created. The existing FADS queue record was enriched with the Form 3 page and manual URLs.

## 1. Live repository state at start

- Main SHA: `8f86c46f04660751623fa736191f35a27cc23f99`
- Recursive tree SHA: `def9b6df52328c05b6901ed5bebabd1e921023b6`
- Tree entries: 4122, untruncated.
- Queue blob: `552c781286c0137265bad0e69ffc57cbf28fd8f7`
- Manifest blob: `ab8c609b5516a6d844ce8cea2196b07f755fa0ed`
- Source registry blob: `90137191ef4d21ee4410f684a5506e0ffa4a8f2c`
- LATEST blob: `8b31649cd43629697e6b167c8c1296521c7f7b38`
- COVERAGE blob: `bdc35da50dcf6776d2e7ed9762b76e809b74ec44`
- Backfill plan blob: `9623c1e4b4252818b1353d7d2700d988c18a750e`
- Workflow blob: `a22d9ce90950876d916e6e5de9695d65ccb3a2fa`

### Queue

- 380 records; 380 unique IDs.
- 251 have `pdf_url`; 129 do not.
- Zero duplicate or missing IDs.
- The six 2009–2013 Finance Bill/direct-tax candidates from the previous checkpoint remain permission-held. They have `candidate_pdf_url` only and blank `pdf_url`.

### Manifest

- 2,704 records; 2,703 downloaded; 1 pending.
- Declared bytes: 1,814,974,366.
- Downloaded-record declared bytes: 1814152498.
- Pending record: Titanium Dioxide Gazette 277401, awaiting identity verification.
- Manifest blob and content were not modified.

### PDF tree and LFS

- 2713 PDF paths.
- 2446 pointer-sized PDF blobs (including 20 sample/fixture paths).
- 267 legacy raw PDF Git blobs totalling 258,143,183 Git blob bytes.
- Last full LFS audit: 2,490 tracked objects, 80 payload hashes checked, 278 archived-but-unindexed. Full payload SHA-256 and path/manifest reconciliation remains incomplete.
- The raw Git blob bytes are not LFS payload bytes.

## 2. New official-source findings

### Income Tax Department

Official [Latest Updates](https://www.incometax.gov.in/iec/foportal/) still shows 03-Nov-2026 as the latest dated substantive entry: CBDT Notification 139/2026, G.S.R. 961(E), dated/effective 30-Oct-2026. It remains queued, not archived.

The [FADS landing page](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers) states Form 3 is available online. The [Form 3 page](https://www.incometax.gov.in/iec/foportal/newdownloads/form3) and [Form 3 user manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um) were inspected. The manual states:
- Form 3 is the declarant's payment intimation under Rule 7.
- Form 4 is the authority's certification order under Rule 8.
- Initial payment is due within two months from the end of the month in which Form 2 is received.
- A further period of up to two months is available with simple interest at 1% per month or part of a month.
- Form 3 is a one-time online filing.
- No publication/revision date is displayed on the manual page.

The [Form 1 FAQ](https://www.incometax.gov.in/iec/foportal/newdownloads/form1/of%20fast-ds-faq) and [payment manual](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%20of%20small%20taxpayers-um) remain HTML guidance. The page's PDF icons resolve to SVG assets, not actual PDF attachments. No direct official PDF binary was found.

The homepage also announces the [integrated payment module](https://www.incometax.gov.in/iec/foportal/), supporting Act 1961 dues through FY 2025-26 and Act 2025 payments for Tax Year 2026-27 onwards. The announcement has no displayed publication date or separate PDF/manual. It is operational portal guidance, not an amendment.

The [official Website Policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies) page permits accurate reproduction with prominent source acknowledgement and excludes third-party IP; its hyperlinking policy separately restricts links to the portal without prior permission. The source URLs remain internal metadata only.

### CBIC / GST

The last confirmed dated CBIC Tax Information Portal batch remains 28-Oct-2026. The direct portal open timed out in this web check. Actions #697 fetched the CBIC-GST sitemap/home and courier advisory/news pages without finding a new candidate.

### eGazette

Actions #697 strict-TLS listing discovery found zero new candidates. Gazette 277657 remains a secondary-only lead whose linked official PDF timed out. Gazette 277668 remains listing metadata without exact title/instrument/PDF identity. Neither is archived.

### DGTR / SETU

The official [SETU Notifications table](https://setu.dgtr.gov.in/Notifications) currently lists:
- Caprolactam AD/OI/052/2026 — 04-Nov, PUC/PCN methodology.
- Soda Ash QR/OI/001/2026 — 04-Nov, final findings.
- Pentaerythritol AD/OI/062/2026 — 04-Nov, PUC/PCN methodology.
- Copper Tubes/Pipes CVD/SSR/001/2026 — 04-Nov, questionnaire-response extension.
- Copolymer Polyol AD/OI/067/2026 — 02-Nov, PUC/PCN methodology.

All are already queued. These are procedural/finding materials, not operative Central Government duty-imposition notifications. Future-dated 06–08 Nov rows were excluded. DGTR reproduction permission remains required.

### GST Council and courts/tribunals

- [GST Council press releases](https://www.gstcouncil.gov.in/press-release): 57th-meeting recommendations dated 08-Oct remain the latest visible meeting material; recommendations are nonbinding until implemented.
- [Supreme Court cause list](https://www.sci.gov.in/cause-list/): 05-Nov material is cause-list/index content; no new substantive tax judgment was verified.
- [Delhi High Court latest judgments](https://www.delhihighcourt.nic.in/web/judgement/fetch-data): current page shows 03-Nov entries. The earlier CUSAA 92/2025 lead remains a metadata-only watchlist item; no judgment PDF was fetched or archived because the Court's terms restrict systematic downloading/storage for database creation and require prior written permission.
- [ITAT](https://itat.gov.in/): current 04-Nov cause/revised lists and 03–04 Nov pronouncement schedules are not individual judgment bodies.
- GSTAT: four runner-side endpoints failed strict TLS with certificate-verification errors; current web open timed out.
- CESTAT: case-law search remains CAPTCHA-gated; no bypass.

## 3. Actions #697 — actual media result

[GitHub Actions #697](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41908014018) completed successfully as a **manual workflow_dispatch**, not a scheduled execution.

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 309 |
| Per-item cooldown skips | 9 |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Pending constituent mappings | 2 |
| Pending explicit identity rechecks | 1 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. The successful workflow conclusion did not represent new ingestion.

Runner discovery checked 40 portal pages. It recorded 7 index failures, 4 GSTAT strict-TLS failures and 3 DGTR catalogue-node timeouts. The 9 item cooldown skips affected eGazette and Income Tax. No TLS/CAPTCHA/permission bypass was used.

## 4. Protected notifications and retry

- Notification 121/2026 remains downloaded: 421,278-byte payload; manifest SHA-256 and LFS pointer OID/size match.
- DGIT(Systems) Notification 3 of 2026 remains downloaded: 929,515-byte payload; manifest SHA-256 and LFS pointer OID/size match.
- Neither was requeued.
- Notification 139/2026 remains pending LFS ingestion and pointer validation. Its previously verified separate binary was 320,031 bytes with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`. Its next eligible retry is **2026-11-05 10:33:31 UTC (16:03:31 IST)**. It is not archived.

## 5. Historical backfill

No new historical candidates or PDFs were added in this run. The six 2009–2013 Finance Bill/direct-tax components remain queued with rights holds. Highest-value remaining gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise enacted Finance Acts, Bills and memoranda.
4. Original CGST/IGST/UTGST/GST Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU protocols.
7. Annual forms, schemas, validation rules and instructions.
8. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, subject to source terms.
9. Full LFS pointer/payload SHA-256/path/manifest crosswalk and legacy raw-PDF review.

No subject/year catalogue is declared complete.

## 6. Scheduling health

- Repository workflow YAML still declares `21 * * * *` UTC.
- Latest observed scheduled run remains [#683](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41858365618), created 15:30:01Z on 4-Nov.
- Latest run #697 is manual. No later scheduled event appeared in the latest 100-run schedule listing; the repository workflow enabled-state API flag remains unverified.
- Next configured cron slot: 21:21Z on 4-Nov (02:51 IST on 5-Nov).
- The separate hourly NeuroTrom automation remains enabled with no end date and is in progress.

## 7. Repository changes in this checkpoint

The intended metadata-only update:
- enriches the existing FADS queue record with Form 3/FAQ/manual source URLs and the current HTML-only observation;
- adds two HTML-only source-registry records (Form 3 user manual and integrated payment module announcement) and refreshes the existing FADS guidance records;
- updates the current run/coverage/backfill summaries and this report.

The manifest, PDF binaries, LFS objects and authoritative workflow YAML remain unchanged.

**Media delta: 0 newly verified PDFs; 0 actual new LFS bytes.**
