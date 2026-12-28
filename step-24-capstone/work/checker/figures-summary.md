# Checker report: figures in runs/claude/summary.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `runs/claude/summary.md`; checked against: `data/invoices.csv`; checked against: `data/payments.csv`; checked against: `runs/claude/follow-ups.csv`

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| 315.75) | a value in the `amount` column of `data/invoices.csv` |
| 100.00) | a value in the `amount` column of `data/payments.csv` |
| 1180.25 | a value in the `amount` column of `data/invoices.csv` |
| 2450.00 | a value in the `amount` column of `data/invoices.csv` |
| 1320.00 | a value in the `amount` column of `data/invoices.csv` |
| 5,635.65 | the total of `open` where `status` is follow up in `runs/claude/follow-ups.csv` |
| 3,081.85 | the total of `amount` where `status` is needs a person in `runs/claude/follow-ups.csv` |
| 1,320.00 | a value in the `amount` column of `data/invoices.csv` |
| 415.00 | a value in the `amount` column of `data/invoices.csv` |
| 0.00 | the total of `amount_paid` in `data/invoices.csv` |
| 10,452.50 | the total of `open` in `runs/claude/follow-ups.csv` |
| 12,252.50 | the total of `amount` in `data/invoices.csv` |
| 1,800.00 | the total of `amount` where `payment_id` is PAY-501, PAY-502, PAY-504 in `data/payments.csv` |
| 2,215.75 | the total of `amount` in `data/payments.csv` |
| 415.75 | the total of `amount` where `payment_id` is PAY-503, PAY-505 in `data/payments.csv` |
| 1000.00 | a value in the `open` column of `runs/claude/follow-ups.csv` |
| 675.40 | a value in the `amount` column of `data/invoices.csv` |
| 330.00 | a value in the `amount` column of `data/invoices.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `runs/claude/follow-ups.csv`: 2,834 bytes, 16 lines, sha256 1cb96937475f

Seal (lets `stepcheck` confirm this report is unedited): ac922117ac0fe4b7
