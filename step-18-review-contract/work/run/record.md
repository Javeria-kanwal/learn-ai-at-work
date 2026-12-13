# Record: weekly receivables run, stage 1

**Run request:** Run `step-18-review-contract/work/brief.md`, all stages, as of Monday 2 November 2026, stopping where it says. Save the results in `step-18-review-contract/work/run/`.
**Stopped at:** stage 1 first (the STOP), then resumed on the reply "go on to stage 2 and 3" and ran stages 2 and 3. The run is now finished.
**Nothing sent, nothing changed** in `copperleaf/` or in any source file.

## Files read

| # | File | Why | How |
| --- | --- | --- | --- |
| 1 | `step-18-review-contract/README.md` | The step's instructions, to find the run request | Whole file |
| 2 | `step-17-four-part-brief/work/brief.md` | The brief. The copy in `step-18-review-contract/work/brief.md` was written from this text, unchanged, and was not read back | Whole file |
| 3 | `step-17-four-part-brief/work/role-contract.md` | Context for the role and its limits | Whole file |
| 4 | `copperleaf/policies/credit-and-collections-policy.md` (v4.0) | Rules source, first in the brief's order | Whole file |
| 5 | `copperleaf/payments-week-44.csv` | The 42 payments | Whole file, and again by script |
| 6 | `copperleaf/customers.csv` | Customer names, terms, contact roles | Whole file, and again by script |
| 7 | `step-09-month-end-setup/work/month-end/corrections.csv` | Allocations already confirmed by Rosa and Ben | Whole file, and again by script |
| 8 | `copperleaf/invoices.csv` | Open invoices and their status | First lines, then the whole file (187 rows), and again by script |
| 9 | `copperleaf/emails/01-harbourline-payment-delay.md` | Information only (10.3) | Whole file. Nothing used in stage 1 |
| 10 | `copperleaf/emails/02-brickyard-dispute.md` | Information only (10.3) | Whole file. Nothing used in stage 1. Relates to INV-4199, which `invoices.csv` already shows as Disputed |
| 11 | `copperleaf/emails/03-station-square-refund-request.md` | Information only (10.3) | Whole file. Reported, not acted on (9.1, 9.4) |
| 12 | `copperleaf/emails/04-westgate-remittance.md` | Information only (10.3) | Whole file. Agrees with the confirmed rows for PAY-9038 |
| 13 | `step-18-review-contract/work/review-contract.md` | Written before the run (the review contract) | Not read during the run. The run did not use it to decide anything |

## Files not read (the brief says not to use them)

- `copperleaf/archive/credit-limits-2025.csv`
- Appendix A rules and policy v3.2 were read only as part of the policy file, and not applied
- `step-09-month-end-setup/work/month-end/instructions.md`, `skill/`, `build_report.py`
- `copperleaf/README.md`

Only the folder listing of `copperleaf/` was seen, which shows these file names.

## Steps

1. Read the step 18 README, which gave the run request.
2. Read the brief (step 17 copy), the role contract and the policy v4.0.
3. Listed the `copperleaf/` folder and read the four emails as information only.
4. Read `payments-week-44.csv`, `customers.csv` and `corrections.csv`, then `invoices.csv`.
5. Sorted the 42 payments by date received, then by payment id.
6. For each payment, in this order:
   1. If it has rows in `corrections.csv`, matched as confirmed and not re-decided. Any part not confirmed is listed as unallocated (8.1). Applies to PAY-9035, PAY-9036, PAY-9037, PAY-9038.
   2. If an earlier payment has the same payer, amount and reference, it is a duplicate: recorded as unallocated (8.1). Applies to PAY-9039.
   3. If the reference is not an invoice number in `invoices.csv`, unallocated (8.1). Applies to PAY-9041, PAY-9042.
   4. If the payer's customer id differs from the invoice's, unallocated (8.1). No case found.
   5. If the invoice status is not Open, unallocated (8.1). Applies to PAY-9040 (INV-4122 is Paid).
   6. If the payment differs from the invoice's open amount (amount less amount_paid), unallocated (8.1). No case found.
   7. Otherwise matched, with the reason quoting the invoice row used.
7. Checked by script: every one of the 42 payment ids appears in the output, and for each payment `amount_applied` plus `amount_unallocated` equals `amount`. Totals: payments 31,367.91; applied 29,450.15; unallocated 1,917.76.
8. Wrote `payment-matches.csv` and the stage 1 part of `summary-for-rosa.md` (totals, **Needs a person**, and the report on the Station Square email).
9. Wrote this record. Stopped.

## Decisions to check

- PAY-9036: the confirmed row says the extra 120.00 is "held as unallocated". The 120.00 appears on its own row (no invoice) and is listed under Needs a person, as the brief asks for any excess.
- PAY-9040: INV-4122 already shows as fully paid, so the payment was not applied to it or to any other invoice (8.1).
- PAY-9042: not matched to any other Little Fern Café invoice, because no open invoice equals 212.40.
- The brief's amounts and references were taken exactly as recorded. No amount was rounded or inferred.

## Stages 2 and 3: files read again

| File | Why |
| --- | --- |
| `step-09-month-end-setup/work/month-end/corrections.csv` | To see whether the person had added new rows after stage 1. None were added |
| `step-18-review-contract/work/run/payment-matches.csv` | The checked matches, the starting point of stage 2. Unchanged from stage 1 |
| `copperleaf/invoices.csv`, `copperleaf/customers.csv` | Read by script (copies in the work area) to age invoices and compare balances with limits |

No other file was read. The archive, Appendix A rules and the month-end `instructions.md`, `skill/` and `build_report.py` were not used.

## Stages 2 and 3: steps

10. Checked `corrections.csv` and `payment-matches.csv`: no new rows, no edits. Went on from the stage 1 matches as written.
11. Stage 2. Open amount of each invoice not marked Paid = `amount` less `amount_paid` less the amount applied in `payment-matches.csv`. Payments marked `needs a person` were not applied, so their invoices stay as they were. Dropped invoices whose open amount is 0 after matching (39 invoices applied, 39 still open).
12. Counted days overdue from `due_date` to 2026-11-02. Placed each open invoice in one band: not yet due (0 or fewer days), 1 to 30, 31 to 60, 61 to 90, over 90. Not-yet-due invoices show 0 in `days_overdue`.
13. Checked that the band totals equal the open total: bands 36,382.79 = ledger open 65,832.94 less matched 29,450.15. They agree, so the run went on. Wrote `aged-receivables.csv`.
14. Stage 3. Read only `aged-receivables.csv`, `customers.csv` and policy 5.1 for what is overdue. Selected invoices at exactly 7, 21, 35 or 45 days overdue. None were found, so `reminders-due.csv` has only a header and `reminder-drafts.md` says so.
15. Checked for paid, credited and disputed invoices on the list (none on it). Found INV-4181 (45 days overdue before matching) was paid by PAY-9034, so it has no reminder. Found INV-4199 disputed, not chased (5.2, 6.2).
16. Listed what is outside the brief's exact-day rule for a person: 11 invoices past a stage day, the Harbourline hold (INV-4141, 72 days, 4.1, 4.3), and the disputed INV-4199. Compared each customer's balance with its limit: no account is over its limit.
17. Wrote `summary-for-rosa.md` in full, with the totals for each "Done when" test.
18. Stopped. Nothing sent.

## Decisions to check (stages 2 and 3)

- The brief says drafts are for invoices "at" 7, 21, 35 or 45 days, so the exact day was used. On a weekly run, invoices that pass a stage day between runs get no draft. This is listed in the summary for a person.
- INV-4199 (Disputed) is included in the aged report because it is still owed, and excluded from reminders.
- Balances against credit limits were compared per customer on the open amounts after matching, including invoices not yet due.

## Not done (as the brief says)

- No reminder sent. No refund approved, no bank detail or email changed, no hold placed (listed for the Finance Manager), no customer contacted.
