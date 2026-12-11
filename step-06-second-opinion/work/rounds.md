# Step 06 reviewer

## Round 1

**Overall: 13/15 — meets the completion standard (all five criteria score 2 or higher).**

Review basis: the supplied Step 06 goal and `bank-summary.md`, Credit and Collections Policy v4.0, and the available `figures.csv` copy. The requested source path `step-04-three-deliverables/work/claude/figures.csv` was not present in the accessible Library; I checked the available `/figures.csv` and `/figures(2).csv` copies, whose invoice records and totals match. The grades below therefore reflect a full check against that available matching data, with the path/provenance limitation recorded under criterion 4.

### 1. Financial position and overdue amounts — **3/3**

> “**Total owed: 36,878.25** across 40 open invoices. **Overdue: 18,849.70** across 16 invoices (51.1% of the total). The remaining **18,028.55** is not yet due.”

> “31–60 days overdue, including disputed | 4 | 4,993.03 | 13.5%”

The 40 invoice records total 36,878.25. The 24 not-yet-due invoices total 18,028.55; the 11 invoices 1–30 days overdue total 12,441.91; the three non-disputed 31–60-day invoices total 3,908.97; the one 61–90-day invoice totals 1,414.76; and the disputed invoice is 1,084.06 at 33 days overdue. Including that disputed invoice in the 31–60-day band gives four invoices and 4,993.03. The overdue total is 18,849.70 across 16 invoices. The stated shares (48.9%, 33.7%, 13.5%, 3.8%, and 51.1% overall) are correctly rounded against total owed. The disputed invoice is then explicitly identified in the following paragraph. This exceeds the criterion by showing useful proportions and distinguishing not-yet-due and disputed amounts.

### 2. Largest single customer exposure — **3/3**

> “**Harbourline Hotels Group is the largest customer exposure at 10,211.79**, representing 27.7% of total amounts owed and 54.2% of overdue balances.”

The five Harbourline invoices total 10,211.79. Its shares calculate to 27.7% of total owed and 54.2% of overdue balances. The summary also identifies that all five invoices are overdue, gives the oldest invoice (INV-4141, 1,414.76, 72 days overdue), and explains the relevant hold approval process without claiming that a hold has been approved.

### 3. Credit policy and late accounts — **2/3**

> “It schedules overdue follow-up by days after the due date: **7 days** … **21 days** … **35 days** … **45 days** … **60 days** …”

> “At 1–30 days overdue, 8 invoices have passed the 7-day threshold and 2 have passed the 21-day threshold. In the 31–60-day band, 3 non-disputed invoices have passed the 35-day phone-call threshold and 1 has passed the 45-day final-notice threshold.”

The reminder stages and counts match the policy and invoice ages, and the summary correctly distinguishes thresholds from actions actually completed. It also correctly explains that disputed invoices are not reminded and that a person must check and send messages. The grade is 2 rather than 3 because it omits the policy’s other hold trigger: a balance more than 10% over the customer’s credit limit. The line “Harbourline's credit limit is not included in the supplied figures” appropriately flags that the limit is unavailable, but the policy trigger itself should still be stated.

### 4. Accuracy and supporting evidence — **2/3**

> “The source figures do not record whether any reminder or collection action has actually been completed.”

> “Harbourline's credit limit is not included in the supplied figures.”

The financial amounts, invoice counts, age-band subtotals, customer exposure, percentages, disputed invoice details, and unallocated payments figure (2,413.22) agree with the available `figures.csv` copy. The policy version, effective date, payment terms, reminder thresholds, disputed-invoice treatment, approval roles, and hold treatment also agree with Policy v4.0. The summary is disciplined about unavailable information and does not imply actions occurred. I have not awarded 3 because the exact requested source path `step-04-three-deliverables/work/claude/figures.csv` was not accessible; the available root-level `figures.csv` and `figures(2).csv` copies match each other and the summary, but the requested path provenance could not be independently confirmed.

### 5. Bank-ready presentation — **3/3**

> “# Copperleaf Supply: customer balances, as of Monday 2 November 2026”

> “## Largest customer exposure”

> “## Credit and collections policy”

The summary is professionally structured, leads with the position and overdue split, uses a compact table, and separates the largest exposure and policy discussion into clear sections. It avoids unexplained abbreviations and explicitly says that the source does not specify a currency rather than inventing one. Its caveats about action status, credit limits, and disputed invoices are useful to a bank reader.

## Three changes that would most improve the summary

1. **State both policy hold triggers.** Add the policy rule that an account is also placed on hold when its balance is more than 10% over its credit limit, and say that this test cannot be assessed from the supplied figures because Harbourline’s limit is absent.
2. **Make the disputed split visible in the table.** Keep the 31–60-day total inclusive of the disputed invoice, but show its components explicitly: 3 non-disputed invoices / 3,908.97 plus disputed INV-4199 / 1,084.06. This makes clear that 17,765.64 of the overdue total is non-disputed and 1,084.06 is disputed.
3. **Add an explicit source line.** Identify the exact figures file and Credit and Collections Policy v4.0 (including the relevant sections) so a bank reviewer can trace the figures and policy treatment quickly. Confirm the intended `step-04-three-deliverables/work/claude/figures.csv` path when that source becomes accessible.

**Reviewer decision:** The summary meets the stated Step 06 completion standard, subject to the source-path verification limitation noted above. No edits were made to `bank-summary.md`.
