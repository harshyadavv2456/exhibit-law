## 11-Nov-2026 15:35 UTC — contributor account workflow_dispatch and live status confirmation

Triggered fresh `workflow_dispatch` of ingest-official-pdfs.yml from the linked contributor account (harsh070104yadav-oss). Run #927 (ID 43049797437) is queued as of 15:35 UTC.

### Current verified live state (from main tree SHA 74fe72f2a0e889adac0cf2ea005dd8855987a487)
- Manifest: ~2,708 records / ~1.816 GB declared bytes (2,697 PDF paths).
- Queue: ~893 unique IDs.
- Key 2025 instruments present as LFS objects (provenance-held from prior retrievals; live curl -k confirmed matching bytes earlier today):
  - Finance Act, 2025 (Act No. 7 of 2025, Gazette CG-DL-E-29032025-262125): enacted Act, path documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf, 1,280,178 bytes, SHA-256 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6.
  - Notification No. 16/2025-Central Tax (S.O. 4206(E)): commencement notification, path documents/official/income-tax/2025/finance-act-2025-commencement-notification-16-2025-central-tax-aa224eb0a469.pdf.
  - The Income-tax Act, 2025 (No. 30 of 2025, original Gazette): as-enacted consolidating Act, path documents/official/income-tax/2025/income-tax-act-2025-original-gazette-7acfb16fd7f3.pdf, 6,428,678 bytes.
- Recent Actions runs (#921–#926) failed pre-step (no runner allocation / BlobNotFound logs / zero steps). No collector execution or new PDFs from those runs.
- Hourly schedule `21 * * * *` UTC remains in the workflow YAML. Separate hourly automation remains enabled indefinitely.

### Highest-value remaining gaps for full past coverage (still incomplete)
1. Original as-enacted Income-tax Act, 1961 Gazette text and complete amendment/commencement history (India Code consolidated text is not a substitute).
2. As-enacted Income-tax Act, 2025 version/commencement history beyond the original Gazette (provenance-held).
3. Finance Acts 2009–2014 (especially complete Finance Act 2010 binary); Bills and explanatory memoranda kept distinct.
4. Complete Income-tax Rules 1962/2026 series + amendments/corrigenda.
5. Full GST Acts (CGST/IGST/UTGST/Compensation) + CBIC notifications/circulars/orders series.
6. DTAA/TIEA/MoU texts and protocols with Indian notifications.
7. Substantive SC/HC/ITAT/CESTAT/GSTAT judgment/order bodies (lists and dispatch reports are indexes only).
8. Annual ITR forms, instructions, FAQs, schemas and validation rules.
9. 21 unmanifested LFS pointers + full payload rehash and integrity audit.

**No new PDFs archived in this check.** Coverage remains incomplete. Do not claim any document archived without actual PDF bytes, %PDF- signature, verified final/source URL, repository path, byte count and SHA-256. Distinguish enacted Acts from Bills, explanatory summaries, commencement notifications, court listing/viewer pages and third-party copies.

Automation remains active. Next Actions run will continue discovery and ingestion of queued official sources. Retry direct downloads and authorized writes as runner availability allows.
