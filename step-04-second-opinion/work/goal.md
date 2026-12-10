# Step 04 goal and grading guide

## Goal

A one-page summary of what Copperleaf's customers owe, written for Copperleaf's
bank, as of Monday 2 November 2026.

The summary must:

- give the total owed and how much of it is overdue, broken down by age band
- name the largest single exposure
- say what the credit policy does about late accounts
- be true to the figures in step-02-three-deliverables/work/claude/figures.csv
  and the policy in copperleaf/policies/credit-and-collections-policy.md
- contain nothing a bank reader would need explained

## Grading guide

Grade each criterion 1 (not yet), 2 (meets) or 3 (exceeds).

### 1. Total owed and overdue by age band

- **1 (not yet):** The total owed or the overdue amount is missing or does not
  match figures.csv, or the age bands are missing, merged, or wrong.
- **2 (meets):** The total owed, the total overdue, and the overdue amount in
  every age band all match figures.csv, and the bands add up to the overdue total.
- **3 (exceeds):** As for 2, and it also shows each band's share of the total
  owed, or the overdue share overall, so the bank sees the scale at a glance.
  The extra figures are correct and derived only from figures.csv.

### 2. Largest single exposure

- **1 (not yet):** The largest exposure is not named, or the wrong customer or
  amount is given.
- **2 (meets):** The correct customer and amount are named, and the summary says
  whether that amount is current or overdue.
- **3 (exceeds):** As for 2, and it puts the exposure in proportion (for
  example, its share of the total owed) and says how the credit policy applies
  to it, without speculating beyond the policy.

### 3. What the credit policy does about late accounts

- **1 (not yet):** The policy is not mentioned, is misstated, or describes
  steps the policy does not contain.
- **2 (meets):** The summary accurately states what the policy does as accounts
  become late, including the steps and timings it sets, in the policy's own terms.
- **3 (exceeds):** As for 2, and it links the policy steps to the age bands, so
  the bank can see which accounts are at which stage today. The link is
  accurate and adds no claims about outcomes.

### 4. Truth and discipline

- **1 (not yet):** Any figure or policy statement contradicts the source files,
  is invented, or is carried over from an earlier step without checking. The
  as-of date is missing or wrong.
- **2 (meets):** Every figure and statement can be traced to figures.csv or the
  policy. The as-of date is stated as Monday 2 November 2026. Nothing is
  predicted, promised or assumed.
- **3 (exceeds):** As for 2, and the summary says plainly where the source
  files are silent or limited (for example, a figure not available), instead
  of filling the gap.

### 5. Ready for a bank reader, on one page

- **1 (not yet):** It runs past one page, or it uses internal shorthand,
  undefined terms or unexplained abbreviations that the bank would need
  explained. The key numbers are hard to find.
- **2 (meets):** It fits on one page. Terms are plain or defined in passing,
  the key numbers come first, and a bank reader needs nothing explained.
- **3 (exceeds):** As for 2, and the structure makes it quick to read: the
  headline total and overdue figure first, a clean age-band table, and no
  padding. A bank reader could act on it without a follow-up question.

## Scoring

Maximum is 15. To count as done, every criterion must reach 2. A 1 on
criterion 1, 2, 3 or 4 means the summary is not safe to give to the bank, even
if the total is high.
