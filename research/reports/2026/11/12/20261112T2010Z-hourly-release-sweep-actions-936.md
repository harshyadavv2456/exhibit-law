# 12-Nov-2026 20:10 UTC (13-Nov-2026 01:40 IST) — hourly official release sweep, live-tree audit and Actions #936

## Result

**No new official Indian tax-law publication first published after the corrected 12-Nov-2026 19:10 UTC checkpoint was verified.** No new queue ID was added. No new PDF was downloaded or verified. The latest Actions attempt failed before any visible workflow step, so the collector did not execute.

## Official release discovery

- **CBDT / Income Tax e-Filing:** The official Latest News page still shows Notification 141/2026 (instrument dated 4-Nov; portal listing 6-Nov; effective 1-Apr-2026), Notification 139/2026 (30-Oct; listed 3-Nov), and the 27-Oct Seventh Amendment Rules proposal. No later statutory item appeared. The Seventh Amendment remains a proposal, not enacted law. [Official Latest News](https://www.incometax.gov.in/iec/foportal/latest-news)
- **CBIC:** The official Tax Information Portal search surface still shows its latest GST rate notifications dated 28-Oct-2026 (including 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UTGST (Rate), and 09/2026-Central Tax (Rate)). The direct portal page timed out when opened. [Tax Information Portal](https://taxinformation.cbic.gov.in/)
- **GST Council:** The homepage still features the 57th Meeting recommendations and FAQ. The official press-release PDF is dated 8-Oct-2026. These are recommendations, not binding law until implemented by operative instruments. [GST Council](https://www.gstcouncil.gov.in/) · [57th Meeting recommendations](https://www.gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- **GSTAT:** The official Latest Updates search result shows the BharatKosh payments circular and bench-reconstitution item dated 12-Nov-2026. Both were already documented as existing candidates in the prior sweep; the index exposes no publication time or direct PDF. Direct detail-page retrieval timed out. This is not a new post-checkpoint queue item. [GSTAT Latest Updates](https://gstat.gov.in/Whats-new)
- **DGTR:** The official homepage date widget shows 13-Nov-2026; its latest dated “What’s New” rows are four procedural publications dated 12-Nov (three investigation letters and one interested-party list). They were already represented in the queue and are not operative duty-imposition measures. [DGTR](https://dgtr.gov.in/en)
- **ITAT:** The official homepage / notice-board search results show 11-Nov pronouncement lists, cause lists and administrative notices. No new signed substantive order body was verified. [ITAT Notice Board](https://itat.gov.in/judicial/notice_board)
- **CESTAT:** The official homepage opened, but Final Order (Search) remains CAPTCHA-gated. No bypass attempted. [CESTAT](https://cestat.gov.in/)
- **Supreme Court / High Courts:** The Supreme Court judgment route could not be retrieved in this pass. Official eCourts High Court order-search pages expose CAPTCHA controls; no bypass attempted. No new tax judgment/order body was verified. [eCourts High Courts](https://hcservices.ecourts.gov.in/hcservices/main.php)
- **eGazette:** Direct page retrieval timed out. The previously recorded GitHub Actions TLS certificate-verification failure remains unresolved and was not retested from a runner. TLS verification was not disabled. [eGazette](https://egazette.gov.in/)
- **India Code historical lead:** The official Act-number catalogue lists the Income-tax Act, 1961 as Act 43 of 1961, enacted 13-Sep-1961. The exact Act detail page timed out; no original/as-enacted PDF binary was resolved. [Act-number catalogue](https://www.indiacode.nic.in/handle/123456789/1362/browse?etal=-1&offset=5&order=ASC&rpp=5&sort_by=1&type=actno&value=43) · [Act detail](https://www.indiacode.nic.in/handle/123456789/2435?view_type=browse)

## Live repository state

Live main commit: `eadc57ee2c71d78733b211a693d853aa7022cafa`  
Main tree object: `af554c38377c77efbb32f78eafac6637d170b563` (recursive tree response was not truncated; 4,348 entries).

| Measure | Live/current evidence |
|---|---:|
| PDF paths in main tree | 2,718 |
| LFS-pointer-text candidates (small PDF blobs) | 2,451 |
| Git bytes occupied by those pointer texts | 321,223 |
| Ordinary Git PDF paths | 267 |
| Ordinary Git PDF bytes | 258,143,183 |
| Queue records / unique IDs | 908 / 908 |
| Queue direct PDF URLs | 358 |
| Candidate/alternate PDF URL records | 58 (53 candidate-only) |
| Queue records without any PDF URL | 497 |
| Manifest records | 2,708 |
| Manifest unique document IDs / duplicates | 2,706 / 2 |
| Manifest downloaded-status / pending identity | 2,707 / 1 |
| Manifest PDF paths | 2,697 |
| Manifest total declared bytes | 1,816,515,074 |
| Manifest PDF-path declared bytes | 1,811,249,274 |

Current queue blob: `ece35fcf97e1fc85d2d0cea9a57ec2340080dc85` (4,022,961 bytes).  
Current manifest blob: `a1b1f333f39c638b3a9ed61fb1ed36e64e292088` (5,265,965 bytes).

The connector returned empty content bodies for the multi-megabyte queue and manifest, so their JSON was not reparsed in this pass. The latest main commit diff shows timestamp/summary metadata changes only; it does not show a structural queue or manifest change. The carried-forward full inventory and latest summary at 19:16:56 UTC report 908 queued, 0 attempts and 908 remaining. Declared manifest bytes are not a fresh payload rehash.

The last full LFS crosswalk (17:36 UTC, carried forward) recorded 2,430 manifest-matched pointers declaring 1,553,106,091 payload bytes and 21 unmanifested pointer paths. This pass did not rehash all LFS payloads. Pointer-text Git bytes and pointer-declared payload sizes are not interchangeable.

### Protected notifications

The two protected pointer files remain on live main and were not requeued:

- Notification 121/2026: pointer OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, declared payload size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026: pointer OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, declared payload size 929,515 bytes.

Their current pointer text matches the previously verified manifest SHA/size records. The payloads were not freshly re-downloaded or rehashed in this pass.

## GitHub Actions

Latest visible run: [#936](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43281359279)

- Event: `workflow_dispatch` (manual dispatch), attempt 2.
- Run ID: `43281359279`; job ID: `131458238040`.
- Attempt started: 12-Nov-2026 20:07:22 UTC; completed: 20:07:28 UTC.
- Conclusion: failure; zero visible steps; job-step query returned an empty list; log retrieval returned HTTP 404 `BlobNotFound`.
- Collector execution: **not evidenced; no workflow steps ran**. This is a runner/job-startup failure, not a PDF download failure.
- The latest scheduled run remains #935, which also ended in failure before visible steps (latest attempt updated 19:09:37 UTC). The workflow YAML still contains discovery-first schedule `21 * * * *` UTC and `workflow_dispatch`; it was not disabled or paused.

## Ingestion delta

| Metric | This pass |
|---|---:|
| New official releases verified | 0 |
| New queue IDs | 0 |
| New verified PDF binaries | 0 |
| Actual LFS payload bytes added | 0 |
| Collector attempts | 0 |
| Collector media failures | 0 |

No candidate was added based only on an index title. No repository queue/manifest mutation was made.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement history (India Code catalogue confirms Act 43/1961 and 13-Sep-1961 enactment date; exact official detail/PDF remains unresolved).
2. Original Income-tax Act, 2025 versus Finance Act 2026-amended text and commencement history.
3. Annual Finance Acts, Bills and memoranda, especially 2009–2014 and complete Finance Act 2010.
4. Income-tax Rules 1962/2026, all amending notifications and corrigenda.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC notifications, circulars, instructions and orders.
6. Indian-notified DTAAs, TIEAs, MoUs and protocols with signed, entry-into-force and effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment and order bodies; CAPTCHA and official-media/terms blockers remain.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile 21 unmanifested LFS pointer paths and 278 search-index gaps.

**Coverage remains incomplete.** No subject/year catalogue family is declared complete. Continue new-release discovery first on every run, then use any available runner capacity for ingestion and historical backfill. Do not infer runner connectivity from web-reader access.
