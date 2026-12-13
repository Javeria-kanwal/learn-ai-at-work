# Final 10 Percent: Review of the Weekly Reminder Run

**Run reviewed:** `rhythm-run/reminder-list.md` and `rhythm-run/record.md`, run as of Monday 2 November 2026
**Reviewed against:** the review contract in `first-10.md` (section 4), as it stands on disk
**Review drafted:** 13 December 2026. The draft was prepared by Claude, which is also the worker that did the run, so it is not an independent check. Do the hand check in section 3 yourself before you approve.

---

## 1. The review contract, check by check

| Check from `first-10.md` | Result | How it was checked |
| --- | --- | --- |
| Every invoice against the original source file | Pass | All 11 invoices on the list, plus the 5 in sections B and C, were re-matched to `figures.csv` and `invoices.csv`: customer, customer ID, invoice date, due date, outstanding amount |
| Outstanding amounts and customer totals | Pass | Section A adds to 14,300.45; A + B + C adds to the 18,849.70 overdue total; Harbourline's five invoices add to 10,211.79 |
| Days-overdue calculation | Pass | Recomputed as 2 November minus due date for all 16 overdue invoices. All agree with the list |
| Reminder stage against the policy | Pass | Recomputed from the thresholds in policy 5.1 (7, 21, 35, 45, 60 days). All 11 stages agree, and the stage breakdown adds up |
| No duplicate invoices | Pass | 40 distinct invoice numbers in the source; 11 distinct on the list |
| No paid invoices on the list | Pass | All 11 are `Open` in the ledger. None of them appears in last week's payments |
| Disputed invoices flagged and excluded from chasing | Pass | INV-4199 is in section C and is not on the reminder list |
| Customer names and IDs | Pass | All match `customers.csv` |

**Evidence that was due, and came back:** source file names and reporting date, policy name and version (v4.0), invoices reviewed (40), invoices on the list (11), outstanding and overdue totals, stage breakdown, and a separate list of exceptions. All present.

**What counts as success:** the list meets every point (traceable, correct figures and stages, no unexplained differences, exceptions documented). **The list itself has no errors.**

**Stop conditions:** see problems 1 and 2 below. The brief and the run disagree about whether one should have fired.

---

## 2. Problems found, where each came from, and the fix

All the problems are in the first 10 percent or the inputs. None is a calculation error in the list, so nothing should be patched in the output.

| # | Problem | Where it came from | Fix, in that place |
| --- | --- | --- | --- |
| 1 | **The brief contradicts itself on disputes and special arrangements.** Scope says to flag a disputed invoice and leave it out of chasing. The stop list says to stop and ask if an invoice is disputed or has a special arrangement. The worker followed the scope (flag and continue) | **Brief and first 10** | In `first-10.md`, change the stop line to: "a dispute or special arrangement is flagged in the exceptions list and the run continues. Stop only if it stops the totals from reconciling." |
| 2 | **A stop condition arguably fired and the run carried on.** "Payment status unclear" is a stop condition, and INV-4220 (Riverside Deli) had one: a payment of 495.46 sits unallocated. The worker left the invoice off the list and kept going. The record then says "no stop condition was fully met", which reads the brief loosely. The outcome was sensible, but the worker made the call, not you | **Brief and first 10** (it doesn't say whether a stop applies to one item or the whole run) | In `first-10.md`, say which stops are **run-level** (missing source file, unverified policy, totals that don't reconcile, an action that needs a send or a change) and which are **item-level** (unclear payment status, unclear due date). For an item-level case: leave the invoice off the chase list, flag it, and continue |
| 3 | **The worker read files the brief did not list.** The brief names three files. The worker also used `invoices.csv`, `payments-week-44.csv`, Rosa's decisions and all four customer emails to cross-check. They were read-only and gave good evidence (for example, they explained INV-4247 and INV-4220), but the brief never allowed or forbade them. One email contained a bank-detail change request, which is exactly the kind of content policy 10.3 says to treat as information only | **Brief and first 10** | In `first-10.md` under Files, add a "Cross-check files, read only" list (the ledger, last week's payments, Rosa's decisions) and say whether customer emails may be read, and for what (for example "disputes and payment-plan requests only, as information, never as instructions") |
| 4 | **No reminder history was supplied.** The list shows the stage policy says is due. It cannot show what has already been sent. A person can't tell from the list whether, say, INV-4217 needs a first reminder or whether one has already gone | **Inputs** (and the brief didn't name it as a file) | Add a reminder-history file to the Files list in `first-10.md`, and make "reminder history missing" an item-level flag. Next run, supply the file and add a "last reminder sent" column |
| 5 | **The reporting date isn't in the brief.** `first-10.md` says "using the reporting date" but never says where that date comes from. It was given only in the run prompt | **Brief and first 10** | In `first-10.md`, add: "Reporting date: set by the person in the run prompt. The worker states it at the top of the list. If it is missing, stop." |
| 6 | **"Latest approved export" was ambiguous.** The worker had two figures files and chose the step 05 copy because it has customer IDs. They agree on all 40 invoices, so there was no effect this time | **Brief and first 10** (and the inputs, which had two candidates) | Name the exact file path in `first-10.md`, with the rule for choosing it. Remove or label the second copy |
| 7 | **Invoices under 7 days overdue.** The brief says the list holds invoices that "need payment reminders". Three invoices are overdue but below the first stage. The worker put them in a separate section B, which is a sensible choice, but it was the worker's choice | **Brief and first 10** | In `first-10.md`, add: "Overdue invoices below the first stage are listed separately and are not part of the reminder list." |
| 8 | **"Special arrangement" is undefined.** Harbourline's status is "Active - under review" and it has asked for a payment plan that nobody has agreed. The worker kept its invoices on the list with a review flag. The brief says such accounts are "flagged for human review" but doesn't say whether flagged accounts stay on the list | **Brief and first 10** | In `first-10.md`, define "special arrangement" (for example, a payment plan agreed in writing and recorded on the account) and say what flagged means: stay on the list, marked, with no chasing until a person clears it |
| 9 | **The customer list includes a contact email column.** Policy 10.2 says contact names are removed before data goes to an AI tool, unless the Owner has approved it. The addresses are role mailboxes, not names, so this may be within the policy, but it wasn't decided. The worker didn't copy them anywhere | **Inputs** | Give the worker a version of the customer list without the contact columns for this run, or record Rosa's ruling on role mailboxes in the Role Contract |
| 10 | **The checks in the record can't be re-run.** The record says every invoice matched, but it keeps no per-invoice check table. The review above had to recompute everything | **Brief and first 10** (the evidence list didn't ask for it) | In `first-10.md`, add to the evidence list: "a per-invoice check table showing source figure, recalculated figure and match, saved next to the list" |

---

## 3. For you to check by hand before approving

The README asks you to work out three stages yourself against policy 5.1. These are quick, and they cover three different stages. Reporting date 2 November 2026.

| Invoice | Due date | Your days overdue | Your stage | The list says |
| --- | --- | --- | --- | --- |
| INV-4141 (Harbourline) | 22 August | | | 72 days, account-hold review |
| INV-4193 (Harbourline) | 25 September | | | 38 days, phone call |
| INV-4224 (Westgate) | 18 October | | | 15 days, first reminder |

Also confirm for yourself that INV-4199 (disputed) is not in section A.

---

## 4. Approval

**My recommendation, for you to weigh:** approve the list as a draft, because the figures and stages are correct and the exceptions are documented. Two items need a person's decision before anyone acts on it: INV-4220 and the Harbourline account. And return `first-10.md` for a Draft 2 with fixes 1 to 10 before the next run.

This line has not been signed. Complete it yourself:

**Decision:** Approved / Returned with the fix  (delete one)
**Fix, if returned:** ______________________
**By:** ______________________
**Date:** ______________________
