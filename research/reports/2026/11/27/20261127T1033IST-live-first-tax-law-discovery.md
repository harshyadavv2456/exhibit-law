# Live-first tax-law discovery and ingestion audit — 27 November 2026, 10:33 IST

Priority: current official tax-law publications first; historical backfill remains secondary. This is a source-discovery report, not an archive-success report.

## New publication candidates discovered since the 09:40 IST checkpoint

### 1. CBIC Notification No. 97/2026-Customs (N.T.)
- Issue date: 26-Nov-2026; effective date: 27-Nov-2026.
- F. No. 467/01/2026-Cus.V.
- Subject: tariff-value revision under section 14(2) of the Customs Act, 1962, amending Notification 36/2001-Customs (N.T.).
- Silver tariff value: USD 1,293/kg from 27-Nov, replacing USD 1,496/kg; gold remains USD 1,149 per 10g and the listed oils, brass scrap and areca nut values are unchanged.
- Official CBIC Tax Information Portal source URL resolved from a source link: https://taxinformation.cbic.gov.in/view-pdf/1010840/ENG/Notifications
- Official-host retrieval timed out in the web reader. Secondary source text corroborates the identifier and date, but the binary was not obtained or validated. Candidate only; no archive claim.

### 2. CBIC Circular No. 49/2026-Customs
- Date: 25-Nov-2026; F. No. 450/25/2009-Cus IV (Pt.III).
- Subject: operationalisation of Legal Metrology (Packaged Commodities) Rules, 2011 labelling facility for AEO Tier-2/Tier-3 and other importers.
- Official CBIC source URL resolved from the source link: https://taxinformation.cbic.gov.in/view-pdf/1003361/ENG/Circulars
- Official-host retrieval timed out. Text surfaced from secondary indexing; binary remains pending.

### 3. CBIC Circular No. 50/2026-Customs — DGEP/Special Notified Zone
- Date: 25-Nov-2026; F. No. DGEP/GnJ/9/2026-O/o Pr DG-DGEP-Delhi.
- Subject: amendments to Circulars 17/2015 and 44/2026 following FTP paragraph 4.49 changes; references to “mining company” are replaced with “Eligible Foreign Entity” for rough-diamond SNZ operations.
- Official CBIC source URL resolved: https://taxinformation.cbic.gov.in/view-pdf/1003362/ENG/Circulars
- Official-host retrieval timed out. This is a distinct circular candidate; retain full file number in its identity key.

### 4. Possible second CBIC Circular No. 50/2026-Customs — Customs IV/spices
- Secondary sources report F. No. 455/26/2026-Cus.IV, dated 25-Nov-2026, amending paragraphs in Circulars 22/2020 and 34/2020 for Advance Authorisation of spices with 50%+ value addition under CTH 0904, 0907, 0908 and 0910.
- A different F. No. and subject from the DGEP Circular 50 candidate above are reported. This apparent duplicate numbering requires primary-source resolution; do not merge or legally classify solely from the number.
- Official CBIC binary URL not resolved in this pass. Keep as secondary-source lead pending primary confirmation.

## Previously known candidates
Gazette IDs 278168 (CBDT Notification 153/2026), 278172 (CGST corrigendum) and 278173 (Notification 08/2026-Central Tax) were already documented in prior checkpoints; they are not counted as new discoveries in this interval.

## Repository and workflow state
- Live main ref at start: fdf9ec904aa057a09c9d9a2f73772d2080c2937d (commit dated 27-Nov 04:12:25Z).
- Live queue blob SHA: b9a1c4519618373d9d3a99e660603f16ebf1cdde; file size 3,988,111 bytes. Authenticated file-content fetch returned empty because of size; queue membership/count could not be freshly parsed.
- Live manifest blob SHA: 5a430f0357cffd7fc773a3e4df1f08ffd103b866; file size 5,310,878 bytes. Authenticated file-content fetch returned empty because of size; current record counts and byte sums could not be freshly recomputed.
- Last parsed snapshot: 1,038 queue IDs; 2,716 manifest records (2,714 unique, 2 duplicate; 2,715 downloaded-status and 1 pending); manifest-declared downloaded bytes 1,819,847,426. These are prior manifest claims, not fresh verification.
- No queue IDs or manifest records were added. New candidates are documented here but not persisted into the queue because the full queue JSON could not be safely read and round-tripped. Do not claim queue ingestion.
- Latest scheduled Actions run #1023, ID 45931119045: rerun request accepted; latest attempt 4 failed before runner allocation. Job ID 140323037391 has no steps; step list is empty. No collector execution or LFS transfer occurred.
- Actions URL: https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45931119045
- Workflow YAML continues to declare hourly cron at minute 21 UTC, strict TLS and discovery before ingestion.

## Counts this run
- Newly discovered official-source candidates: 3 clear identifiers plus 1 duplicate-number/secondary-source candidate.
- New verified PDF binaries: 0.
- Actual LFS payload bytes added: 0.
- Collector attempts / document download failures: 0 / 0 (job did not start).
- Historical catalogue families reconciled: 0.

## Sources and blockers
- CBIC Tax Information Portal: official URLs for Notification 97/2026, Circular 49/2026 and DGEP Circular 50/2026 were resolved, but host retrieval timed out.
- eGazette: no new tax-law Gazette item beyond prior 25-Nov candidates was confirmed in this interval.
- Income Tax Department: latest visible dated statutory updates remain 141/2026 (posted 6-Nov) and 139/2026 (posted 3-Nov); no newer dated instrument found.
- ITAT: official 27-Nov items are cause/pronouncement schedules, not signed substantive judgments.
- No runner-side connectivity result is available because GitHub Actions did not allocate a runner. Web-reader success/failure is not runner connectivity evidence.

## Historical gaps
No subject/year family was reconciled. Highest-value gaps remain the original Income-tax Act 1961 and Rules 1962 (S.O. 969(E), 26-Mar-1962) and amendment chain; year-wise Finance Acts/Bills/memoranda; Income-tax Act 2025/Rules 2026 transition; post-2017 GST Acts and amendments; treaty versions/protocols; annual forms/schemas/validation rules; and substantive searchable SC/HC/ITAT/CESTAT/GSTAT decisions, subject to source-specific reproduction permissions.

Coverage remains incomplete. Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued.
