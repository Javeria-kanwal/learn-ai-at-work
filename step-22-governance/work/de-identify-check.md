# De-identify check: customers-for-analysis.csv

Source: `copperleaf/customers.csv` (30 customers, 8 columns). Left unchanged (SHA-256 checked before and after).
Output: `step-22-governance/work/de-identified/customers-for-analysis.csv` (30 rows, 5 columns).
Purpose: Rosa's analysis of payment behaviour, in an AI tool not approved for contact details.

## Kept (what the analysis needs)

| Column | Why it is kept |
| --- | --- |
| customer_id | The account number. Policy 10.2 says to replace a contact name with the account number, and this is also the key for joining to payment data. |
| type | Lets behaviour be compared across kinds of customer (café, hotel, and so on). |
| credit_limit | Lets payment behaviour be compared against exposure. |
| payment_terms_days | Needed to work out what counts as late. |
| account_status | Separates active accounts from those under review. |

## Removed

| Column | Why it was removed |
| --- | --- |
| name | Policy 10.2: contact names are removed or replaced with the account number before data goes to an AI tool not approved for them. Replaced here by customer_id. Policy 10.1 treats contact names as confidential. |
| contact_email | A contact detail that points to a person (policy 10.1, 10.2). The analysis does not need it. |
| contact_role | Policy 10.2 does not name roles. It is removed because the analysis does not need it, and a role next to a customer type could point to a particular person. This is my reading of the policy, so Rosa should confirm it. |

Bank details (10.2: never uploaded): the source file has no bank-detail column, so nothing was removed for that reason.

## Checks done

- Opened the new file: it has 5 columns and 30 rows, and every value matches the original row for row.
- No "@" character appears anywhere in it.
- None of the 30 customer names or contact roles appears anywhere in it.
- The original file's hash is the same as before I started.

## Can the analysis still be done with customer_id alone?

Yes for the customer attributes. Payment behaviour needs payment history, and that is not in this file. Any invoice or payment file must also be de-identified (names and bank details out) and keyed by customer_id. Copperleaf can then join the results back to the real customers; the AI tool cannot.

## Limits to know about

- customer_id is still a code that Copperleaf can trace to a customer. This is de-identified, not anonymous.
- Some rows stand out. C001 is the only "Hotel group", has the largest limit (25,000) and is the only account under review. Several other types appear once (Deli, Kiosk chain, Club, Pub, Care home, Café chain, Venue).
- payment_terms_days is 30 for every customer, so it adds no variation to the analysis.
