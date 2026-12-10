# 13-Nov-2026 12:08 UTC — live-first tax-law sweep and Actions #939 attempt 3

## Discovery window and classification

Checkpoint window: **2026-11-13 10:18:02Z–12:08:00Z**.

- **New binding Indian tax-law instruments verified: 0.**
- **New substantive tax judgment/order bodies verified: 0.**
- **New dated official tax-guidance versions verified: 0.**
- Income Tax e-Filing still lists Notification 141/2026 (dated 4-Nov; effective 1-Apr-2026) and Notification 139/2026 (dated 30-Oct; listed 3-Nov); both are already represented. The 27-Oct Seventh Amendment Rules card remains labelled “proposed”, but the prior run reconciled its linked PDF as issued Notification 137/2026, G.S.R. 901(E), dated 19-Oct, and verified the existing Gazette record. No duplicate was added.
- CBIC Tax Information Portal's visible latest update remains the 28-Oct-2026 10/2026-Central Tax (Rate) batch, with corresponding Integrated Tax and Union Territory Tax entries and 09/2026-Central Tax (Rate). No newer tax instrument was visible.
- The GST Council What's New page still lists the 57th Meeting recommendations and related FAQ for 8-Oct-2026. Recommendations are **nonbinding** until implemented by operative instruments; both materials are already represented.
- ITAT's 13-Nov uploads are cause lists, bench-constitution and non-sitting/administrative notices. The Mumbai pronouncement list for 12–13 Nov is a list, not an individual signed decision body. No substantive order PDF was verified.
- The Supreme Court Latest Orders page returned “No records found”; no new tax order body was verified.
- eGazette direct retrieval timed out. No Gazette tax binary or first page was verified; the prior GitHub Actions SSL certificate-verification blocker remains. TLS verification was not bypassed.
- The current live queue contains three 13-Nov DGTR email-ID update notices (Acetone, Hot Rolled Flat Products, Phenol). These are **procedural trade-remedy notices, not duty-imposition notifications**; each is marked permission-required under the DGTR website policy. The queue's 11:27:38Z portal-discovery summary reports 2 new candidates and 1 metadata enrichment across 50 pages. They are not counted as new tax-law publications or archived PDFs.

Official listing URLs checked:
- Income Tax e-Filing: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council: https://gstcouncil.gov.in/what-s-new
- ITAT What's New: https://itat.gov.in/page/whatsnew
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- eGazette: https://egazette.gov.in/

## Live repository state

Main commit at read: 9ef8a050416dcc2b19e97657465f7d4b50f958d2; recursive tree: fe15102f37687ea87b892abe5f0e2e852e42589e (4365 entries, not truncated).

- Queue blob 55b568dd3b19d41d149d587dd6866a8c014472c8: **905 records / 905 unique / 0 duplicates**; 355 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 with no direct or candidate PDF URL.
- Manifest blob 705dbaa76c52d321e144c6f9afbf35343aa74e32: **2714 records / 2712 unique IDs / 2 duplicate IDs**; 2713 downloaded-status; 1 pending identity; 2703 PDF records.
- Manifest-declared bytes: **1,819,848,171 total** (1,819,026,303 on downloaded-status records; 821,868 pending). These are manifest claims, not a fresh full payload rehash.
- Tree: 2724 PDF paths; 2457 pointer-text PDFs (322,010 Git bytes); 2436 manifest-matched pointers declaring 1,556,439,188 LFS payload bytes; 267 ordinary-Git PDFs (258,143,183 Git bytes); 21 unmanifested pointer paths; 0 manifest PDF paths missing from the tree.
- Structured media evidence: 33 records with verified status, %PDF- signature and matching recorded SHA/size; 36,369,157 recorded actual bytes. 202 records carry a first-page identity flag. Full archive-wide LFS payload rehash was **not** performed.
- New PDFs verified this run: **0**. Actual LFS payload bytes added this run: **0**. The 11:28:06Z manifest summary records 0 attempts, 0 new files, 0 bytes and 0 item failures; 787 permission skips and 9 item cooldown skips.

### Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain downloaded, with verified media status, %PDF- signature, and recorded actual byte count/SHA-256 matching the LFS pointer OID/size. They remain absent from the queue. Neither was requeued. This pass read live metadata and pointer text; it did not rematerialize or rehash payloads.
- income-tax-notification-121-2026-fifth-amendment-rules: 421278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; pointer size 421278; queued=false.
- dgit-systems-notification-3-2026-form-98-registration: 929515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; pointer size 929515; queued=false.

## Actions and runner status

The authoritative workflow remains discovery-first and has cron 21 * * * * UTC. It runs eGazette discovery, official portal discovery, then the collector. Current workflow blob: 0739c35bcdef02cc511fc8e47218dba91e8b0df8.

- Actions [run #939, attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43403121963) completed with failure. Job 131875969126 had **0 visible steps**; the attempt's logs endpoint returned no log content. The collector did not execute.
- Collector attempts attributable to this Actions attempt: **0**; collector item failures: **0 evidenced**; new PDFs: **0**; LFS bytes uploaded: **0**. The infrastructure/startup root cause is not exposed by available job/log metadata.
- No runner-side host reachability test occurred in attempt 3. Do not infer runner connectivity from web-search visibility.
- The live queue's most recent portal-discovery summary (11:27:38Z) checked 50 pages, reports 5 index failures, and records one TLS handshake timeout at courier.cbic.gov.in and four SSLV3_ALERT_HANDSHAKE_FAILURE errors at GSTAT /announcements, /Whats-new, /explore-service and /orders. The Income Tax India headless API was skipped under its active cooldown, not retried.
- www.incometaxindia.gov.in cooldown remains until **2026-11-13 20:19:55Z** after 11 HTTP 403 responses. Prior strict-TLS blockers remain for egazette.gov.in (certificate verification), taxinformation.cbic.gov.in (issuer-chain failure/timeout) and gstat.gov.in. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.

## Historical backfill lead

The official Ministry of Finance 2010–11 Budget archive page is readable and exposes the Finance Bill and explanatory components:
- Index: https://www.indiabudget.gov.in/budget_archive/ub2010-11/bill.htm
- Chapter III — Direct Taxes: https://www.indiabudget.gov.in/budget_archive/ub2010-11/fb/bill31.pdf (9 pages)
- Notes on Clauses: https://www.indiabudget.gov.in/budget_archive/ub2010-11/fb/bill11.pdf (12 pages)
- Memorandum Regarding Delegated Legislation: https://www.indiabudget.gov.in/budget_archive/ub2010-11/fb/bill12.pdf (1 page)
- Applicable archive terms page: https://www.indiabudget.gov.in/budget_archive/ub2010-11/terms.asp — inaccessible in this research pass.

The existing queue already has distinct Finance Bill 2010 component/memorandum records. They remain terms-review-pending; no duplicate candidates were added and no PDF bytes were downloaded. The India Code-hosted file named noti_cst_act_2010.pdf is only an extract of Finance Act 2010 sections 78–82, not the full enacted Act. The original enacted Finance Act 2010 binary remains unresolved; do not substitute the Bill, memorandum or partial extract.

## Highest-value remaining gaps

1. Original/as-enacted Income-tax Act, 1961 (Act 43 of 1961) and complete amendment/commencement history.
2. Original/as-enacted Income-tax Act, 2025 and section-by-section commencement/version history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014; complete enacted Finance Act 2010 original text.
4. Income-tax Rules 1962 and 2026, full amendment/corrigendum chains, annual forms, instructions, FAQs, schemas and validation rules.
5. Consolidated CGST/IGST/UTGST/Compensation Acts and full post-2017 amendments; unresolved CBIC Circulars 265/11/2026-GST and 266/12/2026-GST.
6. DTAA/TIEA/MoU/protocol texts with official source, signature, notification, commencement and effective dates.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decision bodies; not cause lists or pronouncement lists.
8. Reconcile 21 unmanifested LFS pointer paths and the last-known 278 search-index gaps (not recomputed in this pass).

**Coverage remains incomplete.** No subject/year catalogue is declared complete. No queue or manifest media record was altered in this pass.