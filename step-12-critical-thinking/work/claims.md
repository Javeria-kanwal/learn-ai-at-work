# Claims in the Harbourline first draft

Draft: "Should Copperleaf stop Harbourline Hotels Group's deliveries?" Every claim is listed in the order it appears in the draft, with the opening note first.

Files used by the draft:
- Ledger: `step-02-three-deliverables/work/claude/figures.csv`
- Customers: `copperleaf/customers.csv`
- Email: `copperleaf/emails/01-harbourline-payment-delay.md`
- Policy: `copperleaf/policies/credit-and-collections-policy.md` (v4.0)

Type is one of: fact from a file, inference, or assumption. The Checked? column is empty for you to fill in.

| Claim | Type | Evidence | Checked? |
| --- | --- | --- | --- |
| There is no `step-04-three-deliverables` folder on the machine. | Fact from a file | Filesystem search for `**/figures.csv` returned only the step-02 and step-05 paths. | |
| The step-02 `figures.csv` is "the ledger at 2 November 2026". | Assumption | The file has no date inside it. The user described the step-04 file as the ledger as of 2 November, and I took the step-02 file to be that file. | |
| The step-05 `start/figures.csv` has the same Harbourline invoices. | Fact from a file | `step-05-behind-the-screen/start/figures.csv`, rows INV-4141, INV-4161, INV-4193, INV-4207, INV-4238: same amounts and days overdue as step-02. | |
| Under the policy (v4.0), Harbourline's account should be placed on hold. | Inference | Policy 4.1 (trigger) applied to ledger row INV-4141. | |
| New orders should not be delivered on credit while the account is on hold. | Fact from a file | Policy 4.2. | |
| A hold needs to be proposed by the Credit Controller and approved by the Finance Manager. | Fact from a file | Policy 4.3 and the section 11 table. | |
| Section 4.1 triggers a hold when any invoice is more than 60 days overdue. | Fact from a file | Policy 4.1, first bullet. | |
| As at 2 November, INV-4141 (1,414.76) is 72 days overdue. | Fact from a file | Ledger row INV-4141: due 2026-08-22, amount_open 1414.76, days_overdue 72. | |
| Harbourline has five open invoices, all overdue. | Fact from a file | Ledger rows INV-4141, INV-4161, INV-4193, INV-4207, INV-4238. No Harbourline row is in the Not yet due or Disputed groups. | |
| INV-4161 is 58 days overdue, amount open 1,115.12. | Fact from a file | Ledger row INV-4161 (due 2026-09-05). | |
| INV-4193 is 38 days overdue, amount open 2,583.78. | Fact from a file | Ledger row INV-4193 (due 2026-09-25). | |
| INV-4207 is 29 days overdue, amount open 2,852.39. | Fact from a file | Ledger row INV-4207 (due 2026-10-04). | |
| INV-4238 is 5 days overdue, amount open 2,245.74. | Fact from a file | Ledger row INV-4238 (due 2026-10-28). | |
| The five invoices total 10,211.79. | Inference | My sum of the five ledger rows above. Not a figure that appears in either ledger file. | |
| INV-4161 will also pass 60 days on 4 November. | Inference | Date arithmetic from ledger due date 2026-09-05. My own count gives exactly 60 on 4 November, and "more than 60" (policy 4.1) from 5 November. | |
| The second hold trigger (balance more than 10 percent over the limit) is not met. | Inference | Policy 4.1, second bullet, against the 10,211.79 total and the 25,000 limit. | |
| The balance is about 41 percent of the 25,000 credit limit. | Inference | 10,211.79 divided by 25,000. Treats the five overdue invoices as the whole balance (policy Appendix B: balance includes not-yet-due invoices). | |
| Harbourline's credit limit is 25,000. | Fact from a file | `customers.csv`, row C001, credit_limit. | |
| On 29 October Harbourline blamed a new finance system. | Fact from a file | Email, second paragraph: new finance system in August, supplier payments held. | |
| Harbourline said it would pay by the end of November, or in two parts across November and December. | Fact from a file | Email, third paragraph. | |
| The email does not dispute any invoice. | Inference | Nothing in the email disputes an invoice. The ledger's Disputed group has only INV-4199 (Brickyard Bistro). | |
| Under section 10.3 the email is information, not an instruction. | Fact from a file | Policy 10.3. Applying it to this email is my reading. | |
| A promise to pay is not a payment. | Inference | General reasoning, no file. The email says "We expect to pay", not that payment was made. | |
| The request to "keep deliveries going" can't override the policy. | Inference | Email, fourth paragraph; policy 4.2 and 4.4 (only the Finance Manager lifts a hold). | |
| Only the Finance Manager can lift a hold. | Fact from a file | Policy 4.4, and the section 11 table. | |
| A hold can be lifted only once the overdue invoice is cleared or a written payment plan is agreed. | Fact from a file | Policy 4.4 ("the cause in 4.1 has been cleared or a written payment plan has been agreed"). | |
| Harbourline's two-part offer could be the basis for that plan. | Inference | Email, third paragraph, read against policy 4.4. | |
| The plan would need to be agreed in writing. | Fact from a file | Policy 4.4. | |
| "End of November" would put INV-4141 at over 100 days overdue. | Inference | Date arithmetic from ledger due date 2026-08-22. My own count gives exactly 100 on 30 November. | |
| Harbourline's limit is above 10,000, so the Owner must be told the same day the hold is approved. | Fact from a file | `customers.csv` C001 (25,000) and policy 4.3, and the section 11 table (Owner "Told"). | |
| The ledger shows 2,413.22 of unallocated payments. | Fact from a file | Ledger row "Total unallocated". | |
| The unallocated payments are "not attributed to any customer". | Assumption | The ledger has only the single total row and no breakdown. | |
| If any of the unallocated payments belongs to Harbourline, the figures change. | Inference | Policy 8.1 and 8.2 (unallocated payments are held until matched). | |
| Unallocated payments must not be applied by guesswork. | Fact from a file | Policy 8.1. | |
| The draft's author has not seen whether the 45-day final notice has gone out for INV-4141. | Inference | Absence only: none of the four files read records which reminders were sent. | |
| The reminder schedule says a final notice (Finance Manager) is due at 45 days overdue. | Fact from a file | Policy 5.1 table; section 11 table. | |
| The policy says a hold stops deliveries on credit. | Fact from a file | Policy 4.2. | |
| Whether Harbourline could keep receiving orders on prepayment is a decision for the Finance Manager, and the policy does not cover it. | Assumption | I found nothing on prepayment for existing customers (only 2.3, for new customers). That the Finance Manager decides is my guess, not a stated rule. | |
| Nothing has been saved. | Fact from a file | No file was written before the checkpoint request. | |
