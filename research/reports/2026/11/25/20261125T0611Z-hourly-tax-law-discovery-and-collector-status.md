# NeuroTrom — hourly tax-law discovery and collector status

**Checked:** 25 November 2026, approximately 11:39 IST / 06:09–06:11 UTC  
**Discovery interval:** after the 25-Nov-2026 02:12 UTC report through this check  
**Priority:** official new releases first; historical backfill secondary.

## Executive delta

- **New official tax-law publications verified as published in this interval: 0.**
- **Additional official in-scope publication discovered and text-identity verified: 1** — the Income Tax Department's *Supplementary FAQs — The Foreign Assets of Small Taxpayers - Disclosure Scheme, 2026 (FAST-DS) FAQs — continuation of the Taxpayer FAQ (Q51 onwards)*, dated 20-Nov-2026. This is a discovery/catalogue improvement, not a publication newly issued since the previous check. The official document page and extracted text are accessible. The raw PDF binary was not retrieved or validated here, so it is **not archived**.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. New queue IDs confirmed: 0. Manifest records added: 0.**
- The 24-Nov Gazette IDs 278150/278152 and secondary-only lead 278148 remain unverified as described in the prior run. New searches continue to surface possible CBDT Notifications 151/2026 and 152/2026 and CBIC Notification 96/2026-Customs (N.T.), but no exact official instrument PDF/binary was independently validated in this run. Do not promote these titles from secondary metadata.
- A third-party search surfaced the full text of *Sterlite Power Transmission Ltd. & Ors. v. Union of India & Ors.*, Delhi High Court, W.P.(C) 2966/2024 and connected matters, pronounced/uploaded 17-Nov-2026. It is a high-priority substantive GST judgment lead (corporate guarantees; Rule 28(2) read down so a lower open-market value may be substantiated; treatment differs by execution/renewal date). This is not a new publication in the current interval, and the official court-hosted judgment binary was not verified; do not archive the third-party copy as official.

## Official-source checks

- **Income Tax Department:** the official CBDT notifications page resolves. Its rendered web-reader view is a JavaScript shell and does not expose the full dated notification list. Official FAST-DS supplementary FAQ page resolves and the text is parseable; publication is dated 20-Nov-2026 in the official document title.
- **CBIC Tax Information Portal:** homepage/search surface resolves but the web reader times out on document retrieval. Its surfaced latest update remains 28-Oct-2026; this is not evidence that no later CBIC release exists.
- **eGazette:** direct recent PDF candidates remain inaccessible to the web reader. Known GitHub Actions runner TLS certificate failure for egazette.gov.in remains unresolved; TLS verification was not weakened.
- **Supreme Court / tribunal:** official Supreme Court latest-order listing was surfaced in the prior report, but the linked order viewer returned only a loading shell. No new signed tax decision body was verified. ITAT items in the prior sweep were cause lists, not substantive decisions.
- **Delhi High Court:** no official signed PDF was obtained for the Sterlite corporate-guarantee batch. The full text currently surfaced is from a secondary source and is only a discovery lead.

Web-reader success/failure is not a runner-side network test. No runner was allocated in the Actions attempts below, so the set of runner-working and runner-failing source hosts is **unknown**.

## Collector / Actions status

The existing workflow remains configured for hourly cron `21 * * * *` UTC, strict TLS, and discovery-before-ingestion. No schedule or TLS configuration was changed.

- Run: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45490120914
- Latest retried job: 139017088399; completed failure with `steps=null`.
- The prior attempt's job 138926774989 also failed before runner allocation. The rerun was requested through the normal GitHub Actions API; it queued and then failed again before a runner started.
- Both latest job-log retrievals returned `404 BlobNotFound`. Runner ID was 0 / no runner name, and no steps were executed. Collector attempts: **0 observed**; document download failures: **not measurable**. This is a GitHub Actions runner-startup/infrastructure failure; the precise cause is unavailable.
- No collector-side source probe, PDF validation, LFS upload, or repository queue/manifest update occurred.

## Live repository evidence and limitations

Current main-path file reads returned these blob SHAs:
- `research/download-queue.json`: `b9a1c4519618373d9d3a99e660603f16ebf1cdde`
- `research/download-manifest.json`: `5a430f0357cffd7fc773a3e4df1f08ffd103b866`
- `research/source-registry.json`: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`
- `.github/workflows/ingest-official-pdfs.yml`: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`

Queue and manifest are too large for the connected GitHub file reader to return parseable content; full-file and line-range reads returned empty content. Last parsed queue snapshot: **1,038 unique IDs**; current exact count is not confirmed. Last parsed manifest snapshot: **2,716 records / 2,714 unique / 2 duplicates; 2,715 downloaded-status / 1 pending; 1,820,669,294 declared bytes**. Queue file last recorded size: **3,988,111 bytes**; manifest file size: **5,310,878 bytes**. These are stale/last-parsed counts and manifest claims, not fresh media integrity or LFS payload verification.

No queue or manifest write was attempted because the live queue could not be safely parsed and the authoritative ingestion job never ran. No new archive claim is made.

## Historical backfill

No historical subject/year catalogue family was reconciled and no historical PDF was verified or added. Highest-value gaps remain:
1. Original/as-enacted Income-tax Act, 1961 and complete amendment/commencement chain.
2. Original Income-tax Rules, 1962 (S.O. 969(E), 26-Mar-1962) and complete amendment/corrigendum chain.
3. Annual Finance Acts, Finance Bills and memoranda, especially 2009–2014 and original Finance Act 2010.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 transition, commencement and amendments.
5. CGST/IGST/UTGST/Compensation Acts; post-2017 CBIC Rules, notifications, circulars, orders and state GST materials.
6. DTAA/TIEA/MoU texts, protocols and entry-into-force/effective-date versions.
7. Signed substantive SC/HC/ITAT/CESTAT/GSTAT judgments, including official binary for the Sterlite corporate-guarantee batch.
8. Annual forms, FAQs, schemas, validation rules; duplicate manifest IDs, unmatched LFS pointers and unindexed PDFs.

## Sources

- Official FAST-DS supplementary FAQs: https://www.incometaxindia.gov.in/documents/d/guest/supplementary-faqs-fast-ds-pdf
- Official CBDT notifications catalogue: https://www.incometaxindia.gov.in/notifications
- Official CBIC Tax Information Portal: https://taxinformation.cbic.gov.in/
- Official eGazette: https://egazette.gov.in/
- Official Supreme Court of India: https://www.sci.gov.in/
- Secondary judgment text lead (not an archive source): https://indiankanoon.org/doc/139393250/
- Secondary case-text index (not an archive source): https://gst.taxbykk.com/court-judgments/w-p-c-2966-2024-and-connected-matters/text/

Coverage remains incomplete. Continue live-release discovery first on every run; historical backfill remains active and secondary.
