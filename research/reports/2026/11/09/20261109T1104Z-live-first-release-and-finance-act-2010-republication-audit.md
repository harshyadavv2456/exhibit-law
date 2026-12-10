# Live-first official tax-law release and historical source audit — 9 November 2026, 11:04 UTC (16:34 IST)

Evidence collection continued through 11:04 UTC. This report separates live publication discovery, repository metadata, Git LFS pointer evidence, and actual Actions execution.

## 1. Live repository state

- Current `main` commit: `93ad54e1da4d9ab46930af39897b7152c6d87581` (2026-11-09 10:32:17 UTC), message: `Autopilot: refresh source archive and model results`.
- Current recursive Git tree: SHA `93ad54e1da4d9ab46930af39897b7152c6d87581`, **4,272 entries**, not truncated.
- Current live blob SHAs:
  - `research/download-queue.json`: `b77d91577d043d2745f5db5b91ec50e3460b9a9b`
  - `research/download-manifest.json`: `3f389eb1327888cea12e2c3be9ae41f119cf7ae6`
  - `research/source-registry.json`: `6bcf7ab93c499c10a9427a4240f692154a882f37`
  - `research/COVERAGE.md`: `0abb01ab5ff76d82852e69221b6962bf732efe11`
  - `research/backfill-plan.md`: `efee196f02536cd4d6519c06181093e5ce0ce2c4`
  - `research/LATEST.md`: `4e2f950ffc19bc698dd0629e80cb9627736fe580`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`

### Large JSON retrieval limitation

The authenticated connector returned the current queue and manifest blob SHAs and sizes, but returned empty content for the 3,956,133-byte queue and 5,241,666-byte manifest. The 10:08 UTC checkpoint and the 10:32 UTC commit diff were reconciled: the later commit refreshed timestamps and enriched two existing queue records but did not change queue/manifest record counts. **A full current JSON parse is not claimed.** The counters below are carried forward from the last complete checkpoint and confirmed unchanged by the intervening commit diff.

- Queue: **888 records / 888 unique IDs / 0 duplicates**; 338 direct PDF URLs; 58 candidate URLs (53 candidate-only); 497 with no PDF URL; 550 without a direct PDF URL.
- Manifest: **2,708 records**; 2,707 downloaded-status; 1 pending identity verification; 2,697 PDF-path records; 1,816,515,074 total declared bytes; 1,811,249,274 declared PDF-path bytes.
- The latest manifest summary timestamp is 10:29:17 UTC and records zero attempts, zero new files, zero downloaded/archived bytes and zero failures. This is a manifest checkpoint, **not** an Actions execution result.
- The latest portal-discovery summary is timestamped 10:28:41 UTC: 50 pages checked, zero new candidates queued, two existing records enriched, four index failures. The queue count remains 888.

## 2. Live tree and LFS crosswalk

The current full tree contains:

- **2,718 PDF-named paths**.
- **2,451 pointer-sized LFS blobs**, occupying 321,223 bytes as pointer text.
- **267 ordinary Git PDF blobs**, totalling 258,143,183 bytes.
- The 2,718 paths exceed the 2,697 manifest PDF-path count by 21. These remain unmanifested pointer/path reconciliation items; they are not automatically treated as verified documents.

The protected current LFS pointer texts were read directly from the current tree:

- Notification 121/2026: OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026: OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes.

These pointer values match the previously reconciled manifest values. Neither payload was re-downloaded in this run; neither item was requeued.

The unmanifested Finance Act 2025 path is a 132-byte LFS pointer declaring OID `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and payload size 1,280,178 bytes. The payload, first page, and manifest identity remain unverified. Pointer text is not PDF media.

## 3. New-release discovery since the 10:28:41 UTC portal checkpoint

**New confirmed tax-law releases: 0. New queue IDs: 0. New verified PDFs: 0. Actual LFS bytes added: 0.**

- **Income Tax e-Filing:** the latest dated visible items remain Notification 141/2026 (instrument date 4-Nov; portal update 6-Nov; effective 1-Apr-2026), Notification 139/2026 (instrument date 30-Oct; portal update 3-Nov), and the 27-Oct draft Seventh Amendment Rules. The two notifications are already represented; the draft remains a Bill/draft-stage item, not enacted law. FADS Form 3 portal availability is an undated operational update and is not treated as a new statutory instrument.
- **CBIC-GST:** the official homepage and ACES advisory catalogue responded in web research. The visible HSNS series includes Notification 03/2026 and previously listed advisories; no new 9-Nov tax notification/circular was surfaced.
- **ITAT:** the official What's New catalogue's latest upload date is 6-Nov-2026. It lists Mumbai pronouncement material for orders dated 5–6 November and other pronouncement lists, alongside cause lists. No individual order body was verified in this pass; cause lists and pronouncement lists are discovery leads, not judgments.
- **GST Council:** no newer dated release surfaced in this pass; the last recorded substantive material remains the 57th-meeting recommendations/FAQs dated 8-Oct-2026. Recommendations remain nonbinding until implemented by operative instruments.
- **PIB:** the 9-Nov all-releases page displayed no tax/finance release among the returned items. This is a page-level check, not a claim that every department feed was exhaustively enumerated.
- **Supreme Court and High Courts:** the targeted 9-Nov searches surfaced no new substantive tax judgment/order body.
- **eGazette:** no new exact tax instrument with a verified binary and identity was found. The prior Actions-runner certificate failure remains unresolved; no TLS verification was weakened.

Web-side official pages that responded: Income Tax e-Filing, CBIC-GST, ITAT, India Code and PIB. No Actions runner reached a visible step, so **none of these responses establishes runner reachability**.

## 4. Historical backfill lead — Finance Act, 2010

A useful alternate official government publication was located:

- PDF: [Meghalaya Gazette republication of the Finance Act, 2010](https://megpolice.gov.in/sites/default/files/Meghalaya_Finance_Act_2010.pdf)
- The PDF's first page identifies the *Gazette of Meghalaya*, published by authority, Part VII, dated 16-Feb-2012.
- It records a notification dated 14-Oct-2011 stating that Acts passed by Parliament and assented to by the President, already published in the Gazette of India, were republished for general information.
- The entry identifies the Central Finance Act, 2010, Act No. 14 of 2010, with the original Gazette of India citation: Extraordinary No. 18, Part II, Section 1, dated 10-May-2010.
- The document text contains the Finance Act's 87 sections and schedules through the Twelfth Schedule, ending at the Gazette's page 61. It is a **state-Gazette republication for general information**, not the original Gazette of India issue.
- No usable website terms/reproduction permission statement was located for this host. The raw PDF binary, `%PDF-` signature, actual byte count and SHA-256 were not downloaded/verified in this run.

This is a strong official-republication lead for the existing historical candidate `central-finance-act-2010-act-14-2010-original-text-pending`, but it is **not** the original Central Gazette copy. It remains a rights/terms and binary-validation candidate, not an archived document. The large queue blob could not be retrieved as content, so it was not modified and the URL is not claimed as queued.

The official India Code Income-tax Act 1961 PDF remains a consolidated text with amendment footnotes and a verification caveat, not the original as-enacted text. The India Code `noti_cst_act_2010.pdf` result is only a section 78/Central Sales Tax amendment extract, not the complete Finance Act 2010; it must not be used as the complete Act.

## 5. GitHub Actions

Latest inspectable runs:

- [Run #909 — manual dispatch](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42594566160), run ID 42594566160, created 09:35:11 UTC, completed failure at 09:35:17 UTC; job 129083968803 had **zero steps**. Log retrieval returned 404 `BlobNotFound`.
- [Run #908 — attempt 2](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42587435260), completed failure at 09:44:12 UTC; job 129087551631 had zero steps; log retrieval returned 404 `BlobNotFound`.
- [Run #903 — scheduled](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234), completed failure; job 128965575249 had zero steps; log retrieval returned 404 `BlobNotFound`.

The exact GitHub-side failure cause is unavailable because the job logs are missing. Do not label this a source-host failure: no collector code or runner-side source probe executed. No PDF attempts occurred in these jobs.

The workflow YAML still declares `21 * * * *` UTC and its visible step order is discovery-first: strict-TLS eGazette discovery, official portal discovery, Supreme Court discovery, historical queue expansion, then media verification/ingestion. The workflow enabled-state API field was not directly available through the connector. The separate scheduled automation was not changed, paused or cancelled.

## 6. Remaining high-value gaps

1. Original/as-enacted Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 original, amendments, corrigenda and commencement/version history.
3. Complete original Central Finance Acts/Bills/memoranda by year, particularly 2009–2014; the Meghalaya Finance Act 2010 republication needs rights and binary validation.
4. Income-tax Rules 1962/2026, amending notifications and corrigenda.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, Rules and CBIC notification/circular/order series.
6. DTAAs, TIEAs, protocols and MoUs with identity and effective-date verification.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT orders; ITAT pronouncement lists still need case-level order resolution.
8. Older NAA/GSTAT catalogues, Arjun Flour Mills official judgment PDF, and the unmanifested Finance Act 2025 pointer.
9. The 267 ordinary-Git PDF payloads and full LFS payload/hash/first-page audit.

Coverage remains incomplete. No document was marked archived from catalogue metadata or pointer text alone.
