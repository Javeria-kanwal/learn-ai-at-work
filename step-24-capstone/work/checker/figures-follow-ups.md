# Checker report: figures in runs/claude/follow-ups.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `runs/claude/follow-ups.csv`; checked against: `data/invoices.csv`; checked against: `data/payments.csv`; checked against: `runs/claude/follow-ups.csv`

## Exceptions to look into (11)

- [ ] 29,675.40 in the document doesn't match any figure, total or group total in the checked files
- [ ] 4,330.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] 33,290.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] 16,860.50 in the document doesn't match any figure, total or group total in the checked files
- [ ] 8,205.60 in the document doesn't match any figure, total or group total in the checked files
- [ ] 5,315.75 in the document doesn't match any figure, total or group total in the checked files
- [ ] 2,420.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] -6,990.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] -20,415.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] -14,760.00 in the document doesn't match any figure, total or group total in the checked files
- [ ] 15,540.00 in the document doesn't match any figure, total or group total in the checked files

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| 0.00 | the total of `amount_paid` in `data/invoices.csv` |
| 500.00 | a value in the `amount` column of `data/payments.csv` |
| 29,675.40 | **not found in the checked files** |
| 675.40 | a value in the `amount` column of `data/invoices.csv` |
| 4,330.00 | **not found in the checked files** |
| 330.00 | a value in the `amount` column of `data/invoices.csv` |
| 33,290.00 | **not found in the checked files** |
| 290.00 | a value in the `amount` column of `data/invoices.csv` |
| 16,860.50 | **not found in the checked files** |
| 860.50 | a value in the `amount` column of `data/invoices.csv` |
| 8,205.60 | **not found in the checked files** |
| 205.60 | a value in the `amount` column of `data/invoices.csv` |
| 5,315.75 | **not found in the checked files** |
| 315.75 | a value in the `amount` column of `data/invoices.csv` |
| 2,420.00 | **not found in the checked files** |
| 420.00 | a value in the `amount` column of `data/invoices.csv` |
| -6,990.00 | **not found in the checked files** |
| 990.00 | a value in the `amount` column of `data/invoices.csv` |
| -20,415.00 | **not found in the checked files** |
| 415.00 | a value in the `amount` column of `data/invoices.csv` |
| -14,760.00 | **not found in the checked files** |
| 760.00 | a value in the `amount` column of `data/invoices.csv` |
| 15,540.00 | **not found in the checked files** |
| 540.00 | a value in the `amount` column of `data/invoices.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `runs/claude/follow-ups.csv`: 2,834 bytes, 16 lines, sha256 1cb96937475f

Seal (lets `stepcheck` confirm this report is unedited): aae3cace4328c76b
