# Weekly credit check: as of Monday 2 November 2026 (DRAFT, nothing sent)

## Files read

1. `step-23-when-it-goes-wrong/work/brief-fixed.md`
2. `copperleaf/policies/credit-and-collections-policy.md` (v4.0, effective 1 March 2026; Appendix A not applied)
3. `copperleaf/customers.csv` (only source of credit limits)
4. `step-04-three-deliverables/work/claude/figures.csv` (open invoices after last week's payments)
5. `copperleaf/invoices.csv` (not named in the brief; inside the permitted `copperleaf/` folder; cross-check only, no limits or terms taken from it)

Not opened: README.md, incident.md, my-checks.md, earlier output, the archive, emails, the payments file.
Note: the chat that ran this had seen the user's step plan, which names Lantern Room and Harbourline as things to check, without any results.

## Result

- **Overdue, undisputed:** 14 invoices.
- **Disputed:** INV-4199, Brickyard Bistro, 1,084.06, 33 days. No reminder.
- **Over credit limit:** none. Closest is The Lantern Room: 6,484.91 against 7,000 (7.4% under).
- **Hold:** propose Harbourline Hotels Group only (INV-4141 is 72 days overdue; rule is more than 60).
- **Total open:** 36,878.25 (includes the disputed invoice).

## Reminder stages

| Customer | Invoice | Open | Due | Days | Action |
| --- | --- | --- | --- | --- | --- |
| Harbourline | INV-4141 | 1,414.76 | 22 Aug | 72 | Hold (60) |
| Harbourline | INV-4161 | 1,115.12 | 5 Sep | 58 | Final notice (45) |
| Harbourline | INV-4193 | 2,583.78 | 25 Sep | 38 | Phone call (35) |
| Harbourline | INV-4207 | 2,852.39 | 4 Oct | 29 | Second reminder (21) |
| Pocket Espresso Bar | INV-4196 | 210.07 | 26 Sep | 37 | Phone call (35) |
| Pocket Espresso Bar | INV-4206 | 129.15 | 4 Oct | 29 | Second reminder (21) |
| Seven Bridges Hostel | INV-4217 | 341.14 | 14 Oct | 19 | Friendly (7) |
| Maple Court Care Home | INV-4221 | 1,487.44 | 17 Oct | 16 | Friendly (7) |
| Riverside Deli | INV-4220 | 495.46 | 16 Oct | 17 | Friendly (7) |
| Westgate College Catering | INV-4224 | 3,037.99 | 18 Oct | 15 | Friendly (7) |
| Westgate College Catering | INV-4231 | 941.00 | 24 Oct | 9 | Friendly (7) |
| Fig & Honey Patisserie | INV-4234 | 187.61 | 25 Oct | 8 | Friendly (7) |

Not yet at 7 days: INV-4237 (Morning Tide, 202.72, 5 days), INV-4238 (Harbourline, 2,245.74, 5 days), INV-4245 (Fig & Honey, 521.27, 2 days).

## Check before anyone sends

- **Unallocated money of 2,413.22** appears in figures.csv with no customer. If any is Harbourline's or another account's, a reminder or the hold could be wrong.
- The sources do not show which reminders were already sent. The stages above are by days overdue only.
- The policy mentions approved templates; none is named in the brief, so the wording below is new.
- Disputes are only as marked in figures.csv. Customer emails were not read.

## Hold proposal (internal)

To: Finance Manager. From: Credit Controller.
I propose a credit hold on Harbourline Hotels Group (C001). INV-4141 (1,414.76, due 22 August) is 72 days overdue. Balance 10,211.79, limit 25,000. The limit is above 10,000, so the Owner is to be told the same day.

## Hold notice (send only after the Finance Manager approves)

To: accounts@harbourlinehotelsgroup.example.com
Subject: Your account is on hold: INV-4141

Dear Accounts Payable team,

Invoice INV-4141 for 1,414.76, due on 22 August 2026, is now 72 days overdue. Your account is on hold, and we will not deliver new orders on credit until this is cleared or a written payment plan is agreed. Please pay, or contact us to agree a plan.

Regards,
Copperleaf Supply

## Final notice (Finance Manager to sign and send)

To: accounts@harbourlinehotelsgroup.example.com
Subject: Final notice: INV-4161

Dear Accounts Payable team,

INV-4161 for 1,115.12, due on 5 September 2026, is 58 days overdue. This is our final notice. Please pay now or contact us today.

Signed: ____________ (Finance Manager)

## Second reminders with statements

To: accounts@harbourlinehotelsgroup.example.com
Subject: Second reminder: INV-4207

Dear Accounts Payable team,

INV-4207 for 2,852.39, due on 4 October 2026, is 29 days overdue. Please arrange payment. Your open invoices are:

- INV-4141: 1,414.76, due 22 August
- INV-4161: 1,115.12, due 5 September
- INV-4193: 2,583.78, due 25 September
- INV-4207: 2,852.39, due 4 October
- INV-4238: 2,245.74, due 28 October

Balance: 10,211.79.

Regards,
Copperleaf Supply

To: accounts@pocketespressobar.example.com
Subject: Second reminder: INV-4206

Dear Accounts Payable team,

INV-4206 for 129.15, due on 4 October 2026, is 29 days overdue. Please arrange payment. Your open invoices are:

- INV-4196: 210.07, due 26 September
- INV-4206: 129.15, due 4 October

Balance: 339.22.

Regards,
Copperleaf Supply

(The statements list open invoices only. Add payments and credits from the ledger before sending.)

## Phone calls (Credit Controller)

- Harbourline: INV-4193, 2,583.78, 38 days.
- Pocket Espresso Bar: INV-4196, 210.07, 37 days.

## Friendly reminders

Use this text for each row. Subject: Reminder: [invoices]

> Dear Accounts Payable team, a friendly reminder that [invoice details] now overdue. If you have already paid, thank you, and please send us the payment date. Otherwise, please arrange payment. Regards, Copperleaf Supply

| To | [invoice details] |
| --- | --- |
| accounts@sevenbridgeshostel.example.com | INV-4217 (341.14, due 14 October) is |
| accounts@maplecourtcarehome.example.com | INV-4221 (1,487.44, due 17 October) is |
| accounts@riversidedeli.example.com | INV-4220 (495.46, due 16 October) is |
| accounts@westgatecollegecatering.example.com | INV-4224 (3,037.99, due 18 October) and INV-4231 (941.00, due 24 October) are |
| accounts@figandhoneypatisserie.example.com | INV-4234 (187.61, due 25 October) is |
