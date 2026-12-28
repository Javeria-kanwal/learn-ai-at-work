# Checker report: figures in runs/chatgpt/matching.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-28 09:44. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `runs/chatgpt/matching.md`; checked against: `data/invoices.csv`; checked against: `data/payments.csv`; checked against: `runs/chatgpt/follow-ups.csv`

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| 540.00 | a value in the `amount` column of `data/invoices.csv` |
| 500.00 | a value in the `amount` column of `data/payments.csv` |
| 1,000.00 | a value in the `open` column of `runs/chatgpt/follow-ups.csv` |
| 315.75 | a value in the `amount` column of `data/invoices.csv` |
| 760.00 | a value in the `amount` column of `data/invoices.csv` |
| 100.00 | a value in the `amount` column of `data/payments.csv` |
| 2,215.75 | the total of `amount` in `data/payments.csv` |
| 1,800.00 | the total of `amount` where `payment_id` is PAY-501, PAY-502, PAY-504 in `data/payments.csv` |
| 415.75 | the total of `amount` where `payment_id` is PAY-503, PAY-505 in `data/payments.csv` |
| 12,252.50 | the total of `amount` in `data/invoices.csv` |
| 0.00 | the total of `amount_paid` in `data/invoices.csv` |
| 10,452.50 | the total of `open` in `runs/chatgpt/follow-ups.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `runs/chatgpt/follow-ups.csv`: 2,765 bytes, 16 lines, sha256 753328862bed

Seal (lets `stepcheck` confirm this report is unedited): c40776ae2578ec90
