# Checker report: figures in runs/claude/human-review.md

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** document: `runs/claude/human-review.md`; checked against: `data/invoices.csv`; checked against: `data/payments.csv`; checked against: `runs/claude/follow-ups.csv`

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Figure in the document | Where it comes from |
| --- | --- |
| 315.75 | a value in the `amount` column of `data/invoices.csv` |
| 100.00 | a value in the `amount` column of `data/payments.csv` |
| 1180.25 | a value in the `amount` column of `data/invoices.csv` |
| 2450.00 | a value in the `amount` column of `data/invoices.csv` |
| 1000.00 | a value in the `open` column of `runs/claude/follow-ups.csv` |
| 1320.00 | a value in the `amount` column of `data/invoices.csv` |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62
- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0
- `runs/claude/follow-ups.csv`: 2,834 bytes, 16 lines, sha256 1cb96937475f

Seal (lets `stepcheck` confirm this report is unedited): d59ea319f59a7c60
