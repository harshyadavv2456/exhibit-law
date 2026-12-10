# Live-first primary-source verification — 27 November 2026, 12:42 IST

## Delta since 11:38 IST

New publications first issued since the previous check: **0**. The items below were dated 25 November and already surfaced as Gazette candidates; this pass advances their evidence from metadata/title to official PDF text.

### Primary-source text now verified

1. **Notification No. 08/2026–Central Tax**, G.S.R. 1006(E), Gazette ID 278173, dated 25-Nov-2026; effective **1-Dec-2026**. Amends CGST Rules, 2017, rule 20: where prescribed returns and dues are complete, cancellation is electronic from the requested date and communicated in Form GST REG-38; otherwise the application is referred to the proper officer. Official PDF: https://egazette.gov.in/WriteReadData/2026/278173.pdf
2. **G.S.R. 1005(E)**, Gazette ID 278172, dated 25-Nov-2026. Corrigendum to the English version of the CGST (Amendment) Rules, 2026, G.S.R. 919(E), 26-Oct-2026. Corrects rule 10A punctuation and inserts additional grounds concerning no business at declared premises and invoice/bill without supply. Official PDF: https://egazette.gov.in/WriteReadData/2026/278172.pdf

**Previously verified, not counted as a new discovery this pass:** Notification 153/2026 / S.O. 6385(E), Gazette ID 278168, dated 25-Nov-2026, Income-tax (Removal of Difficulties) Order under IT Act 2025 s.535. AY 2026-27 transfer-pricing tolerance is 1% for wholesale trading and 3% in other cases; effective on Gazette publication. Official PDF: https://egazette.gov.in/WriteReadData/2026/278168.pdf

Official eGazette search/PDF text extraction returned the document identities and text. This is **not** a verified raw binary download: no PDF signature check, independent first-page parsing, final redirect capture, byte count/hash, or LFS payload check was performed.

## Media and live repository state

- New verified PDF binaries: **0**
- Actual LFS payload bytes added: **0**
- Queue IDs added / manifest records added: **0 / 0**
- Queue and manifest full content were empty through the authenticated GitHub file reader; no unsafe replacement was attempted.
- Current fetched blob SHAs: queue `b9a1c4519618373d9d3a99e660603f16ebf1cdde`; manifest `5a430f0357cffd7fc773a3e4df1f08ffd103b866`; source registry `7b164880eb5a55d87ef77d8dd49fad4a789867f4`.
- Last parsed snapshot: queue **1,038 IDs**; manifest **2,716 records / 2,714 unique / 2 duplicates / 2,715 downloaded-status / 1 pending**; declared downloaded bytes **1,819,847,426**. These are prior parsed/manifest claims, not current fresh counts or LFS-verified totals.
- Notification 121/2026 and DGIT(Systems) Notification 3/2026 were not requeued.

## Sources and blockers

- Official eGazette PDF text: 278172, 278173 and 278168 responded in the web source reader.
- CBIC Tax Information Portal latest visible listing still shows 10/2026-Central Tax (Rate), dated 28-Oct; opening the portal timed out.
- Income Tax Department official notifications page responded but its notification records were not exposed by the web reader.
- Customs Notification 97/2026-Customs (N.T.) (26-Nov) and Circulars 49/2026 and 50/2026 (25-Nov) remain secondary-source leads. Their exact official PDF endpoints/binaries were not verified. Keep them pending; do not classify or archive based only on third-party text.
- No GitHub Actions runner-side source probe occurred.

## Actions

Latest known run: [#1023](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45931119045), job 140343505087. Job failed before steps; authorized logs returned 404 BlobNotFound. An authenticated rerun of failed jobs was accepted; immediate job listing returned empty, so outcome is pending. No collector or LFS execution is evidenced.

## Historical backfill

Catalogue families reconciled: **0**. Highest-value gaps remain the original Income-tax Act 1961 and Rules 1962/S.O.969(E) amendment chain; Finance Acts/Bills/memoranda by year (especially 2009–2014); IT Act 2025/Rules 2026 transition; post-2017 GST/CBIC and state GST; treaties/protocols; substantive signed tax judgments; annual forms/schemas/validation rules; and duplicate/unmatched manifest and LFS pointers.

Coverage remains incomplete. Current publication monitoring continues first; historical backfill remains secondary.


## Post-write verification — 12:44 IST

- Report and `research/LATEST.md` updates were committed successfully; latest observed main commit: `4e186f821ffa16555786bea35598403ceb489da8`.
- Protected LFS pointer files were re-fetched. Notification 121/2026 pointer: OID `sha256:068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`, size 421,278 bytes. Notification 3/2026 pointer: OID `sha256:309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`, size 929,515 bytes. Pointer text matches prior OID/size claims; LFS objects themselves were not fetched, so media integrity was not independently rehashed. Neither item was requeued.
- The authenticated rerun produced another completed failure before any steps: new job ID `140365920953`, `steps=null`. No collector execution or LFS transfer. Run #1023 remains a runner/platform failure; authorized logs are unavailable (404 BlobNotFound).
