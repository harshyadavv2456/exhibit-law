# Live-first official release and archive integrity audit — 6 November 2026, 02:38 IST

**Check time:** 2026-11-05 21:08:00 UTC / 2026-11-06 02:38 IST  
**Main at audit start:** `02e770ae55237b4204850c2f817f9560c35ef776`; recursive tree `a67ff906a4becb9c21377174d39c30f471db84a3` (4,150 entries, untruncated).

## Delta

- New primary-verified statutory instruments: **0**.
- New substantive tax judgment bodies: **0**.
- New queue IDs: **0**.
- Queue/manifest document-record changes versus the prior checkpoint: **0**.
- New verified PDFs: **0**; actual new LFS bytes: **0**.
- Latest inspected Actions #740: 0 download attempts, 0 failures, 0 new PDFs/bytes; 324 permission skips; 8 source cooldown skips; 1 per-item cooldown skip; 31 existing priority LFS payloads reverified, 0 failures.

## Official-source findings

- [Income Tax latest news](https://www.incometax.gov.in/iec/foportal/latest-news): latest dated portal item remains 3 November; Notification 139/2026 is already archived.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): latest visible batch remains 28 October. Existing queue candidates: 09/2026-Central Tax (Rate), 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-Union Territory Tax (Rate). Direct binary identity/effective dates remain unverified.
- eGazette 277668 (4 November) is already queued with official listing metadata; its official PDF URL is [277668.pdf](https://egazette.gov.in/WriteReadData/2026/277668.pdf), but direct retrieval timed out. A secondary index reports Notification 141/2026 / S.O. 6016(E) and 1 April 2026 effectiveness; these details were not promoted. Gazette 277657 is also queued, but its official listing metadata is not verified. Neither was retried during cooldown.
- [Supreme Court Latest Orders](https://www.sci.gov.in/latest-orders/): 16 listing candidates examined by #740, 0 new candidates, 0 direct PDF URLs resolved. Listing metadata is not an archived order body.
- [GST Council press releases](https://gstcouncil.gov.in/press-release): latest identified release remains 57th meeting recommendations, 8 October; recommendations are nonbinding until implemented.
- ITAT 5-Nov cause/pronouncement lists are procedural schedules. GSTAT's E-Journal announcement describes coverage through 31 August; four GSTAT endpoints failed strict TLS on the runner. CESTAT remains CAPTCHA-gated. Three DGTR 5-Nov procedural extensions were already queued.

## Live archive state

| Measure | Value |
|---|---:|
| Manifest records | 2,705 |
| Downloaded / pending | 2,704 / 1 |
| Manifest-declared bytes | 1,815,294,397 |
| Downloaded / pending declared bytes | 1,814,472,529 / 821,868 |
| Queue candidates / unique IDs | 413 / 413 |
| Queue with PDF URL / metadata-only | 266 / 147 |
| Queue UTF-8 bytes | 1,593,820 |
| Queue Unicode code points | 1,592,344 |
| Tree PDF paths / official PDF paths | 2,714 / 2,427 |
| Manifest PDF records | 2,694 |
| Missing manifest paths / unindexed official paths | 0 / 0 |
| Unmanifested PDF paths | 20 |
| Pointer-shaped Git blobs (129–133 bytes) | 2,447 |
| Raw Git PDF blobs / raw Git bytes | 267 / 258,143,183 |

Queue blob SHA: `27e4032a9aed171cebfffeae7e713c588b631605`. Manifest blob SHA: `fc643178cc8cb8adb3f6d41b9f1155bd9568e69b`. Queue and manifest document records are unchanged versus the previous checkpoint; only top-level timestamps and the manifest summary advanced. The pending manifest item remains Titanium Dioxide Gazette 277401. Pointer-shaped Git blobs are not a verified LFS object count; the full LFS payload/hash audit remains incomplete.

## Protected notifications

- Notification 121/2026: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3 of 2026: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`.

Both current 131-byte LFS pointers match their manifest OIDs/sizes; Actions #740 re-fetched both payloads and verified first-page identity. Neither was requeued. Last actual new media upload remains Notification 139/2026 in [Actions #719](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42011933836): 320,031 bytes, SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`.

## Runner reachability and blockers

Pages responded on `www.incometax.gov.in`, `indiacode.gov.in`, `cbic-gst.gov.in`, `courier.cbic.gov.in`, `gstcouncil.gov.in`, `dgtr.gov.in` and `setu.dgtr.gov.in`. The 40-page crawler found no new direct PDFs.

Strict-TLS failures:
- GSTAT `/announcements`, `/Whats-new`, `/explore-service`, `/orders`: `CERTIFICATE_VERIFY_FAILED — unable to get local issuer certificate`.
- CBIC `/explore-hsns-cess`: same certificate-chain failure.

Cooldowns respected:
- eGazette until 6 November 07:05:12 UTC.
- Legacy Income Tax headless API until 6 November 01:38:15 UTC after prior HTTP 403s.
- One per-item retry cooldown on `www.incometax.gov.in`.
- CESTAT CAPTCHA remains an access blocker. No TLS, CAPTCHA or cooldown bypass.

## Reproduction-rights research lead

The official [Copyright Office Section 52 exceptions page](https://copyright.gov.in/Exceptions.aspx/FORMXV/FORMXV/Society/Documents/Documents/WaitingApplicationsForObjection.aspx) and [India Code Copyright Act, 1957](https://www.indiacode.nic.in/bitstream/123456789/1367/1/a195714.pdf) confirm potential statutory exceptions:
- Section 52(1)(q)(i): matter published in any Official Gazette except an Act of a Legislature.
- Section 52(1)(q)(iv): court/tribunal/judicial-authority judgments or orders unless that authority prohibits it.
- Section 52(1)(q)(ii): Acts of a Legislature have a separate commentary/original-matter condition.

This is a legal-review lead, not blanket permission. Exact category, court prohibition, host terms, third-party content and access restrictions must be checked. No permission flags changed.

## Historical gaps

Original Income-tax Act 1961 and complete amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and post-2017 amendments; CBIC customs/GST instruments; treaties and protocols; annual forms/schemas; substantive SC/HC/ITAT/CESTAT/GSTAT judgments; GSTAT E-Journal access; full LFS payload/hash reconciliation. No subject/year catalogue is complete.

## Workflow and repository changes

- Repository workflow cron: `21 * * * *` UTC.
- Latest scheduled run observed: [#738](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42087798568), 5 November 18:48:32 UTC, success.
- Latest inspected run: [#740](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42104750827), manual, success.
- Workflow enabled-state API flag not directly verified; separate hourly automation remains enabled with no end date.

Updated source registry, LATEST, COVERAGE and backfill-plan rights-review note; added this report. Queue, manifest, workflow, PDF binaries and LFS media were not changed. No subject/year catalogue is declared complete.
