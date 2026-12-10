# Live-first official release and archive audit — 10 November 2026, 19:08 UTC (11 November 2026, 00:38 IST)

## Scope and result

Discovery window: **2026-11-10 17:15:59Z to 19:08:12Z**, following the previous recorded successful source check.

- New binding tax instruments verified: **0**
- New substantive tax judgment/order bodies verified: **0**
- New official guidance candidates verified: **0**
- New queue IDs: **0**
- New historical queue IDs / alternate complete official PDF URLs resolved: **0 / 0**
- New verified PDF binaries: **0**
- Actual new LFS payload bytes: **0**

No repository queue or manifest record was changed in this check. The 10-Nov DGTR Copolymer Polyol timeline-extension document and Copper Tubes/Pipes PUC/PCN methodology document were reconfirmed on the official DGTR listing; both already exist in the queue and both remain subject to the DGTR prior-permission reproduction condition. The 09-Nov Aluminium Extrusion and Clavulanic Acid entries were also already represented. SETU's row showing **12-Nov-2026** is future-dated relative to this check and was not treated as published.

## Live repository snapshot

- Repository: `harshyadavv2456/NeuroTrom-legal`, branch `main`
- Main commit at check start: `a6cae4489586efe522d0164a6e99f88420fa68fc`
- Root tree SHA: `ea049867bc695438da19e8108c50225916f22723`; 4,300 entries; recursive response not truncated.
- Blob SHAs at check start:
  - `research/download-queue.json`: `f523c3eb7518701e4c7a7602d408ce8bd247f972`
  - `research/download-manifest.json`: `f63ea01fb1f13557f9cd1e2f31d710f5492eee84`
  - `research/source-registry.json`: `66590d8e5df2db4e5b8a0f9705161b6326ccb130`
  - `research/LATEST.md`: `588eddafeb850b7d96e0f5358e4c1dfdf396cdbc`
  - `research/COVERAGE.md`: `1ca2b3086a2fbd45ff0fd613916363102ee993c7`
  - `research/backfill-plan.md`: `5c5f5052c36be3b5dec455d9bd6adb6939f92e95`
  - `.github/workflows/ingest-official-pdfs.yml`: `61c0968cde5001f7bba0e2ddeae02926a46642f3`
  - `scripts/ingest_official_pdfs.py`: `bedac706e0372bad5888121b642f1d094cd56bb2`

### Queue and manifest

- Queue: **890 records**, **890 unique IDs**, **0 duplicates**; 340 direct PDF URLs; 58 candidate-URL records; 497 without a direct or candidate PDF URL.
- Manifest: **2,708 records**; **2,707** status `downloaded`; **1** `pending_identity_verification`; **2,697 PDF paths**; **1,816,515,074 declared bytes**.
- The manifest's last collector summary is timestamped **18:45:04Z**: 15 attempted entries, 15 failures, 0 new files, 0 bytes downloaded, 0 bytes archived, 766 permission skips and 0 source-cooldown skips. The 15 recorded failures were 8 eGazette first-page identity mismatches, 6 NAA first-page identity mismatches and 1 NAA response that was not a PDF. These are manifest-recorded attempts; they are **not** attributed to Actions run #917.

### PDF/LFS crosswalk

A fresh read-only crosswalk of the live recursive tree found:

- 2,718 PDF paths in the Git tree.
- 2,451 LFS pointer-text blobs (321,223 pointer-text bytes); 2,430 are tracked by manifest records, with **1,553,106,091 declared LFS payload bytes**.
- 267 ordinary-Git PDF blobs totalling **258,143,183 bytes**.
- All 2,697 manifest PDF paths exist in the live tree.
- 21 PDF paths are unmanifested: one Finance Act 2025 pointer and 20 sample/fixture PDFs.

Pointer-text sizes and manifest-declared payload sizes are not a fresh download or rehash of the LFS payloads. The 33 structured `media_verification.status=verified` records represent 36,369,157 recorded actual bytes; that is a partial structured audit, not full-corpus verification.

### Protected records — not requeued

- **CBDT Notification 121/2026**: manifest status `downloaded`; 421,278 bytes; SHA-256 and current LFS pointer OID both `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size 421,278; structured media verification records `%PDF-` and first-page identity “CBDT Notification No. 121/2026, G.S.R. 830(E)”.
- **DGIT(Systems) Notification 3 of 2026 / Form 98**: manifest status `downloaded`; 929,515 bytes; SHA-256 and current LFS pointer OID both `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size 929,515; structured media verification records `%PDF-` and first-page identity “DGIT(Systems) Notification No. 3 of 2026, Form 98”.

Both records are absent from the live queue. Their structured binary verification timestamp is 2026-11-01T23:17:11Z. This run checked the live manifest and pointer texts; it did not freshly materialize or rehash either LFS payload.

Income-tax Notifications **139/2026** and **141/2026** are also already in the manifest with status `downloaded`; 139/2026 has a structured verified-media record and 141/2026 has `first_page_identity_verified=true`. Neither was added to the queue.

## Official source checks

Web/search-side observations are not GitHub Actions runner reachability tests.

| Official host | Observation in this check | Result / limitation |
|---|---|---|
| `www.incometax.gov.in` | Latest News page shows 06-Nov Notification 141/2026 (dated 04-Nov; effective 01-Apr-2026) and 03-Nov Notification 139/2026 (dated 30-Oct). | Responded; both instruments already in the manifest. 27-Oct Seventh Amendment Rules item remains a proposal, not enacted law. |
| `taxinformation.cbic.gov.in` | Search surface shows latest visible dated item 10/2026-Central Tax (Rate), 28-Oct-2026. | Search result visible; current direct binary/runner retrieval not verified. Prior direct 502/issuer-chain issue remains. |
| `cbic-gst.gov.in` | Official CBIC-GST surface responded in search. | No newer dated tax instrument than already represented items verified. |
| `gstcouncil.gov.in` | Press Release page shows the 57th GST Council recommendations dated 08-Oct-2026 and related FAQs. | Responded; recommendations remain nonbinding until implemented by operative instruments; existing material is represented. |
| `dgtr.gov.in`, `setu.dgtr.gov.in` | Official listings show 10-Nov DGTR procedural releases and 09-Nov items. | Responded; current entries already queued. DGTR reproduction permission condition remains a gate. A 12-Nov SETU date was held as future-dated. |
| `sci.gov.in` | Latest Orders page shows uploads on 10-Nov, including orders dated 29-Oct and 05-Nov. | Responded; visible matters inspected did not establish a new tax judgment body. |
| `itat.gov.in` | What's New / Notice Board search listings show 10-Nov pronouncement and bench/cause-list entries, including a Mumbai list for 11-Nov. | Listing/index only; no new individual substantive order body verified. Direct page access was intermittent. |
| `egazette.gov.in` | Search index surfaced 10-Nov Gazette rows, including a Ministry of Finance row labelled only “Publication of Notification”. | Index/title alone was not used to classify or queue a tax instrument. Direct open was disabled/intermittent; prior runner `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. TLS verification was not bypassed. |
| `cestat.gov.in` | Final-order search remains CAPTCHA-gated. | No CAPTCHA bypass. |
| `gstat.gov.in` | Prior strict-TLS issuer-chain failure remains in source history. | Not retested from a runner because Actions did not allocate one. |
| `www.naa.gov.in` | Recent manifest attempts include identity mismatches and one non-PDF response. | No archive-grade media accepted from those attempts. |

## Actions status

- Latest inspected ingestion run: [run #917](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42876683095), ID `42876683095`, head SHA `24409b82332d5948d4925cb86c2fdaec34aa0dd1`.
- Conclusion: **failure**. Its job had an empty step list; log retrieval returned HTTP 404 `BlobNotFound`. No collector steps, runner-side source probes or ingestion ran. The root cause is not exposed by the available Actions metadata.
- Run #916 also failed before visible steps. The workflow YAML still contains hourly cron `21 * * * *` UTC. No pause/disable action was taken.

## Historical backfill findings

No historical queue ID or complete official binary URL was added. The following official-source checks did not close the principal gaps:

1. The India Code-hosted `Finance Act, 2010 (Act No. 14 of 2010)` file found at [this official upload](https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification) contains only the Central Sales Tax Act amendment extract (sections 78–79), not the complete enacted Finance Act. It is not a substitute for the full Act.
2. Official CBDT Circular No. 1/2011 at [India Code upload](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_1_2011_dated_6_4_2011.pdf&type=circular) explains the Finance Act, 2010; it is explanatory guidance, not the enacted Act.
3. The Income Tax Department's [section 1 page](https://www.incometaxindia.gov.in/w/section-1-5) is a consolidated Income-tax Act, 1961 version as amended by Finance Act, 2010, not the original as-enacted Gazette text.

Highest-value gaps remain: original as-enacted Income-tax Act, 1961 and amendment/commencement history; Income-tax Act, 2025 as-enacted text and commencement/version history; complete central Finance Acts 2009–2014; complete Income-tax Rules 1962/2026 with amendments and corrigenda; original GST Acts and CBIC notifications/circulars/orders; treaties/protocols; substantive SC/HC/ITAT/CESTAT/GSTAT decision bodies; and a full LFS payload/signature/first-page/final-URL/hash audit.

**Coverage remains incomplete.** No completeness claim is made.

## Pipeline code review (read-only)

The current authoritative workflow is discovery-first and preserves the required safety checks:

- `.github/workflows/ingest-official-pdfs.yml` still declares `workflow_dispatch` and hourly cron `21 * * * *` UTC.
- After checkout and live-main refresh, it runs `refresh_egazette_live_discovery.py` (continue-on-error), then `queue_official_portal_backfill.py`, Supreme Court tax-order discovery, historical Gazette queue expansion and metadata reconciliation **before** `verify_priority_lfs.py` and `ingest_official_pdfs.py`.
- The eGazette discovery step's continue-on-error setting allows other official portal/court discovery to continue if eGazette is unavailable.
- The downloader's `strict_tls_context()` builds a default SSL context with certifi and `CERT_REQUIRED`; it does not disable certificate verification. `download_one()` checks the `%PDF-` signature/content type and first-page identity before returning media.
- Downloader priority sorting ranks explicit live/recent official releases ahead of recent dated items, unclassified items and explicit historical backfill. Per-host and per-item cooldowns and the collection-permission guard are present.
- Priority LFS media is pulled with Git LFS before the downloader; the workflow commits through the Git CLI/Git LFS path, not the GitHub Contents API.
- No pipeline code change was made: Actions run #917 failed before any step executed, so its failure is not evidence of a collector-code defect.

