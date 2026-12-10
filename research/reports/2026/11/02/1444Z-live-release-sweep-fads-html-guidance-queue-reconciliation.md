# Live official-release sweep and FADS guidance indexing — 2 November 2026, 14:44 UTC

## Executive result

- Newly published, primary-verified tax-law instruments in the 14:13:33Z–14:44:24Z check window: **0**.
- New statutory/tax-instrument queue IDs: **0**.
- Newly indexed official guidance metadata candidates: **1** (FADS 2026 HTML-only guidance pack; not a newly dated publication).
- New verified PDF binaries: **0**.
- Actual new Git LFS bytes: **0**.
- Download attempts/failures in the latest inspected Actions run #641: **0 / 0**.
- Live manifest remains unchanged at **2,703 records** and **1,814,315,486 declared bytes**.
- Queue after reconciliation: **321 documents, 321 unique document IDs, 0 duplicates**.

This was a metadata/discovery run, not a media-ingestion success.

## 1. Live state fetched before changes

Repository: `harshyadavv2456/NeuroTrom-legal`

Main at run start: `cc1b1db1b0a726f54c387416d680487119b41373`

Recursive tree:
- 4,054 entries.
- 2,712 PDF paths.
- Not truncated.
- 2,692 PDF paths referenced by the live manifest.
- 0 manifest PDF paths missing from the tree.
- 20 extra PDF paths, all under `samples/`; 0 unmanifested non-sample PDFs.

Live blob SHAs at run start:
- Queue: `1d86186f55c9c6788aa51103d415bfb2be389238`
- Manifest: `9b4b1842b44a8d530cd734a63328f72f789ba047`
- Source registry: `156a2e8e5fb65e7183ce8f76448c8bca4c8e2fe5`
- Latest: `1a3918b5375c6a2a3e6c26ccdc194cf887120483`
- Coverage: `45d1cacec35f7ceb686df3373a173fa36425526e`
- Backfill plan: `be71109ecddc9757846a4143e66d23e170f03134`
- Workflow: `c9feda9f9987cef0f1072a9a1d782ad9b58a0c0a`

Manifest last update: `2026-11-02T14:13:33Z`. The manifest was not changed in this run.

## 2. New official publication discovery

No newly dated, primary-verified CBDT, CBIC, Gazette, GST Council, Supreme Court, ITAT, CESTAT or GSTAT tax-law instrument was identified in the check window.

### DGTR candidate already in the live queue

The queue already contains `dgtr-puc-pcn-notification-5-b7b05ae8`, titled as a 2-Nov-2026 PUC/PCN methodology notification concerning Copolymer Polyol imports from China PR.

- Official host and direct PDF URL are recorded in the candidate.
- The exact PDF was not successfully retrieved or identity-checked in this run.
- DGTR's website policy requires prior email permission before reproduction; no permission grant is recorded.
- The earlier Actions runner recorded DGTR page timeouts.
- This item remains pending and was not duplicated or represented as archived.

The official DGTR case page for the underlying Copolymer Polyol investigation identifies file 6/66/2026-DGTR, product Copolymer Polyol of hydroxyl value >=23.5, China PR, SETU case AD/OI/067/2026, and an initiation notification dated 23-Sep-2026. That parent case page does not independently establish the identity or publication date of the queued 2-Nov PUC/PCN file. See [official DGTR case page](https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-imports-copolymer-polyol-hydroxyl-value-235) and [DGTR website policy](https://dgtr.gov.in/en/website-policy).

### eGazette

The official catalogue/search observations include:
- Weekly issue 277581, already queued as a multi-ministry scope-review candidate.
- Weekly issue 277551, already queued.
- Weekly issues 277553, 277554 and 277560, already queued.
- Gazette 277574, Ministry of Finance / Sea Cargo Manifest and Transshipment subject fragment, already queued with exact constituent identity and PDF unresolved.
- Gazette 277575, Rural Development grievance-redressal rules, outside tax-law scope.

No new constituent tax instrument was verified from these issue-level entries. No title, effective date or PDF URL was invented.

Official source: [eGazette](https://egazette.gov.in/).

### CBIC and GST Council

- The latest CBIC portal/index observation remains dated 28-Oct-2026. The 09/2026 and 10/2026 rate-series candidates are already queued; no new primary binary was verified.
- The 57th GST Council meeting is dated 08-Oct-2026. Its recommendations remain nonbinding until implemented through operative notifications/rules/orders.
- No newer dated GST Council release was identified.

Sources: [CBIC-GST](https://cbic-gst.gov.in/) and [GST Council](https://www.gstcouncil.gov.in/).

### Courts and tribunals

- GSTAT's official announcement page records the E-Journal launch on 24-Sep-2026 and says it reports judgments up to 31-Aug-2026. The launch candidate is already queued; the exact journal/index route and individual judgments remain unresolved. [GSTAT announcements](https://gstat.gov.in/announcements).
- ITAT 2-Nov uploads observed in the official index are procedural bench/cause-list material; no individual substantive order PDF was verified. [ITAT](https://itat.gov.in/).
- The Supreme Court latest-orders view returned no new tax-order record in this check. [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/).
- CESTAT case-status metadata is accessible, but the final-order search remains CAPTCHA-gated and commercial reproduction permission is unresolved. No CAPTCHA was bypassed and no secondary copy was used.

## 3. FADS 2026 official guidance pack indexed — HTML only

One metadata-only candidate was added:

`incometax-fads-2026-official-guidance-pack-html`

The official Income Tax e-Filing portal exposes:
- FADS 2026 landing page and FAQ (including ITNS 289).
- Form 1 user manual.
- Payment user manual for ITNS 289.

These are HTML pages. The visible “PDF” icons resolve to SVG icon assets, not PDF attachments. No actual PDF URL was found. The pages do not display a separate publication/revision date; they say “Last reviewed and updated on: current time”. Therefore:
- `publication_date` is blank.
- `effective_date` is blank for the guidance pages.
- `pdf_url` is blank.
- `direct_pdf_binary_verified=false`.
- No PDF archive or LFS claim is made.

The guidance describes the underlying scheme in Chapter IV of the Finance Act, 2026; CBDT Notification 114/2026 (G.S.R. 732(E)) is dated 14-Aug-2026; the scheme commencement date is 16-Aug-2026; the declaration window runs through 31-Dec-2026. These dates belong to the underlying scheme/rules, not to the HTML guidance pages.

The live manifest already contains Notification 114/2026:
- Status: downloaded.
- Actual declared bytes: 1,128,161.
- SHA-256: `420d74bfa5565cde76f9dd7961a1751c00fb4d0d38af3c52d9799dd1a557372d`.
- Existing LFS pointer OID and size match the manifest.
- It was not requeued.

The e-Filing Copyright Policy permits accurate reproduction in true context with prominent source acknowledgement, while excluding third-party intellectual property. The inspected pages appear Department-hosted; embedded/linked assets must be checked separately. No content was copied into the PDF archive. See [official website policies](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies), [FADS landing page](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%20assets%20of%20small%20taxpayers), [payment manual](https://www.incometax.gov.in/iec/foportal/newdownloads/foreign%2520assets%2520of%2520small%2520taxpayers-um), and [Form 1 manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form%201%20of%20fads-um).

The metadata-only queue item will be skipped by the PDF downloader because it has no `pdf_url`. A separate HTML/text indexing lane is needed for this part of the requested scope.

## 4. Queue integrity correction and update

Before the update:
- `documents.length = 320`
- Computed unique `document_id` values = 320
- Duplicate IDs = 0
- Stored `unique_candidate_count = 316` (stale/inaccurate)

After the update:
- Queue documents = **321**
- Computed unique IDs = **321**
- Duplicate IDs = **0**
- Stored `queue_count = 321`
- Stored `unique_candidate_count = 321`
- UTF-8 serialized queue byte count = 1,005,804

The queue update added only the FADS HTML metadata candidate; no statutory instrument or PDF was added. The queue's latest discovery summary now records the 14:13:33Z–14:44:24Z check window and distinguishes newly indexed guidance metadata from newly published law.

Queue update commit: `85f81f2b20b93fb6996813d545afc80315fbf560`

New queue blob SHA: `82933ae2fa5b9ae717dab6e4f4ea54eea10f8706`

## 5. Live manifest and protected records

The live manifest remains:
- Records: 2,703.
- Downloaded records: 2,702.
- Pending records: 1.
- PDF records: 2,692.
- Downloaded PDFs: 2,691.
- Declared PDF-path bytes: 1,809,049,686.
- Downloaded PDF-path bytes: 1,808,227,818.
- Total declared bytes: **1,814,315,486**.
- Manifest updated at 14:13:33Z.

Protected records were checked in the live manifest and their current LFS pointer files:

| Document | Status | Payload bytes | SHA-256 | Pointer OID/size |
|---|---|---:|---|---|
| CBDT Notification 121/2026 | downloaded | 421,278 | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` | Match |
| DGIT(Systems) Notification 3/2026 | downloaded | 929,515 | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` | Match |
| CBDT Notification 114/2026 | downloaded | 1,128,161 | `420d74bfa5565cde76f9dd7961a1751c00fb4d0d38af3c52d9799dd1a557372d` | Match |

The LFS pointer files contain the expected SHA-256 OIDs and exact payload sizes. These pointer checks do not re-materialize or rehash the underlying PDF payloads. None of the three records was requeued. The manifest was not modified.

## 6. GitHub Actions and source health

Latest inspected workflow run: [Actions #641](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41454907294).

- Event: `workflow_dispatch` (manual), not schedule.
- Conclusion: success.
- Pages checked: 40.
- Index failures: 7 (4 GSTAT TLS issuer-chain failures; 3 DGTR timeouts).
- Download attempts: 0.
- Download failures: 0.
- New verified PDFs: 0.
- Actual new LFS bytes: 0.
- Permission skips: 251.
- Per-item retry-cooldown skips: 9, involving eGazette.
- Priority LFS objects verified: 30.
- Priority media/first-page failures: 0.
- Priority items pending: 1.

A successful workflow conclusion with zero attempts is not ingestion progress.

Latest observed scheduled repository workflow run remains [#638](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41435570511), created 11:17:00Z. The live workflow YAML still declares `21 * * * *` UTC. No scheduled run is present in the current Actions run listing for the expected 12:21Z, 13:21Z or 14:21Z slots. #641 is a manual dispatch. The workflow's enabled-state API flag was not directly verified; missing schedule events do not prove the workflow is disabled.

The separate NeuroTrom Tax-Law Updates automation was directly checked and remains enabled hourly with no end date. It was not paused, disabled or cancelled.

### Source blockers

- Income Tax e-Filing: current FADS guidance and policy pages accessible.
- eGazette: official listing observations available; affected runner items remain under per-item cooldown. Strict TLS remains enabled.
- Legacy `www.incometaxindia.gov.in`: HTTP 403 source cooldown through 19:42:39Z.
- MEA: HTTP 403 cooldown through 23:30:05Z.
- GSTAT: four TLS issuer-chain failures in Actions #641.
- DGTR: three timeouts in Actions #641; written reproduction permission required for the candidate.
- CBIC-GST: portal/index accessible; direct binary retrieval was not freshly tested in this pass.
- GST Council: official page accessible; no new release.
- CESTAT: CAPTCHA-gated order search and commercial reproduction permission hold.
- India Code: historical text/version and reproduction terms remain unresolved.

No TLS verification was disabled, no CAPTCHA was bypassed, no third-party mirror was used, and no LFS media was pushed through the Contents API.

## 7. Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment history.
2. Income-tax Act, 2025 and Income-tax Rules 1962/2026.
3. Finance Acts, Bills and explanatory memoranda by year.
4. CGST/IGST/UTGST/Compensation legislation and post-2017 amendments.
5. CBIC notifications, circulars, orders and corrigenda.
6. DTAA/TIEA treaties and protocols.
7. Annual forms, instructions, FAQs, validation schemas and current HTML guidance.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments.
9. 278 archived-but-unindexed documents.
10. Full LFS hash audit: 2,488 tracked objects, only 80 hash-checked.

No subject/year catalogue family is declared complete.

## 8. Files and status

- Queue JSON updated: queue integrity count corrected and one FADS HTML-only metadata candidate added.
- Manifest JSON unchanged.
- Source registry, coverage, backfill plan and latest checkpoint were reconciled and read back after this report was created. The source registry was refreshed again after the documentation commits.
- No repository write was blocked in this run.

The next ingestion opportunity remains the next scheduled repository Actions run, if the schedule fires; the separate hourly automation remains enabled independently.


## Documentation reconciliation completed

- Queue metadata correction and FADS HTML guidance candidate: `85f81f2b20b93fb6996813d545afc80315fbf560`.
- Report initially created: `9a5bf4d28fd28c25b107015d636f7207dbe7f153`.
- Source registry first refresh: `414d8b0f36f9d29b2f740cb19e2e0ea3b6aa39e8`.
- Coverage update: `c4af4c989638c8792a0d31c71447c90379813f81`.
- Backfill-plan update: `d6fb1362c1a5d473151002a9ea3c35cb91f3b4bb`.
- Latest research checkpoint: `2bb32b414e1fea20ba4c34dffe3f77c971d73e77`.
- Final source-registry reconciliation: `80ae012acef80e98f7d59a782bd6fc758295bcc8`.

The final source registry records the report path, FADS metadata-only candidate, queue/manifest metrics, tree crosswalk, protected-notification pointer checks, Actions run status, source blockers and automation state. No repository write was blocked. The manifest remains unchanged.


## Rights clarification — Income Tax e-Filing portal

The portal's Website Policies page contains two distinct rules:
- Copyright Policy clause 2 permits accurate reproduction in true context with prominent source acknowledgement, but excludes third-party intellectual property.
- The separate Hyperlinking Policy restricts links to the portal or information hosted there without prior permission.

The repository is private, so FADS URLs are retained as internal research metadata only. This record does not authorize public outbound links. Any public-facing link requires prior permission; any third-party assets require separate rights review. The FADS candidate remains HTML-only with no PDF media.


## Final queue-byte and rights reconciliation

- The queue's UTF-8 serialized byte-count field was recomputed after the rights clarification. Final `queue_character_count`: **1,005,804 bytes**, matching the serialized JSON exactly.
- Queue integrity remains 321 documents, 321 unique IDs and zero duplicates. The metadata-only FADS guidance candidate has no PDF URL.
- The e-Filing Copyright Policy's reproduction permission is distinct from its Hyperlinking Policy. The repository is private; the FADS URLs remain internal metadata only, and public external links are not authorized without prior permission.
- Queue rights correction: `45fdbcf853a949401169059e6b5a9a2ddfc05264`.
- Source registry rights correction: `80fc1c29db7cf0b0544313d7c2ef45d5e0c2ca43`.
- Coverage rights correction: `3dc6e72b6e087b308b5dab8db8f01ec194a0db6f`.
- Backfill rights correction: `4bccc06afd9b74e8f725b9736c03c791ea63893b`.
- Report rights correction: `284beb2b0772e0223e67d25cd12563cc4b2385dd`.
- Latest checkpoint rights correction: `220f1de2b5480005f16364ed1e6bf5188985f289`.
- Queue byte-count reconciliation: `f4a4fee8cd3025400438adb55717e1e72dbd8b7e`.
- Source registry queue-byte reconciliation: `08530b8a3b40f59fb09815d66c40511634b0ab0c`.
