# Checker report: allocations in runs/claude/matching.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** matches: `runs/claude/matching.md`; payments: `data/payments.csv`; invoices: `data/invoices.csv` (open = amount minus amount_paid)

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Payments in the payments file | 5, totalling 2,215.75 |
| Payments with something applied | 3, applying 1,800.00 |
| Payments with nothing applied | 2: PAY-503, PAY-505 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `runs/claude/matching.md`: 2,806 bytes, 49 lines, sha256 4d33b09711b6
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62

Seal (lets `stepcheck` confirm this report is unedited): 33e63044c7edaed3
