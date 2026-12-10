# NeuroTrom live-first run report — 6 November 2026, 14:36 IST (09:06:16 UTC)

## State and integrity

- Repository: [harshyadavv2456/NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)
- Main SHA at the start of this pass: `3c9bb494b17c973875efc953f06729eebed1fa7e`.
- Queue-audit correction commit: [`e9c403998e1c907e6024add02484de626fd965d4`](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/e9c403998e1c907e6024add02484de626fd965d4); stale queue-note correction: [`9a4dcc11b055338e4288f730791c6a8b0f62f72f`](https://github.com/harshyadavv2456/NeuroTrom-legal/commit/9a4dcc11b055338e4288f730791c6a8b0f62f72f).
- Live blob SHAs before documentation reconciliation: queue `e0545a6a11e81bb57c5dca8386d91853f0aad805` after final identity and integrity reconciliation; manifest `eaa8a64687254ec72426b60a19bc93b9e9247df8`; source registry `66a5f2f61726e646a6116334d12cd5265352a08a`; LATEST `7ed077e535afa25479c24d129e0f02f9b0fcb6f3`; COVERAGE `9412048cbbdef300abe777b4c73457b7d8f3ef98`; backfill plan `a6da8199c66f1cdf26a512a4626d0d685da867eb`; workflow `b091ad7107c6fbce5d71663392c9f0debdd66e4f`.
- The recursive main tree could not be refreshed: the available generic GitHub fetch action rejected the private-repository tree endpoint. The last verified full-tree snapshot remains historical only: main `6af773ed8053a9e451298bea9734af400c1521a0`, tree `84084c30074e686ecb36f9946465073697022fdb`, checked 06-Nov 06:10:49 UTC, 4,158 entries. It is not represented as the current tree.

## New-release discovery

- **DGTR ceramic PUC/PCN communication, 06-Nov-2026.** The official DGTR listing and linked two-page PDF identify a procedural anti-dumping investigation communication on the product under consideration and PCN methodology. The queue already contained `dgtr-puc-and-pcn-of-ceramic-c2a62548`; it remains permission-gated because the DGTR website policy requires prior email permission before reproduction. No raw PDF binary was ingested or hashed, so this is not archived and does not impose a duty. Official source: [DGTR](https://dgtr.gov.in/en); PDF lead: [PUC and PCN of Ceramic](https://dgtr.gov.in/sites/default/files/2026-11/PUC%20and%20PCN%20of%20Ceramic.pdf).
- **Supreme Court sales-tax order listing.** `COMMISSIONER OF SALES TAX, ODISHA VS. ADHUNIK METALIKS LTD`, Diary No. 35397/2024, order date 28-Oct-2026, was uploaded on the official Latest Orders page at 06-Nov 12:09:40 IST. It was added to the queue at 06:45:07 UTC as `sc-order-diary-35397-2024-2026-10-28`. The official viewer returns a loading shell; no direct official PDF or order body was resolved. It remains metadata-only and is not classified as a substantive tax holding. Sources: [Latest Orders](https://www.sci.gov.in/latest-orders/); [official viewer](https://www.sci.gov.in/view-pdf/?diary_no=353972024&type=o&order_date=2026-10-28&from=latest_judgements_order).
- **Income Tax portal link labelled by filename as Notification 141/2026.** Candidate `incometax-notification-no-141-2026-50653d77` was added at 08:46:04 UTC, but the visible portal link text was only “Click here” and the 08:46:31 UTC first-page check failed to identify the expected instrument. It is now downgraded to `unclassified-pending-identity`, with publication/effective dates blank, permission pending, and a 24-hour retry hold. Do not call it Notification 141/2026 unless an exact official first page confirms that identity. Official lead: [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news); [unverified PDF URL](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-11/Notification-No-141-2026.pdf).
- The Supreme Court homepage also lists a 06-Nov judgment in `State of Himachal Pradesh v Union of India`, Original Suit 2/1996. The underlying dispute concerns allocation of power from the Bhakra-Nangal and Beas projects, not a tax instrument; it was not added to the tax queue. [Official listing](https://www.sci.gov.in/).
- No additional CBDT, CBIC, GST Council, or eGazette statutory instrument was verified in this pass. The latest Income Tax dated update remains 03-Nov / Notification 139/2026 in the prior live portal record; the GST Council's 57th-meeting recommendations/FAQs remain nonbinding unless implemented through a competent instrument.

## Queue reconciliation

- Current queue: **450 records / 450 unique IDs**, 0 duplicate IDs, 0 blank IDs.
- URL inventory: 302 direct `pdf_url`; 10 candidate-only `candidate_pdf_url`; 138 with neither URL. Queue JSON: 1,709,832 UTF-8 bytes / 1,708,256 Unicode code points.
- Compared with the 06-Nov 06:10:49 UTC snapshot (448 records), two IDs were added: `sc-order-diary-35397-2024-2026-10-28` and `incometax-notification-no-141-2026-50653d77`; none were removed. The queue integrity audit and stale update note were corrected; the final identity-label correction and integrity-counter sync are recorded in the live queue blob. The Income Tax link was explicitly unclassified after its identity failure.

## Manifest and media

- Manifest: **2706 records; 2705 downloaded; 1 pending identity verification**.
- Manifest-declared bytes: **1,815,976,514**; downloaded-record declared bytes: **1,815,154,646**; pending record declared bytes: **821,868**.
- Latest manifest ingestion summary (08:46:53 UTC): 1 attempted, 1 identity failure, 0 new files, 0 bytes downloaded, 0 bytes archived. The failed item is the Notification 141/2026 portal link above; it is not an archived instrument.
- This pass verified **0 new PDFs** and added **0 actual LFS payload bytes**.
- Notification 121/2026 remains `downloaded`: 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; first page identifies CBDT Notification 121/2026, G.S.R. 830(E), Fifth Amendment Rules; `%PDF-` signature and LFS pointer size/hash match.
- DGIT(Systems) Notification No. 3 of 2026 remains `downloaded`: 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; first page identifies Notification No. 3 of 2026 and Form 98; `%PDF-` signature and LFS pointer size/hash match. Neither was requeued.
- The sole manifest-pending record remains the Titanium Dioxide Gazette 277401 candidate (821,868 declared bytes); its first-page identity is unresolved.

## Actions and source reachability

- Last verifiable Actions run: [run #756](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42169297747), manual `workflow_dispatch`, completed successfully at 05:44:43 UTC. It checked 50 pages, reported 15 index failures, made **0 eligible download attempts**, added 0 PDFs and 0 bytes. Its 31-object priority LFS audit reverified 35,470,260 existing payload bytes with no media/first-page failures; this is re-verification, not new ingestion. It also skipped 359 permission-gated candidates, 8 source-cooldown candidates and 1 per-item cooldown candidate.
- Last known scheduled run in the prior source snapshot: #744 at 00:22 UTC. The workflow file still declares cron `21 * * * *`; a current workflow-run list was not available through the private-repository reader, so no later scheduled run is claimed.
- Runner hosts last verified reachable in run #756: `www.incometax.gov.in`, `cbic-gst.gov.in`, `courier.cbic.gov.in`, `gstcouncil.gov.in`, `www.gstcouncil.gov.in`, `dgtr.gov.in`, `setu.dgtr.gov.in`, `www.sci.gov.in`.
- Runner blockers: four GSTAT pages failed strict TLS certificate verification; 11 DGTR node pages timed out. CESTAT remains CAPTCHA-gated. The eGazette manual cooldown expired at 07:05:12 UTC, but the runner has not been reverified after expiry in this pass. `www.incometaxindia.gov.in` remains on an HTTP-403 cooldown through 07-Nov 01:47:53 UTC. The CBIC Tax Information Portal timed out in the prior web check; CBIC-GST/Courier indexes did respond.
- Current web research could read the DGTR listing/PDF and the Supreme Court Latest Orders list; the Supreme Court order viewer still exposed no PDF body. Web reachability is not runner reachability.

## Historical gaps still open

Original/as-enacted Income-tax Act 1961 and amendment history; full Income-tax Act 2025 and Rules 1962/2026 version history; year-wise Finance Acts/Bills/memoranda (including rights-held 2009–2013 components); original GST Acts and post-2017 amendments; CBIC circulars/customs/excise instruments; treaty texts/protocols/effective dates; annual forms/schemas/validation rules; and substantive SC/HC/ITAT/CESTAT/GSTAT judgments. The Central Secretariat Library 1950–2002 Gazette lead remains blocked by HTTP 502; the India Code Act text is consolidated/annotated rather than the original as-enacted instrument. Full LFS payload/hash/path reconciliation remains incomplete. No subject/year catalogue is declared complete.

## Next work

Resolve the exact Supreme Court order PDF through an official eSCR/Supreme Court endpoint; identify the real document behind the Notification 141 portal link before retry; use alternate official government endpoints for eGazette-hosted items while preserving TLS; continue year-by-year Act/Rules/Finance Act and tribunal catalogue backfill without pausing live-release monitoring.
