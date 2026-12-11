# Index: overnight statement pack, Copperleaf Supply
As at Monday 2 November 2026. Everything here is a draft; nothing has been sent.

| Customer ID | Customer | Balance | Stage | Reminder | File |
| --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10,211.79 | 60: account hold (5.1, 4.1, 4.3) | hold proposal (not approved) | C001-harbourline-hotels.md |
| C004 | Brickyard Bistro | 1,880.25 | None: only overdue invoice in dispute (6.2) | none | C004-brickyard-bistro.md |
| C005 | Morning Tide Coffee | 1,539.89 | None: oldest undisputed invoice 5 days overdue | none | C005-morning-tide.md |
| C009 | Pocket Espresso Bar | 339.22 | 35: phone call (5.1) | call note | C009-pocket-espresso.md |
| C010 | Riverside Deli | 1,144.43 | 7: friendly reminder (5.1) | draft email | C010-riverside-deli.md |
| C019 | Westgate College Catering | 4,699.53 | 7: friendly reminder (5.1) | draft email | C019-westgate-college.md |
| C024 | Maple Court Care Home | 2,417.84 | 7: friendly reminder (5.1) | draft email | C024-maple-court.md |
| C025 | Fig & Honey Patisserie | 1,316.03 | 7: friendly reminder (5.1) | draft email | C025-fig-and-honey.md |
| C030 | Seven Bridges Hostel | 341.14 | 7: friendly reminder (5.1) | draft email | C030-seven-bridges.md |

## Reconciliation

| Age band | Pack, overdue total | figures.csv band total | Result |
| --- | --- | --- | --- |
| 1-30 | 12,441.91 | 12,441.91 | Match |
| 31-60 | 3,908.97 | 3,908.97 | Match |
| 61-90 | 1,414.76 | 1,414.76 | Match |
| Over 90 | 0.00 | 0.00 | Match |
| Disputed | 1,084.06 | 1,084.06 | Match |

All five bands match.

Extra checks: not-yet-due invoices add to 18,028.55 (figures.csv band total 18,028.55); all open invoices add to 36,878.25 (figures.csv total 36,878.25). Invoices of customers not in the pack are not-yet-due only.

## Needs a person

1. No approved reminder templates were among the files (5.2 says reminders are drafted from approved templates), so the wording is mine. Rosa should compare it with the real templates.
2. Payments and credits aren't in the three files, and `figures.csv` gives only a total for unallocated payments (2,413.22), not whose they are. Every account needs checking against the ledger before anything is sent (5.2).
3. **Account status is "Active - under review"** — C001 Harbourline Hotels Group. Not acted on; the status is shown only as recorded in `customers.csv`.
4. **Hold proposed** — C001 Harbourline Hotels Group: INV-4141 is 72 days overdue, more than 60 (4.1). The Finance Manager decides (4.3); the Owner is told the same day (limit above 10,000).
5. **Final notice decision** — C001 Harbourline Hotels Group has passed stage 45 (5.1) but is at stage 60, so no letter was drafted. The Finance Manager decides whether a final notice goes as well (5.1, 11).

## Run record

- **Finished:** Friday 11 December 2026, 14:17 UTC (the working computer's clock; the job's as-at date is Monday 2 November 2026 as the brief says).
- **Files read:** `brief.md`, `customers.csv`, `figures.csv` and `credit-and-collections-policy.md`. Nothing else was used for amounts, dates, limits or customer details.
- **Not sure of:**
  - The brief names `figures.csv` and `customers.csv` at paths inside `step-02-...` and `copperleaf/`; I read the copies uploaded with this job under those file names and could not confirm they are the same files.
  - I wrote the pack to `step-05-overnight-client-job/work/statement-pack/` in the output area; nothing else was created or changed.
  - Stage 7 reminders are titled "first reminder"; the invoice date column uses ISO dates (2026-10-18) as in the source files.
  - Harbourline (stage 60) has no reminder letter, by the brief; see points above.
  - Every `days_overdue` agreed with its dates, no customer name failed to match, no invoice is at exactly 60 days, and no balance is over its limit by more than 10 percent.

simulated: not run unattended
