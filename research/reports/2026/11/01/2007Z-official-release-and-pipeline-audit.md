# NeuroTrom AI Tax-Law Collector — official-release and pipeline audit

**Checked:** 2 November 2026, 01:37:35 IST (1 November 2026, 20:07:35 UTC)  
**Main at start:** `cb8a0f27dc4c3594728da646f89799808766652f`  
**Root tree at start:** `426a28da83abeaf4df2e36fc9c98323a1cc991ff`  
**Live blobs at start:** manifest `bd889e72b205099398363027da31d4b19028593b`; queue `8443b6a407137becdffefcea69877572f8d06a1f`; source registry `3e16c3f040906adbd338e81fe7612c082ed4e839`; LATEST `39ea9476e8faef38c297c0f8768723ca6dcd50d7`; COVERAGE `50a5bc690e0740243a244dcaeb38db809f0e63b2`; backfill plan `bbd928ab978044b20cac4966595ad11dbb9651f7`.

## 1. New official releases

- New unrepresented primary-verified tax-law publications since the previous successful runner discovery (20:05:19 UTC): **0**.
- New queue IDs: **0**.
- New verified PDFs in this audit: **0**.
- Actual new LFS bytes uploaded: **0**.

Official-source review:

- **Income Tax e-Filing:** latest visible dated news card is 27-Oct-2026. Its linked [Notification No. 137/2026 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf) is a final Income-tax (Seventh Amendment) Rules, 2026 notification, not merely a proposal: the PDF text identifies Rule 281A and Form 173A and states commencement on Gazette publication. The manifest already contains Gazette issue 277288 at 2,070,763 bytes, SHA-256 `58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b`, with publication/effective date 19-Oct-2026. The Gazette text controls over the page's inconsistent “proposed” wording. No duplicate was queued.
- **CBIC:** Circulars 257–266 and Notifications 02–10/2026 remain queued for primary media. Exact-number searches on CBIC-GST/CBIC official domains did not surface an alternate official PDF for Circulars 265/266. The CBIC Tax Information Portal remains under strict-TLS cooldown.
- **GST Council:** the latest identified visible press release remains the 57th-meeting recommendations of 8-Oct-2026. Recommendations remain nonbinding until implemented by operative instruments.
- **eGazette:** Gazette 277540 (30-Oct-2026) remains an existing candidate with exact official PDF URL. Secondary reports identify Notification 139/2026, G.S.R. 961(E), Rule 189A and Form 112A, but those details are not promoted to verified legal facts until the official PDF is fetched and parsed. Gazette 277542 is also a queued identity-pending candidate.
- **GSTAT:** the official announcement dated 24-Sep-2026 says the E-Journal reports judgments through 31-Aug-2026. The official service navigation lists E-Journal and Judgements/Orders. The announcement has no attachment; the exact E-Journal route/API remains unresolved and direct web page retrieval timed out. This is a source-coverage improvement, not a new publication in this interval.
- **Supreme Court:** the 29-Oct Dhampur Sugar Mills order candidate is already queued; no new case-specific PDF was verified. A separately reported Gujarat State Cooperative case was not independently confirmed on the official index and was not added.
- **ITAT/CESTAT/GSTAT:** ITAT 30-Oct pronouncement/cause-list leads and two GSTAT case leads remain pending exact official orders. CESTAT final-order search remains CAPTCHA-gated.

## 2. Live manifest, queue and tree

Fresh live main/root and relevant research subtrees were fetched. The manifest and queue were parsed from their current Git blobs.

| Metric | Live value |
|---|---:|
| Manifest records | 2,703 |
| Downloaded records | 2,702 |
| Pending records | 1 |
| PDF records | 2,692 |
| Downloaded PDFs | 2,691 |
| Declared PDF-path bytes | 1,809,049,686 |
| Downloaded PDF-path bytes | 1,808,227,818 |
| Total declared bytes | 1,814,315,486 |
| Unique queue candidates | 306 |
| Recent-release/triage candidates | 68 |
| Historical-reference flags | 204 |
| Historical-priority candidates | 185 |
| Historical flag/priority union | 226 |

The one pending manifest PDF remains Gazette 277401 (Titanium Dioxide), with 821,868 declared bytes and unresolved first-page identity.

The last complete recursive tree audit was 19:40:03 UTC: 4,037 entries, 2,712 PDF paths, zero missing manifest paths, 20 sample/fixture extras and zero unmanifested non-sample PDFs. The subsequent #618 run added no PDF paths. This report does not represent a new full recursive enumeration.

## 3. Actions and actual LFS media

### Latest push-triggered ingestion — [Actions #618](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41344174450)

**Conclusion: success.** The run used the corrected Gazette identity verifier.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes uploaded | 0 |
| Download/retrieval failures | 0 |
| Permission skips | 239 |
| Per-item retry-cooldown skips | 11 |
| Priority LFS objects materialized and verified | 30 |
| Priority LFS bytes materialized | 34,807,855 |
| Priority LFS verification failures | 0 |

The 34,807,855 bytes are existing remote LFS payloads materialized and hash/identity-checked by the runner; they are **not** new uploads. The 30-object audit included Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026, plus Gazette 277288, 277478, 277530 and 277559.

Specific identity distinctions:
- Gazette 277530: first-page Gazette ID 277530 passed; full-document checks for Notification 89/2026-Customs (N.T.), S.O. 5914(E) and tariff-value content passed.
- Gazette 277478: first-page issue ID passed; full-document checks for Notification 138/2026, S.O. 5855(E) and IRRI passed. This maps the constituent instrument within the issue PDF; it is not a separate PDF record.
- Gazette 277559: issue-level first-page identity passed. Constituent Notifications 55/2026 and 56/2026 remain unmapped independently.
- Gazette 277288: issue-level Gazette ID/Rule 281A/Form 173A check passed; the official e-Filing PDF independently confirms Notification 137/2026, but the archived binary remains the Gazette issue PDF.

The 20:05:29 UTC manifest summary records 306 queued, 0 attempts, 0 new files, 0 bytes, 0 failures, 239 permission skips and 11 item cooldown skips. The portal discovery summary at 20:05:19 UTC checked 36 pages, queued 0 new candidates, had 0 index failures and skipped 2 pages under manual cooldowns.

### Earlier failures and corrections

- Scheduled [Actions #614](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41339269714) failed during priority-LFS verification because the earlier matcher required the phrase “tariff value” on Gazette 277530's first page. This conflated Gazette issue identity with constituent instrument identity. The corrected verifier checks the Gazette ID on page 1 and the constituent instrument in full-document text; #618 passed.
- Push [Actions #617](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41343999487) failed because an earlier cooldown parser called `datetime.fromisoformat("None")`. The current parser handles missing/empty/malformed values, and #618 passed the collector compile/canonicalization test step.
- Validation [Actions #107](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41344174549) ran 227 tests (27 skipped) and had one failure: the 277530 and 277478 labels lacked the exact “issue-level” wording expected by the regression test. This checkpoint corrects both labels; the push-triggered validation rerun is pending.

## 4. Source connectivity and cooldowns

The latest runner portal sweep checked 36 pages with zero index failures. It recorded two manual source-cooldown skips:

- `taxinformation.cbic.gov.in`: strict-TLS `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`; cooldown until **2-Nov-2026 01:17:20 UTC**.
- `www.incometaxindia.gov.in`: 11 HTTP 403 responses in the headless API sweep; cooldown until **2-Nov-2026 19:42:39 UTC**.

The eGazette candidate item cooldowns run until **2-Nov-2026 03:36:44–03:38:06 UTC**. Do not force retries.

Previously runner-confirmed public listing hosts include eGazette, Income Tax e-Filing, CBIC-GST, Courier CBIC, GST Council, DGTR/SETU, Supreme Court and ITAT. CESTAT remains CAPTCHA-gated. GSTAT's official index is search-visible but direct page retrieval timed out in web research; the new runner probe is pending.

No TLS verification was disabled, no CAPTCHA was bypassed and no third-party mirror was used.

## 5. Pipeline changes in this checkpoint

- Added `gstat.gov.in` and `www.gstat.gov.in` to the official discovery allowlist.
- Added official GSTAT `/announcements`, `/explore-service` and `/orders` pages to the live seed set, and added E-Journal link text recognition.
- Increased the bounded page budget from 36 to 40 so the new live seeds do not displace existing current-source or historical catalogue seeds.
- Added an explicit GSTAT `terms_review_pending` permission classification. Discovery is allowed; PDF reproduction/archive is not allowed until terms or written permission are verified.
- Added a regression test for the GSTAT discovery seeds and media hold.
- Corrected the Gazette 277530 and 277478 verifier labels to distinguish issue-level identity from full-document instrument mapping.

The manifest and queue are intentionally unchanged: no new primary-verified document was discovered and no new binary was verified.

## 6. Historical coverage

The last recorded integrity snapshot remains: 2,488 tracked LFS objects, 80 hash-checked files, full hash audit `false`, and 278 archived-but-unindexed records. The #618 priority audit adds 30 verified materialized objects but does not constitute a full LFS audit.

Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and full amendment history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026, including amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda.
4. Post-2017 CGST, IGST, UTGST and Compensation Acts, Rules and subordinate instruments.
5. DTAA/TIEA treaty texts and protocols.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Reconciliation of the 278 archived-but-unindexed records.
9. Full LFS payload hashing and duplicate-content canonicalization.

Coverage remains incomplete; no subject/year catalogue is declared complete.

## 7. Automation and schedule

- Separate NeuroTrom Tax-Law Hourly Updates automation: enabled, hourly, no end date.
- Repository workflow YAML: hourly cron `21 * * * *` UTC.
- Latest observed scheduled repository run: #614 (failure).
- Latest observed push-triggered ingestion run: #618 (success).
- The repository workflow's enabled/disabled state is not directly exposed by the available GitHub interface; the cron is present in the live workflow YAML.

