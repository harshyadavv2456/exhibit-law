# Live-first official-source check — 20 November 2026, 18:40 IST

## Result

- **New official procedural release identity-checked:** 1 — DGTR's 6-APA further-extension letter dated 20-Nov-2026. It is a trade-remedy proceeding document, not a general tax notification or a duty-imposition instrument. The official case page lists it and the linked PDF text confirms its file number, date, subject and revised deadline.
- **New binding tax instruments:** 0. **New substantive tax judgment bodies:** 0.
- **New queue candidates since the prior successful check:** 3, already present in the live queue at the start of this check. This check added 0 further queue entries.
- **New PDFs archived:** 0. **Actual LFS payload bytes added:** 0. No PDF was downloaded into the repository or marked archived in this check.
- **Collector attempts:** 0. The latest Actions job failed before runner allocation; this was not a source-level retrieval or PDF-validation failure.

## New DGTR candidates and identity checks

### 6-Amino Penicillanic Acid (6-APA) — verified procedural release

The official DGTR case page for file **6/58/2026-DGTR**, SETU case **AD/OI/059/2026**, lists a further-extension letter published **20-Nov-2026**. The linked PDF text identifies the same file number and date and says the questionnaire-response deadline, previously extended to 22-Nov-2026, is extended to **30-Nov-2026**; it also states that no further extension will be granted.

- Official case page: https://www.dgtr.gov.in/en/anti-dumping-cases/anti-dumping-investigation-concerning-imports-6-amino-penicillanic-acid-6-apa
- Official linked PDF: https://dgtr.gov.in/sites/default/files/2026-11/Letter%20regarding%20further%20extension%20of%20time%20for%20QR%20filing%206APA.pdf
- Queue ID: `dgtr-letter-20regarding-20further-20extension-of-time-for-qr-filing-20-38fd5ec2`

This is a procedural anti-dumping investigation notice, not a notification imposing customs duty. The DGTR Website Policy says website material may be reproduced after proper permission by email, while direct linking is allowed without prior permission. The queue correctly marks the candidate `permission_required`; no archive copy was made. The web-reader's extracted PDF text is not a repository binary, does not supply a locally measured byte count/SHA-256, and is not an LFS archive verification.

### Two other 20-Nov DGTR queue entries — metadata-only

- **Penicillin G and its salts:** queue ID `dgtr-letter-20regarding-20further-20extension-of-time-for-qr-filing-20-d9f67664`. The candidate has an official-host PDF URL, but the current case page still shows only the 04-Nov entry and the direct 20-Nov PDF was not accessible to the web reader. First-page identity remains unverified.
- **Halo-Isobutene-Isoprene Rubber disclosure statement:** queue ID `dgtr-issue-of-disclosure-statement-fd6b6afd`. The queue has an official-host PDF URL, but no case-specific page or first-page body identity was verified in this check.

Both remain permission-held metadata candidates; neither was downloaded or archived.

## DGTR catalogue date/link mismatches

Two apparent 20-Nov case-page rows were not accepted as new releases because their linked PDFs identify older documents:

1. **Plastic Processing Machines, F. No. 6/09/2024-DGTR:** the case page labels its “Corrigendum Notification” row 20/11/2026, but the linked PDF is `PPM_NCV_Corrigendum 26.06.25.pdf`; its first page says **26-Jun-2025**, Case No. ADD (O.I.) 08/2024. Keep the existing `dgtr-ppm-corrigendum-listing-date-conflict-2026-10-27` candidate; do not add a duplicate 2026 document.
2. **R-134a, F. No. 6/30/2024-DGTR:** the case page labels “Postponed Oral hearing” 20/11/2026, but the linked PDF first page is dated **09-Jul-2025** and postpones a hearing scheduled for 11-Jul-2025. Do not treat the catalogue date as the PDF's publication date or queue this as a new 2026 instrument without a corrected official link.

The Penicillin G page also does not currently show the 20-Nov row claimed by its queue candidate; the direct PDF could not be identity-checked.

## Other official-source sweep

- **Income Tax e-Filing:** the official latest-news page still shows 06-Nov-2026 for Notification 141/2026 (dated 04-Nov; effective 01-Apr-2026) and 03-Nov-2026 for Notification 139/2026 (dated 30-Oct). No later dated statutory card surfaced in this bounded check.
- **eGazette:** 19-Nov candidates 278064 and 278059 were reconfirmed through official PDF text extraction. 278064 identifies CBDT Notification 148/2026, S.O. 6290(E), for the Sakhalin-1 Unincorporated Joint Venture, deemed effective from 01-Apr-2023 and applicable from AY 2023-24 onwards. 278059 has an official text-layer identity lead as CBDT Notification 146/2026, S.O. 6292(E), concerning the Kerala Abkari Workers Welfare Fund Board. Both were already queued; neither has a verified raw PDF binary, byte count, SHA-256 or matching LFS payload in this check. Gazette candidates 278058 (“Tariff Value Notification”) and 278062 (Schedule III/Table listing) remain unclassified pending exact identity.
- **CBIC:** the latest surfaced item remains 10/2026-Central Tax (Rate), dated 28-Oct-2026. The Tax Information Portal search surface had responded in the prior source check, but direct access timed out; no newer CBIC instrument was verified.
- **GST Council:** the latest substantive item remains the 57th-meeting recommendations dated 08-Oct-2026. These are nonbinding recommendations until implemented by the appropriate notification or legislation.
- **Supreme Court / High Courts / ITAT:** no new substantive signed tax judgment/order body was verified. The prior Supreme Court latest-orders screen found no tax/revenue matter among the latest uploads. ITAT's 20-Nov additions were a 2027 holiday list, a notice about weeding old records and cause/pronouncement lists, not signed decisions. The Delhi High Court AM Mining India listing remains a candidate without its judgment body.
- **CESTAT / GSTAT:** CESTAT's final-order search remained unavailable/CAPTCHA-gated; GSTAT had a prior SSL handshake failure. No bypass was attempted.
- **India Code / treaties:** the CGST Act consolidation text dated 11-Jun-2026 remains terms-review-pending and binary-unverified. The legacy MEA treaty endpoint remained unavailable; no new DTAA/TIEA/MoU protocol was verified.

## Live repository state

Live `main` at start: `b7253a96c1743daf9a808abd928cff23a8bfb19f`; tree: `647f7bb13242e8415322e4c92052a64650d3b4dd`.

| Measure | Live value |
|---|---:|
| Queue records / unique IDs | 1,018 / 1,018 |
| Queue direct PDF URLs | 373 |
| Candidate PDF URLs | 103 (98 candidate-only) |
| Queue records with no PDF URL | 547 |
| Manifest records | 2,716 |
| Manifest downloaded / pending | 2,715 / 1 |
| Manifest duplicate IDs | 2 |
| Manifest-declared bytes | 1,820,669,294 |
| Downloaded-status bytes / pending-status bytes | 1,819,847,426 / 821,868 |
| Live tree entries | 4,445 |
| PDF paths | 2,726 |
| Pointer-sized PDF paths / ordinary Git PDFs | 2,459 / 267 |

The manifest totals are **declared metadata**, not a fresh archive-wide media re-hash. The last LFS crosswalk recorded 21 unmatched pointer paths; that crosswalk was not recomputed in this check. The tree contains 322,272 Git bytes of pointer text and 258,143,183 Git bytes of ordinary PDFs. Those figures are not the total LFS payload bytes. No archive-wide payload re-hash was performed.

The latest persisted manifest summary (12:37:09Z, before this Actions run) reports 0 attempts, 0 new files, 0 bytes downloaded/archived, 0 document-level failures and 886 permission-gate skips. It also records the active legacy-host cooldown for `www.incometaxindia.gov.in` through **2026-11-20T19:43:12Z** and two per-item retry-cooldown skips for NAA/SCI. These are the previous persisted script metrics, not a successful Actions run.

## Protected records

The live LFS pointer text was re-fetched for both protected documents. Pointer OID and size still match the manifest:

- Notification 121/2026: SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size **421,278** bytes.
- DGIT(Systems) Notification 3 of 2026: SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size **929,515** bytes.

Both remain `downloaded` in the manifest. Neither was requeued or re-downloaded. This verifies pointer text against manifest metadata, not a fresh download/re-hash of the LFS payload.

## Actions status and source-host limits

Latest workflow run: [#984](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44740988891), run ID `44740988891`, head `b7253a96c1743daf9a808abd928cff23a8bfb19f`. Job `136304295530` failed in four seconds with runner ID 0 and **zero steps**. Log retrieval returned 404 `BlobNotFound`; the exact runner-startup cause is therefore unavailable. No collector or host-probe step ran, and no source host can be described as having worked or failed from this runner attempt.

The current web-reader checks are not runner tests. Income Tax e-Filing, GST Council and DGTR pages/PDF text were reachable in the web reader. eGazette PDF text was searchable, but its homepage/direct opens had timed out in the previous check and the prior GitHub Actions `SSL: CERTIFICATE_VERIFY_FAILED` remains unresolved. The CBIC direct portal, ITAT open, CESTAT final-order search, GSTAT TLS and MEA treaty endpoint remain blocked or limited as described above. Keep TLS verification enabled; do not retry the legacy Income Tax host during its active cooldown.

## Highest-value historical gaps

1. Original/as-enacted Income-tax Act 1961 and full amendment, commencement and savings chain.
2. Original Income-tax Rules 1962, S.O. 969(E), amending notifications and corrigenda.
3. Year-wise Finance Acts, Bills and memoranda, keeping proposals separate from enacted law.
4. Income-tax Act 2025 and Income-tax Rules 2026 versions, transitional provisions, forms, schemas and amendments.
5. CGST/IGST/UTGST and Compensation Acts, post-2017 amendments, Rules, CBIC notifications/circulars/orders.
6. DTAA/TIEA/MoU texts and protocols with effective-date/version history.
7. Substantive signed Supreme Court, High Court, ITAT, CESTAT and GSTAT decisions.
8. Reconcile the 21 unmatched LFS pointers and perform a full payload re-hash.

## Next run priorities

1. Discover newly published official releases first and compare them with the previous successful check; keep Bills and nonbinding guidance separately labelled.
2. Resolve Gazette 278058/278059/278064/278062 from exact official alternate government URLs, without relaxing TLS or inferring instrument identity from catalogue titles.
3. Respect DGTR reproduction permission; do not archive the three new DGTR candidates unless permission or an exact separately verified Gazette publication is available.
4. Correct the DGTR PPM and R-134a listing/PDF date mismatches before classifying either as a new release.
5. Respect the `www.incometaxindia.gov.in` cooldown through 2026-11-20T19:43:12Z.
6. Continue historical subject/year catalogue reconciliation and the LFS pointer/payload audit.

Coverage remains partial. No completeness claim is made.
