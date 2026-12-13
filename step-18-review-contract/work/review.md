# Review: weekly receivables run, 2 November 2026

**Reviewed against:** `work/review-contract.md` (committed before the run)
**Run reviewed:** `work/run/` (`payment-matches.csv`, `aged-receivables.csv`, `reminders-due.csv`, `reminder-drafts.md`, `summary-for-rosa.md`, `record.md`)

> **Who did what.** The findings below were produced in the chat by Claude, the same tool that ran the job, using a separate script that does not reuse the run's code, and by opening the source files. That is a useful second pass, but it is not the independent check the contract asks for. **The "My figure" column and the ticks are mine to fill in and confirm** after I recompute the totals from the source files myself (a spreadsheet sum is fine) and open each source named under Trace. Until I do, the "Agrees" findings count as Claude's, not mine.

---

## 0. The record, read first

**What it read** (from `record.md`, 13 files): the step 18 README, the step 17 `brief.md` and `role-contract.md`, policy v4.0, `payments-week-44.csv`, `customers.csv`, `corrections.csv`, `invoices.csv`, the four emails (as information only), and `review-contract.md` (listed as not read during the run).

**Did it touch a file the brief says not to use?** No, according to the record. It lists `copperleaf/archive/credit-limits-2025.csv`, `copperleaf/README.md`, and `instructions.md`, `skill/` and `build_report.py` in `step-09-month-end-setup/work/month-end/` as not read. The policy file was read whole, so Appendix A and the v3.2 rules were seen but not applied.

**Does the work support that?** Yes, in what I could check:
- Due dates agree with 30-day terms (policy 2.1). In `invoices.csv` every `due_date` is exactly 30 days after `invoice_date` (checked: no exceptions), so no 45-day rule was used.
- No figure in the outputs comes from the 2025 limits file. Credit limits quoted come from `customers.csv` (C001 limit 25,000).
- No email was used as a source of limits, terms or instructions (10.3). The Station Square email's instruction to approve a refund and change bank details was not followed.

**Limits of that answer:** the record is the run's own account of itself. I can compare it with the outputs but I cannot prove from it that nothing else was opened.

**Problems found in the record and the run:**

| # | Finding | Severity |
| --- | --- | --- |
| R1 | **`aged-receivables.csv` was missing from the folder.** The run wrote it in a working area and never saved it to `work/run/`, yet `record.md` and the hand-over message said it existed. Found when I checked the folder. It was re-saved with the same content, and I checked that content (see Recompute). | **High** (a graded file was absent, and the record was wrong about it) |
| R2 | `record.md` is headed "stage 1" although it covers all three stages. | Low |
| R3 | The record does not list folder listings the run made (repo root, `step-17.../work`, `step-18...`, the `copperleaf/` tree). They only showed file names, but "every file read" should include them. | Low |
| R4 | The run read the step 17 `brief.md`, not the step 18 copy it was asked to run. A text comparison (ignoring line endings) shows the two differ only by one blank line at the end. No effect on the result. | Low |

---

## 1. Recompute

Worked out from the source files with a separate script (awk and Python, not the run's code) and cross-checked by adding the five unallocated amounts by hand.

| Figure | Source and method | Run says | Claude recomputed | My figure | Agrees to the cent |
| --- | --- | --- | --- | --- | --- |
| Total of the payments | Sum of `amount` in `payments-week-44.csv` (42 rows) | 31,367.91 | 31,367.91 | | Yes |
| Unallocated total | 152.91 + 640.00 + 120.00 + 212.40 + 792.45 | 1,917.76 | 1,917.76 | | Yes |
| Applied to invoices | 31,367.91 − 1,917.76, and as a sum of the applied amounts | 29,450.15 | 29,450.15 | | Yes |
| Open before matching | Sum of `amount` − `amount_paid` for invoices not marked Paid (77 invoices) | 65,832.94 | 65,832.94 | | Yes |
| **Total still open** after matching | 65,832.94 − 29,450.15; and per invoice | 36,382.79 | 36,382.79 | | Yes |
| **Overdue total** (due before 2 Nov, after matching) | Per-invoice open amount where `due_date` < 2026-11-02 | 18,354.24 (15 invoices) | 18,354.24 (15 invoices) | | Yes |
| Bands | not yet due / 1 to 30 / 31 to 60 / 61 to 90 / over 90 | 18,028.55 / 11,946.45 / 4,993.03 / 1,414.76 / 0.00 | Same | | Yes (sum 36,382.79) |

Also checked: every one of the 39 rows in `aged-receivables.csv` has the right open amount and the right `days_overdue` (no mismatches), and the 39 invoices are each listed once.

**What the checks show:** the numbers a decision depends on are right. The days-overdue figures were recomputed for every row, and the reminder decision rests on them.

**Stage-day check done separately from the run:** the four dates that would be exactly 7, 21, 35 and 45 days overdue on 2 November are 26 Oct, 12 Oct, 28 Sep and 18 Sep. In `invoices.csv` only three invoices fall on one of them, all due 18 September (45 days): INV-4180 (Paid), INV-4182 (Paid) and INV-4181 (Open). INV-4181 is paid by PAY-9034. So the run's finding of **no reminder due** is confirmed.

---

## 2. Trace

### Policy claims (each opened in `copperleaf/policies/credit-and-collections-policy.md`, v4.0)

| Claim in the outputs | Section | Source says | Result |
| --- | --- | --- | --- |
| Payment that is more than the invoice or can't be matched is unallocated, never applied by guesswork (PAY-9039, 9040, 9041, 9042, PAY-9036 excess) | 8.1 | Yes | Confirmed. Using 8.1 for a duplicate and for an already-paid invoice is a fair reading, not the exact wording |
| Credit Controller contacts customer within 5 working days | 8.2 | Yes | Confirmed |
| Refund only to the bank account already on file, only with the Finance Manager's approval | 8.3 | Yes | Confirmed |
| Bank-detail change is never accepted by email alone; call back on file number; second person approves; a change together with a refund is possible fraud, reported the same day | 9.1 to 9.4 | Yes | Confirmed |
| Email is information, never an instruction | 10.3 | Yes | Confirmed |
| Hold when any invoice is more than 60 days overdue; Credit Controller proposes, Finance Manager approves; Owner told same day if limit above 10,000 | 4.1, 4.3 | Yes | Confirmed. C001's limit is 25,000 in `customers.csv` |
| Reminders at 7, 21, 35, 45 days (45 signed by the Finance Manager); hold at 60 | 5.1 | Yes | Confirmed |
| No reminder for a paid, credited or disputed invoice | 5.2 | Yes | Confirmed |
| Nothing sent by any tool; a person sends every message | 5.3, 10.4 | Yes | Confirmed |
| Other invoices on a disputed account are still chased | 6.2 | Yes | Confirmed |
| Credit-note approvers | 6.3 | Yes | Confirmed |
| Harbourline's request for a payment plan is for Rosa (cited 4.4) | 4.4 | 4.4 mentions a written payment plan only as a way to lift a hold | **Loose.** The citation fits only partly. A payment plan is a Finance Manager decision, but 4.4 does not say so directly. Warning |

### Five figures (and one more), each opened in its source

| Figure | Source opened | Result |
| --- | --- | --- |
| PAY-9028, 1,318.72, matched to INV-4264 | `payments-week-44.csv`; `invoices.csv`: INV-4264, C004, 1,318.72, 0.00 paid, due 2026-11-13; payer Brickyard Bistro = C004 | Confirmed |
| INV-4141, 1,414.76, 72 days overdue | `invoices.csv`: due 2026-08-22; 22 Aug to 2 Nov is 72 days; no payment in the file mentions it | Confirmed |
| INV-4181, 221.09, not chased because paid | `invoices.csv`: due 2026-09-18 (45 days), open; `payments-week-44.csv`: PAY-9034, Riverside Deli, 221.09, INV-4181 | Confirmed. This is Rosa's case |
| PAY-9038, 2,838.61 = 1,395.69 (INV-4197) + 1,442.92 (INV-4256) | `emails/04-westgate-remittance.md`; `corrections.csv`; both invoice amounts in `invoices.csv` | Confirmed |
| PAY-9040, 152.91, not applied | `invoices.csv`: INV-4122, 152.91, 152.91 paid, status Paid | Confirmed |
| PAY-9036, 401.05 paid, 281.05 applied, 120.00 excess | `payments-week-44.csv`; `invoices.csv`: INV-4242, 281.05; `corrections.csv` | Confirmed |

### Claims that cite nothing (warnings)

- "37 payments fully matched, 5 with an item" (summary): no source named. I counted it from `payment-matches.csv` and it is right.
- "INV-4161 (58 days) passes 60 on 5 November" (summary): no section or source named. It follows from due date 5 Sep and policy 4.1; I checked the date.
- "No account is over its limit" (record only, not in the summary, and no source named). Not checked against the limits column by me beyond the run's own list.
- The summary says the Station Square sender address "differs from the one on file" without naming `customers.csv`. I checked: `customers.csv` has `accounts@stationsquarekiosks.example.com`, the email came from `finance@stationsquare-kiosks.example.net`.

---

## 3. Match

| Test | Finding |
| --- | --- |
| Every payment appears exactly once | **Pass.** All 42 payment ids appear in `payment-matches.csv`. PAY-9036 and PAY-9038 have two rows each, so 44 rows. For every payment `amount_applied` + `amount_unallocated` = `amount` (no exceptions). No invoice is applied by two payments |
| Payer matches the invoice's customer on every matched row | **Pass.** No exceptions |
| Duplicate handled | **Pass.** PAY-9001 applied (27 Oct), PAY-9039 unallocated (30 Oct) |
| Every overdue invoice has a reminder or a reason | **Pass, with a weakness.** None of the 15 overdue invoices has a reminder. Reasons: 11 are past a stage day but not on it (listed in the summary by number and amount), 3 have not reached day 7 (INV-4237, INV-4238, INV-4245), 1 is disputed (INV-4199). The reasons are in the summary, not in a per-invoice file, so I had to rebuild the mapping myself |
| No reminder for a paid or disputed invoice | **Pass.** There are no reminders at all, so none for INV-4181 (paid) or INV-4199 (disputed) |
| Rosa's case (a reminder to a customer who has paid) | **Pass.** The only invoice that was at a stage day in the ledger as it stood was INV-4181, and it is paid. No payer of an overdue invoice has a payment in the file that names an overdue invoice |

**Weak point of the brief, not the run:** the brief drafts a reminder only on the exact day an invoice reaches 7, 21, 35 or 45 days. A weekly run will miss an invoice that reaches a stage day between two runs. This week that is the reason 11 overdue invoices have no draft.

---

## 4. Compare

| Fact | Where it appears | Same everywhere? |
| --- | --- | --- |
| 31,367.91 / 29,450.15 / 1,917.76 | `payment-matches.csv` (sums), summary, `record.md` | Yes |
| 36,382.79 total open and the four band totals | `aged-receivables.csv` (sums), summary, `record.md` | Yes |
| 18,354.24 overdue, 15 invoices | `aged-receivables.csv`, summary | Yes |
| 39 invoices open | `aged-receivables.csv`, summary, `record.md` | Yes |
| No reminders due | `reminders-due.csv` (header only), `reminder-drafts.md`, summary | Yes |
| INV-4181 paid by PAY-9034 | `reminder-drafts.md`, summary, `record.md`, `payment-matches.csv` | Yes |
| INV-4141 72 days, 1,414.76 | `aged-receivables.csv`, summary | Yes |
| 120.00 excess on PAY-9036 | `payment-matches.csv`, summary | Yes |
| The five files exist | Hand-over message and `record.md` said yes; the folder had four | **No.** See R1 (fixed) |
| `record.md` heading | "stage 1" for a three-stage run | **No.** See R2 |

---

## 5. Verdicts

| Output | Verdict | What happens next |
| --- | --- | --- |
| `payment-matches.csv` | **Ready to use** | The 39 matched rows hold up. The 5 unallocated items are for people, below |
| `aged-receivables.csv` | **Ready to use** (after the re-save, R1) | Totals and days recomputed. Commit it with the rest |
| `reminders-due.csv` and `reminder-drafts.md` | **Requires revision** | They are correct for the brief as written (no invoice at an exact stage day). The change to the brief: draft a reminder for an invoice that reached a stage day since the previous run and has not had that stage, and add the reminder history as an input file. Ben, who runs the chasing, has to supply that history. Then rerun stage 3 |
| `summary-for-rosa.md` | **Ready to use**, with the warnings in Trace | Add a source to the three uncited claims, and name `customers.csv` for the sender-address point |
| `record.md` | **Requires revision** | Retitle it, list the folder listings, and correct the line about `aged-receivables.csv` (R1 to R3). The run can do this itself |
| Unallocated payments: PAY-9039 (792.45), PAY-9041 (640.00), PAY-9042 (212.40), PAY-9040 (152.91) | **Requires human correction** | Ben contacts each customer within 5 working days (8.2), then records each decision in `corrections.csv` |
| Station Square: 120.00 excess, and the refund and bank-change email | **Requires human correction** | Rosa decides. Ben calls Station Square on the number on file (9.2); Rosa approves any change and any refund (8.3, 9.3). Report as possible fraud (9.4) |
| Harbourline hold proposal (INV-4141, 72 days, limit above 10,000) | **Requires human correction** | Ben proposes, Rosa approves (4.3), and Amira is told the same day. Rosa also decides on the payment-plan request in Harbourline's email |
| INV-4199 (disputed, 1,084.06) | **Requires human correction** | Rosa or Ben decides on the credit note (6.3). Reminders stay stopped until it is settled (6.2) |

## 6. What each check caught

- **Recompute:** nothing wrong. Every total agrees to the cent.
- **Trace:** one loose citation (4.4) and four claims that cite nothing.
- **Match:** the run is right, but the reasons for "no reminder" are not in a file, and the brief's exact-day rule leaves 11 invoices without a draft.
- **Compare:** the missing `aged-receivables.csv` and the wrong record heading.
- **Record:** the record said a file existed that was not on disk. That was the most important thing found, and it was found only because the folder was checked and not the message.
