# Checker report: total of data/payments.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-27 14:09. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `data/payments.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 5 |
| Rows that pass the filters | 5 |
| Sum of `amount` | 2,215.75 |
| Distinct `payment_id` values | 5 |

**By `payer_name`:**

| `payer_name` | Rows | Sum of `amount` |
| --- | --- | --- |
| Blue Lantern | 1 | 315.75 |
| Cedar Point Hotel | 1 | 760.00 |
| Harbor Mint Diner | 1 | 100.00 |
| Marigold Bakery | 1 | 540.00 |
| Willow Street Grocers | 1 | 500.00 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `data/payments.csv`: 321 bytes, 6 lines, sha256 17da424b2fa0

Seal (lets `stepcheck` confirm this report is unedited): a953dc94933e70b4
