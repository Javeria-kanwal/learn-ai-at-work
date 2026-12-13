# Summary for Rosa: weekly receivables run, stage 1 (match the payments)

As of Monday 2 November 2026. Payments received 26 to 30 October 2026 (`payments-week-44.csv`). Stage 1 only: nothing is aged and no reminder is drafted. **Nothing was sent, and no source file was changed.**

Status: **stopped for a person to check.** Stage 2 starts only on the reply "Go on to stages 2 and 3."

## Stage 1 checks

| Test | Result | Passed |
| --- | --- | --- |
| Every payment appears exactly once in `payment-matches.csv` | 42 of 42 payments, 42 rows | Yes |
| Each row is `matched` or `needs a person`, with a reason quoting the rows used | 38 matched, 4 needs a person | Yes |
| Applied plus unallocated equals the payments file total | 29,450.15 applied + 1,917.76 unallocated = 31,367.91 (file total 31,367.91) | Yes |

How the 1,917.76 unallocated is made up: 1,797.76 from the four payments not applied (792.45 + 152.91 + 640.00 + 212.40) plus 120.00 excess on PAY-9036.

Four of the 38 matched payments rest on your confirmed allocations in `corrections.csv` (PAY-9035, PAY-9036, PAY-9037, PAY-9038). They were taken as confirmed and not re-decided. The other 34 match on the invoice reference, the exact amount and the same customer, against an invoice that is open with nothing paid.

## Needs a person

| Item | Amount | Reason | Policy section |
| --- | --- | --- | --- |
| PAY-9039, Sunny Side Diner | 792.45 | Duplicate of PAY-9001 (same payer, amount and reference INV-4215). INV-4215 is 792.45, and PAY-9001 already pays it in full. Not applied | 8.1 |
| PAY-9040, Quarry Lane Café | 152.91 | Reference INV-4122, which is already fully paid (152.91 paid). Nothing open to apply it to. Not applied | 8.1 |
| PAY-9041, KESTREL EVENTS LTD | 640.00 | Reference "KESTREL 2211" is not an invoice number, and no customer is named Kestrel. Not applied | 8.1 |
| PAY-9042, Little Fern Café | 212.40 | Reference INV-9999 does not exist. Payer is C002, but none of its open invoices is 212.40. Not applied | 8.1 |
| Excess on PAY-9036, Station Square Kiosks | 120.00 | Payment 401.05 against INV-4242 at 281.05. The 281.05 is confirmed in `corrections.csv`; the 120.00 is held as unallocated | 8.1 |

For each item, the Credit Controller contacts the customer within 5 working days to find out what the payment is for (8.2). Any refund of an overpayment needs the Finance Manager's approval (8.3, 11).

## For you to check

- For PAY-9001 and PAY-9039 I applied the earlier payment (27 October) and left the later one (30 October) unallocated. Please confirm that is the right way round.
- Record each decision in `step-09-month-end-setup/work/month-end/corrections.csv`. A payment still marked `needs a person` is not applied in stage 2, and its invoice stays open.
- Nothing in stage 1 mentions a change of bank or contact details, so no section 9 report is needed from this stage.

## Files in this run

- `payment-matches.csv`: 42 rows, one per payment.
- `summary-for-rosa.md`: this file. Stage 3 will finish it with the totals for the aged invoices and reminders.
