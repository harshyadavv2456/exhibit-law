# Live-first official-source and archive audit — 7 November 2026, 12:41 IST

## Run boundary and live state

- Check time: 2026-11-07 07:11:35 UTC / 12:41:35 IST.
- Main SHA at read start: `988ccb2dd424fb935083787352b1ca6713186450`.
- Main tree SHA: `2c58d2df60353e9b7d86afe22582a203fe32ca84`.
- Recursive tree: 4,192 entries; not truncated.
- Queue blob: `fbc4981bb58e49ba5374ac7f4258cb88bf61ff76`.
- Manifest blob: `7c606450be58fdf6ad63b2ef438074b501fce899`.
- Source registry blob before this update: `0cf45cf30cd372d59105d72da4cb8d87c20f059b`.
- LATEST blob before this update: `af3f09d84cf7d99bb5cc1d4b242dc92612225365`.
- Workflow blob: `61c0968cde5001f7bba0e2ddeae02926a46642f3`.

The live queue and manifest were fetched from main and parsed. Queue and manifest were not modified in this run.

## New-release discovery

Discovery window for this check: 2026-11-07 06:54:25–07:11:35 UTC.

**New unrepresented statutory tax instruments: 0. New substantive tax judgment bodies: 0. New queue IDs added in this check: 0. Direct official PDF URLs resolved: 0. New verified PDFs: 0. New LFS payload bytes: 0.**

### Income Tax Department

The official e-Filing homepage and Latest Updates listing were checked:

- Notification 141/2026: instrument dated 4 November, portal publication 6 November, effective 1 April 2026. It remains queued; its next eligible retry is 2026-11-07 08:46:29 UTC. Do not retry before cooldown expiry.
- Notification 139/2026: dated 30 October, published 3 November; already archived and independently verified.
- The FADS 2026 rollout and integrated-payment-module announcements are HTML portal announcements, not newly verified PDF instruments.
- The help page “How to respond the outstanding demand” shows a 7 November last-reviewed date. That is a page-review timestamp, not proof of a new legal instrument or PDF publication.

Official sources:
- https://www.incometax.gov.in/iec/foportal/
- https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC and GST Council

- CBIC-GST homepage continues to list HSNS Notifications 01–03/2026, Advisory 09/2026 and HSNS Act 35/2025; these are already represented.
- CBIC Tax Information Portal search result shows Notification 10/2026-Central Tax (Rate), dated 28 October, already represented. A separate direct portal retrieval returned HTTP 502; runner reachability was not confirmed in this check.
- GST Council's latest visible substantive press release remains the 57th-meeting recommendations dated 8 October. Recommendations are nonbinding until implemented through the competent legal instrument.

Official sources:
- https://cbic-gst.gov.in/
- https://taxinformation.cbic.gov.in/
- https://www.gstcouncil.gov.in/press-release

### eGazette

Three 7 November weekly issue-level records are already present in the queue:

- CG-DL-W-07112026-277773
- CG-DL-W-07112026-277774
- CG-DL-W-07112026-277776

They remain scope-review candidates. Their direct PDF URLs, constituent instruments and tax identity are unresolved. Displayed catalogue sizes are not downloaded binary sizes. No issue was promoted to a tax instrument or archived PDF.

The last runner discovery reported a strict-TLS eGazette listing success. Separate web retrieval of the homepage returned HTTP 502. These are distinct environments; TLS verification was not weakened.

### Supreme Court — three recent tax/customs order candidates already queued

The official Latest Orders page currently displays 7 November uploads. Three relevant records are already in the live queue, added by the preceding 7 November 06:39 UTC discovery checkpoint:

| Queue ID | Official listing identity | Order date | Upload time IST |
|---|---|---|---|
| `sc-order-diary-9652-2024-2026-11-06` | Commissioner of Customs, Cochin v Kishin S Loungani; Diary 9652/2024 | 6 Nov 2026 | 7 Nov, 11:59:39 |
| `sc-order-diary-16151-2023-2026-11-05` | Principal Commissioner of Income Tax 2 v M/S G. J Trading P. Ltd.; Diary 16151/2023 | 5 Nov 2026 | 7 Nov, 11:32:25 |
| `sc-order-diary-20996-2020-2026-11-05` | Maharaja Ranjit Singh War Museum Society v Commissioner of Income Tax; Diary 20996/2020 | 5 Nov 2026 | 7 Nov, 10:58:37 |

For all three, `pdf_url` remains blank, the official viewer resolves to an HTML loading shell, and the order body/direct PDF binary is unresolved. They are listing-metadata candidates, not verified substantive judgments. No holding is inferred from a title.

Other newly visible titles involving the Revenue and Forest Department and South Eastern Coalfields were not classified as tax matters from their titles alone.

Official source: https://www.sci.gov.in/latest-orders/

### ITAT and GSTAT

- ITAT's notice-board index shows 6 November pronouncement lists, including Mumbai, Ahmedabad, Jodhpur and Delhi. These are indexes, not individual substantive orders. Direct notice-board retrieval timed out.
- GSTAT's last runner sweep recorded four strict-TLS certificate/handshake failures. No attachment or order PDF was verified.

Official sources:
- https://itat.gov.in/judicial/notice_board
- https://gstat.gov.in/orders

## Latest completed collector run — Actions #823

[GitHub Actions #823](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42347677860)

- Event: manual `workflow_dispatch`.
- Created: 2026-11-07 06:35:16 UTC.
- Completed: 2026-11-07 06:45:47 UTC.
- Conclusion: success.

| Metric | Result |
|---|---:|
| Runner pages checked | 50 |
| Pages responding | 36 |
| Index failures | 14 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 382 |
| Per-item cooldown skips | 9 |
| Existing priority LFS objects verified | 33 |
| Existing payload bytes reverified | 36,369,157 |
| Priority LFS failures | 0 |
| Constituent-instrument mappings pending | 2 |
| Explicit rechecks pending | 1 |

The 36,369,157 bytes are existing LFS payloads reverified, not new uploads. The priority audit verified 33 objects at first-page issue/document identity, with zero media/first-page failures. Two constituent-instrument mappings remain pending; one explicit recheck remains pending and is not counted as verified.

The latest post-run line reported:
`pending=491; attempted=0; verified_new_files=0; failures=0; permission_skips=382; item_retry_cooldown_skips=9; priority_lfs=success`.

### Protected notifications and LFS pointers

The current live manifest and actual Git LFS pointer blobs were checked:

- **CBDT Notification 121/2026:** OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size 421,278 bytes; manifest media status `verified`.
- **DGIT(Systems) Notification 3 of 2026:** OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size 929,515 bytes; manifest media status `verified`.

Both pointers were read from the current main tree and match their manifest OIDs and sizes. Neither record was requeued. This DGIT(Systems) Notification 3 is distinct from CBIC Notification 03/2026-HSNS Cess, which was separately included in the 33-object priority audit.

Notification 139/2026 remains archived at 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.

The most recent new media addition across the preceding runs remains the historical ITR-7 FAQ from Actions #818: 214,885 bytes, SHA-256 `24bac6c5a6eb8199ae0bb6373725ed8381a78522aaa8a8f83f8dcbb06c95bb1a`. It is historical guidance, not a new publication in this run.

## Live queue and manifest

| Metric | Live value |
|---|---:|
| Queue records | 491 |
| Unique queue IDs | 491 |
| Duplicate IDs | 0 |
| Queue UTF-8 bytes | 1,883,280 |
| Direct PDF URLs | 313 |
| Candidate-only PDF URLs | 10 |
| Neither direct nor candidate PDF URL | 164 |
| Manifest records | 2,707 |
| Downloaded-status records | 2,706 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,816,191,399 |

Queue blob SHA: `fbc4981bb58e49ba5374ac7f4258cb88bf61ff76`, updated 06:54:25 UTC.

Manifest blob SHA: `7c606450be58fdf6ad63b2ef438074b501fce899`, updated 06:54:40 UTC.

The sole pending manifest record is Titanium Dioxide Gazette 277401, declaring 821,868 bytes, with first-page identity unresolved. It is not counted as verified media.

The persisted manifest summary reports 491 queued entries, zero attempts, zero new files, zero bytes, zero failures, 382 permission skips and nine item cooldown skips. It lists `www.incometaxindia.gov.in` as an active manual-cooldown host.

**Telemetry discrepancy:** the portal discovery summary reports one manual source-cooldown skip, while the manifest summary/final post-run line report zero manual skips but still list the host. The mismatch is preserved, not normalized.

## Runner source health and blockers

The latest completed runner sweep is the 7 November 06:54:25 UTC check:

- Responding: `www.incometax.gov.in`, `cbic-gst.gov.in`, `courier.cbic.gov.in`, DGTR general/case pages, SETU, `www.sci.gov.in`, and the eGazette strict-TLS listing.
- GSTAT: four strict-TLS certificate-chain/handshake failures.
- DGTR: ten individual catalogue-node timeouts; general pages responded.
- Legacy Income Tax host `www.incometaxindia.gov.in`: manual cooldown until 8 November 02:36:15 UTC after eleven prior HTTP 403 responses.
- India Code: homepage responded but produced zero parseable links.
- ITAT: index visible in search; direct page retrieval timed out in web research.
- CBIC Tax Information Portal: separate web retrieval returned HTTP 502; runner reachability not confirmed.
- CESTAT: last recorded CAPTCHA gate; no bypass attempted.

Nine per-item cooldown skips involved `egazette.gov.in` and `www.incometax.gov.in`. Cooldowns were respected. TLS verification remained enabled; no CAPTCHA, permission or access-control bypass was attempted.

## Historical coverage

No new historical candidate or PDF was added in this check. Highest-value unresolved work remains:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026, including amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, especially 2009–2013; Finance (No. 2) Act, 2009 remains metadata-only pending the original enacted Act/Gazette binary and commencement verification.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC GST/customs/central-excise notifications, circulars and orders.
6. DTAA/TIEA/MoU texts, protocols and effective-date history.
7. Annual forms, FAQs, instructions, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
9. Legacy archive audit: 267 PDFs lack modern per-item media-verification records; 187 hashes match current official archive content, while 80 distinct hashes still require source, rights, identity and LFS review.

Historical subject/year catalogues remain incomplete.

## Scheduling

- Separate NeuroTrom automation: directly verified enabled, hourly, no end date; current execution is in progress.
- Repository workflow file still declares cron `21 * * * *` UTC.
- Latest schedule-triggered Actions run in the latest 100-run listing: #812, created 2026-11-07 01:59:03 UTC, successful.
- Latest overall run: #823, manual dispatch. No schedule-triggered run after #812 appears in the latest 100-run listing.
- The workflow-enabled-state API flag was not directly verified; do not infer disabled state from missing schedule events.

## Repository updates

The source registry was updated with this live-first checkpoint and the exact pre-write blob SHAs. The queue and manifest were not modified. LATEST.md and this report are being reconciled separately.

Source registry update commit: `c6b38c58d98b2abe34f156a5594570d8f13b941d`.

No historical coverage-completeness claim is made.
