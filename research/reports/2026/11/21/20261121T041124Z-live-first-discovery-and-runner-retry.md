# Live-first Indian tax-law discovery and runner retry — 21-Nov-2026 09:41 IST / 04:11:24Z

## Executive result

- New official tax-law publications with a verified publication date after the previous source check at 03:25:23Z: **0**.
- New queue candidates: **0**. New verified PDF binaries: **0**. Actual LFS payload bytes added: **0**. Collector attempts: **0**. Document retrieval/validation failures: **0** (the collector did not start).
- No legal classification was changed from a title or index row. The 20-Nov eGazette entries 278085/278098 remain unresolved listing candidates; the claimed CBIC 37/2026-Customs and Circular 48/2026-Customs paths remain third-party-derived leads that could not be identity-verified on the official portal.
- The four Income Tax Department PDFs discovered in the prior 03:25Z pass (Notifications 142/143/144 of 2026 and FAST-DS Supplementary FAQs) remain rights-held and media-unverified. They are not new publications in this interval.

## Official-source discovery

| Official source | Result in this check | Interpretation |
|---|---|---|
| [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Responded. Latest dated statutory cards remain Notification 141/2026 (04-Nov; posted 06-Nov) and Notification 139/2026 (30-Oct; posted 03-Nov). | No new dated CBDT statutory release surfaced. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Search index still surfaced 28-Oct-2026 notifications; direct homepage and the two candidate paths timed out/inaccessible. | No new notification/circular body or alternate binary was verified. |
| [CBIC homepage](https://www.cbic.gov.in/) | Responded; “What’s New” includes a draft Warehousing Operations Regulations, 2026 comments item and older notices. | Draft consultation material is not enacted law; no new dated instrument verified. |
| [GST Council press releases](https://gstcouncil.gov.in/press-release) | Responded; latest listed press release is 08-Oct-2026 recommendations of the 57th meeting. | Recommendations are nonbinding until implemented through an operative instrument. |
| [GST Council OM, F.No.1414/Re-constitutionofofficerscommittees/GSTCS/2026](https://gstcouncil.gov.in/sites/default/files/2026-11/document_8_0.pdf) | Official PDF text view identifies an Office Memorandum dated 03-Nov-2026. | Already queued as administrative GST Council material with prior-permission hold; not new in this interval and not archived. |
| [eGazette](https://egazette.gov.in/) | Homepage and direct 278085/278098 PDF URLs timed out/inaccessible through the web reader. | Existing candidates remain unresolved. Prior runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains the last runner result; TLS was not weakened. |
| [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) | Page responded with “No records found”. | No substantive tax order body verified; this does not prove the court had no orders. |
| [ITAT](https://itat.gov.in/) | Search result showed a 20-Nov Mumbai pronouncement list and future cause lists. | Lists are not signed individual orders; no substantive decision body verified. |
| [Income Tax Department sitemap](https://www.incometaxindia.gov.in/en/sitemap) | Responded and exposes Act 1961/2025, Rules 1962/2026, Finance Acts and Finance Bills catalogue families. | Historical catalogue discovery only. The section-level Act 1961 pages found are amended versions, not the original/as-enacted binary. |

The official CBIC portal paths suggested by a third-party source — `/view-pdf/1010834/ENG/Notifications` and `/view-pdf/1003360/ENG/Circulars` — were opened directly on `taxinformation.cbic.gov.in`, but neither could be fetched. They remain unverified, unqueued and unclassified. No third-party mirror was used as an archive source.

## Live repository state

- Main: `d2b945ea87fd84be54f4e670f1ef269048a6f688`; live recursive tree contained 4,456 entries.
- Queue blob SHA: `a49133babaed99e7837a475bb12c6c19bb29dd9c` (4,496,392 bytes). The connector returned blank content for this oversized JSON file. Last parsed snapshot: 1,018 unique records; 373 direct PDF URLs; 103 candidate URLs (98 candidate-only); 547 without a PDF URL. Last parsed update: 2026-11-20T14:52:35Z.
- Manifest blob SHA: `66e9d68372efdd89abf30183679bfa7c59648fb8` (5,309,966 bytes). The connector returned blank content. Last parsed snapshot: 2,716 records / 2,714 unique IDs / 2 duplicates; 2,715 downloaded-status / 1 pending; 1,820,669,294 declared bytes (1,819,847,426 downloaded-status and 821,868 pending). These are manifest claims from the last parsed snapshot, not a fresh JSON parse or archive-wide payload verification.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain marked downloaded in the last parsed manifest snapshot. Their live LFS pointer files match the recorded OIDs and sizes (421,278 and 929,515 bytes respectively). The LFS payloads were not materialized or rehashed; neither was requeued.
- New verified PDFs: **0**. Actual LFS payload bytes uploaded: **0**. Pointer sizes are not counted as uploaded payload bytes.

## Actions and runner

- [Workflow run #994](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44861729677), attempt 2, was an authorized rerun of the failed job. It completed with failure before runner allocation. Job ID `136726947792` had zero steps; log retrieval returned 404 `BlobNotFound`.
- Attempts #993 and #994 attempt 1 also failed before runner allocation. The last directly observed scheduled run is #990; later visible failures were push-triggered. No runner-side source host can be marked as working or failing from this check.
- The authoritative workflow still declares `21 * * * *` UTC, strict TLS and live-source discovery before ingestion. No schedule or automation setting was changed.

## Historical backfill priorities

1. Original/as-enacted Income-tax Act 1961 and complete amendment, commencement and savings history.
2. Original Income-tax Rules 1962, S.O. 969(E), and amending notifications/corrigenda; Income-tax Rules 2026 versions and transition.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and original Finance Act 2010.
4. Income-tax Act 2025 commencement, transition, amendments, annual forms, schemas and validation rules.
5. As-enacted CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules, notifications, circulars, orders and corrigenda.
6. DTAA/TIEA/MoU texts, protocols, entry-into-force and effective-date histories.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or pronouncement notices.
8. Reconcile 21 unmatched LFS pointers, the unmanifested Finance Act 2025 PDF pointer, pending Titanium Dioxide 277401 identity and 278 archived-but-unindexed records.

**Coverage remains incomplete.** No subject/year catalogue family is declared complete.
