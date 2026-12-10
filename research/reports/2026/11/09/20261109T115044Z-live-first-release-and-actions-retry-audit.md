# Live-first official tax-law release discovery, archive crosswalk, and Actions retry audit

**Checked:** 9 November 2026, 11:50:44 UTC (17:20:44 IST)  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main commit at start:** `7b9dd0edba609c81b9b1c201c8784575b3090389`  
**Root tree:** `7e88963ef35a81c097d8394a8daa4594e4b76092`

## Executive delta

- **New official candidates since the 11:04 UTC checkpoint:** 0 additional verified IDs.
- **New dated binding tax instruments:** 0 verified.
- **New substantive tax judgment/order bodies:** 0 verified.
- **New dated guidance candidates:** 0 verified.
- **New verified PDFs:** 0.
- **Actual new LFS payload bytes:** 0.
- **Collector attempts / collector failures:** 0 / 0; the Actions job never exposed a step.
- The two 9-Nov DGTR entries (Aluminium Extrusion Profiles initiation and the Clavulanic Acid procedural extension) were already in the queue. Both remain permission-gated; neither is treated as a duty-imposition instrument.

## Official publication discovery

### Income Tax Department / CBDT

The official e-Filing portal's latest dated news items visible in this check were:

- **Notification 141/2026**, dated 4 November 2026, portal news dated 6 November, concerning the IFSC aircraft-leasing dividend TDS exemption; the portal states effect from 1 April 2026. It is already in the manifest as downloaded.
- **Notification 139/2026**, dated 30 October 2026, portal news dated 3 November, the Income-tax (Eighth Amendment) Rules, 2026 (Rule 189A / Form 112A). It is already in the manifest as downloaded.
- The 27 October item concerning the Seventh Amendment Rules / Form 173A is labelled a **proposal** on the official portal. It remains distinct from enacted/notified rules and is already represented in the queue.
- Form 3/FADS availability and portal feature announcements are operational guidance, not new statutory instruments in this interval.

Official listing: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The official CBIC Tax Information Portal search listing showed 28 October 2026 as its latest visible update, including the 09/2026 and 10/2026 Central/Integrated/UTGST (Rate) instruments and related rate notifications. The corresponding candidates are already queued; no duplicates were added.

The high-value **Notification 10/2026-Central Tax (Rate)** candidate remains pending binary/identity verification. Its queued official endpoint is `https://taxinformation.cbic.gov.in/view-pdf/1010787/ENG/Notifications`. Direct opening of the portal timed out in this check; no exact alternate official PDF URL was verified. It was not archived from third-party mirrors.

The official CBIC homepage also links **Notification No. 03/2026-HSNS Cess**, dated 20 May 2026, G.S.R. 381(E), the Health Security se National Security Cess (Second Amendment) Rules, 2026. Its two-page official PDF was text-parsed during this web check. The existing manifest already records it as downloaded (578,866 bytes; SHA-256 `062a8542511a587b2c778af42ac3955591b83365c5834da095273375edb90cd7`); it was not requeued and its stored payload was not rehashed in this run.

Official sources:
- https://cbic-gst.gov.in/
- https://taxinformation.cbic.gov.in/

### GST Council

The official GST Council homepage continues to show the 57th-meeting recommendations (8 October 2026) and related FAQs as the latest substantive meeting material. Recommendations are nonbinding until implemented through the relevant legal instrument. Both existing materials remain represented; no new item was added.

Official source: https://www.gstcouncil.gov.in/

### Courts and tribunals

The official ITAT “What’s New” listing showed the Mumbai pronouncement list for orders dated 5–6 November, uploaded 6 November, plus cause lists and bench-function notices. These are discovery/index material, not themselves substantive judgment/order bodies. No individual new tax order PDF was verified, so no cause-list item was misclassified as case law.

Official source: https://itat.gov.in/page/whatsnew

Targeted official-domain searches for 9 November Supreme Court and High Court tax/GST/customs order bodies returned no new verifiable decision body in this pass. This is a negative search result, not proof that no such order exists.

## Live repository state

| Item | Live value |
|---|---:|
| Main commit | `7b9dd0edba609c81b9b1c201c8784575b3090389` |
| Root tree SHA | `7e88963ef35a81c097d8394a8daa4594e4b76092` |
| Recursive tree entries | 4274 (not truncated) |
| Queue records / unique IDs / duplicates | 888 / 888 / 0 |
| Queue direct PDF URLs | 338 |
| Queue candidate PDF URLs | 58 (53 candidate-only) |
| Queue with neither direct nor candidate PDF URL | 497 |
| Recent-official-release priority records | 143 |
| Permission-gated queue records | 378 |
| Manifest records | 2708 |
| Manifest downloaded-status / pending | 2707 / 1 |
| Manifest-declared total bytes | 1,816,515,074 |
| Downloaded-status declared bytes | 1,815,693,206 |
| Pending declared bytes | 821,868 |
| Manifest PDF-path records / declared bytes | 2697 / 1,811,249,274 |

### Current blob SHAs and sizes at run start

| File | Blob SHA | Bytes |
|---|---|---:|
| `research/download-queue.json` | `c2c068dbbb8dba104c4ec9f537970bcc65eb7b4f` | 3,956,133 |
| `research/download-manifest.json` | `d3219ddb69c2ce2c094a966b922d6b9a92a7fc61` | 5,241,666 |
| `research/source-registry.json` | `6bcf7ab93c499c10a9427a4240f692154a882f37` | 3,272,959 |

Queue updated at `2026-11-09T11:19:09Z`; manifest updated at `2026-11-09T11:19:36Z`. Neither queue nor manifest was changed in this run.

### PDF path / LFS crosswalk

- Tree PDF paths: **2718**.
- Manifest PDF records whose path is missing from the tree: **0**.
- Unindexed PDF paths: **21**, comprising **1 official archive path** and **20 sample paths**.
- The one unindexed official path is `documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf`. It remains unmanifested; do not claim it as a verified archive record.
- Pointer-sized PDF blobs (129–133 bytes): **2451**, total pointer-text bytes **321,223**.
- Ordinary Git PDF blobs: **267**, total Git blob bytes **258,143,183**. These are in the legacy raw archive and must only be migrated through an authorized Git LFS workflow.
- Full LFS payload download/hash/first-page reconciliation remains incomplete. Pointer file sizes are not payload byte counts.

### Protected notifications

Both protected records remain downloaded and absent from the queue:

- Notification 121/2026: manifest 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live pointer text contains the same OID and size.
- DGIT(Systems) Notification 3 of 2026: manifest 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live pointer text contains the same OID and size.

This is a pointer/manifest consistency check only. Neither payload was re-downloaded or rehashed. Neither item was requeued.

## GitHub Actions

- Workflow run **#910**, ID `42611372683`: [run URL](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42611372683).
- Attempt 1 failed shortly after creation (11:44:12 UTC).
- A rerun of failed jobs was accepted; **attempt 2 also failed** (updated 11:49:44 UTC).
- The only job, `download-and-commit`, reports completed/failure with `steps: null`. Both job-log retrievals returned HTTP 404 `BlobNotFound`.
- No workflow step, source probe, collector attempt, or ingestion summary was exposed. The exact runner-side root cause is therefore unknown.
- Workflow YAML still declares `21 * * * *` UTC and the collector script uses a strict TLS context. Workflow enabled-state API verification was not available in this check.
- The separate hourly automation was not modified or disabled.

## Source-host observations and blockers

- **Income Tax e-Filing:** official search/index content returned the 6-Nov and 3-Nov dated updates; the older `incometaxindia.gov.in/en/notifications` page rendered only its page shell in this check.
- **CBIC-GST:** official homepage and its direct 03/2026-HSNS PDF were accessible in web research.
- **CBIC Tax Information Portal:** indexed latest-update results were visible, but direct page opening timed out. No runner test occurred because Actions exposed no steps.
- **GST Council:** official homepage responded; latest substantive meeting material remains the 57th meeting.
- **ITAT:** official search/index result showed 6-Nov uploads; direct “What’s New” page opening timed out.
- **eGazette:** targeted searches did not locate a new official alternate PDF. The previously recorded GitHub-runner certificate-verification problem remains unresolved; it was not retested by a runner in this run.
- **Supreme Court / High Courts:** targeted searches yielded no new verifiable tax decision body; no runner reachability test occurred.
- Web-side accessibility is not evidence of GitHub Actions runner reachability.

## Historical backfill priorities

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Income-tax Act, 2025 versions, commencement and amendments.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014.
4. Income-tax Rules 1962/2026, amending notifications, corrigenda, forms, schemas and instructions.
5. CGST/IGST/UTGST/Compensation Acts and amendments; CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU protocols with version/effective-date crosswalks.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions; do not substitute cause lists for decision bodies.
8. Resolve the unmanifested Finance Act 2025 path and the 267 ordinary-Git PDF blobs through authorized workflows.
9. The DOR-hosted 2011 Income-tax Act compilation remains a third-party Taxmann special edition, not an as-enacted original; written permission is required before reproduction.

**Coverage is not complete.** No media, queue or manifest success is claimed from this run.
