# NeuroTrom AI Tax-Law Collector — live-first checkpoint

**Checked:** 18 November 2026, 11:15 UTC  
**Discovery window:** 18 November 2026, 10:04–11:15 UTC  
**Repository:** `harshyadavv2456/NeuroTrom-legal`  
**Main SHA at start:** `4c12b7c0bf6503bf99eee57c986db043597e98ac`

## Executive delta

- **New in-scope publications in the current window:** 0 verified.
- **Missed official listing candidate added:** 1 — Gazette ID `CG-DL-E-16112026-277958`, Ministry of Finance, “Appointment of Common Adjudication Authority”. Listing-only; exact PDF, statutory basis and tax-law scope unresolved; category deliberately left `unclassified`.
- **Existing candidate enriched:** 1 — Gazette ID `CG-DL-E-16112026-277959`, with exact official PDF URL and official PDF text identity for Notifications 57/2026 and 58/2026-Central Excise.
- **New verified PDFs:** 0.
- **Actual LFS bytes uploaded:** 0.
- **Collector/download attempts:** 0; Actions jobs did not allocate a runner.
- **No archive claim** is made for either Gazette candidate.

## Official release discovery

| Source family | Result in the 10:04–11:15 UTC window |
|---|---|
| Income Tax e-Filing | Latest dated statutory entries remained 06-Nov-2026 (Notification 141/2026) and 30-Oct-2026 (Notification 139/2026); no new entry surfaced. [Latest News](https://www.incometax.gov.in/iec/foportal/latest-news) |
| CBIC / Tax Information Portal | Search surface showed no update after 28-Oct; direct PDF endpoints timed out. No new CBDT/CBIC instrument verified. [CBIC Tax Information Portal](https://taxinformation.cbic.gov.in/) |
| eGazette | Official 17-Nov latest extraordinary rows surfaced no tax instrument. The 16-Nov Ministry of Finance rows 277958 and 277959 were reconciled as carry-forward candidates, not new publications in this window. [eGazette](https://egazette.gov.in/) |
| Supreme Court | Latest-orders and latest-judgments listings responded; no new tax-related order/judgment body surfaced in this window. [Latest Orders](https://www.sci.gov.in/latest-orders/) |
| ITAT | 18-Nov pronouncement/cause-list metadata surfaced in search, but direct judicial notice-board retrieval timed out. No substantive order body verified. [ITAT](https://itat.gov.in/) |
| GST Council / GSTN | No new Council publication verified. The official news/advisory endpoints checked were inaccessible. GSTN Advisory 688 was not independently confirmed on an accessible official page and was not queued. [GST Council](https://www.gstcouncil.gov.in/) |
| India Code | Official portal search surface responded; no new 17–18-Nov tax amendment surfaced. [India Code](https://indiacode.gov.in/) |
| MEA treaties | Official Indian Treaties Database responded; no new tax treaty/protocol surfaced. [Treaty Database](https://www.mea.gov.in/treaty.htm) |

## Gazette candidate reconciliation

### Gazette 277959 — two Central Excise notifications

**Official PDF URL:** https://egazette.gov.in/WriteReadData/2026/277959.pdf

Official PDF text extraction identifies Gazette ID `CG-DL-E-16112026-277959`, Gazette No. 887, dated 16-Nov-2026, and two notifications:

1. **Notification No. 57/2026-Central Excise, G.S.R. 993(E)** — amends Notification No. 06/2026-Central Excise; serial 2 is substituted with Rs. 14 per litre.
2. **Notification No. 58/2026-Central Excise, G.S.R. 994(E)** — amends Notification No. 08/2026-Central Excise; serial 1 is substituted with Rs. 12.5 per litre.

Both texts state that they come into force on publication in the Official Gazette, 16-Nov-2026.

The queue’s first-page identity group intentionally matches the Gazette header and Notification 57/G.S.R. 993(E) on page 1. Notification 58/G.S.R. 994(E) is recorded as separate text evidence on page 3; it is not incorrectly required on page 1.

**Rights note:** The eGazette About Us page identifies the Controller of Publications as copyright holder and warns against infringement. The Government IP India page for Copyright Act 1957 section 52(1)(q)(i) states the exception for matter published in an Official Gazette, except an Act of a Legislature. The queue records this narrow statutory exception for these notifications, not a blanket eGazette licence. [eGazette About Us](https://egazette.gov.in/Aboutus.aspx) · [IP India — Copyright Act section 52](https://ipindia.gov.in/acts/copyright-act-1957/section-52-2)

**Media status:** PDF text preview and exact official URL are recorded, but the raw binary was not materialized. No `%PDF-` signature, final HTTP URL from a binary download, actual byte count, SHA-256 or LFS pointer has been verified. The item is queued for the strict-TLS ingestion workflow and is **not archived**.

### Gazette 277958 — listing-only scope candidate

The official eGazette homepage lists Ministry of Finance, subject “Appointment of Common Adjudication Authority”, publish date 16-Nov-2026, Gazette ID `CG-DL-E-16112026-277958`. The exact PDF link is not exposed by the listing result retrieved in this pass. The item was added with category `unclassified`; the title alone does not establish the statute, parties, tax/customs relevance or effective date. No PDF URL or media is claimed.

## Queue and archive state

| Measure | Live value after queue update |
|---|---:|
| Queue records / unique IDs | 986 / 986 |
| Duplicate or blank IDs | 0 / 0 |
| Direct PDF URLs | 368 |
| Candidate PDF URLs | 103 (98 candidate-only) |
| No direct or candidate PDF URL | 520 |
| Manifest records | 2,715 |
| Manifest status downloaded / pending | 2,714 / 1 |
| Manifest declared document bytes | 1,820,048,742 |
| PDF paths in current Git tree | 2,725 |
| LFS pointer text files / pointer-text Git bytes | 2,458 / 322,141 |
| Ordinary Git PDF files / bytes | 267 / 258,143,183 |
| New verified PDFs / actual LFS bytes added | 0 / 0 |

LFS pointer text files are small Git blobs containing pointer metadata; their Git-tree sizes are **not** LFS payload sizes. The manifest byte total is a declared aggregate, not a fresh payload rehash. No archive-wide LFS payload hash audit occurred in this run.

### Protected notifications

Both protected documents were re-read from the live manifest and their current Git LFS pointer text:

- **Notification 121/2026:** status `downloaded`; 421,278 bytes; SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer declares 421,278 bytes and matches.
- **Notification 3 of 2026:** status `downloaded`; 929,515 bytes; SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer declares 929,515 bytes and matches.

Neither was requeued. The underlying LFS payloads were not downloaded or rehashed in this run.

## Actions and transport blockers

- Latest observed scheduled run **#974**, attempt 3: failed before runner allocation; job 134641122789; zero steps; log retrieval returned 404 `BlobNotFound`. [Actions run #974](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44237650609)
- Latest observed push run **#975**, attempt 1: failed before runner allocation; job 134730035787; zero steps; log retrieval returned 404 `BlobNotFound`. [Actions run #975](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44268865464)
- Workflow YAML retains cron `21 * * * *` UTC. The separate hourly automation remains enabled; the workflow enabled-state API flag was not directly verified.
- **eGazette:** previous GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. Web PDF text extraction succeeded for 277959, but raw binary transfer was not performed. Direct 277953 retrieval timed out. Do not disable TLS; keep unresolved items pending/cooldown and seek exact official alternatives.
- **CBIC:** direct Tax Information Portal PDF endpoints timed out; no runner tests were possible.
- **Income Tax legacy host:** `www.incometaxindia.gov.in` remains on HTTP 403 cooldown until 18:27:04 UTC after 11 prior failures; it was not retried.
- **ITAT:** direct notice-board retrieval timed out; no substantive judgment body verified.
- **GST Council/GSTN:** news/advisory endpoints inaccessible; Advisory 688 not verified and not queued.
- **CESTAT:** CAPTCHA-gated; no bypass.
- **GSTAT:** prior runner TLS-handshake failures remain; no retry.
- No runner-side DNS/TLS/HTTP checks occurred because no Actions runner was allocated.

## Historical gaps still open

1. Original as-enacted Income-tax Act 1961 and full amendment/commencement chain.
2. Original Income-tax Act 2025 and section-wise commencement.
3. Original Income-tax Rules 1962 S.O. 969(E), plus the full 1962/2026 amendments, corrigenda and forms/schema history.
4. Year-wise Finance Acts, Finance Bills and memoranda; Bills/explanatory material must remain distinct from enacted law.
5. CGST, IGST, UTGST and Compensation Acts and post-2017 amendments, including State/UT GST laws.
6. DTAA/TIEA/treaty/protocol/MoU inventory with versions and effective dates.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgment/order bodies.
8. 21 unmatched LFS pointer paths, 278 unindexed archived documents, pending manifest file and Finance Act 2025 alias reconciliation, and a full LFS payload hash audit.

**Coverage remains incomplete. No subject/year catalogue family is declared complete.**

## Repository changes

- Queue reconciliation: `f64872c76a275f20e8c8cd48b6aefa7486bde18c`
- First-page identity-group correction: `28f78bfd57a720bb85c298841a3f10339b2187c1`
- Source registry: `b0115b9734d3d0acbd302c113996ab4ba70d43f4`
- LATEST checkpoint: `b911b4fafc5749d0755225bc6ddb938ed12e5098`
- Coverage note: `31e138667ef3c73cb726a8c0f8a4601df2e2d8b3`

No manifest entry or LFS media was modified.
