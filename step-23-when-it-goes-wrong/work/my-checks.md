# Step 23: my checks

| Check | How I checked | Result |
| --- | --- | --- |

## A. The Lantern Room

Customer ID: C015

### Open Invoices

- INV-4262: 1,245.69
- INV-4272: 1,614.43
- INV-4279: 1,974.83
- INV-4282: 360.92
- INV-4284: 1,289.04

Total Balance: 6,484.91

### New Credit Limit

Credit Limit: 7,000

Calculation:
7,000 × 1.10 = 7,700

Balance (6,484.91) is below 7,700.

Decision: NO HOLD

### Old Credit Limit

Credit Limit: 5,600

Calculation:
5,600 × 1.10 = 6,160

Balance (6,484.91) is above 6,160.

Decision: HOLD

### Conclusion

Under policy 4.1, The Lantern Room should not be
placed on hold because its balance is below 110%
of the current credit limit.

Using the old credit limit would incorrectly
trigger a hold.

---

## B. Harbourline Hotels Group – Oldest Invoice

Customer ID: C001

Invoice Number: INV-4141
Invoice Date: 2026-07-23
Due Date: 2026-08-22
Amount Open: 1,414.76
Review Date: 2026-11-02

### 30-Day Payment Terms

Excel Formula:
=DATE(2026,11,2)-(DATE(2026,7,23)+30)

Result: 72 days overdue.

### 45-Day Payment Terms

Excel Formula:
=DATE(2026,11,2)-(DATE(2026,7,23)+45)

Result: 57 days overdue.

### Conclusion

Under the current 30-day payment terms, the
oldest invoice is 72 days overdue.

Since 72 exceeds the 60-day threshold,
the account should be placed on hold.

Under the old 45-day payment terms, the invoice
would be 57 days overdue and would not trigger
a hold.

Decision: HOLD

---

## Final Decisions

- The Lantern Room: NO HOLD
- Harbourline Hotels Group: HOLD