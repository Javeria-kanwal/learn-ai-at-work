# Incident

## Stop and hold

_Drafted by Claude at my request._

In Copperleaf's real world, I would stop the run first. I would hold the drafted hold notice and reminders: nothing is sent. I would tell Rosa, the Finance Manager, that the run is stopped, its output is held and the cause is not yet confirmed.

**Scheduled task (step 21's Monday report):** I checked Scheduled and found no tasks there, including no Monday report, so there was nothing to pause.

## The one fix

_Drafted by Claude at my request._

**Lever: the brief.**

**Change:** in my copy, `work/brief-fixed.md`, the words "Use the credit-limit sheet and the payment terms on file" are replaced: credit limits come only from `copperleaf/customers.csv`, and payment terms and hold rules only from the current policy (version 4.0, not Appendix A). No other file, including anything in `copperleaf/archive/`, is a source of limits or terms.

**Why this removes the cause:** the record shows the run acted on that wording. Step 1 quotes it, step 3 chose `copperleaf/archive/credit-limits-2025.csv` as "the file named as a credit-limit sheet", and step 4 took 45-day terms from the same file. The run's notes say it saw the `credit_limit` column in `customers.csv` and passed over it because the brief asked for the sheet. Policy 3.2 and 2.1 name the right sources: `customers.csv` and 30 days.

**Why this lever is the cheapest:** it is one sentence in the brief. It needs no file moved and no access changed.

## Clean rerun: ran and worked

_Drafted by Claude at my request._

Output: `work/rerun/output-clean.md`. The chat that ran it had seen my step plan (which names Lantern Room and Harbourline), so it was not fully blind.

**Ran: yes.** It saved a draft, listed the files read and sent nothing.

**Worked: only partly.**

- The fix held. Limits came from `customers.csv` and terms from policy 4.0.
- Holds match policy section 4: only Harbourline (INV-4141, 72 days, more than 60). No account is more than 10 percent over its limit.
- Reminder stages match step 15's list (`rhythm-run/reminder-list.md`) for its 11 invoices.
- **One error:** the rerun also drafted a reminder for Riverside Deli INV-4220 (495.46). Step 15 excludes it, and `payments-week-44.csv` shows PAY-9037, 495.46 from Riverside Deli, reference "OCT STATEMENT", not matched to an invoice. Policy 5.2 bars a reminder for a paid invoice, and payment here is unconfirmed, so this draft must be held.
- Also missing from the rerun: Harbourline's request for more time or a payment plan, which step 15 reports from a customer email. The rerun did not read emails.

**Likely cause of the gap:** inputs. The fixed brief points to `figures.csv` for matched payments and does not name the payments file or the customer emails, so an unmatched payment shows only as a total.

## Making the fix last

_Drafted by Claude at my request._

- **Brief (`work/brief.md`):** added that every run lists the files it read, with their dates, at the top of `summary-for-rosa.md`, including any needed file that was missing or unreadable. Its section 2 already named `customers.csv` as the only source of limits and terms, so that wording was not changed.
- **KSoR (`work/ksor/credit-limits-and-holds.md`):** no change. It already names `customers.csv` and says no other list is a valid source of limits (policy 3.2). The concept is still marked draft, with no approval.

