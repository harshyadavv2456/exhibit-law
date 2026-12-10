## Run 34 status checkpoint — 2026-10-27T17:35Z (27 October 2026, ~23:05 IST)

### Access confirmation
- Authenticated GitHub user `harsh070104yadav-oss` (Harsh Yadav) is confirmed as a collaborator with `write` role on `harshyadavv2456/NeuroTrom-legal`.
- Live main at check: commit `5f482bde23ebf27a66ad1f489b0a5123584f9224` (tree includes full documents/, research/, .github/workflows/).

### Live archive snapshot (from LATEST.md Run 33 and supporting files)
- Manifest: 2,685 records; 2,674 PDF records; 2,673 downloaded; 1 pending.
- Declared PDF-path bytes: ~1,799,520,799; downloaded PDF-path bytes: ~1,798,698,931; total declared bytes ~1,804,786,599.
- Manifest blob SHA referenced in Run 33: `1a08c806b513f8448ce0583c5856b03e5984f497`.
- Queue size ~178 candidates (post-Run 33).
- Documents tree contains thousands of official PDFs under documents/official/{acts,case-law,circulars,notifications,corrigenda,income-tax,...} spanning GST 2017, Finance Acts, CBDT circulars/notifications 2024–2026, Supreme Court/ITAT case law, DGTR findings, DTAA texts, ITR schemas, etc.
- Hourly GitHub Actions workflow `.github/workflows/ingest-official-pdfs.yml` is active with cron `21 * * * *` UTC plus workflow_dispatch and push triggers. Discovery scripts (`queue_official_portal_backfill.py`, `queue_gazette_backfill.py`, `queue_supreme_court_tax_orders.py`) run before each ingestion.

### This orchestration
- Direct binary retrieval from egazette.gov.in and incometaxindia.gov.in failed in the research environment (SSL issuer / HTTP 403 cooldowns). No new PDF bytes were obtained or claimed archived.
- No LFS media was added. No commits of binary content.
- Priority remains historical backfill of original Income-tax Act 1961 + amendment history, Finance Acts/Bills/memoranda (especially 1995–2014), full Income-tax Rules 1962/2026 + corrigenda, post-2017 GST/CBIC corpus, treaty texts with effective dates, annual ITR forms/schemas/validation versions, and substantive SC/HC/ITAT/CESTAT/GSTAT judgments.

### Next steps (automatic)
- Existing hourly workflow continues discovery and strict-TLS download/validation (%PDF- signature, first-page identity, SHA-256, LFS pointer) on the runner, which has better connectivity than the research environment.
- Cooldowns on www.incometaxindia.gov.in (until ~2026-10-28T12:23:39Z) and known TLS issues on egazette.gov.in / taxinformation.cbic.gov.in are respected.
- Coverage remains incomplete; continuous hourly collection is the mechanism for closing gaps without manual user retrieval.

See [Run 33 report](1712Z-run33.md), [live queue](../download-queue.json), [manifest](../download-manifest.json).
