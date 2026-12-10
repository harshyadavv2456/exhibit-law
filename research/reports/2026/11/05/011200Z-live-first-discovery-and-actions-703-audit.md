# NeuroTrom live-first discovery and Actions #703 audit

**Checkpoint:** 5 November 2026, 06:42 IST (01:12 UTC)  
**Discovery interval:** previous completed automation check at 00:17:11.711 UTC through 01:12:00 UTC.  
**Repository:** `harshyadavv2456/NeuroTrom-legal`

## Executive result

- New primary-verified tax-law instruments: **0**.
- New individually verified substantive tax judgments: **0**.
- New queue IDs: **0**.
- New verified PDFs: **0**.
- Actual new LFS payload bytes: **0**.
- Downloader attempts/failures by this discovery orchestration: **0 / 0**.
- Historical candidates added: **0**.

The official-source sweep found no new instrument requiring a queue addition. It did resolve an important date distinction: DGTR's 5-Nov Polyester Textured Yarn oral-hearing event is not a 5-Nov publication; its linked rescheduling notice is dated 23-Oct-2026.

## Live repository state

Main at start: `cfb73b416a7625a9d614bebca82ddfcff5776428`  
Tree: `d0e0544b98231de7a115f153aa7697d2daaa4d6d` (recursive, 4125 entries, untruncated).

| File | Blob SHA |
|---|---|
| `research/download-queue.json` | `ae16cf68eac1868a9a46f5942e0f77e596c32e5e` |
| `research/download-manifest.json` | `ab8c609b5516a6d844ce8cea2196b07f755fa0ed` |
| `research/source-registry.json` | `6c91e894b6e6ce44faabe54595344f43d235db63` |
| `research/LATEST.md` | `83b0db07e48b34351d4f140f749e93f6dd1f0801` |
| `research/COVERAGE.md` | `6fefb586a0a6c5d9497f7ed2fab26d2d87a4f842` |
| `research/backfill-plan.md` | `a19395c608b326b23b794ffa128c2e366509d566` |
| `.github/workflows/ingest-official-pdfs.yml` | `a22d9ce90950876d916e6e5de9695d65ccb3a2fa` |

Queue: **380 unique candidates**, 251 with PDF URLs and 129 without; 0 duplicate IDs. The live queue was updated at 2026-11-05T00:38:13Z.

Manifest: **2704 records**, 2703 downloaded, 1 pending; **NaN declared bytes**. The one pending manifest record is Titanium Dioxide Gazette 277401 (821,868 declared bytes), still awaiting identity verification. The manifest's embedded summary remains stale at 4-Nov-2026 15:20:55 UTC; it was not changed cosmetically.

Tree/PDF audit: 4125 entries; 2713 PDF paths; 2446 pointer-sized PDF blobs; 267 non-pointer-sized raw Git PDF blobs totalling 25,81,43,183 Git blob bytes. The raw Git blob total is **not** LFS payload bytes. One 6,082-byte raw PDF outlier is present. Last full LFS audit remains 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed; full payload/path/manifest reconciliation is incomplete.

## New-release discovery

### Income Tax

The official e-Filing Latest News page still shows 3-Nov-2026 as its latest dated item: CBDT Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026. Its official four-page PDF text view confirms the Eighth Amendment Rules, Rule 189A and Form 112A. A separate sandbox previously verified a 320,031-byte binary with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`; no repository LFS pointer or manifest record exists. The candidate remains queued and unarchived. Its 24-hour retry is due at **5-Nov-2026 10:33:31 UTC (16:03:31 IST)**. No early retry was attempted.

The homepage also exposes FADS Form 3 and integrated payment module guidance, but no new dated statutory instrument was identified.

### CBIC

The Tax Information Portal's latest dated batch remains 28-Oct-2026 (Notifications 09/2026 and 10/2026 Central Tax (Rate) and counterparts). The exact official Circular 47/2026-Customs URL, `https://taxinformation.cbic.gov.in/view-pdf/1003359/ENG/Circulars`, timed out in web access. No primary circular PDF or text was verified.

### eGazette

No new tax-specific item was verified. Gazette 277657 remains a secondary-only lead with official PDF retrieval unresolved; Gazette 277668 remains an identity-unresolved listing. Gazette 277574 is already in the manifest; its live 131-byte LFS pointer matches OID `f846b21a4f580779c1de39251349f63bba19564164b803df6762b25d2af07e46` and size 658,880 bytes. The issue-level identity is verified; constituent mapping to Notification 90/2026-Customs (N.T.) remains unconfirmed from the primary text.

### DGTR

The official homepage shows a 5-Nov-2026 15:00 hearing event for Polyester Textured Yarn. The linked rescheduling PDF is dated **23-Oct-2026**, and the case page lists that as its publication date; 5-Nov is the hearing date, not the publication date. The 6-Nov Aluminium Wire hearing is likewise an event date; its case page's latest oral-hearing row is dated 22-Oct-2026. Neither was treated as a new legal publication or added to the queue.

Existing 2–4 November SETU notices remain represented. DGTR reproduction permission remains required; no media was downloaded.

### Courts and tribunals

- Delhi High Court's official Latest Pronouncement index lists a 5-Nov daily pronouncement PDF (681.41 KB), but no individual tax case was identified from the index. No PDF was fetched.
- The 4-Nov CUSAA 92/2025 customs judgment remains a metadata-only watchlist entry; no holding or judgment text was reviewed.
- ITAT's current items are cause lists and pronouncement schedules, not individual substantive orders.
- No new substantive Supreme Court tax judgment was individually verified.
- GSTAT runner endpoints continue to fail strict TLS; CESTAT case-law search remains CAPTCHA-gated. No bypass was attempted.

GST Council's 57th-meeting recommendations dated 8-Oct remain the latest visible press-release material and are nonbinding until implemented through operative instruments.

## GitHub Actions verification

Latest scheduled run: [#699](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41920856483) (4-Nov, 21:57:22–22:04:11 UTC).  
Latest manual run: [#703](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41942427083) (5-Nov, 00:35:13–00:39:20 UTC).

Actions #703 concluded successfully but did not ingest media:

| Metric | Result |
|---|---:|
| Portal pages checked | 40 |
| Index failures | 7 |
| GSTAT strict-TLS failures | 4 |
| DGTR catalogue timeouts | 3 |
| Separate ITD headless empty response | 1 |
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 309 |
| Per-item cooldown skips | 9 |
| Existing priority PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Constituent mappings pending | 2 |
| Explicit identity rechecks pending | 1 |

The 34,807,855 bytes are existing payloads reverified, not new uploads. Nine item-level cooldown skips involved eGazette and Income Tax. TLS verification remained enabled.

No scheduled event newer than #699 appeared in the first 100 workflow runs. The current workflow YAML declares `21 * * * *` UTC; the next configured slot at 01:21 UTC had not yet arrived at this checkpoint. The workflow's independent enabled-state API flag was not accessible through the available connector.

## Protected notifications

- Notification 121/2026: manifest status downloaded; 421,278-byte payload; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; 131-byte LFS pointer matches.
- DGIT(Systems) Notification 3 of 2026: manifest status downloaded; 929,515-byte payload; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; 131-byte LFS pointer matches.

Actions #703 reverified both actual payloads and first-page identities. Neither was requeued.

## Historical backfill

No new historical candidate was added. Six 2009–2013 Finance Bill/direct-tax component candidates remain rights-held, with candidate URLs only, blank `pdf_url`, and no binary media. They are Bill-stage components/explanatory material, not enacted Finance Acts.

Highest-value gaps remain: original Income-tax Act 1961 and amendment history; Income-tax Act 2025 and Rules 1962/2026; year-wise Finance Acts/Bills/memoranda; original GST Acts and post-2017 amendments; CBIC notifications/circulars/orders; treaty texts/protocols; annual forms/schemas/validation rules; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and the full LFS pointer/payload/manifest crosswalk.

No subject/year catalogue is declared complete.

## Automation health

The separate NeuroTrom hourly automation remains enabled with no end date. The current automation execution is in progress. No pause, cancellation or schedule change was made. The repository workflow cron remains `21 * * * *` UTC; its enabled-state API flag remains unverified.

**Media delta: 0 new verified PDFs; 0 actual new LFS bytes.** The useful work this checkpoint was current official-source reconciliation, correction of the DGTR hearing-date interpretation, independent Actions-log verification, fresh tree/queue/manifest counts and protected LFS pointer/payload checks.
