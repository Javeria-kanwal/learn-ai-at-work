# Test and approval: October month-end report

Run date: 2026-11-02. Policy version: 4.0. Report: `step-09-month-end-setup/work/month-end/october-report.md`. Status: DRAFT, not approved.

## 1. Comparison with the checked figures

**Reference used:** `step-05-behind-the-screen/start/figures.csv`, the bootcamp's checked copy. The file `step-04-three-deliverables/work/claude/figures.csv` does not exist in this folder, so it could not be used. I (Claude) have no record in this conversation of checking these figures in step 4, so the reference is the checked copy, not my earlier work.

**Method:** I summed `amount_open` in `figures.csv` by its `age_band`. I then compared it with the report invoice by invoice, using a copy of the script that also writes out its list of open invoices.

| Figure | Report | figures.csv | Agree |
| --- | --- | --- | --- |
| Total open | 36,878.25 | 36,878.25 | Yes |
| Not yet due | 18,028.55 | 18,028.55 | Yes |
| 1-30 | 12,441.91 | 12,441.91 | Yes |
| 31-60 | 3,908.97 | 3,908.97 | Yes |
| 61-90 | 1,414.76 | 1,414.76 | Yes |
| Over 90 | 0.00 | (no rows) | Yes |
| Disputed | 1,084.06 | 1,084.06 | Yes |
| Open invoices | 40 | 40 | Yes |

- Every invoice number, open amount and days overdue matched. No invoice appeared on only one side.
- **Which one is right:** nothing disagreed, so there was nothing to resolve. The two were produced separately, which is why the agreement is useful evidence.
- **Limit of this check:** it confirms the report matches the checked figures for this run date. It does not prove the figures themselves are right.

## 2. New test: the hold list against policy 4.1

**Question:** does the hold list match section 4.1 for every account with an invoice more than 60 days overdue?

**Method:** from `invoices.csv` alone, I listed every invoice not marked Paid that was more than 60 days overdue on 2026-11-02. I then checked it against the `payments-week-44.csv` payments that name it, without using the script's logic.

| Invoice | Customer | Days overdue | Week-44 payment | Should be held |
| --- | --- | --- | --- | --- |
| INV-4141 | Harbourline Hotels Group | 72 | none | Yes |
| INV-4118 | Station Square Kiosks | 85 | PAY-9016, 511.09, exact match | No, it is paid |

- **Result: pass.** The report holds Harbourline only (INV-4141, 72 days). Station Square is correctly left off, because its 85-day-old invoice was paid by PAY-9016.
- **Boundary:** no invoice is exactly 60 days overdue, so "more than 60" was not tested at its edge.
- **Second trigger (balance more than 10 percent over limit):** the highest balance against limit is The Lantern Room at 92.6 percent, so no account is over 110 percent. This is read from the report's top five, not tested separately.

## 3. For the approver

- Harbourline's limit is 25,000, above 10,000. If Rosa approves the hold, the policy says the Owner is told the same day (4.3). Nothing has been done.
- The report holds six unallocated payments totalling 2,413.22. The Credit Controller contacts those customers (8.2), not Claude.
- Two judgment calls are in the script: disputed invoices count towards the 60-day hold test, and a repeated payment is held rather than applied twice. Confirm they match Copperleaf's practice.

## 4. Approval

Not yet approved. Approved by (name and role): ______ Date: ______
