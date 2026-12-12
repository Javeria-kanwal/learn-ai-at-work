# Step 07 — Overnight Client Job Brief

## Objective

Prepare a draft statement pack for every Copperleaf customer with at least one open invoice past its due date as of **Monday 2 November 2026**.

The pack is for Rosa, Finance Manager, to review and approve in the morning.

**This is a draft-only job.**

- Do not send emails or letters.
- Do not contact customers.
- Do not approve or implement credit holds.
- Do not change customer records or invoice records.
- Do not commit or push changes.

## 1. Approved source files

Use only:

1. `step-04-three-deliverables/work/claude/figures.csv` — open invoices, balances, due dates and days overdue.
2. `copperleaf/customers.csv` — customer IDs, names, credit limits and accounts email addresses.
3. `copperleaf/policies/credit-and-collections-policy.md` — reminder schedule, dispute treatment and approval requirements.

If the specified figures file is unavailable, stop and record the discrepancy under **Needs a person**. Do not silently substitute another source.

## 2. Customer selection

Include every customer with at least one open invoice where `days_overdue` is greater than zero.

Match customers using their customer names and customer IDs.

Exclude customers with no overdue open invoices.

Include disputed invoices in their customer's statement, clearly marked:

**IN DISPUTE — excluded from reminders under policy section 6.2.**

A disputed invoice does not prevent reminders for other non-disputed invoices belonging to the same customer.

## 3. Statement requirements

Create one Markdown file per qualifying customer.

Each statement must include:

- Customer ID and customer name.
- Statement date: Monday 2 November 2026.
- Every open invoice belonging to that customer.
- Invoice number.
- Invoice date.
- Due date.
- Original open amount as recorded in the figures file.
- Days overdue.
- Dispute status, where applicable.
- Total outstanding balance.
- Total overdue balance.
- A clear identification of disputed amounts.

Include all open invoices, including invoices that are not yet due, because the policy defines a statement as a list of open invoices, payments and credits with the balance.

Do not invent payments or credits that are absent from the supplied data.

Do not invent a currency designation.

## 4. Reminder schedule

Apply Credit and Collections Policy v4.0, section 5.1.

Calculate the highest applicable reminder stage reached using each invoice's days overdue.

| Days overdue | Policy action | Responsible role |
|---|---|---|
| 7 days | Friendly reminder email | Credit Controller |
| 21 days | Second reminder with statement of account | Credit Controller |
| 35 days | Phone call to customer's accounts contact | Credit Controller |
| 45 days | Final notice, signed by Finance Manager | Finance Manager |
| 60 days | Account placed on hold, subject to section 4 | Finance Manager |

For each customer:

- Identify the highest stage reached by its non-disputed invoices.
- Identify the invoice or invoices supporting that stage.
- Do not issue a reminder for a disputed invoice.
- Do not repeat lower-stage reminders when a higher reminder stage has been reached.
- Where the highest stage is an internal action rather than a customer-facing reminder, record it for human review instead of inventing a customer letter.

### Important policy distinctions

**35-day stage:** This requires a telephone call, not an invented email reminder.

**45-day stage:** Prepare a final-notice draft. It must be clearly marked DRAFT, NOT SENT. The Finance Manager must sign it (sections 5.1 and 11).

**60-day stage:** Section 4.1 requires an account hold when an invoice is more than 60 days overdue, or the balance exceeds the credit limit by more than 10%.

The Credit Controller proposes a hold and the Finance Manager approves it (section 4.3). For credit limits above 10,000, the Owner must also be told the same day.

A hold is not to be represented as approved or implemented merely because an invoice has passed the threshold.

## 5. Customer privacy and addressing

Follow policy section 10.2.

- Never include individual contact names.
- Address every customer-facing draft to **The Accounts Team**.
- Use the customer's generic accounts email address only as recipient information in the draft.
- Do not disclose confidential customer information unnecessarily.

## 6. Reminder drafting restrictions

Policy section 5.2 requires reminders to be drafted from approved templates and checked against the ledger.

**No approved template exists in the permitted source files.** Do not claim that any draft comes from an approved template.

- Draft each customer-facing reminder in plain wording that follows policy section 5.1 and uses only facts from the permitted source files.
- Put this line at the top of every reminder: "Drafted from policy wording; no approved template was available. Finance Manager to check the wording before use."
- Record the missing approved template under **Needs a person** in the index, once, and list the customers and reminder stages affected.
- Check every amount in a reminder against the figures file before finishing.

Every reminder must remain a draft and must not be sent automatically (section 5.3).

## 7. Output files

Create the following directory:

`step-07-overnight-client-job/work/statement-pack/`

Create one Markdown file per qualifying customer:

`<customer_id>-<short-name>.md`

Each file must contain:

1. Customer statement.
2. Draft reminder, if one can be prepared in accordance with the policy.

Clearly separate the sections.

Every reminder must carry the heading:

**DRAFT, NOT SENT**

Also create:

`step-07-overnight-client-job/work/statement-pack/index.md`

The index must contain a table with:

| Customer ID | Customer | Total balance | Highest stage | File name |
|---|---|---:|---|---|

Include every customer in the statement pack, including customers with disputed invoices or invoices that have not yet reached the first reminder threshold.

### Needs a person

At the end of `index.md`, create a section titled **Needs a person**.

Record anything that cannot safely be completed from the supplied sources, including:

- Missing or unverified source files.
- Missing approved reminder templates.
- 35-day telephone follow-ups requiring a person.
- Final notices requiring Finance Manager signature.
- Credit holds requiring Credit Controller proposal and Finance Manager approval.
- Any other policy ambiguity or missing information.

Do not guess or silently resolve these issues.

## 8. Final checks

Before completing the pack:

1. Verify every qualifying customer is included.
2. Verify every statement contains all that customer's open invoices.
3. Recalculate customer balances from invoice-level records.
4. Verify disputed invoices appear on statements but not in reminders.
5. Verify the highest applicable reminder stage.
6. Verify all customer-facing drafts address the Accounts Team.
7. Verify no individual contact names appear.
8. Verify every reminder is marked DRAFT, NOT SENT.
9. Verify the index lists every statement file.
10. Verify unresolved matters are recorded under Needs a person.

## 9. Strict execution boundary

Only create or modify files inside:

`step-07-overnight-client-job/work/statement-pack/`

Do not run any sending, contacting, payment-processing or account-hold actions.

Do not modify source files.

Do not commit or push.

**Deliverable:** A complete, review-ready draft statement pack and its index for Rosa's morning review.
