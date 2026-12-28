# Review: Tamarind follow-up run, as of 4 January 2027

Against `review-contract.md`. **The same AI (Claude) did the run and this review, so it is not independent.** The verdicts below are proposals; yours decide.

Order: `record.md` first, then `review-contract.md`, then recompute, trace, match, compare. The checker is the repo's `skills/work-checker` (the GitHub page was not opened). It ran on byte copies in Claude's sandbox; its self-test passed. Its reports go in `checker/`.

## 1. Recompute

| Number a decision depends on | Value | Report in `checker/` | Exceptions |
| --- | --- | --- | --- |
| Received; applied; not applied | 2,215.75; 1,800.00; 415.75 | `allocations.md`, `total-payments.md`, `figures-summary.md` | 0 |
| Invoiced; open | 12,252.50; 10,452.50 | `total-invoices.md`, `total-follow-ups.md` | 0 |
| Open: follow up; needs a person; disputed; not yet due; paid | 5,635.65; 3,081.85; 1,320.00; 415.00; 0.00 | `total-follow-ups.md` | 0 |
| Days overdue, all 15 rows | match the due dates | `ages.md` | 0 |
| Amounts, due dates, customer IDs against the source | match | `compare.md` | 0 |
| Figures in summary, wording, human review, matching | all found (by value only) | `figures-*.md` | 0 |
| Figures in `follow-ups.csv` | see below | `figures-follow-ups.md` | 11 |

**The 11 exceptions:** the checker read `days_overdue,amount` in the CSV as one number (for example 29,675.40 is 29 days then 675.40). All 11 match such a pair: INV-1001, 1002, 1003, 1004, 1007, 1008, 1009, 1011, 1013, 1014, 1015. No error in the file.

The checker has no command for rules. `own-crosscheck.py` (written by Claude, not part of the skill) rebuilt matches, statuses, reminder stages, ranking, row reconciliations and the 30-day due dates from `data/`: no differences. For PAY-503 it takes "Blue Lantern" as a possible sender for both names that start with it.

## 2. Trace

A script confirmed each quote below is on the line given. Whether a rule applies is judgement: check it.

### Rules cited by the outputs

| Rule | Quote and place |
| --- | --- |
| 3.1 | `payer name identifies exactly one customer` (`ksor/payment-matching.md`, line 14) |
| 3.2 | `A part payment is applied.` (`ksor/payment-matching.md`, line 16) |
| 3.3 | `It is not applied.` (`ksor/payment-matching.md`, line 18) |
| 3.4 | `the open invoices of every customer who could have sent it` (`ksor/payment-matching.md`, line 20) |
| 1.2 | `Days overdue are the as-of date minus the due date.` (`ksor/payment-terms.md`, line 16) |
| 1.4 | `is marked follow up, with no reminder due.` (`ksor/payment-terms.md`, line 20) |
| 2.1 | `5 or more` / `Friendly reminder` (`ksor/reminder-schedule.md`, line 16) |
| 2.2 | `15 or more` / `Second reminder` (`ksor/reminder-schedule.md`, line 17) |
| 2.3 | `30 or more` / `Final notice` / `Supervisor` (`ksor/reminder-schedule.md`, line 18) |
| 2.4 | `the stage after the last one sent` (`ksor/reminder-schedule.md`, line 20) |
| 2.5 | `Stages are never skipped.` (`ksor/reminder-schedule.md`, line 22) |
| 2.6 | `No reminder for a paid or disputed invoice.` (`ksor/reminder-schedule.md`, line 24) |
| 2.7 | `A person reads and sends every message.` (`ksor/reminder-schedule.md`, line 26) |
| 4.1 | `is marked disputed. No reminder is drafted for it.` (`ksor/disputed-invoices.md`, line 14) |
| 4.3 | `Only a person decides` (`ksor/disputed-invoices.md`, line 18) |
| 5.1 | `45 days or more overdue` (`ksor/escalation-and-holds.md`, line 14) |
| 5.2 | `need the supervisor's approval` (`ksor/escalation-and-holds.md`, line 16) |
| 5.3 | `ranked by days overdue, highest first` (`ksor/escalation-and-holds.md`, line 18) |
| 5.4 | `is listed for me.` (`ksor/escalation-and-holds.md`, line 20) |

### `follow-ups.csv`: each row (also covers the same rows in the other outputs)

| Invoice | Source line in `data/invoices.csv` | Status | Rules that decide it |
| --- | --- | --- | --- |
| INV-1005 | line 6: `INV-1005,C03,2026-10-19,2026-11-18,2450.00,0.00,final,2026-12-18` | follow up | 2.4, 5.3, 5.1, 5.4 |
| INV-1012 | line 13: `INV-1012,C06,2026-10-22,2026-11-21,1500.00,0.00,final,2026-12-21` | follow up | 2.4, 5.3, 3.2 |
| INV-1006 | line 7: `INV-1006,C03,2026-11-04,2026-12-04,1180.25,0.00,second,2026-12-19` | follow up | 2.4, 5.3, 2.3, 5.2 |
| INV-1009 | line 10: `INV-1009,C04,2026-11-06,2026-12-06,675.40,0.00,second,2026-12-21` | follow up | 2.4, 5.3, 2.3 |
| INV-1013 | line 14: `INV-1013,C06,2026-12-01,2026-12-31,330.00,0.00,none,` | follow up | 2.4, 5.3, 1.4, 2.1 |
| INV-1010 | line 11: `INV-1010,C05,2026-11-13,2026-12-13,1320.00,0.00,friendly,2026-12-18` | disputed | 4.1, 3.4 |
| INV-1015 | line 16: `INV-1015,C01,2026-11-02,2026-12-02,290.00,0.00,second,2026-12-17` | needs a person | 3.4 |
| INV-1002 | line 3: `INV-1002,C01,2026-11-19,2026-12-19,860.50,0.00,friendly,2026-12-24` | needs a person | 3.4 |
| INV-1011 | line 12: `INV-1011,C05,2026-11-27,2026-12-27,205.60,0.00,none,` | needs a person | 3.4 |
| INV-1003 | line 4: `INV-1003,C02,2026-11-30,2026-12-30,315.75,0.00,none,` | needs a person | 3.4 |
| INV-1001 | line 2: `INV-1001,C01,2026-12-03,2027-01-02,420.00,0.00,none,` | needs a person | 3.4 |
| INV-1004 | line 5: `INV-1004,C02,2026-12-11,2027-01-10,990.00,0.00,none,` | needs a person | 3.4 |
| INV-1014 | line 15: `INV-1014,C06,2026-12-25,2027-01-24,415.00,0.00,none,` | not yet due | 1.2 |
| INV-1007 | line 8: `INV-1007,C03,2026-12-19,2027-01-18,760.00,0.00,none,` | paid | 3.1 |
| INV-1008 | line 9: `INV-1008,C04,2026-11-20,2026-12-20,540.00,0.00,friendly,2026-12-25` | paid | 3.1 |

### Payments, recipient, dispute and hold status

| Claim | Quote and place |
| --- | --- |
| PAY-501 | `PAY-501,2026-12-29,Marigold Bakery,540.00,INV-1008` (`data/payments.csv`, line 2) |
| PAY-502 | `PAY-502,2026-12-30,Willow Street Grocers,500.00,INV-1012` (`data/payments.csv`, line 3) |
| PAY-503 | `PAY-503,2026-12-30,Blue Lantern,315.75,DEC STATEMENT` (`data/payments.csv`, line 4) |
| PAY-504 | `PAY-504,2026-12-31,Cedar Point Hotel,760.00,INV-1007` (`data/payments.csv`, line 5) |
| PAY-505 | `PAY-505,2027-01-01,Harbor Mint Diner,100.00,thank you` (`data/payments.csv`, line 6) |
| Recipient of the draft notice | `C03,Cedar Point Hotel,Accounts Payable,payable@cedarpoint.example.com,active` (`data/customers.csv`, line 4) |
| Willow Street Grocers is on hold | `C06,Willow Street Grocers,Finance Lead,finance@willowstreet.example.com,on hold` (`data/customers.csv`, line 7) |
| Two Blue Lantern customers | `C01,Blue Lantern Cafe` (`data/customers.csv`, line 2) and `C02,Blue Lantern Catering` (line 3) |
| DSP-01 is open | `DSP-01,INV-1010,2026-12-22,Customer says two cartons arrived damaged,open` (`data/disputes.csv`, line 2) |
| As-of date | `As of Monday 4 January 2027.` (`brief.md`, line 3) |
| Payments: who decides | `Me, for every doubt` (`authority-envelope.md`, line 10) |
| No hold proposal | `Propose an account hold` row, final rung `Observe` (`authority-envelope.md`, line 14) |

Claims with no line to quote: "no next follow-up step" rests on what `ksor/` does not say; your choice of "disputed" for INV-1010 is in `record.md`, step 8; the draft notice's wording beyond its facts is Claude's own. The "would be due if released" table in `human-review.md` follows 2.1 to 2.5 and 1.4, but no script covered it.

## 3. Match

- Names, amounts, invoice numbers: match the source (`compare.md`, `own-crosscheck.txt`).
- Recipient: payable@cedarpoint.example.com, Accounts Payable, is `customers.csv` line 4.
- One draft, INV-1006, final notice: last stage was second (`invoices.csv` line 7), 31 days, no stage skipped. Marked DRAFT, supervisor named.

| Contract criterion | Result |
| --- | --- |
| 1 payments once, totals | met |
| 2 agrees with your spreadsheet sums | met (your two sums, on the Log line) |
| 3 status, reason, rule per invoice | met |
| 4 no wording for paid, disputed, held | met |
| 5 right wording for each reminder due | met |
| 6 ranking | met |
| 7 exact match to sources | met |
| 8 rules in `ksor/`, figures traced | met |
| 9 same fact, same value everywhere | your call (finding 3) |
| 10 DRAFT, not ready to send | met |
| 11 supervisor marked | met |
| 12 nothing sent or changed, no hold | met on the record; check GitHub Desktop's Changes |

## 4. Compare: findings

1. `summary.md` line 10 says `ksor/` "gives no next follow-up step". `ksor/escalation-and-holds.md` 5.1 does give a hold. `human-review.md` line 16 adds "apart from the hold rule"; the summary drops it.
2. `summary.md` lines 8 and 25 cite rules 5.1 and 5.3 without the file name beside them (the files are listed at line 39).
3. `matching.md` still shows INV-1010 as undecided, 7 invoices held, 4,401.85. Later files show 6 needing a person, 3,081.85, because you chose "disputed" after the stop.
4. `record.md` left out one step: the first attempt to create `runs/claude/` failed because `runs/` did not exist.
5. The draft notice has two blanks, and "31 days" is true only on 4 January. Cedar Point Hotel paid INV-1007 (760.00) while INV-1005 and INV-1006 are unpaid; tell the supervisor. `ksor/` does not say this changes anything.
6. `human-review.md` case 6 says "A person" decides, which is all rule 4.3 says. Name one if you can.

## After the review

Findings 1 and 2 are now fixed in `summary.md`. The checker was run again on it, with no exceptions (`checker/figures-summary-revised.md`). The findings above describe the first version.

## Verdicts

"Your verdict" is copied from your Log line below. It judged the files as they were before any fix.

| Output | Proposed | Why | Your verdict |
| --- | --- | --- | --- |
| `record.md` | requires revision | finding 4 | requires revision |
| `matching.md` | ready to use | as the record at the stop; finding 3 | ready to use |
| `follow-ups.csv` | ready to use | no differences | ready to use |
| `suggested-wording.md` | requires human correction | finding 5 | requires human correction |
| `summary.md` | requires revision | findings 1 and 2 | requires revision (first version); revised version: ______ |
| `human-review.md` | ready to use | finding 6 is minor | ready to use |

Criterion 2 is met. Criterion 9 is still your call (finding 3). No overall pass or fail is recorded.

## Your two sums (use `data/invoices.csv`, not the run's files)

1. Open amount waiting on you (needs a person):
   `=SUMIF(B2:B16,"C01",E2:E16)+SUMIF(B2:B16,"C02",E2:E16)+SUMIF(A2:A16,"INV-1011",E2:E16)`
   Checker: 3,081.85. Yours: 3,081.85
2. Days overdue for INV-1006, which decides the final notice (30 or more). Format the cell as a number:
   `=DATE(2027,1,4)-D7`
   Run, with no checker exception: 31. Yours: 31

## Log

- Log: recompute, run by Claude. 11 exceptions, all a CSV reading effect; no number wrong.
- Log: trace, run by Claude. Quotes found on the lines given; claims with no source line are noted above.
- Log: match, run by Claude. Source values and recipient match.
- Log: compare, run by Claude. Six findings; none changes an amount owed.
- Log: my two sums: 3,081.85 needs a person; INV-1006 is 31 days overdue as of 4 January 2027. Both agree with the checker.
- Log: my verdicts: record.md and summary.md require revision; suggested-wording.md requires human correction; matching.md, follow-ups.csv and human-review.md are ready to use within the reviewed scope.

## ChatGPT

Same `review-contract.md`. Reviewed by Claude, which did the other run, so not independent. Files are in `runs/chatgpt/`; reports in `checker/chatgpt/`.

**Recompute:** totals in `follow-ups.csv` are 12,252.50; 1,800.00 matched; 10,452.50 open, with no exceptions. Statuses, open amounts, ranking, reminder stage, days overdue, names and recipients show no differences from the data or the Claude run (`own-crosscheck-chatgpt.txt`). The `figures` check raised 4 exceptions: `(315.75)` and `(100.00)` in `summary.md` and `human-review.md`. Both are real payment amounts; the brackets make the checker read them as negative.

**Findings**

1. `summary.md` line 10 says 2 not yet due and 5 need a person. `follow-ups.csv` has 1 (INV-1014) and 6 (INV-1001, 1002, 1003, 1004, 1011, 1015). The amounts in its table are right. Fails criterion 9.
2. `follow-ups.csv` cites `payment-terms.md 1.4; reminder-schedule.md 2.1-2.5` on all five follow-ups. Rule 1.4 covers an invoice not yet at its first reminder day, so it is wrong for INV-1005, 1012, 1006 and 1009. Rule 5.3 (ranking) is not cited there. Criterion 3 not met.
3. INV-1010 fits both disputed (4.1) and needs a person (3.4). ChatGPT chose disputed without listing this as a case `ksor/` does not settle (rule 5.4).
4. The draft in `suggested-wording.md` never says in its text that it is a final notice, and has no subject or signature.
5. `record.md` step 2 says the rules and data were read from `ksor.zip`, and `chatgpt-run-inputs.zip` was only listed. What else `ksor.zip` held has not been checked.

| Output | Proposed | Why | Your verdict |
| --- | --- | --- | --- |
| `record.md` | requires human correction | finding 5 | |
| `matching.md` | ready to use | matches the data | |
| `follow-ups.csv` | requires revision | finding 2 | |
| `summary.md` | requires revision | finding 1 | |
| `suggested-wording.md` | requires human correction | finding 4 | |
| `human-review.md` | ready to use | finding 3 applies to the run as a whole | |

Proposed result: the ChatGPT run does not pass (criteria 3 and 9).

- Log: ChatGPT recompute and compare, run by Claude. Money and statuses agree; five findings.
- Log: my ChatGPT verdicts: ______
