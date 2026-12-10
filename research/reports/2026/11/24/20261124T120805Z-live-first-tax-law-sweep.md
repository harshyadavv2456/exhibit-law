# NeuroTrom — live-first official tax-law sweep

**Checked:** 24 November 2026, 17:38:05 IST / 2026-11-24T12:08:05Z  
**Discovery window:** 2026-11-24T10:16:27Z–2026-11-24T12:08:05Z  
**Priority:** new official publications first; historical backfill second.

## Executive delta

- **Additional newly published official instruments verified in this interval: 0.** The official eGazette listing continues to show two 24-Nov candidates already staged in the discovery index: Gazette IDs `CG-DL-E-24112026-278152` (“Tariff Value Notification”) and `CG-DL-E-24112026-278150` (title begins “Notification under section 536(2)(a) and (b) ...”). Both remain exactly once in `unclassified_recent`; neither has an official PDF URL or binary verified.
- Secondary search leads suggest exact identities for those candidates, but they are **not official verification** and remain separate from the official archive: 278152 may be CBIC Notification 96/2026-Customs (N.T.), S.O. 6366(E), dated 23-Nov-2026, effective 24-Nov-2026; 278150 may be CBDT Notification 151/2026, S.O. 6350(E), dated 23-Nov-2026, concerning Regional Air Connectivity Fund Trust. No legal classification was changed, no queue entry was added, and no third-party PDF/media was downloaded.
- **New verified PDF binaries: 0. Actual LFS payload bytes added: 0. Queue IDs added and confirmed: 0. Manifest records added: 0.**
- No new substantive signed Supreme Court/High Court/ITAT/CESTAT/GSTAT tax decision body was verified. Supreme Court Latest Orders still showed 23-Nov uploads at the top; ITAT indexed results were cause-list/notice material, including a 24-Nov Mumbai cause list marked HOLIDAY; CESTAT's surfaced 23-Nov item was an adjournment notice.
- GST Council's official press-release archive still lists the 57th Meeting recommendations dated 08-Oct-2026 as its latest visible substantive release. These recommendations are nonbinding until implemented through operative instruments.

## Official source checks

- **eGazette:** official search results show 24-Nov listing rows for Gazette 278150 and 278152. Direct page/PDF retrieval through the current reader returned DisabledError; no final PDF URL, raw `%PDF-` signature, parsed first page, byte count or SHA-256 was obtained. The known prior Actions runner TLS certificate-verification blocker remains; no runner-side probe occurred.
- **Income Tax Department/CBDT:** the official sitemap and notifications/circulars page shells responded. No new dated statutory card was exposed. Historical official notification records were discoverable (see below). No official Notification 151/2026 PDF page was found.
- **CBIC:** the official Tax Information Portal search result still showed 10/2026-Central Tax (Rate), dated 28-Oct-2026; direct portal opening timed out. No exact official CBIC page or PDF for the 278152 lead was found.
- **GST Council:** the official archive opened and listed only the 08-Oct-2026 57th Meeting press release.
- **Supreme Court:** the official Latest Orders page opened. Latest visible uploads are dated 23-Nov-2026; no 24-Nov tax-related order was listed. Shell India Markets and Manish Kumar Radheshyam Nyati remain listing/viewer metadata only; no signed body or direct PDF was verified.
- **ITAT:** direct notice-board opening timed out. Indexed official notice-board results were scheduling/cause-list/pronouncement material, not signed merits decisions.
- **CESTAT:** official homepage opened, but reports last updated 14-Oct-2026. The surfaced 23-Nov adjournment notice is administrative.
- **Runner status:** no runner-side source test was possible. Web-reader success/failure is not evidence of GitHub Actions runner reachability.

## Secondary historical source-inventory progress

The official Income Tax Department sitemap links dedicated catalogues for the Income-tax Act, 1961; Income-tax Act, 2025; Income-tax Rules, 1962; circulars; notifications; Finance Bills; Finance Acts; and forms/downloads. The official India Code search result identifies the Income-tax Act, 1961 as Act 43, enacted 13-Sep-1961. Official Income Tax Department search records include S.O.107 dated 01-Jan-1964 and S.O.3660 dated 13-Oct-1964 under section 295, both amending the Income-tax Rules, 1962. An official 2020 notification also cites the principal Rules as S.O.969(E), dated 26-Mar-1962.

This expands the source inventory, but **no historical subject/year catalogue family was fully reconciled and no historical PDF was archived in this run**.

## Live repository state

- **Main SHA at run start:** `a9e12f873fafa244b7a818da65a1f5435e55b258`.
- **Queue:** live blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`. Last parsed snapshot remains 1,038 unique IDs. Current UTF-8 and line-range reads returned empty content, so the exact current count cannot be freshly parsed; no confirmed queue mutation occurred.
- **Manifest:** live blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`. Last parsed snapshot remains 2,716 records / 2,714 unique IDs / 2 duplicate IDs / 2,715 downloaded / 1 pending / 1,820,669,294 declared bytes. Current UTF-8, base64 and line-range reads returned empty content. These figures remain **last-parsed manifest claims**, not fresh binary/LFS validation.
- **Source registry:** base blob `7b164880eb5a55d87ef77d8dd49fad4a789867f4`; current content fetch returned empty. This run's observations are recorded in a dated addendum.
- **Discovery index:** blob `c32db54cc05653eff1033c1e7940e34fe495efe1`; both new Gazette IDs remain present exactly once as unclassified candidates. No index mutation was needed.

## Protected priority pointers

The live main tree was re-fetched for both protected pointer files:

- Notification 121/2026: LFS OID/SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer size 421,278 bytes.
- DGIT(Systems) Notification 3 of 2026 / Form 98: LFS OID/SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer size 929,515 bytes.

Neither was requeued. These are current pointer-text continuity checks only; the underlying LFS payloads were not downloaded again, and the unreadable manifest prevents a fresh manifest-status check in this run.

## GitHub Actions

The workflow remains configured for hourly cron `21 * * * *` UTC, strict TLS, and discovery-before-ingestion ordering. The last retrievable run remains [#1009](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45239944821), attempt 3: job 138113467731 completed with failure and `steps: null`; authorized log retrieval returned 404 `BlobNotFound`. No newer run-listing endpoint was available through the connected GitHub tools. Collector attempts and document-level failures therefore remain unmeasurable.

## Historical gaps still open

1. Original Income-tax Act, 1961 and complete amendment/commencement history.
2. Original Income-tax Rules, 1962 — S.O.969(E), 26-Mar-1962 — and full amendment/corrigendum chain.
3. Finance Acts, Bills and memoranda by year, especially 2009–2014 and original Finance Act 2010.
4. Income-tax Act, 2025 and Income-tax Rules, 2026 transition/amendment history.
5. Post-2017 CGST/IGST/UTGST/Compensation Acts, CBIC Rules, notifications, circulars, orders and state GST materials.
6. Treaty texts, protocols and entry-into-force/effective-date versions.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Unmatched LFS pointer paths, duplicate manifest IDs and unindexed archive PDFs.

Coverage remains incomplete. New-release monitoring remains first priority; historical backfill remains active and secondary.
