# Provenance correction — 2025 Gazette PDFs — 11 November 2026, 01:31 UTC

## Why this correction is required

The 8-Nov-2026 report `research/reports/2026/11/08/0836Z-verified-finance-act-2025-and-ita-2025-gazette-pdfs.md` explicitly says its direct eGazette downloads used insecure SSL/TLS verification disabled because of a local issuer-certificate problem. That is not an acceptable acquisition path under the collector's current rules. A valid-looking PDF, matching LFS pointer, byte count and SHA do not repair an unverified HTTPS source transport.

Accordingly, the three records below remain present in the live manifest and LFS, but **must not be treated as archive-grade** until they are re-fetched over strict TLS from the official source or an exact alternate official government-domain binary is verified. No TLS bypass was used in this correction.

## Affected records

| Instrument | Manifest status | Bytes | SHA-256 | LFS pointer |
|---|---:|---:|---|---|
| Finance Act, 2025 (Act 7 of 2025) | downloaded; media verification recorded | 1,280,178 | `6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` | OID and size match |
| Notification 16/2025-Central Tax (commencement) | downloaded; structured media verification absent | 598,480 | `aa224eb0a469861cbf4817b7d70007d1f05439cfd46944864e0e84752265b8a9` | OID and size match |
| Income-tax Act, 2025 (Act 30 of 2025), original Gazette | downloaded; structured media verification absent | 6,428,678 | `7acfb16fd7f3db8b4f85fc532b6d6924478ef86fa2e5b7683d282f8825f8017c` | OID and size match |

- Finance Act 2025 has a structured `media_verification.status=verified` record, including `%PDF-`, first-page identity, byte count, SHA and matching LFS pointer. That verifies the stored media identity, **not** the TLS provenance of the original source acquisition.
- The commencement notification and Income-tax Act 2025 records do not have structured `media_verification` objects in the live manifest. The 8-Nov report's signature/size/hash observations were made during the insecure-TLS retrieval and are not accepted as strict-TLS archive verification.
- All three live LFS pointer texts were re-read in this check and their OIDs/sizes match the manifest. The actual LFS payloads were not re-downloaded or rehashed in this correction.

## Alternate official source search

- The Income Tax Department's available consolidated Income-tax Act 2025 text is explicitly amended by Finance Act 2026; it is not a substitute for the original as-enacted 2025 version.
- The Income Tax Department's Finance Act 2025 section-1 page is only a section-level text page, not a full Act binary.
- No exact alternate official full-text binary for these three instruments was verified on India Code, the Legislative Department or another government domain.
- The eGazette host remains subject to the previously observed `SSL: CERTIFICATE_VERIFY_FAILED` issue. No retry was made during this pass because the source cooldown remains active; no certificate checks were disabled.

## Repository correction status

- A manifest update was attempted through the normal authenticated GitHub Contents API to add `archive_grade=false` and `source_provenance_status=pending_strict_tls_revalidation` to these records. The request failed with an HTTP/2 transport error: `h2 protocol error: error reading a body from connection`. A fresh read confirmed that `research/download-manifest.json` remained unchanged.
- No alternate write route was used to work around that error. This report and `research/manifest-provenance-corrections/2026-11-11T0131Z.json` are explicit correction overlays; the live manifest itself still says `downloaded`, so downstream readers must consult the overlay before treating these records as archive-grade.
- The three existing media paths were preserved and none was requeued or overwritten. A re-fetch should wait for cooldown expiry or use a verified alternate official source.

## Required follow-through

1. Keep the three records in pending source-provenance state.
2. Re-fetch exact instruments over strict TLS only, or verify an exact official alternate binary.
3. Parse and identity-match the first page, verify the final URL, byte count and SHA-256, then compare the real LFS payload to the pointer.
4. Only then update the manifest's archive-grade status. Until then, do not report these records as fully archived.

This is a provenance correction, not a new legal instrument, new queue item or new PDF ingestion.
