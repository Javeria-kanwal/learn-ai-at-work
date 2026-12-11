# Independent review of Step 06 bank summary

I reviewed the four supplied files independently:

- `goal(3).md` — Step 06 requirements and grading criteria.
- `bank-summary(1).md` — submitted summary.
- `figures(3).csv` — underlying invoice-level financial data.
- `credit-and-collections-policy(1).md` — Credit and Collections Policy v4.0.

I recalculated the financial totals and checked the individual invoice records rather than relying on the previous reviewer's grades.

## 1. Financial figures

The main financial figures are supported by the CSV.

| Item checked | Summary | Finding |
|---|---:|---|
| Total open invoices | 40 | Correct |
| Total owed | 36,878.25 | Correct |
| Total overdue | 18,849.70 | Correct |
| Not yet due | 18,028.55 | Correct |
| 1–30 days overdue | 12,441.91 | Correct |
| 31–60 days including disputed | 4,993.03 | Correct |
| 61–90 days overdue | 1,414.76 | Correct |
| Disputed invoice | 1,084.06 | Correct |
| Unallocated payments | 2,413.22 | Correct |

The Harbourline Hotels Group calculation also checks out:

- Total exposure: 10,211.79.
- Five open invoices.
- All five overdue.
- Oldest invoice: INV-4141, 72 days overdue.
- Share of total receivables: 27.7%.

## 2. Issues, omissions and recommendations

### Finding 1 — Unallocated payments treatment needs more detail

**Summary, line 35**

> "A further 2,413.22 is recorded as unallocated payments and is not included in the open-invoice total; the policy requires such payments to be recorded separately rather than applied to an invoice by guesswork."

**What is missing:** The policy also requires the Credit Controller to contact the customer within five working days to identify the payment.

**How to improve:** Include the five-working-day follow-up requirement.

**Confidence: High.** Policy reference: Section 8.2.

### Finding 2 — The alternative credit-hold trigger is explained, but its practical application is unclear

**Summary, line 33**

> "An account is also placed on hold if its balance is more than 10% over its credit limit."

**What is unclear:** The summary correctly states the policy, but does not explain that customer credit limits are maintained in `customers.csv`, not the invoice figures file. This means the reader cannot independently establish whether Harbourline also meets the alternative hold trigger.

**How to improve:** Explicitly identify the missing credit-limit data as a limitation.

**Confidence: High.** Policy references: Sections 3.1–3.2 and 4.1.

### Finding 3 — The disputed invoice presentation could be clearer

**Summary, line 9**

> "31–60 days overdue, including disputed | 4 | 4,993.03 | 13.5%"

**What is unclear:** The CSV categorises INV-4199 separately as `Disputed`, rather than assigning it to the `31–60` age-band category. Its 33 days overdue support its inclusion in that ageing band, but the table combines two different classifications.

**How to improve:** Show the disputed amount separately within the 31–60-day total.

**Confidence: High.**

### Finding 4 — The reminder policy explanation could mention other invoices on disputed accounts

**Summary, line 15**

> "The policy pauses reminders on a disputed invoice until the dispute is settled."

**What is missing:** Section 6.2 also says other invoices on the same customer account must still be chased.

**How to improve:** Clarify that the reminder suspension applies only to the disputed invoice, not the entire customer account.

**Confidence: High.**

### Finding 5 — The source reference is not sufficiently specific

**Summary, line 37**

> "Sources: figures.csv; credit-and-collections-policy.md."

**What is unclear:** The goal identifies specific source locations. The summary uses shortened filenames.

**How to improve:** Include the full source paths and policy version, making the figures easier to trace.

**Confidence: Medium.**

### Finding 6 — The 60-day hold wording deserves careful interpretation

**Summary, line 29**

> "60 days: account placed on hold."

**What is unclear:** Policy section 5.1 lists the 60-day stage, while section 4.1 describes the trigger as an invoice being *more than 60 days overdue*. The wording could imply a hold at exactly 60 days.

**How to improve:** Distinguish the scheduled 60-day action from the precise hold trigger in section 4.1.

**Confidence: Medium.**

## 3. Policy checks that passed

These statements are supported by Policy v4.0:

| Policy requirement | Result |
|---|---|
| Standard 30-day payment terms | Correct |
| 7-day friendly reminder | Correct |
| 21-day second reminder | Correct |
| 35-day telephone follow-up | Correct |
| 45-day final notice | Correct |
| 60-day hold schedule | Correct, with wording caveat |
| Disputed invoice reminder suspension | Correct |
| Finance Manager approves holds | Correct |
| Finance Manager lifts holds | Correct |
| No automatic reminder sending | Correct |

Policy references: Sections 2, 4, 5 and 6.

## 4. Final independent verdict

The submitted summary is financially accurate and substantially consistent with the supplied policy.

**Most important improvements:**

1. Clarify the disputed-invoice presentation.
2. Include the five-working-day unallocated-payment follow-up.
3. Improve the credit-limit and source-reference explanations.

No unsupported financial totals or incorrect customer exposure calculations were identified.

**Independence note:** This assessment is based on the newly uploaded source files and independent calculations. The summary was not edited, and the previous reviewer's grades were not used.
