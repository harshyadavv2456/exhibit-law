# Live-first official Indian tax-law release sweep

**Discovery window:** 2026-11-19 20:47:40 UTC to 2026-11-19 21:08:04 UTC  
**Verification/report finalization:** 2026-11-19 21:24:24 UTC (2026-11-20 02:54:24 IST)  
**Main SHA at start:** `3061cd34bf69eb291c8feb294cd2435e0147c047`  
**Main SHA after queue and source-registry updates:** `5ab277d95dbc486ba59a57d7fe73d8e546fcc69e`

## Executive delta

- **3 new official Gazette candidates added idempotently**: two official-index-only entries and one CBDT notification whose identity and effective date were resolved from official PDF text extraction.
- **1 new binding tax instrument text-identified:** CBDT Notification No. 148/2026, S.O. 6290(E), Gazette ID `CG-DL-E-19112026-278064`.
- **0 new PDF binaries verified; 0 actual LFS payload bytes added.** The 278064 PDF was text-extracted from its official URL, but the raw binary was not obtained. No item is described as archived.
- **Existing Gazette ID 278058 was retained, not requeued.** It remains a metadata-only candidate.
- **No manifest records, PDF paths, LFS objects, workflow YAML, or automation settings were changed.**

## New official publications and candidates

| Gazette ID | Official evidence | Current classification | Queue treatment |
|---|---|---|---|
| CG-DL-E-19112026-278064 | Official eGazette PDF text extraction identifies CBDT Notification No. 148/2026, S.O. 6290(E), dated 19-Nov-2026 | Income-tax notification under section 47(xx) of the Income-tax Act, 1961 read with section 536(2)(c) of the Income-tax Act, 2025 | Added with exact official PDF URL; identity/effective date recorded; raw binary and rights review pending |
| CG-DL-E-19112026-278059 | Official eGazette homepage row, 19-Nov-2026; displayed catalogue size 1.34 MB | Unclassified; exact notification number, operative text and effective date not verified from the official document | Added as official-listing-only candidate |
| CG-DL-E-19112026-278062 | Official eGazette homepage row, 19-Nov-2026; displayed catalogue size 0.62 MB | Unclassified; exact notification number, operative text and effective date not verified from the official document | Added as official-listing-only candidate |
| CG-DL-E-19112026-278058 | Existing official eGazette homepage row, 19-Nov-2026; displayed catalogue size 0.67 MB | Exact instrument/media identity remains pending | Existing queue record retained; not duplicated |

### Instrument details: Gazette 278064

The official PDF text extraction identifies **Notification No. 148/2026, S.O. 6290(E)**, dated **19 November 2026**, issued by CBDT under section 47(xx) of the Income-tax Act, 1961 read with section 536(2)(c) of the Income-tax Act, 2025. It notifies the Sakhalin-1 Unincorporated Joint Venture for the specified business activity. The text states that the notification is deemed effective from **1 April 2023**, applying to assessment year 2023-24 and subsequent assessment years, and includes an explanatory memorandum certifying that no person is adversely affected.

- Official PDF URL: https://egazette.gov.in/WriteReadData/2026/278064.pdf
- Official listing: https://egazette.gov.in/
- Publication/issue date: 19-Nov-2026
- Deemed effective date: 01-Apr-2023
- Displayed catalogue size: 0.57 MB (**not** an actual verified byte count)
- Raw PDF binary, `%PDF-` signature, parsed first-page identity, actual byte count, SHA-256 and LFS pointer: **not verified**

### Reproduction-rights hold

The eGazette About Us page identifies the Controller of Publications as the authorized publisher/custodian and copyright holder and warns that infringement of the Indian Copyright Act is an offence. The three new candidates therefore retain `terms_review_pending` and `permission_granted=false`. No item-specific permission or completed statutory reproduction analysis was assumed. No media was copied into the repository.

Official policy page: https://egazette.gov.in/Aboutus.aspx

## Live repository state

### Queue

- Records: **1,015**
- Unique IDs: **1,015**
- Duplicate IDs: **0**
- Direct PDF URL records: **370**
- Candidate PDF URL records: **103**
- Candidate-only PDF URL records: **98**
- Records without either direct or candidate PDF URL: **547**
- New IDs added: **3**
- Queue blob at start: `3344ca54b68ef13e5949655a38a6955c30975bf6`
- Queue blob after update: `4230579b5b6babf5659846c36c8a30cfa2bd227c`

### Manifest

The live manifest was fetched before and after the queue update and remained unchanged:

- Records: **2,716**
- Unique document IDs: **2,714**
- Status `downloaded`: **2,715**
- Status pending identity verification: **1**
- Total manifest-declared bytes: **1,820,669,294**
- Downloaded-status declared bytes: **1,819,847,426**
- Pending record declared bytes: **821,868**
- Manifest blob: `fe52b2ccf76a6b4170b435ec449e022db3f3d603`
- Last manifest summary timestamp: **2026-11-19 20:48:10 UTC**
- That summary recorded **1,012 queued, 0 attempted, 0 new files, 0 bytes downloaded/archived, 0 failures and 880 permission skips**.

These are manifest-declared values, not a fresh re-download or re-hash of all remote LFS payloads.

### Last known tree/LFS snapshot — not current

A repository audit recorded a full tree snapshot at **2026-11-19 17:06:48 UTC**, against then-main `87df6fa674a60a97f952beee706261f524c3fae9` and tree `8e9a45a9d179fac146b1256de140df195c0f98a0`:

- 4,433 tree entries
- 2,726 PDF paths
- 2,459 LFS pointer-text files (322,272 Git-tree bytes)
- 267 ordinary Git PDF files (258,143,183 bytes)
- 21 unmatched LFS pointer paths
- No full LFS payload re-hash

This snapshot is **stale relative to current main**. The connected reader did not expose a fresh recursive private-repository tree for this run, so no current tree SHA or current tree-entry count is claimed. LFS pointer-text bytes are not PDF payload bytes.

## Source checks and blockers

All observations below are web-reader/search observations, not GitHub Actions runner connectivity tests.

| Official host | Result in this check |
|---|---|
| eGazette | Homepage/index responded; 278059, 278062 and 278064 rows were visible. Official PDF text extraction for 278064 returned identity-bearing text. Raw binary open was inaccessible in the web reader. Prior Actions-side `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved; TLS was not weakened. |
| Income Tax e-Filing | Latest News responded. Latest dated statutory item surfaced remains Notification 141/2026 (dated 04-Nov, displayed 06-Nov); no newer dated item found. |
| CBIC Tax Information | Official search surface responded; latest visible dated item remains 28-Oct-2026 Notification 10/2026-Central Tax (Rate); no newer dated CBIC instrument found. |
| Supreme Court | Latest-order/listing surface responded; no new tax-relevant substantive order body verified in this check. |
| ITAT | Notice-board/What's New surface responded with pronouncement/cause-list material; no signed individual tax-order body was verified. Lists were not treated as judgments. |
| GST Council | No newer substantive release surfaced; 57th-meeting recommendations dated 08-Oct-2026 remain the latest identified substantive recommendations. They remain nonbinding until implemented by operative instruments. |
| MEA treaty sources | No new DTAA/TIEA/MoU protocol surfaced. |
| Legacy Income Tax host | `www.incometaxindia.gov.in` remains on a 24-hour HTTP 403 cooldown until **2026-11-20 19:43:12 UTC** after 11 prior failures. It was not retried. |
| GSTAT | Prior TLS handshake failures remain; no retry was made. |
| CESTAT | Final-order search remains CAPTCHA-gated; no access-control bypass was attempted. |
| DGTR | Prior official contact-page timeout remains; no current runner probe. |

No host is claimed as runner-tested or runner-working in this run.

## GitHub Actions and workflow

The current workflow file blob is `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Its YAML still declares hourly cron `21 * * * *` UTC and its discovery steps precede ingestion.

The latest Actions run recorded in the repository audit is **run #980**, URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44532970070

- Run ID: `44532970070`
- Recorded attempt: 4
- Conclusion: failure before runner allocation
- Job ID: `135719152470`
- Visible steps: 0
- Authorized job-log retrieval rechecked at 21:24:07 UTC: **404 BlobNotFound**
- Collector attempts attributable to that job: 0
- PDF downloads/LFS uploads attributable to that job: 0

The current Actions run list could not be enumerated through the connected reader. Run #980 is therefore the latest **recorded** run, not a claim that no later run exists. The separate hourly automation remains recorded as enabled with no end date; no schedule or automation setting was changed.

## Protected records

Notification 121/2026 and DGIT(Systems) Notification 3 of 2026 remain present as downloaded manifest records. Neither was requeued or re-downloaded. The last recorded pointer OID/size cross-check at 17:06:48 UTC matched both manifest records. This run did not re-materialize their binary payloads.

## Historical backfill — still incomplete

No historical PDF batch was processed in this run. The highest-value outstanding work remains:

1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement chain.
2. Income-tax Act, 2025 as-enacted text and section-by-section commencement/amendment history.
3. Finance Acts, Bills and memoranda by year, especially 2009-2014 and original Finance Act 2010.
4. Income-tax Rules 1962/2026, original S.O. 969(E), amending notifications, corrigenda, annual forms and schemas.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, Rules and CBIC instruments.
6. DTAA/TIEA/MoU texts, protocols and effective-date/version reconciliation.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmatched LFS pointer paths and previously identified unindexed PDF-path gaps.

Coverage remains **incomplete**. Subject/year catalogues are not reconciled and the archive-wide LFS payload hash audit is not complete.

## Repository changes in this run

| Change | Commit |
|---|---|
| Queue 3 new official Gazette candidates | `3281120327d3e2a856ab08bd2d6af4c272cb3bf3` |
| Record live-first source/coverage checkpoint | `5ab277d95dbc486ba59a57d7fe73d8e546fcc69e` |

No manifest, PDF/LFS object, workflow file or automation setting was changed. No new PDF is claimed as archived.
