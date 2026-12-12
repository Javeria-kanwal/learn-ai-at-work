# Checkpoint: Harbourline first draft

Draft under review: "Should Copperleaf stop Harbourline Hotels Group's deliveries?" (written 12 December 2026, from the ledger as at 2 November 2026).

## What exactly is claimed

- The draft's answer: "Yes. Under the Credit and Collections Policy (v4.0), Harbourline's account should be placed on hold and new orders should not be delivered on credit."
- It claims a hold is triggered: "Section 4.1 triggers a hold when any invoice is more than 60 days overdue. As at 2 November, INV-4141 (1,414.76) is 72 days overdue."
- It claims the other trigger is not met: "The second trigger, a balance more than 10 percent over the limit, is not met. The 10,211.79 balance is about 41 percent of the 25,000 credit limit."
- It claims the customer's email does not change this: "The request to 'keep deliveries going' can't override the policy."
- It claims a route back: "Only the Finance Manager can lift a hold (4.4), and only once the overdue invoice is cleared or a *written* payment plan is agreed."

## What is it based on

- The ledger: "I used `step-02-three-deliverables/work/claude/figures.csv`, which is the ledger at 2 November 2026." (The user named a step-04 path that does not exist.)
- The five open Harbourline invoices in that ledger: "Harbourline has five open invoices, all overdue, totalling 10,211.79".
- `customers.csv`: the 25,000 credit limit.
- The email of 29 October: "Harbourline blamed a new finance system and said it would pay by the end of November, or in two parts across November and December."
- The policy, sections 4.1, 4.3, 4.4, 10.3 and 8.1, as cited in the draft.

## What is assumed

- That the 2 November ledger is still the position: "As at 2 November" is used throughout and the draft never checks whether anything has been paid since.
- That the ledger's days-overdue figures are right. The draft repeats them and does not recalculate them.
- That the email is genuine and the customer's explanation is true: "does not dispute any invoice" is read from silence, not confirmed.
- That a hold means "no deliveries on credit" only: "The policy says a hold stops deliveries *on credit*. Whether Harbourline could keep receiving orders on prepayment is a decision for the Finance Manager."
- That the unallocated payments are not Harbourline's: "If any of it belongs to Harbourline, the figures change."
- That the final notice may or may not have gone out: "I haven't seen whether the 45-day final notice ... has gone out for INV-4141."

## What would change it

- A payment or credit note against INV-4141 that clears it below 60 days overdue (and INV-4161 is not past 60 either).
- Some of the 2,413.22 unallocated payments turning out to be Harbourline's: "If any of it belongs to Harbourline, the figures change."
- A dispute logged on INV-4141 (section 6.1 and 6.2: reminders stop for a disputed invoice).
- A written payment plan agreed by the Finance Manager: "Harbourline's two-part offer could be the basis for that plan."
- A different credit limit or terms recorded on the account.

## Who decides

- The draft does not decide. Section 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." Harbourline's limit is 25,000, so the Owner is told.
- Section 4.4: "Only the Finance Manager may lift a hold."
- Section 11 (who may approve what) repeats this: place an account on hold, Credit Controller proposes, Finance Manager approves, Owner told.
- Section 1.2: a tool "may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything."

## Missed on re-read

Things the draft got wrong or left out, found by reading this checkpoint back against the files.

**Errors in the draft**

- "'end of November' would put INV-4141 at over 100 days overdue." INV-4141 was due 22 August, so 30 November is exactly 100 days, not over 100.
- "INV-4161 will also pass 60 days on 4 November." It is exactly 60 days on 4 November. Section 4.1 says "more than 60 days", so it first qualifies on 5 November.
- "The ledger shows 2,413.22 of unallocated payments, not attributed to any customer." The file only has a single total line, with no breakdown. "Not attributed" is stronger than what the file shows.

**Left out**

- The ledger is dated 2 November, but today is 12 December. The draft never says that the end-of-November promise has now passed, or that INV-4141 would be about 112 days overdue today if nothing has been paid. Whether anything has been paid since 2 November is unknown, and the draft should have said so up front.
- Section 2.4: "Different terms for one customer need the Owner's written approval." A two-part payment plan may count as different terms. The draft says the Finance Manager can lift the hold on a written plan (4.4) and does not mention that 2.4 could require the Owner as well. The policy does not settle this.
- Section 3.4: limits are reviewed "at any time a customer pays late twice in three months". Harbourline has several late invoices, so a limit review is likely due. The draft does not mention it.
- Section 5.1 reminder steps on the other invoices: INV-4161 (58 days) should have had the 45-day final notice, INV-4193 (38 days) the 35-day phone call. The draft only asks about the final notice on INV-4141.
- `customers.csv` already shows Harbourline as "Active - under review". The draft does not say who started that review or what it has found, and a hold would change that status.
- Orders already placed or in transit. Section 3.5 and 4.2 cover new orders, but the draft does not say what happens to an order that is already accepted but not yet delivered.
- The question is "should", which mixes policy and business judgment. The draft answers from the policy alone. It does not weigh the hotels' weekly orders, the relationship, or the revenue at risk, and it does not say whether the Finance Manager has any discretion once 4.1 is met.
- The email's offer is soft: "We expect to pay all open Copperleaf invoices by the end of November" and "If that is not possible". The draft calls it a promise to pay, but nothing in it is a commitment with amounts or dates.
- The draft does not say whether the email's sender address was checked against `customers.csv` (it matches `accounts@harbourlinehotelsgroup.example.com`) or which reminder the email replies to.
- The draft claims "Yes" without saying how confident it is. The hold trigger rests on one invoice (INV-4141, 1,414.76, about 14 percent of the balance), and the draft does not point that out.
