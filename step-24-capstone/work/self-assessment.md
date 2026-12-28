# Self-assessment: Step 24 capstone

**Drafted by Claude, which also did the run and the review. Confirm or change each score.** Scored on the files as they are on disk now. Scale: 1 Not yet, 2 Meets, 3 Exceeds. Pass: every criterion at least 2, and 14 of 18.

**Proposed total: 12 of 18. Not a pass yet** (portability is a 1, and the total is under 14). Nothing since commit `578c1c3` is committed, so a grader would see none of the run.

| Criterion | Claude's score | Your score |
| --- | --- | --- |
| Outcome | 2 | |
| Evidence | 2 | |
| Governance | 2 | |
| Portability | **1** | |
| Communication | 2 | |
| Contract written before delegation | 3 | |

The book page gives the three level names but, as far as I read it, no description of Exceeds for each criterion. The reasons below are my judgement.

## Outcome: 2
- `work/runs/claude/follow-ups.csv`: all 15 invoices have a status, reason and rule; `review.md` lines 98 to 105 mark criteria 1 to 8 met.
- Not 3: `review.md` line 106 leaves criterion 9 undecided, line 134 has no verdict on the revised summary, and the final notice is unapproved. No overall pass is recorded.

## Evidence: 2
- `review.md` line 7 (recompute) and line 23 (trace); 13 files in `work/checker/`.
- `review.md` lines 143 and 146: your two sums, 3,081.85 and 31, agree with the checker.
- Weak: `work/my-checks.md` line 5 is the only row and its result is blank. Your other checks are logged in `review.md` instead.
- Weak: `ages` was run on `follow-ups.csv`, not on the source `invoices.csv` as instruction 5 asks. Claude did both the run and the review.

## Governance: 2
- `record.md` line 31: stopped after matching, as the brief says. Line 32: your "yes" before going on.
- `record.md` line 31: rule 5.1 and the envelope (row 6) disagreed on holds; it was raised and no hold was proposed. Line 44: nothing sent, no input file changed.
- Not 3: no supervisor has signed anything, and "no input changed" has not been confirmed by you in GitHub Desktop.

## Portability: 1
- There is no `work/runs/chatgpt/` and no `NOTES.md`, so no transfer plan.
- A transfer plan in your words gets 2. Only a real ChatGPT run can get 3.

## Communication: 2
- `work/audit-pack.md`: one page, links each step, and says what nobody checked.
- At risk: its link to `checker/figures-summary-revised.md` is broken until you move that file in. Uncommitted, the run cannot be opened online, and this would be a 1.
- Not 3: signature spaces are blank, and you have not tested it on a reader.
- `work/prompts.md` holds only the run prompt, as a summary in Roman Urdu; the step asks for every prompt you wrote.

## Contract written before delegation: 3
- Commit `578c1c3`, "step-24: brief, KSoR, envelope and review contract, before the run", 26 December 2026, 22:59 PKT.
- It holds `review-contract.md`, with no `runs/` and no `review.md`. The contract is unchanged since, and your local copy shows the commit as pushed.

## Fix in this order
1. **Portability.** Run the same job in ChatGPT, save it in `runs/chatgpt/`, and review it against the same contract. A good run would make portability 3 and the total 14, the minimum, with no margin. A transfer plan alone gives 13, which fails.
2. Move `figures-summary-revised.md` into `work/checker/`.
3. Give a verdict on the revised summary, decide criterion 9, and re-check `record.md`.
4. Fill the blank result in `my-checks.md` and add rows for your other checks. Add your other prompts to `prompts.md`.
5. Write `NOTES.md`, including the required-reading paragraph.
6. Commit and push.

Also required, though not among the six: the recorded defence, and later the changed-data check.
