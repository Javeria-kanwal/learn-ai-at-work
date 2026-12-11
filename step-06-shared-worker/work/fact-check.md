# Fact check — final bank summary

**Basis checked:** `bank-summary(2).md`, `figures(4).csv`, `customers.csv`, and `credit-and-collections-policy(2).md` (Policy v4.0). CSV row numbers below count the header as row 1. Each entry is one figure or policy/source claim from the summary. The final column is intentionally blank for the reviewer to complete.

| Figure or claim in bank summary | Exact source and support | Confirmed by me |
|---|---|---|
| Reporting date: Monday 2 November 2026 | `figures.csv`: invoice `due_date` and `days_overdue` pairs support this snapshot date (for example INV-4207, row 27: due 2026-10-04 and 29 days overdue; INV-4247, row 2: due 2026-11-04 and -2 days/not yet due). The CSV has no separate report-date field. | |
| Total owed: 36,878.25 | `figures.csv`, row 48: `Total still open (incl. disputed)` = 36878.25. | |
| 40 open invoices | `figures.csv`, rows 2–41: 40 invoice records (section=`Invoice`); disputed INV-4199 is included. | |
| Overdue: 18,849.70 | `figures.csv`, band-total rows 43–46: 1–30 (12,441.91) + 31–60 (3,908.97) + 61–90 (1,414.76) + disputed (1,084.06) = 18,849.70. | |
| 16 overdue invoices | `figures.csv`, rows 26–41: 11 in age_band `1-30`, 3 in `31-60`, 1 in `61-90`, and 1 in `Disputed` = 16. | |
| Overdue is 51.1% of total | Calculation from `figures.csv` row 48 total 36,878.25 and overdue bands in rows 43–46: 18,849.70 ÷ 36,878.25 = 51.1% rounded to one decimal. | |
| Remaining 18,028.55 is not yet due | `figures.csv`, row 42: band total `Not yet due` = 18,028.55. | |
| Figures do not specify a currency; amounts shown without currency designation | `figures.csv`, header row 1 and all data rows: `amount_open` is numeric and there is no currency field or currency code. | |
| Not yet due: 24 invoices | `figures.csv`, rows 2–25: 24 invoice records with age_band `Not yet due`; corroborated by band-total row 42. | |
| Not yet due amount: 18,028.55 | `figures.csv`, band-total row 42 (`Not yet due`). | |
| Not yet due share: 48.9% | Calculation from `figures.csv` row 42 amount 18,028.55 ÷ row 48 total 36,878.25 = 48.9% rounded to one decimal. | |
| 1–30 days overdue: 11 invoices | `figures.csv`, rows 26–36: 11 invoice records with age_band `1-30`. | |
| 1–30 days overdue amount: 12,441.91 | `figures.csv`, band-total row 43 (`1-30`). | |
| 1–30 days overdue share: 33.7% | Calculation from `figures.csv` row 43 amount 12,441.91 ÷ row 48 total 36,878.25 = 33.7% rounded to one decimal. | |
| 31–60 days overdue including disputed: 4 invoices | `figures.csv`, rows 37–39 contain 3 invoices with age_band `31-60`; row 41 is INV-4199 with age_band `Disputed` and 33 days overdue. Four invoices in all when disputed is included in the 31–60 day ageing presentation. | |
| 31–60 days overdue including disputed amount: 4,993.03 | `figures.csv`, band-total row 44 (`31-60`) = 3,908.97 plus disputed-total row 47 = 1,084.06; total 4,993.03. | |
| 31–60 days overdue including disputed share: 13.5% | Calculation from `figures.csv` rows 44 and 47 (combined 4,993.03) ÷ row 48 total 36,878.25 = 13.5% rounded to one decimal. | |
| 61–90 days overdue: 1 invoice | `figures.csv`, row 40: INV-4141, age_band `61-90`; corroborated by band-total row 45. | |
| 61–90 days overdue amount: 1,414.76 | `figures.csv`, band-total row 45 (`61-90`). | |
| 61–90 days overdue share: 3.8% | Calculation from `figures.csv` row 45 amount 1,414.76 ÷ row 48 total 36,878.25 = 3.8% rounded to one decimal. | |
| Over 90 days overdue: 0 invoices | `figures.csv`, band-total row 46 (`Over 90`) = 0.00; no invoice records have age_band `Over 90`. | |
| Over 90 days overdue amount: 0.00 | `figures.csv`, band-total row 46 (`Over 90`). | |
| Over 90 days overdue share: 0.0% | Calculation from `figures.csv` row 46 amount 0.00 ÷ row 48 total 36,878.25 = 0.0%. | |
| Total overdue table row: 16 invoices, 18,849.70, 51.1% | Invoice count from `figures.csv` rows 26–41; amount from band-total rows 43–47; share calculated against row 48 total. | |
| Total owed table row: 40 invoices, 36,878.25, 100.0% | `figures.csv` rows 2–41 (40 invoice records) and row 48 (36,878.25). Share is total divided by itself = 100.0%. | |
| Disputed invoice INV-4199 | `figures.csv`, row 41: invoice INV-4199, customer Brickyard Bistro, age_band `Disputed`. | |
| INV-4199 amount: 1,084.06 | `figures.csv`, row 41, `amount_open` = 1084.06; also disputed-total row 47. | |
| INV-4199 is 33 days overdue | `figures.csv`, row 41, `days_overdue` = 33. | |
| INV-4199 is included in the 31–60 day presentation | `figures.csv`, row 41 shows `days_overdue` 33 and age_band `Disputed`; the separate disputed band total is row 47. The ageing placement is a calculation/presentation choice, not the CSV's literal age_band label. | |
| Policy pauses reminders on a disputed invoice until settled | Policy v4.0, section 6.2, sentence 1: “Reminders stop for a disputed invoice until the dispute is settled.” | |
| Disputed amount remains part of overdue balance | `figures.csv`, row 41 shows INV-4199 as an open invoice with 1,084.06 and 33 days overdue; row 48 total still open explicitly includes disputed. Policy v4.0, Appendix B, definition of “Overdue”: “past the due date and not fully paid.” | |
| Source figures do not record whether reminders or collection actions have been completed | `figures.csv`, header row 1 and invoice rows 2–41 contain no reminder/action/status-completion field. This is a statement about the absence of such data in the supplied CSV. | |
| Harbourline Hotels Group is the largest customer exposure | Aggregate the customer amounts in `figures.csv` rows 2–41 by `customer`; Harbourline's five invoices (rows 27, 35, 37, 38 and 40) total 10,211.79, the largest customer total in those invoice records. | |
| Harbourline exposure: 10,211.79 | `figures.csv`, Harbourline invoice rows 27 (2,852.39), 35 (2,245.74), 37 (1,115.12), 38 (2,583.78), and 40 (1,414.76); sum = 10,211.79. | |
| Harbourline is 27.7% of total amounts owed | Calculation from Harbourline invoice rows 27, 35, 37, 38 and 40 (10,211.79) ÷ `figures.csv` row 48 total 36,878.25 = 27.7% rounded to one decimal. | |
| Harbourline is 54.2% of overdue balances | Harbourline's five invoice rows 27, 35, 37, 38 and 40 total 10,211.79 and all are overdue; divide by overdue total 18,849.70 derived from `figures.csv` rows 43–47 = 54.2% rounded to one decimal. | |
| Harbourline has five open invoices | `figures.csv`, Harbourline invoice rows 27, 35, 37, 38 and 40 (five records). | |
| All five Harbourline invoices are overdue | `figures.csv`, Harbourline rows 27, 35, 37, 38 and 40 have `days_overdue` 29, 5, 58, 38 and 72 respectively; all are greater than zero. | |
| Harbourline oldest invoice is INV-4141 | `figures.csv`, Harbourline row 40: INV-4141 has 72 days overdue, the greatest age among Harbourline's five invoice rows. | |
| INV-4141 amount: 1,414.76 | `figures.csv`, row 40, `amount_open` = 1414.76. | |
| INV-4141 is 72 days overdue | `figures.csv`, row 40, `days_overdue` = 72. | |
| Account hold when any invoice is more than 60 days overdue | Policy v4.0, section 4.1, first bullet: “any invoice is more than 60 days overdue.” | |
| Credit Controller proposes a hold | Policy v4.0, section 4.3, sentence 1: “The Credit Controller proposes a hold.” | |
| Finance Manager approves a hold | Policy v4.0, section 4.3, sentence 2: “The Finance Manager approves it.” | |
| Figures do not show whether a Harbourline hold has been approved | `figures.csv`, header row 1 and Harbourline invoice rows 27, 35, 37, 38 and 40 contain no hold-approval field or approval record. | |
| Summary says Harbourline's credit limit is not included in supplied figures | **Not supported by the supplied sources.** `customers.csv`, row 2, customer C001, Harbourline Hotels Group, `credit_limit` = 25000. Policy v4.0, section 3.2, sentence 1, identifies `customers.csv` as the authoritative source of customer limits. The summary's assertion is contradicted by this supplied customer row. | |
| Policy version 4.0 | Policy document, metadata table, row labelled `Version` (section heading/metadata before section 1), value `4.0`. | |
| Policy effective date: 1 March 2026 | Policy document, metadata table, row labelled `Effective from`, value `1 March 2026`. | |
| Standard payment terms: 30 days from invoice date | Policy v4.0, section 2.1, sentence 1: “Our standard payment terms are 30 days from the invoice date.” | |
| Reminder thresholds are counted in days after due date | Policy v4.0, section 5.1, opening sentence: “Overdue invoices are chased on this schedule, counted in days after the due date.” | |
| 7 days: friendly reminder email | Policy v4.0, section 5.1, table row `7` / action `Friendly reminder email` / responsible role `Credit Controller`. | |
| 21 days: second reminder with account statement | Policy v4.0, section 5.1, table row `21` / action `Second reminder, with a statement of the account` / responsible role `Credit Controller`. | |
| 35 days: phone call to customer's accounts contact | Policy v4.0, section 5.1, table row `35` / action `Phone call to the customer's accounts contact` / responsible role `Credit Controller`. | |
| 45 days: final notice signed by Finance Manager | Policy v4.0, section 5.1, table row `45` / action `Final notice, signed by the Finance Manager` / responsible role `Finance Manager`; also section 11 table row `Final notice (45 days)`. | |
| 60 days: account placed on hold | Policy v4.0, section 5.1, table row `60` / action `Account placed on hold (section 4)` / responsible role `Finance Manager`. Read together with section 4.1, which states the hold trigger as **more than** 60 days overdue. | |
| 8 invoices have passed the 7-day threshold in 1–30 band | `figures.csv`, rows 26–36 (1–30 band): days_overdue values 29, 29, 19, 17, 16, 15, 9, 8, 5, 5, 2; 8 records are at least 7 days overdue. Threshold is Policy v4.0, section 5.1, table row `7`. | |
| 2 invoices have passed the 21-day threshold in 1–30 band | `figures.csv`, rows 26–36: only the two 29-day records (INV-4206 and INV-4207) are at least 21 days overdue. Threshold is Policy v4.0, section 5.1, table row `21`. | |
| 3 non-disputed invoices in 31–60 band have passed 35-day phone threshold | `figures.csv`, rows 37–39: three non-disputed invoices with days_overdue 58, 38 and 37; all are at least 35 days. Threshold/action is Policy v4.0, section 5.1, table row `35`. | |
| 1 non-disputed invoice in 31–60 band has passed 45-day final-notice threshold | `figures.csv`, rows 37–39: only the 58-day invoice (INV-4161) is at least 45 days overdue. Threshold/action is Policy v4.0, section 5.1, table row `45`. | |
| INV-4141 has passed the 60-day hold trigger | `figures.csv`, row 40: INV-4141 is 72 days overdue; Policy v4.0, section 4.1, first bullet, requires more than 60 days overdue. | |
| Threshold counts are not evidence actions were carried out | Policy v4.0, section 5.2, sentence 1, says reminders are checked against the ledger before they are sent; section 5.3 says a person reads and sends every message. `figures.csv` contains age data but no completed-action field. | |
| No reminders for paid, credited or disputed invoices | Policy v4.0, section 5.2, sentence 2: “A reminder is never sent for an invoice that has been paid, credited or disputed.” | |
| A person must check and send every customer message | Policy v4.0, section 5.3, sentence 2: “A person reads and sends every customer message.” | |
| Tools may not send reminders automatically | Policy v4.0, section 5.3, sentence 1: “No reminder may be sent by any tool automatically.” | |
| Account also placed on hold if balance is more than 10% over credit limit | Policy v4.0, section 4.1, second bullet: “the balance is more than 10 percent over the credit limit.” | |
| Harbourline credit limit is 25,000 (relevant to checking the summary's credit-limit statement) | `customers.csv`, row 2: C001, Harbourline Hotels Group, `credit_limit` = 25000. | |
| No new orders delivered on credit while account is on hold | Policy v4.0, section 4.2, sentence 1: “While an account is on hold, no new orders are delivered on credit.” | |
| Only Finance Manager may lift a hold | Policy v4.0, section 4.4, sentence 1: “Only the Finance Manager may lift a hold…” | |
| Hold may be lifted once cause cleared or written payment plan agreed | Policy v4.0, section 4.4, sentence 1, remainder: “…only when the cause in 4.1 has been cleared or a written payment plan has been agreed.” | |
| Unallocated payments: 2,413.22 | `figures.csv`, row 49: `Total unallocated` = 2413.22. | |
| Unallocated payments are not included in open-invoice total | `figures.csv`, row 48 is `Total still open (incl. disputed)` = 36,878.25 and row 49 separately records `Total unallocated` = 2,413.22. | |
| Unallocated payments must be recorded separately and not applied by guesswork | Policy v4.0, section 8.1, sentence 1: payment more than invoice or not matchable is recorded in unallocated payments account; sentence 2: “It is never applied to an invoice by guesswork.” | |
| Sources line: figures.csv; credit-and-collections-policy.md | Source files actually used for the figures and policy statements are `figures(4).csv`, `customers.csv`, and `credit-and-collections-policy(2).md`; the summary's source line omits `customers.csv` despite relying on a claim about the absence of credit-limit data. | |
