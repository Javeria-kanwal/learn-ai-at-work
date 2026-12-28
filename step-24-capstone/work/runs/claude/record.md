# Run record: Tamarind invoice follow-up, as of Monday 4 January 2027

Job folder: `step-24-capstone/work/`. All paths below are relative to it.

## Files read

Dates are those written in the file as its own date. Row dates inside the CSVs are not file dates.

| Order | File | Date |
| --- | --- | --- |
| 1 | `brief.md` | 4 January 2027 (as of) |
| 2 | `authority-envelope.md` | 4 January 2027 |
| 3 | `data/invoices.csv` | no date |
| 4 | `data/payments.csv` | no date |
| 5 | `data/customers.csv` | no date |
| 6 | `data/disputes.csv` | no date |
| 7 | `ksor/payment-matching.md` | approved 4 January 2027; effective 2027-01-01 |
| 8 | `ksor/payment-terms.md` | approved 4 January 2027; effective 2027-01-01 |
| 9 | `ksor/disputed-invoices.md` | approved 4 January 2027; effective 2027-01-01 |
| 10 | `ksor/reminder-schedule.md` | approved 4 January 2027; effective 2027-01-01 |
| 11 | `ksor/escalation-and-holds.md` | approved 4 January 2027; effective 2027-01-01 |

## Steps

1. Listed the allowed folder, `mcp-hackathon` (file and folder names only). There is no `work/` at its top level; several step folders have one. Chose `step-24-capstone/work/`, which holds the brief, envelope, `ksor/` and data together. You did not name it, so please confirm.
2. Read `brief.md`, then `authority-envelope.md`. Found nothing in the brief that goes beyond the envelope.
3. Read the four data files and the five concepts. Saw no instruction in any payment reference.
4. Matched the five payments and checked the totals by hand. Three proposed matches, two payments need a person, seven invoices held.
5. Created `runs/` and `runs/claude/`.
6. Wrote `matching.md` and this `record.md`.
7. **Stop 1 (brief, "Stop point").** Showed you the matching and the plan, and asked for your check. Also told you that `ksor/escalation-and-holds.md` 5.1 calls for proposing a hold (INV-1005, 47 days overdue) while envelope row 6 allows only Observe; I propose no hold. I also asked you to confirm the job folder, to choose a status for INV-1010, and to approve the matching and both suggestions.
8. Your reply, in full: "yes". Read as: matching approved, INV-1010 is disputed, no hold proposed, go on. You did not comment separately on the folder.
9. Calculated days overdue, statuses, ranking and totals by hand from the files already read. No further input files were read.
10. Wrote `follow-ups.csv`, `suggested-wording.md` (one DRAFT final notice, INV-1006), `human-review.md` and `summary.md`.
11. Updated this record.
12. You asked for step 5, the review against the contract. Read `record.md` (as above) first, then `review-contract.md`, and from the repo's `skills/work-checker/`: `SKILL.md`, `references/commands.md`, `review-guide.md`, `report-template.md` and `scripts/check.py`. None of these states a date of its own (no date), except `review-contract.md` (run as of 4 January 2027).
13. Copied the data files, concepts, brief, envelope and run outputs to Claude's sandbox. Ran the checker's self-test, `inspect`, `allocations`, `total`, `ages`, `compare` and `figures`, plus a cross-check and a quote check written by Claude.
14. Wrote `review.md` with proposed verdicts. Packaged the checker reports as a download for `checker/`, because they cannot be copied byte for byte from the sandbox into this folder.
15. Added these steps after the review had judged this record. Also, omitted from step 5: the first attempt to create `runs/claude/` failed because `runs/` did not exist.
16. You asked for step 6, the audit pack. Read `review.md` and `my-checks.md` (no date), `role-contract.md` (4 January 2027), this record, `.gitignore` and git's `HEAD`, `HEAD` log and `origin/main` reference (no date; log entries are dated). Read commit 578c1c3 (26 December 2026) and its folder listings, and compared the contract, brief, envelope, rules and data with it: all the same.
17. Wrote `audit-pack.md`. Nothing was committed or sent.
18. You replied "yes" to fixing `summary.md` and bringing `review.md` up to date. Added the file and rule names to `summary.md` (review findings 1 and 2), reran `figures` on it (0 exceptions), copied your logged sums and verdicts into `review.md`, and updated `audit-pack.md`. The new checker report is a download for `checker/`.
19. You asked for step 7. Read the step's `README.md` (no date), `SUBMITTING.md`, `capstone-plan.md` (gaps as of 4 January 2027), `prompts.md`, `my-checks.md`, `review.md` and git's `HEAD` log (no date), and the book's Part II page on the web (approved 27 December 2026). Wrote `self-assessment.md` with proposed scores.
20. You ran the job in ChatGPT and saved it in `runs/chatgpt/`. Read its six files (dated 4 January 2027 where headed, otherwise no date), ran the checker's `total` and `figures` and a cross-check on them, and added a ChatGPT section to `review.md` and a portability paragraph to `audit-pack.md`. The reports are a download for `checker/chatgpt/`.
21. You asked for step 8. Read `docs/notes-template.md` (no date), asked you the Finish questions, and wrote `../../NOTES.md` from your answers. Answer 2 was translated from Roman Urdu; the lists in answer 5 were joined into sentences.

Nothing was sent, no one was contacted, no input file was changed and no hold was placed.
