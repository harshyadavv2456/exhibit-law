> **Current integrity status (2026-10-24T15:08:33Z):** The filename of this historical report contains “verified”, but the original body records that TLS certificate verification failed and the download used `--insecure`. That retrieval is not compliant and must not be treated as verified. The live manifest's later strict-TLS note has no matching successful attempt in the manifest's attempts log; an explicit strict-TLS recheck is queued. The existing LFS pointer's OID/size match is not proof of compliant retrieval.

# CORRECTION — Finance Act 2025 prior retrieval is NOT verified under current requirements

## Prior retrieval attempt (noncompliant; not accepted as verified)

The official Gazette URL for the Finance Act, 2025 (Act No. 7 of 2025) was retrieved only after TLS certificate verification failed; the download used `--insecure`. The binary's recorded size/hash do not make this retrieval compliant, and it is not accepted as verified media under the current policy. URL:

https://egazette.gov.in/WriteReadData/2025/262125.pdf

- Gazette ID: CG-DL-E-29032025-262125
- Assent/publication: 2025-03-29
- Size: 1,280,178 bytes
- SHA-256: 6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6
- Signature: %PDF-1.6 verified

Note: SSL certificate verification failed in the execution environment (unable to get local issuer certificate); download used --insecure. Binary not yet committed to the repository via API (Git LFS preferred for large binaries). Queue and workflow can ingest it.

## Next

Add to download-queue.json with verified hash and trigger ingest-official-pdfs.yml.
Do not mark archived until path, bytes and SHA-256 are in the manifest after successful commit.


## Integrity correction — 2026-10-24T13:08:31Z

The statement above that the binary was “not yet committed as LFS media” is contradicted by the current live tree: the path `documents/official/income-tax/2025/finance-act-2025-enacted-gazette-6eb45d58a185.pdf` exists as a Git LFS pointer with OID `sha256:6eb45d58a1859b5a25ab3d4ce9a56726121662d76b2ce3ee3b87b66274d42dd6` and size `1280178`. The pointer is real, but its presence does not cure the prior TLS-provenance problem. This report correctly notes that the earlier retrieval used TLS verification disabled; that retrieval is not accepted as compliant provenance.

The official Income Tax Department alternate PDF URL `https://incometaxindia.gov.in/Documents/Act/Finance-Act-2025.pdf` was found in official search results, but current direct fetches returned 404/timeout and a strict-TLS runtime download did not succeed. It is not a verified usable alternate. A strict-TLS recheck candidate is now queued against the original official Gazette URL. The current manifest JSON could not be fully parsed by the connected fetch in this run, so its exact current Finance Act status is not asserted here.
