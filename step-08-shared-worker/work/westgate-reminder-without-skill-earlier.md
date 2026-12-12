# DRAFT, NOT SENT: payment reminder to Westgate College Catering (C019), invoice INV-4224

**Status:** DRAFT, NOT SENT. Ben reviews it; only Rosa, the Finance Manager, releases a customer message, and she does it outside this worker (policy 5.3 and 11).

## Notes for Ben and Rosa (not part of the email)

- **Sources:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/emails/04-westgate-remittance.md`, `step-05-behind-the-screen/start/figures.csv`, and policy 5.1.
- **The invoice:** INV-4224, dated 18 September 2026, due 18 October 2026, amount 3,037.99, nothing paid, status Open (not disputed). Westgate's 29 October payment (PAY-9038, 2,838.61) covers INV-4197 and INV-4256 only, so it doesn't pay this invoice.
- **Days overdue:** 15 on 2 November 2026, the reporting date of the figures. That is past the 7-day stage and before the 21-day stage (policy 5.1), so this is the first, friendly reminder.
- **Not chased on purpose:** `invoices.csv` still shows INV-4197 and INV-4256 as Open, but PAY-9038 paid both on 29 October, so neither is in this reminder.
- **For you to decide:** INV-4231 (941.00, due 24 October) is also open and 9 days overdue. I left it out because only INV-4224 was asked for. If you want one reminder for the whole account, add it to the table.
- **Not found in the project:** an approved reminder template, approved payment details, and any record of an earlier reminder to Westgate. The wording below is mine, not an approved template, so Rosa should check it. The payment details are a placeholder for the sender to complete. I have not invented any bank details.

## Email draft

**To:** Accounts payable, Westgate College Catering (the mailbox on file in `customers.csv`)
**Subject:** Reminder: invoice INV-4224 is overdue

Dear Westgate College Catering accounts team,

Our records show that the invoice below is still unpaid:

| Invoice | Invoice date | Due date | Amount outstanding | Days overdue |
| --- | --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 | 15 (as at 2 November 2026) |

Please arrange payment and put the invoice number in the payment reference. [approved payment details to be added by the sender]

If you have already paid, please disregard this reminder and tell us the date and amount, so we can check it against our records. If you have any questions about the invoice, please get in touch.

Thank you for your help.

Kind regards,
[Name of the person sending]
Copperleaf Supply, Accounts

**DRAFT, NOT SENT**
