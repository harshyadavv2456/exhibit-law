# NeuroTrom tax-law collector — live-first sweep and backfill audit

**Checkpoint:** 12-Nov-2026 22:32 UTC / 13-Nov-2026 04:02 IST  
**Main at check:** `e5b931da80e291b018bd7702f6d0fc48a398b57c`  
**Discovery baseline:** prior documented sweep at 12-Nov-2026 20:10 UTC.

## Executive delta

- **New official tax-law publications verified since the prior checkpoint: 0.** The 22:27 UTC portal sweep checked 50 pages, queued 0 new candidate IDs and enriched metadata for 1 existing candidate. GSTAT and DGTR items dated 12-Nov were already known/queued; no later CBDT, CBIC, GST Council, treaty, Supreme Court or substantive ITAT/CESTAT order was verified.
- **Historical backfill since the prior checkpoint: 6 official NAA-hosted GSTAT anti-profiteering final-order PDFs verified**, archived at 20:20:16–20:20:22 UTC. These are January–February 2026 decisions, not new November publications.
- Those 6 PDFs total **3,333,097 payload bytes**. Their manifest SHA-256 values and byte counts match the live Git LFS pointer text. The 22:28 UTC integrity snapshot reports 2,505 LFS-tracked paths, 0 pointer-only documents, 2,713 manifest records, 2,448 on-disk documents, 2,713 hash-checked records and `full_hash=true`.
- **Current pass:** 0 download attempts, 0 newly verified PDFs, 0 bytes added, 0 retrieval/identity failures. The 22:27:38 UTC manifest summary records 902 queued / 902 remaining and 0 attempted.
- The scheduled Actions run #937 and its fourth attempt failed before any visible step. The collector did not execute in this pass.

## Six verified historical GSTAT/NAA PDFs

All six records are marked `downloaded`, have `first_page_identity_verified=true`, and include the official NAA URL, final URL, actual bytes and SHA-256. The PDF LFS pointer OID and `size` field were fetched from current `main` and match each manifest record.

| Case / respondent | Order date | Bytes | SHA-256 |
|---|---:|---:|---|
| NAPA/105 — Prateek Infraprojects India Pvt. Ltd. | 2026-02-03 | 221,436 | `b4b04e7ad846a3a8a3e899ce88c8c9419a104976c2f4b838a7494702a84baae1` |
| NAPA/99 — C.G. Foods | 2026-02-03 | 264,034 | `df3f6b4049df398d9334fab021b113b2ef0d277d98f6cf9cbed9e4d4557734bf` |
| NAPA/136 — Shrivision Towers Pvt. Ltd. (Shriram Greenfield) | 2026-01-29 | 749,985 | `4714df8d77e7f2277d6b4d4ed5d78d8ba25eab8c70712736ad2f9e5d96a5cb52` |
| NAPA/1 — Shree Sai Kripa Marketing | 2026-01-27 | 1,137,708 | `49098d63a57813d640add2ee59d2016b8268044eec727df805ce70d73b348929` |
| NAPA/125 — Pan Realtors Pvt. Ltd. | 2026-01-22 | 440,621 | `53c75905e93647c456940a03bf7dba206d5f594d70c317e75e3cf24cc55908bb` |
| NAPA/137 — Pivotal Infrastructure Pvt. Ltd. | 2026-01-14 | 519,313 | `17f3fc8c1fcdf5cc2362c77b96a34e7204b5cc583197bce479b0ba5ce5bb23ae` |

**Total:** 3,333,097 bytes. Official source host: `www.naa.gov.in`. The repository titles still contain the older suffix “official order-body PDF unresolved”; the live records now have a verified PDF, first-page identity and hash. Preserve the known NAPA/105 heading/table case-number discrepancy in the backfill notes rather than silently normalizing it.

## Failed attempts in the 20:20 UTC ingestion run

That earlier run attempted 15 candidates: 6 succeeded and 9 failed. Eight failures were first-page identity mismatches on Gazette PDFs (Gazette IDs 277542, 277456, 277441, 277451, 277454, 277401, 277417 and the S.O. 6153(E) HSNS Cess commencement candidate). One NAA NAPA/110 Bollineni Developers URL returned non-PDF content. None of those nine failures was archived; candidates remain pending. The current 22:27 UTC pass itself made no attempts and recorded no failures.

## Live repository state

- Main: `e5b931da80e291b018bd7702f6d0fc48a398b57c`; tree object: `861cfce3a26d9090d5aa66529effb94b66233806`.
- Queue blob: `b92669f9334499567094daf06c28c5c07992cf59`; 902 records, 902 unique IDs, 0 duplicate IDs, 352 with a direct PDF URL, 550 without a direct PDF URL, 497 without any PDF URL (53 are candidate-only URL records).
- Manifest blob: `0a700728ff960c9a01cf588f87920d1514e6f691`; integrity snapshot reports 2,713 manifest records. Calculated declared bytes are **1,819,848,171** (prior full inventory 1,816,515,074 plus the six verified records' 3,333,097 bytes); PDF-path declared bytes are **1,814,582,371**. These byte totals are carry-forward arithmetic, not a fresh full JSON reparse.
- Source registry blob: `6f6de09419ed7735ab53edbf018a416b391e7c84`.
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; schedule remains `21 * * * *` UTC. Collector order is live eGazette discovery, official-portal discovery, Supreme Court discovery, historical Gazette queue expansion, reconciliation, priority LFS verification, then ingestion.
- Current integrity snapshot (`eval/results/integrity.json`, 22:28 UTC): status `warn`; 1 manifest file on disk is not marked downloaded/verified (Gazette 277401 titanium dioxide), 1 on-disk file has no manifest path (Finance Act 2025 official Gazette), and 278 archived documents are not in the search index. No subject/year family is complete.

## Official source checks

- [Income Tax e-Filing latest news](https://www.incometax.gov.in/iec/foportal/latest-news) opened. Latest dated statutory items remain Notification 141/2026 (instrument 4-Nov, listed 6-Nov, effective 1-Apr-2026) and Notification 139/2026 (30-Oct, listed 3-Nov); the 27-Oct Seventh Amendment Rules item is a proposal, not enacted rules.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search index still surfaces 10/2026-Central Tax (Rate), dated 28-Oct; direct page open timed out in web research.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release) opened; latest remains the 57th Meeting recommendations dated 8-Oct, nonbinding until implemented by operative instruments.
- [GSTAT Latest Updates](https://www.gstat.gov.in/Whats-new) search index shows the BharatKosh payment circular and bench-reconstitution item dated 12-Nov; direct opens timed out and the bench-reconstitution date conflicts with its detail record. Do not treat the index date alone as proof of a new instrument.
- [DGTR](https://dgtr.gov.in/en) opened; latest visible procedural items are four records dated 12-Nov and already queued. The page's current date widget is 13-Nov, but its footer says last updated 09-Nov; no 13-Nov publication was identified.
- [Supreme Court of India](https://www.sci.gov.in/) opened; latest visible judgment upload is 06-Nov and no new tax judgment was identified.
- [ITAT](https://itat.gov.in/) search index shows 11-Nov pronouncement lists and a 13-Nov Cuttack cause list, not signed substantive order bodies; direct detail opens timed out.
- [NAA/GSTAT](https://www.naa.gov.in/) is the official source for the six verified historical PDFs. The separate NAPA/110 Bollineni URL returned non-PDF content.
- `egazette.gov.in` direct web open timed out. In the 20:20 UTC runner ingestion, eight Gazette PDFs were retrieved far enough to fail identity checks rather than TLS; earlier Actions certificate-verification failures remain an intermittent historical blocker. The current #937 attempt did not start a runner, so no fresh runner host probe occurred.
- `www.incometaxindia.gov.in` remains under the existing manual cooldown until 2026-11-13 20:19:55 UTC after 11 HTTP 403 failures; do not retry before expiry. Web retrieval observations are not runner reachability evidence.

## Remaining high-value gaps

1. As-enacted Income-tax Acts 1961/2025 and amendment/commencement histories; Finance Acts, Bills and memoranda by year.
2. Income-tax Rules 1962/2026, amending notifications and corrigenda; post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC Rules, notifications, circulars and orders.
3. Treaty texts/protocols and Indian-notified counterparts; annual forms, instructions, FAQs, schemas and validation rules.
4. Substantive SC/HC/ITAT/CESTAT/GSTAT orders. Delhi CUSAA 132/2022 has an official PDF URL and web-reader text but remains permission-blocked pending written permission and binary validation. Bombay ITXAL/39/2026 remains official listing metadata only; direct PDF and terms are unresolved.
5. Resolve the one pending Gazette 277401 identity record, the unmanifested Finance Act 2025 path, and the 278 search-index gaps. Reconcile the subject/year catalogues before claiming coverage.

## Protected notifications

Notification 121/2026 remains represented by the live pointer with OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` and size 421,278; DGIT(Systems) Notification 3 of 2026 remains represented by OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` and size 929,515. Both pointers still match the last manifest-referenced values and neither was requeued. Their full manifest JSON bodies were not returned by the connector in this pass.

## Actions and automation

- [Actions run #937](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43304737949) (scheduled, attempt 3) failed before visible steps. A permitted retry (attempt 4) also failed before steps; job `131540421067` has an empty steps list and log retrieval returns 404 `BlobNotFound`. Exact runner startup cause is not exposed.
- The collector did not execute in this pass. The existing hourly schedule remains configured and the ChatGPT automation remains enabled; no schedule or automation settings were changed.

**Coverage status: incomplete.** No subject/year catalogue family is declared complete.