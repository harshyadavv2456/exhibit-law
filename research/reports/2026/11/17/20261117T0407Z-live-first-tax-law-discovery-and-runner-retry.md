# Live-first tax-law discovery and runner retry — 17 November 2026, 04:07 UTC

## Live state

- Main SHA: `d5ea6b801a71d34a721feec6074bd40c7093ef2b`; tree SHA: `79713cf914c43091b28d63410042b7a56a2c3c98` (4408 entries, not truncated).
- Queue blob: `0b256ec8bb29eb7562f74eed3efc26abb6cd9eac`; **941 entries / 941 unique**; last updated 2026-11-16T18:30:54Z.
- Manifest blob: `f887388d78c92e88edf6e2515435dd77c30c5dec`; **2714 records / 2712 unique / 2713 downloaded / 1 pending**; **1,819,848,171 declared bytes**; last updated 2026-11-16T18:31:26Z.
- Tree: **2,724 PDF paths**; **2,457 LFS pointer texts** (322,010 pointer-text bytes); **267 ordinary Git PDFs** (258,143,183 bytes). Last crosswalk: 2,436 matched / 21 unmatched; 1,556,439,188 matched pointer-declared bytes, not freshly rehashed.

## New official release discovery (00:10–04:07 UTC)

**0 new binding tax instruments, 0 new substantive tax judgment bodies, 0 new queue IDs.**

- Official eGazette search results still show 16-Nov IDs 277958 (“Appointment of Common Adjudication Authority”), 277959 (“Central Excise Notifications”) and the previously surfaced 277953 Income-tax Act 2025 section 536(1) lead. They remain listing-only: no direct official binary, first-page identity, operative text or effective date verified. A generic Ministry of Finance row 277955 (“Publication of Notification”) was also visible; identity is unknown and it was not classified/queued from title alone. No 17-Nov Gazette instrument was verified. https://egazette.gov.in/
- Official Income Tax Latest News remains at Notification 141/2026 (dated 04-Nov, listed 06-Nov), Notification 139/2026 (30-Oct, listed 03-Nov) and a 27-Oct draft proposal. No real Notification 143/2026 was found; that number appears only as synthetic test data in the latest regression test. https://www.incometax.gov.in/iec/foportal/latest-news
- CBIC Tax Information Portal last updated 13-Nov; latest visible dated notification entries remain 28-Oct. https://taxinformation.cbic.gov.in/
- GSTAT E-Journal announcement still reports judgments through 31-Aug-2026; no newer individual judgment body surfaced. https://www.gstat.gov.in/announcements
- Delhi HC's 17-Nov pronouncement list includes GST W.P.(C) 7639/2025 (ISP Technologies) and 8990/2025 (Logix Realtors), scheduled for 14:30 IST. At 09:37 IST this is a listing, not a judgment body. https://delhihighcourt.nic.in/web/announcements
- ITAT's official What's New page shows cause/pronouncement lists, not signed individual decisions. CESTAT final-order search remains CAPTCHA-gated; no bypass was attempted.

## Ingestion and protected records

- **New verified PDFs: 0. Actual LFS payload bytes added: 0. Collector attempts/failures: 0/0.**
- Manifest's last run summary (16-Nov 18:31:26 UTC) records 0 attempts, 0 new files, 0 bytes downloaded/archived and 0 collector failures; 823 permission skips, 8 source-cooldown skips, 8 manual-cooldown skips and 2 item-retry-cooldown skips. Permission skips are not failed download attempts.
- Notification 121/2026 remains downloaded: 421,278 bytes, SHA-256/OID `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; stored verification includes `%PDF-` and first-page identity. DGIT(Systems) Notification 3/2026 remains downloaded: 929,515 bytes, SHA-256/OID `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; stored verification includes `%PDF-` and first-page identity. Both pointer OIDs/sizes match the live manifest; stored media verification is dated 01-Nov-2026 23:17:11 UTC. No fresh payload rehash; neither was requeued.

## Actions and source blockers

- [Push run #962](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/43986355790), ID `43986355790`, head `a2a34ae806c1eff9d3677d4d6030c1454fe35b8c`, attempt 4: failed before runner allocation. Job `133810320530` had zero steps; logs returned 404 `BlobNotFound`. Retry was requested but the collector did not execute.
- The current main commit `d5ea6b801a71d34a721feec6074bd40c7093ef2b` is later and adds RSS parser/terms-hold regression tests only; it does not modify queue or manifest. The `143/2026` example is test data, not a verified publication.
- No runner-side host probe was possible. eGazette direct open timed out in web research; prior runner DNS failure and earlier `SSL: CERTIFICATE_VERIFY_FAILED` remain unresolved. No TLS bypass.
- `www.incometaxindia.gov.in` remains on cooldown until **17-Nov-2026 17:56:55 UTC** after 11 HTTP 403 responses. CESTAT search remains CAPTCHA-gated.
- Workflow YAML still declares hourly cron `21 * * * *` and discovery-first ordering. No schedule change was made; enabled state was not independently exposed by the read endpoint.

## Historical gaps

No historical candidate or media was added. The highest-value gaps remain the original/as-enacted Income-tax Act 1961 and amendment chain; Income-tax Act 2025 commencement/amendments; year-wise Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Rules 1962/2026 and annual forms/schemas/validation rules; GST Acts/Rules/CBIC instruments; treaty protocols; substantive signed SC/HC/ITAT/CESTAT/GSTAT decisions; 21 unmatched LFS pointers; and archive-wide LFS payload rehash. Coverage remains incomplete.
