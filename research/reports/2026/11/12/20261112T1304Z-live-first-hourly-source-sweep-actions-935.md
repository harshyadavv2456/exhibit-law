# 12 November 2026 — live-first hourly source sweep and Actions #935 audit

Checked at **2026-11-12 13:04 UTC (18:34 IST)**. New-release discovery was performed before reviewing historical coverage. The preceding checkpoint was 12:04:51 UTC.

## Live repository state

- Main at start: `03d24e0ff6349b02898b804eac9944781dc53fdc`
- Main tree: `72d53200831eb3c9a3af2724f4b961ab1a2d47dc`
- Live blob SHAs at start:
  - `research/download-queue.json`: `f6c336ed665dfd6c83b32a8793ab38e7183d0f6d` (4,020,794 bytes)
  - `research/download-manifest.json`: `c5a881c9c3018ad7374b148a7c299c868e72a81d` (5,265,970 bytes)
  - `research/source-registry.json`: `6f6de09419ed7735ab53edbf018a416b391e7c84` (3,524,862 bytes)
  - `research/COVERAGE.md`: `9911b8cabb79fc338ddbb1983bdf21fc548b45de` (592,280 bytes)
  - `research/backfill-plan.md`: `b47093ee5b3495c7c4776c0090839a71fdff0c09` (156,957 bytes)
  - `research/LATEST.md`: `f00d4a7bf2118e26d008943e7104b1564584163e` (33,839 bytes)
  - `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

### Queue and manifest

- Queue: **907 records / 907 unique IDs / 0 duplicates**; 357 direct PDF URLs; 58 candidate/alternate URL records (53 candidate-only); 497 records without any PDF URL. The live queue was last updated at 12:21:00 UTC.
- Manifest: **2,708 records** (2,707 `downloaded`; 1 `pending_identity_verification`), 2,697 PDF-path records; **1,816,515,074 total declared bytes** and **1,811,249,274 PDF-path declared bytes**. The live manifest was last updated at 12:21:29 UTC.
- The manifest's 12:21:29 UTC summary is a pre-existing metadata snapshot, not a post-run result for Actions #935. It records 0 candidate attempts, 0 new files, 0 downloaded/archived bytes and 0 candidate failures; 783 permission skips; 15 item retry-cooldown skips (`egazette.gov.in`, `www.naa.gov.in`); and a manual cooldown for `www.incometaxindia.gov.in` through 19:21:00 UTC after 11 HTTP 403 responses.
- No queue document or manifest document record was changed in this pass.

## New official-release discovery

**No new binding Indian tax-law publication, new substantive tax judgment/order body, or new official guidance version was verified after the 12:04:51 UTC checkpoint. No new queue ID was added.** This is a result of the sources successfully inspected, not a claim that inaccessible catalogues were exhaustively searched.

- **Income Tax Department:** the official e-Filing Latest News page still shows Notification 141/2026 (instrument dated 4-Nov-2026; listed 6-Nov; effective 1-Apr-2026) and Notification 139/2026 (instrument dated 30-Oct; listed 3-Nov). The 27-Oct Seventh Amendment Rules item is a proposal, not enacted Rules. No later statutory entry was visible. Source: [Income Tax Department Latest News](https://www.incometax.gov.in/iec/foportal/latest-news).
- **CBIC:** the official Tax Information search surface still exposes the 28-Oct-2026 rate-notification batch, including 10/2026 Central/Integrated/Union Territory Tax (Rate) and 09/2026 Central Tax (Rate). The portal's direct open timed out. Existing candidate-only records for Circular 265/11/2026-GST and Circular 266/12/2026-GST already have official `view-pdf` URLs, but direct opens returned timeout and 502 respectively. Their PDF first pages and publication dates were not verified; neither was treated as archived or added again. Sources: [CBIC Tax Information](https://taxinformation.cbic.gov.in/) and [CBIC-GST](https://cbic-gst.gov.in/).
- **CBIC-GST HSNS:** the visible list remains Notification 03/2026, 02/2026, 01/2026 and Advisory 09/2026 dated 5-Jun-2026. No newer item surfaced.
- **GST Council:** the latest substantive entries remain the 57th Meeting recommendations press release and related FAQ concerning the 8-Oct-2026 meeting. Recommendations are not operative amendments until implemented through appropriate legal instruments. Source: [GST Council — What's New](https://gstcouncil.gov.in/what-s-new).
- **eGazette:** the official search surface's 12-Nov-2026 recent extraordinary entries are Ministry of Road Transport and Highways notifications (Gazette IDs 277855, 277856, 277857 and 277859 (four entries)); no Ministry of Finance/Department of Revenue tax item was identified. Direct site open timed out. Prior runner-side `SSL: CERTIFICATE_VERIFY_FAILED` remains documented; TLS verification was not bypassed. Source: [eGazette](https://egazette.gov.in/).
- **Supreme Court:** the displayed latest judgments are dated 6-Nov-2026; the latest-orders page shows 5-Nov orders uploaded 10-Nov. No new tax-specific judgment/order body was identified. Source: [Supreme Court of India](https://www.sci.gov.in/).
- **ITAT:** current official search results show 10-Nov uploads of 11/12-Nov pronouncement and cause lists/administrative notices, not signed individual order bodies. The direct notice-board open timed out. No new substantive tax decision body was verified. Source: [ITAT Notice Board](https://itat.gov.in/judicial/notice_board).
- **India Code migration:** the official legacy `indiacode.nic.in` root now displays a migration notice directing users to `https://indiacode.gov.in/`. The new official root responded but returned no readable lines; no new Act/Bill catalogue record or binary was resolved. This is a source-routing observation, not a newly discovered legal instrument. Sources: [legacy migration notice](https://www.indiacode.nic.in/) and [canonical India Code](https://indiacode.gov.in/).
- **MEA treaty database:** [the official treaty page](https://www.mea.gov.in/treaty.htm) returned HTTP 403. Search did not surface a new tax treaty/protocol; no third-party treaty copy was used.
- **CESTAT:** its final-order search remains CAPTCHA-gated in the prior official-source observations; it was not retested during this pass. No CAPTCHA was bypassed.
- **DGTR:** three 12-Nov procedural customs/trade-remedy extension letters are already in the live queue and in the manifest's permission-skip list. They are procedural notices, not duty-imposition notifications or enacted tax law. No duplicate was added and no binary was fetched.

## PDF media and Git LFS

- New verified PDFs: **0**.
- Actual LFS payload bytes added: **0**.
- Candidate download attempts: **0**; candidate download failures: **0 evidenced**, because no candidate download was attempted. The Actions job failure below is a pre-runner workflow failure, not a failed PDF retrieval.
- Current tree: 2,718 PDF paths; 2,451 LFS pointer-text files occupying 321,223 Git-tree bytes; 267 ordinary-Git PDFs occupying 258,143,183 Git bytes.
- 2,430 manifest-tracked LFS pointers declare 1,553,106,091 payload bytes. There are 21 pointer paths absent from the manifest (one official Finance Act 2025 alias and 20 sample assets, including synthetic examples). Pointer-text size and manifest-declared payload size are not new LFS bytes and do not prove that a payload was uploaded in this run.

### Protected notifications rechecked

- **CBDT Notification 121/2026:** manifest status remains `downloaded`; its stored media-verification record is `verified`, records a `%PDF-` signature and first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”, 421,278 actual bytes and SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The current LFS pointer text has the same OID and size.
- **DGIT(Systems) Notification 3 of 2026:** manifest status remains `downloaded`; its stored media-verification record is `verified`, records a `%PDF-` signature and first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”, 929,515 actual bytes and SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The current LFS pointer text has the same OID and size.
- Neither was requeued. Their existing verified payload records date to 1-Nov-2026; the underlying LFS payloads were not rematerialized again during this pass.

## GitHub Actions and runner connectivity

- Latest workflow: [run #935](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43221705551), scheduled event, created 12:51:06 UTC, completed 12:51:11 UTC with conclusion `failure`.
- Job 131194562083 had runner ID 0, no runner name and **zero steps**. Job-log retrieval returned 404 `BlobNotFound`. GitHub therefore exposes no underlying infrastructure cause beyond failure before runner allocation.
- The collector did not execute. No runner-side host checks, queue processing, candidate downloads, PDF validation or LFS upload occurred in that Actions run.
- The workflow still declares discovery-first hourly cron `21 * * * *` UTC. The workflow schedule and strict TLS setting were not changed.
- Browser-side official pages that responded: `www.incometax.gov.in`, `cbic-gst.gov.in`, `gstcouncil.gov.in`, `sci.gov.in`, and the India Code legacy migration page. Search surfaces for eGazette and ITAT responded, but their direct pages timed out. Direct Tax Information Portal retrieval timed out; its two queued PDF endpoints returned timeout/502. MEA treaty page returned 403.
- Runner-side reachability was **not** updated because no runner was allocated. Previously documented runner blockers remain: eGazette certificate verification failure; CBIC/CBIC courier TLS handshake timeouts; GSTAT TLS handshake failure; and the legacy Income Tax host's active 403 cooldown. These were not freshly probed from Actions.

## Historical backfill status

No historical item was processed because the collector did not run. The highest-value open gaps remain:

1. Original/as-enacted Income-tax Act, 1961 and full amendment/commencement history.
2. Original Income-tax Act, 2025 Gazette text and commencement/version history.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and the complete Finance Act 2010.
4. Income-tax Rules 1962 and 2026, including amending notifications, forms and corrigenda.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts and CBIC notifications, circulars, instructions and orders.
6. Indian-notified DTAAs, TIEAs, MoUs and protocols with signed, entry-into-force and effective dates.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgments and orders, reconciled by subject and year.
8. Annual forms, instructions, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointer paths and 278 search-index gaps.

India Code's legacy-to-canonical host migration is now confirmed, but the new host's catalogue/API route remains unreadable from this browser check and has not been tested from a runner. The original Income-tax Act 1961 and complete Finance Act 2010 remain unresolved. No subject/year catalogue family is complete.

## Run delta

- New verified binding tax-law publications: **0**
- New substantive official tax judgment/order bodies: **0**
- New guidance versions: **0**
- New queue candidates: **0**
- New verified PDFs: **0**
- Actual LFS payload bytes added: **0**
- Candidate download attempts/failures: **0 / 0 evidenced**
- Actions workflow failures: **1 pre-runner failure** (run #935; no steps/logs)
- Historical backfill items processed: **0**
- Coverage: **incomplete; no subject/year family declared complete**

Structured source observations: [13:04 UTC source-registry addendum](../../../../source-registry-addenda/2026-11-12-1304Z-live-first-hourly-source-check.json).
