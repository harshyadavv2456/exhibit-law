# Live-first hourly discovery and archive audit

**Check time:** 2026-11-11 01:38:30 IST (2026-11-10T20:08:30Z)  
**Discovery window:** 2026-11-10T19:08:12Z to 2026-11-10T20:08:30Z  
**Repository:** https://github.com/harshyadavv2456/NeuroTrom-legal  
**Main SHA at start:** 8dc47c3e412b8ee2228fe62ec1c8d5ab7e10cc95  
**Tree SHA at start:** 38fe45d18b5aa3f29b00c58ae1af47235ccc5baf

## Executive delta

- **New official tax-law queue IDs:** 0.
- **Existing current releases reconfirmed:** 2 DGTR items from 10-Nov-2026; both are already queued and remain permission_required.
- **New substantive tax judgment bodies / guidance candidates / historical candidates:** 0 / 0 / 0.
- **New verified PDF binaries:** 0.
- **Actual LFS bytes uploaded this run:** 0.
- No queue document record changed. The 12-Nov-2026 DGTR row is future-dated and excluded. The 10-Nov eGazette Ministry of Finance row (Gazette ID CG-DL-E-10112026-277819) remains index-only: the official binary could not be read and identity-matched, so it was neither classified nor queued.

## New-release discovery

| Official source | Result |
|---|---|
| Income Tax e-Filing | Latest dated items remain Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov), both already represented. The 27-Oct Seventh Amendment Rules item is a proposal, not enacted law. |
| CBIC-GST | Official homepage responded; no 9-11 Nov tax instrument surfaced. The Tax Information Portal search surface still shows the 28-Oct Notification 10/2026-Central Tax (Rate); direct fetch timed out. |
| GST Council | 57th Meeting recommendations and related FAQs dated 08-Oct remain the latest substantive entries. Recommendations remain nonbinding until implemented by operative instruments. |
| DGTR / SETU | 10-Nov Copolymer Polyol extension (AD/OI/067/2026) and Copper Tubes and Pipes PUC/PCN methodology (CVD/SSR/001/2026) are already in the queue. Both are procedural trade-remedy records, not duty-imposition instruments, and remain permission-required. The 12-Nov Isopropyl Alcohol row is future-dated. |
| eGazette | Official index exposes the generic 10-Nov Ministry of Finance row 277819. No official PDF identity was verified; no classification or queue entry was made. |
| Supreme Court | Latest Orders lists five records uploaded on 10-Nov. The visible titles do not establish a tax nexus; the linked view-PDF pages returned loading shells, so no substantive tax order body was verified. |
| ITAT | Direct notice-board open timed out. The 11-Nov pronouncement list is an index only; no individual order body was verified. |

## Historical backfill

No new historical candidate or alternate official binary URL was resolved. The official India Code Income-tax Act, 1961 record already in the queue is a consolidated text with later amendment footnotes, not the original as-enacted 1961 Act. The original Act and complete amendment history remain open. Other high-value gaps remain: enacted Finance Acts and Bills/memoranda by year (especially 2009-2014); Income-tax Rules 1962 and 2026 plus amending notifications/corrigenda; CGST/IGST/UTGST and Compensation Acts and post-2017 amendments; treaty/protocol texts; and substantive SC/HC/ITAT/CESTAT/GSTAT decisions. The MEA treaty page returned 403; CESTAT search remains CAPTCHA-gated; GSTAT retains a prior strict-TLS failure.

## Live repository snapshot

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 890 / 890 / 0 |
| Direct PDF URLs | 340 |
| Candidate URL records / candidate-only | 58 / 53 |
| No direct or candidate PDF URL | 497 |
| Manifest records | 2,708 |
| Manifest status: downloaded / pending identity | 2,707 / 1 |
| Manifest PDF paths | 2,697 |
| Manifest declared bytes (all records) | 1,816,515,074 |
| Manifest-declared PDF bytes | 1,811,249,274 |
| Missing manifest PDF paths in live tree | 0 |
| Unmanifested PDF paths | 21 (all are LFS pointer text files) |

The latest queue audit had an off-by-one metadata value (without_any_pdf_url_count=496); a fresh recount of all 890 live records is 497. The queue's other counters reconcile to 340 direct, 53 candidate-only, and 550 without direct URLs (53 candidate-only + 497 with no URL).

## LFS and protected-document verification

- Live tree: 2,451 LFS pointer text files (321,223 pointer-text bytes) and 267 ordinary Git PDFs (258,143,183 bytes). Pointer-text size is **not** payload size.
- Manifest-tracked LFS pointers: 2,430, declaring 1,553,106,091 payload bytes. Manifest-tracked ordinary Git PDFs: 267, declaring 258,143,183 bytes. These are manifest/tree claims; a full LFS payload rehash was not performed in this pass.
- 21 unmanifested PDF paths are all pointer text, including one Finance Act 2025 path and 20 sample paths; they are not claimed as archived media.
- Notification 121/2026 and DGIT Systems Notification 3 of 2026 remain downloaded with media_verification.status=verified. Their official source and final URLs match; first-page PDF signature is %PDF-; actual byte counts and SHA-256 values match their LFS pointer OID/size. They were not requeued.

## Collector and Actions status

The live manifest's last collector summary (19:24:43Z) reports 0 attempted entries, 0 failures, 0 new files and 0 bytes downloaded/archived; 766 permission skips and 15 item retry-cooldown skips. The legacy www.incometaxindia.gov.in source remains on manual cooldown until **2026-11-11T18:43:38Z** after 11 HTTP 403 failures; no retry was made.

[Actions run #917](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42876683095) attempt 2 failed before visible steps. Job 130097882639 had no steps; log retrieval returned 404 BlobNotFound. No runner was allocated, so the collector did not execute and runner-side host reachability was not tested. Existing strict-TLS blockers remain: eGazette certificate verification, CBIC Tax Information Portal issuer-chain/502, and GSTAT certificate chain. TLS verification was not disabled.

## Blob SHAs recorded at run start

- Queue: 529249a493d4b7702db6d4cc2798c17b4e4c3db0
- Manifest: bf95408d70164a2454254a1921e8a5c8b38b6f60
- Source registry: 66590d8e5df2db4e5b8a0f9705161b6326ccb130
- LATEST: ae9b20f7bfecbf74aa09217bf4f84d7b61636db1
- Backfill plan: d8d933fbc253bcf79c936cd749b39e2aecb02eff
- Coverage: 20b185bba87b08842306dd73ae7a1af19b0affe5

**Coverage remains incomplete.** No full subject/year catalogue reconciliation has been completed.
