# NeuroTrom live-first tax-law release and backfill check

- Checked: 2026-11-16 02:34:21 IST (2026-11-15T21:04:21Z)
- Main SHA at start: e660d35863da1936644b1ea7f09b815460df3c69
- Main tree SHA: 69344e5993336cf146b1256de140df195c0f98a0 (4398 entries; not truncated)
- Release checkpoint: 15-Nov-2026 20:06:48 UTC. It is **not advanced** in this run because eGazette/CBIC direct media and several tribunal decision routes remain unresolved.

## 1. New-release discovery

**New in-scope primary-verified instruments: 0. New substantive tax judgment/order bodies: 0. New queue IDs: 0. New verified PDFs: 0. Actual LFS payload bytes added: 0.**

Official listings checked:

- **Income Tax e-Filing:** Latest News shows Notification 141/2026 (dated 04-Nov, listed 06-Nov, effective 01-Apr-2026), Notification 139/2026 (dated 30-Oct, listed 03-Nov), and the 27-Oct Seventh Amendment Rules proposal. The proposal remains a proposal, not notified Rules. No later dated statutory item surfaced. https://www.incometax.gov.in/iec/foportal/latest-news
- **CBIC-GST:** Homepage What's New continues to show HSNS Notifications 01/02/03 of 2026, Advisory 09/2026 and HSNS Act 35/2025; no newer in-scope item surfaced. https://cbic-gst.gov.in/
- **CBIC Tax Information Portal:** Search indexing surfaces Notification 10/2026-Central Tax (Rate), dated 28-Oct. Direct portal open timed out; no new instrument or runner test. https://taxinformation.cbic.gov.in/
- **GST Council:** The 57th Meeting recommendations dated 08-Oct remain the latest substantive release. These are recommendations, not operative law until implemented by competent instruments. https://gstcouncil.gov.in/press-release
- **Supreme Court:** Latest visible judgment is dated 06-Nov and is non-tax; Latest Orders shows a 05-Nov non-tax order and no newer records. No substantive tax decision body surfaced. https://www.sci.gov.in/
- **ITAT:** Mumbai pronouncement list for 13/16-Nov and 16-Nov cause lists surfaced. They are listing aids, not signed individual judgments. The direct notice-board page timed out. https://itat.gov.in/judicial/notice_board
- **GSTAT:** Official homepage and announcements are searchable; the E-Journal announcement reports judgments through 31-Aug-2026. The 03-Nov BharatKosh circular is already represented in the queue. No new individual judgment body surfaced. https://www.gstat.gov.in/announcements
- **CESTAT:** Official Final Order Detail/Search pages are visible, but case search requires CAPTCHA. No CAPTCHA bypass was attempted and no new signed order body was verified. https://cestat.gov.in/final-order-status-all
- **DGTR SETU:** Two 15-Nov extension notices surfaced for AD/MTR/006/2026 (Sodium Cyanide) and AD/SSR/013/2026 (DCC). Publication timestamps were not exposed. They are procedural trade-remedy extensions, not operative customs-duty instruments or substantive final findings; no direct PDF binary resolved and no queue item was added. https://setu.dgtr.gov.in/Notifications
- **MEA treaties:** The official Indian Treaties Database page reports last updated 10-Mar-2025. No new tax treaty/protocol surfaced in this pass. https://www.mea.gov.in/treaty.htm

No third-party mirror was used to classify or archive an instrument. Web-search/page observations are not GitHub Actions runner tests.

## 2. Historical backfill finding — Income-tax Act, 1961

The official India Code record confirms Act ID 196143, Act No. 43 of 1961, enacted 13-Sep-1961 and enforced from 01-Apr-1962. The official PDF is reachable through the web text reader:

- Record: https://www.indiacode.nic.in/handle/123456789/2435?col=123456789%2F1362&view_type=search
- PDF: https://www.indiacode.nic.in/bitstream/123456789/2435/1/a1961-43.pdf

This PDF is **not the original as-enacted text**. Its text includes later insertions/amendment notes (for example section 5A inserted by Act 32/1994 and later amendment references) and the note “Subject to verification and confirmation by the Department”. Its exact consolidation cut-off and reproduction basis remain unresolved. The existing queue candidate `indiacode-income-tax-act-1961-official-text-version-status-pending` already represents it; no new ID was added. Keep the separate original-as-enacted Gazette candidate pending.

For Finance Act 2010, the official India Code file located in this pass is only a section 78 extract, not the full enacted Act. The full Act 14/2010 binary remains unresolved:
https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification

No raw PDF binary was downloaded in this pass. No `%PDF-` signature, final binary URL, byte count, SHA-256 or LFS pointer was verified for the India Code lead.

## 3. Live repository state

| Metric | Live value |
|---|---:|
| Queue records / unique IDs | 941 / 941 |
| Queue direct PDF URLs | 365 |
| Candidate PDF URL records / candidate-only | 79 / 74 |
| Queue records without direct/candidate PDF URL | 502 |
| Manifest records / unique IDs | 2714 / 2712 |
| Downloaded / pending identity | 2713 / 1 |
| Manifest-declared bytes | 1,819,848,171 |
| Git tree entries | 4398 |
| PDF paths | 2724 |
| LFS pointer files / pointer-text bytes | 2457 / 322,010 |
| Ordinary Git PDF blobs / bytes | 267 / 258,143,183 |
| Manifest-matched pointers / unmatched pointers | 2,436 / 21 |
| Manifest-declared payload bytes for matched pointers | 1,556,439,188 |
| Explicit media-verification subset | 33 records / 36,369,157 bytes |

The manifest-declared matched-payload figure is not a fresh payload rehash. The full archive-wide LFS payload rehash remains outstanding. The 21 unmatched pointer paths remain an integrity-review queue; no claim of complete coverage is made.

The latest stored collector summary (15-Nov 20:22:52 UTC) records 0 attempted entries, 0 new files, 0 archived bytes and 0 collector failures; 823 permission skips and 10 item retry-cooldown skips. The legacy host www.incometaxindia.gov.in remains on manual cooldown until 16-Nov 14:41:03 UTC after 11 HTTP 403 failures. The cooldown was respected.

### Protected notifications

- Notification 121/2026: manifest status downloaded; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`. The 131-byte LFS pointer OID and size match the manifest.
- DGIT(Systems) Notification 3 of 2026: manifest status downloaded; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. The 131-byte LFS pointer OID and size match the manifest.

Neither was requeued. Pointer agreement was checked; this pass did not re-download or rehash their LFS payloads.

## 4. Workflow and source blockers

Latest visible GitHub Actions runs:

- Scheduled #955: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43743106772
- Manual #956: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43747578068

Both failed with no visible job steps; the job-log retrieval endpoint returned 404 BlobNotFound. Their head SHA was `567206ef14d20433ae78c675baec9c97fa0a7ace`, seven commits behind the live main SHA at run start. Collector execution and runner-side host probes cannot be verified. The stored manifest summary's zero attempts must not be misreported as a successful ingestion run.

Exact current blockers:

- eGazette direct PDF retrieval: previous runner `SSL: CERTIFICATE_VERIFY_FAILED`; no TLS bypass and no retry during item cooldown.
- CBIC Tax Information Portal: direct web open timed out; only search-index evidence for 28-Oct was available.
- ITAT notice board: search index works, direct page timed out; no signed individual judgment body.
- CESTAT: final-order case search is CAPTCHA-gated; no bypass.
- GSTAT: homepage/announcement index works, but individual judgment media route and raw PDFs remain unresolved.
- Legacy Income Tax document API: active 24-hour manual cooldown until 16-Nov 14:41:03 UTC.
- India Code: consolidated Act PDF version cutoff/reuse basis unresolved; original as-enacted copy still not located.
- Finance Act 2010: only partial section 78 extract located; full enacted Act binary unresolved.
- MEA treaty database: public page metadata last updated 10-Mar-2025; item-level treaty verification remains necessary.

The GitHub workflow remains configured for hourly execution at minute 21 UTC, with new-release discovery before historical backfill and ingestion. The separate hourly automation remains enabled with no end date.

## 5. Next highest-value work

1. Resolve exact official Gazette/alternate-government binaries for pending 13/14-Nov Ministry of Finance entries without disabling TLS.
2. Locate the original as-enacted Income-tax Act, 1961 and complete amendment/commencement chain; retain the India Code consolidated copy as a separate version.
3. Resolve complete Finance Act 2010 and year-wise Finance Acts/Bills/memoranda, prioritising 2009–2014.
4. Locate full Income-tax Rules 1962/2026 and amendment/corrigenda/forms/schema chain.
5. Expand GST Acts, Rules and CBIC circular/notification/order coverage.
6. Reconcile treaty/protocol texts and signed SC/HC/ITAT/CESTAT/GSTAT decisions.
7. Resolve the 21 unmatched LFS pointers and complete the payload rehash.

**Run delta:** 0 new in-scope queue IDs; 0 new PDFs; 0 actual LFS payload bytes; queue and manifest unchanged; documentation/source observations updated only. Coverage remains incomplete.
