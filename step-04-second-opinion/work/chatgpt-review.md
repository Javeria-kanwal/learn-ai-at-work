# Independent second review

I found **one material issue with the age-band presentation**, several points that need clarification or fuller policy context, and no obvious arithmetic errors in the headline totals or Harbourline figures.

I checked the summary against the uploaded `figures.csv`, `goal.md` and `credit-and-collections-policy.md`. Confidence below means how certain I am that the point is a genuine issue, not how important it is.

## 1. Material issue: the age bands do not add up to the overdue total

> “| 31-60 days overdue | 3 | 3,908.97 | 10.6% | 35-day phone call passed on all 3; 45-day final notice also passed on 1 |”

> “| Disputed (33 days overdue; included in overdue total) | 1 | 1,084.06 | 2.9% | Reminders paused while the dispute is open |”

> “| **Total overdue (including disputed)** | **16** | **18,849.70** | **51.1%** |”

**What is wrong:** The disputed invoice is 33 days overdue, so it belongs in the 31–60-day age band as well as being disputed. The summary separates it from that age band. As presented, the four overdue age-band rows (1–30, 31–60, 61–90 and over 90) add to **17,765.64**, not **18,849.70**. The difference is exactly the disputed invoice, **1,084.06**.

The figures file identifies the invoice as disputed, but also records it as 33 days overdue. The policy pauses reminders for disputed invoices; it does not say that disputed invoices cease to be overdue or should be excluded from age bands. The goal specifically requires the age bands to add up to the overdue total.

**How sure:** Very high. This is a definite presentation issue against the stated goal. The disputed amount can be shown separately as a status note, but the age-band totals should still reconcile.

## 2. The policy-step column needs a clearer explanation of what it counts

> “| Age band | Invoices | Amount | Share of total owed | Policy steps passed (see below) |”

> “"Passed" means the invoice is older than that step's day count. The records used here do not show which steps have actually been carried out.”

**What is unclear:** “Policy steps passed” could be read as meaning that the company has completed the relevant collection action. The note helps by saying the records do not show which actions were carried out, but the column still combines age-based eligibility with action language.

The policy says reminders are not sent automatically, and a person must read and send each customer message. It also says reminders are never sent for invoices that have been paid, credited or disputed. An invoice being old enough to reach a threshold does not prove that the action was appropriate, approved or completed.

**How sure:** High. The qualification is present, so this is not a direct factual error. It remains a potential misreading for a bank reader.

## 3. The hold process omits who proposes and approves a hold

> “| 60 | Account placed on hold |”

> “Under the policy, an account is placed on hold when any invoice is more than 60 days overdue. INV-4141 meets that test.”

**What is missing:** The policy says the Credit Controller proposes a hold and the Finance Manager approves it. It also says the Owner is told the same day if the customer's credit limit is above 10,000. The summary explains that the records do not show whether a hold has been approved, but does not explain the approval process.

This matters because “account placed on hold” could sound automatic, while the policy specifies a decision and approval process. The summary also correctly notes that Harbourline's credit limit is not available, so it cannot establish whether the Owner-notification condition applies.

**How sure:** High. The policy wording is explicit; the omission is real, though the summary does not falsely claim a hold was approved.

## 4. The summary does not explain the handling of the unallocated receipt

> “A further 2,413.22 has been received but not yet matched to an invoice. It is not deducted from the figures above.”

**What is missing:** The policy says an unmatched payment is recorded in the unallocated payments account and must never be applied to an invoice by guesswork. It also says the Credit Controller contacts the customer within five working days to identify the payment.

The summary correctly says the receipt has not been deducted. It does not say what the policy requires next, or whether the five-working-day contact has happened. The latter cannot be established from the figures file.

**How sure:** High. The omission is supported by the policy. Whether the follow-up has occurred is unknown, not something the summary should assume.

## 5. The policy's credit-limit hold trigger is stated, but its practical application is limited

> “An account is also placed on hold if its balance is more than 10 percent over its credit limit.”

> “The records used here do not show whether a hold has been approved, and do not include Harbourline's credit limit.”

**What is unclear:** The summary states the second hold trigger accurately, and correctly says Harbourline's credit limit is unavailable. But it does not explicitly say that the credit-limit trigger cannot be assessed for Harbourline from the supplied records. The reader has to infer that from the two statements.

The policy defines the credit limit as coming from the customer list (`customers.csv`), which is not among the supplied source files for this review. It would be unsafe to infer that Harbourline is or is not over its limit.

**How sure:** High. The limitation is real; the summary does disclose the missing limit, but could connect that limitation more directly to the policy test.

## 6. The 30-day payment terms are stated as standard, but individual exceptions are not discussed

> “Copperleaf's standard terms are 30 days from the invoice date.”

**What is unclear:** The policy says different terms for a customer require the Owner's written approval and must be recorded on that customer's account. It also says no account currently has different terms. The summary's statement of standard terms is correct, but it does not mention the policy's exception rule or the fact that no accounts currently have different terms.

**How sure:** High confidence in the policy wording; low concern about the omission. This is not a factual error. The policy explicitly supports the 30-day statement, and the exception detail may be unnecessary in a short bank summary.

---

## Figures checked

I found no arithmetic discrepancy in these figures:

| Item | Summary | Check |
|---|---:|---|
| Total open invoices | 40 | Matches |
| Total owed | 36,878.25 | Matches |
| Not yet due | 18,028.55 | Matches |
| Overdue, including disputed | 18,849.70 | Matches |
| Overdue invoice count | 16 | Matches |
| Harbourline total | 10,211.79 | Matches |
| Harbourline share of total | 27.7% | Matches |
| Harbourline share of overdue | 54.2% | Matches |
| Unallocated receipt | 2,413.22 | Matches |

The five Harbourline invoice amounts and their overdue-day counts also match the figures file. INV-4141 is 72 days overdue, so it meets the policy's more-than-60-days hold trigger. The summary appropriately does not claim that a hold was actually approved.

The policy version, effective date, reminder thresholds, dispute treatment, manual sending requirement and 10%-over-credit-limit hold trigger are also accurately stated.

## Overall assessment

The most important correction is the age-band reconciliation: **the disputed 33-day invoice should be included in the 31–60-day age band, while also being identified as disputed.** As it stands, the summary's age-band figures do not add up to the overdue total, contrary to the goal's explicit requirement.

The other points are principally omissions or possible ambiguities, not evidence that the summary has invented figures or misstated the policy. I have not rewritten or edited the summary.
