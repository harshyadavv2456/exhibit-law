# NeuroTrom — hourly live-first tax-law source audit

**Checked:** 25 November 2026, 16:42 IST / 2026-11-25T11:12:44Z  
**Window:** 2026-11-25T08:35:00Z to 2026-11-25T11:12:44Z  
**Priority:** newly published official material first; historical backfill second

## Release discovery

- **New in-scope publications confirmed in this interval: 0.** This means none was verified from the sources successfully checked; eGazette's live index and runner-side checks remain incomplete.
- Income Tax Department [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) still displays the latest dated statutory cards as Notification 141/2026 (dated 4-Nov, posted 6-Nov) and Notification 139/2026 (dated 30-Oct, posted 3-Nov). Its 27-Oct card calls the Seventh Amendment Rules “proposed,” but the linked official Notification 137/2026 / G.S.R. 901(E), dated 19-Oct, is the final issued rule notification; it is already manifested and was not requeued.
- [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) still shows 10/2026-Central Tax (Rate), dated 28-Oct-2026, as its latest visible update.
- [GST Council press-release index](https://gstcouncil.gov.in/press-release) shows the 57th Meeting recommendations dated 8-Oct-2026. The recommendations/FAQ are nonbinding unless implemented through a competent legal instrument. The 57th-meeting FAQ is already in the queue at https://gstcouncil.gov.in/sites/default/files/2026-10/faqs_on_recommendations_made_in_57th_gst_council_meeting_0.pdf; it is a 47-page official FAQ, not a new release in this interval. Meeting date is not treated as FAQ publication date.
- Supreme Court order-search results show upload activity on 25-Nov-2026 (latest surfaced upload time 14:32 IST), but no new substantive tax judgment body was verified. The dynamic [Latest Orders](https://www.sci.gov.in/latest-orders/) reader returned “No records found” in this pass.
- ITAT's official homepage surfaced revised cause lists and hearing notices for 25-Nov, not a new substantive merits judgment.

## Official-source resolution for existing CBDT candidates

The existing queue already contains these 16-Nov-2026 notifications. Official Gazette PDFs were opened and extracted text matched the Gazette ID, CBDT identity, date, notification number and named entity:

| Instrument | Official Gazette PDF | Identity |
|---|---|---|
| Notification 142/2026, S.O. 6239(E) | https://egazette.gov.in/WriteReadData/2026/277953.pdf | CG-DL-E-16112026-277953; Joint Plant Committee; savings/section 10(46) of 1961 Act |
| Notification 143/2026, S.O. 6240(E) | https://egazette.gov.in/WriteReadData/2026/277952.pdf | CG-DL-E-16112026-277952; Joint Plant Committee; Schedule III / section 11 of 2025 Act |
| Notification 144/2026-CBDT, S.O. 6241(E) | https://egazette.gov.in/WriteReadData/2026/277951.pdf | CG-DL-E-16112026-277951; Tata Memorial Centre; section 45 research approval |

Notification 144 also resolves to the official Income Tax Department-hosted PDF: https://www.incometaxindia.gov.in/documents/d/guest/notification-no-144-2026-pdf. The queue entries already exist; no new IDs were needed.

**Media/rights status:** web-extracted official PDF text is not collector-side binary validation. No raw binary was downloaded by the collector, no `%PDF-` signature, actual bytes, SHA-256 or LFS payload was verified here. Existing rights holds for the legacy Income Tax Department host remain. The eGazette URLs are official alternate locators, but runner-side TLS and terms checks remain pending. These items are not marked archived.

Gazette 278148 remains a third-party-only lead and is not accepted or queued. Notifications 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.

## Live repository evidence

Repository: `harshyadavv2456/NeuroTrom-legal`  
Main SHA before attempted metadata update: `19f224a324ad928a25180d7e0e433a64d1d6fa63`

| File | Live blob SHA | Tree size |
|---|---|---:|
| `research/download-queue.json` | `b9a1c4519618373d9d3a99e660603f16ebf1cdde` | 3,988,111 bytes |
| `research/download-manifest.json` | `5a430f0357cffd7fc773a3e4df1f08ffd103b866` | 5,310,878 bytes |
| `.github/workflows/ingest-official-pdfs.yml` | `0739c35bcdef02cc511fc8e47218dba91e8b0df8` | 19,260 bytes |

Queue parsed directly from its Git blob: **1,038 documents, 1,038 unique IDs, 0 duplicate IDs**. Its last stored update/check is 2026-11-23T11:39:52Z. The last stored check recorded 0 new publications, 1 official-source-resolution lead, 0 verified PDFs and 0 LFS bytes; it enriched Notification 143/144 and Gazette 278085. The stored integrity audit is older (17-Nov; 955 records), so it is stale relative to the current 1,038-record queue.

Manifest parsed directly from its Git blob: **2,716 records / 2,714 unique IDs / 2 duplicate records; 2,715 downloaded-status and 1 pending_identity_verification; 2,559 attempts**. Manifest last updated 2026-11-21T09:35:15Z. Summing the downloaded-status `bytes` fields gives **1,819,847,426 declared bytes across all records** and **1,819,348,738 across unique records**. These are manifest declarations, not verified LFS payload bytes.

The manifest's stored last-run summary (21-Nov) says 0 attempts, 0 new files, 0 bytes, 0 failures and 890 permission skips. It is stale telemetry, not this run's Actions result.

Pointer text for Notification 121/2026, DGIT(Systems) Notification 3/2026 and Notification 137/2026 was fetched. Each pointer's SHA-256 OID and size match its manifest record (421,278; 929,515; and 2,070,763 bytes respectively). Their underlying LFS binaries were not re-downloaded this run; pointer match alone does not prove current payload integrity.

## Workflow and blockers

- Workflow declares hourly cron `21 * * * *` UTC, strict TLS, discovery before ingestion, and PDF/LFS identity checks.
- Connected GitHub functions do not expose a repository-wide Actions run listing or workflow dispatch. No new run was triggered or verified; attempt/failure counts are **unknown**, not zero. The last previously reported retrievable run #1009 failed before its first step; this was not independently refreshed in this pass.
- e-Filing, CBIC portal, GST Council index/FAQ PDF, and official eGazette PDFs 277951/277952/277953 were readable through web research.
- eGazette home/listing timed out. Runner-side TLS was not probed; the known certificate-verification issue remains unresolved and TLS was not weakened.
- The queue metadata update to record the three official Gazette alternate URLs and this source check was attempted twice through the normal authenticated Contents API; both calls returned an HTTP/2 body-read transport error. A subsequent live read confirmed main and the queue blob SHA were unchanged. No queue mutation is claimed.

## Historical backfill

No historical catalogue family was reconciled and no historical PDF was ingested. Highest-value gaps remain the original Income-tax Rules, 1962 / S.O. 969(E) and amendment chain; year-wise Finance Acts/Bills/memoranda (especially 2009–2014); the 2025 Act/2026 Rules transition; GST Acts and post-2017 amendment chain; treaties/protocols; annual forms/schemas/validation rules; and substantive searchable SC/HC/ITAT/CESTAT/GSTAT judgments.

**Result:** 0 new verified PDFs, 0 actual LFS bytes added, 0 confirmed queue IDs added, 0 manifest records added. Coverage remains incomplete.

## Actions run verification (refreshed after initial report)

The current workflow-run list endpoint was accessible through the authenticated GitHub API. Latest run observed:

- [Run #1016](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45546210699), event `schedule`, created 25-Nov-2026 04:21:24Z, head `8c088e55002c8f131a58b2bb5a67b9aac6fb28ed`.
- Attempt 1 failed in 2 seconds before a runner was assigned: job 138976345838, `runner_id=0`, empty steps.
- Attempt 2 failed in 6 seconds (started 08:15:46Z, completed 08:15:52Z): job 139069776416, `runner_id=0`, `steps=null`.
- The authorized job-log endpoint for attempt 2 returned GitHub's `404 BlobNotFound`; attempt 1 job metadata confirms no steps and no runner. Exact platform failure reason is unavailable from the exposed job/log payloads.
- Therefore the workflow did not reach checkout, discovery, PDF download, validation or LFS upload in either attempt. **Collector attempts: 0 by the job; newly verified PDFs: 0; LFS bytes: 0.** This is distinct from the external source checks performed in this report.

### Additional normal GitHub API retries — latest run attempt 4

Run #1016 remained the latest run in the repository's Actions list. Its first two attempts failed before runner assignment. I used the authorized `rerun_failed_workflow_run_jobs` action twice to retry the failed job:

- Attempt 3: job 139168797832, failed at 2026-11-25T11:21:25Z; `runner_id=0`, no steps.
- Attempt 4: job 139168958990, failed at 2026-11-25T11:21:40Z; `runner_id=0`, no steps.
- Attempt 4 is the latest observed status: run #1016 completed with failure, attempt 4. Repeated runner-assignment failure persisted; exact GitHub platform cause and job log are unavailable (log endpoint returns 404 BlobNotFound).

The scheduled run has not reached the collector in any of four attempts. No download/validation/LFS upload occurred. No further rerun was started in this pass.
