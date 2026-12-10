# NeuroTrom Tax-Law Collector — live-first release and archive audit

**Checked:** 11 November 2026, 12:05 UTC (17:35 IST)  
**Live main at start:** `c4467a79d61071ff8838b427fd7338c557d61d34`  
**Tree:** `c4467a79d61071ff8838b427fd7338c557d61d34` (4,320 entries; not truncated)

## 1. New official releases — primary workstream

Discovery window: 11:48:47–12:05:06 UTC.

**Verified new in-scope releases: 0. New queue IDs: 0. New substantive tax decision bodies: 0. New verifiable guidance versions: 0.** No newly published binding instrument or new substantive judgment body was verified in this window.

- [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated statutory item remains Notification 141/2026 (portal date 06-Nov; instrument dated 04-Nov; effective 01-Apr-2026), preceded by Notification 139/2026 (03-Nov). Both are already represented.
- [CBIC-GST](https://cbic-gst.gov.in/): no new 11-Nov instrument was verified; visible HSNS/CBIC items are already represented.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): search surface still exposes the 28-Oct-2026 Notification 10/2026-Central Tax (Rate) batch; direct page open timed out.
- [GST Council press releases](https://www.gstcouncil.gov.in/press-release): the latest substantive item remains the 57th Meeting recommendations dated 08-Oct-2026. These recommendations are nonbinding until implemented through operative instruments.
- [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/) and [latest information](https://www.sci.gov.in/): latest visible orders are dated 05-Nov and uploaded 10-Nov; latest visible judgments are dated 06-Nov. No new tax-relevant substantive body was identified in the displayed latest lists.
- [ITAT notice board](https://itat.gov.in/judicial/notice_board): 10-Nov uploads visible in search are pronouncement/cause-list and administrative material, not individual signed substantive orders; direct page open timed out.
- [India Code](https://www.indiacode.gov.in/): existing official metadata confirms Income-tax Act 1961, Act 43 of 1961, enacted 13-Sep-1961 and enforced 01-Apr-1962. The direct PDF previously timed out; the original as-enacted Gazette binary remains unresolved.
- [MEA treaty database](https://www.mea.gov.in/treaty-hi.htm): current URL redirects to the MEA error page; no new treaty/protocol was verified.
- High Court official searches produced no new 11-Nov substantive tax judgment/order body in this pass. This is not a runner-side reachability test.

**Guidance false-positive check:** the Income Tax Department legal-heir help page has a search snippet suggesting an 11-Nov review date, but its live HTML stamp is dynamic. The linked user manual resolves to HTML, while the apparent PDF icons are SVG assets. No independently versioned PDF or new guidance version was verified, so nothing was queued.

## 2. Live queue and manifest

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 893 / 893 / 0 |
| Direct PDF URLs | 343 |
| Candidate URL records (candidate-only) | 58 (53) |
| Queue records with no direct or candidate PDF URL | 497 |
| Manifest records | 2,708 |
| Downloaded-status / pending identity | 2,707 / 1 |
| Manifest PDF paths | 2,697 |
| Total manifest-declared bytes | 1,816,515,074 |
| PDF-path declared bytes | 1,811,249,274 |
| Structured media-verification records | 33 |
| Structured media-verification recorded actual bytes | 36,369,157 |

These byte totals are manifest declarations, not a fresh full-payload rehash. The manifest's last collector summary is timestamped **08:33:34 UTC** and is stale for this run; it records 0 attempts, 0 failures, 0 new files and 0 bytes, plus 769 permission skips and 15 item-level cooldown skips. It must not be represented as a current Actions result.

## 3. PDF media and LFS crosswalk

- Tree PDF paths: **2,718**.
- LFS pointer-text files: **2,451**, occupying **321,223** Git-tree bytes.
- Manifest-tracked LFS pointers: **2,430**, declaring **1,553,106,091** payload bytes.
- Ordinary-Git PDFs: **267**, occupying **258,143,183** bytes.
- Unmanifested LFS pointer paths: **21**.
- Manifest PDF paths missing from the live tree: **0**.
- Full LFS payload rehash: **not performed**.
- New verified PDFs this run: **0**.
- Actual LFS payload bytes added this run: **0**.

### Protected priority notifications

Notification 121/2026 remains downloaded at 421,278 bytes with SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its live LFS pointer OID and size match. DGIT(Systems) Notification 3 of 2026 remains downloaded at 929,515 bytes with SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its live LFS pointer OID and size match. Neither was requeued. The payloads were not freshly rematerialized in this pass.

### 2025 Gazette provenance hold

The live manifest still marks these three records `downloaded`, but their previous source retrieval used TLS verification disabled. They are **not archive-grade** until strict-TLS source provenance or an exact alternate official binary is verified:

1. Finance Act, 2025 (Act 7 of 2025).
2. Notification 16/2025–Central Tax, S.O. 4206(E).
3. Original Income-tax Act, 2025 (Act 30 of 2025).

Finance Act 2025 has a structured PDF/first-page verification record, but its source transport was not strict-TLS verified. The other two lack structured media verification. The Income Tax Department's current consolidated Act 2025 file is amended by Finance Act 2026 and is not a substitute for the original as-enacted version. No exact alternate official PDF was resolved in this pass.

## 4. Actions and collector execution

[Actions run #923](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43013133226) attempt 1 and attempt 2 both failed before visible steps. Attempt 2 job `130501531101` had zero steps; log retrieval returned **404 BlobNotFound**. No runner was allocated, no collector code ran and no runner-side source tests occurred. The exact pre-step platform cause is not exposed.

- Collector attempts: **0**.
- Collector retrieval/validation failures: **0** (no collector execution).
- New PDFs verified: **0**.
- Actual LFS bytes uploaded: **0**.

The authoritative workflow YAML still declares the hourly discovery-first cron `21 * * * *` UTC, with discovery steps preceding ingestion. The separate hourly automation was directly checked and remains enabled, exact-hourly, with no end date. It was not paused or cancelled.

## 5. Host blockers and cooldowns

- `egazette.gov.in`: prior runner DNS/connection and `SSL: CERTIFICATE_VERIFY_FAILED` failures; not retested from a runner this pass. TLS remains mandatory.
- `taxinformation.cbic.gov.in`: direct web open timed out; prior runner issuer-chain TLS/502 issue remains, not runner-tested this pass.
- `www.incometaxindia.gov.in`: active 403 cooldown through **2026-11-11 18:43:38 UTC** after 11 prior HTTP 403 failures; no retry.
- `gstat.gov.in`: four TLS handshake failures in earlier discovery metadata; not a current runner test.
- `cestat.gov.in`: final-order search CAPTCHA-gated; no bypass.
- `mea.gov.in`: current treaty URL redirects to an error page; prior 403 remains part of the access history.
- `itat.gov.in`: search listing visible, direct notice-board page timed out.
- `indiacode.gov.in`: official metadata/search evidence visible, direct PDF timeout and reproduction terms remain unresolved.

Web/search accessibility is not evidence that the same host works from GitHub Actions.

## 6. Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original as-enacted Income-tax Act, 2025, strict-TLS provenance and commencement/version history.
3. Complete enacted Finance Acts and separate Bills/memoranda year by year, especially 2009–2014 and Finance Act 2010.
4. Complete Income-tax Rules 1962 and 2026, amending notifications and corrigenda.
5. CGST, IGST, UTGST and Compensation Acts, plus post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and commencement/effective dates.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decision bodies.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointers and complete the full payload integrity audit.

No historical candidate or exact alternate official PDF URL was added this pass. No subject/year catalogue family is complete; **coverage remains incomplete**.

## 7. Live blob SHAs at start

- Queue: `cb00f32d64c42027ee2d121ae9bc30b48baed5fe`
- Manifest: `adf350176bdc2ac02d48887046e56580573b84aa`
- Source registry: `bc6a4823b568cdcaf2171d5cd367afeaa22dfade`
- Coverage: `512007893ef5d321fecd1bc8250d334f1cb37551`
- Backfill plan: `7ac8ebdb8534aa7ba0f0770988d7027bbf4b84fc`
- Latest: `ef37c82df1492cb8bec5fa982310fd5c079ea5a5`
- Workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
