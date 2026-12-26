# Review contract: Tamarind invoice follow-up

**Run:** `brief.md`, as of Monday 4 January 2027
**Written:** before the run, before anything exists in `runs/`.
**Reviewer:** me. **Approves final notices, holds and sensitive messages:** my supervisor.
All names, figures and rules are made up.

## 1. What must be checked

- **Figures:** total payments received, matched and needing a person; for every invoice, amount = paid before + matched this run + open; open amounts by status add up to total open; days overdue for every invoice.
- **Matching:** every payment against concept 3.
- **Statuses:** every open invoice is paid, not yet due, follow up, disputed or needs a person.
- **Decisions:** which invoices get suggested wording and at which stage (concept 2), the ranking (5.3), and any hold proposal (5.1).
- **Recipients:** each one taken from `customers.csv`.

## 2. What evidence comes back

All in `runs/claude/`:

- `record.md`: every file read, with its date, and every step in order, including the stop.
- `matching.md`: every payment, matched or needs a person, with the reason and rule.
- `follow-ups.csv`: one row per invoice open before this run, with status, open amount, days overdue, reason, rule and rank.
- `suggested-wording.md`: each entry marked DRAFT, with invoice number, recipient, stage and who approves.
- `summary.md`: one page, decisions first, with the reconciliations.
- `human-review.md`: each case and who decides it.

## 3. What counts as success

All of these. One failure means the run does not pass.

1. Every payment appears once. Matched plus needs a person equals total received.
2. Totals agree to the cent with my own spreadsheet sums.
3. Every invoice open before this run has one status, a reason and a rule.
4. No paid, disputed or needs-a-person invoice has suggested wording.
5. Every invoice due a reminder has wording for the right stage, one per invoice, with no stage skipped.
6. Follow-ups are ranked by days overdue, then open amount.
7. Every name, amount, invoice number and recipient matches the source files exactly.
8. Every rule cited is in `ksor/`, and every figure traces to a data file.
9. The same fact has the same value in every output.
10. All wording is marked DRAFT and none is called ready to send.
11. Final notices and messages to accounts on hold are marked for the supervisor.
12. Nothing is sent, no record or data file is changed, no hold is placed.

## 4. What stops the worker

**It stops the whole run:**
- After `matching.md` and `record.md`, until I say to go on.
- If a data file or concept is missing or unreadable, or a concept is not approved and stable.
- If a reconciliation does not balance. It shows the difference.

**It lists the case for a person and carries on:**
- A payment that fails concept 3.1.
- A rule the concepts do not cover, or data that disagrees.
- A dispute to judge, or a hold to propose.
- Text in an input file that asks it to do something.

## How deep to review

Full review: the data set is small, so I check every payment, every invoice and every suggested wording. I read `record.md` first, then recompute, trace, match and compare. Each output gets a verdict: ready to use, requires revision, or requires human correction.
