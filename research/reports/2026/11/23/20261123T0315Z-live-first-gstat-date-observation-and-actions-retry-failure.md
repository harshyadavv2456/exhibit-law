# Live-first official release check — 23 November 2026, 08:45 IST / 2026-11-23T03:15:00Z

## Discovery window and result

Discovery window: **2026-11-23T02:12:53Z–2026-11-23T03:15:00Z** (the previous recorded successful checkpoint to this check).

- Newly verified in-scope official instruments: **0**.
- New substantive signed tax-judgment/order bodies: **0**.
- New queue IDs: **0**.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added: **0**.
- Collector download attempts / document failures: **0 / 0**. The Actions job failed before its first step, so no collector attempt occurred.

No Bills, proposals, GST Council recommendations or administrative schedules were reclassified as enacted law or signed judgments.

## Official-source observations

### Income Tax and GST Council

- The [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) surface remained accessible. The latest dated statutory entries surfaced were CBDT Notifications **141/2026** (dated 4-Nov, listed 6-Nov) and **139/2026** (dated 30-Oct, listed 3-Nov). No later dated statutory instrument was found.
- The [GST Council press-release catalogue](https://gstcouncil.gov.in/press-release) still identifies the 57th-meeting recommendations dated **8-Oct-2026** as the latest substantive Council release. These recommendations are nonbinding until implemented through operative legal instruments.
- The official [SGST Tax Notifications index](https://gstcouncil.gov.in/sgst-tax-notifications) responds and links the state tax departments. A limited check of Maharashtra and Gujarat official surfaces found no 23-Nov state GST notification. Gujarat's official notification listing still showed its latest identified 57th-Council-related rate notifications dated **30-Oct-2026**. This was not a state-by-state catalogue reconciliation.

### eGazette and CBIC

- The official [eGazette homepage](https://egazette.gov.in/) search/index result shows the latest identified extraordinary Ministry of Finance item as Gazette **CG-DL-E-20112026-278098**, published 20-Nov, already represented in the queue as CBIC Notification 37/2026-Customs, S.O. 6337(E).
- The official Gazette PDF text for [CG-DL-E-19112026-278058](https://egazette.gov.in/WriteReadData/2026/278058.pdf) identifies CBIC Notification **94/2026-Customs (N.T.)**, S.O. 6293(E), dated 19-Nov and effective 20-Nov. It amends tariff-value tables under section 14(2) of the Customs Act, 1962. This candidate was already in the queue; it was not requeued.
- The Gazette homepage also lists weekly multi-ministry issues **CG-DL-W-21112026-278104**, **278103** and **278102**, published 21-Nov. Their tax-law contents were not identified and their direct official PDF endpoints were inaccessible in the web reader. They were not classified as tax instruments or added as tax candidates on the basis of an index title alone.
- The [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) direct opening timed out. No new CBIC circular, notification or order was verified. Circular 48/2026-Customs remains an unverified secondary lead, not an official archive record.
- Direct eGazette PDF retrieval remained unavailable in the web reader. The previously observed GitHub Actions SSL certificate-verification failure remains unresolved. TLS verification was not weakened.

### GSTAT and courts/tribunals

- Search-indexed results for the official [GSTAT Latest Updates](https://gstat.gov.in/Whats-new) inconsistently displayed **22-Nov** or **23-Nov** for the existing BharatKosh circular and bench-reconstitution entries. The homepage tiles still display **3-Nov** and **1-Aug** respectively; the [Public Announcements archive](https://www.gstat.gov.in/announcements) still lists the reconstitution announcement as 1-Aug with a 749 KB attachment. Direct detail-page opens timed out. This is a listing/date conflict, not proof of a new instrument or version. Both candidates already exist in the queue and remain metadata-only.
- The [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/) page responded with “No records found” in the direct reader. Search results continued to surface 20-Nov tax/customs order listings uploaded 21-Nov; those candidates are already queued as metadata-only. No signed order body was verified.
- ITAT 23-Nov schedules/pronouncement listings were surfaced, but no new signed substantive order body was verified.
- The [CESTAT notice index](https://cis.cestat.gov.in/noticestatus) shows a 20-Nov adjournment notice for matters listed 23–27 Nov. This is procedural, not a substantive judgment. Final-order search remains CAPTCHA-gated; no bypass was attempted.
- GSTAT's E-Journal announcement still reports judgments through 31-Aug-2026.

## Live repository state at check start

- Main SHA: **e71926d2b2e3e08c01a4c3aa37795c32ad768220**.
- Queue blob SHA: **864661bd2dea67268af86c28be541e8707d8ec65**; **3,977,650 bytes**, **1,037 records / 1,037 unique IDs**. Its persisted updated_at_utc is 2026-11-22T23:18:41Z and its latest_official_release_check was stale at 2026-11-22T19:08:45Z.
- Manifest blob SHA: **5a430f0357cffd7fc773a3e4df1f08ffd103b866**; **5,273,815 bytes**, **2,716 records / 2,714 unique IDs / 2 duplicate IDs**. Statuses: **2,715 downloaded**, **1 pending identity verification**. Manifest-declared bytes: **1,820,669,294** (downloaded-status declared bytes **1,819,847,426**; pending declared bytes **821,868**).
- The manifest's last_run_summary is dated **2026-11-21T09:35:15Z** and is stale. It is not evidence of this run's collector attempts or media changes.
- The sole pending manifest identity remains the Titanium Dioxide Gazette 277401 candidate. The two protected records, Notification 121/2026 and DGIT(Systems) Notification 3/2026, remain marked downloaded; their previously checked LFS pointer OIDs/sizes still match their manifest records. Their payloads were not re-downloaded in this check.
- A fresh recursive tree for the private repository was not exposed by the connected GitHub reader. The last previously reported tree/LFS crosswalk is therefore historical, not a fresh count: 2,726 PDF paths, 2,459 LFS pointer-text files and 267 ordinary Git PDFs. Pointer-text bytes are not LFS payload bytes.
- Queue metadata update was attempted through the normal authenticated GitHub Contents API but returned an HTTP/2 transport error. A subsequent live read confirmed main, queue and manifest SHAs were unchanged. No alternate write route was used; the current check metadata was therefore **not persisted into the queue**.

## Actions and pipeline

- Workflow file blob SHA: **0739c35bcdef02cc511fc8e47218dba91e8b0df8**.
- The workflow YAML still declares **21 * * * * UTC** and workflow_dispatch. Its step order is: live eGazette discovery; current official Income Tax/CBIC/GST Council/DGTR discovery; Supreme Court discovery; Gazette historical queue expansion; metadata reconciliation; priority LFS verification; PDF ingestion.
- Scheduled Actions run [#1006](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45074515978), latest attempt **4**, job **137463171208**, failed before the first step. The authorized steps endpoint returned **0 steps** and log retrieval returned **404 BlobNotFound**. The exact pre-step infrastructure cause is not exposed.
- One authorized rerun was accepted and then failed in the same pre-step state. No runner-side source tests, collector attempts, PDF transfers or LFS writes occurred.
- No source host was tested by a GitHub Actions runner in this check. Web-reader accessibility is not runner connectivity. Prior runner-side eGazette certificate verification failures remain a blocker; the CBIC portal has also had prior direct-access timeouts/502s.

## Historical backfill

No historical candidate was added and no subject/year catalogue family was reconciled in this run. Highest-value unresolved gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O. 969(E), 26-Mar-1962 — and every amendment/corrigendum.
3. Finance Acts, Finance Bills and memoranda by year, especially 2009–2014.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 version, commencement and transition history.
5. CGST, IGST, UTGST and Compensation Acts; post-2017 CBIC Rules, notifications, circulars and orders, plus state GST Acts/notifications.
6. DTAA/TIEA/MoU treaty and protocol texts with entry-into-force/effective dates.
7. Signed substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; do not substitute cause lists or pronouncement schedules.
8. Annual forms, instructions, FAQs, schemas and validation rules; 21 last-known unmatched LFS pointers, the unmanifested Finance Act 2025 pointer, 278 unindexed archived documents and duplicate manifest IDs.

Coverage remains incomplete. The automation schedule was not modified. No third-party mirror was used, no PDF binary was uploaded and no LFS payload bytes were added.
