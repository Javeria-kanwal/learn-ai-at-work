# Cases for human review, as of 4 January 2027

"You" means Accounts receivable. Rule files are in `ksor/`.

| # | Case | Question | Who decides | Rule or source |
| --- | --- | --- | --- | --- |
| 1 | PAY-503, Blue Lantern, 315.75, "DEC STATEMENT" | Which customer and invoice is it for? | You | `payment-matching.md` 3.3; `authority-envelope.md` row 2 |
| 2 | PAY-505, Harbor Mint Diner, 100.00, "thank you" | Which invoice is it for? | You | `payment-matching.md` 3.3; `authority-envelope.md` row 2 |
| 3 | INV-1006, Cedar Point Hotel, 1180.25 | Send a final notice? | You, then supervisor | `reminder-schedule.md` 2.3; `escalation-and-holds.md` 5.2 |
| 4 | INV-1005, Cedar Point Hotel, 2450.00, 47 days | Has passed the 45-day hold threshold. No hold is proposed by this worker | Supervisor | `escalation-and-holds.md` 5.1; `authority-envelope.md` row 6 |
| 5 | INV-1012, Willow Street Grocers, 1000.00, 44 days | Reaches 45 days on 2027-01-05. `customers.csv` already shows the account on hold | Supervisor | `escalation-and-holds.md` 5.1 |
| 6 | INV-1010, Harbor Mint Diner, 1320.00 | Is dispute DSP-01 (two cartons arrived damaged) valid or settled? | A person | `disputed-invoices.md` 4.3 |

## Not covered by `ksor/` (rule 5.4)

- INV-1005 and INV-1012 are still unpaid after a final notice. The concepts give no next follow-up step apart from the hold rule.
- A disputed invoice of a customer with an unmatched payment fits two statuses (4.1 and 3.4). You chose **disputed** for INV-1010 in this run; the concept is unchanged.

## Held invoices: what would be due if released today

Nothing is drafted for these.

| Invoice | Days overdue | Last sent | Would be due | Rule |
| --- | --- | --- | --- | --- |
| INV-1015 | 33 | second | final notice | `reminder-schedule.md` 2.3, 2.4 |
| INV-1002 | 16 | friendly | second reminder | `reminder-schedule.md` 2.2, 2.4 |
| INV-1011 | 8 | none | friendly reminder | `reminder-schedule.md` 2.1, 2.5 |
| INV-1003 | 5 | none | friendly reminder | `reminder-schedule.md` 2.1 |
| INV-1001 | 2 | none | nothing yet | `payment-terms.md` 1.4 |
| INV-1004 | -6 | none | nothing, not yet due | `payment-terms.md` 1.2 |
