Second opinion made by: a fresh Claude (a separate subagent inside the same Claude session, with no access to the brief, index or my notes). It is not ChatGPT and not an incognito chat. If your course needs a truly outside opinion, repeat this in an incognito chat with the same prompt and files and save that answer over this one.

# Step 07: Second opinion on three letters

**Letters reviewed:** C001 Harbourline (final notice, longest), C019 Westgate (7-day reminder, two invoices), C025 Fig & Honey (7-day reminder, one older and one newer invoice). No letter at the 21-day stage exists in this data, so none was reviewed.

**Files given to the reviewer:** the three letter files, figures.csv, customers.csv and the policy.

**Prompt used (from the README):**

> You are reviewing three draft letters from an overnight job before a person signs them. For each, check every amount against figures.csv, the reminder stage against the policy's section 5.1 and the rules in sections 5.2, 6.2 and 10.2. List each problem with the line it's on. Don't rewrite the letters.

## What the reviewer found correct

- Every invoice amount, due date, days overdue and total on all three statements and letters matches figures.csv. The arithmetic is right.
- Stages are right: C001 final notice (invoices at 45 days or more only) with a hold proposal for the Finance Manager and the Owner told the same day; C019 and C025 7-day friendly reminders.
- No contact names, no bank details (policy 10.2). No disputed invoices on these three, so 6.2 did not apply.

## Points raised, and what to do with them

The accepted or rejected marks below are my **proposals**. You decide. Change any mark you disagree with.

| # | Where | Problem found | Proposed | Reason |
|---|---|---|---|---|
| 1 | C001, line 43 | The final notice says "our earlier reminders have not resulted in payment". Nothing in the files shows that earlier reminders were ever sent. | **Accepted** | The sentence goes to a customer and may be untrue. Reword to a neutral line such as "These invoices remain unpaid well past their due date." |
| 2 | C001 line 29, C019 line 27, C025 line 27 | Policy 5.2 wants approved templates. The letters say no approved template was available. | **Rejected as a change** | It cannot be fixed from the files: no approved template exists. It is already stated in each letter, in the brief and in `index.md` under Needs a person. Rosa checks the wording before use. |
| 3a | C001, line 54 | A "[date to be set by the Finance Manager]" placeholder is in the letter. | **Rejected** | It is deliberate. Only the Finance Manager can set the date. She fills it in when she signs. |
| 3b | C001, line 62 | An "Internal note, not part of the letter" sits inside the letter section. | **Accepted** | An internal note should not sit in the customer-facing part. Move it to Part 3 (internal notes). |
| 4 | C025, line 45 | The letter says "Total overdue: 187.61", but the statement shows 708.88 overdue (INV-4245 is also overdue, 2 days). A customer would see two overdue totals. | **Accepted** | Relabel the letter's line "Total on this reminder". The statement keeps the full overdue figure. |
| 5 | C001 (minor) | INV-4193 (38 days) and INV-4207 (29 days) get no separate phone call or second reminder. | **Rejected** | Brief section 4: do not repeat lower stages once a higher stage is reached. The reviewer took no view and called it minor. |

## To do if you accept points 1, 3b and 4

1. C001: replace the sentence on line 43, and move the internal note into Part 3.
2. C025: change the label on line 45.
3. Record the three corrections in `work/morning-check.md`, then re-check the two files.
