# NeuroTrom live-first tax-law release sweep and historical backfill

**Checked:** 2026-11-18 08:06:08 UTC  
**Main SHA at start:** `f0de5f32a0e8dc1d4448d7052e7f6cb020015231`  
**Queue update commit:** `58927266971e8f16c5a2d8b1b5a2ea9a3619c1a7`  
**Queue blob before update:** `ec8537a889bedcc289498a3b7a2e27b927a6afce`  
**Manifest blob checked:** `6fbe4447cad638495646edbc45a3b1964473dd5d`

## Delta

- **New dated official publications discovered:** 2 candidates — one Supreme Court customs-law order listing and one DGTR trade-remedy procedural notice.
- **New official form availability:** 1 — FADS 2026 Form 3 is available through the Income Tax Department's online filing interface; no publication date or public blank PDF is shown.
- **Historical candidates added:** 2 — a substantive Delhi High Court customs/treaty judgment and a separate original-promulgation target for the Income-tax Rules, 1962.
- **Queue:** 983 records / 983 unique IDs after this update; 367 direct PDF URLs, 102 candidate PDF URLs (97 candidate-only), 616 records without a direct PDF URL, and 519 with neither a direct nor candidate PDF URL.
- **New PDFs verified:** 0. **Actual bytes added to LFS:** 0. **Downloader attempts/failures in this research run:** 0/0; this run performed discovery and metadata queueing, not media ingestion.
- No manifest, workflow, ingester or LFS media files were changed. Queue JSON was compactly serialized for the authenticated Contents API payload; its JSON structure and existing records were preserved.

## New official releases and updates

### 1. Supreme Court — Rajasthan Metals v. Union of India

- Official listing: [Supreme Court latest orders](https://www.sci.gov.in/latest-orders/)
- Viewer: [Diary No. 27509/2026, order dated 17-Nov-2026](https://www.sci.gov.in/view-pdf/?diary_no=275092026&from=latest_judgements_order&order_date=2026-11-17&type=o)
- Listing identifies SLP(C) No. 16692/2026, Diary No. 27509/2026, order date 17-Nov-2026 and upload timestamp 18-Nov-2026 12:29:46 IST (06:59:46 UTC).
- The underlying customs/treaty subject is confirmed by the official [Delhi High Court judgment in W.P.(C) 11126/2025](https://delhihighcourt.nic.in/app/showFileJudgment/VKR28042026CW111262025_134600.pdf), concerning AIFTA preferential customs duty, regional value content, CAROTAR and Customs Act section 28DA.
- The Supreme Court viewer returned a JavaScript loading shell and did not expose a PDF binary. The order is queued as a **court-order candidate only**; its body, holding and precedential significance remain unverified. No direct PDF URL was invented.

### 2. DGTR — Counterbalance Forklifts procedural notice

- Official PDF: [Notice dated 17-Nov-2026, F. No. 6/60/2026-DGTR, SETU case AD/OI/061/2026](https://dgtr.gov.in/sites/default/files/2026-11/16-11-2026_Notice_Meeting%20on%20PUC%20and%20PCN_AD_OI_061_2026.pdf)
- The official two-page PDF identifies the case and date. It schedules a PUC/PCN methodology meeting for 1-Dec-2026 and extends the questionnaire-response deadline until the notice finalising the methodology is issued after that meeting.
- This is a **procedural trade-remedy notice**, not a duty-imposition notification or final finding.
- [DGTR website policy](https://dgtr.gov.in/en/website-policy), section 1, requires prior email permission to reproduce website material; direct hyperlinks are permitted. The candidate is therefore permission-held, with no binary download or LFS archival.

### 3. Income Tax Department — FADS Form 3 online availability

- Official portal: [Income Tax e-Filing home](https://www.incometax.gov.in/iec/foportal/)
- Official manual: [Form 3 of FADS 2026 — User Manual](https://www.incometax.gov.in/iec/foportal/newdownloads/form3-um)
- The homepage states that Form 3 is now available for online filing. The manual identifies it as the Rule 7 intimation of payment under the Foreign Assets of Small Taxpayers Disclosure Scheme Rules, 2026.
- No publication date/version is displayed and no public blank Form 3 PDF was found. The manual says a taxpayer can download their **filed** Form 3 after submission; that taxpayer-specific PDF is not a public blank form. The queue entry is metadata-only.

### Other listings screened

- The DGTR page also showed an 18-Nov registered-interested-parties list for Hot Rolled Flat Products. It was not queued as law: it is a non-operative party list, not a tariff instrument, final finding or substantive order.
- The 18-Nov Supreme Court order listings were screened. No additional tax nexus was established from the other titles; no unsupported classifications were added.
- The Income Tax e-Filing page's latest dated statutory updates remained 6-Nov-2026 (Notification 141/2026) and 3-Nov-2026 (Notification 139/2026). No newer CBDT notification/circular was verified in this sweep.
- No new enacted Finance Act, Bill, Rule amendment, CBDT/CBIC instrument, GST Council material or treaty/protocol was verified in this sweep.

## Historical backfill candidates

### Delhi High Court — Rajasthan Metals & Ors. v. Union of India & Ors.

- Official PDF: [W.P.(C) 11126/2025 and connected matters, judgment dated 28-Apr-2026](https://delhihighcourt.nic.in/app/showFileJudgment/VKR28042026CW111262025_134600.pdf)
- The official 66-page PDF text was parsed and the first-page case/date identity matched. The judgment addresses AIFTA preferential rates for copper tubes/pipes, 35% regional value content, Rules of Origin, CAROTAR and Customs Act section 28DA. The petitions were dismissed; petitioners remain free to raise all pleas before the adjudicating authority, which must pass a reasoned speaking order.
- [Delhi High Court copyright policy](https://delhihighcourt.nic.in/web/copyright-policy) requires prior permission before reproducing website material. The PDF is therefore candidate-only. No raw binary signature, actual byte count, SHA-256 or LFS pointer has been verified.

### Original Income-tax Rules, 1962 — S.O. 969(E)

- An official India Code CBDT amendment notification cites the principal Income-tax Rules, 1962 as published vide S.O. 969(E) dated 26-Mar-1962: [official reference notification](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ITA_Notification_Section_56_Notification_No_23_2018_Dated_24_05_2018.pdf&type=notification).
- A separate metadata-only candidate was added for the original promulgating instrument. The amendment notification is **not** a substitute for the original Rules text. No original Gazette PDF was located and no commencement/effective date was inferred.
- This remains separate from the existing consolidated Income-tax Rules, 1962 candidate.

## Live manifest and LFS evidence

- Manifest: **2,715 records**, **2,713 unique document IDs**, **2,714 marked downloaded**, **1 pending identity verification**.
- Manifest-declared bytes: **1,820,048,742**. These are manifest claims, not bytes newly transferred in this run.
- Latest repository integrity result available at 2026-11-18 05:41:47 UTC: LFS tracked **2,506**; archive on-disk **2,449**; hash-checked **80**; full-hash audit **false**; one pending manifest file on disk (the titanium-dioxide candidate); one on-disk Finance Act 2025 alias with no manifest path; **278** archived documents not yet in the search index.
- The last full tree snapshot available (2026-11-18 01:40:02 UTC) reported **2,725 PDF paths**, **2,458 LFS pointer texts** (322,141 Git pointer-text bytes), **267 ordinary Git PDF paths** (258,143,183 bytes), and **21 unmatched LFS pointer paths**. Pointer-text bytes are not LFS payload bytes. No archive-wide LFS payload rehash was performed.
- The previous snapshot's `tree_sha_before_final_registry_refresh` equalled its commit SHA and is not treated as a verified Git tree SHA. The current recursive tree could not be fetched: the connector rejected the private-repository Git Trees REST endpoint. The current main head and exact queue/manifest blobs were fetched through authenticated GitHub file/blob actions. The current head commit diff changed only evaluation results, manifest and queue files; it contained no PDF/LFS path changes.
- Notification 121/2026 remains downloaded and its live LFS pointer matches the manifest: **421,278 bytes**, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, pointer OID and size match.
- Notification 3 of 2026 remains downloaded and its live LFS pointer matches the manifest: **929,515 bytes**, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, pointer OID and size match.
- Neither protected notification was requeued. Their prior materialized-binary verification dates remain 1-Nov-2026; this run rechecked manifest records and live Git LFS pointer text, not the underlying LFS payload bytes.

## Source access and blockers

**Official sources that responded through web inspection:** `www.incometax.gov.in`, `www.sci.gov.in/latest-orders`, `delhihighcourt.nic.in`, `dgtr.gov.in`, `www.gstcouncil.gov.in`, `cbic-gst.gov.in`, `www.indiacode.nic.in`, and `upload.indiacode.nic.in`.

**Failed or limited:**
- `egazette.gov.in`: direct official page timed out; prior GitHub Actions runs recorded TLS certificate verification failures. TLS verification was not disabled.
- `taxinformation.cbic.gov.in`: direct page timed out; no new official alternative URL for the exact pending Gazette instruments was verified.
- `www.itat.gov.in`: judicial/notice-board page timed out; no new substantive order body verified.
- `gstat.gov.in`: prior runner-side SSL handshake failures remain; no retry was made from this web-only run.
- `www.sci.gov.in/view-pdf`: official viewer shell exposed no PDF binary; the source cooldown was respected.
- `www.incometaxindia.gov.in`: active source cooldown until 2026-11-18 18:27:04 UTC following 11 HTTP 403 failures; not retried.
- CESTAT was CAPTCHA-gated; no bypass attempted.

All host observations in this run are web-reader observations, not GitHub Actions runner connectivity tests. The exact alternate official binary URLs for the pending Gazette candidates remain unresolved.

## Workflow and Actions

- Workflow: `.github/workflows/ingest-official-pdfs.yml`, blob SHA `0739c35bcdef02cc511fc8e47218dba91e8b0df8`. Its `21 * * * *` UTC schedule remains configured and its discovery steps precede ingestion. No workflow change was made.
- Ingester: `scripts/ingest_official_pdfs.py`, blob SHA `9b397641` (prefix); cooldown and permission handling remain in place. No script change was made.
- Last Actions run for which detailed repository records were available: [run #973, attempt 3](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/44194902036). It failed before runner allocation; job 134509534742 had 0 steps and log retrieval returned 404 `BlobNotFound`.
- The current Actions run list could not be retrieved because the authenticated connector rejected the private-repository Actions API endpoint. No claim is made that #973 is the latest run; newer run URLs/conclusions remain unverified.

## Highest-value remaining gaps

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement chain; the current India Code text is a consolidated version, not the original Gazette text.
2. Original Income-tax Rules, 1962 and complete Income-tax Rules, 2026 version history, including amending notifications and corrigenda.
3. Finance Acts, Bills and memoranda by year, including source-complete historical catalogues.
4. CGST/IGST/UTGST and Compensation Acts with post-2017 amendments; CBIC Rules, notifications, circulars, orders and annual forms/schema/validation rules.
5. Treaty/protocol inventory and substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions/orders by year and subject.
6. Resolve 21 unmatched LFS pointer paths, index 278 archived documents, reconcile the one pending manifest file and the unmanifested Finance Act 2025 alias, and perform a full LFS payload hash audit.
7. Locate exact alternate official binary sources for the eGazette candidates while retaining verified TLS and respecting source cooldowns.

**No completeness claim is made. No PDF was archived in this run.**
