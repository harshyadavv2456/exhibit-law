# Live-first Gazette 277668 and GSTAT listing reconciliation
**5 November 2026 · 12:35 IST / 07:05 UTC**

## Executive delta

No new primary-verified tax-law instrument, substantive tax judgment or queue ID was added in this interval. One existing eGazette candidate was materially enriched: its exact official PDF link is now recorded, but direct retrieval timed out. No PDF binary was retrieved, parsed or archived. No LFS payload bytes were added.

## 1. eGazette candidate — CG-DL-E-04112026-277668

The existing official-listing candidate identifies Gazette ID CG-DL-E-04112026-277668, publication date 4 November 2026, Ministry of Finance, and the subject excerpt “Exemption of TDS from any income in nature of...”.

- Official listing: [eGazette Recent Uploads](https://egazette.gov.in/RecentUploads.aspx?Category=1)
- Exact PDF link resolved from the “Official source” anchor on a secondary index: [Official eGazette PDF](https://egazette.gov.in/WriteReadData/2026/277668.pdf)
- Secondary discovery page: [Gazette Tracker record](https://www.gazettetracker.com/g/CG-DL-E-04112026-277668)

The direct official PDF retrieval timed out. The URL is recorded as a source link only; final URL, binary size, SHA-256, PDF signature and first-page identity are not verified. The candidate remains metadata-only and unarchived.

The secondary index reports Notification No. 141/2026, S.O. 6016(E), F. No. 275/17/2026-IT(B), and describes a TDS exemption for qualifying dividends involving an IFSC aircraft-leasing unit. It also reports statutory references to sections 400(1) and 393(1), Schedule VI Table entry 11, Form 1(N), and an effective date of 1 April 2026. None of these details has been verified against the primary PDF. They remain a secondary discovery lead and must not be promoted to the primary title, instrument number, legal classification or effective date until the official PDF's first page and operative text are checked.

### Rights and host handling

The official [eGazette About Us page](https://egazette.gov.in/%28S%28wv1jxzr32xduvj1hcn5aeo4p%29%29/Aboutus.aspx) states that the Controller of Publications holds copyright in Gazette of India publications and warns that infringement of the Indian Copyright Act is an offence. Copyright Act section 52(1)(q)(i) is a potential exception for matter published in an Official Gazette, excluding Acts of a Legislature. That is not a blanket permission: the exact primary document must be identified, the Act exclusion and host terms checked, and any prohibition respected. The candidate is held as terms_review_pending, with legal_exception_verified=false.

A 24-hour manual source cooldown was added for egazette.gov.in, through 6 November 2026 at 07:05:12 UTC, because the runner has repeatedly recorded strict-TLS certificate failures and the current direct retrieval timed out. TLS verification remains enabled. Other official source families continue to be monitored. No attempt timestamp was fabricated.

## 2. GSTAT official administrative updates

The official [GSTAT Latest Updates table](https://www.gstat.gov.in/Whats-new) displays two 4-Nov-2026 entries:

1. “Circular regarding payments on BharatKosh” — detail page [GSTAT /whats-new/36](https://gstat.gov.in/whats-new/36).
2. “Reconstitution of Benches and revised classification of categories of cases in GSTAT”.

The GSTAT homepage cards display 3 November for the BharatKosh circular and 1 August for the bench-reconstitution item. These conflicts remain unresolved. The detail page timed out; no attachment URL or first-page identity was retrieved. Both records were already present in the queue, so no duplicate IDs were created.

These are administrative/procedural GSTAT materials, not substantive tax-law judgments or enacted rules. Their issue/effective dates remain blank and reproduction permission remains pending. The reconstitution candidate must be compared against the 1-August version before treating the 4-November listing as a new document version.

## 3. Other current official-source checks

- Income Tax: official e-Filing Latest News remains dated 3 November. Notification 139/2026 (G.S.R. 961(E), dated 30 October) remains queued and unarchived. Its next per-item retry is 5 November at 16:03:31 IST. A separate headless API cooldown for www.incometaxindia.gov.in runs until 6 November at 07:08:15 IST after 11 HTTP 403 responses.
- CBIC: latest confirmed dated Tax Information Portal batch remains 28 October. Circular 47/2026-Customs remains unresolved because its official endpoint timed out.
- GST Council: 57th-meeting recommendations dated 8 October remain the latest visible meeting material; recommendations are nonbinding until implemented through operative instruments.
- DGTR: existing 2–4 November SETU entries remain queued. Future-dated 7–8 November hearing events were not treated as publications.
- Courts: no new substantive tax judgment was individually verified. Delhi High Court CUSAA 92/2025 remains metadata-only under Court terms. ITAT cause lists are not judgment bodies. CESTAT search remains CAPTCHA-gated.

## 4. Queue and manifest state

| Measure | Value |
|---|---:|
| Unique queue candidates | 384 |
| Queue with PDF URLs, before | 255 |
| Queue with PDF URLs, after | 256 |
| Queue without PDF URLs, after | 128 |
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending manifest records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |

The pending manifest record remains Titanium Dioxide Gazette 277401, awaiting first-page identity. The queue change adds one official URL to an existing candidate; it adds no queue ID and no media.

## 5. Actions and LFS verification

[Actions #712](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41974992285) was a manual dispatch, not a scheduled run.

- Download attempts: 0
- Failed download attempts: 0
- New verified PDFs: 0
- Actual new LFS bytes: 0
- Permission skips: 310
- Per-item cooldown skips: 10
- Existing priority PDFs verified: 30
- Existing payload bytes reverified: 34,807,855
- Priority media failures: 0
- Constituent mappings pending: 2
- Explicit identity rechecks pending: 1

The 34,807,855 bytes were existing payloads reverified, not new uploads.

Live pointer checks:
- Notification 121/2026: 131-byte pointer; OID SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f; payload size 421,278 bytes.
- DGIT(Systems) Notification 3/2026: 131-byte pointer; OID SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15; payload size 929,515 bytes.
- Finance Act, 2025: 132-byte pointer; OID SHA-256 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6; payload size 1,280,178 bytes. Actions #712 verified the existing payload and first-page identity.

None was requeued. The last stored full LFS audit snapshot reports 2,492 tracked objects, 2,703 manifest documents hash-checked, full_hash=true, and 278 archived-but-unindexed records. That snapshot was not rerun in this interval.

## 6. Historical backfill

No new historical candidate or PDF was added. The six 2009–2013 Finance Bill/direct-tax components remain rights-held with candidate URLs only.

Highest-priority gaps remain:
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026.
3. Year-wise Finance Acts, Bills and memoranda.
4. Original CGST/IGST/UTGST/Compensation Acts and post-2017 amendments.
5. CBIC notifications, circulars, instructions and orders.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court/High Court/ITAT/CESTAT/GSTAT decisions, subject to source terms.
9. Reconciliation of 278 archived-but-unindexed records.

No subject/year catalogue is declared complete.

## 7. Repository snapshot and automation

Main at run start: e8c2e3dc762f3f6f29f27fa5f7a6ebafeaba6be0. The current tree was reconstructed from the last fully enumerated base tree 0eff096e84a083d2d7cffb9c8791eaf13390e01e and the verified five-file diff to main; reconstructed run-start tree SHA: 8cd836b7a5d23dfdb38a345e9f25e407e050f9e8.

The separate collector automation remains enabled. The repository workflow still declares 21 * * * * UTC. #712 is the latest Actions run independently inspected here and was manual; the connected GitHub interface does not expose a list-all-workflow-runs endpoint, so a later scheduled run could not be independently confirmed.

The queue, source registry, latest status and coverage checkpoint were updated. The manifest, PDF binaries, LFS objects and workflow YAML were not changed. No historical catalogue was declared complete.
