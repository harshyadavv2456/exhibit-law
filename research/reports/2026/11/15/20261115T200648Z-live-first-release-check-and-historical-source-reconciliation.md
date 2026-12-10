# Live-first official release check and historical source reconciliation

**Checked:** 2026-11-15 20:06:48 UTC / 2026-11-16 01:36:48 IST  
**Repository state at start:** `main` = `2fe9c7d8b8520ad1771a68b999c77682a740174c`; tree = `655f3140454892c2e989b7b2bebad19a97600b17`.  
**Scope:** official-source discovery first; historical source resolution second. This was a partial source check because several official hosts were unavailable. The release checkpoint was not advanced for inaccessible sources.

## Executive result

No new in-scope official tax-law publication or signed substantive tax-decision body was verified in this pass. No new queue ID was added, no historical candidate was added, and no PDF binary was verified or uploaded. Existing official Gazette issue candidates remain pending rather than being classified from index titles. No third-party mirror was used as an archive source.

## Official-source checks

| Official source | Observation | Result |
|---|---|---|
| Income Tax Department e-Filing — [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) | Page responded. Latest dated statutory entry remains Notification 141/2026 (instrument dated 4-Nov-2026; effective 1-Apr-2026; listed 6-Nov). Next is Notification 139/2026 (dated 30-Oct; listed 3-Nov). The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law. | No new release |
| GST Council — [Press releases](https://www.gstcouncil.gov.in/press-release) | Page responded. Latest listed release remains the 57th Meeting recommendations dated 8-Oct-2026. These recommendations are nonbinding until implemented through operative instruments. | No new release |
| Supreme Court — [Latest Orders](https://www.sci.gov.in/latest-orders/) | Page responded but currently displayed “No records found”. No new signed tax/customs/GST order body was verified. | No new tax decision |
| ITAT — [Judicial notice board](https://itat.gov.in/judicial/notice_board) | Search surfaces show 13-Nov pronouncement/cause-list material, but the direct page timed out and no signed individual decision body was verified. Lists are not judgments. | Listing only; direct timeout |
| GSTAT — [Announcements](https://www.gstat.gov.in/announcements) | Direct page timed out/returned a gateway error. No new decision body was verified. | Unavailable |
| CESTAT — [Final-order status](https://cestat.gov.in/final-order-status) | Search requires CAPTCHA. No CAPTCHA bypass was attempted. | Access gated |
| eGazette — [Official homepage](https://egazette.gov.in/) | Existing 13-Nov extraordinary candidates (Gazette IDs 277892, 277893 and 277899) and 14-Nov weekly issue candidates (277905–277907) remain index-level only. Direct official PDF opens failed; a strict-TLS download attempt failed. The existing eGazette cooldown was respected; no runner-side probe was possible because the latest Actions jobs did not reach steps. | PDF identity/media unresolved |
| CBIC-GST / Tax Information | The CBIC-GST homepage could not be opened by the web reader. No exact alternate official CBIC-hosted PDF for the pending 13-Nov Gazette candidates was resolved. The last reliable Tax Information Portal catalogue observation remains the 28-Oct batch; no later official result was established. | No new verified CBIC item |
| MEA — [Indian Treaties Database](https://www.mea.gov.in/treaty.htm) | Official search surface describes the treaty database; its page metadata says last updated 10-Mar-2025. No new DTAA/TIEA/protocol was found. | No new treaty |
| India Code / upload host | Official text retrieval responded for the Income-tax Act, 1961 consolidation and a Finance Act, 2010 extract. The Act copy is consolidated/amended (footnotes through at least Act 7 of 2019; exact cutoff unknown), not the original as-enacted text. The Finance Act 2010 file exposed only an extract (sections 78–82), not the full enacted Act. | Historical leads only; no new archive candidate |

**Source-method distinction:** these are web-reader/source-catalogue observations, not GitHub Actions runner connectivity tests. No host is described as runner-accessible in this report. Strict TLS was not disabled.

## Live repository snapshot

| Metric | Live value |
|---|---:|
| Main SHA at start | `2fe9c7d8b8520ad1771a68b999c77682a740174c` |
| Tree SHA | `655f3140454892c2e989b7b2bebad19a97600b17` |
| Tree entries | 4,397 |
| Queue records / unique IDs | 941 / 941 |
| Queue direct PDF URLs | 365 |
| Queue candidate PDF URLs | 79 |
| Candidate-only PDF URL records | 74 |
| Queue records without direct or candidate PDF URL | 502 |
| Manifest records / unique IDs | 2,714 / 2,712 |
| Manifest status records | 2,713 downloaded; 1 pending identity verification |
| Manifest-declared total bytes | 1,819,848,171 |
| Downloaded-status declared bytes | 1,819,026,303 |

The latest manifest collector summary is dated 2026-11-15 19:19:02 UTC: 0 attempted entries, 0 new files, 0 downloaded/archived bytes, 0 failures, 823 permission skips, and 10 per-item retry-cooldown skips. The active host cooldown recorded there is `www.incometaxindia.gov.in` through 2026-11-16 14:41:03 UTC after 11 HTTP 403 responses. It was not retried.

## PDF/LFS integrity and protected notifications

The current PDF tree contains 2,724 PDF paths: 2,457 LFS pointer text files (322,010 pointer-text bytes) and 267 ordinary Git PDF blobs (258,143,183 bytes). A direct comparison with the previous full tree audit found no PDF path added, removed or changed. The last full pointer crosswalk remains 2,436 pointer-to-manifest matches and 21 unmatched pointers; matched pointers represent 1,556,439,188 manifest-declared payload bytes. A full archive-wide LFS payload rehash has not been performed. Pointer sizes and manifest declarations are not new PDF payload bytes.

The two protected notifications remain intact and were not requeued:

- **CBDT Notification 121/2026:** manifest status downloaded; actual binary verification record states `%PDF-`, parsed first-page identity, 421,278 bytes and SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live 131-byte LFS pointer contains the same OID and size.
- **DGIT(Systems) Notification 3 of 2026:** manifest status downloaded; actual binary verification record states `%PDF-`, parsed first-page identity, 929,515 bytes and SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live 131-byte LFS pointer contains the same OID and size.

These are existing verified media, not new uploads. This pass added **0 verified PDFs and 0 LFS payload bytes**.

## GitHub Actions and scheduling

- [Scheduled run #955, attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43743106772) failed.
- [Manual run #956](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43747578068) failed.
- Both jobs are `download-and-commit`; the job summaries expose no steps, and log retrieval returns `404 BlobNotFound`. No collector or runner-side source checks can be attributed to either run.
- Both runs used head SHA `567206ef14d20433ae78c675baec9c97fa0a7ace`. Current main is three commits ahead, so these stale attempts were not rerun.
- The authoritative workflow file remains `.github/workflows/ingest-official-pdfs.yml` (blob `0739c35bcdef02cc511fc8e47218dba91e8b0df8`), with `workflow_dispatch` and hourly cron `21 * * * *`. Its current order is live eGazette discovery, official portal discovery, Supreme Court tax-order discovery, historical catalogue expansion, metadata reconciliation, priority LFS verification, then ingestion. A future scheduled attempt is expected at 21:21 UTC; this is not a claim that it has run.
- The separate NeuroTrom hourly automation was confirmed enabled with no end date. It was not paused, disabled or rescheduled.

## Highest-value historical gaps still open

1. Original/as-enacted Income-tax Act, 1961 and its amendment/commencement chain. The India Code PDF remains a later consolidated text, not the original.
2. Full enacted Finance Act, 2010 and year-by-year enacted Finance Acts/Bills/memoranda, particularly the 2009–2014 gaps. The official India Code Finance Act 2010 result inspected here was only an extract; Bill components already in the queue remain clearly labelled as Bill-stage documents.
3. Income-tax Rules, 1962 original text, amending notifications and corrigenda. The existing official Department-hosted candidate remains terms-pending and its host is under cooldown.
4. Income-tax Act, 2025 original text and complete amendment/commencement history; distinguish this from the current consolidated text.
5. CGST/IGST/UTGST and Compensation Acts, Rules, CBIC notifications/circulars/orders and annual forms/schema/validation materials.
6. DTAA/TIEA/MoU/protocol catalogue and substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions. Court/tribunal search, publication or reproduction restrictions remain specific blockers.

No coverage-complete claim is made. The subject/year catalogue reconciliation remains open.

## Delta for this pass

- New primary-verified official releases: **0**
- New substantive tax judgments verified: **0**
- New queue IDs / historical candidates: **0 / 0**
- New verified PDFs: **0**
- Actual LFS payload bytes added: **0**
- Collector attempts/failures in the latest manifest summary: **0 / 0** (separate from the two failed Actions workflow runs)
- Repository PDF/LFS paths changed since the previous full tree audit: **0**

The official-release checkpoint was deliberately **not advanced** because eGazette, CBIC and several court/tribunal sources could not be fully checked. The next scheduled discovery must continue from the previous successful source checkpoint, respect active cooldowns, and keep new-release discovery ahead of historical backfill.
