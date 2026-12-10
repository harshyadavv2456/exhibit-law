# NeuroTrom — live-first official release check

**Checked:** 25 November 2026, 17:41 IST / 2026-11-25T12:11:52Z  
**Window:** 2026-11-25T11:12:44Z to 2026-11-25T12:11:52Z  
**Priority:** newly published official material first; historical backfill second

## Release discovery and source verification

- **New official tax-law candidates first discovered in this interval: 0.** No new in-scope publication dated after the previous 16:42 IST checkpoint was verified. The current official Income Tax Department latest-news page still displays dated statutory cards for Notification 141/2026 (4-Nov; posted 6-Nov) and Notification 139/2026 (30-Oct; posted 3-Nov); no later dated card was visible.
- Re-confirmed the official Gazette PDF text for **CBIC Notification No. 37/2026-Customs, S.O. 6337(E), dated 20-Nov-2026**, Gazette ID **CG-DL-E-20112026-278098**. The notification is issued under section 25(1) of the Customs Act, 1962 for specified natural cut and polished diamonds under the Diamond Imprest Authorisation scheme; it takes effect on publication. The exact item is already in the queue as `egazette-cg-dl-e-20112026-278098-cbic-notification-37-2026-customs-diamond-imprest`. It is not in the live manifest.
- The official eGazette Recent Uploads index confirms the **20-Nov-2026** CBIC Customs Wing listing for the Chharchhum–Ashigadama motorable bridge under section 7 of the Customs Act, Gazette ID **CG-DL-E-20112026-278085**. It is already queued as `egazette-cg-dl-e-20112026-278085-customs-bridge-section-7-candidate`. The direct PDF request was not retrieved; exact instrument identity, number, operative text and media remain pending. Keep its legal class unclassified.
- **CBIC Circular No. 48/2026-Customs**, dated 20-Nov-2026, is reported by a secondary discovery source with a link to the official CBIC Tax Information Portal endpoint `https://taxinformation.cbic.gov.in/view-pdf/1003360/ENG/Circulars`. The official endpoint timed out in this check; primary text identity and reuse terms remain unverified. Existing queue candidate `cbic-circular-48-2026-customs-dia-scheme` remains pending and was not promoted.
- Official Gazette 278098 text was available through the web reader; e-Filing latest-news page and eGazette Recent Uploads listing were visible. CBIC Tax Information Portal timed out. No runner-side host probe occurred.

## Archive and queue delta

- Queue: **1,038 records / 1,038 unique / 0 duplicates**; live blob SHA `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; last stored update 23-Nov-2026 11:39:52Z.
- Manifest: **2,716 records / 2,714 unique / 2 duplicates**; **2,715 downloaded-status / 1 pending**; live blob SHA `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; last updated 21-Nov-2026 09:35:15Z.
- Manifest-declared downloaded bytes: **1,819,847,426** across downloaded-status records; **1,819,348,738** across unique document IDs. These are stale manifest declarations, not a fresh archive-wide LFS payload audit.
- New queue IDs / manifest records / verified PDF binaries / actual LFS payload bytes added this run: **0 / 0 / 0 / 0**.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 remain downloaded-status in the live manifest and were not requeued. Their LFS pointer texts were re-fetched and match the manifest OIDs and sizes: 421,278 bytes (SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`) and 929,515 bytes (SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`). The underlying LFS payloads were not downloaded or rehashed in this run.

## Actions and historical coverage

- Latest listed scheduled workflow run: [#1016, attempt 4](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45546210699), head SHA `8c088e55002c8f131a58b2bb5a67b9aac6fb28ed`. Job `139168958990` failed before runner assignment (`runner_id=0`, no steps). No collector execution, media attempts or LFS upload occurred. The authorized job-log endpoint did not return usable logs; exact platform cause remains unknown.
- Current repository main SHA at start of this check: `7faec9afbed278ef0c7c4f031f5dd0962a4bcb5d`.
- Historical catalogue families reconciled this run: **0**. Highest-value gaps remain the original Income-tax Act, 1961 and Rules, 1962/S.O. 969(E) amendment chain; annual Finance Acts/Bills/memoranda (especially 2009–2014); the 2025 Act/2026 Rules transition; post-2017 GST/CBIC and state GST instruments; treaty/protocol versions; substantive signed tax judgments; annual forms/schemas/validation rules; and archive-wide LFS integrity/duplicate reconciliation.

No coverage family is marked complete. Live-release monitoring remains first priority while the historical backfill remains active and secondary.
