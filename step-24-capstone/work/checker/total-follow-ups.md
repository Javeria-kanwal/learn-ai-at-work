# Checker report: total of runs/claude/follow-ups.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `runs/claude/follow-ups.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 15 |
| Rows that pass the filters | 15 |
| Sum of `amount` | 12,252.50 |
| Sum of `paid_before` | 0.00 |
| Sum of `matched_this_run` | 1,800.00 |
| Sum of `open` | 10,452.50 |
| Distinct `invoice_no` values | 15 |

**By `status`:**

| `status` | Rows | Sum of `amount` | Sum of `paid_before` | Sum of `matched_this_run` | Sum of `open` |
| --- | --- | --- | --- | --- | --- |
| disputed | 1 | 1,320.00 | 0.00 | 0.00 | 1,320.00 |
| follow up | 5 | 6,135.65 | 0.00 | 500.00 | 5,635.65 |
| needs a person | 6 | 3,081.85 | 0.00 | 0.00 | 3,081.85 |
| not yet due | 1 | 415.00 | 0.00 | 0.00 | 415.00 |
| paid | 2 | 1,300.00 | 0.00 | 1,300.00 | 0.00 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `runs/claude/follow-ups.csv`: 2,834 bytes, 16 lines, sha256 1cb96937475f

Seal (lets `stepcheck` confirm this report is unedited): e3ada0f0213b0190
