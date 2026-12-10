# Live-first official-release sweep and court pronouncement watchlist

**Checked:** 4 November 2026, 06:35:11 IST (01:05:11 UTC)  
**Discovery window:** 4 November 2026, 00:14:37–01:05:11 UTC  
**Main at start:** `c436af8230af2f68bf4b3ecbfc3a29eec99f6130`  
**Tree at start:** `477a42227c3f695091e7d886b7c4584151abcab3` (4,092 entries; recursive response not truncated)

## Executive delta

- New primary-verified current tax-law instruments: **0**.
- New substantive tax judgments/orders: **0**.
- New queue IDs: **0**; existing queue count remains **332 unique candidates**.
- New verified PDF binaries: **0**; actual new LFS bytes: **0**.
- Existing CBIC Circular 47/2026 secondary lead enriched with a candidate URL on the official CBIC Tax Information Portal. The URL could not be retrieved; primary verification and reproduction terms remain unresolved.
- Existing Gazette 277574 secondary lead reconciled to an already-downloaded manifest/LFS record. Its pointer OID and size match; its full instrument title/mapping remains provisional.
- A Delhi High Court pronouncement list identifies **22 customs appeals** scheduled for pronouncement at 14:30 IST on 4 November. This is a hearing/pronouncement list, not a judgment, so no judgment queue entries were created.

## Official-source discovery

### Income Tax Department / CBDT

The official [Income Tax Latest News page](https://www.incometax.gov.in/iec/foportal/latest-news) continues to show Notification 139/2026, G.S.R. 961(E), dated 30 October and listed on 3 November. It introduces Rule 189A and Form 112A. It is already queued and is **not archived in NeuroTrom**. Its next eligible retry is 4 November, 09:23:34 UTC. No newer substantive CBDT release was identified.

### CBIC / Customs

The [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) search index still shows 28 October as its latest dated batch. The existing rate-notification candidates remain queued.

A secondary article reports Circular No. 47/2026-Customs, dated 1 November, concerning the SCMTR export-message transition. It links to this candidate URL on the official CBIC portal:

`https://taxinformation.cbic.gov.in/view-pdf/1003359/ENG/Circulars`

The URL could not be opened through the available web retrieval. No official page body, final response, or raw PDF was obtained. The Department of Revenue / CBIC portal's reproduction terms remain a rights hold. The queue record therefore remains a **secondary-only lead**: `primary_source_verified=false`, `official_pdf_url_resolved=false`, `direct_pdf_binary_verified=false`, `media_archived=false`. The candidate URL is stored separately from `pdf_url`; no download is authorized by this discovery.

### Gazette 277574 — existing archive reconciliation

The manifest already contains:

- Official URL/final URL: `https://egazette.gov.in/WriteReadData/2026/277574.pdf`
- Path: `documents/official/official-law/2026/egazette-live-cg-dl-e-01112026-277574-candidate-f846b21a4f58.pdf`
- Bytes: **658,880**
- SHA-256: `f846b21a4f580779c1de39251349f63bba19564164b803df6762b25d2af07e46`
- Manifest status: `downloaded`
- Manifest first-page flag: `true`

The current main-branch LFS pointer was fetched and its OID and size match the manifest exactly. The manifest's first-page identity flag is recorded, but its title still says the full instrument identity is pending. The current run did not re-fetch and parse the PDF payload, so no instrument-level title or legal classification was normalized. No duplicate queue candidate was created.

### eGazette

Actions #672 reached the official listing with strict TLS, parsed five rows and found three relevant rows; all were already represented in the queue. No new candidate was added. Listing access is not binary-media verification.

### GST Council

The official [press-release index](https://www.gstcouncil.gov.in/press-release) still shows the 57th GST Council meeting recommendations dated 8 October as the latest visible recommendations. Related FAQs remain nonbinding explanatory guidance. No new release was identified.

### Supreme Court

The official [All Updates page](https://www.sci.gov.in/all-updates/) shows 4 November listing/oral-mentioning notices. The official homepage currently shows no records under Judgments and Orders. No new substantive tax judgment or direct judgment PDF was verified.

### Delhi High Court — future customs judgment lead

The official [4 November pronouncement list](https://delhihighcourt.nic.in/files/2026-11/announcements/j_04112026.pdf) is a 15-page schedule. It lists 22 CUSAA matters:

- CUSAA 92/2025
- CUSAA 93/2025
- CUSAA 94/2025
- CUSAA 95/2025
- CUSAA 96/2025
- CUSAA 97/2025
- CUSAA 98/2025
- CUSAA 99/2025
- CUSAA 100/2025
- CUSAA 101/2025
- CUSAA 102/2025
- CUSAA 106/2025
- CUSAA 107/2025
- CUSAA 109/2025
- CUSAA 112/2025
- CUSAA 113/2025
- CUSAA 115/2025
- CUSAA 122/2025
- CUSAA 123/2025
- CUSAA 124/2025
- CUSAA 125/2025
- CUSAA 127/2025

The matters are shown before Court No. 06, Division Bench-II, Justice Anil Kshetrapal and Justice Shail Jain, for 14:30 IST on 4 November 2026. They are Commissioner of Customs (Export) appeals against exporters. **This is not the judgment text and the listed time had not yet arrived at this checkpoint.** The cases are recorded as a watchlist only. Recheck the official Judgments/Daily Orders pages after the listed pronouncement time and queue only actual substantive orders with verified identity and official PDF media.

### ITAT, CESTAT and GSTAT

- [ITAT](https://itat.gov.in/) displays 4 November cause/revised lists and 3–4 November pronouncement lists. No substantive judgment/order body was verified; cause and pronouncement lists are not archived as judgments.
- CESTAT case-law search remains CAPTCHA-gated. No bypass was attempted.
- Four GSTAT public listing pages failed strict TLS certificate verification in Actions #672. The separate [GSTAT e-Filing portal](https://www.efiling.gstat.gov.in/mainPage.drt) Orders/Judgement route timed out; no individual order URL was resolved.

### DGTR, India Code and treaties

- Three DGTR catalogue nodes timed out. The existing PUC/PCN candidate remains queued but is skipped because the DGTR website policy requires prior email permission before reproduction; direct linking is not a reproduction grant.
- No new India Code historical candidates were added in this window. The four original-as-enacted GST Act candidates added in the previous run remain metadata-only, without verified original Gazette binaries or reuse permission.
- No new DTAA/TIEA/MoU protocol was found. The MEA treaty catalogue freshness limitation remains.

## Actions and media verification

### Latest workflow run inspected

[Actions #672](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41747946611) — **manual `workflow_dispatch`**, not scheduled. It completed successfully at 00:38:30 UTC.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 262 |
| Per-item retry-cooldown skips | 9 |
| Existing priority LFS PDFs reverified | 30 |
| Existing payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |
| Portal pages checked | 40 |
| Portal index failures | 7 |

The 34,807,855 bytes are **existing payloads reverified**, not new uploads. The seven portal index failures were four GSTAT certificate-verification failures and three DGTR timeouts. The legacy `www.incometaxindia.gov.in` headless API was not checked because its 11x-HTTP-403 cooldown remains active until 20:29:16 UTC.

The latest confirmed scheduled Actions run remains [#671](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41743501242), created at 00:00:14 UTC and completed at 00:03:36 UTC. It also made zero download attempts and added zero new media.

### Protected notifications

Both protected records remain downloaded. Their current main-branch LFS pointers match manifest SHA-256 and size, and Actions #672 reverified the actual PDF payloads and first-page identities:

| Document | Bytes | SHA-256 |
|---|---:|---|
| Notification 121/2026 | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3 of 2026 | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |

Neither was requeued.

Notification 139/2026 remains queued, not archived. Its previously verified standalone binary is 320,031 bytes with SHA-256 `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`, but no repository LFS pointer or manifest archive record exists.

## Live repository snapshot

| Metric | Live value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Unique queue candidates | 332 |
| Duplicate queue IDs | 0 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 116 |
| Manifest PDF paths present in tree | 2,693 |
| Missing manifest PDF paths | 0 |

The recursive main tree contains 4,092 entries, is not truncated, and contains 2,713 PDF paths. Twenty additional sample PDFs are outside the manifest-indexed archive records (16 synthetic fixtures and four official instructional samples).

The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. Manifest-declared bytes and LFS pointer sizes are not a substitute for a full payload hash audit.

### Live blob SHAs at run start

| Path | Blob SHA |
|---|---|
| `research/download-queue.json` | `2d224c3141b143bd95280162a67af86a1104111c` |
| `research/download-manifest.json` | `7f252932418c5af2e16a471543f147bc72918c29` |
| `research/source-registry.json` | `6ea7d6553dff064a7a7a0e799bc4669d5ee773e9` |
| `research/LATEST.md` | `18829cba29584ba2a39c65c1deaafa24ac297a66` |
| `research/COVERAGE.md` | `dc6e01c40c1ca1c42554bd5ff4f37bbd5343585e` |
| `research/backfill-plan.md` | `41765ef0d4f6e4769bc0e713f35acc89066423ce` |
| `.github/workflows/ingest-official-pdfs.yml` | `a22d9ce90950876d916e6e5de9695d65ccb3a2fa` |

The queue was enriched without adding a new ID. The manifest, PDF binaries and LFS objects were not changed.

## Historical coverage priorities

No historical candidates were added this window. The four original-as-enacted GST Act records from the previous run remain metadata-only. Highest-value outstanding gaps remain:

1. Original/as-enacted Income-tax Act 1961 and full amendment/commencement history.
2. Income-tax Act 2025 original text and amendment history.
3. Income-tax Rules 1962 and 2026, including amending notifications and corrigenda.
4. Year-wise Finance Acts, Bills and memoranda, especially original 2010–2014 texts.
5. CGST, IGST, UTGST and Compensation Acts, Rules and post-2017 CBIC instruments.
6. DTAA/TIEA/MoU texts and protocols.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive SC, High Court, ITAT, CESTAT and GSTAT judgments/orders.

Coverage remains incomplete. `research/COVERAGE.md` and `research/backfill-plan.md` were read against the live counts; no new historical candidate or catalogue reconciliation justified changing them in this run, so they remain unchanged.

## Scheduler health

The separate NeuroTrom hourly automation was privately checked and remains **enabled**, hourly, with no end date. Its current execution was in progress at the checkpoint.

The repository workflow YAML still declares `21 * * * *` UTC. Latest scheduled Actions event: #671 at 00:00:14 UTC. #672 at 00:35:19 UTC was manual. No 00:21 UTC scheduled event appears in the latest run list. The repository workflow enabled-state API flag remains unverified; uninterrupted hourly GitHub Actions execution is not claimed.

## Final status

No new primary-verified tax-law publication, substantive judgment, PDF binary or LFS bytes were added. The useful changes in this checkpoint are the official CBIC portal URL lead (still unverified and rights-held), reconciliation of the Gazette 277574 secondary lead to an existing manifest/LFS record, and a 22-case Delhi High Court customs pronouncement watchlist for follow-up after 14:30 IST. Queue count remains 332; manifest remains 2,704 records and 1,814,974,366 declared bytes. Historical coverage and full LFS payload reconciliation remain incomplete.
