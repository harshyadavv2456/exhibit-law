# Live-first tax-law collector — 14 November 2026, 16:14 UTC

## Live repository state

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main/tree SHA at the start of this audit: `5339678c3cd009cdb2a6c70d9e23562e66078600`.
- Queue blob: `0b65ab1b98b2e9a481ab8d977024ef16de6a95b0`; manifest blob: `87eca5071b26b9fdd63ac20dca925d8805ea9d9f`; source-registry blob: `76c31e0ac513d6cddd937fbe635b96c9f85b17b3`.
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; collector script blob: `0bea4f6a245ffe4257df69cff4cd38361c2d3a5d`.

## New-release discovery: 13:23:02–16:14:02 UTC

- **0** new verified binding tax instruments, **0** new dated guidance versions, **0** new substantive tax judgment/order bodies and **0** new current-release queue IDs were verified in this window.
- CBDT/e-Filing's latest visible dated items remain Notification 141/2026 (dated 04-Nov, listed 06-Nov, effective 01-Apr-2026) and Notification 139/2026 (dated 30-Oct, listed 03-Nov). The 27-Oct Rule 281A item is still a proposal, not an enacted rule. These are existing items, not new releases in this window. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC's Tax Information Portal search surface still shows 10/2026-Central Tax (Rate), dated 28-Oct; direct portal retrieval timed out. No later CBIC instrument was verified. Source: https://taxinformation.cbic.gov.in/
- GST Council's Press Release index still lists the 57th Meeting recommendations dated 08-Oct as its latest press release. Recommendations remain nonbinding until implemented by operative instruments. The 03-Nov officers' committee OM is administrative material, not a new statutory instrument. Sources: https://gstcouncil.gov.in/press-release and https://gstcouncil.gov.in/Standing-Committee-of-Officers
- GSTAT's current homepage shows the BharatKosh circular dated 03-Nov and the bench-reconstitution notice dated 01-Aug. A prior search-result date of 14-Nov is not corroborated by the current homepage; no new dated GSTAT release or substantive judgment body was verified. Direct detail retrieval timed out. Source: https://gstat.gov.in/
- eGazette's visible 14-Nov extraordinary entries 277921–277924 and 277914/277915/277917 identify MoRTH, Railways and BIS matters, not tax instruments. Weekly issues CG-DL-W-14112026-277905/277906/277907 remain multi-ministry/multi-subject issues with unknown contents; they are not classified as tax documents and no PDF identity was established. Source: https://egazette.gov.in/
- Supreme Court search/listing checks surfaced no new tax-specific signed decision body. ITAT surfaces were pronouncement/cause lists only; CESTAT final-order search remains CAPTCHA-gated. No CAPTCHA or access control was bypassed.
- The 13-Nov eGazette candidates 277892, 277893 and 277899 remain existing metadata-only queue items; they were not treated as new releases or archived.

## Queue, manifest and media

- Queue: **934 records / 934 unique IDs / 0 duplicates**; 360 direct PDF URLs, 79 candidate URLs (74 candidate-only), and 500 entries with no PDF URL. The latest queue integrity note records one historical Income-tax Rules, 1962 source candidate added; this is historical backfill, not a new publication.
- That historical candidate is `income-tax-rules-1962-official-department-pdf-version-pending`, with an official department URL but an unknown exact version/cut-off date and `terms_review_pending` rights status. No PDF binary was downloaded or identity-verified: https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf
- Manifest: **2,714 records / 2,712 unique IDs / 2 duplicate IDs**; 2,713 downloaded-status records and 1 pending identity record; 2,703 PDF paths and 11 non-PDF official JSON schema records; **1,819,848,171 declared bytes** (1,819,026,303 downloaded-status bytes; 821,868 pending bytes).
- The manifest's 15:51:50 UTC last-run summary records **0 attempts, 0 new files, 0 bytes downloaded, 0 bytes archived and 0 failures**; 816 permission skips and 9 item-retry cooldown skips (eGazette and NAA). Its manual-cooldown host list includes `www.incometaxindia.gov.in`.
- PDF tree: **2,724 PDF paths**; **2,457 LFS pointer texts** (322,010 Git bytes); 2,436 manifest-matched pointers with 1,556,439,188 manifest-declared payload bytes; 267 ordinary-Git PDFs (258,143,183 bytes); 21 unmatched pointer paths (one Finance Act 2025 duplicate alias and 20 sample fixtures). Full LFS payload rehash was not performed. Pointer-declared payload sizes are not fresh binary downloads.
- **New verified PDFs: 0. Actual LFS payload bytes added: 0.** No PDF binary was created or uploaded in this audit.
- Notification 121/2026 remains `downloaded` with `media_verification.status=verified`, actual byte count 421,278, SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, and matching pointer size. DGIT(Systems) Notification 3 of 2026 remains `downloaded`/verified, 929,515 bytes, SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, and matching pointer size. Neither was requeued or rehashed.

## Workflow and source-host observations

- The repository workflow remains scheduled hourly at minute 21 UTC (`21 * * * *`) and its YAML orders discovery before queue processing. The latest scheduled Actions run is [#944](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43603825248), attempt 3. It failed before visible steps; no runner was allocated and log retrieval returned `404 BlobNotFound`. The collector did not execute, so this run produced no runner-side source reachability results.
- `www.incometax.gov.in`: official e-Filing latest-news pages were accessible in web research; the latest dated tax-law item surfaced was 06-Nov. This is not a GitHub-runner test.
- `gstcouncil.gov.in`: official home and press-release pages were accessible in web research; latest substantive press release is 08-Oct. This is not a GitHub-runner test.
- `taxinformation.cbic.gov.in`: search index visible; direct page retrieval timed out (HTTP 400 from the web reader); prior runner issuer-chain TLS failure remains unresolved.
- `egazette.gov.in`: search-index results visible; direct page open was unavailable and prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains the known blocker. TLS verification was not disabled.
- `gstat.gov.in`: homepage surfaced in search; direct detail open timed out; prior runner strict-TLS failure has not been retested.
- `www.incometaxindia.gov.in`: manual cooldown remains active until 2026-11-15T04:20:21Z after 11 prior HTTP 403 failures; do not retry before expiry.
- `www.mea.gov.in`: HTTP 403 on treaty database. `cestat.gov.in`: CAPTCHA-gated. `itat.gov.in`: direct notice-board timeout; lists only. `indiacode.nic.in`: catalogue search result only; direct page timed out. `www.indiabudget.gov.in`: archive index visible but legacy terms page inaccessible.
- These web-reader observations must not be described as GitHub Actions runner success. The failed Actions attempt did not execute a source probe.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Income-tax Act, 2025 enactment provenance, original text, commencement and amendment history.
3. Year-wise enacted Finance Acts, Bills and memoranda, especially 2009–2014 and the enacted Finance Act, 2010; the 21 Finance Bill 2010 components remain `terms_review_pending` and must stay distinct from enacted law.
4. Income-tax Rules, 1962/2026, amending notifications/corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendment chains.
6. DTAA/TIEA/MoU/protocol texts and amendment history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Full LFS payload rehash and reconciliation of 21 unmatched pointer paths.

**Coverage is incomplete. No subject/year catalogue is marked complete.** Continue new-release discovery first on every run; historical inventory remains secondary and rights/source gated.