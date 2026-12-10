# 15-Nov-2026 12:22 UTC — live-first official release sweep and historical court-source resolution

## Run baseline and live repository state

- Discovery window: **2026-11-15 11:07:48–12:22:04 UTC**.
- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Latest commit observed before this run: `45530deef171f6fbca1cd59459ee0658c3a8326a`. This run's metadata commits: queue update `9b9a6a777f978eb1376e6dfebdf970e13fbded10`; source-registry update `bfbc13208258a5fabdab57f22188619efb75884f`.
- Live file blob SHAs before updates: queue `198d6105ac954ff242a08a1ec42e6e856d7f9be8`; manifest `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2`; source registry `56720ac85833c02d03eb5f1d7b99636afc2da559`; coverage `0f0c5b4beb9031fb89adb861a421221efbcd0054`; backfill plan `464ea7e68345867f432ba44393730230e89dd6f8`; latest `af4722c5987b1c8b91b7f90c306633e48c07f518`; workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.
- A fresh recursive private-repository tree response was not available through the connected reader. The last complete recursive tree snapshot remains 07:09 UTC (4,390 entries, not truncated); current individual files were fetched directly. No claim is made that a new full-tree audit ran.

## New-release discovery

- **0** new binding tax instruments verified.
- **0** new dated statutory-guidance versions verified.
- **0** new substantive tax-judgment/order bodies published in the discovery window.
- **0** new queue IDs created.
- Income Tax e-Filing's official Latest News page still shows Notification 141/2026 (listed 06-Nov; instrument dated 04-Nov; effective 01-Apr-2026), Notification 139/2026 (listed 03-Nov; instrument dated 30-Oct), and the 27-Oct Seventh Amendment Rules proposal. The two notified instruments are already represented; the proposal remains a proposal, not notified Rules. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC-GST's official What's New list remains HSNS Cess Notifications 01/02/03 of 2026, Advisory 09/2026 and HSNS Act 35/2025. Source: https://cbic-gst.gov.in/
- CBIC Tax Information search indexing still surfaces 10/2026-Central Tax (Rate), dated 28-Oct; direct portal opening timed out. Source: https://taxinformation.cbic.gov.in/
- GST Council's latest substantive press release remains the 57th Meeting recommendations dated 08-Oct-2026. These are recommendations, not operative law unless implemented by instruments. Source: https://gstcouncil.gov.in/press-release
- eGazette's latest surfaced Finance Ministry index rows remain dated 13-Nov (including existing queued candidates 277892, 277893 and 277899). Direct official PDF requests for 277891, 277892, 277893 and 277899 were inaccessible through web retrieval; no alternate official binary endpoint was located in this pass. Prior GitHub Actions strict-TLS certificate-verification failure for `egazette.gov.in` remains unresolved; TLS was not bypassed. Source index: https://egazette.gov.in/
- ITAT's 13-Nov notice-board/What's New uploads were pronouncement lists, cause lists, bench constitution and administrative notices; no individual signed substantive judgment body was verified. Source: https://itat.gov.in/judicial/notice_board
- CESTAT's 13-Nov uploads were weekly dispatch reports; final-order search remains CAPTCHA-gated. No CAPTCHA bypass. Source: https://cestat.gov.in/noticestatus
- Supreme Court's Latest Judgements page currently reports no documents; Latest Orders shows a 05-Nov non-tax order. No new substantive tax judgment was found in this window. Sources: https://www.sci.gov.in/latest-judgements/ and https://www.sci.gov.in/latest-orders/

## Historical backfill — one existing candidate enriched and one new candidate added

The existing queue candidate `sc-order-diary-10607-2023-orissa-mining-income-tax-uploaded-2026-10-28` had no direct PDF URL and an unresolved classification. It is now enriched from the official Supreme Court PDF endpoint:

- **Case:** *Principal Commissioner of Income Tax, Bhubaneswar v. Orissa Mining Corporation Ltd.* and connected appeals.
- **Citation/date:** 2026 INSC 1171; judgment dated 28-Oct-2026.
- **Case identifier:** SLP (C) No. 14546/2023 and connected matters; Diary No. 10607/2023. The PDF's first page does not print the former asserted C.A. No. 13959/2026, so that incorrect case-number wording was removed.
- **Official PDF endpoint:** https://www.sci.gov.in/sci-get-pdf/?diary_no=106072023&from=latest_judgements_order&order_date=2026-10-28&type=j
- The official 13-page PDF was parsed in web research. Its first page identifies the Court, citation and parties; its last page dates the judgment 28-Oct-2026. It is a substantive, reportable income-tax reassessment judgment. The Court holds that section 143(2) notice is mandatory for reassessment under section 147; participation and a section 142(1) letter do not cure complete non-issuance, and section 292BB does not apply where no notice was issued.
- The existing queue item now carries the official PDF endpoint, publication/issue date, document class and first-page identity groups. **This is metadata/source enrichment only.** No runner-side raw `%PDF-` signature, final URL, actual byte count, SHA-256 or matching LFS pointer has been verified. It is not archived and remains pending media validation.


A second high-value historical case-law candidate was added after the official Delhi High Court source was found:

- **Case:** *Commissioner of Customs (Export) v. G.D. Manglam Exim Pvt. Ltd.* and connected exporters.
- **Citation/date:** 2026:DHC:9812-DB; reserved 17-Sep-2026, pronounced and uploaded 04-Nov-2026.
- **Lead case:** CUSAA 92/2025, CNR DLHC010429822025; the 88-page judgment disposes of 22 connected appeals.
- **Official PDF:** https://delhihighcourt.nic.in/app/showFileJudgment/75004112026CUSAA922025_152651.pdf
- The official PDF's first page identifies the Delhi High Court, neutral citation, lead case and parties; the final page confirms the date and disposition. The Court allowed the appeals, set aside CESTAT Final Order Nos. 59488-59509/2024 and restored the 30-May-2023 Order-in-Original, except that the penalty on Nitin Gupta remains set aside for failure to comply with section 124 notice/document/hearing safeguards. It held that absence of fresh section 14 valuation determination does not by itself bar consideration of evidence in the separate statutory enquiry into deliberate misdeclaration to obtain drawback/export incentives.
- A new high-value queue candidate was added with first-page identity groups. **Reproduction is held:** the official Delhi High Court Copyright Policy requires prior email permission, and its Terms & Conditions prohibit storing site material in an electronic retrieval system without written permission. The queue item is marked `permission_required`; no binary retrieval is authorized until written permission/legal clearance. No raw `%PDF-`, final URL, byte count, SHA-256 or LFS pointer is claimed.

No third-party mirror was used as an archival source.


## Copyright and pipeline permission reconciliation (12:27 UTC)

- The Supreme Court of India Copyright Policy (https://www.sci.gov.in/website-policies/) permits reproduction of site contents with due/prominent source acknowledgement and excludes material identified as third-party copyright. The existing **2026 INSC 1171** queue item now records this public reproduction licence, source-policy evidence URL, attribution requirement and item-level third-party review. Its PDF remains pending runner-side binary/LFS validation.
- The Delhi High Court Copyright Policy (https://delhihighcourt.nic.in/web/copyright-policy) requires proper permission by email before reproduction; its Terms & Conditions (https://delhihighcourt.nic.in/web/term-conditions) limit downloads to personal/non-commercial use and prohibit systematic database creation and storage in an electronic retrieval system without prior written permission. The **2026:DHC:9812-DB** queue item is explicitly `permission_required`; no section 52(1)(q)(iv) exception is assumed in the face of this court-site restriction.
- `scripts/ingest_official_pdfs.py` now records the Supreme Court public reproduction licence and the Delhi High Court written-permission hold for their official hosts. `tests/test_collection_permission_guard.py` adds regression tests for both outcomes. **These tests were not run in a GitHub runner** during this orchestration because the latest inspected Actions jobs failed before runner allocation.

## Queue, manifest and media

- **Queue after metadata updates:** 939 records / 939 unique IDs / 0 duplicates; 363 direct PDF URLs; 79 candidate-URL records (74 candidate-only); 502 records without either. Queue updated at 12:27:12 UTC. New queue blob SHA: `081db5228bd807ecb220051481507d7aa1630cda`.
- **Manifest:** 2,714 records / 2,712 unique document IDs / 2 duplicate IDs; 2,713 `downloaded` statuses and 1 `pending_identity_verification`; **1,819,848,171 manifest-declared bytes**. Manifest blob SHA remains `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2`; `updated_at_utc` and `last_run_summary.time_utc` remain 2026-11-14 20:17:38 UTC. The summary is stale and was not used as this run's metrics.
- **New verified PDFs:** 0. **Actual LFS payload bytes added:** 0.
- Latest complete crosswalk remains 2,457 LFS pointer files; 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes; 267 ordinary-Git PDFs declaring 258,143,183 bytes; 21 unmatched pointer paths. No full LFS payload rehash was performed. Pointer sizes and manifest declarations are not fresh payload verification.
- Notification 121/2026 remains `downloaded`, with `media_verification.status=verified`, 421,278 bytes and SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its current LFS pointer text matches OID and size.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`, with `media_verification.status=verified`, 929,515 bytes and SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its current LFS pointer text matches OID and size.
- Those two protected notifications were not requeued. Pointer consistency was checked; their full binaries were not rematerialized/rehashed in this run.

## Actions and source-host status

- Scheduled [Actions run #952](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43707359055) failed at 11:07:16 UTC before runner allocation: job `132791208224`, `runner_id=0`, zero visible steps; job-log retrieval returned 404 `BlobNotFound`.
- The separate retry of [run #948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359), attempt 7, also failed before runner allocation: job `132791272749`, `runner_id=0`, zero visible steps; log retrieval returned 404 `BlobNotFound`.
- Collector attempts/failures: **0 / 0**. Runner-side host probes: **0**. The 404 response does not expose the upstream Actions startup cause.
- Web-research observations only: `www.incometax.gov.in`, `cbic-gst.gov.in`, `www.gstcouncil.gov.in`, `itat.gov.in`, `cestat.gov.in` and the official Supreme Court PDF endpoint responded. `taxinformation.cbic.gov.in` direct opening timed out; its search index returned the 28-Oct item. eGazette index/search surfaces responded but direct PDF requests timed out. CESTAT final-order search is CAPTCHA-gated.
- **No host is labelled runner-working or runner-failing from this run**, because no Actions runner was allocated.

## Highest-value historical gaps

- Original as-enacted Income-tax Act, 1961 and reconciled amendment/commencement chain; Income-tax Act, 2025 provenance and amendment history.
- Finance Acts/Bills/memoranda 2009–2014, especially the original Finance Act 2010 Gazette binary.
- Income-tax Rules 1962 and 2026, amendment/corrigendum chain, annual forms, schemas and validation rules.
- CGST/IGST/UTGST and Compensation Acts, Rules and CBIC notification/circular/order series.
- DTAA/TIEA/MoU/protocol texts.
- Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, including raw media validation for 2026 INSC 1171, 2026:DHC:9812-DB and 2026 INSC 536.
- Reconcile 21 unmatched LFS pointer paths and complete a full LFS payload rehash.

**Coverage remains incomplete. No subject/year catalogue is marked complete.** No repository write was blocked in this run; no manifest or PDF/LFS media was changed.

## Workflow verification and commit correction (12:31 UTC)

- The live workflow file remains unchanged at blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Its hourly cron is `21 * * * *`; the actual step order is eGazette live discovery → Income Tax/CBIC/GST Council/DGTR discovery → Supreme Court tax-order discovery → Gazette historical backfill → metadata reconciliation → priority LFS verification → PDF ingestion. The permission-guard test is already included in the workflow at the pre-discovery compile/test stage and in the push path filter; no workflow change was needed.
- **Correction:** an attempted workflow update mistakenly checked whether the test filename appeared anywhere in the file (it already appeared in the push-path filter) instead of checking for the test command. The connected GitHub update action created commit `db80391bed4a6cd12c037496132835ac1ec4594f` with no file diff (`files=null`, unchanged content SHA). This was an unintended no-op commit and violated the requested no-empty-commit rule. No repository file, manifest, PDF or LFS object changed in that commit. No history rewrite or alternate write path was attempted; the mistake is recorded here and no further no-op writes will be made.

