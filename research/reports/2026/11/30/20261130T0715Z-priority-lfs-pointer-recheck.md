# Priority LFS pointer recheck — 30 November 2026, 12:45 IST

Re-fetched both specifically protected priority paths from live `main`:

- Income-tax Notification 121/2026 pointer blob `cd61e18ad863141661ab7238091f61e42a061fd5`; LFS OID `sha256:068796bd328586a848cda17e03fb07401a44c1f2066fc4d2c512e3afc5cbd85f`; pointer-declared payload size **421,278 bytes**.
- DGIT(Systems) Notification 3/2026 pointer blob `3bc7db17bcd420a878545d2899ceeaee2df54d09`; LFS OID `sha256:309139f3b8b1545117e1ac74575154b79cac22bd55b3201d54ada11e111e1b15`; pointer-declared payload size **929,515 bytes**.

Both are valid-looking Git LFS pointer text and remain unchanged; neither was requeued. This check verifies pointer metadata only—not retrieval, actual payload bytes, binary signature, first-page identity, or a fresh payload SHA-256 comparison. No LFS upload occurred.
