# Live-first GSTAT BharatKosh discovery and post-pronouncement audit

**Checked:** 2026-11-04T09:07:54Z (2026-11-04 14:37:54 IST)  
**Previous successful source checkpoint:** 2026-11-04T06:04:36Z  
**Main at start:** eb699f4514a7b7629067c49531705506673b41ed  
**Tree at start:** 8433c92c3a4e1e1762298b9936e768dde960e614  
**Queue blob before:** c0d8e282458b4411f76295f45c4cc79ec60bc948  
**Manifest blob:** 872e65537bf41ea0719bb1d6f78401892128299c

## 1. Official publication discovery

One new official GSTAT administrative/procedural listing was identified:

- Title: Circular regarding payments on BharatKosh.
- Official Latest Updates index: https://www.gstat.gov.in/Whats-new
- Official detail URL: https://gstat.gov.in/whats-new/36
- Index/detail listing date: 04-11-2026.
- Official homepage tile date: 03-Nov-2026.
- Description: “In exercise of the power conferred upon the President GSTAT Circular regarding payments on BharatKosh”.
- Instrument/circular number: unresolved.
- Actual issue/publication date: unresolved.
- Effective date: unresolved.
- Attachment URL and PDF binary: unresolved.
- First-page identity: not checked.
- Reproduction terms: not resolved.
- Archive status: metadata-only; not archived.

The index/detail date and homepage tile discrepancy is retained explicitly. The listing is not classified as a statutory rule, tax amendment or substantive tribunal order. One unique metadata-only queue candidate was added; no direct PDF URL was invented.

Other official source checks:
- Income Tax Department Latest News remains dated through 03-Nov; Notification 139/2026 (G.S.R. 961(E), 30-Oct) remains queued and not archived. Its next eligible retry is 09:23:34Z, after this checkpoint.
- CBIC Tax Information Portal latest dated batch remains 28-Oct; direct retrieval timed out and the latest runner log records a strict-TLS failure/cooldown.
- eGazette latest visible 03-Nov extraordinary entry found concerns Railways, outside tax scope. Actions #675 skipped eGazette under a timeout cooldown through 08:35:47Z; that cooldown had expired by this check.
- GST Council 57th-meeting recommendations dated 08-Oct remain latest; recommendations/FAQs are nonbinding until implemented.
- Supreme Court 04-Nov updates are procedural; no substantive tax judgment body identified.
- ITAT 04-Nov cause/revised and 03–04 Nov pronouncement lists are schedules, not judgment bodies.
- CESTAT display board is accessible; case-law search remains CAPTCHA-gated.
- DGTR's three catalogue-node timeouts remain the latest recorded runner-side failures.
- No new DTAA/TIEA/MoU protocol identified; MEA catalogue freshness/HTTP 403 remains a limitation.

## 2. Delhi High Court post-pronouncement check

Official Latest Pronouncement index: https://delhihighcourt.nic.in/web/announcements  
Main 04-Nov list: https://delhihighcourt.nic.in/files/2026-11/announcements/j_04112026.pdf

The 15-page, 954.91 KB PDF is a pronouncement schedule. It lists 22 customs appeals (CUSAA 92/2025, 93/2025, 94/2025, 95/2025, 96/2025, 97/2025, 98/2025, 99/2025, 100/2025, 101/2025, 102/2025, 106/2025, 107/2025, 109/2025, 112/2025, 113/2025, 115/2025, 122/2025, 123/2025, 124/2025, 125/2025 and 127/2025) in Court No. 06 for 14:30.

After 14:30, targeted exact-case searches for CUSAA 92/2025, 93/2025, 127/2025 and G.D. Manglam Exim did not surface individual judgment PDFs. This does not prove that no decision was pronounced; case-specific official publication remains unverified. The list itself is not a judgment body and was not queued or archived as one.

DHC systematic judgment-media collection remains on hold pending written permission or documented legal review under:
- https://delhihighcourt.nic.in/web/term-conditions
- https://delhihighcourt.nic.in/web/copyright-policy

## 3. Live repository reconciliation

| Measure | Value |
|---|---:|
| Manifest records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| Manifest-declared bytes | 1,814,974,366 |
| PDF records / downloaded PDF records | 2,693 / 2,692 |
| Queue candidates before / after | 333 / 334 |
| Unique IDs after | 334 |
| Duplicate IDs | 0 |
| Candidates with / without PDF URLs | 220 / 114 |
| Queue UTF-8 serialized bytes | 1,214,415 |
| Recursive tree entries | 4,102 (untruncated) |
| PDF paths in tree | 2713 |
| Manifest PDF paths present / missing | 2693 / 0 |

The live queue had 333 distinct IDs but unique_candidate_count was stale at 332. It is corrected to 334 after adding the GSTAT metadata-only candidate. queue_count is also 334; there are zero duplicate IDs. The UTF-8 byte count includes the trailing newline.

The manifest byte total was independently recomputed as the sum of each record's declared bytes field. The manifest itself was not modified. Its one pending record remains Gazette 277401 (Titanium Dioxide), awaiting identity verification.

The last full LFS audit remains incomplete: 2,490 tracked objects, 80 payload hashes checked and 278 archived-but-unindexed documents. No full payload hash reconciliation is claimed.

## 4. Actions and media verification

[Actions #675 — scheduled ingestion](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41786660926)

The decoded job log and job steps were inspected. The workflow concluded successfully, but:
- Download attempts: 0.
- Download failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 262.
- Source cooldown skips: 8 (eGazette and legacy Income Tax hosts).
- Per-item retry cooldown skips: 1 (www.incometax.gov.in).
- Existing priority PDFs verified: 30.
- Existing priority payload bytes reverified: 34,807,855.
- Priority media failures: 0.

The 34,807,855 bytes are existing media reverified, not new uploads. The post-run manifest summary at 06:49:20Z independently records zero attempts, zero new files, zero downloaded/archived bytes and zero failures; its queue snapshot had 332 entries before the later queue update.

## 5. Protected notifications

Both protected records remain downloaded. Their live manifest SHA-256 values match their LFS pointer OIDs, and pointer files are 131 bytes each:

| Document | Payload bytes | SHA-256 | Pointer result |
|---|---:|---|---|
| Notification 121/2026 | 421,278 | 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f | OID and size match |
| DGIT(Systems) Notification 3/2026 | 929,515 | 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15 | OID and size match |

Actions #675's 30-object priority audit reverified existing media, including the protected priority set. Neither document was requeued.

Notification 139/2026 remains queued and not archived. Its previously verified standalone binary is 320,031 bytes, SHA-256 0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a. No manifest archive record or LFS pointer exists. Its next eligible retry is 09:23:34Z (14:53:34 IST); no premature attempt was made.

## 6. Historical gaps

Highest-value unresolved catalogues:
1. Original/as-enacted Income-tax Act 1961 and amendment history.
2. Income-tax Act 2025 and Income-tax Rules (1962/2026).
3. Complete Finance Acts, Bills and memoranda by year, especially 2010–2014.
4. Original CGST, IGST, UTGST and GST Compensation Acts and amendment histories.
5. CBIC notifications, circulars, orders, forms, schemas and validation rules.
6. DTAA/TIEA/protocols and treaty amendments.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders.

No historical candidate was added in this interval. Historical coverage remains incomplete.

## 7. Scheduler

The live workflow YAML still declares 21 * * * * UTC. Latest observed schedule-triggered run is #675 (06:36:34Z–06:41:56Z); latest manual run is #674. No later schedule-triggered run appears in the latest 100-run listing as of 09:07:54Z. The workflow enabled-state API flag was not directly readable. The separate NeuroTrom hourly automation was privately verified enabled, recurring hourly, with no end date.

## 8. Repository write scope

Only these metadata/research files are changed by this checkpoint:
- research/download-queue.json
- research/source-registry.json
- research/LATEST.md
- research/COVERAGE.md
- research/backfill-plan.md
- this report.

Unchanged: research/download-manifest.json, all PDF binaries, all LFS objects and .github/workflows/ingest-official-pdfs.yml. No new PDF is marked archived; no LFS pointer or payload is created.
