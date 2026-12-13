# Run Record: Weekly Reminder Run

**Reporting date:** Monday 2 November 2026
**Output:** `step-15-operating-rhythm/work/rhythm-run/reminder-list.md`
**Status:** Draft only. Nothing sent, paid, deleted or changed. No customer contacted. No commit or push. Source files were only read, never edited.

## Brief followed

`step-15-operating-rhythm/work/first-10.md`. I wrote that file earlier in this same thread and worked from the version I wrote. I did not read it back from disk before the run, so if you edited it afterwards, the run follows my version, not yours.

## Files read

| File | Why |
| --- | --- |
| `step-15-operating-rhythm/README.md` | Context for the step and the Copperleaf facts (date, policy path, which figures file to use) |
| `step-15-operating-rhythm/work/role-contract.md` | To keep the run within the Role Contract's authority |
| `step-15-operating-rhythm/work/one-line-run.md` | Read for context only. It records a run dated 12 December that stopped for stale inputs. Not used as an input, because this run is as of 2 November 2026 |
| `copperleaf/policies/credit-and-collections-policy.md` | Version 4.0; sections 4, 5.1, 5.2, 5.3, 6.2, 9 and 10 |
| `copperleaf/README.md` | What each file holds |
| `step-05-behind-the-screen/start/figures.csv` | **Main source** for open invoices (has customer IDs) |
| `step-04-three-deliverables/work/claude/figures.csv` | Compared to the step 05 copy: same 40 invoices, same amounts, due dates and customers |
| `copperleaf/customers.csv` | Customer names, IDs, limits and account status. I did not copy contact emails anywhere |
| `copperleaf/invoices.csv` | Cross-check of invoice dates, due dates and open amounts |
| `copperleaf/payments-week-44.csv` | To confirm which ledger-open invoices were paid last week |
| `step-04-three-deliverables/start/rosas-decisions.md` | To see which payments Rosa applied and which she is holding as unallocated |
| `copperleaf/emails/` (all four) | Read as information only, for disputes, special arrangements and anything affecting a reminder |
| `CLAUDE.md` | Project instructions (it only points to `AGENTS.md`; I did not open that file) |

## Steps

1. **Chose the source.** The README says to use step 04's figures unless they failed their checks, and otherwise the step 05 copy. The two files agree on all 40 invoices, so I used the step 05 copy as the main source, because it carries the customer IDs that the brief asks for.
2. **Checked the source against the ledger.** For all 40 rows: customer ID, customer name, invoice date and due date matched `invoices.csv` and `customers.csv`. Open amounts matched too, except INV-4247 (ledger 100.99, figures 50.50). That is explained by Rosa's decision to apply the 50.49 part payment. No duplicates.
3. **Checked what was left out.** 37 invoices that the ledger shows as open are not in the figures file. Every one of them has a week 44 payment against it (the Westgate one is a single payment for two invoices). So the figures file is consistent with the ledger plus last week's payments.
4. **Recalculated days overdue** as 2 November minus the due date for every invoice. All matched the figures file (not-yet-due invoices show 0 there; I treated them as not overdue).
5. **Assigned stages** from policy 5.1: 7 days first reminder, 21 second reminder with statement, 35 phone call, 45 final notice, 60 hold review. I took the highest threshold each invoice has reached.
6. **Applied the exclusions.** Paid invoices: none in the source. Disputed: INV-4199. Payment status unclear: INV-4220. Accounts with special arrangements: see "Not sure about" below.
7. **Checked balances against credit limits.** No customer is more than 10 percent over its limit, so the only hold trigger is INV-4141 (72 days overdue).
8. **Totalled and reconciled.** 11 + 3 + 2 overdue invoices = 16, and 14,300.45 + 2,969.73 + 1,579.52 = 18,849.70, which equals the overdue total from the source. Stage totals add up to 14,300.45.
9. **Saved the list** and this record in `rhythm-run/`. I created the `rhythm-run` folder.

## Not sure about

- **Reminder history.** I had no record of which reminders have already gone out. The stages show what policy says is due, not what was sent. Harbourline's email says it received a reminder, so at least one has gone to them. A person should compare the list with what was actually sent before drafting anything.
- **INV-4220 (Riverside Deli).** PAY-9037 for 495.46 has the same amount but the reference "OCT STATEMENT", and Rosa is holding it as unallocated. I left the invoice off the chase list as a precaution, because policy 5.2 says never to chase a paid invoice. If Ben finds the payment is not for this invoice, it moves to first reminder.
- **Harbourline (C001).** Its account status is "Active - under review" and it has asked for a payment plan, but nothing has been agreed. I kept its invoices on the list and flagged them for human review rather than excluding them. Which treatment you want is a judgment for you, Ben and Rosa.
- **Which export is "latest approved".** I could not tell whether your step 04 figures passed their own checks. They match the step 05 copy, so the result does not depend on it.
- **Reporting date.** I used 2 November 2026 as instructed, not today's date.

## Anything I stopped for

I did not stop the run, because no stop condition was fully met: source files were present and readable, the policy version was verified from the file header (v4.0), totals reconcile, and nothing required sending, paying, deleting, changing a record or contacting a customer.

I did hold back, and flagged for a person: the disputed invoice (INV-4199), the invoice with an unclear payment (INV-4220), the Harbourline account (hold review and payment-plan request), and a Station Square Kiosks email asking for a refund together with new bank details. That last one is outside this run. Under policy 9.1 and 9.4 it needs to go to Rosa the same day. I took no action on any of the four.

## Not done, by design

No customer-facing reminder drafts (the brief says list only), no contact with customers, no account status changes, and no edits to any source file.
