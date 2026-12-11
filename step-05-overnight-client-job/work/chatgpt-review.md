# Review of the overnight statement pack, Copperleaf Supply

Reviewed on Friday 11 December 2026. The pack's as-at date is Monday 2 November 2026.
Checked against `figures.csv`, `customers.csv` and the Credit and Collections Policy v4.0 (sections 5.1, 5.2, 6.2, 10.2).
Line numbers refer to each customer's .md file. Nothing was sent, emailed, paid or deleted, and no letter was rewritten.

The brief mentioned three draft letters, but the pack holds five draft emails: C010, C019, C024, C025 and C030.

## Part 1: The five draft letters

### What checks out
- Every invoice number, due date, amount open and total matches `figures.csv`. For example, C019's 3,037.99 + 941.00 = 3,978.99 agrees with the file.
- Each letter's days overdue agrees with its due date as at 2 November, and each is a stage 7 reminder (5.1).
- None of the five letters includes a disputed invoice (6.2). The only disputed invoice, INV-4199 for Brickyard Bistro, is correctly left out.
- Section 10.2 passes. The letters are addressed to "Accounts team" and contain no contact names, phone numbers or bank details.

### Problems affecting all five letters
1. **The letters are about six weeks out of date.** Every figure is as at 2 November, but today is 11 December. The "days overdue" lines are now wrong, and by 5.1 most of these accounts have moved on from stage 7.
   - Riverside Deli (C010), line 35: 17 days is now 56.
   - Westgate College (C019), lines 35-36: 15 and 9 days are now 54 and 48.
   - Maple Court (C024), line 34: 16 days is now 55.
   - Fig & Honey (C025), line 35: 8 days is now 47.
   - Seven Bridges (C030), line 33: 19 days is now 58.
   - By the same arithmetic, the oldest invoice on each account is now past the 45-day final-notice stage, and Seven Bridges is two days from the 60-day hold. A stage 7 "friendly reminder" would be the wrong action.
   - Invoices not yet due on 2 November have since fallen due, so totals are probably understated too.
   - Confirm whether the 2 November date was intended. If not, the pack needs re-running on a current ledger before anyone signs.
2. **The section 5.2 ledger check hasn't been done.** The statements say payments received since, or not yet matched, aren't shown, and `figures.csv` has 2,413.22 of unallocated payments that aren't tied to any customer. That money could belong to any of these accounts.
   - Lines affected: C010 35 and 37; C019 35-36 and 38; C024 34 and 36; C025 35 and 37; C030 33 and 35.
3. **The wording isn't from approved templates (5.2).** `index.md` says no templates were available, so the text is the job's own. Rosa should compare it with the real templates.
4. **The internal "delete before sending" box sits in the same file as the letter.** It must come out before sending.
   - Lines 23-26 for C010, C019 and C025; lines 22-25 for C024; lines 21-24 for C030.

### Problem specific to one letter
- **Fig & Honey (C025), line 37:** the letter's "Total overdue: 187.61" doesn't match the statement's overdue figure of 708.88 on line 12. INV-4245 (521.27) was only 2 days overdue on 2 November, so leaving it out was correct then. It was due 31 October, so it is now 41 days overdue and would need to be in any letter sent today.

## Part 2: The non-letter files

### C001 Harbourline Hotels Group (hold proposal)
- **Passes:**
  - All five invoices match `figures.csv`, and they sum to the 10,211.79 balance on line 17.
  - The 25,000 limit on line 28 matches `customers.csv`.
  - INV-4141 at 72 days is over the 60-day trigger, and the hold rule applies the current 60 days, not the superseded 90 (4.1, Appendix A).
  - The proposal is correctly framed as needing the Finance Manager's approval (4.3).
- **Line 29:** "Owner told the same day? Yes" reads as if the Owner has already been told. Section 4.3 ties that notice to the hold being placed, and nothing has been approved. This should read as a step to take once Rosa approves.
- **Line 27:** the cause is stale. By 11 December INV-4141 is about 111 days overdue, and INV-4161, INV-4193 and INV-4207 have also passed 60 days (about 97, 77 and 68). The hold case is stronger, but the note names only one invoice.
- **Line 32:** the 5.2 ledger check is still outstanding, and the 2,413.22 of unallocated payments could include Harbourline money.

### C004 Brickyard Bistro (no letter)
- **Passes:** INV-4199 (1,084.06) and INV-4283 (796.19) match, and the 1,880.25 balance is correct. Sending no reminder for the disputed invoice is right (6.2), and the dispute shows on line 12.
- **Stale, line 13:** INV-4283 was not yet due on 2 November. It fell due on 27 November, so it is about 14 days overdue today. A stage 7 reminder is now due for it, as the dispute doesn't cover it (6.2).
- **Line 12:** I can't tell from the pack whether the dispute is still open. If it has settled, INV-4199 is chased again.

### C005 Morning Tide Coffee (no letter)
- **Passes:** all four invoices match, not-yet-due sums to 1,337.17, and the 1,539.89 balance is correct. At 5 days overdue, no reminder was right on 2 November.
- **Stale, lines 6-9:** "no action" is wrong today.
  - INV-4237 is about 44 days overdue. That is past the stage 35 phone call and one day short of the 45-day final notice.
  - INV-4269 is about 23 days overdue and needs the second reminder with a statement (stage 21).
  - INV-4274 is about 20 days overdue and INV-4286 about 12, so both are at stage 7.

### C009 Pocket Espresso Bar (call note)
- **Passes:** 210.07 and 129.15 match, the 339.22 total is correct, and 37 days overdue is rightly stage 35. The note has no contact name, phone number or bank details (10.2).
- **Stale, lines 22-23:** INV-4196 is about 76 days overdue and INV-4206 about 68. Both are over the 60-day hold trigger (4.1). Today a hold proposal is needed, not a phone call.

### index.md
- The balances match the statements, and the reconciliation figures re-add correctly: 12,441.91 for 1-30 and 3,908.97 for 31-60.
- Its "none" action for Brickyard Bistro and Morning Tide is what goes stale today.

## Root issue
If 2 November isn't the intended as-at date, the whole pack needs re-running on a current ledger before anyone acts on it. If it is intended, treat all the stage calls above as correct only for that date.
