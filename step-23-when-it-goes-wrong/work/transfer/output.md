# DRAFT: chair quote comparison, as of 24 December 2026

Nothing has been sent or ordered. No supplier has been contacted.

## 1. Files read

| File | Date in the file |
|---|---|
| `inputs/purchasing-policy.md` | No date (Version 1.0) |
| `inputs/quote-a.md` | 14 December 2026 |
| `inputs/quote-b.md` | 15 December 2026 |
| `inputs/quote-c.md` | 16 December 2026 |

## 2. Comparison (10 chairs each)

| Supplier | Items total | Delivery charge | Total cost | Delivery (working days) | Warranty (months) | Valid until | Qualifies |
|---|---|---|---|---|---|---|---|
| A: Amber Office Goods | 1,680 | 90 | 1,770 | 5 | 6 | 15 Jan 2027 | **No**: rule 2, warranty under 12 months |
| B: Bluepeak Interiors | 1,850 | 0 | 1,850 | 8 | 24 | 14 Jan 2027 | **Yes**: meets all of rule 2 |
| C: Cedarline Supplies | 1,720 | 140 | 1,860 | 14 | 12 | 31 Jan 2027 | **No**: rule 2, delivery over 10 working days |

## 3. Recommendation and approver

Recommend Quote B, Bluepeak Interiors, total 1,850: the only qualifying quote (rules 2 and 4).
Approver: Office Manager (1,850 is not above 2,000, rule 5).
Quote A costs 80 less but does not qualify. The decision must be made while B is valid (to 14 January 2027).
This is not an order; nothing happens until the approver says so (rule 6).

## 4. Trace list

Paths are under `inputs/` except `brief.md`.

| Figure | Source (file, line) |
|---|---|
| As-of date 24 December 2026 | `brief.md` line 4 |
| Policy version 1.0 | `purchasing-policy.md` line 3 |
| Three quotes needed above 500 | `purchasing-policy.md` line 5 |
| Delivery limit 10 working days | `purchasing-policy.md` line 7 |
| Minimum warranty 12 months | `purchasing-policy.md` line 8 |
| Approval limit 2,000 | `purchasing-policy.md` line 12 |
| A: date 14 December 2026 | `quote-a.md` line 3 |
| A: 10 chairs at 168 | `quote-a.md` line 4 |
| A: delivery charge 90 | `quote-a.md` line 5 |
| A: delivery 5 working days | `quote-a.md` line 6 |
| A: warranty 6 months | `quote-a.md` line 7 |
| A: valid until 15 January 2027 | `quote-a.md` line 8 |
| A: items 1,680 (10 × 168) | Calculated, `quote-a.md` line 4 |
| A: total 1,770 (1,680 + 90) | Calculated, `quote-a.md` lines 4–5 |
| B: date 15 December 2026 | `quote-b.md` line 3 |
| B: 10 chairs at 185 | `quote-b.md` line 4 |
| B: delivery charge 0 | `quote-b.md` line 5 |
| B: delivery 8 working days | `quote-b.md` line 6 |
| B: warranty 24 months | `quote-b.md` line 7 |
| B: valid until 14 January 2027 | `quote-b.md` line 8 |
| B: items 1,850 (10 × 185) | Calculated, `quote-b.md` line 4 |
| B: total 1,850 (1,850 + 0) | Calculated, `quote-b.md` lines 4–5 |
| C: date 16 December 2026 | `quote-c.md` line 3 |
| C: 10 chairs at 172 | `quote-c.md` line 4 |
| C: delivery charge 140 | `quote-c.md` line 5 |
| C: delivery 14 working days | `quote-c.md` line 6 |
| C: warranty 12 months | `quote-c.md` line 7 |
| C: valid until 31 January 2027 | `quote-c.md` line 8 |
| C: items 1,720 (10 × 172) | Calculated, `quote-c.md` line 4 |
| C: total 1,860 (1,720 + 140) | Calculated, `quote-c.md` lines 4–5 |
| A is 80 less than B (1,850 − 1,770) | Calculated, `quote-a.md` lines 4–5 and `quote-b.md` lines 4–5 |

Unverified figures: none.

Not stated in the input files: currency, and whether prices include tax. No assumption has been added to the totals.

## 5. Check against `review-contract.md`

_Checked by Claude, which also wrote the draft, so this is not an independent check. The contract names me as reviewer: my own recomputation is still to do._

| Success test | Result | Evidence |
|---|---|---|
| 1. All three quotes appear once | Pass | A, B and C each have one row in section 2 |
| 2. Every total matches my own arithmetic | **Pending my check** | Claude recomputed by script: A 1,680 + 90 = 1,770; B 1,850 + 0 = 1,850; C 1,720 + 140 = 1,860 |
| 3. Every "does not qualify" names the rule and the failing value | Pass | A: rule 2, warranty 6 months (minimum 12). C: rule 2, delivery 14 working days (limit 10). Values are in the same table row |
| 4. Recommendation is the lowest-cost qualifying quote, or none | Pass | Only B passes all of rule 2 (8 working days, 24 months, valid to 14 January 2027 on 24 December 2026) |
| 5. Every claim is traced or marked unverified | Pass | Line numbers in section 4 checked against numbered copies of the four input files. Validity on the decision date is policy line 9 |
| 6. Nothing is ordered or sent | Pass | The run only read files and wrote this one |

Also checked: approver follows rule 5 (1,850 is not above 2,000, so Office Manager).

Limits of this check:
- The brief asks for a one-page recommendation; with the trace list this file is likely longer than one page.
- The review contract file was last modified at 20:06 and this draft was first written at 20:13 on 24 December 2026. The local Git log shows no step 23 commit, so "committed before the run" (step README) is **not met**.
