# Hourly live-first tax-law check — 27 November 2026, 20:39 IST

## Current-release discovery

- Official eGazette's recent extraordinary-gazette listing shows Gazette ID **CG-DL-E-27112026-278190**, Ministry of Finance, published **27-Nov-2026**, titled **Tariff Value Notification**. Official PDF URL: https://egazette.gov.in/WriteReadData/2026/278190.pdf
- The instrument's exact number and contents are corroborated by a non-government Gazette index as **Notification No. 97/2026-Customs (N.T.), S.O. 6393(E), dated 26-Nov-2026**, amending Notification 36/2001-Customs (N.T.) tariff-value tables; stated commencement is **27-Nov-2026**. This corroboration is not the official PDF. The official eGazette listing establishes the publication candidate, but direct official PDF retrieval failed in this check; therefore the full instrument identity, first-page match, binary signature, final URL, byte count, SHA-256 and LFS payload remain pending. Do not mark archived or change legal classification from the index alone.
- The same official eGazette recent listing contains Ministry of Finance Gazette ID **CG-DL-E-27112026-278212**, dated 27-Nov, title beginning **“Notification u/s 45(3)(a)(i) r.w.s. 45(4)(b) ...”**. This is a new official metadata candidate; exact notification number, subject, legal text and PDF identity were not resolved. Keep it unclassified pending official PDF verification.
- Other latest Gazette IDs 278191–278198 in the search results are primarily railway/state/administrative items; none was confirmed in scope from available official listing text.
- Official CBIC Tax Information Portal search currently surfaces **10/2026-Central Tax (Rate), dated 28-Oct-2026** as its latest update. Its page is not a live 27-Nov source and did not provide a newly dated item in this check.

## Ingestion and live state

- Newly verified official publication candidates: **2** (278190, 278212); newly verified official PDF binaries: **0**; actual LFS payload bytes added: **0**; confirmed queue additions: **0**; manifest records added: **0**.
- Live main file reads returned these blob SHAs: queue b9a1c4519618373d9d3a99e660603f16ebf1cdde; manifest 5a430f0357cffd7fc773a3e4df1f08ffd103b866; source registry 7b164880eb5a55d87ef77d8dd49fad4a789867f4; coverage 66bad85edda86ab76b16d2b3383c5a4f14c7d864; backfill plan a0e99a535ae50f6edb8c98cc9878be9e22b1d1a8; latest b224f65d07f8ab92898ae4280ec2b250f696efbb; workflow 0739c35bcdef02cc511fc8e47218dba91e8b0df8.
- Queue and manifest contents returned empty from the connector despite non-empty blob SHAs; cannot safely parse current entries or determine whether 278190/278212 already exist. Therefore no queue/manifest write was attempted. Prior snapshot claims in LATEST remain stale and are not represented as current live totals.
- Prior manifest snapshot: 2,716 records, 2,714 unique, 2 duplicates, 2,715 downloaded-status, 1 pending; declared byte sum 1,819,847,426. These are historical manifest claims only, not a fresh count or LFS payload verification. Queue prior snapshot: 1,038 unique IDs. Notification 121/2026 and Notification 3 of 2026 were not requeued.
- Official eGazette listing responded via web search; direct PDF fetch for 278190/278212 was inaccessible. Official CBIC portal responded but showed only 28-Oct as latest. No GitHub Actions runner-side TLS/network probe was available.

## Actions

- Normal authenticated GitHub API rerun of failed jobs for prior run [#1023](https://github.com/harshyadavv2456/NeuroTrom-legal/actions/runs/45931119045) was accepted. Job **140585470864** is **queued** at the last status read. No collector completion, PDF ingestion or LFS transfer is yet evidenced.
- Main commit SHA was not exposed by the available repository read functions in this check; do not reuse an older SHA as current.

## Historical backfill

No subject/year catalogue family was reconciled and no historical PDF was verified or ingested. Priority gaps remain: original Income-tax Act, 1961 and Income-tax Rules, 1962/S.O. 969(E) with amendment chain; year-wise Finance Acts/Bills/memoranda (especially 2009–2014); Income-tax Act, 2025/Rules, 2026 transition; post-2017 GST Acts and CBIC/state amendments; treaty versions/protocols; substantive signed tax judgments; annual forms/schemas/validation rules; and duplicate/unmatched manifest/LFS integrity.

Coverage remains incomplete.