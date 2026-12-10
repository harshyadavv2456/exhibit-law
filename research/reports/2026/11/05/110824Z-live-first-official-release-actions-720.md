# Live-first official-release and archive-integrity checkpoint

**Checked:** 5 November 2026, 16:38:24 IST / 11:08:24 UTC  
**Repository at start:** `d1de7ae4442ee643be49e6dfae6782c6143a376b`  
**Tree at start:** `30764e2df8f09f01732b20b5d759046f648551bd` (4138 entries; recursive response untruncated)

## Executive result

- New primary-verified tax-law instruments in this discovery interval: **0**.
- New substantive tax judgments/orders: **0**.
- New queue IDs: **0**.
- New verified PDFs in scheduled Actions run #720: **0**.
- Actual new LFS bytes in #720: **0**.
- A separate manual Actions run #719 immediately before it archived **Notification 139/2026**, adding one verified PDF of **320,031 bytes**.
- The queue remains **383 unique candidates**. No candidate was removed or added in this checkpoint.
- Historical catalogue coverage remains incomplete.

## Current official-source sweep

| Authority | Current observation | Archive treatment |
|---|---|---|
| Income Tax Department | Latest News page's newest dated item is 3-Nov-2026: Notification 139/2026, G.S.R. 961(E), dated 30-Oct-2026, introducing Rule 189A and Form 112A | Now downloaded and verified in manifest; no longer queued |
| CBIC Tax Information Portal | Latest visible dated batch is 28-Oct-2026: Notification 09/2026-Central Tax (Rate), and Notification 10/2026-Central Tax (Rate), Integrated Tax (Rate), and Union Territory Tax (Rate) | Four corresponding candidates already exist in queue; direct PDF identity/issue/effective dates not independently verified; no new IDs |
| eGazette | Gazette 277668, dated 4-Nov-2026, Ministry of Finance TDS-exemption listing | Existing candidate; exact PDF URL remains pending binary/first-page verification and source cooldown |
| GST Council | 57th meeting recommendations, 8-Oct-2026 | Recommendations remain nonbinding until implemented by operative instruments |
| Supreme Court | Latest Orders/decisions endpoint yielded no new substantive tax order in this sweep | No new case candidate |
| ITAT | 5-Nov cause lists and pronouncement schedules visible | Listings are not individual judgments/orders |
| GSTAT | Current administrative updates visible; E-Journal coverage shown through 31-Aug-2026 | No new substantive judgment verified; runner TLS failures persist |
| DGTR | 5-Nov-2026 T-Shaped Elevator/Lift Solid Guide Rails deadline-extension notice is already queued | Procedural trade-remedy notice, not a duty-imposition instrument; DGTR website policy requires prior email permission before reproduction |
| CESTAT | Search remains CAPTCHA-gated | No CAPTCHA bypass |

Primary catalogue URLs:
- Income Tax Latest News: https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- GST Council press releases: https://gstcouncil.gov.in/press-release
- eGazette 277668 PDF URL: https://egazette.gov.in/WriteReadData/2026/277668.pdf
- eGazette 277456 PDF URL: https://egazette.gov.in/WriteReadData/2026/277456.pdf
- Supreme Court Latest Orders: https://www.sci.gov.in/latest-orders/
- ITAT What's New: https://itat.gov.in/page/whatsnew
- GSTAT What's New: https://gstat.gov.in/Whats-new
- DGTR: https://dgtr.gov.in/en

The CBIC portal's 28-Oct date is an official index/listing observation. Secondary copies report 27-Oct instrument dates and 1-Nov commencement for some rate notifications, but those dates were **not** promoted to verified legal metadata because the primary PDF text was not retrieved. The six 09/10-series CBIC queue records remain rights/identity-held; the four visible index entries above are already represented. No third-party mirror was used.

## Actions evidence

### Run #719 — manual dispatch, completed successfully

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42011933836

- Attempts: 1
- Failures: 0
- New verified PDFs: 1
- Actual bytes archived to LFS: 320,031
- Document: CBDT Notification 139/2026, G.S.R. 961(E)
- Official source/final URL: https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-No-139-2026.pdf
- Actual PDF signature, parsed first-page identity, byte count and SHA-256 were verified.
- SHA-256: `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a`
- LFS pointer: 131 bytes; OID and size match the manifest.

### Run #720 — scheduled execution, completed successfully

https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/42016142537

- Attempts: 0
- Failures: 0
- New verified PDFs: 0
- Actual new LFS bytes: 0
- Permission skips: 313
- Source-cooldown skips: 8; manual host-cooldown metric also reports 8 (not added as a separate failure count)
- Per-item retry-cooldown skips: 1
- Priority LFS verification outcome: success
- Portal discovery checked 40 pages; 0 new candidates were queued.
- Five index failures were reported: four GSTAT endpoints and one CBIC HSN explorer endpoint.

The manifest's embedded last-run summary remains the committed #719 ingestion summary at 10:37:21Z. #720 produced no media or content delta, so its log-only no-op result is recorded here rather than creating a manifest-only commit.

## Live archive snapshot

- Manifest records: **2,705**
- Downloaded records: **2,704**
- Pending records: **1** — Titanium Dioxide Gazette 277401, still awaiting first-page identity verification
- PDF records: **2,694**
- Non-PDF schema JSON records: **11**
- Manifest-declared bytes across all records: **1,815,294,397**
- Downloaded-record declared bytes: **1,814,472,529**
- Pending-record declared bytes: **821,868**
- Queue: **383** records / **383** unique IDs; **255** with PDF URLs and **128** without. The updated queue JSON is **1,474,148 UTF-8 bytes** and **1,472,826 Unicode code points**, with stored counters matching.
- Duplicate queue IDs: **0**

Manifest-declared bytes include the schema JSON records; they are not a measure of newly uploaded bytes in this run.

## Full-tree path crosswalk

The current recursive main tree has **4,138 entries**, is untruncated, and contains **2,714 PDF paths**.

- All **2,705** manifest paths exist in the live tree.
- All **2,694** manifest PDF records have matching PDF paths.
- There are **0 unindexed official PDF paths** under `documents/official/`.
- The **20** PDF paths outside the manifest are under `samples/`; they are sample/synthetic/manual reference PDFs, not official archive records.
- The tree contains **2,447 pointer-sized PDF blobs** (path-size classification only).
- The 267 larger raw Git PDF blobs total **258,143,183 Git blob bytes**; these are not LFS pointer bytes or new LFS uploads.

The old source-registry figure of **278 archived-but-unindexed** is stale and is not supported by this current path crosswalk. This correction concerns file indexing only; it does **not** mean the legal subject/year catalogues are complete. A full underlying LFS payload/hash audit remains incomplete.

## Protected documents

Live pointer files were re-read and compared with manifest declarations:

| Document | Pointer file | Payload size | SHA-256 |
|---|---:|---:|---|
| Notification 121/2026 | 131 bytes | 421,278 bytes | `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f` |
| DGIT(Systems) Notification 3 of 2026 | 131 bytes | 929,515 bytes | `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15` |
| Finance Act 2025 | 132 bytes | 1,280,178 bytes | `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` |
| Notification 139/2026 | 131 bytes | 320,031 bytes | `0208d78845ccc95b0bd3701877ecfb30ecaca552ac4eae94156116699382aa9a` |

For these entries, pointer OIDs and sizes match the manifest. The first three were not freshly downloaded in this run; #719 performed the new Notification 139 ingestion. Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 were not requeued.

## Source blockers and cooldowns

- `gstat.gov.in`: four strict-TLS issuer/handshake failures in runner discovery.
- `taxinformation.cbic.gov.in`: strict-TLS certificate verification failure on `/explore-hsns-cess`; direct CBIC PDF retrieval also timed out/returned gateway errors in web research.
- `egazette.gov.in`: manual cooldown until **2026-11-06 07:05:12 UTC** after repeated certificate-verification failures and a direct retrieval timeout. TLS remains enabled; no retry during cooldown.
- `www.incometaxindia.gov.in`: manual cooldown until **2026-11-06 01:38:15 UTC** after 11 HTTP 403 responses from the headless document API.
- CESTAT: CAPTCHA gate; no bypass.
- DGTR: direct links may be followed, but reproduction requires prior email permission under the published website policy.

No source cooldown was bypassed and no TLS verification was disabled.

## Historical backfill

No new historical candidate was added in this checkpoint. Highest-value gaps remain:
1. Original Income-tax Act 1961 and complete amendment/commencement history.
2. Income-tax Act 2025 and Income-tax Rules 1962/2026 with amendments and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda; six 2009–2013 direct-tax/Bill components remain rights-held.
4. CGST/IGST/UTGST and Compensation Acts, original texts and post-2017 amendments.
5. CBIC notifications, circulars, orders and customs instruments.
6. DTAA/TIEA/MoU texts and protocols with issue, entry-into-force and effective dates.
7. Annual forms, instructions, FAQs, schemas and validation rules.
8. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

No subject/year catalogue is declared complete. `research/backfill-plan.md` was reviewed and left unchanged because no new historical catalogue candidate or verified source was established in this interval.

## Scheduling

- Repository workflow cron in live YAML: `21 * * * *` UTC.
- Latest observed scheduled run: #720, event `schedule`, completed successfully at 11:08:24Z.
- The workflow's independent enabled-state API flag was not queried; the actual scheduled event confirms it executed.
- Separate hourly automation remains enabled with no end date. No pause, cancellation or schedule change was made.
- Workflow YAML and PDF/LFS media other than the #719 Notification 139 object were unchanged.
