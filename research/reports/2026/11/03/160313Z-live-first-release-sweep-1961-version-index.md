# Live-first official-release sweep and Income-tax Act 1961 version-index review

**Checked:** 3 November 2026, 21:33:13 IST (2026-11-03T16:03:13Z)  
**Discovery window:** 2026-11-03T15:06:40Z–2026-11-03T16:03:13Z  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, branch `main`

## Executive delta

- New primary-verified tax-law instruments: **0**.
- New current-release queue IDs: **0**.
- New historical queue IDs: **0**.
- Existing historical candidates enriched: **2** (Act 43/1961 research records only).
- New verified raw PDF binaries: **0**.
- Actual new LFS bytes: **0**.
- Download attempts by this orchestration: **0**; failures: **0**.
- Queue: **328 records, 328 unique IDs, 0 duplicates**.
- Manifest: **2,704 records, 2,703 downloaded, 1 pending; 1,814,974,366 manifest-declared bytes**.
- `research/download-manifest.json` was not modified.

No current publication was silently treated as archived. Web-rendered PDF/HTML text and catalogue labels are discovery evidence only, not raw PDF media verification.

## 1. New-release discovery

### Income Tax Department / CBDT

The official e-Filing Latest News page still shows CBDT Notification 139/2026, G.S.R. 961(E), Gazette date 30-Oct-2026, listed on 03-Nov. It is already queued as `incometax-notification-no-139-2026-4b14f8d1`; it was not requeued.

The linked official PDF identifies the Income-tax (Eighth Amendment) Rules, 2026, Rule 189A and Form 112A. The rules commence on Gazette publication, 30-Oct-2026. The candidate remains **queued, not archived**. Its last attempt was 03-Nov 09:23:34 UTC; the collector's 24-hour retry policy records next eligibility at 04-Nov 09:23:34 UTC.

Sources: [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) · [Notification 139/2026 PDF](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf).

The legacy `www.incometaxindia.gov.in` headless API was not retried: its existing 11-HTTP-403 manual cooldown remains in force through 03-Nov 20:15:24 UTC. The separate `www.incometax.gov.in` e-Filing pages were accessible to the Actions crawler.

### eGazette

The latest indexed 03-Nov extraordinary entries include:
- Gazette 277609 — Ministry of Railways.
- Gazette 277608 — Ministry of Petroleum and Natural Gas.
- Gazette 277607 — Ministry of Health and Family Welfare, draft Drugs Rules material.

The visible 02-Nov Ministry of Finance entry, Gazette 277591, is a government-security auction, not a tax instrument. The latest weekly issue 277581 is dated 24-Oct and published 02-Nov; the official catalogue labels it 1.82 MB and says it contains multiple ministries/subjects. It remains an existing issue-level scope-review candidate. No constituent tax instrument, direct binary URL, first-page identity or actual bytes were verified.

Sources: [eGazette home/recent uploads](https://egazette.gov.in/) · [Recent Gazette uploads](https://egazette.gov.in/).

**Runner-side result:** Actions #662's eGazette live step succeeded with strict TLS, parsed 5 official listing rows, found 3 relevant rows, added 0 candidates and skipped 3 already queued. It recorded the official session URL as the final listing URL. This is a successful index check, not proof of a new PDF download.

### CBIC / GST Council

Actions #662 accessed the CBIC-GST homepage, sitemap, courier advisory and news indexes with zero new candidates. Direct CBIC Tax Information Portal retrieval has timed out in prior runner checks.

The official consolidated CGST Act section 34 still states that the Finance Act 2026 section 154 insertion is “yet to be notified”. The secondary Notification 03/2026-Central Tax lead remains unresolved; no commencement date is inferred.

The GST Council's 57th-meeting recommendations dated 08-Oct-2026 remain the latest visible press-release material. Recommendations and FAQs are not treated as operative law unless implemented through the relevant notification/rule/order.

Sources: [CBIC-GST](https://cbic-gst.gov.in/) · [GST Council press releases](https://gstcouncil.gov.in/press-release).

### DGTR and courts/tribunals

The 02-Nov Copolymer Polyol PUC/PCN communication (File 6/66/2026-DGTR; SETU AD/OI/067/2026) is already queued. It is a procedural trade-remedy communication, not a duty-imposing notification. DGTR's website policy requires prior permission for reproduction; no binary was copied.

No new substantive tax judgment/order was verified:
- Delhi High Court 03-Nov pronouncement and supplementary schedules were inspected; they are listing documents, not tax judgments.
- The Chetan Sabharwal v. ACIT Supreme Court candidate (official listing dated 28-Oct) remains queued. The official viewer still exposes a loading HTML shell, not a direct PDF.
- ITAT current cause/pronouncement lists are not individual order bodies.
- GSTAT runner pages produced strict-TLS certificate failures.
- CESTAT/eSCR search remains CAPTCHA-gated; no bypass was attempted.

Sources: [DGTR](https://dgtr.gov.in/en) · [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/) · [Delhi High Court announcements](https://delhihighcourt.nic.in/web/announcements) · [ITAT](https://itat.gov.in/) · [GSTAT](https://www.gstat.gov.in/).

## 2. Historical source review — Income-tax Act 1961

The Income Tax Department host exposes Section 1 HTML pages with version labels for 1963, 1971, 1980, 1997, 2007, 2009, 2013, 2018 and 2024. The first seven pages explicitly credit Taxmann Publications Pvt. Ltd.; the 2018 and 2024 pages show the Department copyright footer.

These are **Section 1 extracts only**, not complete Act texts. The older pages are third-party-authored content hosted on an official ITD domain. They are not treated as primary Gazette copies, are not reproduced, and are not used to close the original-as-enacted gap.

| Label shown by the page | URL | Treatment |
|---|---|---|
| 1963 — Finance Act, 1963 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-54) | Taxmann-copyrighted extract; discovery lead only |
| 1971 — Finance (No. 2) Act, 1971 and Taxation Laws (Amendment) Act, 1970 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-46) | Taxmann-copyrighted extract; discovery lead only |
| 1980 — Finance Act, 1980 and Finance (No. 2) Act, 1980 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-37) | Taxmann-copyrighted extract; discovery lead only |
| 1997 — Finance Act, 1997 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-22) | Taxmann-copyrighted extract; discovery lead only |
| 2007 — Finance Act, 2007 and Taxation Laws (Amendment) Act, 2006 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-20) | Taxmann-copyrighted extract; discovery lead only |
| 2009 — Finance (No. 2) Act, 2009 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-2) | Taxmann-copyrighted extract; discovery lead only |
| 2013 — Finance Act, 2013 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-14) | Taxmann-copyrighted extract; discovery lead only |
| 2018 — Finance Act, 2018 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-67) | Department-hosted Section 1 HTML only |
| 2024 — Finance Act, 2024 and Finance (No. 2) Act, 2024 | [Section 1](https://www.incometaxindia.gov.in/w/section-1-64) | Department-hosted Section 1 HTML only |

The two existing queue candidates were updated with these leads and explicit scope/copyright caveats. No new queue ID, PDF URL, permission grant, binary or LFS pointer was created.

### Full Act versions already represented in the manifest

The live manifest already contains:
- Income-tax Act, 1961 as amended by Finance Act 2026 — 6,212,350 declared bytes; SHA-256 `ecdd7ea6ef58415848a0bca8f88854c23f52dcb830e9ce7eb42b4520f30db2fc`.
- Original Income-tax Act, 2025 (Act 30 of 2025), Gazette Part II, Section 1 — 6,428,678 declared bytes; SHA-256 `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c`.
- Income-tax Act, 2025 as amended by Finance Act 2026 — 3,299,341 declared bytes; SHA-256 `d54a0ed6a91673d1a4fbcef9b5e472c3efe441139fae38f85a5a0c5b2cfc998b`.

For each, the live 132-byte Git LFS pointer's OID and size match the manifest hash/byte count. The actual payloads were not independently re-fetched in this checkpoint. The original as-enacted Income-tax Act, 1961 remains missing.

## 3. Live archive and tree reconciliation

| Metric | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDF records | 2,692 |
| Manifest-declared total bytes | 1,814,974,366 |
| Downloaded-record declared bytes | 1,814,152,498 |
| Queue records / unique IDs | 328 / 328 |
| Queue duplicate IDs | 0 |
| Queue candidates with PDF URLs | 216 |
| Queue candidates without PDF URLs | 112 |
| Main tree entries | 4,083 |
| PDF paths in tree | 2,713 |
| Manifest PDF paths missing from tree | 0 |
| Extra sample/fixture PDFs | 20 |

The single pending manifest identity review remains Gazette 277401 (Titanium Dioxide). The manifest was not modified.

The last full LFS integrity snapshot reports 2,490 tracked objects, 80 payload hashes checked, and 278 archived-but-unindexed documents. Full payload hash reconciliation remains incomplete.

## 4. Actions and source health

[Actions #662](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41645737887) was a **manual** `workflow_dispatch`, not a scheduled run.

| Metric | Actual result |
|---|---:|
| Download attempts | 0 |
| Failed attempts | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 258 |
| Per-item retry-cooldown skips | 9 |
| Existing priority PDFs verified | 30 |
| Existing priority payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The 34,807,855 bytes are existing media reverified, not new uploads. The portal crawler checked 40 pages, recorded 7 index failures (4 GSTAT certificate failures and 3 DGTR catalogue timeouts), and skipped one legacy Income Tax headless API request under its manual cooldown. The ingester's own manual-cooldown counter was 0; these are separate step-level counters.

[Last observed scheduled run #660](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41623983732) completed at 11:04:38Z. The workflow YAML still declares `21 * * * *` UTC. The repository workflow enabled-state API flag was not directly verified. The separate hourly automation remains enabled without an end date.

Notification 121/2026 (421,278 bytes) and DGIT(Systems) Notification 3/2026 (929,515 bytes) remain downloaded, were not requeued, and their actual payloads/first pages were reverified by Actions #662. Their LFS pointer OIDs/sizes match the manifest.

## 5. Repository changes in this checkpoint

- `research/download-queue.json`: enriched two existing Act 43/1961 candidates with Section 1 extract leads and explicit copyright/scope classification; 328 unique IDs unchanged.
- `research/LATEST.md`: added this 21:33 IST checkpoint.
- `research/COVERAGE.md`: refreshed live counts and historical/source blockers.
- `research/backfill-plan.md`: reconciled Act 1961/2025 versions and remaining original-1961 gap.
- `research/download-manifest.json`: unchanged.
- `.github/workflows/ingest-official-pdfs.yml`: unchanged.
- PDF binaries and LFS objects: unchanged.

Live blob SHAs at run start: queue `8993a4686f9414f2d26b737a8166c7b35a7cb728`; manifest `6636055bcb394b1ba976ad4dc17a2f04d58b8aa7`; source registry `b9c5d77b21cdeddbd3e47948baaeab4d916403db`; LATEST `90fc533af0f0aaeccfccd7dca7e5b9dc8f6b3da0`; COVERAGE `94898e03967883fa9640e37fc0dd224c4d81e4a8`; backfill plan `d6c69b26ea5522922ba7eda28a34c28cd4796094`; workflow `a22d9ce90950876d916e6e5de9695d65ccb3a2fa`.

Main at run start: `3fe420185761bf2e4b25476bc381dfab39545ec2`; tree: `05b7958412b6bd4ab0848b482bc56b9d86a2b39f`. Queue commit: `3ed9cb00440b0d23e194253c6caf910b1e38580b`; LATEST commit: `42adc69c13ba7d7c80f6f8f30a9dc4eecbfaa9fc`; COVERAGE commit: `f6090a9a16676e3022de9da7af4674959c67f6ac`; backfill-plan commit: `1ad8899b149ef45ff9e5bbc0ad1bebc436aa68df`.

**Conclusion:** no new tax-law PDF was ingested. New-release monitoring remained first. The historical workstream gained a more accurate, non-archival map of partial Act 43/1961 Section 1 extracts without misclassifying third-party content as official full texts. The original as-enacted 1961 Act and the subject/year backfill remain open.
