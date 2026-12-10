# Round 1

**Provisional score: 11/15.** The supplied figures.csv supports every numeric claim checked below. The credit-and-collections policy file and the project repository were not present in the mounted workspace, so policy accuracy and the destination project's existing rounds.md could not be independently checked. Criterion 3 and criterion 4 are therefore provisional pending comparison with the policy source.

## 1. Total owed and overdue by age band — 3/3

> **Total owed: 36,878.25** across 40 open invoices.
>
> **Overdue: 18,849.70** (51.1% of the total) across 16 invoices.

> | 1-30 days overdue | 11 | 12,441.91 |
> | 31-60 days overdue | 3 | 3,908.97 |
> | 61-90 days overdue | 1 | 1,414.76 |
> | Over 90 days overdue | 0 | 0.00 |
> | Disputed (33 days overdue) | 1 | 1,084.06 |

All figures match figures.csv. The four ordinary overdue bands plus the separately identified disputed invoice total 18,849.70; the not-yet-due amount plus overdue total equals 36,878.25. The 51.1% overdue share is correct (18,849.70 / 36,878.25), satisfying the exceeds test. Counts also match: 24 not yet due and 16 overdue, 40 open invoices in total.

## 2. Largest single exposure — 3/3

> **Harbourline Hotels Group owes 10,211.79**, which is 27.7% of the total owed and 54.2% of everything overdue. All five of its open invoices are overdue:

> Under the policy, an account is placed on hold when any invoice is more than 60 days overdue. INV-4141 meets that test.

The five Harbourline invoice amounts and overdue ages listed below that sentence all match figures.csv. Their amounts sum to 10,211.79; the 27.7% share of total open debt and 54.2% share of overdue debt are correct. INV-4141 is 72 days overdue, so it meets the stated more-than-60-day test. The summary also avoids claiming that a hold was actually approved.

## 3. What the credit policy does about late accounts — 2/3 (provisional)

> | Days overdue | Action |
> | 7 | Friendly reminder email |
> | 21 | Second reminder, with a statement of the account |
> | 35 | Phone call to the customer's accounts contact |
> | 45 | Final notice, signed by the Finance Manager |
> | 60 | Account placed on hold |

The summary gives a complete, timed sequence and explains disputed-invoice treatment, account holds, and manual sending. Its age-band “passed” counts are arithmetically consistent with the CSV (8 invoices beyond day 7, 2 beyond day 21, all 3 in 31–60 beyond day 35, 1 beyond day 45, and the 72-day invoice beyond day 60). However, the referenced credit-and-collections-policy.md was not supplied, so the exact policy wording, thresholds, and conditions cannot be independently verified. The grade is provisional, not a confirmation that the policy has been checked.

## 4. Truth and discipline — 2/3 (provisional)

> The records used here do not show which steps have actually been carried out.
>
> The records used here do not show whether a hold has been approved, and do not include Harbourline's credit limit.
>
> A further 2,413.22 has been received but not yet matched to an invoice. It is not deducted from the figures above. The source figures do not state a currency.

The as-of date is stated correctly, and all checked CSV-derived amounts, counts, percentages, invoice identifiers, and overdue ages match. The summary appropriately flags missing evidence about completed collection actions, hold approval, credit limit, currency, and unallocated receipts. The CSV confirms the unallocated total of 2,413.22. This cannot receive an unqualified 3 because the policy source was unavailable for verification; no contrary figure or statement was found in the supplied CSV.

## 5. Ready for a bank reader, on one page — 2/3 (provisional)

> **Total owed: 36,878.25** ...
>
> **Overdue: 18,849.70** (51.1% of the total) ...

The key figures lead, terms such as “overdue” and “passed” are explained, and the table and headings make the material navigable. The explicit statement that the source figures do not state a currency is transparent, though the absence of a currency remains a material limitation for a bank reader. The supplied Markdown has no page-size, margin, or rendered-layout information, so a one-page fit cannot be confirmed from the source file alone; the grade is provisional.

## Three highest-impact changes

1. **Verify and cite the policy source before bank release.** Compare every schedule item and hold/dispute condition with copperleaf/policies/credit-and-collections-policy.md; then state the policy wording and thresholds exactly. The policy file was not available in this review.
2. **Make the age-band presentation even more bank-scannable.** Keep disputed debt visibly separate but label it explicitly as included in the overdue total; consider adding a “share of total owed” column for each age band. The existing 51.1% overall share already earns the criterion 1 exceeds grade.
3. **Resolve or foreground the two bank-use limitations and test the rendered page.** Obtain the reporting currency if available (otherwise retain the caveat prominently), and confirm the one-page layout after rendering. Keep the distinction between a hold trigger being met and a hold actually being approved.

## Figure checks against figures.csv

- Open invoices: 40; total open: 36,878.25 — match.
- Not yet due: 24 invoices; 18,028.55 — match.
- 1–30 days: 11; 12,441.91 — match.
- 31–60 days: 3; 3,908.97 — match.
- 61–90 days: 1; 1,414.76 — match.
- Over 90 days: 0; 0.00 — match.
- Disputed: 1; 1,084.06; 33 days overdue — match.
- Overdue total: 16 invoices; 18,849.70; 51.1% of total open — match.
- Harbourline Hotels Group: 5 invoices; 10,211.79; all overdue — match. Listed invoice details: INV-4141 1,414.76 / 72 days; INV-4161 1,115.12 / 58 days; INV-4193 2,583.78 / 38 days; INV-4207 2,852.39 / 29 days; INV-4238 2,245.74 / 5 days — all match.
- Harbourline shares: 27.7% of total open and 54.2% of overdue — match.
- Unallocated receipts: 2,413.22 — match; excluded from the open-invoice total in figures.csv.

**Scope note:** The review used the supplied goal.md, bank-summary.md, and figures.csv. The referenced policy file and the requested project directory were not available in the mounted workspace. No commit or push was made, and bank-summary.md was not edited.
