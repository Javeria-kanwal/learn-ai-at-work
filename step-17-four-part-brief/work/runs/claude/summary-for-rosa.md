# Summary for Rosa: weekly receivables run, stages 1 to 3

As of Monday 2 November 2026. Payments received 26 to 30 October 2026 (`payments-week-44.csv`). **Nothing was sent, no customer was contacted, and no source file was changed.** Everything here is a draft or a list for a person to check.

Stage 2 and 3 started on your "go on". `corrections.csv` had no new rows since stage 1, so the four unmatched payments are not applied and their invoices stay open.

## "Done when" tests

| Test | Result | Passed |
| --- | --- | --- |
| Every one of the 42 payments appears, matched or "needs a person" with a reason quoting the rows used | 42 payment_ids, 43 rows (PAY-9038 has one row per invoice); 38 matched, 4 need a person | Yes |
| Applied plus unallocated equals the payments file total | 29,450.15 + 1,917.76 = 31,367.91 | Yes |
| Every open invoice is in exactly one band, and the bands equal the open amounts in `invoices.csv` less the matched payments | 39 invoices. Open before 65,832.94, less 29,450.15 applied = 36,382.79. Bands total 36,382.79 | Yes |
| Every invoice at 7, 21, 35 or 45 days overdue has one draft, and no disputed or paid invoice has any | No invoice is on one of those days, so 0 drafts. No disputed or paid invoice has a draft | Yes, but see "Reminder schedule" below |

| Age band | Invoices | Amount |
| --- | --- | --- |
| Not yet due | 24 | 18,028.55 |
| 1 to 30 days | 10 | 11,946.45 |
| 31 to 60 days | 4 | 4,993.03 |
| 61 to 90 days | 1 | 1,414.76 |
| Over 90 days | 0 | 0.00 |

Disputed INV-4199 (Brickyard Bistro, 1,084.06) is counted in the 31 to 60 band. It gets no reminder (5.2, 6.2); Brickyard's other invoice, INV-4283, is not yet due.

## Needs a person

| Item | Amount | Reason | Policy section |
| --- | --- | --- | --- |
| PAY-9039, Sunny Side Diner | 792.45 | Duplicate of PAY-9001; the earlier payment is applied | 8.1 |
| PAY-9040, Quarry Lane Café | 152.91 | INV-4122 is already fully paid | 8.1 |
| PAY-9041, KESTREL EVENTS LTD | 640.00 | Reference "KESTREL 2211" matches no invoice or customer | 8.1 |
| PAY-9042, Little Fern Café | 212.40 | INV-9999 does not exist and no invoice is 212.40 | 8.1 |
| Excess on PAY-9036, Station Square Kiosks | 120.00 | 401.05 paid against INV-4242 at 281.05 | 8.1 |
| Hold: Harbourline Hotels Group (C001) | 1,414.76 on INV-4141 | INV-4141 is 72 days overdue, over the 60-day trigger. Listed for the Finance Manager to approve; no hold placed. Harbourline's limit is above 10,000, so the Owner is told the same day | 4.1, 4.3, 11 |
| Reminder schedule: no invoice is on exactly day 7, 21, 35 or 45 | see below | The brief chases only on those exact days, and the files hold no log of earlier reminders, so I cannot tell which invoices were already chased | 5.1 |

**Invoices already past a stage but not on its exact day.** Which of these still need a reminder is a person's call.

- Past 7 days: INV-4234 Fig & Honey Patisserie (8 days, 187.61); INV-4231 Westgate (9, 941.00); INV-4224 Westgate (15, 3,037.99); INV-4221 Maple Court (16, 1,487.44); INV-4217 Seven Bridges (19, 341.14).
- Past 21 days: INV-4206 Pocket Espresso (29, 129.15); INV-4207 Harbourline (29, 2,852.39); INV-4196 Pocket Espresso (37, 210.07).
- Past 35 days: INV-4193 Harbourline (38, 2,583.78).
- Past 45 days: INV-4161 Harbourline (58, 1,115.12), a final notice for the Finance Manager to sign; INV-4141 Harbourline (72, 1,414.76), also the hold above.
- Under 7 days, no stage yet: INV-4237, INV-4238, INV-4245.

No credit limit is exceeded by more than 10 percent (4.1). I found no request to change bank or contact details in the files I used (9.1, 9.4).

## Files in this run

`payment-matches.csv`, `aged-receivables.csv`, `reminders-due.csv` (header only), `reminder-drafts.md` (no drafts), `summary-for-rosa.md`.
