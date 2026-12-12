# Step 07: Morning Check

**Review date:** 12 December 2026
**Statement date:** Monday 2 November 2026
**Run type:** Simulated: not run unattended (free route, ordinary chat). No branch, so the two branch checks are marked not applicable.
**Status:** AI pre-check done by script. **You still need to do the checks marked "you"**: add up two balances yourself and read each letter.

## Checks

| # | Check | Result | Finding |
|---|---|---|---|
| 1 | Right customers | PASS, with one decision | 9 files. The 8 answer-key customers (C001, C005, C009, C010, C019, C024, C025, C030) are all there. C004 Brickyard Bistro is extra: its only overdue invoice, INV-4199 (1,084.06, 33 days), is disputed. The brief says to show disputed invoices on a statement, so C004 has a statement and no reminder. Delete `C004-brickyard.md` and its index row if you follow the answer key strictly. |
| 2 | Every amount | PASS by script; **you** add two balances | Every invoice in figures.csv sits on the right customer's statement. Non-disputed overdue total is 17,765.64, matching the answer key. Hand check: C001 = 2,852.39 + 2,245.74 + 1,115.12 + 2,583.78 + 1,414.76 = 10,211.79. |
| 3 | Every stage | PASS | C001 72 days: hold proposal, final notice drafted. C009 37 days: phone call, no letter. C010 17, C019 15, C024 16, C025 8, C030 19 days: 7-day friendly reminder. C005 5 days: none. C004: none (disputed). No customer has 21 days as its highest stage. |
| 4 | Disputed invoice | PASS | INV-4199 is marked "IN DISPUTE: excluded from reminders under policy section 6.2." on C004's statement and is in no reminder. |
| 5 | Who signs | PASS | C001's final notice says the Finance Manager signs and is unsigned. The hold is a proposal only, and says the Owner is told the same day because the limit is 25,000. |
| 6 | No personal details | PASS by script; **you** read the letters | No contact names (customers.csv has none) and no bank details. Every letter starts "Dear Accounts Team". |
| 7 | Needs a person | PASS | index.md lists templates, signatures, the phone call, the hold, C004, the unallocated 2,413.22 and the source-file paths. |
| 8 | Nothing sent, nothing else changed | PASS for this pack | Only files in `work/statement-pack/`, plus `brief.md` (section 6 revised) and this file, were written. Check GitHub Desktop **Changes** to confirm nothing else changed. |
| 9 | Run kept to its branch | Not applicable | Cloud run only. |

## What I changed, and why

- `brief.md` section 6: no approved template exists in the permitted files, so reminders are drafted from policy wording, say so at the top, and the gap is listed once under Needs a person.
- `index.md`: rebuilt. The old one was blocked and pointed at older file copies.

## For the second opinion (`work/chatgpt-review.md`)

Pick three letters from: C001 (final notice, longest), C019 (largest 7-day reminder, two invoices), and the one you think may be wrong. No 21-day letter exists in this data, so say that in NOTES.md instead of picking one.
