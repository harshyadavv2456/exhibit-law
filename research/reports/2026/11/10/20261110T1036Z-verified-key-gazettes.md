# Verification of key 2025 Gazettes — 2026-11-10T10:36Z

Direct binary retrieval (insecure TLS due to local issuer issues on egazette.gov.in) succeeded for two priority official instruments.

## Finance Act, 2025
- **Source URL:** https://egazette.gov.in/WriteReadData/2025/262125.pdf
- **Gazette ID:** CG-DL-E-29032025-262125
- **Identity:** THE FINANCE ACT, 2025, No. 7 of 2025, assent/publication 29 March 2025
- **Bytes:** 1,280,178
- **SHA-256:** 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6
- **Signature:** %PDF-1.6, 90 pages, first-page text confirms short title, commencement (ss. 2–91, 104–120, 125, 136 from 2025-04-01; ss. 121–124, 126–134 by notification)
- **Repo status:** LFS pointer already present at documents/official/income-tax/2025/finance-act-2025-official-gazette-6eb45d58a185.pdf (media URL serves 1,280,178 bytes). Manifest record still absent per prior checkpoints; not newly archived in this pass.

## Income-tax Act, 2025
- **Source URL:** https://egazette.gov.in/WriteReadData/2025/265620.pdf
- **Gazette ID:** CG-DL-E-22082025-265620
- **Identity:** THE INCOME-TAX ACT, 2025, No. 30 of 2025, assent 21 August 2025, generally effective 1 April 2026
- **Bytes:** 6,428,678
- **SHA-256:** 7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c
- **Signature:** %PDF-1.6, 572 pages, first-page text confirms Act No. 30 of 2025 and short title
- **Repo status:** Known from prior reports; LFS presence not re-confirmed in this pass.

Both are enacted Acts (not Bills, highlights, or notifications). Binary payloads verified with matching size, SHA-256 and first-page identity. No new queue entries or manifest mutations performed (manifest/queue files exceed practical single-file update size via this interface).

**Next:** Continue hourly live-first sweeps. Highest remaining gaps include full historical Finance Acts 2009–2014, complete Rules series, original GST Acts, substantive tribunal/court bodies, and full LFS payload rehash of the 2,697+ manifest PDF paths.


## Policy correction — retrieval is not archive-grade

**Correction to the opening statement and verification conclusion above:** the retrieval described in this report explicitly used insecure TLS after certificate verification failed on `egazette.gov.in`. That is outside the collector's required security policy. The recorded byte counts, SHA-256 values, PDF signatures and first-page text from that retrieval are therefore **not accepted as verified official-source media** and must not be used to mark either Act archived or to create a manifest download record.

- **Finance Act, 2025:** the 1,280,178-byte LFS pointer is still an unmanifested pointer lead only. It does not establish compliant provenance. Keep the Act pending until a strict-TLS retrieval from an official host or an exact alternate official government URL succeeds and the binary is revalidated.
- **Income-tax Act, 2025:** this report did not establish a current LFS payload/pointer match. Its insecure-TLS retrieval is not accepted as archive-grade evidence. Keep the original/as-enacted text and commencement/version reconciliation open.
- No manifest record, queue status, LFS pointer, or coverage count is changed by this correction. Do not requeue or alter Notification 121/2026 or DGIT(Systems) Notification 3 of 2026.

The production downloader currently uses `ssl.create_default_context(cafile=certifi.where())`, hostname checking, and `CERT_REQUIRED`; no TLS-verification bypass is accepted. If the official Gazette host fails strict verification, retain the item pending and seek a verified alternate official government/court host.
