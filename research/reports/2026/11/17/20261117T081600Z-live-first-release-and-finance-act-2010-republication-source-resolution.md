# Live-first official release sweep and historical source resolution

**Checked:** 2026-11-17T08:16:00Z (17-Nov-2026 13:46 IST)  
**Window since previous successful check:** 2026-11-17 07:18:21Z–08:16:00Z  
**Repository:** harshyadavv2456/NeuroTrom-legal  
**Main SHA at automation run start:** 47d931dc78ab2d898a82480561ebdd83b374f30e  
**Main SHA before the historical source-resolution write batch:** 46b4891c0b53ae1cbfc45bef05c83ae611a4ce5f

## Executive delta

- New binding tax-law instruments: **0**
- New nonbinding GST Council materials: **0**
- New substantive tax judgment/order bodies: **0**
- New dated official guidance/form versions: **0**
- New queue IDs: **0**
- Existing historical queue candidates materially updated: **1** (Finance Act 2010)
- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**

## Current-release discovery

Official e-Filing latest-news search results did not reveal a new dated tax-law item after the previously observed 06-Nov-2026 Notification 141/2026. Pages marked reviewed on 17-Nov were help content with older underlying publication dates, not verified new legal guidance versions.

The GST Council press-release page responded; the latest substantive material remained the 57th Council meeting recommendations of 08-Oct-2026, which remain nonbinding pending operative instruments.

The Delhi High Court's 17-Nov pronouncement schedule was found on the official court site. It is a schedule, not a substantive judgment/order body, and its listed pronouncements were scheduled for 14:30 IST, after this check. It was not added to the tax-law queue as a cause list. The first Supreme Court latest-orders page open returned empty; a subsequent refresh confirmed two already-queued tax-related 16-Nov order listings uploaded 17-Nov at 10:32:16 and 11:55:56 IST. Both predate the previous successful check, so they were not counted as new in this window. Their official viewer pages remain HTML/loading, and no direct PDF binary was resolved; no duplicate queue IDs were added.

No new current-release candidate was added.

## Historical source resolution: Finance Act, 2010

**Official source:** [Gazette of Meghalaya, No. 3, Part VII, 16-Feb-2012](https://megpns.gov.in/gazette/2012/02/16-02-12-VII.pdf)  
**Source authority:** Printing and Stationery Department, Government of Meghalaya  
**Reuse terms:** [Terms of Use](https://megpns.gov.in/terms.html)

The opening Gazette table states that the Government of Meghalaya republished Acts passed by Parliament for general information. It identifies **Finance Act, 2010 (Act No. 14 of 2010)** and records the original Gazette of India publication date as **10-May-2010**. The parsed PDF contains the Act as passed, sections **1–87**, and the **First–Twelfth Schedules**.

Section 1(2) states that sections 2–56 are deemed to have come into force on **01-Apr-2010**, save as otherwise provided. The remaining provisions retain their own commencement rules; the single effective-date field is therefore scoped to sections 2–56 only.

The Printing and Stationery Department's terms permit accurate reproduction in any format/media without specific permission, provided the source is prominently acknowledged and the material is not derogatory or misleading. The policy excludes material explicitly identified as third-party copyright. The parsed Gazette republication shows no third-party copyright notice; item-level review is recorded, with a mandatory recheck when the raw binary is retrieved.

The existing candidate central-finance-act-2010-act-14-2010-original-text-pending was updated with the direct official PDF URL, source authority, Gazette issue, original publication date, scoped commencement metadata and licence evidence. It remains **metadata-only** until the authoritative workflow validates:
1. raw PDF signature;
2. successful PDF parse and first-page identity;
3. actual final URL under strict TLS;
4. actual byte count and SHA-256;
5. matching Git LFS pointer OID and size.

This source is a State Gazette republication, **not** the original Gazette of India binary. The original Gazette binary remains an open gap.

## Repository and media state

- Queue: **944** records; **944** unique IDs; no new candidate ID; one historical candidate updated.
- Manifest: **2714** records; **2712** unique IDs; **2713** downloaded; **1** pending; **1819848171** manifest-declared bytes.
- Manifest was not changed. No new PDF binary was downloaded, no new media was verified and no LFS payload bytes were added.

## Workflow and source blockers

Five workflow attempts/jobs were observed failing before runner allocation: scheduled run #965 attempt 3, plus push-triggered download/validate jobs #966/#177 and #967/#178. All five inspected jobs had zero steps, and all five job-log requests returned 404 BlobNotFound. The collector, tests and runner-side host/TLS probes did not execute. No runner-side reachability result can be claimed.

Web-reader source checks:
- megpns.gov.in: official PDF and terms page responded; text identity/full-text scope parsed.
- www.incometax.gov.in: latest-news search surface checked; no new dated item verified.
- www.gstcouncil.gov.in: press-release page responded; no new substantive release verified.
- delhihighcourt.nic.in: pronouncement schedule responded; no judgment body verified.
- www.sci.gov.in: latest-orders page returned an empty state; inconclusive.
- taxinformation.cbic.gov.in: direct portal retrieval timed out.
- cestat.gov.in: final-order search remains CAPTCHA-gated; no bypass attempted.
- itat.gov.in: search surfaced lists only; no substantive order body verified.
- egazette.gov.in: no runner probe this run; prior strict-TLS certificate failure remains a blocker. TLS verification was not disabled.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act, 1961 and its amendment history.
2. Income-tax Act, 2025 commencement, rules and amendment history.
3. Finance Acts 2011–2014 and original Gazette binaries; Finance Act 2010 now has a complete official republication source but is not yet archived.
4. Income-tax Rules 1962/2026, amending notifications, corrigenda, annual forms, instructions, schemas and validation rules.
5. CGST/IGST/UTGST/Compensation Acts, Rules and CBIC notifications/circulars/orders since 2017.
6. DTAA/TIEA protocols and substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions.
7. Full LFS payload rehash and reconciliation of unmatched pointer paths remain incomplete.

**Coverage is not complete.** No full subject/year catalogue reconciliation or full LFS payload hash audit was performed in this run.
