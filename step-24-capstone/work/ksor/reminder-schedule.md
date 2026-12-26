---
type: Policy
title: Reminder schedule
status: stable
version: 1
source: Tamarind Trade Supplies follow-up rules (made up for this exercise)
owner: Accounts receivable (me)
approval: Accounts receivable (me), 4 January 2027 (exercise date)
effective_from: 2027-01-01
stale_after: 2027-12-31
audience: finance-team
---

| Section | Days overdue | Action | Who approves |
| --- | --- | --- | --- |
| 2.1 | 5 or more | Friendly reminder | Me |
| 2.2 | 15 or more | Second reminder | Me |
| 2.3 | 30 or more | Final notice | Supervisor |

2.4 A reminder is due when an invoice has reached the day for the stage after the last one sent (`reminder_stage_sent` in `invoices.csv`). This catches a day that passed between two runs.

2.5 Stages are never skipped. Suggest wording for one reminder per invoice per run.

2.6 No reminder for a paid or disputed invoice.

2.7 A person reads and sends every message.
