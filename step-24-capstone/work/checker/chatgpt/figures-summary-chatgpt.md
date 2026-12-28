# Checker report: figures in runs/chatgpt/summary.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-28 09:44. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `runs/chatgpt/summary.md`; checked against: `data/invoices.csv`; checked against: `data/payments.csv`; checked against: `runs/chatgpt/follow-ups.csv`

## Exceptions to look into (2)

- [ ] (315.75) in the document doesn't match any figure, total or group total in the checked files
- [ ] (100.00) in the document doesn't match any figure, total or group total in the checked files

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| (315.75) | **not found in the checked files** |
| (100.00) | **not found in the checked files** |
| 0.00 | the total of `amount_paid` in `data/invoices.csv` |
| 415.00 | a value in the `amount` column of `data/invoices.csv` |
| 5,635.65 | the total of `open` where `status` is follow up in `runs/chatgpt/follow-ups.csv` |
| 1,320.00 | a value in the `amount` column of `data/invoices.csv` |
| 3,081.85 | the total of `amount` where `status` is needs a person in `runs/chatgpt/follow-ups.csv` |
| 10,452.50 | the total of `open` in `runs/chatgpt/follow-ups.csv` |
| 12,252.50 | the total of `amount` in `data/invoices.csv` |
| 1,800.00 | the total of `amount` where `payment_id` is PAY-501, PAY-502, PAY-504 in `data/payments.csv` |
| 2,215.75 | the total of `amount` in `data/payments.csv` |
| 415.75 | the total of `amount` where `payment_id` is PAY-503, PAY-505 in `data/payments.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `runs/chatgpt/follow-ups.csv`: 2,765 bytes, 16 lines, sha256 753328862bed

Seal (lets `stepcheck` confirm this report is unedited): 4fc1718513ec3a6e
