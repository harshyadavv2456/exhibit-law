# 13-Nov-2026 06:38 IST / 01:08 UTC — live-first official tax-law release sweep and archive evidence audit

## Executive result

**No new in-scope official tax-law publication was verified between the prior successful sweep at 00:10 UTC and this check at 01:08 UTC. No new queue IDs were added.** The checks did reconfirm several current/high-value items already represented in the live manifest or queue; no title, index entry, secondary article or cause list was promoted to an enacted instrument or substantive judgment.

**New PDFs verified this run: 0. Actual LFS payload bytes added this run: 0.** No collector download attempt occurred. GitHub Actions run [#937, attempt 5](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43304737949) completed with failure before visible steps; its job has 0 visible steps and log retrieval returned HTTP 404 `BlobNotFound`. The runner did not execute the collector, so no runner-side source test or media validation occurred.

## Live main state at start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`
- Main commit: `e5cded8251d389e9c169f51310ef50e07da4abe2`
- Tree: `f2e7f80f185b7ea4323b1bb8aa729bf543ca4625`, 4359 entries, not truncated
- Current blob SHAs:
  - queue: `130a759cf80071bb6bd95d8a2911917ed4522d0d`
  - manifest: `652c35c723450fa31a794e40fa37c2a557f03351`
  - source registry: `227870b8e5d1a53d1ba2bbe1f0cc974db8aa406c`
  - coverage: `3a3d6912cfaed8826db0617abac206c567d102b5`
  - backfill plan: `1e270098ac619491cb57b70e65e6c3a7fee9179d`
  - latest: `1c57bbef85f95685e6e454b06ad571bfc947e42e`
  - workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

## New-release discovery

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) shows the latest dated statutory items as Notification 141/2026 (instrument dated 04-Nov; portal entry 06-Nov), Notification 139/2026 (30-Oct; portal entry 03-Nov), and a 27-Oct **proposal** for the Seventh Amendment Rules. The proposal is not enacted law. Notifications 133/2026 and 134/2026, Circular 07/2026, Notification 120/2026, Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 are older entries and are already represented in the manifest.
- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain in the manifest as `downloaded`, absent from the queue. Each has an explicit `media_verification.status=verified` record, actual `%PDF-` signature, parsed first-page identity, official source/final URL, byte count, SHA-256 and matching LFS pointer OID/size (binary verification recorded 2026-11-01 23:17:11 UTC). Neither was requeued.
- The two CBIC GST circular candidates already in the queue remain high-value but **unverified**: Circular 265/11/2026-GST and Circular 266/12/2026-GST, reported dated 28-Oct-2026. Their exact official Tax Information Portal URLs are `https://taxinformation.cbic.gov.in/view-pdf/1003357/ENG/Circulars` and `https://taxinformation.cbic.gov.in/view-pdf/1003358/ENG/Circulars`. Direct official retrieval timed out in this check; their verified publication/effective dates remain blank, `primary_source_verified=false`, and `terms_review_pending`. Secondary summaries were not used as archive media and no third-party copy was archived.
- CBIC's public homepage still shows Notification 03/2026-HSNS Cess among its “What's New” items; the manifest contains the separate HSNS Cess Rules notification dated 20-May-2026. This is **not** the same instrument as the queued Notification 03/2026-Central Tax (Rate) candidate for psyllium seeds, and neither is the DGIT(Systems) Notification No. 3 of 2026 above.
- The GST Council's latest visible substantive release remains the 57th meeting recommendations dated 08-Oct-2026. Recommendations are nonbinding until implemented by operative legislation/notification; the 57th-meeting FAQ is already in the manifest.
- eGazette search results show 12-Nov extraordinary Gazette items from the Ministry of Road Transport and Highways; no tax/Revenue instrument was identified in the visible latest entries. The direct RecentUploads page open was disabled; no Gazette index title was treated as a verified PDF.
- ITAT's latest visible new item is a Mumbai pronouncement list for 11-Nov, not a signed order body. GSTAT's visible 12-Nov entries are administrative/procedural updates already queued; the E-Journal reports judgments only through 31-Aug-2026. No new substantive decision body was verified. CESTAT display-board pages dated 12-Nov are hearing/activity screens, not judgments/orders; no CAPTCHA bypass was attempted.
- The Supreme Court's visible latest judgments remain dated 06-Nov-2026; no new tax-relevant substantive judgment/order surfaced in the current listing check.

## Queue and manifest

- Queue: 902 entries, 902 unique IDs, 0 duplicate IDs; 352 direct PDF URLs; 58 candidate URL records (53 candidate-only); 497 with no direct or candidate PDF URL.
- Manifest: 2714 records; 2713 `downloaded` status; 1 pending identity verification; 2703 PDF paths.
- Manifest-declared bytes: **1,819,848,171** total; **1,819,026,303** downloaded-status; **821,868** pending.
- Pending record: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate` (821,868 bytes; `pending_identity_verification`).
- Current manifest last-run summary (00:20:41 UTC): 0 attempted entries, 0 new files, 0 bytes downloaded/archived, 0 failures, 784 permission-guard skips and 9 item-level retry-cooldown skips. Permission/cooldown skips are not failed downloads.

## LFS and archive integrity

- Recursive tree: 4359 entries; 2724 PDF paths.
- Pointer-sized PDF paths: 2457, occupying 322,010 Git pointer-text bytes.
- Manifest-matched pointer paths: 2436, with **1,556,439,188 manifest-declared LFS payload bytes**.
- Ordinary Git PDF blobs: 267, occupying 258,143,183 Git bytes.
- Unmanifested pointer paths: 21 (1 official Finance Act 2025 Gazette-named path and 20 sample paths). The Finance Act 2025 pointer is not promoted to an archived manifest record solely from its path/pointer.
- Explicit current manifest media-audit objects with `status=verified`, `%PDF-` signature and matching LFS pointer SHA/size: **33**. Records with `first_page_identity_verified=true`: **202**. These are different evidence fields; the full archive-wide LFS payload rehash was **not** performed in this run. Pointer counts/declared sizes are metadata, not proof that every remote LFS payload is retrievable.
- Manifest PDF paths missing from the live tree: 0.

## Source connectivity and blockers

Web-research surfaces responded for the Income Tax e-Filing latest-news page, CBIC-GST homepage, ITAT, GSTAT and Supreme Court listings. The eGazette latest-upload search result was visible, but the direct RecentUploads page open was disabled. Direct CBIC Tax Information Portal PDF requests for Circulars 265 and 266 timed out. These are web-research observations, **not GitHub Actions runner reachability tests**.

The latest Actions attempt had no visible steps, so runner-side hosts were not tested. Current known blockers carried forward from live repository state:
- `www.incometaxindia.gov.in`: active source cooldown through **2026-11-13 20:19:55 UTC** after 11 HTTP 403 responses; do not retry during cooldown.
- `egazette.gov.in`: prior runner `SSL: CERTIFICATE_VERIFY_FAILED`; keep TLS verification enabled; item-level retry cooldowns remain.
- `taxinformation.cbic.gov.in`: prior runner issuer-chain TLS failure and current web timeout; do not disable TLS.
- `upload.indiacode.nic.in`: prior official Act-handle timeout; not retested this pass.
- `cestat.gov.in`: CAPTCHA-gated; no bypass.
- `gstat.gov.in`: detail-page/attachment timeouts; no new PDF identity.
- `www.naa.gov.in`: item-level cooldowns remain; no retry in this pass.

## Actions and current priority

- Workflow: `.github/workflows/ingest-official-pdfs.yml`; cron remains `21 * * * *` UTC.
- [Run #937](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43304737949), attempt 5: failure before visible steps; job ID `131587938217`; 0 visible steps; logs 404 `BlobNotFound`.
- Collector attempts: 0; collector failures: 0; new verified PDFs: 0; actual LFS payload bytes added: 0. Workflow failure is infrastructure/runner startup evidence, not a document-download failure.
- Highest-value gaps remain: original as-enacted Income-tax Act, 1961 and its amendment history; Finance Act 2010 and annual Finance Acts/Bills/memoranda for 2009–2014; complete Income-tax Rules 1962/2026 amendment chains; current consolidated GST Acts and post-2017 amendments; DTAA/TIEA/MoU/protocol versions; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; annual forms/FAQs/schemas/validation rules; 278 last-known search-index gaps; 21 unmanifested PDF pointer paths; and the pending Gazette 277401 identity check.

**Coverage remains incomplete.** Continue discovery of new official releases first on every run, then process permitted queued candidates and reduce historical gaps. No item is declared archived from a title, index entry, third-party summary, manifest status alone or LFS pointer text alone.
