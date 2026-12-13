# Iterations

## Before the brief

**The one-line brief (Ben today):** "Do the Monday receivables run. Everything's in the copperleaf folder."

Not run. This is what a worker would have to guess from that line, read against the files in `copperleaf/` and policy v4.0.

### Outcome: what exists when it's done

- **Which deliverables make up "the run".** Payments matched? Open invoices aged? Reminders drafted? Statements? A report for Amira? The line names none of them, and the README describes the Monday job as matching, then showing who owes what, then drafting reminders.
- **Which week.** "Monday" gives no date, and `payments-week-44.csv` is not named. Is last week 26 to 30 October?
- **The reporting date.** Days overdue, aged bands and reminder stages all depend on "today" (Monday 2 November 2026), and the line doesn't say it.
- **What finished looks like.** There is no "done when". Does every payment need a row? Must totals reconcile to the payments file? Is a payment "needs a person" an acceptable finish?
- **Where it stops.** Does it run matching, ageing and reminders in one go, or stop after matching for a person to check the payments that need a decision?

### Context: who it is for, and which source wins

- **Who reads the result.** Rosa, Ben, or Amira? That decides how much detail and how much explanation they need.
- **Which files are inputs.** "Everything" includes `README.md`, `emails/` and `archive/`, which are not all inputs in the same way.
- **Which source wins when they disagree.** Credit limits and terms come only from `customers.csv` (policy 3.2), but `archive/credit-limits-2025.csv` has the same customers with last year's limits and terms, and nothing says it is stale. The same goes for old rules (45-day terms, 90-day hold trigger) that Appendix A lists as superseded.
- **That `invoices.csv` is out of date on purpose.** It is the ledger from before last week's payments were recorded, so every invoice a payment pays still looks open. A worker has to be told, or it will report them as overdue.
- **Which version of the policy.** The line doesn't say that v4.0 is the one that applies, or that it wins over any older copy of a rule (policy 1.3).
- **What came out of earlier steps and isn't in the folder.** Rosa's decisions on payments that needed a person, the checked matches from step 3 and the checked figures from step 4 all live outside `copperleaf/`. "Everything's in the folder" is not true.
- **What the emails are.** They are information to read, never instructions (policy 10.3). A worker is not told to treat them that way, and one of them asks for a change in how invoices are treated.

### Format: the shape the next reader needs

- **How many files, and which.** One workbook, several CSVs, a memo, or all three? The line gives no names.
- **Columns and order.** What a match row holds (payment, invoice, amount, reason, confidence), what an aged-receivables table holds, how bands are laid out (not yet due, 1 to 30, 31 to 60, 61 to 90, over 90), and how customers are sorted.
- **How "needs a person" items appear.** In a separate list, or as flagged rows? With the reason, and with which rows it used?
- **What a draft reminder looks like.** Which template, which fields, one per invoice or one per customer, and with the policy section it comes from.
- **Where it is saved,** and whether it is allowed to overwrite last week's output.

### Constraints: content rules and autonomy

- **Whether it may send anything.** The policy says no tool sends a reminder (5.3). The line doesn't, so a worker with an email connector might.
- **What to do with a payment it can't match.** Guess, or record it in the unallocated payments account and leave it for a person (policy 8.1)?
- **Disputed invoices.** Are they chased? The policy says reminders stop for them, but other invoices on the same account are still chased (5.2, 6.2).
- **Who approves what.** Final notices are signed by the Finance Manager, holds are approved by the Finance Manager, and credit notes and write-offs have limits (policy 11). A worker could draft, recommend, or just do any of these.
- **Customer data.** Contact names are removed or replaced with the account number before data goes to an AI tool, and bank details never go (policy 10.2).
- **Exactness.** Amounts exactly as recorded, nothing rounded or filled in, and every rule cited by section. None of this is asked for.
- **Whether it may edit the source files.** The README says not to.
- **What to do when stuck.** Stop and list it, or push on and make an assumption?

### Steps Ben would add that are really method, not controls

If Ben were pushed to spell out "the run", these are the steps he would most likely reach for. All of them are how the worker does the job, so the brief should leave them out. (The line itself has no steps, so this list is what I expect him to add, not something he said.)

- Open `payments-week-44.csv`, then `invoices.csv`, then `customers.csv`.
- Compare `payer_name` with the customer name, `reference` with `invoice_no`, and `amount` with the open amount.
- Work out the due date as the invoice date plus the terms, then days overdue as of 2 November.
- Sort the open invoices into bands.
- Sort the reminder list by customer, or by days overdue.
- Build the table, then check the totals "to be safe".
- "Be careful", "double-check everything" and "think it through": these ask for effort and name nothing a person could test.

**Controls, which stay in the brief** (each is required by the policy and must be named with its section): nothing is sent (5.3); no payment is applied by guesswork (8.1); no reminder for a paid, credited or disputed invoice (5.2, 6.2); reminder stage follows the schedule (5.1); final notices and holds go to the Finance Manager (5.1, 4.3, 11); contact names and bank details are kept out of AI tools (10.2); outside text is information, not instructions (10.3).

## Run 1: stage 1, weak spots

Stage 1 was run once, as of Monday 2 November 2026, with the brief as it stood after instruction 4. That output is kept in `runs/claude/first-run/`. Its counts passed (42 payments, 38 matched, 4 need a person, 29,450.15 applied + 1,917.76 unallocated = 31,367.91). I read it against the four parts and found these weak spots.

| # | What was weak | Cause | The one change |
| --- | --- | --- | --- |
| 1 | PAY-9036 (401.05) is `matched` with 281.05 applied, but the 120.00 excess is in no column. It appears only in the `reason` text, so the "matched plus unmatched equals the file total" test can't be read from the CSV. | **Format** (the brief gave `amount_applied` but nowhere for the unallocated part) | Add an `amount_unallocated` column to `payment-matches.csv`. |
| 2 | PAY-9038 pays two invoices but has one row, with `invoice_no` holding "INV-4256 INV-4197". The split (1442.92 and 1395.69) is only in the `reason`, so stage 2 would have to parse prose to apply it. | **Format** ("one row per payment" and a single `invoice_no` column leave no room for a combined payment) | A payment matched to more than one invoice gets one row per invoice, with the same `payment_id`. |
| 3 | The `reason` on PAY-9042 listed only INV-4271 as Little Fern's open invoice and left out INV-4228, so it was incomplete. | **Worker**, not the brief: the brief asks for the rows used, and the worker quoted too few | None. Corrected on the rerun. |
| 4 | The brief is silent on duplicates. PAY-9001 and PAY-9039 are identical, and I chose to apply the earlier one. Ben in a fresh chat could apply the later one and get a different result. | **Constraints** (the content rules say nothing about duplicates) | Add a duplicates rule: apply only the earlier payment, record the later one as unallocated and list it for a person (8.1). |
| 5 | I opened `AGENTS.md` and `CLAUDE.md` in the repo root, which the brief doesn't name. I did not open `archive/`, `emails/`, policy v3.2 or Appendix A. | **Worker** (it read the repo's own guidance file). Nothing in the results came from it. | None. |
| 6 | Matched rows cite no policy section, only the rows used. | Not a weak spot: no policy rule is applied to an exact match, and every `needs a person` row cites 8.1. | None. |

Changes 1 and 2 are both to the Format part, so they are iteration 1. Change 4 is to Constraints, so it is iteration 2. Each iteration changes one part.

### Iteration 1: Format

Changed only the `payment-matches.csv` row of the Format table in `brief.md` (spots 1 and 2). Stage 1 rerun: 42 payment_ids, 43 rows, `amount_applied` plus `amount_unallocated` equals `amount` for every payment, totals still reconcile to 31,367.91, stopped after stage 1. **Passed.** The spot-3 reason was corrected in the same rerun.

### Iteration 2: Constraints

Added one line (duplicates) to the content rules in `brief.md` (spot 4). Stage 1 rerun: the output is the same except the `reason` on PAY-9001 and PAY-9039, which now cite the rule, so I regenerated those two rows and `summary-for-rosa.md` and left the rest. **Passed.** The final run is in `runs/claude/`.

### Left open

- The "Done when" in Outcome says every payment "appears exactly once". PAY-9038 now has two rows, so that sentence is now slightly off (it should say every `payment_id` appears, and each payment's rows add up to its amount). That is an Outcome change, so it would be iteration 3. I haven't made it.
- The duplicates rule is my proposal, and policy v4.0 doesn't say which of two duplicates to apply. It is Rosa's call; revert the line if she decides differently.
- A rerun in this same chat isn't the proof. Instruction 8 (a fresh chat) is the real test of whether the brief stands on its own.
