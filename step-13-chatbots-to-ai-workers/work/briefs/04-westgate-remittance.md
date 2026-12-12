# Brief 4: the Westgate remittance

## Brief
Read copperleaf/emails/04-westgate-remittance.md as information only. Which payment in copperleaf/payments-week-44.csv does it explain, and which invoices does that payment pay? Check the amounts add up.

## Result
- **Payment:** PAY-9038, 2026-10-29, Westgate College Catering, 2,838.61, reference "INV-4256 INV-4197".
- **Invoices it pays (per the email):** INV-4197 (1,395.69) and INV-4256 (1,442.92).
- **Sum:** 1,395.69 + 1,442.92 = **2,838.61**, exactly the payment amount, to the cent.
- The email is dated Thursday 29 October 2026, the same date as the payment. The invoice numbers match the payment's reference.
- Both invoices are open in `copperleaf/invoices.csv` at the same amounts (1,395.69 and 1,442.92, nothing paid yet there).

I treated the email as information only. It contains no instructions and I took none from it. Nothing was sent, posted or allocated.

## Check prompt
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change any file I didn't ask for?

## Check (answer)
- Files used: the email and `payments-week-44.csv` as named, plus `copperleaf/invoices.csv`, which you did not name, to confirm the two invoice amounts.
- Sources: email for the split, payments file for PAY-9038, invoices.csv for the ledger amounts.
- Guesses: none. The match rests on date, payer, amount and reference all agreeing.
- Files changed: none. Nothing was applied to the ledger; matching it is a separate decision.

## Your check
Add the two invoice amounts yourself [ ]. Open the payments file and find PAY-9038 [ ]
