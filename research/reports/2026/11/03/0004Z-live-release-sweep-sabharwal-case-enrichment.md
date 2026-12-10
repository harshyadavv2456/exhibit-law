# Live-first official release sweep — 3 November 2026, 00:34 IST

**Checked at:** 2026-11-02T19:04:07Z (2026-11-03 00:34:07 IST)  
**Previous checkpoint:** 2026-11-02T18:10:55Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main SHA at start:** `82962cd754eff0962fda0f6a79c55e201b800a5e`

## 1. Executive delta

- New primary-verified tax-law instruments published since the previous checkpoint: **0**.
- New official listing candidates added: **0**.
- New historical candidate IDs added: **0**.
- Existing candidates enriched: **1** — the queued Supreme Court Chetan Sabharwal income-tax judgment candidate.
- New verified PDF binaries: **0**.
- Actual new Git LFS payload bytes: **0**.
- Manifest changes: **none**.
- Queue after update: **323 documents, 323 unique IDs, 0 duplicates**.

The Sabharwal matter is a historical catch-up candidate (official listing upload dated 28-Oct-2026), not a new publication in this release window. Secondary reporting metadata was added without changing the official-listing verification status or claiming the judgment PDF was archived.

## 2. Official-source discovery

### Delhi High Court — 3 November pronouncement schedules

The official [Latest Pronouncement page](https://delhihighcourt.nic.in/web/announcements) lists:
- [Pronouncement of Judgments on 03.11.2026](https://delhihighcourt.nic.in/files/2026-11/announcements/combined_pro_03.11.2026.pdf), 14 pages, listed as 1.13 MB.
- [Supplementary Pronouncement on 03.11.2026](https://delhihighcourt.nic.in/files/2026-11/announcements/03112026.pdf), 1 page, listed as 38.58 KB.

Both official PDFs were text-reviewed. They are schedules of matters listed for pronouncement, not judgment bodies. The 14-page combined schedule includes civil/commercial, criminal, company and other matters; no apparent tax-law matter was identified. The one-page supplementary schedule lists W.P.(C) 13167/2025, Suvan Yaduvanshi v University of Delhi, not a tax case. No candidate was added and neither schedule is counted as an archived tax judgment.

### Supreme Court — existing Chetan Sabharwal candidate

The existing queue item is:

`sc-judgment-chetan-sabharwal-acit-29245-2019-2026-10-28`

Official-listing metadata already recorded in the queue:
- Chetan Sabharwal v Assistant Commissioner of Income Tax, Circle 28(1), New Delhi.
- C.A. No. 13953/2026.
- Diary No. 29245/2019.
- Official listing/upload date: 28-Oct-2026.
- Official viewer: [Supreme Court viewer](https://www.sci.gov.in/view-pdf/?diary_no=292452019&from=latest_judgements_order&order_date=2026-10-28&type=j).

The viewer returned the Supreme Court HTML shell with a “Loading...” placeholder; no judgment text or direct PDF binary was exposed. The current dynamic homepage decision panel showed no records at the time of recheck. This does not erase the earlier official listing metadata, but the judgment body and media remain unresolved.

Secondary sources report:
- Decision date: 28-Oct-2026.
- Reported neutral citation: **2026 INSC 1163**.
- Connected Civil Appeal Nos. 13953–13956/2026, arising from SLP(C) Nos. 20045/2019, 20535/2019, 21295/2019 and 21242/2019.
- Reported outcome: appeals dismissed; reassessment notices for AY 2008-09 and AY 2009-10 upheld on recorded reasons and investigation material. This does not determine final tax liability.

Secondary sources retained as discovery references only:
- [Legal Republic, 29-Oct-2026](https://www.legalrepublic.in/supreme-court/chetan-sabharwal-reassessment-reason-to-believe-change-of-opinion-supreme-court/)
- [Times of India, 2-Nov-2026](https://timesofindia.indiatimes.com/india/sc-upholds-hc-order-allowing-i-t-to-reassess-income-of-ex-cjis-sons/articleshow/135441165.cms)
- [India Today, 2-Nov-2026](https://www.indiatoday.in/india/law-news/story/major-setback-for-former-chief-justice-of-india-yk-sabharwal-sons-clears-way-for-income-tax-assessments-3030236-2026-11-02)

The queue record was enriched with the reported citation, connected appeal numbers and source URLs. `primary_source_verified=true` continues to mean the official listing metadata was verified; it does **not** mean the judgment PDF or holding was verified. `pdf_url` remains blank and `direct_pdf_binary_verified=false`. Do not archive secondary copies or guess an official PDF URL.

### Other official source checks

| Source | Observation | Result |
|---|---|---|
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Latest visible dated result is 28-Oct-2026, Notification 10/2026-Central Tax (Rate); direct portal retrieval timed out. | No later dated instrument verified. |
| [CBIC](https://cbic.gov.in/) / CBIC-GST | Official search checks produced no new dated 03-Nov tax instrument. | No new candidate. |
| [Income Tax e-Filing](https://www.incometax.gov.in/iec/foportal/) | Latest dated homepage item visible is 27-Oct-2026, concerning the Seventh Amendment Rules. Notification 137/2026 is already in the manifest. | No new dated instrument. |
| [GST Council](https://gstcouncil.gov.in/) | Latest visible press release remains the 57th Council recommendations dated 08-Oct-2026. Recommendations remain nonbinding until implemented through operative instruments. | No new release. |
| [ITAT](https://itat.gov.in/) | Latest visible pronouncement lists are dated 30-Oct-2026; 02-Nov uploads are bench/cause-list material. | No 03-Nov substantive order verified. |
| [DGTR](https://dgtr.gov.in/en) | Homepage dated 03-Nov-2026; visible investigation documents are dated 30-Sep, with future hearing notices for 04–06 Nov. | No new dated substantive tax/trade-remedy instrument verified. Existing reproduction restrictions remain. |
| [eGazette](https://egazette.gov.in/) | No indexed 03-Nov tax result surfaced; direct session/listing retrieval remains unreliable. | No candidate or PDF added; cooldowns respected. |
| [GSTAT](https://gstat.gov.in/) | Homepage/search result available, direct portal retrieval timed out; prior runner-side strict-TLS issuer failures remain. | No new primary order verified. |
| [Supreme Court](https://www.sci.gov.in/) | Dynamic current decision panel showed no records; Chetan Sabharwal viewer remains Loading HTML. | No new SC case candidate. |

No new Bills, Finance Acts, rules, notifications, circulars, orders, corrigenda, treaty versions or substantive tax judgments were primary-verified in the current window.

## 3. Live GitHub state

### Start-of-run blob SHAs

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `974def40c2e75379496a114d1d468db8796cf12d` |
| `research/download-manifest.json` | `31dc87e4a6eda5648e82ae03ebc24fd2c9c9d50c` |
| `research/source-registry.json` | `49f65cf02f30fc7673c62b0a648c062a4636dac8` |
| `research/LATEST.md` | `8a58687787a9c9a6a8efd0fdeca213077bbca43b` |
| `research/COVERAGE.md` | `ceb62a74b19b0fa6188be0e5cb89c8a6949a4b3e` |
| `research/backfill-plan.md` | `385ca9b45476d6c9911569cb1b84d537cd94c284` |
| `.github/workflows/ingest-official-pdfs.yml` | `c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a` |

### Queue

- Before: 323 entries.
- After: 323 entries.
- Unique IDs: 323.
- Duplicate IDs: 0.
- Existing Sabharwal candidate enriched; no new candidate ID.
- New queue blob SHA: `3e2e84fbd38e5b7f3e211cc0b547cc9bc4d66560`.
- Queue commit: `5ff8ca1fb443f6529ab71d7a755dad5da4d1914c`.

### Manifest

The manifest was fetched and parsed from the live blob. It remains unchanged:

| Metric | Value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | **1,814,315,486** |
| Manifest updated at | 2026-11-02T18:20:28Z |

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), awaiting first-page identity verification. These are manifest-declared values, not a fresh rehash of all LFS payloads.

### Tree crosswalk

At start of this pass, the recursive main tree had 4,059 entries and was not truncated:
- PDF paths: 2,712.
- Manifest PDF paths missing from tree: 0.
- Extra sample/fixture PDFs: 20.
- Unmanifested non-sample PDFs: 0.

This is path reconciliation only, not a full LFS payload audit.

## 4. Protected notification checks

The live manifest records and LFS pointer files were re-fetched for the protected documents:

| Document | Manifest bytes | Manifest SHA-256 | LFS pointer |
|---|---:|---|---|
| CBDT Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | OID and size match |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | OID and size match |
| CBDT Notification 137/2026 | 2,070,763 | `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b` | OID and size match |

The underlying PDF payloads were not rehashed in this pass. Prior Actions verification evidence remains recorded. None was requeued.

## 5. Actions and source blockers

[Actions #643](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41492556109) was a manual `workflow_dispatch` run and concluded successfully.

The actual job log reports:
- Download attempts: **0**.
- Retrieval/validation failures: **0**.
- New verified PDFs: **0**.
- Actual new LFS bytes: **0**.
- Permission skips: **253**.
- Source-cooldown skips: **0**.
- Per-item retry-cooldown skips: **9**, all for `egazette.gov.in`.
- Manual cooldown hosts recorded: `www.incometaxindia.gov.in` and `www.mea.gov.in`; manual cooldown skips counted for this run: **0**.
- Priority LFS verification step: success; exact object count was not exposed in the returned job log.

A successful workflow conclusion is not media progress. This run had no eligible download attempt and added no media.

Latest observed scheduled repository workflow run remains [#638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511), created 02-Nov-2026 11:17 UTC. The workflow YAML declares `21 * * * *` UTC. Scheduled events for 12:21–18:21 UTC on 02-Nov were not observed in the latest run listing. The next 19:21 UTC slot had not yet occurred at this checkpoint. The repository workflow's enabled-state API flag remains unverified. The separate hourly automation was directly checked and is enabled with no end date.

## 6. Historical coverage and blockers

Historical work remains incomplete:
- 278 archived-but-unindexed documents.
- 2,488 tracked LFS objects; only 80 hash-checked in the last recorded audit.
- Full LFS hash audit incomplete.
- Subject/year catalogues not reconciled.

Highest-value gaps:
1. Original/as-enacted Income-tax Act 1961 and full amendment/version history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC rules/notifications/circulars/orders/corrigenda.
5. DTAA/TIEA/MoU texts and protocols. The India–USA Indian-notified Convention remains HTML-only, with direct PDF/reproduction terms pending and entry-into-force/effective-date metadata conflicting.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

Specific blockers remain:
- eGazette session/certificate/retrieval issues: respect cooldown; use exact alternate official government URLs only.
- GSTAT strict-TLS issuer/handshake failures and direct timeouts.
- DGTR reproduction-permission restriction.
- India Code and some treaty source terms remain unverified.
- Supreme Court case-specific viewer returns HTML Loading, with no PDF body.

No subject/year family is complete.

## 7. Repository writes

Repository writes were not blocked. The following research changes were committed through the authenticated GitHub Contents API; no PDF/LFS media was pushed through that API:

- Queue enrichment commit: `5ff8ca1fb443f6529ab71d7a755dad5da4d1914c`.
- Source registry checkpoint commit: `8040c64b3d7ec9b6bdc4ddfe947c6bd8f51d94cc`.
- Coverage checkpoint commit: `b92c16793b56204cde45bdf4fe0d051f8301f03b`.
- Backfill plan checkpoint commit: `b2b5ec5741d478aa3829503fe91bc4ba814dbe02`.

The manifest was deliberately left unchanged because no new PDF media was verified. The workflow's schedule remains the processing path; research-only changes do not establish that an ingestion run occurred.

## 8. Final status

No new primary-verified tax-law instrument was found, no new PDF was verified and no actual LFS bytes were added. One existing Supreme Court case candidate was enriched with secondary metadata while its official PDF remains unresolved. Queue: 323 unique IDs. Manifest: 2,703 records and 1,814,315,486 declared bytes. Historical coverage remains incomplete. The separate hourly automation remains enabled without an end date.
