# Decisions needed — 4 January 2027

- Resolve PAY-503 (315.75) and PAY-505 (100.00) before any chase of affected customers. Approval of matching is not identification of these payments.
- Decide DSP-01 / INV-1010; no reminder while disputed.
- Review INV-1006 final-notice wording (supervisor approval required). Review INV-1005: 47 days overdue, final already sent; supervisor alone decides any hold. No repeat-final stage is defined.
- INV-1012 is already on hold; no further stage after final is defined. Supervisor decides hold status; do not send sensitive messages without approval.

## Reconciliation

15 invoices: 2 paid, 2 not yet due, 5 follow up, 1 disputed and 5 needs a person. INV-1010 is classified disputed and also affected by PAY-505.

| Status | Open |
|---|---:|
| Paid | 0.00 |
| Not yet due | 415.00 |
| Follow up | 5,635.65 |
| Disputed | 1,320.00 |
| Needs a person | 3,081.85 |
| Total | 10,452.50 |

12,252.50 = 0.00 paid before + 1,800.00 matched this run + 10,452.50 open. Payments: 2,215.75 = 1,800.00 matched + 415.75 needs a person. Per-invoice calculations and rules are in follow-ups.csv.

## Reminder decisions

INV-1006 is the only eligible next-stage reminder (final, 31 days); supervisor approval required. INV-1009 is at 29 days, below the next stage (30). INV-1013 is at 4 days, below the first stage. INV-1005 and INV-1012 have already reached final; no next stage is specified. Ranking follows escalation-and-holds.md §5.3; timing follows payment-terms.md §§1.1–1.4 and reminder-schedule.md §§2.1–2.6. All wording is DRAFT, not ready to send. No records changed, messages sent or holds placed.
