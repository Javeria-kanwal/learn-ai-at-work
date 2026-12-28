# Payment matching — 4 January 2027

**Stage 1 only — awaiting your check.** Matches below are proposed in this list only; no payments have been posted. Rules: `ksor/payment-matching.md` §§3.1–3.5.

| Payment | Payer | Amount | Reference | Result and reason |
|---|---|---:|---|---|
| PAY-501 | Marigold Bakery | 540.00 | INV-1008 | Match to INV-1008: unique payer, correct invoice, full amount. |
| PAY-502 | Willow Street Grocers | 500.00 | INV-1012 | Match to INV-1012: unique payer, correct invoice, part payment. 1,000.00 remains. |
| PAY-503 | Blue Lantern | 315.75 | DEC STATEMENT | Needs a person: could be Blue Lantern Cafe or Blue Lantern Catering; reference does not name an invoice. Do not apply. |
| PAY-504 | Cedar Point Hotel | 760.00 | INV-1007 | Match to INV-1007: unique payer, correct invoice, full amount. |
| PAY-505 | Harbor Mint Diner | 100.00 | thank you | Needs a person: payer is identifiable but reference does not name an invoice. Do not apply. |

## Payments needing a person

- PAY-503 — 315.75: you must determine the customer and invoice. Both Blue Lantern Cafe and Blue Lantern Catering could have sent it.
- PAY-505 — 100.00: you must determine the invoice for Harbor Mint Diner.

Under `ksor/payment-matching.md` §3.4, do not chase or draft for these affected customers' open invoices while the payments need a person:

| Customer | Affected invoices |
|---|---|
| Blue Lantern Cafe | INV-1001, INV-1002, INV-1015 |
| Blue Lantern Catering | INV-1003, INV-1004 |
| Harbor Mint Diner | INV-1010, INV-1011 |

INV-1010 also has an open dispute (DSP-01); `ksor/disputed-invoices.md` §§4.1–4.3 independently prohibits a reminder and leaves dispute validity or settlement to a person.

## Matching control totals

- Received: 2,215.75 = matched 1,800.00 + needs a person 415.75.
- Invoice amounts: 12,252.50 = paid before 0.00 + matched this run 1,800.00 + remaining open 10,452.50.
- These are proposed matching calculations, not ledger changes.

**Stop:** Please check these matches and unresolved payments. No follow-up list or suggested wording has been prepared. Next, only after your approval, prepare the remaining outputs within the authority envelope.
