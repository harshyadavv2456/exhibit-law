# NeuroTrom — live-first tax-law discovery report

**Checked:** 24 November 2026, 05:46 IST / 2026-11-24T00:16Z  
**Discovery window:** 2026-11-23T11:39:52Z to 2026-11-24T00:16Z  
**Priority:** newly published official material first; historical backfill remains secondary.

## Executive delta

- **New in-window official tax-law listing records:** 2 — Supreme Court of India order-listing entries uploaded on 23-Nov-2026 after the prior discovery checkpoint.
- **New enacted Acts, Rules, CBDT/CBIC instruments, or GST Council recommendations verified in-window:** 0.
- **New substantive signed tax-judgment/order bodies verified:** 0. The two Supreme Court records are official order-listing/viewer records only; their order bodies were not exposed by the official HTML viewer.
- **New verified PDF binaries:** 0.
- **Actual LFS payload bytes added:** 0.
- **New queue IDs confirmed:** 0. Queue insertion could not be performed or verified because the Actions runner did not execute and the 3.99 MB queue JSON could not be safely parsed by the connected reader. No alternate write route was used.
- **Historical backfill items processed:** 0. No subject/year catalogue family was reconciled.
- No third-party mirror was used. TLS verification was not weakened.

## New official records in the discovery window

The official Supreme Court Latest Orders page exposed these two tax-related records after the previous check at 2026-11-23T11:39:52Z:

1. **The Deputy Commissioner of Income Tax, Circle 3(4), Mumbai v. Shell India Markets Private Limited** — SLP(C) No. 41087/2026; Diary No. 43531/2026; order date 23-Nov-2026; uploaded 23-Nov-2026 at 19:12:02 IST (13:42:02 UTC). Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=435312026&from=latest_judgements_order&order_date=2026-11-23&type=o
2. **The Chief Commissioner of Income Tax (OSD) 1 v. Manish Kumar Radheshyam Nyati (HUF)** — Diary No. 48254/2024; order date 23-Nov-2026; uploaded 23-Nov-2026 at 19:10:26 IST (13:40:26 UTC). Official viewer: https://www.sci.gov.in/view-pdf/?diary_no=482542024&from=latest_judgements_order&order_date=2026-11-23&type=o

The linked pages render as HTML viewer shells with a loading state in the text reader. No direct PDF binary URL, raw `%PDF-` signature, parsed first-page identity, final binary URL, byte count or SHA-256 was verified. Keep both as metadata-only candidates; do not classify their holdings or mark them archived.

The current Supreme Court listing extract also contains older same-day tax/customs/GST entries (including Sneh Lata Sawhney, Bothra Shipping Services, Reliance Industries, Pernod Ricard, Ingram Micro, Samalkot Power, Trans Asian Shipping, Lanxess and Vleadit). Their upload times precede the previous checkpoint and they are not counted as new in this window. The existing `scripts/queue_supreme_court_tax_orders.py` is designed to discover and idempotently queue official tax-relevant listing records while keeping `pdf_url` empty until a direct official binary is verified. That script did not execute in this run.

The official Supreme Court daily cause-list PDF for 23-Nov also lists the Shell India matter for admission. A cause list is scheduling evidence, not the order body: https://api.sci.gov.in/jonew/cl/2026-11-23/M_J_1.pdf

## Other official-source checks

### Gazette

The official eGazette recent-upload results show several 23-Nov gazettes from RBI, BIS, Commerce, Environment and Railways; no Ministry of Finance/Department of Revenue instrument was identified in the visible latest results. The latest tax-specific visible Gazette lead remains the existing CBIC Customs Wing record **CG-DL-E-20112026-278085**, dated 20-Nov-2026, concerning a Customs Act section 7 notification for the Chharchhum bridge. It is not a new in-window item and remains an identity/media-resolution candidate. The prior report records its candidate URL as https://egazette.gov.in/WriteReadData/2026/278085.pdf; no raw binary was verified in this run.

### Income Tax Department / e-Filing

The official e-Filing Latest News listing still shows Notification 141/2026 (dated 4-Nov, listed 6-Nov) and Notification 139/2026 (dated 30-Oct, listed 3-Nov) as its latest dated statutory items. No later dated CBDT instrument was surfaced.

The portal currently exposes Form 1 and Form 3 user manuals and an FAQ for the Foreign Assets of Small Taxpayers Disclosure Scheme, 2026. These are official guidance pages, not new legislation; they describe the scheme in Chapter IV of the Finance Act, 2026 and the Rules notified by CBDT Notification 114/2026 dated 14-Aug-2026. The manuals/FAQ did not expose a publication or last-updated date in the retrieved page text, so they are not counted as new in-window publications. They remain useful guidance-corpus candidates:
- https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um
- https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um
- https://www.incometax.gov.in/iec/foportal/newdownloads/form1%20of%20fast%20ds

### CBIC, GST Council and tribunals

- CBIC Tax Information Portal search results still show **10/2026-Central Tax (Rate)** dated 28-Oct-2026 as the latest visible update. Direct opening of https://taxinformation.cbic.gov.in/ timed out in the web reader. This is not a runner-side test.
- The official GST Council press-release catalogue still lists the 57th Meeting recommendations dated 08-Oct-2026 as its latest entry. Those recommendations are nonbinding until implemented by operative legal instruments.
- ITAT's 23-Nov notice-board material consists of notices, revised cause lists and pronouncement lists; no signed substantive tax decision body was verified.
- GSTAT's homepage announces its E-Journal reporting judgments up to 31-Aug-2026; no newer substantive judgment body was identified.
- Delhi High Court 23-Nov cause-list results include income-tax matters, but cause lists are not judgments or orders.

## Live repository state at check start

- Main commit: `fad2d470c1070a774410501e768769f9af7bcaf0`.
- Main tree: `4df3376edeb83fcc5d23724f67794855102e11e5`.
- Queue blob: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, 3,988,111 bytes. The latest committed backfill-plan checkpoint reports **1,038 unique IDs**; this queue blob is unchanged from the last parsed 1,038-ID snapshot.
- Manifest blob: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes. It is unchanged from the last parsed snapshot: **2,716 records / 2,714 unique IDs / 2 duplicate IDs; 2,715 downloaded / 1 pending; 1,820,669,294 manifest-declared bytes**. These are manifest claims, not new payload verification.
- The last full PDF/LFS crosswalk reported 2,726 PDF paths, 2,459 LFS pointer-like blobs, 267 ordinary Git PDFs and 10 pointer-like paths unmatched to manifest records. This crosswalk was not re-run in this check; pointer-text sizes are not LFS payload bytes.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain marked downloaded in the unchanged manifest. They were not requeued or re-downloaded.

## GitHub Actions and runner status

- Scheduled run [#1008](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45179909414), attempt 3, failed before any step. Job 137844659242 returned `steps: null`; authorized log retrieval returned 404 `BlobNotFound`.
- Manual run [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3, also failed before any step. Job 138113467731 returned `steps: null`; authorized log retrieval returned 404 `BlobNotFound`.
- One authorized rerun of the failed job in #1009 was accepted, but attempt 3 still failed before the first step. The exact pre-step infrastructure cause is unavailable.
- Collector attempts and document-level retrieval failures are **not observed / not measurable** because no collector step ran. No runner-side source-host probe occurred; runner-working and runner-failed host lists are empty for this run.
- The workflow YAML still declares hourly cron `21 * * * *` UTC, with current-release discovery before ingestion and verified TLS enabled. The schedule was not changed or disabled.

## Historical backfill and unresolved coverage

No historical catalogue family was reconciled and no historical PDF was archived. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and its complete amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O. 969(E), 26-Mar-1962 — and every amendment/corrigendum.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete original Finance Act 2010.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, amendment and transition history.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 CBIC Rules/notifications/circulars/orders and state GST instruments.
6. DTAA/TIEA/MoU treaty texts, protocols and entry-into-force/effective-date versions.
7. Signed substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointer paths, duplicate manifest IDs and unindexed archive PDFs.

Coverage remains incomplete. No subject/year family is declared complete.

## Conclusion

Two new official Supreme Court order-listing records were identified in the monitoring window, but their decision bodies and PDF binaries remain unresolved. No new PDF was verified, no LFS bytes were added, and no queue insertion was confirmed because the Actions runner did not execute. The hourly workflow remains configured to retry on later scheduled runs; discovery remains first priority.
