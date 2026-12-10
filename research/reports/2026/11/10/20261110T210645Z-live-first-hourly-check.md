# Live-first hourly discovery and archive audit

**Check time:** 2026-11-11 02:36 IST (2026-11-10T21:06:45Z)  
**Discovery window:** 2026-11-10T20:08:30Z to 2026-11-10T21:06:45Z  
**Repository:** https://github.com/harshyadavv2456/NeuroTrom-legal  
**Main SHA at start:** 9293ef32c6a94c974891fbfe9db4933a856c0c06  
**Tree SHA at start:** 4f343fff864de804c72cca4fc58b33479b1c706f

## Executive delta

- New unrepresented binding tax instruments: **0**.
- New substantive tax judgment/order bodies: **0**.
- New current-release queue IDs: **0**.
- Historical source lead examined: one 05-Nov-2026 eGazette entry, **CG-DL-E-05112026-277715** (“Provisional Assessment”). Its official index metadata is visible, but the linked official PDF returned **502 Bad Gateway**. Exact instrument identity, legal classification and reproduction basis remain unverified; it was not added as a verified queue record.
- New verified PDF binaries: **0**.
- Actual LFS payload bytes uploaded: **0**.
- No manifest or PDF/LFS media changes occurred.

## New-release discovery

| Official source | Result |
|---|---|
| Income Tax Department e-Filing Latest News | Latest dated entries remain Notification 141/2026 (06-Nov-2026) and Notification 139/2026 (03-Nov-2026), both already represented in the live manifest. The 27-Oct Seventh Amendment Rules item is a proposal, not an enacted rule. |
| CBIC-GST / Tax Information Portal | No 9–11 November instrument surfaced. The official Tax Information Portal search surface still shows the 28-Oct-2026 10/2026-Central Tax (Rate) batch; direct open timed out. |
| GST Council | The 57th Meeting recommendations and related FAQs dated 08-Oct-2026 remain the latest substantive material. Recommendations remain nonbinding until implemented by operative instruments. |
| eGazette | The official index shows a generic Ministry of Finance row dated 10-Nov-2026, Gazette ID CG-DL-E-10112026-277819; its subject does not establish a tax instrument, so it was not classified or queued. The 05-Nov row CG-DL-E-05112026-277715 (“Provisional Assessment”) is an older historical lead; the exact official PDF link returned 502 and no binary was obtained. |
| Supreme Court of India | No new substantive tax decision body was verified. The 29-Oct Preeti Bansal order uploaded on 10-Nov has no established tax nexus; Arjun Flour Mills (04-Nov) is already queued with the official binary unresolved. |
| ITAT | 10-Nov uploads include 11-Nov pronouncement/cause lists. These are listing/scheduling records, not individual substantive decisions; direct notice-board open timed out. |
| CESTAT / GSTAT / MEA treaty database | CESTAT final-order search remains CAPTCHA-gated; GSTAT retains a prior strict-TLS certificate-chain failure; the MEA treaty page previously returned HTTP 403. No bypass was attempted. |

## Historical backfill triage

The official eGazette index confirms Gazette ID CG-DL-E-05112026-277715, date 05-Nov-2026 and subject excerpt “Provisional Assessment”. A secondary discovery index exposed the candidate official URL:

- Candidate official URL: https://egazette.gov.in/WriteReadData/2026/277715.pdf
- Direct retrieval result: **502 Bad Gateway**.
- First-page identity, instrument number, legal classification, operative effect and item-level reproduction basis: **not verified**.
- No third-party copy was used as archive media. The item remains a discovery lead only and must not be represented as an archived notification.

The highest-value unresolved backfill remains:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment history.
2. Income-tax Act, 2025 commencement/version history and Income-tax Rules, 1962/2026 with amending notifications and corrigenda.
3. Finance Acts, Bills and explanatory memoranda by year, especially 2009–2014.
4. CGST/IGST/UTGST and Compensation Acts, amendments, Rules, and CBIC notifications/circulars/orders.
5. DTAA/TIEA/MoU texts and protocols with effective-date reconciliation.
6. Annual forms, instructions, FAQs, schemas and validation rules.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decisions, not cause lists or listing-only records.

## Live repository snapshot

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 890 / 890 / 0 |
| Direct PDF URLs | 340 |
| Candidate PDF URL records / candidate-only | 58 / 53 |
| No direct or candidate PDF URL | 497 |
| Queue records without a direct PDF URL | 550 |
| Manifest records | 2,708 |
| Manifest status: downloaded / pending identity | 2,707 / 1 |
| Manifest PDF paths | 2,697 |
| Manifest declared bytes, all records | 1,816,515,074 |
| Manifest-declared PDF bytes | 1,811,249,274 |
| Missing manifest PDF paths in live tree | 0 |
| Unmanifested PDF paths | 21 (all LFS pointer-text files) |

### LFS crosswalk

- Live tree: 2,451 LFS pointer-text files (321,223 pointer-text bytes) and 267 ordinary Git PDFs (258,143,183 bytes).
- Manifest-tracked LFS pointers: 2,430, declaring 1,553,106,091 payload bytes.
- Manifest-tracked ordinary Git PDFs: 267, declaring 258,143,183 bytes.
- 21 unmanifested PDF paths are pointer text, including one Finance Act 2025 path and 20 sample paths.
- 33 records have structured `media_verification.status=verified`, representing 36,369,157 recorded actual bytes.
- Pointer-text sizes are not LFS payload sizes. A full LFS payload re-download/rehash was not performed in this pass; aggregate byte totals remain manifest/tree declarations, not a fresh full-media audit.

### Protected notifications

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were rechecked against the live manifest and current LFS pointer text:

- Notification 121/2026: 421,278 bytes; SHA-256/LFS OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size/OID match.
- Notification 3 of 2026: 929,515 bytes; SHA-256/LFS OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size/OID match.
- Both manifest records remain `downloaded` with `media_verification.status=verified`, official source/final URLs and first-page identities recorded. Their structured media verification dates are 2026-11-01T23:17:11Z; this pass rechecked manifest and pointer text, not the underlying payload bytes. Neither was requeued.

## Collector and Actions status

The latest manifest collector summary is timestamped **2026-11-10T20:28:17Z**: 0 attempted entries, 0 failures, 0 new files, 0 downloaded/archived bytes, 766 permission skips and 15 item retry-cooldown skips. This summary is not the result of Actions run #918.

The last actual attempt batch in the manifest attempt log ran 2026-11-10T18:44:14Z–18:44:38Z: 14 first-page identity mismatches and 1 non-PDF response. Those failures were not attempts made in this check.

[Actions run #918](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42899492306), attempt 1, failed before visible steps. Job 130121336271 had zero steps; log retrieval returned 404 `BlobNotFound`. No runner was allocated, so the collector did not execute and runner-side host reachability was not tested.

Known source blockers remain:
- `egazette.gov.in`: prior GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED`; this pass's official PDF request returned 502. TLS verification was not disabled.
- `taxinformation.cbic.gov.in`: direct web open timed out; prior runner issuer-chain TLS/502 issue remains.
- `gstat.gov.in`: prior strict-TLS certificate-chain failure; not retested without a runner.
- `www.incometaxindia.gov.in`: manual HTTP 403 cooldown remains active until **2026-11-11T18:43:38Z** after 11 prior 403 responses; no retry was made.
- `cestat.gov.in`: CAPTCHA-gated; no bypass attempted.
- `www.mea.gov.in`: treaty catalogue previously returned HTTP 403.

## Repository write status

The live queue update attempt for the metadata-only Gazette lead returned a transport error (`HTTP/2 protocol error: error reading a body from connection`). A subsequent live read showed the queue SHA unchanged at `aff7d67531e15064d241d70a9a7cd3ece6c2144f`; therefore **no queue update or candidate addition is claimed**. The item remains unqueued and unarchived. No safety block was reported by the write tool. The manifest and media were not modified.

**Coverage remains incomplete.** Subject/year catalogue reconciliation and the full LFS payload audit remain open.
