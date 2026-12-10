# Live-first official tax-law release and historical-source audit — 9 November 2026, 10:08 UTC (15:38 IST)

Evidence collection continued through 10:21:32 UTC.

## Live repository state

- Latest observed main-associated commit: `8727e028adf25f1fc41b5256f76a96512c03be90` (09:41:50 UTC). The commit refreshed the queue/manifest and evaluation results; its diff contains no PDF/LFS media additions.
- Live blob SHAs read from `main`:
  - `research/download-queue.json`: `252ab20cac8eaff7a832e3892b7cb692d5a6f5c4`
  - `research/download-manifest.json`: `975eed400b45ba99e279237b9b27bb8e135985b9`
  - `research/source-registry.json`: `6bcf7ab93c499c10a9427a4240f692154a882f37`
  - `research/COVERAGE.md`: `cfefa7eed345d6c57a5257c4f26f6e7420937634`
  - `research/backfill-plan.md`: `42b6bfe064b34d762caddaccec7e8fb624ba71ab`
  - `research/LATEST.md`: `b72e025faba9c1daacfb738eba889561a05c4a11`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`
- The authenticated GitHub connector exposed current file blobs but not a recursive tree read for this private repository. Therefore a fresh full-tree/LFS crosswalk could not be claimed. The last complete tree audit was 8-Nov 17:12:44 UTC; the recorded tree snapshot is 9-Nov 02:19:30 UTC, tree SHA `38480da257e2d3c49d7e436032d1b72c754ba9a6`.
- Last recorded tree crosswalk (not freshly re-fetched): 2,718 PDF paths; 2,451 pointer-sized LFS blobs (321,223 bytes of pointer text); 2,430 manifest-matched pointers declaring 1,553,106,091 payload bytes; 267 ordinary-Git PDFs declaring 258,143,183 bytes; 21 unmanifested pointer paths (one Finance Act 2025 path and 20 sample/e-tutorial/synthetic paths). Full LFS payload/hash/first-page audit remains incomplete. Pointer sizes and manifest declarations are not actual payload verification.

## New-release discovery

- The latest successful portal discovery checkpoint was 09:38:52 UTC: 50 pages checked, two new candidates queued, two existing candidates enriched, four GSTAT index failures, and one legacy Income Tax host cooldown skip.
- Those two already-queued 9-Nov candidates are DGTR trade-remedy items, not enacted tax instruments or duty-imposition notifications:
  1. Initiation notification for the anti-dumping investigation concerning aluminium extrusion profiles from China PR, Malaysia, Vietnam and Thailand.
  2. Second procedural extension for comments on the PUC/PCN methodology in the Clavulanic Acid investigation.
  Both are marked `permission_required_before_reproduction`; do not ingest media without permission or an exact independently verified Official Gazette copy.
- Since that 09:38:52 UTC checkpoint, this run found **0 additional newly published binding tax instruments, 0 new substantive tax-judgment/order bodies, 0 new dated official guidance candidates, and 0 new queue IDs**.
- Income Tax e-Filing: latest dated items visible were Notification 141/2026 (06-Nov; already downloaded), Notification 139/2026 (03-Nov; already represented), and the 27-Oct Seventh Amendment Rules proposal (draft, not enacted). The FADS Form 3 online-availability notice is undated and already catalogued as HTML/online-form metadata, not a new PDF.
- CBIC-GST/HSNS: official homepage and HSNS advisory page responded. Visible HSNS Notifications 01/2026–03/2026 and Advisory 09/2026 are already represented. The latest dated advisory visible on the HSNS page is Advisory 11/2026 dated 24-Jun-2026.
- GST Council: the 57th-meeting recommendations and related FAQs dated 08-Oct-2026 remain the latest visible substantive release. Recommendations are nonbinding until implemented by operative instruments; no newer release was found.
- Supreme Court: latest visible orders/judgments check produced no new tax judgment body.
- ITAT: homepage/notice-board showed 05–06-Nov pronouncement lists and 09–13-Nov cause lists. No individual substantive order body was verified; cause lists are not judgments.
- Bombay High Court: recent reported orders/judgments page showed 05-Nov as the latest date. ITXAL/39/2026 (Everest Kanto Cylinder Ltd. v. DCIT) is already queued as metadata-only; no official order PDF was resolved.
- eGazette search/index discovery did not yield a new tax instrument with verified identity. The previously observed runner certificate failure remains a hard blocker; no TLS bypass was used.
- India Code search/text view exposed the official Income-tax Act, 1961 consolidated PDF, but it contains amendment footnotes and does not establish the original as-enacted text. It remains a version-status/terms review lead, not an original-text archive candidate.

## Historical-source finding

The Department of Revenue-hosted 2011 Income-tax Act PDF is not an original/as-enacted text and is not an eligible archival substitute. Its first pages identify it as a Taxmann special edition, state that the law is as amended by the Finance Act, 2011, and prohibit reproduction without written publisher permission. The DOR website policy separately requires permission for reproduction and excludes third-party-copyright material from its permission grant. No permission was identified. The file is therefore a documented rights blocker, not an archive candidate.

- DOR PDF: https://dor.gov.in/files/acts_files/IT%20Act%20%28English%29_0.pdf
- DOR website policies: https://dor.gov.in/website-policies

## Queue and manifest

- Queue (updated 09:39:19 UTC): **888 records / 888 unique IDs / 0 duplicates**; 338 direct PDF URLs; 58 candidate PDF URLs (53 candidate-only); 497 with no PDF URL; 550 without a direct PDF URL; serialized UTF-8 size 3,956,133 bytes.
- Manifest (updated 09:39:19 UTC): **2,708 records**; 2,707 marked downloaded; one pending identity verification; 2,697 PDF-path records; 1,816,515,074 total declared bytes; 1,811,249,274 declared PDF-path bytes. These are manifest claims, not a fresh complete media audit.
- Latest manifest run summary: 0 attempted entries; 0 new files; 0 bytes downloaded/archived; 0 failures; 764 permission skips; 15 item retry-cooldown skips. The portal discovery separately recorded one manual source-cooldown skip for `www.incometaxindia.gov.in`.
- New verified PDFs this run: **0**. Actual bytes uploaded to LFS this run: **0**. No download attempt was made by the collector because the Actions runner did not reach visible workflow steps.

## Source reachability and blockers

No source host was tested from a successfully allocated Actions runner in this run. The following are web-side observations only:

- Responded: `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `sci.gov.in`, `itat.gov.in`, `bombayhighcourt.gov.in`, `dgtr.gov.in`, `indiacode.nic.in`, and `dor.gov.in`.
- `taxinformation.cbic.gov.in`: direct page previously returned HTTP 502/timeouts; exact circular candidates remain unverified.
- `egazette.gov.in`: direct retrieval remains unavailable in prior runner evidence with `SSL: CERTIFICATE_VERIFY_FAILED`; current item cooldowns must be respected. Keep affected items pending and seek exact alternate official URLs.
- `gstat.gov.in`: four listing endpoints recorded strict-TLS `SSLV3_ALERT_HANDSHAKE_FAILURE` in the 09:38:52 UTC portal discovery. Do not weaken TLS.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no bypass.
- `www.incometaxindia.gov.in`: headless API remains under manual cooldown until 17:51:15 UTC after 11 HTTP 403 failures; the cooldown was respected.
- `dgtr.gov.in`: direct listings respond, but the site policy requires prior written permission before reproducing media; direct links remain permissible.

## Actions and workflow

- Inspectable scheduled run #903: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42552435234 — job `128965575249`, completed failure, no visible steps.
- Inspectable manual run #908: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42587435260 — job `129087551631`, completed failure, no visible steps. The authorized rerun also failed before visible steps.
- Both job-log retrievals returned HTTP 404 `BlobNotFound`; no collector execution, runner-side host probes, or PDF attempts can be inferred.
- Workflow YAML remains discovery-first and declares `21 * * * *` UTC. The repository workflow enabled-state API was not directly verified in this run. The separate hourly automation remains enabled; it was not paused or cancelled.
- The Actions run-list endpoint is not exposed through the available private-repository connector, so these are the latest inspectable run records, not a claim that no newer event has started.

## Protected documents and remaining gaps

- Notification 121/2026 remains `downloaded` (421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`).
- DGIT(Systems) Notification 3 of 2026 remains `downloaded` (929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). Existing LFS pointer OID/size matches remain recorded in the prior audit; neither record was requeued or freshly payload-reverified in this run.
- Highest-value gaps remain: original/as-enacted Income-tax Act 1961 and complete amendment/commencement history; Income-tax Act 2025 versions; Finance Acts/Bills/memoranda by year, especially 2009–2014; Income-tax Rules 1962/2026 and corrigenda; post-2017 GST Acts/Rules/CBIC notification/circular/order series; DTAA/TIEA/MoU protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; older NAA/GSTAT catalogues; Arjun Flour Mills official PDF; the unmanifested Finance Act 2025 LFS pointer; 267 ordinary-Git PDF payloads; and the full LFS payload/hash/first-page audit.
- Coverage is not complete. No queue or manifest write was needed in this run; the two 9-Nov DGTR items were already present and remain permission-gated.
