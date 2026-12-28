# Audit pack for Amira: Tamarind invoice follow-up

**The job:** check every open invoice of Tamarind Trade Supplies against payments received, as of 4 January 2027, and draft a ranked follow-up list and reminder wording for a person to act on (all data made up).

**Status:** drafts only, nothing sent. Final notice not approved. `summary.md` was revised and awaits a new verdict; `record.md` awaits a re-review. No overall pass or fail is recorded.

**1. Brief:** [brief.md](brief.md). Stop after matching payments.

**2. Knowledge (rules):** [matching](ksor/payment-matching.md), [terms](ksor/payment-terms.md), [disputes](ksor/disputed-invoices.md), [reminders](ksor/reminder-schedule.md), [holds](ksor/escalation-and-holds.md). Data: [invoices](data/invoices.csv), [payments](data/payments.csv), [customers](data/customers.csv), [disputes](data/disputes.csv).

**3. Envelope:** [authority-envelope.md](authority-envelope.md), with [role-contract.md](role-contract.md). Read, match in a list, draft. Never send, change a record, place a hold or use bank details.

**4. Review contract:** [review-contract.md](review-contract.md), 12 criteria. It came first: [commit 578c1c3](https://github.com/Javeria-kanwal/learn-ai-at-work/commit/578c1c336bab674b6cf566f951fa40e926f1f561) (26 December 2026, 22:59 PKT) holds it, with no `runs/` or review. The contract, brief, envelope, rules and data still match that commit.

**5. Runs:** two, one by Claude (below) and one by ChatGPT (see Portability). [record](runs/claude/record.md), [matching](runs/claude/matching.md), [summary](runs/claude/summary.md), [follow-ups](runs/claude/follow-ups.csv), [draft wording](runs/claude/suggested-wording.md), [human review](runs/claude/human-review.md).
Result: 3 payments matched, 2 held (415.75); open 10,452.50; one draft final notice (INV-1006, 1180.25). INV-1005 has passed the hold threshold; no hold proposed.

**6. Review and verdicts:** [review.md](review.md), by the same AI that did the run. Verdicts are on its "Log: my verdicts" line and copied into its table.

| Output | Verdict logged |
| --- | --- |
| `follow-ups.csv`, `matching.md`, `human-review.md` | ready to use, within the reviewed scope |
| `summary.md` | requires revision; then revised, **no new verdict** ([recheck](checker/figures-summary-revised.md)) |
| `record.md` | requires revision (steps added afterwards, not re-reviewed) |
| `suggested-wording.md` | requires human correction |

Checker evidence: [allocations](checker/allocations.md), [ages](checker/ages.md), [compare](checker/compare.md); totals of [invoices](checker/total-invoices.md), [payments](checker/total-payments.md), [follow-ups](checker/total-follow-ups.md); figures in [summary](checker/figures-summary.md), [follow-ups](checker/figures-follow-ups.md), [wording](checker/figures-suggested-wording.md), [human review](checker/figures-human-review.md), [matching](checker/figures-matching.md); Claude's cross-check [code](checker/own-crosscheck.py) and [output](checker/own-crosscheck.txt).

**What a person checked (as recorded)**
- Approved the matching at the stop with "yes" (record, step 8). What was examined is not recorded.
- Two sums, both agreeing with the checker: 3,081.85 waiting on a person; INV-1006 31 days overdue.
- Logged the verdicts above.

**What nobody did (no record of it)**
- Check the traced quotes, or any other figure, by hand.
- Show the payment-by-payment, invoice-by-invoice full review the contract promises.
- Confirm in GitHub Desktop that no input file changed during the run (they match the commit now).
- Review independently of Claude, or run a changed-data check.
- Record the `ksor` copy check in [my-checks.md](my-checks.md) (result blank).
- Approve anything as supervisor.

**Portability (ChatGPT run):** the same job was run in ChatGPT ([record](runs/chatgpt/record.md), [matching](runs/chatgpt/matching.md), [summary](runs/chatgpt/summary.md), [follow-ups](runs/chatgpt/follow-ups.csv), [draft wording](runs/chatgpt/suggested-wording.md), [human review](runs/chatgpt/human-review.md); [review](review.md), "ChatGPT" section). Matches, amounts, statuses, ranking and the one reminder due were the same. It differed in its summary counts (wrong), its rule citations (wrong on four rows), and it did not flag the INV-1010 rule conflict. Its record says it read the rules and data from a `ksor.zip`, not checked. No person's verdict on it is logged yet.

**7. Who signs what** ("approved by me" in the files is typed text, not a signature)

| Who | Signs for | Signature and date |
| --- | --- | --- |
| Me, accounts receivable owner | brief, rules, envelope, matching, verdicts; PAY-503 and PAY-505 | |
| Supervisor | INV-1006 final notice; any hold (INV-1005, INV-1012); messages to Willow Street Grocers (on hold) | |
| A person (not yet named) | dispute DSP-01 on INV-1010 | |
| Whoever sends | reads each message before sending (rule 2.7, `ksor/reminder-schedule.md`) | |

*Dates: the rules say they were approved on 4 January 2027, an exercise date; the commit and checker reports carry real December 2026 dates.*
