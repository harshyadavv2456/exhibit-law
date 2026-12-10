# Live-first official tax-law sweep and historical source audit

**Checked:** 16 November 2026, 07:43 IST (02:13:35 UTC)  
**Discovery window:** 2026-11-16T01:08:19Z to 2026-11-16T02:13:35Z  
**Repository:** [NeuroTrom-legal](https://github.com/harshyadavv2456/NeuroTrom-legal)  
**Main at start:** `957cf491fda6437cf3fa60b891a9dea55c41f307`

## Executive result

- **New binding tax instruments:** 0 verified.
- **New dated official guidance versions:** 0 verified.
- **New substantive tax judgment/order bodies:** 0 verified.
- **New queue candidate IDs:** 0; two existing GSTAT listing records showed a new/changed index date signal, but the official homepage and latest-updates table conflict. Existing candidates remain unresolved; no duplicate was created.
- **New verified PDF binaries:** 0.
- **Actual new LFS payload bytes:** 0.
- **Historical work:** the official India Code-hosted Finance Act 2010 extract was inspected more precisely; it contains sections 78–82, not the whole Act. This corrects the earlier backfill note that described it as section 78 only.

## New-release discovery

### Income Tax Department / CBDT

The official e-Filing Latest Updates surface still shows Notification No. 141/2026 (dated 4 November; listed 6 November; effective 1 April 2026) and Notification No. 139/2026 (dated 30 October; listed 3 November). The 27 October Seventh Amendment Rules entry remains a proposal, not an enacted rule. No later dated statutory item surfaced.

Official listing: https://www.incometax.gov.in/iec/foportal/latest-news

### CBIC / GST

The official CBIC Tax Information search surface continues to show the 28 October 2026 rate-notification batch: 10/2026-Central Tax (Rate), 10/2026-Integrated Tax (Rate), 10/2026-Union Territory Tax (Rate), and 09/2026-Central Tax (Rate). All four are already represented in the live queue. Direct PDF endpoints for the three 10/2026 notifications timed out during this check; no binary, first-page identity, final response URL, byte count or SHA-256 was verified.

Official index: https://taxinformation.cbic.gov.in/  
Existing PDF endpoints tested:  
- https://taxinformation.cbic.gov.in/view-pdf/1010787/ENG/Notifications  
- https://taxinformation.cbic.gov.in/view-pdf/1010792/ENG/Notifications  
- https://taxinformation.cbic.gov.in/view-pdf/1010797/ENG/Notifications

### GST Council

The latest substantive press release surfaced remains the 57th GST Council meeting recommendations dated 8 October 2026; related FAQs are already represented in the queue. Recommendations remain nonbinding until implemented by operative statutory instruments.

Official sources: https://www.gstcouncil.gov.in/press-release and https://www.gstcouncil.gov.in/what-s-new

### GSTAT

The official Latest Updates table currently displays 15 November 2026 against:
1. “Circular regarding payments on BharatKosh”; and
2. “Reconstitution of Benches and revised classification of categories of cases in GSTAT”.

However, the homepage cards still show 3 November 2026 for the BharatKosh circular and 1 August 2026 for the bench-reconstitution item. The two corresponding queue candidates already exist, both with publication date intentionally blank because of the prior conflict. No circular number, operative text, effective date or attachment identity was resolved. The 15 November table value is therefore recorded as an index-date observation, not accepted as a confirmed publication or instrument date. No duplicate or new legal classification was added.

Official listing: https://www.gstat.gov.in/Whats-new  
Official detail surfaced by search: https://gstat.gov.in/whats-new/36

### ITAT, courts, Gazette and treaties

- ITAT’s official homepage now lists 16 November cause/pronouncement lists. These are procedural lists, not signed individual decision bodies; no new substantive tax judgment was verified. https://itat.gov.in/
- No new tax-specific 15–16 November eGazette instrument was identified in the indexed search. The 14 November weekly issue candidates 277905–277907 remain unclassified and queued; no constituent PDF was identity-verified. No runner-side eGazette probe was possible.
- No new signed Supreme Court or High Court tax judgment/order body surfaced in the bounded search.
- The MEA Indian Treaties Database remains the official discovery catalogue, but its page reports last updated 10 March 2025; no new 2026 DTAA/TIEA/protocol was surfaced. https://www.mea.gov.in/treaty.htm

## Historical backfill work

### Finance Act, 2010 — partial extract scope corrected

Official India Code-hosted file:  
https://upload.indiacode.nic.in/showfile?actid=AC_DL_64_854_00004_00004_1552646831403&filename=noti_cst_act_2010.pdf&type=notification

The extracted document identifies “THE FINANCE ACT, 2010”, Act No. 14 of 2010, and Gazette of India Extraordinary No. 18, Part II, Section 1, dated 10 May 2010. Its readable content runs through sections 78–82, all amendments to the Central Sales Tax Act, 1956. It is a partial extract, not the complete Finance Act. The earlier note describing it as section 78 only is superseded by this correction. No raw PDF binary, `%PDF-` signature, final binary URL, byte count, SHA-256 or LFS pointer was obtained; do not archive it as the complete Act.

The full original Finance Act, 2010 (Act 14 of 2010) remains a high-priority historical gap. Preserve its 10 May 2010 publication and provision-specific commencement; section 1(2) deems sections 2–56 effective from 1 April 2010, subject to express exceptions.

### Income-tax Rules, 1962

The existing candidate `income-tax-rules-1962-official-department-pdf-version-pending` remains queued with the official Income Tax Department PDF URL:
https://www.incometaxindia.gov.in/documents/d/guest/103120000000007783-pdf

The official search surface confirms the title “INCOME-TAX RULES, 1962”, but the exact amendment cut-off and completeness remain unknown. The source cooldown for `www.incometaxindia.gov.in` remains active until 2026-11-16T14:41:03Z following prior HTTP 403 failures. No direct retry was made during the cooldown, and no alternate official host with the same full Rules text was verified.

### Highest-value remaining gaps

1. Original as-enacted Income-tax Act, 1961 and complete amendment/commencement history; the India Code copy currently identified is a later consolidation with an uncertain cutoff.
2. Full Income-tax Rules, 1962 version/cut-off, all amending notifications and corrigenda; full Income-tax Rules, 2026 and associated forms/schema/validation versions.
3. Complete enacted Finance Acts/Bills/memoranda by year, especially the full original Finance Act 2010.
4. Original-as-enacted CGST, IGST, UTGST and Compensation Acts, plus post-2017 amendment history and full CBIC notification/circular/order series.
5. Official treaty texts, protocols, TIEAs and effective-date records.
6. Substantive signed SC/HC/ITAT/CESTAT/GSTAT judgments and orders; GSTAT’s public E-Journal listing reports decisions only through 31 August 2026.
7. Reconcile the 21 LFS pointer paths not matched to manifest paths and perform a complete payload rehash.

## Live repository inventory at start of check

- Main SHA: `957cf491fda6437cf3fa60b891a9dea55c41f307`
- Queue blob SHA: `60c64882bfed969b6b142f704e9bb46c4d046497`
- Manifest blob SHA: `a6ed7cd4b5a8abfe903cd1367d074006fe11f50d`
- Source registry blob SHA: `2f7b4657241a80d8d7f953ad73fb3cd1397acc78`
- Workflow blob SHA: `0739c35bcdef02cc511fc8e47218dba91e8b0df8`
- Queue: 941 records, 941 unique IDs, 0 duplicate IDs; 576 records have no direct/candidate PDF URL.
- Manifest: 2714 records, 2712 unique IDs, 2 duplicate IDs; 2,713 status=downloaded and 1 status=pending_identity_verification.
- Manifest-declared bytes: 1,819,848,171 bytes. This is a manifest aggregate, not a fresh payload rehash.

### PDF/LFS tree crosswalk

- PDF paths in Git tree: 2,724.
- Pointer-sized PDF files: 2,457; their pointer text totals 322,010 bytes.
- Pointer paths matching manifest paths: 2,436; matched pointer text totals 319,286 bytes.
- Unmatched pointer-sized paths: 21.
- Manifest-declared payload bytes for matched pointers: 1,556,439,188 bytes (declared payload size, not freshly downloaded/rehashed).
- Ordinary Git PDF files: 267, totalling 258,143,183 bytes.
- Previously explicitly media-verified subset: 33 records / 36,369,157 bytes; not reverified in this run.

## Collector and Actions status

The live manifest's last collector summary is dated 15 November 2026 20:22:52 UTC. It records 0 attempted entries, 0 new files, 0 bytes downloaded/archived, 0 collector failures and 823 permission skips. It is a prior collector summary, not evidence of execution in this discovery window.

GitHub Actions run #957: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43771921428  
- Attempt 3 was manually retried through the authorized rerun action.
- Job: 133047775497.
- Result: failed before any visible step; the job-steps response was empty.
- Log retrieval returned HTTP 404 `BlobNotFound`.
- Collector attempts: 0; collector failures: 0; new PDFs: 0; new LFS payload bytes: 0.
- No runner-side source reachability observation can be made from this attempt.

## Source blockers and controls

- `taxinformation.cbic.gov.in`: official search index responded; direct PDF endpoints timed out.
- `gstat.gov.in`: search index surfaced the 15 November listing dates; direct page retrieval timed out.
- `itat.gov.in`: search surfaced current lists; direct page retrieval timed out.
- `www.incometaxindia.gov.in`: search surfaced the Rules PDF; the documented 24-hour source cooldown remains active until 14:41:03 UTC. No retry.
- `egazette.gov.in`: no runner allocated, so the known strict-TLS certificate failure was not retested. TLS verification remains enabled.
- No source permission, CAPTCHA, authentication or TLS control was bypassed.

**Conclusion:** no new official tax-law instrument or judgment body was verified and no PDF media was added. Discovery did produce a new GSTAT index-date discrepancy and a corrected historical-source scope finding. The queue remains open and coverage is incomplete.
