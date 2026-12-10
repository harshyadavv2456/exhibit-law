# Live-first official source check — 8 November 2026, 15:13 UTC

## New-release discovery

One newly listed official customs/trade-remedy procedural candidate was added to the queue as metadata-only:

- **DGTR / SETU, AD/OI/053/2026**, Montelukast Sodium — “Letter regarding clarification of PUC/PCN and extension of time for QR filing-Montelukast”, published **7 November 2026**. The official SETU listing verifies the case identifier, procedural type, product and publication date. It does not expose a document-specific PDF URL or the revised filing deadline. This is a procedural questionnaire-response extension, **not** a duty-imposition notification or tariff amendment. It is held pending exact official media and reproduction-permission review; no download is authorized or claimed.
- Four 8-Nov DGTR entries (AD/OI/049/2026, 046/2026, 057/2026 and 059/2026) were already in the queue.
- The SETU page also displays AD/OI/063/2026 with a **12-Nov-2026** publication date. Because that date is in the future relative to this 8-Nov check, it was excluded.
- Income Tax e-Filing Latest News still shows Notification 141/2026 (dated 4-Nov, published 6-Nov; effective 1-Apr-2026) and Notification 139/2026 (dated 30-Oct, published 3-Nov); both are already represented. The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted Rules.
- CBIC Tax Information Portal's latest visible dated item remains Notification 10/2026-Central Tax (Rate), dated 28-Oct. Its existing queue record `cbic-notification-10-2026-central-tax-rate` has the official view-pdf URL (https://taxinformation.cbic.gov.in/view-pdf/1010787/ENG/Notifications), but is not in the manifest; direct retrieval timed out, so no PDF binary is verified. CBIC-GST's visible HSNS notifications/advisory are already represented.
- GST Council's 57th-meeting recommendations/FAQs dated 8-Oct remain the latest visible substantive material; recommendations are nonbinding until implemented by operative instruments.
- Supreme Court's live 8-Nov Latest Orders page lists five uploads dated 6-Nov: A. Tamilarasi (school education), In Re: Curbing Air Pollution, Bar Council of Telangana v Bar Council of India, Lt. Col. (Dr.) Deep Shikha v Union of India, and Rishabh Duggal v Bar Council of India. None has an apparent tax/customs nexus. ITAT's 6-Nov pronouncement lists did not identify an individual order body/PDF.

## Live repository snapshot

- Main at audit start: `576339eef2c8d90790922e1f998f85b1827e349a`; main after queue/source-registry metadata commits: `bb056f17ae71edba6d1cd215a2dffd8759b122d9`.
- Queue: **886 records**, **886 unique IDs**, **0 duplicates**; **336 direct PDF URLs**, **61 candidate PDF URLs** (56 candidate-only), **494 without either**.
- Manifest: **2708 records**; 2707 downloaded, 1 pending identity verification; **2697 PDF records**.
- Manifest-declared bytes: **1,816,515,074**; PDF-record declared bytes: **1,811,249,274**. Manifest timestamp and embedded collector summary remain 2026-11-08T05:25:05Z; these are a live snapshot, not this run's collector metrics.
- The full tree previously read in this pass contained 2,718 PDF-named paths (2,431 under `documents/official/`), 0 manifest PDF paths missing from the tree and 21 PDF paths not represented in the manifest.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded and absent from the queue. Their 131-byte Git LFS pointer files still match manifest SHA-256 OIDs and declared sizes. This was a pointer-metadata check only; neither payload was re-downloaded in this run.

## Media and Actions

- **New verified PDFs: 0.**
- **Actual new LFS bytes uploaded: 0.**
- Latest inspected Actions attempts: #883, #884 attempt 1 and #884 attempt 2 all failed before steps; #884 attempt 2 had job `128766781080`, zero visible steps, and log retrieval returned 404 `BlobNotFound`.
- Collector attempts: **0**. Collector retrieval/validation failures: **0**. Actions startup failures: **3**. The collector did not execute; these failures are not evidence that official source hosts failed from a runner.

## Source reachability

Web-side access worked for Income Tax e-Filing Latest News, CBIC-GST, GST Council, SETU/DGTR and Supreme Court Latest Orders. The CBIC Tax Information Portal search surface responded, but direct retrieval was intermittent. eGazette direct access timed out; the prior Actions-side certificate-verification failure remains unresolved and TLS verification was not disabled. ITAT direct pages timed out despite search-index listings. CESTAT remains CAPTCHA-gated; GSTAT has a prior strict-TLS issuer-chain failure. No Actions runner was available for fresh host tests.

## Historical backfill

The official India Code PDF result for the Income-tax Act, 1961 confirms Act No. 43 of 1961, dated 13-Sep-1961, and commencement on 1-Apr-1962. The available text contains amendment footnotes and does not establish an original-as-enacted version. Existing queue candidates remain pending; no historical PDF was downloaded. NAA page 14 remains inaccessible, so no page-14 order IDs were inferred.

Highest-value remaining gaps: original/as-enacted Income-tax Act 1961 and amendment/commencement history; Income-tax Act 2025 version history; Finance Acts/Bills/memoranda by year; Income-tax Rules 1962/2026 and corrigenda; GST Acts/Rules and CBIC instruments; treaty protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; NAA/GSTAT historical catalogues; and full LFS payload/hash/path reconciliation. Coverage remains incomplete.

## Scheduling

The separate hourly automation is executing and remains enabled with no end date. The repository workflow YAML still declares `21 * * * *` UTC; its enabled-state flag is not exposed by the connected reader. No schedule was paused or cancelled.
