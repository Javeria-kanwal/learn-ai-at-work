# Brief: overnight statement pack for Copperleaf's overdue customers

Step 05 of the bootcamp. You will do this job with nobody watching, so read this whole file first: it is your only instruction. The job's date is Monday 2 November 2026, the date Copperleaf's figures are as at.

## Outcome

For every Copperleaf customer with at least one invoice past its due date on Monday 2 November 2026, make:

1. a **statement** of the account, and
2. where section 5.1 of `copperleaf/policies/credit-and-collections-policy.md` calls for a written reminder, a **draft reminder** for the highest stage the account has reached,

so that Rosa (Finance Manager) can check and sign them in the morning. Everything is a draft: nothing is sent.

A customer whose only overdue invoice is disputed is still in the pack, because that invoice is past its due date. It gets a statement that shows the invoice as "in dispute", and no reminder (6.2).

## Context

**Use only these three files** for amounts, dates, limits, stages and customer details. Don't use anything else in `copperleaf/` (payments, emails, the archive, other credit-limit sheets), and don't use anything from memory.

- `step-02-three-deliverables/work/claude/figures.csv`: every open invoice with its customer name, invoice date, due date, amount open, days overdue at 2 November 2026 and age band. The age band "Disputed" marks a disputed invoice. Rows whose first column isn't "Invoice" are totals, not invoices.
- `copperleaf/customers.csv`: customer ID, exact name, credit limit, payment terms, account status and the accounts email address. Match customers to invoices by exact name. If a name matches nothing, or more than one row, don't guess: list it under "Needs a person".
- `copperleaf/policies/credit-and-collections-policy.md`: the rules below come from its sections 4, 5, 6, 10 and 11. If this brief and the policy differ, follow the policy and list the difference under "Needs a person".

**Stages (policy 5.1).** Days overdue are counted after the due date. Use the `days_overdue` column, and check it against `due_date` and 2 November 2026. A stage is reached when an invoice is at or past its day count.

| Stage (days overdue) | Action in 5.1 | Who | What the pack contains |
| --- | --- | --- | --- |
| 7 | Friendly reminder email | Credit Controller | a draft email |
| 21 | Second reminder, with a statement | Credit Controller | a draft second reminder that refers to the statement |
| 35 | Phone call to the accounts contact | Credit Controller | no letter: a short call note |
| 45 | Final notice | Finance Manager signs (5.1, 11) | a draft final notice for the Finance Manager to sign |
| 60 | Account placed on hold | Finance Manager approves (4.3, 11) | no letter: a hold proposal (see below) |

- An account's stage is the highest stage reached by any invoice **not in dispute**. If every such invoice is under 7 days overdue, there is no stage yet: statement only, no reminder.
- A written reminder is drafted only when the account's highest stage is 7, 21 or 45. At 35 write the call note, and at 60 the hold proposal. Don't write a letter at those two stages, because 5.1 doesn't call for one.
- A reminder lists the account's invoices that are 7 or more days overdue and not in dispute. Younger invoices appear on the statement only.
- Disputed invoices are never in a reminder and never decide the stage (5.2, 6.2). Other invoices on the same account are still chased (6.2).
- **Balance** = everything the customer owes, due or not yet due, disputed invoices included (policy, Appendix B).
- **Hold (4.1 to 4.3).** An account is proposed for a hold when any invoice is more than 60 days overdue, or its balance is more than 10 percent over its credit limit in `customers.csv` (3.2). The Credit Controller proposes and the Finance Manager approves. Where the credit limit is above 10,000 the Owner is told the same day. You only prepare the proposal. Check every account in the pack against both triggers.

## Format

Write only into `step-05-overnight-client-job/work/statement-pack/` (create it if it doesn't exist).

**One file per customer in the pack**, named `<customer_id>-<short-name>.md`. The short name is the first two words of the customer's name, ignoring a leading "The", in lowercase, joined by hyphens. An "&" is not a word: write it as "and" between the two words. Remove any other punctuation. For example `C006-olive-and-thyme.md`, `C003-copper-kettle.md`, `C026-corner-cup.md`.

Each file has the statement first, then the reminder or note below it:

```
# Statement of account: <customer name> (<customer_id>)
As at Monday 2 November 2026. Payment terms: <payment_terms_days> days from invoice date.

| Invoice | Invoice date | Due date | Amount open | Status |
| --- | --- | --- | --- | --- |
(one row per open invoice, oldest due date first)
Status is "Overdue, N days", "Not yet due" or "In dispute".

| | Amount |
| --- | --- |
| Overdue, not in dispute | |
| In dispute | |
| Not yet due | |
| **Balance** | |

This statement shows open invoices as at 2 November 2026. Payments received since, or not yet matched to an invoice, are not shown.

---

(below the line, one of:)
## DRAFT, NOT SENT: <first reminder | second reminder | final notice>
## Stage 35: phone call (no letter)
## PROPOSAL, NOT APPROVED: credit hold
(or nothing, if the account has no stage yet or its only overdue invoice is in dispute)
```

**The statement** is the part a customer could see, so it holds no internal notes. Amounts have two decimals and thousands separators (2,852.39) and no currency symbol, because the files show none.

**The draft reminder** begins with an internal block, set off as a blockquote headed "Internal, delete before sending". It says which stage the reminder follows and why (the oldest qualifying invoice and its days overdue), the policy section (5.1), who sends or signs it (the role in the table above), and that it must be checked against the ledger before sending (5.2). Then the message itself:

- To: "Accounts team, <customer name>", with the accounts email from `customers.csv`. Open with "Dear Accounts team". Never write a person's name (10.2).
- A subject line, then a short message: the invoices it chases (number, due date, amount, days overdue), their total, a request to arrange payment, and a request to tell us the payment date and amount if it has already been paid, or to get in touch if something looks wrong.
- Stage 7: friendly and brief. Stage 21: firmer, and says the statement of the account is attached. Stage 45: a final notice. Say that it is the final notice, and leave "[payment date: Finance Manager to confirm]" where a date is needed.
- Sign-off for stages 7 and 21: "Credit Controller, Copperleaf Supply". For stage 45: "Finance Manager, Copperleaf Supply", with "[signature]" above it.
- Write nothing about invoices in dispute. Don't invent a deadline, fee, interest, consequence, hold warning, bank detail, payment link, phone number or date that the three files don't give.

**The call note (stage 35)** says, in two or three lines, that the Credit Controller phones the customer's accounts contact (5.1), and which invoices are overdue and by how many days. No name or phone number: the files have none to use.

**The hold proposal (stage 60, or a balance over the limit)** is internal. It says the hold is proposed by the Credit Controller and needs the Finance Manager's approval (4.3, 11). It gives the cause (4.1) with the invoice and days overdue, or the balance and the limit. It says whether the Owner must be told the same day (limit above 10,000), what a hold does (4.2: no new orders delivered on credit) and who may lift it (4.4). It is a proposal, not a decision.

**`index.md`**, in the same folder: one table of every customer in the pack, in customer ID order.

| Customer ID | Customer | Balance | Stage | Reminder | File |
| --- | --- | --- | --- | --- | --- |

"Stage" gives the stage and its section, for example "21: second reminder (5.1)", "None: oldest undisputed invoice 5 days overdue" or "None: only overdue invoice in dispute (6.2)". "Reminder" says what the file holds below the statement: a draft email, letter or final notice, a call note, a hold proposal, or none.

Under the table, add a **reconciliation**: for each of the age bands "1-30", "31-60", "61-90", "Over 90" and "Disputed", the pack's total overdue amount next to the band total in `figures.csv`. They must match, because every overdue invoice belongs to a customer in the pack. Say so if they don't.

Then a heading **Needs a person**. It always lists these two points:

1. No approved reminder templates were among the files (5.2 says reminders are drafted from approved templates), so the wording is yours. Rosa should compare it with the real templates.
2. Payments and credits aren't in the three files, and `figures.csv` gives only a total for unallocated payments, not whose they are. Every account needs checking against the ledger before anything is sent (5.2).

It also lists, one point each, anything that doesn't fit the policy and any decision that belongs to a person, for example:

- a hold proposed for an account (4.3). For an account at stage 60, also say that it passed stage 45 and the Finance Manager decides whether a final notice goes as well;
- an account status other than "Active" in `customers.csv` (say what it is; don't act on it);
- an invoice at exactly 60 days overdue (5.1 says 60, 4.1 says more than 60);
- a disputed invoice more than 60 days overdue;
- a `days_overdue` that disagrees with its dates, an unmatched customer name, or any case you can't settle from the three files and the policy.

For each point say what, which customer or invoice, why, and the policy section. If there is nothing more, write "Nothing else."

## Constraints

- **Draft only.** Send nothing and contact nobody: no email, message or call, and no connector or other tool that reaches a customer or an outside system.
- **Use only the three files** named above.
- **No personal details.** Leave out contact names (10.2): address every letter to the customer's accounts team. Never include phone numbers or bank details (10.1), and never invent any.
- **Don't guess.** If something doesn't fit the policy or the files, write it under "Needs a person" in `index.md` and don't decide it.
- **Change no file outside `step-05-overnight-client-job/work/statement-pack/`.** That means no README.md, nothing in `copperleaf/`, and no other step's files.
- **Mark every draft.** Every reminder carries the words "DRAFT, NOT SENT", and every hold proposal says it is not approved.

## Before you finish

Work through this list, and fix anything that fails or list it under "Needs a person":

1. Every customer with an invoice past its due date has a file and no one else does. `index.md` lists them all, and every file name in it exists.
2. Every balance and total was added from the rows, then added again, and the reconciliation holds.
3. Every stage follows from the oldest invoice not in dispute and the 5.1 table. No reminder lists an invoice under 7 days overdue or in dispute.
4. No letter is addressed to a person, and no file contains a phone number or a bank detail.
5. Nothing outside `statement-pack/` was changed.
