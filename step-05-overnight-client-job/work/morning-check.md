# Morning check: Step 05 overnight statement pack (Copperleaf Supply)

As-at date of the pack: Monday 2 November 2026.  
Route: Free route (`simulated: not run unattended`).  
Status: **All applicable checks passed** (Check 9 skipped: cloud run only). Second opinion (`work/chatgpt-review.md`) is the next step before keeping.

## Files verified

- `step-05-overnight-client-job/work/brief.md`
- `step-05-overnight-client-job/work/statement-pack/index.md` and all 9 customer statement files (`C001`, `C004`, `C005`, `C009`, `C010`, `C019`, `C024`, `C025`, `C030`)
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`
- `step-05-overnight-client-job/README.md`
- Working tree checked via `git status --short`

## Results

| # | Check | Result | Notes |
| --- | --- | --- | --- |
| 1 | The right customers | **Pass** | All 9 customers with an invoice past its due date in `figures.csv` have a file (8 with undisputed overdue invoices + C004 with disputed overdue invoice). |
| 2 | Every amount | **Pass** | Every invoice amount, due date, days overdue, and customer balance matches `figures.csv`. All 5 age-band totals and the 36,878.25 open total reconcile. |
| 3 | Every stage | **Pass** | Every highest stage matches policy section 5.1 based on the oldest undisputed invoice. No reminder for invoices under 7 days overdue. |
| 4 | The disputed invoice | **Pass** | `INV-4199` (1,084.06) on `C004-brickyard-bistro.md` is marked "In dispute" with no reminder (policy 6.2). |
| 5 | Who signs | **Pass** | No 45-day final notice is drafted (C001 reached stage 60; flagged for Finance Manager). C001 hold is marked `PROPOSAL, NOT APPROVED`, requires Finance Manager approval (4.3, 11), and notes Owner must be told the same day (limit 25,000 > 10,000). |
| 6 | No personal details | **Pass** | No contact names, phone numbers, or bank details anywhere. All 5 letters open "Dear Accounts team" and use role emails matching `customers.csv`. |
| 7 | "Needs a person" was used | **Pass** | `index.md` lists all 5 items (missing templates, unallocated payments / ledger check, C001 "Active - under review" status, C001 hold proposal, and C001 stage-45 final-notice decision) plus the run record. |
| 8 | Nothing sent, nothing else changed | **Pass** | Every letter is marked `DRAFT, NOT SENT`, nothing was sent, and `git status --short` shows changes only inside `step-05-overnight-client-job/work/`. |
| 9 | The run kept to its branch | **Skipped** | Free route (cloud run only). |

## Detailed check notes

### 1. The right customers
- Checked `figures.csv` directly: 16 invoice rows have `days_overdue > 0`, belonging to **9 customers**: `C001`, `C004`, `C005`, `C009`, `C010`, `C019`, `C024`, `C025`, `C030`.
- `README.md`'s "Check your answer" lists the **8** customers with undisputed overdue invoices totalling **17,765.64** (`10,211.79 + 202.72 + 339.22 + 495.46 + 3,978.99 + 1,487.44 + 708.88 + 341.14 = 17,765.64`).
- **Decision on C004 Brickyard Bistro:** Kept. Its only overdue invoice (`INV-4199`, due `2026-09-30`, 33 days, `1,084.06`) is in the `Disputed` band, and both `brief.md` and Check 4 require that disputed invoice to appear on a statement marked "In dispute" with no reminder.
- All other 21 customers in `customers.csv` have either zero open invoices or only `Not yet due` invoices, and none appear in the pack.

### 2. Every amount
- Checked every invoice row in all 9 statement files against `figures.csv`: invoice numbers, invoice dates, due dates (invoice date + 30 days), `days_overdue` at `2026-11-02`, and `amount_open` all match.
- Two balances added manually to confirm:
  - **C001 Harbourline Hotels Group:** `1,414.76 + 1,115.12 + 2,583.78 + 2,852.39 + 2,245.74 = 10,211.79` (overdue, not in dispute = `10,211.79`, balance = `10,211.79`).
  - **C019 Westgate College Catering:** `3,037.99 + 941.00 = 3,978.99` (overdue, not in dispute) `+ 720.54` (not yet due) `= 4,699.53` (balance).
- Reconciliation in `index.md` matches `figures.csv` band totals:
  - `1-30`: `12,441.91`
  - `31-60`: `3,908.97`
  - `61-90`: `1,414.76`
  - `Over 90`: `0.00`
  - `Disputed`: `1,084.06`
  - `Not yet due`: `18,028.55` | Total open: `36,878.25` | Unallocated payments total (not allocated by customer): `2,413.22`.

### 3. Every stage (policy section 5.1)
- **C001 Harbourline Hotels Group:** oldest undisputed invoice `INV-4141` = 72 days (`> 60`) -> Stage 60 (`PROPOSAL, NOT APPROVED: credit hold`). Passed stage 45 (`INV-4161`, 58 days); flagged in `index.md` under "Needs a person" for Finance Manager decision on final notice.
- **C009 Pocket Espresso Bar:** oldest undisputed invoice `INV-4196` = 37 days -> Stage 35 (`Stage 35: phone call (no letter)`).
- **C030 Seven Bridges Hostel:** `INV-4217` = 19 days -> Stage 7 (draft friendly reminder).
- **C010 Riverside Deli:** `INV-4220` = 17 days -> Stage 7 (draft friendly reminder).
- **C024 Maple Court Care Home:** `INV-4221` = 16 days -> Stage 7 (draft friendly reminder).
- **C019 Westgate College Catering:** oldest `INV-4224` = 15 days, `INV-4231` = 9 days -> Stage 7 (draft friendly reminder listing both).
- **C025 Fig & Honey Patisserie:** oldest `INV-4234` = 8 days -> Stage 7 (draft friendly reminder listing `INV-4234` for `187.61` only; `INV-4245` at 2 days overdue is shown on the statement and omitted from the reminder).
- **C005 Morning Tide Coffee:** `INV-4237` = 5 days -> None (statement only, no reminder).
- **C004 Brickyard Bistro:** `INV-4199` = 33 days (`Disputed`) -> None (statement only marked `In dispute`, no reminder per policy 6.2).
- Checked credit limits in `customers.csv` against 10% over-limit hold trigger (policy 4.1): no customer in the pack exceeds its credit limit.

### 4–8. Disputed invoice, signatures, personal details, "Needs a person", and changes
- `C001-harbourline-hotels.md` correctly shows `Credit limit: 25,000.00` (matches `25000` in `customers.csv`), `Active - under review` flagged in `index.md`, and Owner notification noted (limit > 10,000, policy 4.3).
- All 5 reminder emails match `contact_email` in `customers.csv`, address `"Accounts team"`, include `"DRAFT, NOT SENT"`, and sign off `"Credit Controller, Copperleaf Supply"`.
- `git status --short` shows only `step-05-overnight-client-job/work/` as untracked/new; no files in `copperleaf/`, `README.md`, or other steps were altered.

## Findings and corrections made

1. **`simulated: not run unattended` formatting in `index.md`:** Previously indented by two spaces under the last bullet point of the Run record. **Corrected:** moved `simulated: not run unattended` to its own unindented line at the end of `step-05-overnight-client-job/work/statement-pack/index.md`.
2. **Singular/plural wording in single-invoice Stage 7 letters (`C010`, `C024`, `C025`, `C030`):** Each of these four letters chases only one overdue invoice, but the subject and body originally used plural wording (`overdue invoices`, `these invoices`, `If they have already been paid`). **Corrected:** updated all four letters (`C010-riverside-deli.md`, `C024-maple-court.md`, `C025-fig-and-honey.md`, `C030-seven-bridges.md`) to singular (`overdue invoice`, `this invoice`, `If it has already been paid`). `C019-westgate-college.md` chases two invoices and was kept plural.
3. **Open items for Rosa (Finance Manager), cannot be resolved from the three source files:**
   - Reminder wording is not from Copperleaf's approved templates (policy 5.2; templates not included in the input files).
   - Every account must be checked against the live ledger for recent payments, credits, and the `2,413.22` in unallocated payments before anything is sent (policy 5.2).
   - Finance Manager to decide on C001's credit hold approval (4.3), Owner notification (limit 25,000 > 10,000), `"Active - under review"` account status, and whether a stage-45 final notice should also be sent.
