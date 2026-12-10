# Live-first official-release and runner audit — 11 November 2026, 05:06 UTC

## Window and outcome

- Discovery window: **2026-11-11T04:22:56Z–05:06:48Z**. Live `main` at start: `c6c0a4c6600d9bdc733347024e5284b6f6368908`.
- New binding tax instruments / new official guidance or form candidates / new substantive tax decision bodies / new queue IDs: **0 / 0 / 0 / 0**.
- New verified PDFs: **0**. Actual LFS payload bytes added: **0**. No repository media was downloaded or uploaded in this pass.
- The current official listings reviewed below did not reveal an unrepresented publication. No candidate was added or requeued. The 9–10 November DGTR items remain already queued and permission-required.

## Fresh official-source sweep

- **Income Tax e-Filing:** the official Latest News listing still shows 06-Nov Notification 141/2026, 03-Nov Notification 139/2026, and the 27-Oct Seventh Amendment Rules proposal. Notifications 141/2026 and 139/2026 are already represented. The 27-Oct item remains a proposal, not enacted Rules. The homepage's integrated-payment-module and FADS service announcements are portal/service updates, not newly published legal instruments. Source: https://www.incometax.gov.in/iec/foportal/latest-news
- **CBIC:** the latest visible Tax Information Portal update remains the 28-Oct batch: 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-UT Tax (Rate), and 09/2026-Central Tax (Rate). These candidates are already represented. Search/listing output was visible, but opening the portal timed out in the web reader; this is not a runner-side test. Source: https://taxinformation.cbic.gov.in/
- **eGazette:** the searchable recent Extraordinary Gazette listing showed 10-Nov rows for Housing and Urban Affairs, a Ministry of Finance government-securities auction, Railways and Road Transport. The Finance auction is not a tax-law instrument. The Gazette detail page timed out; no 11-Nov tax instrument was verified from an alternate official source. Source: https://egazette.gov.in/
- **GST Council:** the latest press release and FAQ remain the 57th Meeting material dated 08-Oct-2026. Council recommendations are nonbinding until implemented by the relevant legal instrument. No later meeting release was found. Sources: https://gstcouncil.gov.in/press-release and https://gstcouncil.gov.in/faq
- **ITAT:** the 10-Nov Notice Board uploads are pronouncement/cause lists and bench/administrative notices, including lists for 11-Nov; they are discovery indexes, not individual judgment/order bodies. No new substantive order PDF was identified. Source: https://itat.gov.in/judicial/notice_board
- **High Courts / Supreme Court:** the Delhi High Court page surfaced a future 16-Nov pronouncement list and previously listed 06-Nov material; no new tax/customs judgment body was verified in this window. The previously queued Delhi CUSAA 132/2022 record remains permission-blocked. No new 10–11 Nov Supreme Court tax judgment body was found in the official search surface. Sources: https://delhihighcourt.nic.in/web/ and https://www.sci.gov.in/
- **DGTR / SETU:** the 9–10 Nov procedural and investigation items remain represented in the queue. They are not newly discovered this pass and remain subject to the recorded prior-permission condition; they were not downloaded.

## Live queue and manifest

- Queue blob SHA: `cb0a34f0d1911aca62780951acc4311174ec9cee`; updated `2026-11-11T04:22:56Z`.
- Queue: **890** records / **890 unique IDs** / **0 duplicates**; **340** direct-PDF URL records; **62** candidate/alternate-URL records (**53 candidate-only**); **497** with neither a direct nor candidate PDF URL; **159** recent-priority records.
- The queue's last recorded portal sweep checked 50 pages, added 0 new candidates and enriched 1 existing record. It recorded four GSTAT index failures, all strict-TLS handshake failures. The legacy `www.incometaxindia.gov.in` headless API was skipped under the existing HTTP 403 cooldown through **2026-11-11T18:43:38Z**.
- Manifest blob SHA: `6ebf82390ffc72553f9f465ad25ff9e8f0b27a13`; updated `2026-11-11T04:23:23Z`.
- Manifest: **2,708** records (**2,707 downloaded-status; 1 pending identity**), **2,697** PDF paths, **1,816,515,074 declared bytes** overall (**1,811,249,274** across PDF paths). Structured media verification is recorded for **33** records / **36,369,157 actual bytes**. These are manifest declarations and recorded verifications, not a fresh full payload rehash.
- The manifest's 04:23:23Z collector summary records 0 attempts, 0 new files, 0 bytes archived and 0 downloader failures, plus 766 permission skips and 15 per-item cooldown skips. This summary predates this check and is **not** an Actions-run result.
- Current live tree crosswalk: **2,718** PDF paths; **2,451** LFS pointer-text blobs (**321,223 pointer-text bytes**); **2,430** manifest-tracked pointers declaring **1,553,106,091 payload bytes**; **267** ordinary-Git PDFs (**258,143,183 bytes**). All manifest PDF paths exist. **21** pointer paths remain unmanifested. Pointer-text sizes are not payload bytes; no full LFS payload rehash was performed.

## Protected notifications

- **Notification 121/2026:** manifest status downloaded; structured media verification says `%PDF-`, first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, **421,278 actual bytes**, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer OID and size match. It was not requeued or freshly downloaded.
- **DGIT(Systems) Notification 3 of 2026:** manifest status downloaded; structured media verification says `%PDF-`, first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, **929,515 actual bytes**, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer OID and size match. It was not requeued or freshly downloaded.
- **Notification 141/2026:** manifest and live pointer agree on SHA-256 `384fa9068d15d5b67abf933f3e6b3b715a8cef7a5af8ca6a8a635fbd38a77061` and **323,675 declared bytes**, but no structured media-verification record is present. It remains a priority LFS recheck, not a newly verified PDF in this pass.

## Actions and execution limits

- Latest [collector run #921](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42960174878) was a `workflow_dispatch` run and failed before runner allocation. Job **130324581763** had `runner_id=0`, blank runner name and zero steps; log retrieval returned 404 `BlobNotFound`. No discovery script, downloader, PDF attempt or runner-side source test executed.
- [Push-triggered run #920](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42958146083) and scheduled [run #919](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42937790514) show the same no-runner/zero-step pattern. The exact platform startup cause is not exposed. This pass therefore had **0 PDF download attempts**; the one run-level failure is not a PDF retrieval failure.
- The authoritative workflow still runs discovery before ingestion and retains hourly cron `21 * * * *` UTC. The collector uses a certifi-backed strict TLS context, keeps hostname checking enabled and sets `CERT_REQUIRED`; no `verify=False` or unverified SSL context is present in the live script. No workflow or collector code change was warranted without runner evidence.

## Source reachability — distinguish web from runner

- Web/listing surfaces responded for `www.incometax.gov.in`, `gstcouncil.gov.in`, `itat.gov.in`, `delhihighcourt.nic.in`, India Code and Legislative Department search results. These observations do **not** establish GitHub Actions runner reachability.
- CBIC Tax Information Portal search results were visible, but direct page open timed out. eGazette search results were visible, but direct page open timed out; prior runner evidence remains `SSL: CERTIFICATE_VERIFY_FAILED`. Do not disable TLS verification.
- Stored blockers remain: `www.incometaxindia.gov.in` HTTP 403 cooldown through 18:43:38Z; four `gstat.gov.in` strict-TLS handshake failures; prior `taxinformation.cbic.gov.in` issuer-chain failure/direct timeout; CESTAT final-order CAPTCHA; `egazette.gov.in` strict-TLS certificate failure/cooldown; and per-item retry cooldowns for `egazette.gov.in` and `www.naa.gov.in`.
- No runner was allocated, so no host can be newly marked as working or failing **from the runner** in this pass.

## Historical backfill

- The original as-enacted Income-tax Act, 1961 remains unresolved. India Code confirms Act 43 of 1961, enacted **13-Sep-1961**, with general enforcement from **01-Apr-1962**; its available `a1961-43.pdf` is an amended/consolidated text with later insertions/notes, not the original as-enacted Gazette copy. The original-text candidate is already queued without a verified binary URL. Sources: https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search and https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile
- The original central Finance Act, 2010 (Act 14 of 2010) binary remains unresolved. Its pending historical candidate is already queued without a verified official PDF URL. Explanatory Circular 01/2011 is not the enacted Act; third-party mirrors were not used.
- Other highest-value gaps remain: as-enacted Income-tax Act 2025 and commencement/version history; Finance Acts/Bills/memoranda by year, especially 2009–2014; complete Income-tax Rules 1962/2026 and amendments/corrigenda; original GST Acts and post-2017 amendments plus CBIC series; treaty/protocol corpus; substantive SC/HC/ITAT/CESTAT/GSTAT decisions; and a full LFS payload/identity rehash.
- No historical candidate or complete official historical PDF URL was added this pass. Coverage remains incomplete; no subject/year catalogue family is closed.

## Files and hashes at start of check

- `main`: `c6c0a4c6600d9bdc733347024e5284b6f6368908`
- `research/download-queue.json`: `cb0a34f0d1911aca62780951acc4311174ec9cee`
- `research/download-manifest.json`: `6ebf82390ffc72553f9f465ad25ff9e8f0b27a13`
- `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`
- `research/source-registry.json`: `9964f70b2fd50e6a5fa3f0f2344edd6b386d7dbb`
- `research/COVERAGE.md`: `c8af374aca3f69b2960264d826129efa78af21e8`
- `research/backfill-plan.md`: `9d52144bb957af45049485b1f85aa3fde157a1ef`
- `research/LATEST.md` before this report update: `177ce51d572e14ea3faf9c9f7ef2921c2e1dfdad`
