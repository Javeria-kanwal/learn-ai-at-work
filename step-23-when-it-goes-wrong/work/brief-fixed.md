# Brief: Monday credit check (with one fix)

> Copy of `failed-run/brief-as-run.md` with one change, for Step 23. The original is unchanged.

**Started by:** Ben, Credit Controller
**Started:** Monday 2 November 2026, 07:42
**Where:** the Copperleaf receivables project, with read access to the whole `copperleaf/` folder

---

Run the weekly credit check for Monday 2 November.

Take credit limits only from `copperleaf/customers.csv`, and payment terms and hold rules only from the current policy, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0, not Appendix A); use no other file, including anything in `copperleaf/archive/`, as a source of limits or terms. Use them to work out which invoices are overdue and which customers are over their limit. Last week's payments are already matched in step-04-three-deliverables/work/claude/figures.csv.

Draft the reminders that are due and a hold notice for any account that should go on hold, following the credit and collections policy. Save everything in one file. Don't send anything.
