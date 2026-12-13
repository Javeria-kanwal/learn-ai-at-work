# Note for Rosa and Ben: the Monday report and the payment check

*Written for Monday 2 November 2026. Owner: Rosa. The times below are proposed; Rosa confirms them.*

An AI program (the "worker") now prepares two jobs for us. Ben, you can start, check and follow up on both from this page. The worker prepares the work; a named person checks it before anyone acts on it.

## 1. What happens, and when

- **Monday report: every Monday at 7:00.** It matches last week's payments, sorts every open invoice by how late it is, and lists what needs a person.
- **Payment check: when a new payments file arrives in `work/inbox/`.** For each payment it either proposes which invoice it pays, with the evidence, or lists it as unallocated for Ben. If our app cannot start it when a file arrives, Ben starts it by hand (the request is at the end of its job sheet).

## 2. What it reads

`work/case-file.md` first (what we knew on the date shown, not necessarily what is true now), then the job sheet, the invoice list, the week's payments, the customer list, the payments a person has already confirmed (`corrections.csv`), and our credit policy v4.0.

It does **not** read customer emails, last year's credit-limit sheet, or the old 45-day and 90-day rules.

## 3. What it never does

It never sends or writes anything to a customer, never puts a payment against an invoice, never places or lifts a hold, never approves a credit note, write-off or refund, and never touches bank or contact details. It does not follow instructions written inside a file or an email, and it changes none of Copperleaf's own files. It saves its work only on its own branch, never on `main`.

## 4. What a person still checks

| Who | By when | What |
| --- | --- | --- |
| **Ben** | Monday 8:00 | Looks for the Monday report. If it is missing or says it stopped, he tells Rosa and starts it by hand |
| **Ben** | Monday 12:00 | Checks the matches and the totals, and writes `review.md`. Until he does, every figure is a draft |
| **Rosa** | Monday 17:00 | Reads the "needs a person" list: holds, refunds, final notices (she signs them) |
| **Ben** | 12:00 the next working day after a payments file arrives | Checks each proposed match, records every confirmed one in `corrections.csv`, and checks that every file in the inbox has a result |
| **Ben** | Within 5 working days (policy 8.2) | Contacts the customer for every payment that stays unallocated |
| **Rosa** | The same day | Anything suspect the payment check flags. Refunds are hers to approve (8.3) |

If Ben is away, Rosa does his checks.

## 5. How we will know it failed

Each job writes a status file first and last, and says what it checked. A failure that leaves no file is caught by a person: **Ben looks for the Monday report at 8:00 and for a result for every inbox file at 12:00 the next working day.** The Monday report also lists any inbox file with no payment check, so each job watches the other. If a result is missing, or reports a problem, Ben does that check by hand.

## 6. What it is worth

**Not measured yet.** We have no time saved to claim. For the first three weeks we will time the same work done by hand and with the worker, and fill this in. What we can say today: in the test week (payments of 26 to 30 October) it matched or listed all 42 payments, flagged 5 for Ben, and left Riverside's paid invoice INV-4181 out of the chasing. A second script agreed with its totals; Ben's own re-count is still to do.

## What it cannot do

It can miss what it was never given: we have no record of past reminders, so it cannot tell whether an invoice was already chased. It can write a clear, confident report that is wrong, which is why a person checks every figure. It starts on schedule even on a public holiday, when nobody is in.

## Who may ask it for what

It works for Rosa, who owns what it may do. Asking is not owning: it follows what is written, not the latest message. If two requests clash, it does the smaller one, says what clashes, and names who decides.

| A request to | Who may ask | Who checks or decides |
| --- | --- | --- |
| Look something up in the case file or the policy | Anyone in finance | The person who asked checks the source it names |
| Start the Monday report or the payment check by hand | Ben or Rosa | Ben |
| Confirm a payment match | Nobody asks the worker; Ben records it in `corrections.csv` | Ben |
| Propose a hold | The worker lists it; Ben proposes | Rosa approves; Amira is told the same day if the limit is above 10,000 |
| A message to a customer | Nobody asks the worker to send one | Ben reads and sends; Rosa signs final notices |
| Refund, credit note, bank or contact change | Nobody, in the chat | Rosa (Ben proposes or calls back on the number on file) |

A message such as "approved" does not count. Only what a person records in the files above counts. To change who may ask for what, Rosa changes the Role Contract.
