# Live-first release sweep, historical source resolution and Actions retry — 8 November 2026, 15:02 IST (09:32 UTC)

## Executive result

- **Newly published binding tax instruments confirmed: 0.**
- **New substantive tax judgment bodies confirmed: 0.**
- **New official guidance candidates confirmed: 0.** Two Income Tax help/video pages surfaced with an 08-Nov review date, but their underlying content dates are 25-Jul-2022 and 23-May-2025; the page footer renders a dynamic “current time”. They were not treated as new publications.
- **Historical backfill:** two existing CBDT explanatory-circular candidates were enriched with exact alternate official India Code PDF URLs after the first-page text identity was checked.
- **New verified PDF binaries: 0. Actual LFS bytes added: 0.** The India Code results were parsed web text, not raw downloaded PDF binaries.
- **GitHub Actions run #870 attempt 4 again failed before any workflow step.** Runner ID 0, zero steps, and log retrieval returned `404 BlobNotFound`; the collector did not execute.

## Live repository state

At run start, the live `main` SHA was `67486481c8edbc9bd97dc82456de81398b393774`; the recursive tree contained 4,244 entries and was not truncated. Start-of-run blob SHAs:

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `c338dfded336a934357ed41ee59192ea9ae956ac` |
| `research/download-manifest.json` | `e238eb461c60365066294b7d55cb9f8f06e3770e` |
| `research/source-registry.json` | `d881f52626c47b87d8cab246f0c79a04e83c32f4` |
| `.github/workflows/ingest-official-pdfs.yml` | `61c0968cde5001f7bba0e2ddeae02926a46642f3` |
| `research/LATEST.md` | `f5937bf2546e38ae1e75a415212d0b3325087172` |
| `research/COVERAGE.md` | `af528a15168080e25b63262aa99e2bb0f4797505` |
| `research/backfill-plan.md` | `23e65600372e8dd85a610934c285ec8cab1e7a4e` |

The queue update was committed as [`0f358985edb596eb0836d696bc14e481b97ebb8a`](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/0f358985edb596eb0836d696bc14e481b97ebb8a). It changed only metadata/source resolution, not media.

| Live item | Value after queue update |
|---|---:|
| Queue records / unique IDs | **874 / 874** |
| Duplicate IDs | **0** |
| Direct PDF URLs | 325 |
| Candidate PDF URLs | 58 |
| Candidate-only PDF URLs | 53 |
| No direct/candidate PDF URL | 496 |
| Queue UTF-8 bytes | **3,908,882** |
| Manifest records | **2,708** |
| Downloaded-status records | **2,707** |
| Pending identity-verification records | **1** |
| Manifest-declared bytes | **1,816,515,074** |

The manifest blob SHA remains `e238eb461c60365066294b7d55cb9f8f06e3770e`. Its embedded last-run summary remains dated 7-Nov 14:16:57 UTC. It was not refreshed because no collector run or media ingestion occurred.

## Current-release discovery

| Official source | Result |
|---|---|
| [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Latest dated items remain Notification 141/2026 (published 06-Nov; already in manifest), Notification 139/2026 (03-Nov; already represented), and the 27-Oct Seventh Amendment Rules proposal. No later binding instrument confirmed. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Official homepage and HSNS list responded. Visible HSNS 2026 notifications and the HSNS Act are already represented; no newer tax instrument confirmed. |
| [GST Council press releases](https://www.gstcouncil.gov.in/press-release) | The 57th Meeting recommendations dated 08-Oct remain the latest press release. Recommendations are nonbinding until implemented by operative instruments. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Three 06-Nov orders uploaded 08-Nov at 11:22 IST concern Bar Council/other non-tax matters. No new tax judgment body. |
| [eGazette](https://egazette.gov.in/) | Search surfaces show 06-Nov extraordinary and 07-Nov weekly Gazette entries; no new tax instrument identity confirmed. Direct web open timed out. The prior runner-side certificate failure remains unresolved; TLS was not bypassed. |
| [ITAT Notice Board](https://itat.gov.in/judicial/notice_board) | 06-Nov pronouncement/cause-list PDFs are listed, but the direct page timed out and no individual substantive order body was resolved. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Previous direct open returned HTTP 502; no new item was confirmed. |
| CESTAT | Search remains CAPTCHA-gated; no CAPTCHA bypass was attempted. |

## Historical source resolution — two existing circular candidates

Both items remain classified as **CBDT explanatory circulars/guidance**, not enacted Finance Acts. Their first-page identity and date were confirmed from the official India Code-hosted PDF text. This is not binary validation.

### CBDT Circular No. 01/2011 — Finance Act, 2010 explanatory notes

- Date and identity: Circular No. 01/2011, F.No.142/1/2011-SO(TPL), dated **6-Apr-2011**.
- Alternate official PDF: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_1_2011_dated_6_4_2011.pdf&type=circular
- The first page identifies the CBDT circular and explains the direct-tax provisions of the Finance Act, 2010.
- Original Income Tax India URL retained in queue history: https://incometaxindia.gov.in/communications/circular/910110000000000770.pdf

### CBDT Circular No. 03/2014 — Finance Act, 2013 explanatory notes

- Date and identity: Circular No. 03/2014, F. No. 142/24/2013-TPL, dated **24-Jan-2014**.
- Alternate official PDF: https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_3_2014_dated_24_1_2014.pdf&type=circular
- The first page identifies the CBDT circular and explanatory notes to the Finance Act, 2013; the document text identifies Finance Act 2013 as Act No. 17 of 2013.
- Original Income Tax India URL retained in queue history: https://www.incometaxindia.gov.in/documents/20117/6507196/910110000000000567.pdf/9b429ef6-bee7-ae78-d68c-a69e4e398102?t=1762865535852

**Rights/media status for both:** `terms_review_pending`. The India Code portal says content is provided by Government Ministries/Departments, but no general reproduction licence was verified. The alternate URLs were added to the live queue; no download was attempted. No raw binary, `%PDF-` signature, actual byte count, SHA-256 or LFS pointer was verified. They must not be marked archived.

## Protected LFS pointer checks

The live tree still contains LFS pointers matching the manifest rows:

| Document | Pointer blob size | LFS payload size | SHA-256 / LFS OID |
|---|---:|---:|---|
| CBDT Notification 121/2026 | 131 bytes | 421,278 bytes | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3 of 2026 | 131 bytes | 929,515 bytes | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

The pointer OIDs and declared sizes match their manifest `media_verification` records. This is a pointer/manifest consistency check, **not** a fresh payload download or a new verification. Neither item was requeued.

## Actions and ingestion

- Workflow: `.github/workflows/ingest-official-pdfs.yml`; the live YAML still declares cron `21 * * * *` UTC.
- Run: [Actions #870](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42459406390), manual dispatch, attempt **4**.
- Job: `128689999000`; completed with failure at 09:29:39 UTC.
- Runner ID: **0**; steps: **0**; log download: **404 BlobNotFound**.
- The collector did not execute. Collector attempts: **0**; collector download failures: **0**. These zeros mean no collector work occurred, not a successful no-op ingestion.
- No runner-side host reachability tests were possible in this attempt.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and full amendment history; Income-tax Act, 2025 versions and commencement history.
2. Original enacted Finance Acts, Bills and explanatory memoranda by year (including unresolved 2010–2014 originals).
3. Income-tax Rules, 1962 and 2026, amending notifications and corrigenda.
4. CGST/IGST/UTGST/Compensation Acts, post-2017 amendments, Rules, CBIC notifications/circulars/orders.
5. DTAA/TIEA/MoU treaties and protocols, with amendment and effective-date history.
6. Substantive searchable SC/HC/ITAT/CESTAT/GSTAT judgment/order corpus. NAA/GSTAT page 14 remains inaccessible; CESTAT is CAPTCHA-gated; ITAT list leads are not individual orders.
7. Reconcile the unmanifested ordinary-Git Finance Act 2025 PDF path; do not infer binary identity from filename or size.
8. Complete a full LFS payload audit; the current manifest totals and pointer sizes are not a substitute for re-verifying every payload.

## Next actions

- Resolve the India Code upload-host reproduction terms before any binary retrieval of the two circulars.
- Keep live-release discovery ahead of historical work on every run.
- Retry the collector only through the existing scheduled workflow/authorized Actions API; retain strict TLS and do not treat a zero-step run as ingestion.
- Continue the year/subject catalogue reconciliation. Coverage remains incomplete.

