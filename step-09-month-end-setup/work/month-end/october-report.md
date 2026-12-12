# Copperleaf Supply: month-end receivables report (DRAFT)

- Run date: 2026-11-02
- Policy version: 4.0 (copperleaf/policies/credit-and-collections-policy.md)
- Inputs used:
  - copperleaf/invoices.csv
  - copperleaf/payments-week-44.csv
  - copperleaf/customers.csv
  - step-09-month-end-setup/work/month-end/corrections.csv
  - copperleaf/policies/credit-and-collections-policy.md
- Draft only: nothing has been sent, paid, changed or deleted.

## Total open: 36,878.25

Includes disputed invoices. Bands plus disputed equal this total.

## Open balance by age band (days overdue at the run date)

| Band | Open balance |
| --- | --- |
| Not yet due | 18,028.55 |
| 1-30 | 12,441.91 |
| 31-60 | 3,908.97 |
| 61-90 | 1,414.76 |
| Over 90 | 0.00 |

## Disputed invoices, kept out of the bands (total 1,084.06)

| Invoice | Customer | Days overdue | Balance |
| --- | --- | --- | --- |
| INV-4199 | Brickyard Bistro | 33 | 1,084.06 |

## Unallocated payments (total 2,413.22)

| Payment | Payer | Reference | Amount held | Why held |
| --- | --- | --- | --- | --- |
| PAY-9040 | Quarry Lane Café | INV-4122 | 152.91 | INV-4122 is not open (already paid or settled) |
| PAY-9041 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | reference is not a single invoice number |
| PAY-9036 | Station Square Kiosks | INV-4242 | 120.00 | left over after the confirmed allocation |
| PAY-9037 | Riverside Deli | OCT STATEMENT | 495.46 | reference is not a single invoice number |
| PAY-9042 | Little Fern Café | INV-9999 | 212.40 | reference INV-9999 is not an invoice |
| PAY-9039 | Sunny Side Diner | INV-4215 | 792.45 | INV-4215 is not open (already paid or settled) |

Payments received 31,367.91 = applied 28,954.69 + unallocated 2,413.22. Unallocated money is not netted against invoices.

## Five largest balances against credit limits

| Customer | Balance | Credit limit | Balance as % of limit |
| --- | --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31.3% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

## Accounts that meet the hold rule (policy 4.1)

| Customer | Why |
| --- | --- |
| Harbourline Hotels Group | INV-4141 is 72 days overdue |

These are proposals for the Finance Manager to approve (policy 4.3). No account has been placed on hold.

## Invoices at the 45-day final-notice stage (policy 5.1)

| Invoice | Customer | Days overdue | Balance |
| --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |

Final notices are signed and sent by the Finance Manager. None has been drafted or sent.
