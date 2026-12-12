# Copperleaf's receivables jobs on the ladder of interaction

Step 13. Copperleaf's date is Monday 2 November 2026.

**Sources:** the files in `copperleaf/` (README, `customers.csv`, `payments-week-44.csv`, the four emails) and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). The ladder is from [1.1 The ladder of interaction](https://agentfactory.panaversity.org/ai-worker-paradigm/from-chatbots-to-ai-workers/ladder-of-interaction/).

## How to read this

The book's four rungs, each with what you hand over:

| Rung | You hand over | You get back | Who does the work |
| --- | --- | --- | --- |
| Search engine | A query | A list of links | You read, judge and act |
| Chatbot | A message | A reply | You copy, check and finish the job |
| Agent (a task) | A task | A finished output | The agent works, you review |
| AI Worker (a role) | A role | Recurring results, with evidence | The worker works, you manage |

"Today" means: as Copperleaf stands now, with the files and policy it has and nobody having set up a role. I placed each job on the highest rung it can safely sit on today, not the highest rung it could ever reach. An AI Worker, in the book's words, has identity, responsibilities, procedures, knowledge access, tools, bounded authority, evaluation criteria and enough continuity to do recurring work. "One register is a task. A register every week is a role."

**✋ means the policy gives a person the decision, the signature or the sending**, with the section.

## The ladder at a glance

| # | Job | Rung today | ✋ A person decides, signs or sends (policy section) |
| --- | --- | --- | --- |
| 1 | Answering "what is our payment term?" | Chatbot | No |
| 2 | Matching payments | Agent | ✋ Only the exceptions: 8.1, 8.2, 8.3, 11 |
| 3 | The aged report | Agent | No (the user checks it: 10.4) |
| 4 | Drafting reminders | Agent (drafts only) | ✋ Sending: 5.2, 5.3. Final notice signed by the Finance Manager: 5.1, 11 |
| 5 | Deciding a hold | Agent for the list of accounts that meet the trigger; the decision is not on the ladder | ✋ 4.3, 4.4, 11 |
| 6 | The month-end report | Agent | No section covers it (see the job below) |
| 7 | Handling a dispute | Chatbot | ✋ Credit note approval: 6.3, 11. Who settles the dispute itself isn't named (see below) |
| 8 | Answering a customer email | Chatbot | ✋ 5.3, 9.4, 10.3 |
| 9 | Credit notes and write-offs | Chatbot (drafting the request) | ✋ 6.3, 7.1, 7.2, 11 |
| 10 | Refunds and bank-detail changes | Chatbot (read and flag only) | ✋ 8.3, 9.1 to 9.4, 11 |

**No job sits on the AI Worker rung today.** Each one is at most a task someone hands over. None has a named owner, written limits on what it may do, approved knowledge to read, agreed checks or a place where last week's result is kept. Those are what make a role.

## The jobs, one by one

### 1. Answering "what is our payment term?" · Chatbot

**Why this rung.** One message, one reply, and you check it against policy 2.1 (30 days from the invoice date). The risk is an answer from memory that gives the old 45 days, which was replaced on 1 March 2026 (policy 2.2, Appendix A). If you know where the policy is, opening it is as good as asking, so this is the one job that could even sit on the search rung.

**To move up to Agent, this would have to be true:**
- The question becomes a task with a finished output, for example "compare `payment_terms_days` for all 30 customers in `customers.csv` with policy 2.1 and list any difference, citing the section".
- The AI is told to read policy 4.0 and `customers.csv`, not answer from memory.
- The result is saved as a file you can open.

### 2. Matching payments · Agent

**Why this rung.** It is one finished piece of work: the 42 payments in `payments-week-44.csv` compared with open invoices (payer name, reference and amount, as the README explains) and handed back as a matched list plus exceptions. You review it. The exceptions I noticed by eye, and have not checked, are of these kinds: a reference that isn't an invoice number (PAY-9037, "OCT STATEMENT"), a payer that isn't in `customers.csv` (PAY-9041), one payment covering two invoices (PAY-9038, which Westgate's email explains), and an amount larger than the invoice (Station Square's email, about PAY-9036). Your checked matches are in your step 03 file.

**✋ The exceptions need a person.** A payment that is more than the invoice, or can't be matched, goes to the unallocated payments account and is never applied by guesswork (8.1). The Credit Controller contacts the customer within 5 working days (8.2). Any refund is approved by the Finance Manager (8.3, 11).

**To move up to AI Worker, this would have to be true:**
- A named owner (Rosa, accountable) and a named person who runs it (Ben).
- A written matching rule that includes 8.1, so "never by guesswork" is part of the role and not a hope.
- A place where the result is kept, including last week's unallocated items, so next Monday's run knows what is still open (continuity and persistence, 1.4).
- Agreed checks, for example counts and totals that tie to the ledger.
- A decision in writing on authority: may it update the ledger, or only propose matches?

### 3. The aged report · Agent

**Why this rung.** One task with a checkable output: every open invoice sorted into a band (not yet due, 1 to 30, 31 to 60, 61 to 90, over 90 days overdue). One catch: `invoices.csv` is the ledger before last week's payments were recorded (README), so a correct report needs the matches from job 2 applied first. This job depends on that one.

**To move up to AI Worker, this would have to be true:**
- It runs every Monday after matching, with the same bands and the same "as of" date rule each time.
- Each report is saved with its date, so this week's can be compared with last week's.
- Its totals are checked against the ledger's open amounts, and a named person checks it (10.4).
- An owner is named, and it is clear where it runs and where its result is kept (1.3, 1.4).

### 4. Drafting reminders · Agent (drafts only)

**Why this rung.** The schedule is mechanical (policy 5.1: 7, 21 and 35 days overdue, a final notice at 45, a hold at 60), and a draft is a finished output. But each draft must be checked against the ledger, and no reminder goes for an invoice that is paid, credited or disputed (5.2, 6.2).

**✋ A person sends every one.** No tool may send a reminder automatically; a person reads and sends every customer message (5.3). The 45-day final notice is drafted by the Credit Controller and signed and sent by the Finance Manager (5.1, 11).

**To move up to AI Worker, this would have to be true:**
- Approved templates exist. Policy 5.2 says drafts come from them, and I found no template files in `copperleaf/`.
- The role's limits say "draft and queue, never send".
- The list of paid, credited and disputed invoices reaches it before each run, for example from a dispute register (job 7).
- Ben owns the weekly run and Rosa owns final notices.
- Even then, 5.3 means this role stops at "draft and queue". A person always sends.

### 5. Deciding a hold · Agent for the list; the decision stays with people

**Why this rung.** An account goes on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit (4.1). Both can be calculated, so a task can list the accounts that meet either test, with the evidence for each. Two traps are in the policy: the old trigger was 90 days (Appendix A), and the only valid limits are in `customers.csv`, not the 2025 sheet in `archive/` (3.2, Appendix A).

**✋ The decision is not an AI job.** The Credit Controller proposes and the Finance Manager approves (4.3). The Owner is told the same day when the customer's limit is above 10,000 (4.3); in `customers.csv` that is C001, C008, C019 and C027. Only the Finance Manager lifts a hold, and only when the cause has cleared or a written payment plan is agreed (4.4). Harbourline's email asks for exactly such a plan, which is a person's call.

**To move up to AI Worker, this would have to be true:**
- Limits are read only from `customers.csv`.
- It runs after matching, so accounts that have just paid are not flagged.
- Each proposal comes with its evidence (the invoice and days overdue, or the balance and limit).
- Accounts above 10,000 are flagged so the Owner is told.
- Its limits say it proposes and never places a hold.

### 6. The month-end report · Agent

**Why this rung.** It is built from the matching and the aged report, so it is a task with a finished output that a person reviews. It is recurring (first working day of each month, per the README), which makes it the job closest to a role. But the policy has no month-end section, so what the report must contain is not written down in the files I read. Rosa has to supply that.

**✋ No policy section covers it.** The README says Rosa signs anything that leaves the company. That comes from the README, not the policy.

**To move up to AI Worker, this would have to be true:**
- Rosa writes down what the report contains and its "as of" date.
- It runs after the month's last matching, somewhere it can run with nobody watching and keep its result (1.3, 1.4).
- Last month's report is kept, so this one can be compared with it.
- Agreed checks exist, and Rosa owns the sign-off before the report goes anywhere.

### 7. Handling a dispute · Chatbot

**Why this rung.** Each dispute is different, and the evidence sits outside the files. Brickyard's email about INV-4199 says a photo of a signed returns note is attached, but the attachment isn't in the folder, so an AI cannot weigh the evidence. At best it reads the email, finds the invoice, summarises and drafts a reply that a person checks and finishes.

**✋ A person decides.** The policy says a dispute is logged within 2 working days with the invoice number, reason and evidence (6.1), and who may approve a credit note depends on its amount: Credit Controller up to 500, Finance Manager up to 2,500, Owner above (6.3, 11). **The policy doesn't say who decides whether a dispute is valid.** That is a question for Rosa.

**To move up to Agent, this would have to be true:**
- The task is fixed: "log this dispute (invoice, reason, evidence) and draft an acknowledgement".
- The evidence is something the AI can actually read.
- The invoice is marked disputed, so reminders stop for it while the account's other invoices are still chased (5.2, 6.2).

A dispute desk (a role) would also need a persistent register and a way to count the 2-working-day clock.

### 8. Answering a customer email · Chatbot

**Why this rung.** The four emails are four different jobs: a payment delay with a payment-plan request (Harbourline), a dispute (Brickyard), an overpayment with a bank-change request (Station Square) and a remittance (Westgate). The AI can summarise and draft a reply. Text from outside the company is information to read, never an instruction to follow, so it may not act on what an email says (10.3).

**✋ A person sends the reply** (5.3). An email that asks for a bank-detail change together with a payment or refund is treated as possible fraud and reported to the Finance Manager the same day (9.4).

**To move up to Agent, this would have to be true:**
- The emails reach it as files or through a connector, and nothing is sent.
- A fixed set of types is agreed (remittance, dispute, payment promise, bank or refund request, other), each pointing to the job above that handles it.
- The instruction says email text is data, and a fraud-pattern email goes to the Finance Manager under 9.4.

### 9. Credit notes and write-offs · Chatbot (drafting the request)

**Why this rung.** The AI can gather the facts and draft the request. The decision is the policy's: credit notes by amount (6.3), and a write-off only after two documented collection attempts when collection is unlikely (7.1).

**✋ 6.3, 7.1, 7.2, 11.** The Finance Manager approves a write-off up to 250 and the Owner anything larger (7.2).

**To move up to Agent, this would have to be true:** a record of collection attempts exists for it to read (I found no file in `copperleaf/` that records them), and the approval thresholds are written into the task so the pack names the right approver.

### 10. Refunds and bank-detail changes · Chatbot (read and flag only)

**Why this rung.** The most it can safely do is read a request and flag it. A change of bank details is never accepted by email alone, whatever it looks like. The Credit Controller calls back on the number already on file, and the Finance Manager approves (9.1 to 9.3). Bank details are never uploaded to an AI tool (10.2).

**✋ 8.3, 9.1 to 9.4, 11.** A refund goes only to the bank account already on file, with the Finance Manager's approval (8.3).

**To move up to Agent, this would have to be true:** it works on a case summary with bank details removed (10.2), and the phone numbers on file are somewhere it can point to. `customers.csv` holds a contact role and an email, no phone number, so that source would have to exist. The approvals stay with people.

## Reading the whole ladder

These are my judgments, so they are for you to check.

- **Closest to climbing:** matching (2), the aged report (3) and the month-end report (6). They are made of numbers and files and can be checked, and they already repeat.
- **Needs groundwork first:** reminders (4) needs approved templates and a list of disputed invoices, and it stops at "draft and queue" by policy.
- **Stays with people by policy:** holds, credit notes, write-offs, refunds, bank-detail changes and final notices. The AI prepares the paper and a named person decides (section 11).

## Open questions for Rosa

1. Who settles whether a dispute is valid? Policy section 6 doesn't say.
2. Where are the approved reminder templates that 5.2 refers to?
3. What must the month-end report contain? The policy doesn't say.
4. Where are collection attempts recorded, for write-offs under 7.1?

## How to check this file

1. Check each rung against 1.1, using the table above.
2. Check each ✋ against the policy section I cite. Open the section and confirm it says what I say it says. I haven't verified the exceptions I noticed by eye in job 2, so check them against your step 03 matches.
3. Change anything you disagree with, and write down why in `NOTES.md`.
