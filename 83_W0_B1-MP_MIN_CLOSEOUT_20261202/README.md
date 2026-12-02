# W0 B1-MP Minimal Closeout — 2026-12-02

Five product COMMITs (B3, B4 v3, B5 v4, B6 119, B7 21), signed owner receipts,
full-chain readback (`30_VERIFY/E2E_FULL.json`, B8 PASS) and closeout/handoff.

Status: `W0_PARTIAL` (3059 PASS / 1388 HOLD / 0 FAIL); W1 `NOT_ADMITTED`.
`FIN_ORDER=DENY`. No secrets, no LOCAL_ONLY raw. Paths de-identified to `~/`.

## Layout

- `products/` — five current products (`PRODUCTS.json`); superseded in `products/_superseded/`
- `10_CODE/` — generators, performers, E2E harness
- `30_VERIFY/` — ledgers, readbacks, CURRENT
- `40_OPS/` — signed A6 grants and receipts
- `60_CLOSEOUT/` — CLOSEOUT / HANDOFF / T1 decision
- `SHA256SUMS` — per-file hashes

- `SESSION_HANDOVER.md` — resume instructions for the next session
