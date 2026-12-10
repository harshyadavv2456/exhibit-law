# Live-first official tax-law and court-listing check — 19-Nov-2026 20:21 IST / 14:51 UTC

## Executive result

- **New official court-listing candidates:** 3 metadata-only records added: two Supreme Court customs order listings uploaded on 19-Nov-2026 and one Delhi High Court stamp-duty judgment listing dated 19-Nov-2026.
- **Carry-forward official Gazette candidate:** 1 metadata-only record added for the Ministry of Finance eGazette listing CG-DL-E-18112026-278035, published 18-Nov-2026. It had been identified in the previous run but not persisted after a write transport error.
- **New statutory tax instruments verified:** 0. No new enacted Act, Finance Act, Rules amendment, CBDT/CBIC notification/circular/order, dated form/guidance version, GST Council material or treaty protocol was verified in this check window.
- **New substantive judgment/order bodies verified:** 0. The Supreme Court and Delhi High Court records are official listing metadata only; no individual order/judgment body was retrieved.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0. No PDF was downloaded or archived.

## Discovery window and sources

The previous persisted official-release sweep was 2026-11-18T11:12:00Z. This check covered that checkpoint through 2026-11-19T14:51:12Z.

### New official court-listing candidates

1. **Commissioner of Customs — Kandla Customs v. Kitchen Xpress Overseas Ltd.** — Supreme Court of India, C.A. No. 7402/2025, Diary No. 21929/2025, order date 18-Nov-2026; latest-orders listing uploaded 19-Nov-2026 at 17:20:58 IST (11:50:58 UTC). The title indicates a customs matter, but the individual order body and direct PDF remain unresolved. Queue record: `sc-order-diary-21929-2025-kitchen-xpress-2026-11-18`.
2. **Nitin Khandelwal v. Principal Commissioner of Customs (Import)** — Supreme Court of India, C.A. No. 13626/2026, Diary No. 14364/2025, order date 19-Nov-2026; listing uploaded 19-Nov-2026 at 17:20:01 IST (11:50:01 UTC). The individual order body and direct PDF remain unresolved. Queue record: `sc-order-diary-14364-2025-nitin-khandelwal-2026-11-19`.
3. **AM Mining India Private Limited v. Collector of Stamps Delhi & Anr.** — Delhi High Court, W.P.(C) 13257/2026 & CM APPL. 61638/2026, judgment date 19-Nov-2026. The Court homepage lists the judgment and the official pronouncement PDF lists the case at item 3. That PDF is a pronouncement list, not the judgment. The individual signed judgment, statutory basis and holding remain unresolved; the Court's terms require prior written permission for systematic reproduction/storage. Queue record: `delhi-hc-wpc-13257-2026-am-mining-india-collector-stamps-2026-11-19`.

Official sources:
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/)
- [Delhi High Court homepage / latest judgments](https://www.delhihighcourt.nic.in/web/)
- [Delhi High Court 19-Nov-2026 pronouncement list](https://www.delhihighcourt.nic.in/files/2026-11/announcements/j_19112026.pdf)
- [Delhi High Court terms](https://delhihighcourt.nic.in/web/term-conditions)

### Carry-forward Gazette listing

The official eGazette Recent Extraordinary Gazettes listing identifies a Ministry of Finance entry titled “Corrigenda to CGST Amendment rules 2026 dated 26 October 2026”, publish date 18-Nov-2026, Gazette ID **CG-DL-E-18112026-278035**. The underlying official PDF was not retrieved or parsed. The queue record is deliberately unclassified, has no `pdf_url` or `candidate_pdf_url`, and is blocked by the eGazette terms-review gate. Do not infer the exact instrument, effective date or operative corrections from the listing title.

- [Official eGazette](https://egazette.gov.in/)
- [eGazette terms / copyright information](https://egazette.gov.in/Aboutus.aspx)

### Other official catalogue checks

- Income Tax e-Filing Latest News still surfaced Notification No. 141/2026, dated 04-Nov-2026 and displayed 06-Nov-2026, as its latest dated statutory item. No newer CBDT publication was verified. [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- CBIC Tax Information Portal search/index surfaces continued to show updates dated 28-Oct-2026; no later dated CBIC notification/circular was verified. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/)
- ITAT What's New surfaced new pronouncement/cause-list material uploaded 19-Nov-2026. No individual signed tax-order body was resolved; lists were not queued as judgments. [ITAT What's New](https://itat.gov.in/page/whatsnew)
- No newer substantive GST Council recommendation or treaty protocol surfaced. The latest identified substantive GST Council recommendations remain from the 57th meeting dated 08-Oct-2026. [GST Council](https://gstcouncil.gov.in/)

## Live repository checkpoint and queue update

At run start:
- Main SHA: `75fd5f6854243024c3de031018c5f7bc8541623b`
- Tree SHA: `6557b76c4d770998cd5bb30daa135e5410e1ed12`
- `research/download-queue.json`: `d8ef8c2a0cab1b1027ae80df65397725270d2b28`
- `research/download-manifest.json`: `a05b16e9c01a618714ab8a59afc2c266c86feb01`
- `research/source-registry.json`: `96b72770254bf95828c285b3c424b55f35762fcd`
- `research/COVERAGE.md`: `e1d32782c0cc68c312dfb9c060d9a0808eb7f6f4`
- `research/backfill-plan.md`: `f65e10a57adc0eaa8691b43e5ddebab4cd435bb0`
- `research/LATEST.md`: `1e89951563da68fc015bd17121852bbbc0abf384`

The queue update succeeded through the normal authenticated GitHub Contents API. Commit: `9ead50be3382e3b304488481aa5220aa1a79fa04`; resulting tree SHA: `8534369dd75b096abde7d57bb9e5180736dfafef`; resulting queue blob: `30b0bf1012930256b4c544d8884d879ff4b4528c`. No repository write was blocked in this run.

Live queue after update:
- **1,001 records / 1,001 unique IDs / 0 duplicate IDs**
- 369 direct PDF URLs
- 103 candidate PDF URLs (98 candidate-only)
- 534 records without a direct or candidate PDF URL

All four new records are metadata-only and have blank `pdf_url` and `candidate_pdf_url`. The Gazette record remains unclassified. Court records remain pending body, media and rights checks.

## Manifest and media inventory

Live manifest:
- **2,716 records / 2,714 unique document IDs / 2 duplicate IDs**
- 2,715 records with status `downloaded`; 1 record remains `pending_identity_verification`
- **Total manifest-declared bytes:** 1,820,669,294
- Downloaded-status declared bytes: 1,819,847,426
- Pending record declared bytes: 821,868

Live tree:
- 4,432 entries; tree response was not truncated
- 2,726 PDF paths
- 2,459 pointer-sized PDF paths (322,272 bytes of Git pointer text)
- 267 ordinary Git PDF files (258,143,183 bytes)
- 1 unindexed `documents/official/` PDF alias remains; the prior source-registry audit identified it as the Finance Act 2025 alias matching an existing manifest SHA/size.
- Manifest paths missing from the live tree: 0
- Manifest-declared bytes on pointer-sized paths: 1,557,260,311. This is a manifest claim, not a fresh LFS payload re-hash.

No new PDF binary was downloaded, validated or archived. No LFS payload bytes were added. Existing LFS payloads were not re-downloaded or re-hashed. Pointer-text size is not actual LFS payload size.

### Protected notifications

Both records were rechecked in the live manifest and their current Git tree pointer files:
- **CBDT Notification 121/2026:** downloaded; manifest size 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; current pointer text contains the same OID and size.
- **DGIT(Systems) Notification 3 of 2026:** downloaded; manifest size 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; current pointer text contains the same OID and size.

Neither was requeued. This confirms the manifest/pointer metadata match, not a fresh download or payload re-hash.

## Workflow and source-host execution

The authoritative workflow remains `.github/workflows/ingest-official-pdfs.yml`, with `workflow_dispatch` and cron `21 * * * *`. Its current order is live eGazette discovery, official portal discovery, Supreme Court discovery, Gazette backfill discovery, archive reconciliation, priority-LFS checks, then PDF ingestion. Discovery remains ahead of ingestion.

Last inspectable Actions run:
- [Run #979](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44452713977)
- Run ID `44452713977`, latest inspected attempt 5
- Job `135525869808` concluded failure; the job exposed 0 steps.
- Job-log retrieval returned 404 `BlobNotFound`.
- No runner-side source probes, collector attempts, downloads or LFS writes are evidenced by this attempt.
- A newer scheduled run after the manifest's 12:37:59 UTC summary could not be independently verified through the current Actions-listing surface. Do not infer its status.

Source observations in this run were web-search/reader observations only, not GitHub Actions runner tests:
- eGazette listing metadata surfaced; direct PDF open did not succeed in the web reader. The previously recorded runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved and was not re-tested.
- Supreme Court latest-orders search listing surfaced; opening the page through the reader returned “No records found”; individual order bodies remain unresolved.
- Delhi High Court homepage and pronouncement list were readable; individual judgment body unresolved.
- Income Tax e-Filing and CBIC portal search/index surfaces surfaced dated catalogue entries, but no runner tests occurred.
- ITAT pronouncement list surfaced; no individual order body.
- MEA, GST Council and tribunal hosts were not runner-tested in this run. Prior MEA 403, CESTAT CAPTCHA and GSTAT/eGazette runner TLS issues remain historical blockers unless a later runner probe changes them.

## Historical backfill

No historical media batch ran because no new runner-backed collector execution was verified. The next highest-value tranche remains:
1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement/savings chain.
2. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962), exact version cut-offs, amending notifications and corrigenda.
3. Finance Acts and original Gazette binaries by year, separately from Bills and nonbinding memoranda.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 version/commencement history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU texts and protocols with signature, entry-into-force and effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments, not cause lists or metadata-only listings.
8. Reconciliation of unmatched LFS pointer paths and archive-wide payload re-hash.

The historical catalogue sweep is not complete. No subject/year coverage-complete status is asserted.

## Final delta

- 3 new official court-order/judgment listing candidates queued, metadata-only.
- 1 previously identified eGazette listing carried forward, metadata-only and unclassified.
- 0 new verified PDFs; 0 actual LFS payload bytes added.
- Queue: 1,001 unique records.
- Manifest: 2,716 records, 1,820,669,294 total declared bytes.
- Actions: last inspectable run #979 attempt 5 failed before steps; no current runner metrics.
- Main SHA after queue update: `9ead50be3382e3b304488481aa5220aa1a79fa04`.
- Coverage remains incomplete.
