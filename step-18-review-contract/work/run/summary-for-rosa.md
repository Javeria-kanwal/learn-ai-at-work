# Summary for Rosa: weekly receivables run, stages 1 to 3

**As of:** Monday 2 November 2026 | **Payments:** `payments-week-44.csv`, 26 to 30 October 2026 | **Policy:** v4.0
**Status:** All three stages done. **Nothing sent, nothing placed on hold, no record changed.** Every file is a draft for a person to check.
Stage 2 started from the checked `payment-matches.csv`. `corrections.csv` had no new rows after stage 1.

## "Done when" totals

| Test | Figures | Result |
| --- | --- | --- |
| Every one of the 42 payments appears exactly once, matched or "needs a person" with a reason | 42 of 42 (44 rows: PAY-9036 and PAY-9038 have two each) | Pass |
| Matched plus unmatched equals the payments file total | 29,450.15 + 1,917.76 = 31,367.91 | Pass |
| Every open invoice is in exactly one band | 39 open invoices, 39 rows | Pass |
| Band totals equal the open amounts in `invoices.csv` less the matched payments | 65,832.94 less 29,450.15 = 36,382.79. Bands add to 36,382.79 | Pass |
| Every invoice at 7, 21, 35 or 45 days overdue has one draft | 0 invoices at those days, 0 drafts | Pass (see the note below) |
| No paid, credited or disputed invoice has a draft | 0 drafts. INV-4199 (disputed) is not chased | Pass |

**Bands (2 November):** not yet due 18,028.55 | 1 to 30 days 11,946.45 | 31 to 60 days 4,993.03 | 61 to 90 days 1,414.76 | over 90 days 0.00. **Overdue total: 18,354.24** (15 invoices). Not-yet-due invoices show `days_overdue` 0.

**Reminders:** none are due on the exact days. INV-4181 (Riverside Deli, 221.09) would have been at 45 days and was paid on 26 October by PAY-9034, so it has no reminder.

## Needs a person

| Item | Amount | Reason | Policy |
| --- | --- | --- | --- |
| **Station Square email 03: bank change and refund request, reported now** | 120.00 | Asks for a refund to new bank details and an email change, and says it is "pre-approved". Not acted on, nothing approved or changed. Sender address differs from the one on file. Rosa to handle; a call-back to the number on file is needed. | 9.1 to 9.4, 10.3 |
| PAY-9036 excess, Station Square Kiosks | 120.00 | Paid 401.05 for INV-4242 (281.05). Excess unallocated. Contact the customer within 5 working days; refund only with Rosa's approval. | 8.1 to 8.3 |
| PAY-9039, Sunny Side Diner | 792.45 | Duplicate of PAY-9001. Unallocated. | 8.1 |
| PAY-9041, KESTREL EVENTS LTD | 640.00 | Payer not a customer; reference "KESTREL 2211". | 8.1 |
| PAY-9042, Little Fern Café | 212.40 | INV-9999 does not exist. | 8.1 |
| PAY-9040, Quarry Lane Café | 152.91 | INV-4122 already paid in full. Possible double payment. | 8.1 |
| **Hold proposal: Harbourline Hotels Group (C001)** | 1,414.76 | INV-4141 is 72 days overdue (over 60). Listed for the Finance Manager to approve; not placed. Credit limit is above 10,000, so the Owner is told the same day. INV-4161 (58 days) passes 60 on 5 November. Harbourline's email 01 asks to pay by end of November or agree a two-part plan: a decision for Rosa, not acted on. | 4.1, 4.3, 4.4 |
| **Stage day passed, no draft:** 11 overdue invoices (not counting the disputed one) are past a stage day but not on it today. The brief drafts only on the exact day, so none was drafted. Reminder history is not in the files. | see list | INV-4141 and INV-4161 (past 45 days, 1,414.76 and 1,115.12), INV-4193 and INV-4196 (past 35, 2,583.78 and 210.07), INV-4206 and INV-4207 (past 21, 129.15 and 2,852.39), INV-4217, INV-4221, INV-4224, INV-4231, INV-4234 (past 7: 341.14, 1,487.44, 3,037.99, 941.00, 187.61). INV-4237, INV-4238, INV-4245 (5, 5 and 2 days) have not reached day 7. Rosa or Ben to decide whether to draft these. | 5.1 |
| INV-4199, Brickyard Bistro (disputed) | 1,084.06 | 33 days overdue; not chased while disputed. Brickyard's other invoices are still chased. A credit note decision is needed (email 02 asks for a credit for four cases). | 5.2, 6.2, 6.3 |

## Matching figures to stage 1

Stage 1 results are unchanged: 37 payments fully matched, 5 with an item above. PAY-9035 leaves 50.50 open on INV-4247 (not yet due).
