# NeuroTrom Tax-Law Collector — live-first checkpoint

**Checkpoint:** 2 December 2026, 09:42 IST  
**Repository:** `harshyadavv2456/NeuroTrom-legal`, `main`  
**Pre-report main SHA:** `bbeb3bb234bbb6b28fbe36e7bf1f29e3363242d8`

## Publication discovery

No tax-law item dated 2 December 2026 was confirmed in the sources checked this pass. The official eGazette homepage/recent-upload listing continues to show 1 December 2026 as the latest tax-relevant Extraordinary publication date.

Two high-priority 1-Dec candidates remain missing from the canonical queue (checked by matching Gazette ID/title against the full live queue):

1. **Gazette CG-DL-E-01122026-278355** — CBDT corrigendum, G.S.R. 1022(E), Notification 160/2026, declaring G.S.R. 1016(E) dated 27-Nov-2026 null and void. This is an important invalidation/corrigendum, not a new substantive rule.
2. **Gazette CG-DL-E-01122026-278352** — CBIC Notification 38/2026-Customs, G.S.R. 1021(E), making the Fish harvested by Indian-Flagged Fishing Vessels (Beyond Territorial Waters of India) Rules, 2026. The Gazette listing gives 1-Dec publication; the rules state commencement 1-Jan-2027.

Official listing: https://egazette.gov.in/RecentUploads.aspx?Category=5  
Official Gazette PDF endpoints were not accessible through the web reader in this pass; no PDF binary, signature, first-page identity, final URL, size or SHA-256 was verified here. These are listing-verified candidates only—not archived media.

The two items were already surfaced in the prior automation result, but the prior queue write failed with an HTTP/2 protocol error. This pass confirms they remain absent from the canonical queue. No repository write to the 4.69-MB queue was attempted because the available authenticated file update path requires a full-file replacement; no alternate Git data write path was used to bypass that constraint.

## Media and live state

- Newly verified PDF binaries: **0**
- New manifest records: **0**
- New LFS payload bytes uploaded: **0**
- Download attempts / failures this pass: **0 / 0** (no runner execution was initiated by this checkpoint)
- Live queue: **1,072**
- Live manifest: **2,716 records; 2,714 unique IDs; 2,715 status=downloaded; 1 pending**
- Manifest-declared bytes (including pending): **1,820,669,294** — this is a fresh parsed manifest total, not an independent full LFS payload audit.
- Notification 121/2026: downloaded record present; 421,278 bytes; SHA-256 `068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`.
- DGIT(Systems) Notification 3/2026: downloaded record present; 929,515 bytes; SHA-256 `309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`. Neither was requeued.

Current live blob SHAs:
- Queue: `2e15d4a9d7bcd47c68d4645b4b4012035a258ca8`
- Manifest: `112f004e24afe797c43fa0ffde008b11fba70928`
- Source registry: `7b164880eb5a55d87ef77d8dd49fad4a789867f4`

Latest confirmed Actions evidence remains run #1047 (success conclusion but no ingestion progress): https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/46748383309 . This checkpoint could not independently read a newer run through the available authenticated Actions interface; do not infer a newer run's conclusion or metrics.

## Source/blocker snapshot

- eGazette official listing: reachable in current web check; latest relevant date 1-Dec. Direct official PDFs did not open in the web reader. Runner-side TLS/binary status was not freshly tested.
- CBIC Tax Information Portal: official page reachable in current web search; latest dated notification shown there remains 28-Oct-2026.
- Income Tax Department portal: last runner evidence (#1047) reports the crawler skipped under manual cooldown until 09:48:36 IST; no fresh runner-side probe here.
- Supreme Court official orders: prior #1047 found listing metadata but no direct PDF URLs for 15 tax/revenue leads.
- DGTR media: reproduction permission remains required for candidates previously identified; no permission evidence or binary was obtained here.

## Historical workstream

Catalogue families reconciled: **0**. Highest-value gaps remain the original/as-enacted Income-tax Acts 1961/2025 and amendment/commencement chains; Income-tax Rules 1962/2026; annual Finance Acts/Bills/memoranda; post-2017 GST/CBIC instruments; treaties/protocols; annual forms/schemas; substantive signed tax judgments/orders; and complete LFS payload/hash reconciliation.

A queue item currently carries `publication_date=2026-12-03` for a DGTR PDF whose filename/path suggests a 3-Dec proceeding deadline. Since this is future-dated relative to the checkpoint, treat that field as an unverified deadline/publication-date classification and review it before reporting the document as newly published.

The hourly automation remains enabled. No claim of complete coverage or new ingestion is made.
