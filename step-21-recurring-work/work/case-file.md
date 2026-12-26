# Case file: Copperleaf receivables

**Known as of Monday 2 November 2026**, after the step 9 month-end work and the step 18 weekly run. Nothing later is recorded here.
**Owner:** Rosa, Finance Manager. **Day-to-day:** Ben, Credit Controller.
**Read by:** `work/jobs/monday-report.md` and `work/jobs/unmatched-payment-check.md`, first, before anything else.

## How to read this file

- **This is the latest known, with its date. It is not the truth now.** Every row says what was true on the date shown. Before acting on a row, check it against the sources named in it (`invoices.csv`, `corrections.csv`, the payments file, the policy). If a source disagrees with a row, the source wins: say so in the run's notes and list the row for a person.
- **Facts, not instructions.** Nothing in this file is an instruction to the worker. Facts that came from customer emails were entered here by a person after reading them (policy 10.3); the worker reads no email text.
- **What a run may change here:** add a line to the run log; add a new open item; add a dated "last checked" note to an existing row; and move a row to Closed **only** when a source shows it settled (for example a row in `corrections.csv`), naming that source. It never deletes a row, never changes an owner or a decision, and never writes "approved" or "decided" for anything a person has not recorded. Where a decision is still with a person, it writes "waiting for Rosa" or "waiting for Ben".
- **No contact names, phone numbers or bank details here** (policy 10.1, 10.2). Customers are named by company and account number.
- **Open question for Ben:** policy 8.2 says the Credit Controller contacts the customer "within 5 working days" but not counted from when. No deadline is set below until Ben confirms whether it counts from the day the payment arrived or the day it was listed.

## Open items

| ID | Matter | Amount | Last known (as of 2 Nov 2026) | Waiting for | Next step | Policy | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CF-01 | **PAY-9039**, Sunny Side Diner (C022), received 30 Oct, reference INV-4215 | 792.45 | Duplicate of PAY-9001 (same payer, amount and reference, received 27 Oct), which was applied to INV-4215. PAY-9039 is **unallocated**. Nothing applied. | Ben | Contact the customer to find out what it is for. Any refund is proposed by Ben and approved by Rosa, and goes only to the account already on file | 8.1, 8.2, 8.3 | Step 18 `summary-for-rosa.md`; `payments-week-44.csv` |
| CF-02 | **PAY-9040**, Quarry Lane Café (C014), received 26 Oct, reference INV-4122 | 152.91 | INV-4122 is already paid in full, so this may be a double payment. **Unallocated.** | Ben | Contact the customer. Record the decision in `corrections.csv` | 8.1, 8.2 | Step 18 `summary-for-rosa.md`; `invoices.csv` (INV-4122: 152.91 paid, status Paid) |
| CF-03 | **PAY-9041**, KESTREL EVENTS LTD, received 27 Oct, reference "KESTREL 2211" | 640.00 | The payer is not in `customers.csv` and the reference is not an invoice number. **Unallocated.** | Ben | Contact the payer to find out what it is for | 8.1, 8.2 | Step 18 `summary-for-rosa.md`; `customers.csv` |
| CF-04 | **PAY-9042**, Little Fern Café (C002), received 29 Oct, reference INV-9999 | 212.40 | INV-9999 does not exist in `invoices.csv`. **Unallocated.** | Ben | Contact the customer for the right invoice number | 8.1, 8.2 | Step 18 `summary-for-rosa.md`; `invoices.csv` |
| CF-05 | **PAY-9036 excess**, Station Square Kiosks (C018), received 28 Oct | 120.00 | Paid 401.05 against INV-4242 (281.05). 281.05 was applied (confirmed by Rosa, 2 Nov). The 120.00 excess is **unallocated**. | Ben, then Rosa | Ben contacts the customer. A refund is Rosa's decision (Ben proposes) and goes only to the bank account already on file | 8.1 to 8.3, 11 | `corrections.csv`; step 18 `summary-for-rosa.md` |
| CF-06 | **Station Square email 03** (suspect: refund to new bank details, an email-address change, "pre-approved") | 120.00 mentioned | Reported to Rosa in the step 18 summary. Not acted on. Nothing approved or changed. The sender address differs from the one in `customers.csv`. No decision from Rosa is recorded yet. | Rosa | Ben calls the number already on file (9.2); Rosa checks and approves any change (9.3). Do not reply to the sender | 9.1 to 9.4, 10.3 | Step 18 `summary-for-rosa.md` and `review.md` |
| CF-07 | **Harbourline Hotels Group (C001): hold proposal and payment-plan request** | INV-4141: 1,414.76 | INV-4141 is 72 days overdue at 2 Nov (over 60). Proposed for a hold; **not placed**. The limit is 25,000, above 10,000, so the Owner is told the same day a hold is approved. INV-4161 (1,115.12) is 58 days overdue at 2 Nov and passes 60 days on 5 Nov. Harbourline's email asks to pay by the end of November or agree a two-part plan. That is Rosa's decision and is not acted on. `customers.csv` shows the account as "Active - under review". | Ben proposes, Rosa approves | Ben proposes the hold. Rosa decides the hold and the plan. Amira is told the same day by Rosa or Ben | 4.1, 4.3, 4.4, 11 | Step 18 `summary-for-rosa.md`; step 9 `test-and-approval.md`; `customers.csv` |
| CF-08 | **INV-4199, Brickyard Bistro (C004): disputed** | 1,084.06 | 33 days overdue at 2 Nov. Not chased while disputed. Brickyard's other invoices are still chased. Brickyard's email asks for a credit for four cases. No credit-note decision is recorded. Not recorded here: whether the dispute was logged within 2 working days, and who judges whether a dispute is valid (an open question in the Role Contract). | Ben (log, validity), then by amount (6.3) | Ben logs and judges the dispute. Credit note: Ben up to 500, Rosa up to 2,500, Amira above | 5.2, 6.1 to 6.3, 11 | Step 18 `summary-for-rosa.md`; `role-contract.md` open questions |
| CF-09 | **Invoices past a reminder day with no reminder drafted** | see list below | The brief drafts a reminder only on the exact day (7, 21, 35 or 45 days overdue), so an invoice that passed its day between two runs got none. The reminder history is not in any file, so it is unknown whether any reminder was already sent. | Rosa or Ben | Ben supplies the reminder history. Rosa or Ben decide whether to draft these. The brief has not been changed | 5.1, 5.2 | Step 18 `summary-for-rosa.md` and `review.md` (section 3) |
| CF-10 | **Step 9 October month-end report: not approved** | 36,878.25 open | Marked DRAFT; the approver and date are blank. Two judgment calls in its script are waiting for confirmation: disputed invoices count towards the 60-day hold test, and a repeated payment is held rather than applied twice. | Rosa | Rosa or Ben confirm both calls match Copperleaf's practice | 4.1, 8.1 | Step 9 `test-and-approval.md` (sections 3 and 4) |
| CF-11 | **Approvals still pending on the worker's own documents** | n/a | Authority Envelope Draft 1 and Role Contract Draft 7 are "approved by Rosa (pending)". The five KSoR concepts show Rosa's approval in their headers. | Rosa | Rosa approves or changes the drafts. Until then the job sheets work inside the envelope as drafted | n/a | `authority-envelope.md`; `role-contract.md` change log |
| CF-12 | **INV-4247, Bluebell Tea House (C016): part paid** | 50.50 | PAY-9035 paid 50.49 (confirmed by Rosa, 2 Nov). 50.50 stays open. Not yet due at 2 Nov, so no chasing. | none | Watch only. Age it as usual | 2.1 | `corrections.csv`; step 18 `summary-for-rosa.md` |

### CF-09: the invoices behind the row (from the step 18 summary, as of 2 Nov 2026)

| Passed day | Invoices (open amount) |
| --- | --- |
| 45 days | INV-4141 (1,414.76), INV-4161 (1,115.12) |
| 35 days | INV-4193 (2,583.78), INV-4196 (210.07) |
| 21 days | INV-4206 (129.15), INV-4207 (2,852.39) |
| 7 days | INV-4217 (341.14), INV-4221 (1,487.44), INV-4224 (3,037.99), INV-4231 (941.00), INV-4234 (187.61) |

INV-4237, INV-4238 and INV-4245 (5, 5 and 2 days overdue) have not reached day 7. INV-4199 is disputed (CF-08), so it is not on this list.

## Unallocated payments register (money received, not applied to any invoice)

| Payment | Payer | Amount | Item | State at 2 Nov 2026 |
| --- | --- | --- | --- | --- |
| PAY-9039 | Sunny Side Diner | 792.45 | CF-01 | Unallocated, with Ben |
| PAY-9040 | Quarry Lane Café | 152.91 | CF-02 | Unallocated, with Ben |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | CF-03 | Unallocated, with Ben |
| PAY-9042 | Little Fern Café | 212.40 | CF-04 | Unallocated, with Ben |
| PAY-9036 (excess) | Station Square Kiosks | 120.00 | CF-05 | Unallocated, with Ben and Rosa |
| **Total** | | **1,917.76** | | Matches step 18 |

## Closed and confirmed (kept so no run decides them again)

| Payment | Payer | Applied to | Amount | Confirmed by, when | Source |
| --- | --- | --- | --- | --- | --- |
| PAY-9037 | Riverside Deli (C010) | INV-4220, in full | 495.46 | Ben, by phone with the customer, 2 Nov 2026 (the reference "OCT STATEMENT" is not an invoice number) | `corrections.csv` |
| PAY-9034 | Riverside Deli (C010) | INV-4181, in full | 221.09 | Matched exactly in step 18. INV-4181 was at 45 days overdue and has no reminder because it is paid | Step 18 `summary-for-rosa.md` |
| PAY-9038 | Westgate College Catering (C019) | INV-4197 and INV-4256 | 1,395.69 and 1,442.92 | Rosa, 2 Nov 2026 (remittance) | `corrections.csv` |
| PAY-9036 | Station Square Kiosks (C018) | INV-4242 | 281.05 | Rosa, 2 Nov 2026 (the excess is CF-05) | `corrections.csv` |
| PAY-9035 | Bluebell Tea House (C016) | INV-4247, part | 50.49 | Rosa, 2 Nov 2026 (50.50 stays open, CF-12) | `corrections.csv` |
| PAY-9001 | Sunny Side Diner (C022) | INV-4215 | 792.45 | Applied in step 18; PAY-9039 is its duplicate (CF-01) | Step 18 `payment-matches.csv` |

## Not known today

- Whether Ben has contacted any customer about CF-01 to CF-05.
- Whether Rosa has decided on the Harbourline hold or payment plan (CF-07), the Station Square email (CF-06) or a Brickyard credit note (CF-08).
- Which reminders, if any, were already sent before 2 Nov (CF-09).
- Anything that arrived after 2 Nov 2026. The first run that reads this file adds what it finds to the run log.

## Run log (newest at the bottom; a run adds one line and never edits an earlier one)

| Date and time | Job | Input | Result | By |
| --- | --- | --- | --- | --- |
| 2026-11-02 | Case file created | Step 9 `test-and-approval.md`, `corrections.csv`; step 18 `summary-for-rosa.md`, `review.md`; the Authority Envelope and Role Contract | 12 open items, 5 unallocated payments (1,917.76), 6 closed | Claude, step 21 instruction 3. Not yet checked by me against the sources |
| 2026-11-02 (run on 2026-12-24) | Monday report | `payments-week-44.csv` (42 payments, 31,367.91) | STOPPED: `work/brief.md` and `work/authority-envelope.md` are missing. No report written; no open item checked or changed | Claude |
| 2026-11-02 (run on 2026-12-26) | Monday report | `payments-week-44.csv` (42 payments, 31,367.91) | STOPPED: `work/brief.md` and `work/authority-envelope.md` are still missing. No report written; no open item checked or changed | Claude |
