# 13-Nov-2026 00:10 UTC — live-first official-release sweep, live archive reconciliation and Actions retry

## Executive result

**New official tax-law publications verified since the last live queue snapshot (12-Nov-2026 23:50:32 UTC): 0.** No new queue IDs were added. Two GSTAT administrative/procedural listings now display 12-Nov-2026, but both already have queue candidates and neither detail page exposed a verified PDF attachment. Four DGTR procedural releases dated 12-Nov were already queued; they are investigation-procedure documents, not duty-imposition notifications.

**New PDFs verified this run: 0. Actual LFS payload bytes added this run: 0.** The scheduled GitHub Actions run #937 was retried to attempt 5, but the job again failed before any visible step. No collector, media download, first-page check, LFS upload or runner-side host probe executed.

## Live repository state at run start

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`
- Main commit: `a71c0c73d6508578b80744e7a517044f497e3d49`
- Actual Git tree SHA: `f7c7577be294d0e8f95198b412635633491069c8` (`4358` entries; not truncated)
- Queue blob: `0734320313c616a5c79cbb0803c37ead8268dc89` — `902` records, `902` unique IDs, `0` duplicates.
- Manifest blob: `49c4293ee86964e4db6716711306225003be3088` — `2714` records; `2713` status `downloaded`; `1` pending identity verification.
- Source registry blob before reconciliation: `6f6de09419ed7735ab53edbf018a416b391e7c84`
- Coverage/backfill/latest blob SHAs before reconciliation: `5de856d3f81c372bb6f7f0c029cfefa10ebeb663` / `16b5fc4d500a4e3c15a3bf25fdcb5218712c54d9` / `7aba0958ba18152b39c9a3fcf33cacb45c537182`

### Queue

- Direct PDF URLs: `352`
- Candidate PDF URL records: `58` (`53` candidate-only)
- No PDF URL: `550`
- Queue remained unchanged; no new release was verified and no duplicate was introduced.

### Manifest and PDF tree

- Manifest-declared total bytes: **`1,819,848,171`**
- Downloaded-status declared bytes: **`1,819,026,303`**
- Pending identity-verification bytes: **`821,868`**
- Manifest PDF records: `2703`; PDF declared bytes: `1,814,582,371`
- Recursive tree PDF paths: `2724`; manifest PDF paths missing from tree: `0`
- PDF LFS pointer paths in Git: `2457` (pointer text occupies `322,010` Git bytes). Of the manifest PDF records, `2436` map to LFS pointers with **`1,556,439,188` declared LFS payload bytes**.
- Ordinary Git PDF blobs: `267`, `258,143,183` bytes.
- Unmanifested PDF pointer paths: `21` — `1` official path (the Finance Act 2025 Gazette-named path) and `20` sample paths. All `21` are pointer-sized; they are not counted as verified manifest documents.
- Manifest contains `2` duplicate document IDs. The two duplicate IDs are raw archive records with identical SHA-256 and byte counts but different archive paths; no content was removed.
- One manifest record remains pending identity verification: `egazette-cg-dl-e-24102026-277401-titanium-dioxide-add-candidate`. It is not counted as archived.
- **Full LFS payload rehash was not performed this run.** The current tree/manifest crosswalk is metadata-level; it does not prove every LFS object is retrievable.

### Protected notifications

- Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain `downloaded` in the live manifest and are absent from the queue.
- Their LFS pointer OIDs and sizes match the manifest SHA-256/byte values. No requeue occurred. The actual LFS payloads were not re-downloaded or rehashed in this run.

## Official new-release discovery

No new candidate was verified after the 23:50:32 UTC queue snapshot. Official listing checks:

- [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news): latest visible statutory entries remain Notification 141/2026 (dated 04-Nov, listed 06-Nov) and Notification 139/2026 (dated 30-Oct, listed 03-Nov). The 27-Oct Seventh Amendment Rules item is a **proposal**, not enacted Rules.
- [DGTR](https://dgtr.gov.in/en): visible latest dated items are the four 12-Nov procedural releases already in the queue. Their descriptions concern PUC/PCN clarification, questionnaire deadlines and an interested-party list; they are not final duty-imposition notifications.
- [CBIC](https://cbic-gst.gov.in/): homepage What's New remains headed by Notification 03/2026-HSNS CESS and older HSNS material; no later 13-Nov item surfaced.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/): search indexing still surfaced 28-Oct as the latest tax-information update; direct page open timed out.
- [GST Council press-release archive](https://gstcouncil.gov.in/archive-press-release): latest listed release remains 08-Oct-2026, the 57th GST Council meeting. Recommendations are nonbinding until implemented through operative law.
- [GSTAT Latest Updates](https://gstat.gov.in/Whats-new): two administrative/procedural items show 12-Nov dates (BharatKosh payments circular and bench reconstitution). Both candidates already exist in the queue; direct detail pages timed out and no attachment identity/PDF URL was verified.
- [ITAT notice board](https://itat.gov.in/judicial/notice_board): latest visible uploads are 11-Nov pronouncement/cause lists and notices, not signed substantive order bodies.
- [Supreme Court latest judgments](https://www.sci.gov.in/latest-judgements/) and [latest orders](https://www.sci.gov.in/latest-orders/): latest visible judgment dates remain 06-Nov and latest order dates 05-Nov (uploaded 10-Nov); no new tax judgment/order surfaced.
- [eGazette recent uploads](https://egazette.gov.in/RecentUploads.aspx?Category=1): search-visible recent Gazette issues are dated 12-Nov; no tax-specific 13-Nov item surfaced in the visible results. Direct recent-upload page open returned `DisabledError`; the known GitHub Actions certificate-verification failure remains unresolved.

India Code's official Act 43/1961 handle pages timed out; the Legislative Department Acts listing returned no readable lines. CESTAT search remains CAPTCHA-gated; no CAPTCHA bypass was attempted.

## Source connectivity — distinguish web research from the runner

Web-research listings were readable for Income Tax e-Filing, DGTR, CBIC home, GST Council, ITAT and the Supreme Court; eGazette search results were visible. Direct web opens timed out for Tax Information Portal, GSTAT detail pages and India Code; the eGazette RecentUploads open was disabled; CESTAT is CAPTCHA-gated.

**No runner-side host test occurred** because Actions #937 never reached visible steps. The latest manifest summary records an active source cooldown for `www.incometaxindia.gov.in` until **2026-11-13 20:19:55 UTC**, following 11 HTTP 403 responses. It also records 9 item-level retry cooldown skips across `egazette.gov.in` and `www.naa.gov.in`. Prior GitHub Actions logs document `egazette.gov.in` TLS `CERTIFICATE_VERIFY_FAILED`; TLS verification remains enabled and affected items stay pending.

## Actions workflow status

- Workflow: `.github/workflows/ingest-official-pdfs.yml`; cron remains `21 * * * *` UTC.
- [Actions run #937](`https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43304737949`), attempt **5**: completed/failure.
- Job `131587938217`: completed/failure; **0 visible steps**; log retrieval returned HTTP 404 `BlobNotFound`.
- Collector execution: **no**. Download attempts: **0**. Collector failures: **0** (no collector attempt occurred). New verified PDFs: **0**. Actual LFS payload bytes added: **0**.
- The last manifest summary (23:51 UTC, not this failed Actions attempt) records 0 attempts, 0 new files, 0 bytes and 0 failures, plus 784 permission-guard skips and 9 item cooldown skips. Permission/cooldown skips are not failed downloads.

## Highest-value historical gaps

1. Original as-enacted Income-tax Act, 1961 (Act 43 of 1961) and complete amendment/commencement history. India Code handle timed out; no alternate official original PDF was verified.
2. Original Finance Act, 2010 (Act 14 of 2010) and Finance Acts/Bills/memoranda across the 2009–2014 gap; the Legislative Department listing was not readable and no official binary was resolved.
3. Complete Income-tax Rules, 1962 with amending notifications/corrigenda; complete amendment history for the Income-tax Rules, 2026.
4. Current consolidated CGST/IGST/UTGST texts and the post-2017 amendment chain; original enacted GST Acts are already represented in the manifest.
5. DTAA/TIEA/MoU/protocol versions with commencement and effective dates.
6. Substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; CESTAT CAPTCHA, GSTAT detail timeouts and court reproduction/permission restrictions remain blockers.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. The last recorded search-index gap count is **278**; it was not recomputed in this run. Reconcile the index by subject/year before claiming coverage.

**Coverage remains incomplete.** The hourly automation remains enabled with no end date. New-release discovery remains the first workstream; historical backfill remains secondary and ongoing.
