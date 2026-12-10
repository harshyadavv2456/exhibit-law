# 15-Nov-2026 11:07 UTC — live-first official release sweep and Actions retry

## Live repository baseline

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main at start: `328c79076207278b8273d8d8361feff9642e75ed` (commit timestamp 08:14:59Z).
- Recursive tree: 4,392 entries; not truncated.
- Current live blob SHAs: queue `198d6105ac954ff242a08a1ec42e6e856d7f9be8`; manifest `76c5bbc6cf15eaf9ac1487abe65ca6b553958ce2`; source registry `56720ac85833c02d03eb5f1d7b99636afc2da559`; coverage `0f0c5b4beb9031fb89adb861a421221efbcd0054`; backfill plan `464ea7e68345867f432ba44393730230e89dd6f8`; latest `ab8548c4e56c707f95baa0445c5a6406e35a6813`; ingestion workflow `0739c35bcdef02cc511fc8e47218dba91e8b0df8`; downloader `6619d7c10899a01bf2048de5d23a1e8ed56cf079`.
- The live queue and manifest JSON blobs are multi-megabyte; the connected file reader returned empty content for those files in this pass. Their blob SHAs are unchanged from the last fully parsed 08:08 UTC checkpoint, so the last verified counts remain: queue **938 records / 938 unique IDs / 0 duplicates**; manifest **2,714 records / 2,712 unique IDs / 2 duplicate IDs**, 2,713 downloaded-status records and one pending identity, **1,819,848,171 manifest-declared bytes**. These are unchanged checkpoint values, not a fresh parse of the large JSON bodies.
- Queue/manifest blob sizes: 3,588,063 / 5,288,202 Git bytes respectively. These are JSON blob sizes, not archived PDF payload bytes.

## New official release discovery (08:08:10–11:07:48 UTC)

- Newly verified binding tax instruments: **0**.
- New dated statutory-guidance versions: **0**.
- New substantive tax-judgment/order bodies: **0**.
- New queue IDs: **0**. No Gazette index title was promoted to a law or PDF without identity verification.
- Income Tax e-Filing Latest News still lists Notification 141/2026 (instrument dated 04-Nov; portal listed 06-Nov; stated effective date 01-Apr-2026) and Notification 139/2026 (dated 30-Oct; listed 03-Nov). Both were already represented in the existing archive/manifest; no 142/2026 or 143/2026 release was verified.
- CBIC-GST's visible What's New items remain HSNS Cess Notifications 01/02/03 of 2026 and Advisory 09/2026. The CBIC Tax Information search result still surfaces Notification 10/2026-Central Tax (Rate), dated 28-Oct-2026. No later binding CBIC instrument was verified.
- GST Council's latest substantive press material remains the 57th Meeting recommendations dated 08-Oct-2026. These remain recommendations/nonbinding until implemented through operative instruments.
- eGazette direct homepage access timed out in web research. Search-index results did not establish a new tax instrument for this window. No title-only classification or queue change was made.
- ITAT's latest visible 13-Nov uploads are pronouncement/cause/bench lists and administrative notices, not new substantive decision bodies. The 30-Sep-2026 Practice Note uploaded 07-Oct remains an existing historical candidate, not a new release.
- Supreme Court official search results did not identify a new tax judgment body in this window. The existing high-value historical candidate **2026 INSC 536**, *Commissioner of Customs, Kandla v. M/s Reliance Industries Ltd.*, Civil Appeal 569/2012, judgment dated 25-May-2026, has a discoverable official PDF endpoint:
  https://api.sci.gov.in/supremecourt/2011/36041/36041_2011_15_1501_71505_Judgement_25-May-2026.pdf
  The official search-index extraction identifies the first page as 2026 INSC 536 and the correct cause title. The URL was already recorded for this candidate in the 14-Nov historical-case report; no duplicate queue ID was added. A direct binary download attempt in this execution failed without exposing an HTTP status, so raw `%PDF-` signature, final redirect URL, actual byte count, SHA-256 and LFS payload remain unverified. This is not an archive claim.

Official listing/search surfaces checked: [Income Tax e-Filing Latest News](https://www.incometax.gov.in/iec/foportal/latest-news), [CBIC-GST](https://cbic-gst.gov.in/), [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/), [GST Council press-release archive](https://www.gstcouncil.gov.in/archive-press-release), [eGazette](https://egazette.gov.in/), [ITAT What's New](https://itat.gov.in/page/whatsnew), [ITAT Notice Board](https://itat.gov.in/judicial/notice_board), [Supreme Court of India](https://www.sci.gov.in/), and the [official Supreme Court PDF endpoint](https://api.sci.gov.in/supremecourt/2011/36041/36041_2011_15_1501_71505_Judgement_25-May-2026.pdf).

## Media and protected records

- New verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Latest complete crosswalk remains 2,457 LFS pointer texts (322,010 Git pointer-text bytes), 2,436 manifest-matched pointers declaring 1,556,439,188 payload bytes, 267 ordinary-Git PDFs (258,143,183 Git bytes), and 21 unmatched pointer paths. No full LFS payload rehash was performed; pointer-declared sizes are not a fresh payload verification.
- Notification 121/2026 remains manifest-status `downloaded`, 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; its current LFS pointer OID/size match.
- DGIT(Systems) Notification 3 of 2026 remains manifest-status `downloaded`, 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; its current LFS pointer OID/size match. Neither protected record was requeued.

## Actions execution

- The latest scheduled [Actions run #952](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43707359055) failed at 11:07:16Z before runner allocation: job `132791208224`, `runner_id=0`, zero visible steps; log retrieval returned 404 `BlobNotFound`.
- Separately retried the earlier scheduled [Actions run #948](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43669262359) using the normal GitHub Actions rerun-job API.
- Attempt 7 failed at 11:07:31Z before runner allocation: job `132791272749`, `runner_id=0`, zero visible steps. Log retrieval returned HTTP 404 `BlobNotFound`; this is a log-availability result, not a proven underlying cause.
- Collector attempts/failures for this retry: **0 / 0** because the collector never ran. Runner-side source probes: **0**. Do not attribute this Actions startup failure to eGazette, CBIC or any other source host.
- The workflow YAML still declares hourly cron `21 * * * *` UTC and strict-TLS discovery before ingestion. No schedule or workflow configuration was changed.

## Source access and limits

- Web-research surfaces responded with current or indexed content for Income Tax e-Filing, CBIC-GST, the GST Council archive, ITAT search results, Supreme Court search results and the official Supreme Court PDF endpoint.
- CBIC Tax Information search indexing surfaced the 28-Oct update, but a direct portal open timed out. Direct eGazette homepage and ITAT page opens also timed out in this research pass.
- These are web-research observations only. No GitHub Actions runner was allocated, so **no host can be reported as runner-tested in this pass**. TLS verification was not disabled and no third-party mirror was used for the archive.

## Highest-value remaining historical gaps

- Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history; original Income-tax Act, 2025 and its amendment history.
- Finance Acts/Bills/memoranda for 2009–2014, especially the complete original Gazette binary for Finance Act 2010; the Meghalaya republication remains on rights-clarification hold and the India Code extract is only sections 78–82.
- Income-tax Rules, 1962 amendment/corrigendum chain and 2026 Rules/forms; original GST Acts and post-2017 amendments; CBIC notifications/circulars/orders; DTAA/TIEA/MoU/protocol texts.
- Substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions, including raw-media validation of 2026 INSC 536; full LFS payload rehash and resolution of 21 unmatched pointer paths.
- No subject/year catalogue is complete. Coverage remains incomplete.

## Delta

No new queue or manifest record, PDF media, LFS object or repository binary was added by this run. Main at start was `328c79076207278b8273d8d8361feff9642e75ed`; the Actions retry did not produce an archive commit.
