# Payment matching, Tamarind Trade Supplies, as of Monday 4 January 2027

DRAFT for your check. This is a list only: nothing is posted and no record is changed. Rules are in `ksor/`.

## Needs a person (who decides: you, for every doubt)

| Payment | Received | Payer name | Amount | Reference | Why not applied | Rule |
| --- | --- | --- | --- | --- | --- | --- |
| PAY-503 | 2026-12-30 | Blue Lantern | 315.75 | DEC STATEMENT | The name fits both Blue Lantern Cafe (C01) and Blue Lantern Catering (C02). The reference names no invoice. | 3.1, 3.3 (`payment-matching.md`) |
| PAY-505 | 2027-01-01 | Harbor Mint Diner | 100.00 | thank you | The reference names no invoice. | 3.1, 3.3 (`payment-matching.md`) |

A clue, not applied: 315.75 equals the amount of INV-1003 (Blue Lantern Catering, due 2026-12-30). An equal amount does not meet 3.1.

## Invoices held while those payments are open (rule 3.4, nothing drafted)

| Customer | Invoice | Due date | Open | Held because of |
| --- | --- | --- | --- | --- |
| Blue Lantern Cafe (C01) | INV-1001 | 2027-01-02 | 420.00 | PAY-503 |
| Blue Lantern Cafe (C01) | INV-1002 | 2026-12-19 | 860.50 | PAY-503 |
| Blue Lantern Cafe (C01) | INV-1015 | 2026-12-02 | 290.00 | PAY-503 |
| Blue Lantern Catering (C02) | INV-1003 | 2026-12-30 | 315.75 | PAY-503 |
| Blue Lantern Catering (C02) | INV-1004 | 2027-01-10 | 990.00 | PAY-503 |
| Harbor Mint Diner (C05) | INV-1010 | 2026-12-13 | 1320.00 | PAY-505 (also disputed, DSP-01) |
| Harbor Mint Diner (C05) | INV-1011 | 2026-12-27 | 205.60 | PAY-505 |

Total held: 4,401.85 (C01 1,570.50; C02 1,305.75; C05 1,525.60).

## Proposed matches (rules 3.1 and 3.2)

| Payment | Payer name | Amount | Invoice | Open before | Open after |
| --- | --- | --- | --- | --- | --- |
| PAY-501 | Marigold Bakery | 540.00 | INV-1008 | 540.00 | 0.00 (paid) |
| PAY-502 | Willow Street Grocers | 500.00 | INV-1012 | 1500.00 | 1000.00 (part payment) |
| PAY-504 | Cedar Point Hotel | 760.00 | INV-1007 | 760.00 | 0.00 (paid) |

## Totals

- Payments received 2,215.75 = matched 1,800.00 + needs a person 415.75.
- Invoice amounts 12,252.50 = paid before 0.00 + matched this run 1,800.00 + open 10,452.50.

## Case the concepts do not settle (rule 5.4, yours to decide)

INV-1010 has an open dispute, so 4.1 (`disputed-invoices.md`) marks it **disputed**. It is also an open invoice of a customer with an unmatched payment, so 3.4 (`payment-matching.md`) marks it **needs a person**. It can have only one status, and `ksor/` does not say which wins. Either way, nothing is drafted for it.

Proposed: mark it **disputed**, and note PAY-505 in its reason.

## Seen for later

Willow Street Grocers is `on hold` in `customers.csv`, so any message to them is sensitive and needs the supervisor's approval (5.2, `escalation-and-holds.md`).
