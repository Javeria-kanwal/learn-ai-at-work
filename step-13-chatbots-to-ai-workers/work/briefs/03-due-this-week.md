# Brief 3: invoices falling due Monday 2 to Friday 6 November 2026

## Brief
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.

(Used `step-02-three-deliverables/work/claude/figures.csv`, the only figures.csv in the repo.)

## Result
| Invoice | Customer | Amount open | Due date |
|---|---|---:|---|
| INV-4247 | Bluebell Tea House | 50.50 | 2026-11-04 |
| INV-4251 | Corner Cup Coffee Co. | 818.52 | 2026-11-06 |
| **Total** | | **869.02** | |

I filtered all 40 invoice rows for due dates from 2026-11-02 to 2026-11-06. Only these two matched; nothing falls due on 2 November itself or any earlier day that week.

Note: INV-4247 was invoiced at 100.99 in `copperleaf/invoices.csv`; figures.csv shows 50.50 still open, so part of it has been paid. I list the open amount, as asked.

## Check prompt
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## Check (answer)
- Files used: `figures.csv` for the list. I glanced at `copperleaf/invoices.csv` to explain the 100.99 versus 50.50 difference, which you did not name.
- Sources: due_date and amount_open columns of figures.csv.
- Guesses: none about the figures. I did not verify the part payment's source, only that the two files differ.
- Files changed: none existing; this file is new.

## Your check
Add 50.50 + 818.52 yourself [ ]. Open figures.csv and find INV-4251 [ ]
