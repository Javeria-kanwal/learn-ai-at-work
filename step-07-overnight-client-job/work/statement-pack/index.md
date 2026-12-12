# Statement Pack Index

**Statement date:** Monday 2 November 2026  
**Review owner:** Rosa, Finance Manager  
**Status:** Draft for review. **Simulated: not run unattended** (run in an ordinary chat, not as an overnight cloud job). Nothing has been sent.

| Customer ID | Customer | Total balance | Highest stage | File name |
|---|---|---:|---|---|
| C001 | Harbourline Hotels Group | 10,211.79 | 60 days: hold proposal (final notice also drafted) | C001-harbourline.md |
| C004 | Brickyard Bistro | 1,880.25 | No reminder yet (under 7 days) | C004-brickyard.md |
| C005 | Morning Tide Coffee | 1,539.89 | No reminder yet (under 7 days) | C005-morning-tide.md |
| C009 | Pocket Espresso Bar | 339.22 | 35 days: phone call | C009-pocket-espresso.md |
| C010 | Riverside Deli | 1,144.43 | 7 days: friendly reminder | C010-riverside-deli.md |
| C019 | Westgate College Catering | 4,699.53 | 7 days: friendly reminder | C019-westgate.md |
| C024 | Maple Court Care Home | 2,417.84 | 7 days: friendly reminder | C024-maple-court.md |
| C025 | Fig & Honey Patisserie | 1,316.03 | 7 days: friendly reminder | C025-fig-and-honey.md |
| C030 | Seven Bridges Hostel | 341.14 | 7 days: friendly reminder | C030-seven-bridges.md |

Total balance is everything the customer owes on 2 November 2026, due or not yet due. No currency is stated in the source data.

## Needs a person

**Approved reminder templates (all customers with a letter)**
- No approved reminder template exists in the permitted source files (policy 5.2). The drafts are written from policy wording and each says so. Finance Manager to check the wording, or supply an approved template. Affected: C001 (45-day final notice), C010, C019, C024, C025 and C030 (7-day friendly reminders).

**Sending and signing (policy 5.3, 5.1, 11)**
- C010, C019, C024, C025, C030: a person reads and sends each 7-day reminder. Nothing is sent by the tool.
- C001: the final notice needs the Finance Manager's signature and a payment date set by her. It is unsigned and has a placeholder.

**Phone call**
- C009 Pocket Espresso Bar: highest stage is the 35-day phone call (INV-4196, 37 days). The Credit Controller calls the accounts contact. No letter was drafted.

**Credit hold (policy 4.1, 4.3, 11)**
- C001 Harbourline Hotels Group: INV-4141 is 72 days overdue, past the 60-day trigger. The Credit Controller proposes a hold and the Finance Manager approves it. The limit is 25,000, so the Owner is told the same day. No hold is approved or applied.

**Decisions and gaps in the data**
- **C004 Brickyard Bistro included against the answer key.** The README answer key lists eight customers; the brief says to show disputed invoices and the README checklist says the disputed invoice is marked "in dispute" on its statement. C004 has a statement (INV-4199 in dispute, 1,084.06, plus a not-yet-due invoice) and no reminder. Remove its file if the answer key is to be followed strictly.
- **C005 Morning Tide Coffee:** only overdue invoice is 5 days late. Statement only, no reminder.
- **C025 Fig & Honey Patisserie:** INV-4245 is 2 days overdue and is left out of the reminder; INV-4234 (8 days) is in it.
- **No customer reaches the 21-day stage as its highest.** Invoices at 21 to 34 days on C001 (INV-4207, 29 days) and C009 (INV-4206, 29 days) are covered by their higher stage and are not given a second reminder.
- **Payments and credits:** none in the supplied data, so none are shown. The figures file has a separate "Total unallocated" of 2,413.22 that is not tied to any customer. A person should check whether any of it belongs to a customer in this pack before statements go out.
- **Source files:** read from copies of figures.csv, customers.csv and the policy. Their exact repository paths could not be verified from here. The figures total (36,878.25) and the eight non-disputed overdue customers' total (17,765.64) agree with the README answer key. If your step 04 figures did not pass their checks, the README says to use `step-05-behind-the-screen/start/figures.csv` and note it in NOTES.md.
- **Overnight run:** not run unattended, because the cloud route is not available on the free plan.

## Completion note

- **Completed:** 12 December 2026, 10:16 (Karachi time).
- **Files read:** brief.md (section 6 revised to say no approved template exists); figures.csv; customers.csv; credit-and-collections-policy.md; README.md for step 07 (answer key and checklist).
- **Not sure of:** the template position, the C004 decision, who the 2,413.22 unallocated money belongs to, and the repository paths of the source files.
- **Execution boundary:** draft only. No email or letter sent, no customer contacted, no hold proposed or applied, no payment action, no source record changed, nothing committed or pushed.
