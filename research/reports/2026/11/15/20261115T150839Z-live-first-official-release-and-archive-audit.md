# Live-first official release and archive audit

**Checked:** 2026-11-15 15:08:39 UTC (20:38:39 IST)  
**Repository main at start:** `4591fa6808636bf6b55e010767b9cd63c7cde5ba`  
**Queue blob at start:** `f464df38f45529c5ec4a314c614bdffe79c1e26c`  
**Manifest blob at start:** `cc4e79531f01b66e12a879c5ddc76b4f1adcee00`  
**Discovery window:** 2026-11-14 22:10:50 UTC to 2026-11-15 15:08:39 UTC (last recorded official-release checkpoint to this check).

## Delta

- New binding Indian tax instruments verified: **0**.
- New dated statutory guidance versions verified: **0**.
- New substantive tax judgment/order bodies verified: **0**.
- New queue IDs added: **0**.
- New historical candidates added: **0**; one existing historical source lead was corrected after inspecting its official PDF viewer.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes added in this check: **0**.
- Collector attempts executed in this check: **0**; the latest Actions jobs did not reach a visible step or runner.

## Official publication discovery

| Official source | Current observation | Treatment |
|---|---|---|
| [Income Tax Department — Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Latest dated statutory items remain Notification 141/2026 (instrument dated 04-Nov; listed 06-Nov; stated effective date 01-Apr-2026) and Notification 139/2026 (dated 30-Oct; listed 03-Nov). The 27-Oct Seventh Amendment Rules item is expressly a proposal. | Existing instruments remain represented; proposal remains a Bill/proposal-class lead, not enacted Rules. No new item. |
| [CBIC-GST](https://cbic-gst.gov.in/) | Homepage responded. What's New still lists HSNS Notifications 03/2026, 02/2026, 01/2026, Advisory 09/2026 and HSNS Act No. 35 of 2025. | Existing material; no new item. |
| [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) | Direct open timed out. Search index still surfaced the 28-Oct-2026 rate-notification batch, including 10/2026-Central Tax (Rate). | Search surface only; no fresh binary or runner access established. |
| [GST Council press releases](https://www.gstcouncil.gov.in/press-release) | Latest listed substantive release remains the 57th Meeting recommendations dated 08-Oct-2026. | Recommendations are nonbinding until implemented by operative instruments; no new release. |
| [eGazette](https://egazette.gov.in/) | Search-indexed official session listing shows weekly issues 277905, 277906 and 277907 dated 14-Nov-2026; these are already in the queue as unclassified issue-level scope-review candidates. The visible 14-Nov extraordinary rows 277922–277924 concern road/rail matters, not tax. Direct homepage and tested issue-PDF URLs timed out or were inaccessible. | Do not infer tax contents from issue IDs. Keep weekly issues unclassified and pending; no new tax instrument verified. |
| [Supreme Court — Latest Orders](https://www.sci.gov.in/latest-orders/) | Latest visible order is Rita Tikku v State of Haryana, dated 05-Nov and uploaded 12-Nov; no tax nexus established. Search also surfaced State of Himachal Pradesh v Union of India, 2026 INSC 1200 (06-Nov), concerning hydel-power allocation/arrears under the Punjab Reorganisation Act, not a tax dispute. | Excluded as non-tax. No new substantive tax judgment body. |
| [ITAT Notice Board](https://itat.gov.in/judicial/notice_board) | Search listing shows 13-Nov pronouncement lists, cause lists and administrative notices. Direct page open timed out. | Listing/cause/pronouncement lists are not signed individual order bodies; no new judgment archived. |
| [CESTAT Final Order Search](https://cestat.gov.in/final-order-status) | Official search form responds but requires CAPTCHA. | No CAPTCHA bypass; no order body verified. |
| GSTAT | No new signed GSTAT decision body surfaced in this check. | No direct runner observation; keep source status unresolved. |

## Historical source correction

The queued Income Tax Department URL [Income-tax Rules, 1962 PDF lead](https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf) opens in the web PDF viewer as a **3-page** document. Its first page is headed “INCOME-TAX RULES, 1962” but identifies **FORM NO. 3CL [See rule 6]**, a report under section 35(2AB). This is a Form 3CL extract, **not** the consolidated Income-tax Rules, 1962. The file's amendment cut-off and publication date remain unknown. It is not the original as-enacted Rules text and must not be counted as coverage of the Rules corpus.

No raw PDF binary was fetched in this check: no new `%PDF-` signature, binary first-page parse, final-URL validation, byte count, SHA-256 or LFS object verification was performed for this lead. Reproduction terms remain pending. Reclassify this lead as a Form 3CL extract and continue searching for the complete Rules text plus amendment/corrigendum history.

## Live repository state

### Queue

- Live queue records: **941**.
- Unique document IDs: **941**; duplicate IDs: **0**.
- Last stored queue audit reported 365 direct PDF URLs, 79 candidate PDF URLs (74 candidate-only), and 502 with no PDF URL.
- The stored audit's `main_sha_at_check` (`f23abcbd6948e50ed3a4b4c5b116fcf09b666a70`) and `queue_blob_sha_at_check` (`82b78991a7142ebe4fb17f5c8df01dbd33e379c5`) do not match the live main/queue SHAs above. The live record and unique-ID counts were independently recounted; the stored SHA checkpoint needs refresh.

### Manifest

- Manifest records: **2,714**.
- Unique document IDs: **2,712**.
- Statuses: **2,713 downloaded**, **1 pending identity**.
- Declared bytes across manifest records: **1,819,848,171**.
- The two duplicate IDs are legacy Colab-v2.2 paths with identical SHA-256 and byte counts in each pair; they are duplicate paths, not two distinct legal instruments.
- Last collector summary (14:41:33 UTC): 941 queued, 0 attempted, 0 new files, 0 bytes downloaded, 0 bytes archived, 0 failures, 10 source-cooldown skips and 823 permission skips. This is a prior summary, not a successful run in this check.

### LFS and PDF storage crosswalk

- Current Git tree contains **2,724** PDF paths: **2,457 LFS pointer files** and **267 ordinary Git PDF blobs**.
- LFS pointer text files occupy **322,010 bytes** in the Git tree; this is pointer metadata, not LFS payload size.
- **2,436** pointer paths match manifest paths; **21** pointer paths remain unmatched.
- Ordinary Git PDF blobs total **258,143,183 bytes**.
- Only **33** manifest records currently carry detailed verified LFS media metadata, summing **36,369,157 payload bytes**. This is a verified subset, not a full archive-wide LFS payload rehash.
- Do not equate the manifest's 1.82 GB declared-byte total, pointer-file bytes, or pointer OIDs with a full verified LFS payload total.

### Special-priority documents

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain **downloaded** in the live manifest and their LFS pointer contents match the recorded SHA-256 and sizes:

- Notification 121/2026: 421,278 bytes; SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; manifest media record reports `%PDF-` and first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; manifest media record reports `%PDF-` and first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”.

Neither item was requeued.

## Actions and runner blocker

The authoritative workflow remains configured with `cron: '21 * * * *'`, plus `workflow_dispatch`. Its YAML orders live eGazette discovery, official portal discovery and Supreme Court discovery before historical queue expansion, metadata reconciliation and PDF ingestion.

- Latest scheduled run found: [Actions #952](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43707359055), created 2026-11-15 11:07:13 UTC — failed. Job had no visible steps; log retrieval returned **404 BlobNotFound**.
- Subsequent push run [#953](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43713881779) failed with no visible steps; log retrieval returned **404 BlobNotFound**.
- Push run [#954, attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43713884134) also failed with no visible steps; log retrieval returned **404 BlobNotFound**.

No runner-side host reachability result can be claimed from these jobs. In particular, this check did not establish that eGazette, CBIC Tax Information or GSTAT work from GitHub Actions. Keep TLS verification enabled; do not bypass CAPTCHA or certificate checks.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 original text, strict-TLS provenance and commencement/version reconciliation.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2014 and complete Finance Act 2010 materials; current Finance Bill 2010 component leads remain rights-pending.
4. Income-tax Rules, 1962 and 2026, amending notifications/corrigenda, annual forms, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts and post-2017 amendments; CBIC Rules, circulars and orders.
6. DTAA/TIEA/MoU/protocol texts with signature, notification, commencement and effective dates.
7. Substantive signed SC/HC/ITAT/CESTAT/GSTAT decision bodies, not only catalogue rows, cause lists or pronouncement lists.
8. Resolve the 21 unmatched LFS pointer paths and complete an archive-wide payload rehash.

**Conclusion:** no new tax-law PDF was verified and no LFS payload bytes were added. Live discovery remains the first priority; historical coverage is incomplete and the next useful action is to restore a runner-backed Actions execution, then resolve exact official sources and rights for the highest-value historical gaps.
