# Live-first official release sweep and historical source-resolution

**3 November 2026 · 10:41 IST (05:11:40 UTC)**

## Executive result

No new primary-verified tax-law instrument was found in the 04:05–05:11:40 UTC window. No queue candidate or PDF binary was added. The pass did produce two useful source-resolution results: an alternate official Income Tax e-Filing PDF for an already archived notification, and a more precise record of why several 2010–2014 Finance Act sources cannot be treated as complete original texts.

## 1. New-release discovery

| Metric | Result |
|---|---:|
| New primary-verified tax-law instruments | 0 |
| New official candidates | 0 |
| New guidance candidates | 0 |
| New historical candidates | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Download attempts in this orchestration | 0 |
| Download failures in this orchestration | 0 |

### Official source findings

- **Income Tax:** The [official e-Filing Latest News entry](https://www.incometax.gov.in/iec/foportal/latest-news/11637), dated 27 October, links [Notification 137/2026, G.S.R. 901(E)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-10/Notification-no-137-2026.pdf), the Income-tax (Seventh Amendment) Rules, 2026, introducing Rule 281A and Form 173A. The page summary calls it “proposed”, but the linked PDF is the final notification. The same instrument is already downloaded in the manifest as Gazette 277288 (2,070,763 bytes; SHA-256 58905c33fa44a71d7229746b77635216651913e52ed2d6e81283542dbc651e7b). It was not requeued. The e-Filing PDF is recorded as an alternate official source lead only; its binary was not downloaded or independently hashed in this pass.
- **Income Tax reproduction terms:** The [Income Tax Department Copyright Policy](https://www.incometax.gov.in/iec/foportal/using-the-portal/webSitePolicies) says portal material may be reproduced free of charge if accurate, kept in its true context, not used misleadingly/derogatorily and prominently attributed; third-party IP is excluded. This is a source-specific reproduction permission, not a blanket licence for linked external websites or third-party content.
- **CBIC:** Latest visible dated CBIC batch remains 28 October. No new 3-Nov notification, circular or order was verified. Direct Tax Information Portal retrieval remains timed out and reproduction terms are unresolved.
- **eGazette:** Targeted official-domain searches found no new 3-Nov Ministry of Finance/Department of Revenue tax instrument. Actions #654 parsed seven index rows, found three relevant rows, added zero candidates and recognised three already queued. Nine binary retries were skipped under item cooldown. TLS verification remained enabled; this is not a claim that every Gazette issue was exhaustively enumerated.
- **GST Council:** The 57th-meeting recommendations dated 8 October remain the latest visible press release. They are nonbinding until implemented through operative instruments. The 47-page FAQ already in the manifest contains 57th-meeting recommendation material; its first page uses the generic heading “FAQs on GST Law and procedures”. A second official URL variant ending _0.pdf remains permission-held. No byte-identical duplicate claim was made.
- **Supreme Court/High Courts:** No new substantive tax judgment body was verified. The 3-Nov Delhi High Court pronouncement schedules checked contained no identified tax judgment. Cause lists and oral-mentioning lists were not treated as decisions.
- **ITAT:** The official Special Bench listing confirms four already-queued orders: M D Sons (13-Jul-2026), Kanwaldeep Kaur Sahney (02-Jun-2026), Malwa Gramin Bank connected appeals (05-May-2026), and Shreyas Naynish Modi (23-Jan-2026). Direct page retrieval returned HTTP 502; no case-specific order PDF was resolved.
- **CESTAT:** Final-order search remains CAPTCHA-gated; no bypass was attempted.
- **GSTAT:** No new substantive order was verified; the latest runner observation is four strict-TLS issuer/handshake failures.
- **DGTR:** The 2-Nov File 6/66/2026-DGTR / SETU AD/OI/067/2026 PUC/PCN communication is already queued. Actions #654 recorded three DGTR catalogue timeouts.
- **MEA:** No newly dated DTAA/TIEA/MoU protocol or Indian-notified treaty text was identified.

## 2. Historical source resolution

### Income-tax Act, 1961

The official India Code file [a1961-43.pdf](https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf) and its official upload endpoint [showfile](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile) identify Act 43 of 1961 and section 1(3)'s commencement date of 1 April 1962. The available text is a consolidated version with amendment footnotes, not the as-enacted original, and carries the disclaimer “Subject to verification and confirmation by the Department”. It remains a terms-held historical source lead; no binary, SHA-256 or LFS archive is claimed.

### Finance Acts 2010–2014

Six existing original-text candidates remain unresolved:

- central-finance-act-2010-act-14-2010-original-text-pending
- central-finance-act-2011-original-text-catalogue-only
- central-finance-act-2012-act-23-2012-original-text-pending
- central-finance-act-2013-act-17-2013-original-text-pending
- central-finance-act-2014-act-11-2014-original-text-pending
- central-finance-no-2-act-2014-act-25-2014-original-text-pending

Source findings:

1. The [India Code Finance Act 2010 result](https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification) identifies Finance Act 2010 (Act 14 of 2010) and Gazette date 10 May 2010, but the available PDF contains only sections 78–82. It is not the complete Act and will not be archived as one.
2. The [Legislative Department e-book](https://lddashboard.legislative.gov.in/sites/default/files/ebook/E-book_final_English_new.pdf) lists Finance Act 2013 (17 of 2013) and Finance (No.2) Act 2014 (25 of 2014), but it is an index/achievements document, not their original enactment binaries.
3. The [2013 Legislative Department Gazette compilation](https://www.legislative.gov.in/static/uploads/2025/06/983ede34ebe5cf8a6af7aab5d4b9f47e.pdf) contains a Finance Act 2013 corrigendum later in the compilation, but begins with a different Ordinance. It is not a standalone Finance Act or corrigendum PDF.

**Result:** zero complete original Finance Act binaries verified. Partial excerpts, catalogues and mixed Gazette compilations remain source leads only. No third-party mirrors were used for official archival media.

## 3. Actions and media verification

[Actions #654](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/41571362229) completed successfully, but it was a push-triggered run and attempted zero downloads.

| Metric | Result |
|---|---:|
| Download attempts | 0 |
| Download failures | 0 |
| New verified PDFs | 0 |
| Actual new LFS bytes | 0 |
| Permission skips | 256 |
| eGazette per-item cooldown skips | 9 |
| DGTR catalogue timeouts | 3 |
| GSTAT strict-TLS failures | 4 |
| Existing priority PDFs reverified | 30 |
| Existing LFS payload bytes reverified | 34,807,855 |
| Priority media failures | 0 |

The 34,807,855 bytes are existing payloads, not new uploads.

### Protected notifications

- **Notification 121/2026:** 421,278 bytes; SHA-256 068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f. LFS pointer OID/size match the manifest; actual payload and first-page identity passed in #654.
- **DGIT(Systems) Notification 3/2026:** 929,515 bytes; SHA-256 309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15. LFS pointer OID/size match the manifest; actual payload and first-page identity passed in #654.

Neither was requeued.

## 4. Live repository snapshot

**Main at run start:** 0f05285f9951b151355640d21e12c7bab88729a7  
**Tree at run start:** 9872a49ff78273c228be2bf0108377846e8a2321  
**Tree:** 4,074 entries, 2,713 PDF paths, not truncated; zero manifest PDF paths missing; 20 additional sample/fixture PDFs.

### Queue

- 326 candidates; 326 unique IDs; zero duplicate IDs.
- 213 with PDF URLs; 113 without.
- Blob SHA: 7550990f6afd7d0edb0e9afcdc10c76a886f108a.
- Last queue update: 02:37:45 UTC.

### Manifest

| Metric | Value |
|---|---:|
| Records | 2,704 |
| Downloaded records | 2,703 |
| Pending records | 1 |
| PDF records | 2,693 |
| Downloaded PDFs | 2,692 |
| Declared PDF-path bytes | 1,809,708,566 |
| Downloaded PDF-path bytes | 1,808,886,698 |
| Total manifest-declared bytes | **1,814,974,366** |

- Manifest blob SHA: f16fe4ffa6f2ea97d705a5dc3b26d23b43b3c9c5.
- Last manifest update: 02:25:05 UTC.
- The one pending manifest item remains Gazette 277401 (Titanium Dioxide), awaiting first-page identity verification.

No queue or manifest update was made because no new candidate or verified media justified one.

## 5. Exact source blockers

- **eGazette:** nine per-item retry-cooldown skips; previous strict-TLS certificate-verification failures remain. No TLS bypass.
- **Income Tax legacy API:** 11 prior HTTP 403 responses; cooldown through 20:15:24 UTC on 3 November. No retry during cooldown.
- **GSTAT:** four strict-TLS issuer/handshake failures in #654.
- **DGTR:** three official catalogue-page timeouts in #654.
- **CBIC Tax Information Portal:** prior direct retrieval timeout and unresolved reproduction terms.
- **ITAT:** official listing visible, direct page HTTP 502; case-specific order PDFs unresolved.
- **CESTAT:** CAPTCHA-gated final-order search; no bypass.
- **Courier CBIC/GST Council:** reproduction permission remains required; direct linking is not reproduction permission.
- **India Code:** current portal strict-TLS failure in prior runner probe; legacy source terms unresolved.

## 6. Historical coverage still open

- Original/as-enacted Income-tax Act 1961 and full amendment history.
- Income-tax Act 2025 and Income-tax Rules 1962/2026.
- Finance Acts, Bills and explanatory memoranda year by year.
- CGST/IGST/UTGST/Compensation Acts and post-2017 CBIC rules, notifications, circulars and orders.
- DTAA/TIEA/MoU texts and protocols, including Indian-notified treaty texts.
- Annual forms, instructions, FAQs, schemas and validation rules.
- Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgments/orders.

The last recorded audit identified 278 archived-but-unindexed documents. Only 80 LFS object hashes were checked in that audit. Prior tracked-object snapshots differ (2,488 vs 2,489). The full LFS hash audit and subject/year catalogue reconciliation remain incomplete; no family is declared complete.

## 7. Repository and automation status

This run updates only:

- research/source-registry.json — fresh source observations, the e-Filing alternate URL, and specific Finance Act source blockers.
- research/LATEST.md — this checkpoint.
- This report.

The queue, manifest, COVERAGE.md, backfill-plan.md and ingestion workflow are unchanged. No PDF media or LFS objects were written.

The separate hourly NeuroTrom automation remains enabled with no end date. The repository workflow still declares cron 21 * * * * UTC. Latest observed scheduled Actions event is #651; #654 is push-triggered. The repository workflow enabled-state flag is not directly verified, so the absence of a later scheduled event is recorded as an observability warning, not proof of disablement.

---

**No new tax-law media is claimed in this report.**