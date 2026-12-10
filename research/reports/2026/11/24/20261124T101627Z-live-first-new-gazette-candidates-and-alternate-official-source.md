# NeuroTrom — live-first tax-law discovery report

**Checked:** 24 November 2026, 15:46 IST / 2026-11-24T10:16:27Z  
**Discovery window:** 2026-11-24T00:16:00Z to 2026-11-24T10:16:27Z  
**Priority:** new official publications first; historical backfill remains secondary.

## Executive delta

- **2 new official Gazette listing candidates** were published on 24-Nov-2026 and staged in the existing official discovery index for idempotent queue import:
  - Gazette ID `CG-DL-E-24112026-278152` — Ministry of Finance, “Tariff Value Notification”.
  - Gazette ID `CG-DL-E-24112026-278150` — Ministry of Finance, title beginning “Notification under section 536(2)(a) and (b) ...”.
- These are **listing-only candidates**, not verified instrument identities. Exact notification numbers, operative text, legal classification, issue dates and effective/commencement dates remain unresolved. Neither is marked as enacted-law classification or archived media.
- **New enacted Acts/Rules, fully text-verified CBDT/CBIC instruments, GST Council recommendations, and substantive signed tax-judgment/order bodies verified in-window: 0.**
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Queue IDs added and confirmed: 0. Manifest records added: 0.**
- The two candidates were appended to `research/discovery/egazette-mof-cbdt-gst-2024-01_2026-10.json` as unclassified metadata-only rows. The existing `scripts/queue_gazette_backfill.py` reads this index and will import them idempotently into `research/download-queue.json` on the next successful workflow run. **Queue insertion is not yet confirmed** because no collector step has executed.
- A new alternate official source was found for an already-known item: CBDT Notification 149/2026 / Gazette 278096 is available as a parsed PDF page on the Income Tax Department domain. It is not new in this window and was not requeued.
- No third-party media was used. A third-party-only lead for Gazette 278148 was not accepted as official evidence. TLS verification was not weakened.

## New official listing candidates

### 1. Gazette ID CG-DL-E-24112026-278152

- **Official listing title:** “Tariff Value Notification”.
- **Publisher shown:** Ministry of Finance.
- **Official publish date:** 24-Nov-2026.
- **Official source:** [eGazette recent extraordinary gazettes](https://egazette.gov.in/).
- The direct PDF URL could not be resolved through the current retrieval channel. No notification number, S.O. number, issuing department, statutory authority, tariff tables, operative text or effective date is asserted.
- **Repository treatment:** staged in `unclassified_recent` with blank `pdf_url`, `official_pdf_url_resolved=false`, `instrument_identity_verified=false`, `direct_pdf_binary_verified=false`, and `collection_permission=terms_review_pending`. It remains a metadata-only candidate.

### 2. Gazette ID CG-DL-E-24112026-278150

- **Official listing title:** “Notification under section 536(2)(a) and (b) ...”.
- **Publisher shown:** Ministry of Finance.
- **Official publish date:** 24-Nov-2026.
- **Official source:** [eGazette recent extraordinary gazettes](https://egazette.gov.in/).
- The visible title references section 536(2)(a) and (b), but the full title, beneficiary, exact notification number, operative text, legal effect and effective date were not exposed by the official listing. The direct PDF URL and binary were not resolved.
- **Repository treatment:** staged in `unclassified_recent` with blank `pdf_url`, all identity/binary flags false, and `collection_permission=terms_review_pending`. It remains a metadata-only candidate.

### Official listing entries excluded from the tax-law queue

- **278149:** the official title concerns allowing imports of alkaloids under the NDPS Rules. This is a drug-control instrument, not a tax-law publication.
- **278154:** the official title concerns an auction/re-issue of Government securities, not a tax-law instrument.
- **278148:** a Regional Air Connectivity Fund Trust Schedule III notification surfaced only through a third-party index in this pass. No matching official eGazette listing or exact alternate official source was verified; it was not accepted or queued.

## Alternate official source found for an existing candidate

**CBDT Notification No. 149/2026, S.O. 6323(E), Gazette ID CG-DL-E-20112026-278096** is already recorded as an existing candidate in prior repository evidence; it was not requeued.

- Official alternate PDF page: [Income Tax Department — Notification 149/2026](https://www.incometaxindia.gov.in/documents/d/guest/notification-no-149-2026-pdf).
- The official PDF text identifies the Telangana Building & Other Construction Workers Welfare Board and states deemed applicability for AY 2024-25 to AY 2026-27, relevant to FY 2023-24 to FY 2025-26.
- This is a useful alternate **official host** to investigate for the exact Gazette 278096 instrument, but the raw binary `%PDF-` signature, final URL, actual byte count, SHA-256 and LFS payload have not been verified. It is not archived.

## Other official-source checks

- **Income Tax e-Filing:** the [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) page still shows Notification 141/2026 (dated 04-Nov, listed 06-Nov) and Notification 139/2026 (dated 30-Oct, listed 03-Nov) as the latest dated statutory cards. No later card surfaced.
- **CBDT notifications:** the official [Notifications index](https://www.incometaxindia.gov.in/notifications) responded. The official PDF page for Notification 149/2026 also responded and parsed, as described above.
- **CBIC:** searchable pages on the [Tax Information Portal](https://taxinformation.cbic.gov.in/) returned older tariff notifications (including 09/2026-Customs (N.T.) and 42/2026-Customs (N.T.)). No exact official portal record for the new 278152 candidate was found. The direct portal root had timed out in the previous check; no runner-side test occurred.
- **GST Council:** the latest visible substantive press release remains the [57th Meeting recommendations](https://gstcouncil.gov.in/press-release) dated 08-Oct-2026. Recommendations remain nonbinding until implemented through operative legal instruments.
- **Supreme Court:** the official [Latest Orders](https://www.sci.gov.in/latest-orders/) page responded and showed 23-Nov-2026 uploads at the top; no 24-Nov tax-related order listing was visible. The two tax-related listing/viewer records from the previous checkpoint still have no verified order body or direct PDF binary. Other 23-Nov tax/customs/GST listings had upload times before the previous checkpoint and are not counted as new.
- **ITAT:** [the official notice-board page](https://itat.gov.in/judicial/notice_board) returned HTTP 502 through the web reader; no signed decision body was verified.
- **GSTAT:** [the official site](https://gstat.gov.in/) was inaccessible through the web reader; prior official homepage evidence reports E-Journal judgments through 31-Aug-2026.
- No new treaty, India Code, High Court, CESTAT or other tribunal substantive decision was verified in this bounded window.

## Live repository state

- **Main at check start:** `f79ba4a40dae127a558fb70059e81aff181a8d91`.
- **Discovery index:** blob `03f3b3186202e26a9489c2cfe98ad18345477caa` (246,300 bytes) was updated with the two candidates. New blob: `4d1432fca2724db5d39837c7f5d15febe0fc9a9f`. Staging commit: `7a80f58703fcff67cee846123f6db4e8d408b759`.
- **Queue:** unchanged blob `b9a1c4519618373d9d3a99e660603f16ebf1cdde`, 3,988,111 bytes. Last parsed snapshot remains **1,038 unique IDs** (checkpoint 23-Nov 11:39:52Z). The current 3.99 MB file returned empty content from UTF-8, base64 and line-range fetches; it was not parsed or modified.
- **Manifest:** unchanged blob `5a430f0357cffd7fc773a3e4df1f08ffd103b866`, 5,310,878 bytes. Last parsed snapshot remains **2,716 records / 2,714 unique IDs / 2 duplicates; 2,715 downloaded / 1 pending; 1,820,669,294 manifest-declared bytes**. These are stale manifest claims, not a fresh PDF/LFS audit.
- Notification 121/2026 and Notification 3 of 2026 remain marked downloaded in the unchanged manifest; neither was requeued or re-downloaded.

## GitHub Actions and runner status

- The workflow file `.github/workflows/ingest-official-pdfs.yml` remains at blob `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. It declares hourly cron `21 * * * *` UTC, has `workflow_dispatch`, keeps strict TLS, and orders current eGazette/portal/Supreme Court discovery before queue expansion, LFS verification and PDF ingestion.
- The last verified run remains [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3. Job 138113467731 completed with failure and returned no steps; authorized log retrieval returned 404 `BlobNotFound`.
- The current Actions run-listing endpoint was not available through the connected GitHub tools, so no newer run number, URL or status is claimed.
- Collector attempts and document-level failures are not measurable for the last verified run because no collector step ran. No runner-side source-host probe occurred; runner-working and runner-failed host lists remain unobserved in this run.
- Known prior runner blocker remains `egazette.gov.in` TLS certificate verification failure. Verified TLS was not weakened.

## Historical backfill status

No subject/year catalogue family was reconciled and no historical PDF was archived in this run. Highest-value gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O. 969(E), 26-Mar-1962 — and all amending notifications/corrigenda.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete original Finance Act 2010.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 commencement, amendment and transition history.
5. CGST/IGST/UTGST/Compensation Acts, post-2017 CBIC Rules/notifications/circulars/orders and state GST instruments.
6. DTAA/TIEA/MoU treaty texts, protocols and entry-into-force/effective-date versions.
7. Signed substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointer paths, duplicate manifest IDs and unindexed archive PDFs.

Coverage remains incomplete. No subject/year family is declared complete.

## Conclusion

Two new official tax-law scope-review candidates were discovered from the 24-Nov eGazette listing and staged in the existing discovery index for idempotent queue import. The exact instruments and effective dates remain unverified; no PDF binary or LFS payload was obtained. The next successful scheduled workflow run must import these metadata-only candidates, then resolve alternate official binary sources without weakening TLS. Historical coverage remains incomplete and secondary to current-release monitoring.

## Protected priority LFS pointer continuity check

The two protected pointer files were fetched from live `main`:

- `documents/official/income-tax/2026/income-tax-notification-121-2026-fifth-amendment-rules-068796bd3285.pdf`: LFS OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size **421,278 bytes**.
- `documents/official/notifications/income-tax/2026/dgit-systems-notification-3-2026-form-98-registration-309139f3b8b1.pdf`: LFS OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size **929,515 bytes**.

These live pointer OIDs/sizes match the previously verified manifest values. This is pointer/manifest continuity only: the underlying LFS payloads were not downloaded again, and the current large manifest JSON could not be parsed through the connected file reader. No new payload-integrity claim is made.

**Main SHA before this report amendment:** `a941302b2fafa4c3101bb4518f76e47d004214a9`.

## Final post-write verification

- Main head immediately before this final report update: `2359d8d325545f810f0201fbfda0f6a2acd40f7f`.
- Current discovery-index blob before this report update: `c32db54cc05653eff1033c1e7940e34fe495efe1`. A fresh parse confirms both Gazette IDs 278150 and 278152 are present exactly once in `unclassified_recent`, with blank PDF URLs and identity/binary verification flags false. The index contains three unclassified recent rows total.
- Queue blob remains `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; manifest blob remains `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Both remain unreadable through the connected file reader at their current sizes, so no current queue count or fresh manifest count can be asserted.
- `research/LATEST.md`, `research/backfill-plan.md`, and `research/COVERAGE.md` were updated and re-fetched successfully. The new checkpoint is at the top of all three.
- The protected Notification 121/2026 and DGIT(Systems) Notification 3/2026 live LFS pointer texts were re-fetched and their OIDs/sizes match the previously verified manifest values; their underlying payloads were not downloaded again.
