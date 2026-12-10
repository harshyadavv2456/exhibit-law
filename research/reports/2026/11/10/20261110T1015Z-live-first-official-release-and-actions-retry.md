# Live-first official release sweep and Actions retry — 10 November 2026, 15:45 IST (10:15 UTC)

## Result

- New unrepresented official tax-law publications since the 13:05 IST checkpoint: **0**.
- New queue IDs: **0**; new substantive tax judgment/order bodies: **0**; new dated guidance candidates: **0**.
- New verified PDF binaries: **0**; actual LFS payload bytes added: **0**.
- Historical candidates added / new official historical PDF URLs resolved: **0 / 0**.
- The 09-Nov DGTR Aluminium Extrusion Profiles initiation and Clavulanic Acid procedural extension remain represented. The SETU catalogue also displayed a row dated **12-Nov-2026**; it is future-dated relative to this check and was not treated as a published release.
- Income Tax e-Filing still shows Notification 141/2026 (06-Nov) and Notification 139/2026 (03-Nov) as the latest dated entries. Both are already manifest-downloaded. Notification 141 has a first-page identity flag; Notification 139 has structured media verification. The 27-Oct Seventh Amendment Rules item remains a proposal, not enacted law.
- ITAT's official notice-board direct open timed out; no 10-Nov individual order body was verified. The existing 09-Nov pronouncement lists remain index-level discovery records, not decision bodies. The Supreme Court's 29-Oct Preeti Bansal order appeared as uploaded on 10-Nov, but the viewer remained a loading shell and no tax nexus was established. Arjun Flour Mills (2026 INSC 1192, 04-Nov) is already queued; its official PDF binary remains unresolved.

## Official source checks

| Official source | Result in this pass |
|---|---|
| Income Tax e-Filing | Latest News page responded; 141/2026 and 139/2026 already represented and downloaded. FADS Form 1/Form 3 guidance pages responded, but no new dated PDF release or direct Form 3 manual PDF was resolved. |
| CBIC-GST | Homepage/What's New responded; visible HSNS instruments and advisories are already represented. |
| CBIC Tax Information Portal | Search surface still shows the 28-Oct-2026 10/2026-Central Tax (Rate) batch. Direct page/binary and runner reachability were not verified; prior issuer-chain TLS failure/502 remains. |
| GST Council | 57th Meeting recommendations dated 08-Oct-2026 remain the latest substantive release found; recommendations/FAQs are nonbinding pending operative instruments. |
| DGTR / SETU | 09-Nov items are already queued; 08-Nov items are represented. A 12-Nov row is future-dated and was not queued. |
| eGazette | No 10-Nov tax-specific instrument identity was verified. Prior direct-fetch timeout and runner `SSL: CERTIFICATE_VERIFY_FAILED` remain; TLS was not bypassed. |
| Supreme Court | No new tax decision body verified. The Preeti Bansal viewer did not expose the order body; Arjun Flour Mills is already queued, with no official PDF binary resolved. |
| High Courts / ITAT | Bombay High Court's official unified-search page responded, but no official PDF was resolved for a possible 04-Nov tax appeal lead. ITAT's 10-Nov results were administrative listings only. |
| CESTAT / GSTAT | CESTAT remains CAPTCHA-gated; GSTAT has a prior strict-TLS certificate-chain failure. No bypass and no current runner test. |
| India Code / MEA | India Code catalogue surfaces responded (statistics page last updated 18-Aug-2026); MEA treaty database reports last update 10-Mar-2025. No new Act or tax treaty surfaced. |

A third-party index surfaced a possible 04-Nov Bombay High Court income-tax appeal, but it was **not** used as archive evidence or queued: the official court search did not yield a matching PDF in this pass.

## Live repository snapshot

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`.
- Main commit at run start: `a4e4858ea21123ae897dbb679acdae3f3230cce3`; commit tree: `f8a05a277825f8b6ebfd1a3a71c0787753df2c0a`; recursive tree: **4291 entries**, not truncated.
- Live blob SHAs at run start:
  - `research/download-queue.json`: `538b63619d02acad092b2c33b441986740ddc7b0`
  - `research/download-manifest.json`: `2200b56603c154c656d88e73bfa14e62b32949a6`
  - `research/source-registry.json`: `ec84b1d4cbc90617ccb690099646ed13edce3351`
  - `research/LATEST.md`: `9ac6592a4c5b3304365eb469611202cf8d38ac57`
  - `research/COVERAGE.md`: `1abc700d679e1994e7c49a61c3b753796daf3c66`
  - `research/backfill-plan.md`: `667c4dda7aa86a7e25e53df30eae76f232e450ca`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`

### Queue

- **888 records / 888 unique IDs / 0 duplicate IDs / 0 blank IDs**.
- **338 direct PDF URLs**, **58 candidate-URL records** (53 candidate-only), **496 with neither URL type**.
- Queue and manifest document records are unchanged versus the 07:17 UTC live checkpoint; this pass added no candidate.

### Manifest and media

- **2708 manifest records**: 2707 status `downloaded`, 1 `pending_identity_verification`; **2697 PDF-path records**.
- Manifest-declared bytes: **1,816,515,074 total**, **1,811,249,274 across PDF paths**.
- Structured `media_verification.status=verified`: **33 records / 36,369,157 actual bytes**. The remaining **2664** PDF-path records lack a structured verified-media record; this is not a full payload rehash.
- Current tree crosswalk: **2718 PDF paths**; **2430 manifest-tracked LFS pointer texts** (318,499 pointer-text bytes; each pointer is metadata, not the PDF payload); manifest-declared LFS payload sizes total **1,553,106,091 bytes**; **267 ordinary-Git PDF blobs / 258,143,183 bytes**.
- All manifest PDF paths exist in the tree (0 missing). **21 PDF paths are not in the manifest**: one Finance Act 2025 LFS pointer and 20 sample/e-tutorial/synthetic fixtures. The Finance Act 2025 pointer is not counted as archived.
- The one pending manifest record remains `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` — Titanium Dioxide ADD, **821,868 bytes**, identity pending. Its presence is not a verified archive claim.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded`, structured-media-verified, and were not requeued:
  - `income-tax-notification-121-2026-fifth-amendment-rules`: 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer OID/size were checked against the live manifest; structured verification dated 2026-11-01T23:17:11Z.
  - `dgit-systems-notification-3-2026-form-98-registration`: 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer OID/size were checked against the live manifest; structured verification dated 2026-11-01T23:17:11Z.
- No manifest media record or PDF pointer was changed in this pass. The manifest's last collector summary (09:46:48 UTC) records 0 attempts, 0 new files, 0 downloaded/archived bytes, 0 downloader failures, 764 permission skips and 15 per-item cooldown skips. The legacy `www.incometaxindia.gov.in` manual cooldown remains until **18:38:49 UTC**; the per-item skips include `egazette.gov.in` and `www.naa.gov.in`.

## Actions workflow

- Retried scheduled workflow run **#914, attempt 3**: [run details](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42757261042).
- Job `129765805819` completed with failure before visible steps: **0 steps**; log retrieval returned **404 BlobNotFound**. Collector execution did not start; downloader attempts/failures attributable to this attempt are **0 / 0**. The runner-startup cause is not exposed by available metadata.
- The workflow YAML still declares hourly cron `21 * * * *` UTC and runs live-source discovery before queue processing. The collector code uses a strict TLS context (`CERT_REQUIRED`, hostname checking), source cooldowns, first-page identity checks, PDF signature, final URL, byte count, SHA-256 and LFS-pointer matching; no TLS-verification bypass was found.
- The separate hourly task remains enabled; no scheduling changes were made.

## Highest-value historical gaps

1. Original as-enacted Income-tax Act 1961 and its complete amendment/commencement history.
2. Income-tax Act 2025 commencement, amendments and version history; the unmanifested Finance Act 2025 pointer still needs a verified binary audit.
3. Finance Acts/Bills/memoranda by year, especially 2009–2014.
4. Complete Income-tax Rules 1962 and 2026, amending notifications, corrigenda, annual forms, instructions, FAQs, schemas and validation rules.
5. Original GST Acts and post-2017 amendments; full CBIC notifications, circulars, orders and forms.
6. DTAA/TIEA/MoU texts and protocols, with effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; indexes, cause lists and journal catalogues are not decisions.
8. Full PDF/LFS payload audit: real binary, `%PDF-` signature, first-page identity, official source/final URL, actual byte count and SHA-256 for each archived item.

Coverage remains **incomplete**. No completeness claim is made.
