## 11-Nov-2026 09:12 UTC — live-first release, queue integrity and Actions retry

- Discovery window: **2026-11-11T08:34:00Z–2026-11-11T09:12:26Z**.
- New verified binding tax instruments / new substantive tax decision bodies / new queue IDs / new verified PDFs / actual LFS payload bytes uploaded: **0 / 0 / 0 / 0 / 0**.
- One historical official HTML-guidance catalogue reference (Income-tax Act, 2025 FAQ index and linked topic pages) was added to `research/source-registry.json`. It has no displayed publication date and no PDF attachment; it is not a new release, queue item, manifest record or PDF archive.

### Live main and blob snapshot

- Main at start: `28b207afc993fb1ee0c953c1ba5111705b4f71d1`.
- Recursive tree: `be1f29cfbd319289325bdb2ec0bcfbe3fb8e6230`, 4,316 entries, not truncated.
- Queue blob: `cb00f32d64c42027ee2d121ae9bc30b48baed5fe`.
- Manifest blob: `adf350176bdc2ac02d48887046e56580573b84aa`.
- Source registry blob at start: `bd7f64d27e8a05d223a87d94eb3f857d8f59f9d8`.
- Workflow blob: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`.

### New-release discovery

- **Income Tax Department / CBDT:** the official [Latest Updates](https://www.incometax.gov.in/iec/foportal/latest-news) page still shows Notification 141/2026 (portal date 06-Nov-2026; instrument dated 04-Nov; effective 01-Apr-2026) and Notification 139/2026 (portal date 03-Nov; instrument dated 30-Oct). No later dated statutory item was visible. The homepage now says FADS Form 3 is available online and describes a new integrated payment module, but those are undated operational announcements, not new statutory instruments.
- **Income-tax Act, 2025 guidance:** the official [Act 2025 FAQ index](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-act-2025) and topic pages (including [objective and scope](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/objective-and-scope-new-act) and [forms](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms)) are accessible as HTML guidance. The landing page exposes topic counts and FAQ pages, but no publication date or PDF attachment was found. The e-Filing copyright policy permits accurate, source-acknowledged reproduction subject to third-party exclusions; its hyperlinking policy separately restricts external links to portal content without prior permission. The reference is therefore internal metadata only, not PDF media or a public external link.
- **CBIC / GST:** targeted official-domain searches did not surface a new 11-Nov notification, circular or order. The official [CBIC-GST portal](https://cbic-gst.gov.in/) remains the visible source for the existing late-October batch. Queue candidates Circular 265/11/2026-GST and Circular 266/12/2026-GST remain undated and binary-identity-unverified; exact-ID searches returned no results. Prior Tax Information Portal direct-open/issuer-chain failures remain unresolved; no runner-side probe occurred.
- **GST Council:** the official [press-release catalogue](https://gstcouncil.gov.in/press-release) still lists the 57th Meeting recommendations dated 08-Oct-2026 as the latest substantive release. Recommendations remain nonbinding until implemented through operative instruments.
- **Supreme Court:** the official [Supreme Court homepage](https://www.sci.gov.in/) responded. The latest visible judgment uploads remain dated 06-Nov; the visible latest list did not establish a new substantive tax-law decision body. Listing notices and daily orders were not reclassified as tax judgments from titles alone.
- **ITAT:** direct notice-board access timed out. The 10-Nov indexed uploads are pronouncement/cause lists and administrative notices, not individual signed order bodies; no new substantive tax decision PDF was verified.
- **DGTR:** the official [Persulphates case page](https://www.dgtr.gov.in/en/anti-dumping-cases/initiation-notification-anti-dumping-investigation-concerning-imports) identifies File No. 6/47/2026-DGTR / SETU case AD/OI/050/2026 and a 11-Nov row for the PUC/PCN and questionnaire-response extension notice. Three 11-Nov DGTR procedural records are already in the live queue: DCC, Persulphates and Sodium Cyanide. They remain trade-remedy procedural notices, not duty-imposition notifications, and the queue rights metadata still requires prior reproduction permission. No duplicate IDs were added. The official [Public Hearing index](https://dgtr.gov.in/en/public-hearings) shows event/listing entries; the crawler intentionally excludes this page because its date column is not a reliable publication date and it is an event index, not a publication catalogue.
- **eGazette:** no new tax instrument identity or binary was verified. The 10-Nov generic Ministry of Finance index row `CG-DL-E-10112026-277819` remains index-only. The prior strict-TLS certificate-verification failure and direct 502/timeout remain blockers; TLS was not disabled and no alternate exact official binary was established.
- **GSTAT / CESTAT / treaties:** the latest queue-discovery metadata records four GSTAT catalogue-path TLS handshake failures and one DGTR page timeout. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted. No new dated tax treaty/protocol was identified; MEA access remains restricted in prior observations.

### Live queue

- **893 records / 893 unique IDs / 0 duplicate IDs**.
- Canonical counters: **343** records with direct `pdf_url`; **58** with `candidate_pdf_url`; **53** candidate-only; **497** with neither direct nor candidate PDF URL.
- The queue's `queue_integrity`, `latest_queue_integrity_audit` and canonical top-level counters agree. Two older compatibility aliases are stale: `queue_direct_pdf_url_count=338` versus canonical 343, and `queue_no_direct_or_candidate_pdf_url_count=496` versus canonical 497. Queue data itself has 893 unique records. The writer compatibility gap is documented for a tested code repair; these legacy aliases were not silently treated as authoritative.
- The queue's portal-discovery summary at 08:30:41Z reports 50 pages checked, 0 new candidates, 1 existing metadata candidate enriched, 5 index failures (4 GSTAT TLS handshake failures; 1 DGTR timeout), and the legacy Income Tax headless API skipped under its 24-hour HTTP 403 cooldown until **2026-11-11T18:43:38Z**. This is discovery-environment metadata, not evidence of GitHub Actions runner reachability.

### Live manifest and media accounting

- Manifest: **2,708 records**; **2,707 downloaded**; **1 pending_identity_verification**.
- PDF paths in manifest: **2,697**; downloaded PDF paths: **2,696**; pending PDF path: **1**.
- Total manifest-declared bytes: **1,816,515,074**; PDF-path declared bytes: **1,811,249,274**; downloaded PDF-path declared bytes: **1,810,427,406**.
- Structured media-verification records: **33**, with **36,369,157** actual bytes recorded. These are manifest verification records, not a fresh full-payload rehash.
- Latest manifest summary (08:33:34Z) reports 0 attempted entries, 0 failures, 0 new files and 0 downloaded/archived bytes; 769 permission skips and 15 item-level cooldown skips. This summary is not an Actions workflow execution.
- New verified PDF binaries this run: **0**. Actual LFS bytes uploaded this run: **0**.

### LFS/tree crosswalk

- PDF paths in live tree: **2,718**.
- LFS pointer-text files: **2,451**; pointer-text bytes: **321,223**.
- Manifest-tracked LFS pointers: **2,430**, declaring **1,553,106,091** payload bytes.
- Ordinary Git PDFs: **267**, totalling **258,143,183** bytes.
- Unmanifested LFS pointer paths: **21**.
- All **2,697** manifest PDF paths exist in the tree; missing manifest paths: **0**.
- A full LFS payload rematerialization/rehash was **not** performed. Pointer-text size is not payload size.

### Protected notification checks

- CBDT Notification 121/2026 remains `downloaded`, 421,278 bytes, SHA-256 / LFS pointer OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; the manifest records a `%PDF-` signature and first-page identity.
- DGIT(Systems) Notification 3 of 2026 remains `downloaded`, 929,515 bytes, SHA-256 / LFS pointer OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; the manifest records a `%PDF-` signature and first-page identity.
- Both live pointer texts match the manifest OID and size. Their underlying payloads were not freshly rematerialized in this pass. Neither was requeued.

### GitHub Actions retry

- [Workflow run #921](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42960174878), authorized failed-job retry attempt 3: **failure before visible steps**.
- Job: `130430659295`; steps: **0**; log retrieval: HTTP 404 `BlobNotFound`.
- No runner was allocated; the collector did not execute; no runner-side source checks or PDF attempts occurred. The exact infrastructure root cause is not exposed by the available Actions metadata.
- The workflow YAML still declares `21 * * * *` UTC. The separate hourly automation remains enabled with no end date; it was not paused or cancelled.

### Historical backfill and remaining gaps

- Historical PDF candidates added: **0**; alternate official historical PDF URLs resolved: **0**; historical PDF media added: **0**.
- One official Income-tax Act, 2025 HTML FAQ catalogue reference was added to the source registry only; it is undated HTML guidance, not a PDF or enacted instrument.
- Highest-value unresolved gaps remain: original/as-enacted Income-tax Act, 1961 and amendment/commencement history; as-enacted Income-tax Act, 2025 and commencement/version history; Finance Acts/Bills/memoranda by year (especially 2009–2014 and Finance Act 2010); complete Income-tax Rules 1962/2026 and amendments/corrigenda; post-2017 GST Acts and CBIC Rules/notifications/circulars/orders; treaty texts/protocols and Indian-notified counterparts; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; annual forms, instructions, FAQs, schemas and validation rules; 21 unmanifested LFS pointers and the full LFS payload audit.

**Coverage remains incomplete.** No subject/year catalogue family is marked complete. No document is described as newly archived without a verified binary, identity-matched first page, official final URL, actual bytes, SHA-256 and matching LFS pointer.
