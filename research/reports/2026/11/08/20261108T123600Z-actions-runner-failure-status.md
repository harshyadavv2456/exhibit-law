# Actions runner failure status — 8 November 2026, 12:36 UTC

Triggered workflow runs #877 (42481008189) and #878 (42481041004) both completed with failure conclusion within seconds of creation. No job steps executed; consistent with prior pattern of runner ID 0 / BlobNotFound log retrieval failures.

This is an infrastructure/runner allocation issue on the GitHub Actions side for this repository, not a source document absence or collector script failure.

Queue remains at last reported ~885 unique records; manifest 2,708 records / ~1.816 GB declared. No new verified PDF media ingested in this pass.

Hourly schedule (`21 * * * *` UTC) remains declared in workflow YAML. Separate automation stays enabled.

Next retry will be attempted on subsequent schedule or manual dispatch once runner allocation stabilizes.

Do not mark any new documents archived without verified %PDF- signature, byte count, SHA-256, and LFS pointer.
