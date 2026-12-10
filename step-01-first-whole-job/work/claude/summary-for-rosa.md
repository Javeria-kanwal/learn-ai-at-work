# Week 44 payment matching — summary for Rosa

**Payments:** 42  |  **Total received:** 31,367.91  |  **Matched:** 35  |  **Needs a person:** 7  
**Amount allocated:** 28,623.15  |  **Amount held unallocated:** 2,744.76

## Payments needing a person

| Payment | Payer | Amount | Reference | What it appears to be | Recommended action |
|---|---|---:|---|---|---|
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is already fully paid in the pre-payment ledger; there is no open balance. | Keep unallocated; Credit Controller to confirm with Quarry Lane Café within 5 working days. |
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | Open balance is 100.99; this payment is short by 50.50 and is not an exact match. | Keep the full payment unallocated; Credit Controller to clarify with Bluebell Tea House within 5 working days. |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | Payer is not in customers.csv and the reference does not identify a ledger invoice. | Keep unallocated; Credit Controller to establish payer and intended invoice within 5 working days. |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | Payment exceeds the 281.05 open balance by 120.00. The email also requests new bank/contact details and a refund destination. | Keep the full payment unallocated. Report the email as possible fraud to Finance Manager the same day (policy 9.4); do not change details or refund. Credit Controller must call a known contact using the number already on file (9.2); any refund needs Finance Manager approval (8.3). |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT | Reference is not an invoice number. Although the amount equals the open balance on Riverside Deli INV-4220, the reference does not identify it. | Keep unallocated; Credit Controller to obtain an invoice-level allocation from Riverside Deli within 5 working days. |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | INV-9999 is absent from invoices.csv. | Keep unallocated; Credit Controller to confirm the correct invoice with Little Fern Café within 5 working days. |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Earlier payment PAY-9001 already matches Sunny Side Diner INV-4215 for 792.45; this is a duplicate reference and amount. | Do not apply twice; keep this payment unallocated and ask Sunny Side Diner within 5 working days whether it is duplicate or for another invoice. |

## Basis and policy

A match requires the payer to match `customers.csv`, an invoice reference, and an exact outstanding amount. PAY-9038 is matched across INV-4197 and INV-4256 because the payment reference names both and the 29 October remittance email explicitly allocates 1,395.69 and 1,442.92 respectively, exactly their open balances.

All seven exceptions remain unapplied. **Credit and Collections Policy v4.0, section 8.1** requires overpayments and unmatchable payments to be recorded in the unallocated payments account, never applied by guesswork; **section 8.2** requires the Credit Controller to contact the customer within 5 working days. The Station Square email also triggers **section 9.4** (report possible fraud to the Finance Manager the same day); bank/contact changes require callback to the number already on file and Finance Manager approval (**9.2–9.3**), and an overpayment refund requires Finance Manager approval (**8.3**).

Prepared for review only. No ledger or customer records were changed, and nobody was contacted.
