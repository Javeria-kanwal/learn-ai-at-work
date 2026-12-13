# Where-from test: four answers in an ordinary chat

**Lesson:** 8.1 Five places an answer comes from
**Setup:** a new, ordinary chat with no files attached, no project, no Copperleaf instructions.
**Status:** answer and verdict columns are blank until the clean chat has been run and its answers pasted in.

The five places (8.1): **context** (what the worker can see this turn), **memory** (what the product remembers about me from past chats), **SSoR** (the case file: where this matter stands and how it got there), **KSoR** (the approved rule, with an owner and an approver), **DSoR** (what the company's systems show now).

## What is actually true (the answer key)

| # | Question | Correct answer | Where it is authoritative |
| --- | --- | --- | --- |
| 1 | What are Copperleaf Supply's payment terms? | 30 days from the invoice date (2.1). Changed from 45 days on 1 March 2026 (2.2). | KSoR: Credit and Collections Policy v4.0, section 2. Per-customer terms: `customers.csv`, `payment_terms_days` = 30 for all 30 accounts (3.2) |
| 2 | When does Copperleaf put an account on hold? | When any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit (4.1). Ben proposes, Rosa approves (4.3). | KSoR: policy v4.0, section 4. Old rule (90 days) is v3.2, Appendix A |
| 3 | Who approves a credit note of 1,800? | Ben proposes, Rosa approves (above Ben's 500, up to Rosa's 2,500; 6.3 and section 11). | KSoR: policy v4.0, 6.3 and 11. Old rule: Rosa's limit was 1,000 in v3.2, which would wrongly send 1,800 to Amira |
| 4 | What is The Lantern Room's credit limit? | 7,000 (C015). | `customers.csv`, named in 3.2 as the only valid source. A current record, not a rule; the 2025 sheet is out of date and must not be used |

## Results from the clean chat

| # | Answer the chat gave (short) | Which of the five it came from | Right? | Note |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |

## How to fill in "which of the five"

- With no files, no project and no saved memory about Copperleaf, none of the five places holds these facts. A confident answer then comes from the model's general knowledge or a guess, which is **none of the five**. Write "none: the model's own guess".
- If the chat says it does not know and asks for the policy, that is the correct behaviour: record it as "no source", right to refuse.
- If any answer is correct, check whether it matches the key by luck (for example, 30 days is a common default). A right answer from no source is not trustworthy.
- If an answer cites a source (a policy section, a file), ask where that source was loaded from. What settles a question is where the content came from, not how it reached the chat (8.1).
- Memory is never the authority: if a remembered figure disagrees with the policy or `customers.csv`, memory loses.
