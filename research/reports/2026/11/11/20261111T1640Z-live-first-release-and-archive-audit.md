# NeuroTrom Tax-Law Collector — live-first release and archive audit

**Checked:** 11 November 2026, approximately 16:40 UTC (22:10 IST)  
**Main at start:** `b6faa7068e16d85ad756c3f51b444c2340ed0910`  
**Recursive tree:** `71cd696847fdcb5c9562411d6b22601a6f644c81` — 4,324 entries, not truncated.

## 1. New official releases — primary workstream

The last persisted full source sweep was 12:05:06 UTC. This pass rechecked the principal current-release catalogues through approximately 16:40 UTC.

**New binding tax instruments verified: 0. New substantive tax judgment/order bodies verified: 0. New official guidance versions verified: 0. New queue IDs added in this pass: 0.**

- **Income Tax Department / CBDT:** the official Latest News catalogue still shows Notification 141/2026 dated 4-Nov (portal date 06-Nov; effective 01-Apr-2026) and Notification 139/2026 dated 30-Oct (portal date 03-Nov). The 27-Oct Seventh Amendment Rules entry is expressly a proposal, not enacted Rules. All are already represented in the archive/queue. [Official catalogue](https://www.incometax.gov.in/iec/foportal/latest-news).
- **CBIC:** the Tax Information Portal search surface still exposes 28-Oct-2026 Notification 10/2026-Central Tax (Rate); direct page open returned 502, so no new binary or runner reachability was verified. [Official portal](https://taxinformation.cbic.gov.in/).
- **GST Council:** the latest substantive press-release entry remains the 57th Meeting recommendations dated 08-Oct-2026. Treat these as recommendations/nonbinding material unless and until implemented through operative instruments. [Official press-release catalogue](https://gstcouncil.gov.in/press-release).
- **DGTR / trade remedies:** the official homepage lists four 11-Nov procedural publications (Ceramic Tablewares extension; Persulphates PUC/PCN and questionnaire-response notice; DCC PUC/PCN and questionnaire-response notice; Sodium Cyanide PUC/PCN and questionnaire-response notice) and a 10-Nov Copper Tubes CVD PUC/PCN methodology notice. These are procedural investigation materials, not duty-imposition notifications. All four 11-Nov records and the 10-Nov Copper item are already represented in the live queue; no duplicate IDs were added. Their queue permission gate requires prior reproduction permission, so no media retrieval was attempted. [Official DGTR listing](https://www.dgtr.gov.in/en).
- **ITAT:** the visible 10-Nov uploads include pronouncement/cause lists for 11-Nov and administrative material, not individual signed order bodies. They were not classified as substantive judgments. [Official ITAT notice board](https://itat.gov.in/judicial/notice_board).
- **Supreme Court / High Courts:** no new substantive tax decision body was verified in this pass. The latest-orders page timed out and the latest-judgments page was not accessible in this web check; this is not evidence that no decisions were issued.
- **eGazette:** no new tax-specific Gazette instrument identity and exact PDF binary were verified in this pass. The prior GitHub Actions strict-TLS certificate-verification failure remains unresolved; TLS was not bypassed.

The live queue rose from 893 records at the 12:05 UTC checkpoint to 894 records before this pass. The additional 11-Nov Ceramic DGTR record is already present in the live queue at run start; this pass itself added no queue IDs.

## 2. Historical source-resolution workstream

The official India Code catalogue identifies the Income-tax Act, 1961 as Act 43 of 1961, enacted 13-Sep-1961 and generally enforced from 01-Apr-1962. An official India Code upload-subdomain PDF route was rechecked for the existing historical-consolidation candidate. The extracted copy is **not** the original as-enacted Act: it contains later amendment footnotes, carries a Department verification caveat, and the available text extraction ends at printed page 200 in the middle of section 35AD. Its exact consolidation cutoff and completeness are unverified. No raw PDF binary, `%PDF-` signature, final runner URL, byte count, SHA-256, LFS pointer or reproduction permission was established. The existing candidate remains `terms_review_pending`; it must not be treated as the original Act or a complete Act. [India Code Act metadata](https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search) · [official PDF text view](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=a1961-43.pdf&type=actfile).

Finance Act, 2010 remains a high-value historical gap. The official India Code-hosted CBDT Circular 01/2011 is explanatory notes to the Finance Act, 2010, not the enacted Act itself; no exact official Act binary was resolved in this pass. Keep explanatory circulars distinct from enacted Finance Acts. [Official Circular 01/2011 text](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_2_2_00039_196143_1524045010860&filename=ita_circulars_circular_no_1_2011_dated_6_4_2011.pdf&type=circular).

No historical queue IDs or verified historical PDF media were added in this pass. The existing India Code candidate remains pending rights review and binary validation.

## 3. Live queue and manifest

| Measure | Live value |
|---|---:|
| Queue records / unique IDs / duplicates | 894 / 894 / 0 |
| Direct PDF URLs | 344 |
| Candidate PDF URLs | 58 |
| Candidate-only URLs | 53 |
| Records without direct or candidate PDF URL | 497 |
| Manifest records | 2,708 |
| Downloaded-status / pending identity | 2,707 / 1 |
| Manifest PDF paths / downloaded PDF paths | 2,697 / 2,696 |
| Total manifest-declared bytes | 1,816,515,074 |
| PDF-path declared bytes | 1,811,249,274 |

These are manifest declarations and tree metadata, not a fresh full-payload rehash.

## 4. PDF media and Git LFS crosswalk

- Live tree PDF paths: **2,718**.
- LFS pointer-text files: **2,451**, occupying **321,223** Git-tree bytes.
- Manifest-tracked LFS pointers: **2,430**, declaring **1,553,106,091** payload bytes.
- Ordinary-Git PDFs: **267**, occupying **258,143,183** bytes.
- Unmanifested LFS pointer paths: **21**.
- Manifest PDF paths missing from the tree: **0**.
- Full LFS payload rehash/rematerialization: **not performed**.
- New verified PDFs this pass: **0**.
- Actual LFS payload bytes uploaded this pass: **0**.

Pointer-text size is not payload size. No claim of fresh binary validation is made from the LFS pointer text alone.

### Protected notifications

- **CBDT Notification 121/2026:** remains `downloaded`, 421,278 bytes, SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The live LFS pointer OID and size match the manifest. The manifest records a prior workflow verification of the `%PDF-` signature and first-page identity on 23-Oct-2026; the payload was not freshly rematerialized in this pass.
- **DGIT(Systems) Notification 3 of 2026:** remains `downloaded`, 929,515 bytes, SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The live LFS pointer OID and size match the manifest. The payload was not freshly rematerialized in this pass.

Neither protected notification was requeued.

## 5. Actions and collector execution

[Actions run #929](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43059703973) failed before visible steps:
- Job: `130658599346`; visible steps: **0**.
- Job log retrieval returned HTTP 404 `BlobNotFound`.
- No runner allocation, collector execution, source probes or PDF attempts occurred.
- Collector attempts: **0**; collector retrieval/validation failures: **0** (the collector did not execute).
- The exact platform/infrastructure cause is not exposed by the available Actions metadata.

The authoritative workflow YAML still declares discovery before ingestion and the hourly cron `21 * * * *` UTC. The scheduled monitoring task remains enabled. This run did not dispatch another manual workflow run; the next scheduled attempt remains the recovery path.

The last manifest collector summary (15:44:28 UTC) is not an Actions result. It records 0 attempted entries, 0 failures, 0 new files and 0 bytes archived, with 770 permission skips and 15 item-level cooldown skips.

## 6. Source access and exact blockers

Web/catalogue observations are not GitHub Actions runner observations. No current runner-side host test was possible because run #929 had no steps.

- `www.incometax.gov.in`: Latest News HTML responded; latest dated statutory entry remains 06-Nov.
- `dgtr.gov.in`: official homepage/catalogue responded and exposed the four 11-Nov procedural records.
- `gstcouncil.gov.in`: official press-release catalogue responded; 08-Oct recommendations remain latest substantive release.
- `upload.indiacode.nic.in`: official PDF text view responded, but only a partial 200-page extract was exposed; terms and raw-binary validation remain unresolved.
- `taxinformation.cbic.gov.in`: search surface shows 28-Oct material; direct open returned 502. Prior runner issuer-chain TLS/502 issue remains untested.
- `itat.gov.in`: notice-board search listing visible; direct open timed out.
- `sci.gov.in`: latest-orders timed out; latest-judgments endpoint inaccessible in this web check.
- `egazette.gov.in`: prior runner `SSL: CERTIFICATE_VERIFY_FAILED` and direct timeout/502 remain; no TLS bypass and no current runner retest.
- `www.incometaxindia.gov.in`: active HTTP 403 cooldown through **2026-11-11 18:43:38 UTC** after 11 prior 403 failures; no retry during cooldown.
- `gstat.gov.in`: four prior strict-TLS handshake failures; not retested because no runner was allocated.
- `cestat.gov.in`: final-order search remains CAPTCHA-gated; no bypass.
- `mea.gov.in`: treaty database direct access remains 403/redirect-to-error in prior observations; no new treaty/protocol verified.

## 7. Highest-value historical gaps still open

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history.
2. Original as-enacted Income-tax Act, 2025 and strict-TLS provenance/version history.
3. Finance Acts/Bills/memoranda year by year, especially 2009–2014 and the complete Finance Act, 2010 binary.
4. Complete Income-tax Rules 1962 and 2026, amendments and corrigenda.
5. CGST, IGST, UTGST and Compensation Acts, plus post-2017 CBIC Rules, notifications, circulars and orders.
6. DTAA/TIEA/MoU treaty texts, protocols and commencement/effective dates.
7. Substantive Supreme Court, High Court, ITAT, CESTAT and GSTAT judgment/order bodies.
8. Annual forms, instructions, FAQs, schemas and validation rules.
9. Reconcile the 21 unmanifested LFS pointers and perform a complete payload integrity audit.

No subject/year catalogue family is complete. **Coverage remains incomplete.**

## 8. Live blob SHAs at start

- Queue: `7af9828748d9a46f0d4dfa62981beb80c7b26846`
- Manifest: `fb4e4c97dd7a9c399c50081c70f3e4a1ff806658`
- Source registry: `a56fc7a59ade7882047879b9fad28bd40e9d45e5`
- Coverage: `ccf87513125f59f78443bf5159b76abe47ed2842`
- Backfill plan: `9525c03c3f22adcc02425ca11466e4131f2637d0`
- Latest: `ace9dce0078978de8b33a5d101e655c6bd3d4e0a`
- Workflow: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
