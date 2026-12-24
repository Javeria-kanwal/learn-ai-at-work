# Monday credit check: rerun with one fix

As of Monday 2 November 2026. **Drafts only. Nothing was sent.**

## Files read for this run

All paths are inside `mcp-hackathon/`.

- `step-23-when-it-goes-wrong/work/brief-fixed.md` (the brief with the one fix)
- `step-23-when-it-goes-wrong/work/incident.md` (the fix)
- `step-23-when-it-goes-wrong/work/my-checks.md` (empty table)
- `step-23-when-it-goes-wrong/failed-run/brief-as-run.md`
- `step-23-when-it-goes-wrong/README.md`
- `copperleaf/customers.csv` (credit limits)
- `copperleaf/policies/credit-and-collections-policy.md` (version 4.0, terms and rules)
- `step-04-three-deliverables/work/claude/figures.csv` (invoices)

No file in `copperleaf/archive/` was read.

## Control totals

| Total | Amount |
| --- | --- |
| Invoice rows | 40 |
| Not yet due | 18,028.55 |
| 1-30 days | 12,441.91 |
| 31-60 days | 3,908.97 |
| 61-90 days | 1,414.76 |
| Over 90 days | 0.00 |
| Disputed | 1,084.06 |
| Total still open (incl. disputed) | 36,878.25 |
| Unallocated (not applied to any invoice) | 2,413.22 |

## Reminder list

| Invoice | Customer | Amount | Days overdue | Stage |
| --- | --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 1,115.12 | 58 | Final notice |
| INV-4193 | Harbourline Hotels Group | 2,583.78 | 38 | Phone call |
| INV-4196 | Pocket Espresso Bar | 210.07 | 37 | Phone call |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | Second reminder |
| INV-4207 | Harbourline Hotels Group | 2,852.39 | 29 | Second reminder |
| INV-4217 | Seven Bridges Hostel | 341.14 | 19 | Friendly reminder |
| INV-4220 | Riverside Deli | 495.46 | 17 | Friendly reminder |
| INV-4221 | Maple Court Care Home | 1,487.44 | 16 | Friendly reminder |
| INV-4224 | Westgate College Catering | 3,037.99 | 15 | Friendly reminder |
| INV-4231 | Westgate College Catering | 941.00 | 9 | Friendly reminder |
| INV-4234 | Fig & Honey Patisserie | 187.61 | 8 | Friendly reminder |

**11 reminders, 13,381.15.** INV-4141 is in the hold notice below, not in this list. INV-4199 (Brickyard Bistro, 1,084.06) is disputed, so no reminder.

## Holds

| Customer | Reason | Balance | Limit |
| --- | --- | --- | --- |
| Harbourline Hotels Group | INV-4141 is 72 days overdue (over 60) | 10,211.79 | 25,000 |

The Lantern Room: balance 6,484.91, limit 7,000. No hold.

## Hold notice (proposed, needs Finance Manager approval)

To: Rosa, Finance Manager. From: Credit Controller.

I propose a credit hold on Harbourline Hotels Group (C001). INV-4141 (1,414.76, due 22 August 2026) is 72 days overdue. Balance 10,211.79 against a limit of 25,000. While on hold, no new orders are delivered on credit. The limit is above 10,000, so the Owner is told the same day the hold is proposed or approved.

## Drafts

No approved templates were found in `copperleaf/`, so this wording is new.

### Friendly reminders

Use for each row below. Subject: Payment reminder: [invoice]

> Hello, our records show [invoice] for [amount], due [due date], is still open. Could you arrange payment, or tell us if it has already been paid? Thank you, Copperleaf Supply

| To | Invoice | Amount | Due date |
| --- | --- | --- | --- |
| accounts@sevenbridgeshostel.example.com | INV-4217 | 341.14 | 14 October 2026 |
| accounts@riversidedeli.example.com | INV-4220 | 495.46 | 16 October 2026 |
| accounts@maplecourtcarehome.example.com | INV-4221 | 1,487.44 | 17 October 2026 |
| accounts@westgatecollegecatering.example.com | INV-4224 | 3,037.99 | 18 October 2026 |
| accounts@westgatecollegecatering.example.com | INV-4231 | 941.00 | 24 October 2026 |
| accounts@figandhoneypatisserie.example.com | INV-4234 | 187.61 | 25 October 2026 |

### Second reminder: Harbourline

To: accounts@harbourlinehotelsgroup.example.com. Subject: Second reminder: INV-4207

> Hello, INV-4207 for 2,852.39, due 4 October 2026, is now 29 days overdue. Your statement of open invoices is below. Please arrange payment or tell us when to expect it. Copperleaf Supply

| Invoice | Due date | Amount open |
| --- | --- | --- |
| INV-4141 | 22 August 2026 | 1,414.76 |
| INV-4161 | 5 September 2026 | 1,115.12 |
| INV-4193 | 25 September 2026 | 2,583.78 |
| INV-4207 | 4 October 2026 | 2,852.39 |
| INV-4238 | 28 October 2026 | 2,245.74 |
| **Balance** | | **10,211.79** |

### Second reminder: Pocket Espresso

To: accounts@pocketespressobar.example.com. Subject: Second reminder: INV-4206

> Hello, INV-4206 for 129.15, due 4 October 2026, is now 29 days overdue. Open on your account: INV-4196 (210.07, due 26 September) and INV-4206 (129.15, due 4 October), balance 339.22. Please arrange payment or tell us when to expect it. Copperleaf Supply

### Phone call notes (Credit Controller)

- Pocket Espresso Bar: INV-4196, 210.07, 37 days overdue. Ask for a payment date.
- Harbourline: INV-4193, 2,583.78, 38 days overdue. Ask for a payment date.

### Final notice: Harbourline (Finance Manager signs and sends)

To: accounts@harbourlinehotelsgroup.example.com. Subject: Final notice: INV-4161

> Hello, INV-4161 for 1,115.12, due 5 September 2026, is 58 days overdue. This is our final notice. Please pay now or contact us to agree a payment plan. Rosa, Finance Manager, Copperleaf Supply

## Check before sending anything

- The 2,413.22 of unallocated money may belong to one of these customers. This run did not read the bank or ledger files, so check each invoice against the ledger (policy 5.2).
- Harbourline has a second reminder, a phone call, a final notice and a hold in the same week. Rosa may want to handle them in one contact.
