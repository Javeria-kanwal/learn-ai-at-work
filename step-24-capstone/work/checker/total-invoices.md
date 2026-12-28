# Checker report: total of data/invoices.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `data/invoices.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 15 |
| Rows that pass the filters | 15 |
| Sum of `amount` | 12,252.50 |
| Sum of `amount_paid` | 0.00 |
| Distinct `invoice_no` values | 15 |

**By `customer_id`:**

| `customer_id` | Rows | Sum of `amount` | Sum of `amount_paid` |
| --- | --- | --- | --- |
| C01 | 3 | 1,570.50 | 0.00 |
| C02 | 2 | 1,305.75 | 0.00 |
| C03 | 3 | 4,390.25 | 0.00 |
| C04 | 2 | 1,215.40 | 0.00 |
| C05 | 2 | 1,525.60 | 0.00 |
| C06 | 3 | 2,245.00 | 0.00 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/invoices.csv`: 1,002 bytes, 16 lines, sha256 6c72dd313e62

Seal (lets `stepcheck` confirm this report is unedited): 7bf6a2ae975a069e
