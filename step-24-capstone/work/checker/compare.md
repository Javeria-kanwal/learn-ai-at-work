# Checker report: runs/claude/follow-ups.csv against data/invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `runs/claude/follow-ups.csv`; second: `data/invoices.csv`; matched on `invoice_no`

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 15 | 15 |
| Total of `amount` / `amount` | 12,252.50 | 12,252.50 |
| Keys in both | 15 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `runs/claude/follow-ups.csv`: 2,834 bytes, 16 lines, sha256 1cb96937475f
- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62

Seal (lets `stepcheck` confirm this report is unedited): d61cfd8c7d278251
