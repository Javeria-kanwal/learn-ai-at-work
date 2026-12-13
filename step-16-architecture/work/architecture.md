# Copperleaf Receivables Worker: the six layers

**Status:** work in progress, drafted 13 December 2026. Rows are filled in one at a time (README instructions 2 to 6).
**Note:** `work/architecture.md` was not in the folder when instruction 3 was run, so the Channels and Runtime rows below are placeholders. Paste your instruction 2 answer into them. The KSoR (instruction 3), Memory (instruction 4), SSoR (instruction 5) and DSoR (instruction 6) rows are filled in.

| Layer | Verb | What it is at Copperleaf today | Where it lives | Rented or owned |
| --- | --- | --- | --- | --- |
| Channels | connects | *Placeholder: paste the instruction 2 answer here.* | | |
| Runtime | executes | *Placeholder: paste the instruction 2 answer here.* | | |
| **Memory** | **remembers** | **Continuity only:** preferences, experience and where to look. Never the authority. **Claude account memory: off**, so it holds nothing about Copperleaf. **Claude project memory and ChatGPT account/project memory: not visible to me, so unchecked.** The contract's "Memory" line points at files (unresolved-payment register, run history, confirmed corrections). Those are case state (SSoR), not memory. | Settings of each app (Claude account, Claude project, ChatGPT account, ChatGPT project). Nothing in the repo is memory | **Rented** (the vendor stores it), but what it holds is about Copperleaf. It sits on the line between rented and owned, and is never a source of truth |
| **KSoR** | **knows** | **One approved copy exists:** Credit and Collections Policy v4.0. Owner: Rosa (Finance Manager). Approved by Amira on 20 February 2026, effective 1 March 2026, next review February 2027. Credit limits and payment terms come only from the customer list (policy 3.2). **Beside it, about a dozen unapproved copies restate the rules** (see below), none with an owner, a version or an approval date. | `copperleaf/policies/credit-and-collections-policy.md` (rules) and `copperleaf/customers.csv` (limits and terms) | **Owned** (Copperleaf's own files in the repo). Not yet *governed*: there is no change log, and the copies are not tied to the policy version. |
| **SSoR** | **tracks** | **Not really there yet: no case file per matter.** Where a job stands is scattered over the ledger's status column, one table of confirmed allocations (`corrections.csv`), Rosa's decisions memo and each run's record. They already disagree about PAY-9037. The nearest thing to a case file is `corrections.csv`, which has who, date and note, but only for allocations. | `copperleaf/invoices.csv`, `step-09-month-end-setup/work/month-end/corrections.csv`, `step-04-three-deliverables/start/rosas-decisions.md`, `step-15-operating-rhythm/work/rhythm-run/record.md` | **Owned** (files in the repo), but not governed as case files. The book itself calls SSoR an idea-stage design that you keep by hand in Part II |
| **DSoR** | **acts** | **Almost none of it exists.** There is no governed door. The worker acts through the app's own connectors: a file connector that can read **and write** the whole project folder, Claude Docs, published pages, a message-draft card and web search. It has **no** email, chat, payment, bank or GitHub tool. Copperleaf's "real systems" are CSV files, and nothing the worker does changes the ledger. What protects Copperleaf today is mostly that no tool can do an action that matters, plus written instructions and a person reading every change. None of the book's six checks is enforced by a system. | Claude Desktop project: connector settings, project instructions, `AGENTS.md` and `CLAUDE.md` in the repo. Evidence, if any: GitHub Desktop history and the run records in each `work/` folder | **Should be owned; today nothing is.** The only door is the vendor's connectors (rented), with no checks of Copperleaf's own |

## KSoR: every copy of Copperleaf's rules I found in the repo

### 1. The approved copy (the one that wins)

| File | What it holds | Owner, version, date |
| --- | --- | --- |
| `copperleaf/policies/credit-and-collections-policy.md` | All the rules: terms (2), limits (3), holds (4), reminders (5), disputes and credit notes (6), write-offs (7), unmatched payments (8), bank-detail changes (9), AI tools and data (10), approvals (11), superseded rules (Appendix A) | Rosa; approved by Amira, 20 Feb 2026; v4.0; effective 1 Mar 2026; review Feb 2027 |
| `copperleaf/customers.csv` | Each customer's credit limit and payment terms. Policy 3.2: "the only valid source" for limits | No owner or date inside the file |

Policy 1.3 says this policy wins over any older document or email.

### 2. A stale copy (must never be used)

| File | Why it is stale |
| --- | --- |
| `copperleaf/archive/credit-limits-2025.csv` | February 2025 limits and 45-day terms. Superseded: policy 3.2 and Appendix A |

### 3. Working copies that restate the rules (no owner, no approval date)

| File | Rules it restates |
| --- | --- |
| `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md` | The 7/21/35/45/60 stage table, 5.2, 5.3, 6.2, 9.1, 10.2, 10.3. Called "not yet approved" in `skill-test.md` |
| `step-09-month-end-setup/work/month-end/instructions.md` | 30-day terms, matching rule (8.1), ageing, disputed invoices, 10.3 |
| `step-09-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md` | Points to `instructions.md`; restates 8.2, 4.3, final notices at 45 days |
| `step-09-month-end-setup/work/month-end/build_report.py` | The rules written into code: 30/60/90 bands, hold if more than 60 days or more than 10 percent over the limit, final notice window 45 to 60 days, exact-match rule |
| `step-05-overnight-client-job/work/brief.md` and `step-07-overnight-client-job/work/brief.md` | The stage table, hold test (4.1 to 4.4), 5.2, 5.3, 6.2, 10.2 |
| `step-08-shared-worker/work/who-can-send.md` | "The rule" paragraph meant for the project instructions: draft only, Rosa releases messages (5.3, 10.3, 11) |
| `step-14-role-contract/work/role-contract.md`, `step-15-.../role-contract.md`, `step-16-.../role-contract.md` | Pointers to "Policy v4.0", plus the review checks. A pointer is the right shape; no owner of the KSoR is named yet (instruction 8) |
| `step-15-operating-rhythm/work/first-10.md` | Points to 5.1 and 5.2 and says to stop if the version can't be verified |

### 4. Deliverables that quote the rules (copies of wording, not sources)

`step-04-second-opinion/work/bank-summary.md` (and its `.docx` and `.pdf`, and the step-06 copies), `step-03-behind-the-screen/work/reminder-list-run-1.md`, `step-03-behind-the-screen/work/desk-sheet.md`, `step-01-first-whole-job/work/claude/summary-for-rosa.md`, `step-11-ai-fluency/work/4d-plan.md`, `step-12-critical-thinking/work/claims.md`, `step-13-chatbots-to-ai-workers/work/ladder.md`, `step-15-operating-rhythm/work/split-plan.md`.

### 5. Outside the repo (I cannot see these: check them yourself)

- The rules in your Claude project instructions, and any policy file in the project's files.
- `step-15-operating-rhythm/work/one-line-run.md` names a **"Library copy" of the policy** and uploaded copies `customers(4).csv` and `figures(8).csv` in ChatGPT. Those are copies in a rented app.
- Claude's or ChatGPT's memory, if it is on.

## Which one wins

**The policy file wins** for every rule, and `customers.csv` wins for limits and terms. Every other copy is derived. Where the copies disagree, the policy is right.

**The copies already disagree on one rule (day 60):**

- Policy 5.1 says 60 days overdue: "account placed on hold". Policy 4.1 says "more than 60 days overdue". The approved copy is unclear about its own edge.
- The step 8 skill treats **60 or more** as "hold review".
- The step 9 script puts **exactly 60** in the final-notice list, and holds only above 60.
- The step 5 brief already lists "an invoice at exactly 60 days overdue" as a case for a person.

## Gaps (said honestly)

- There is no KSoR as a governed store yet. The policy is a Markdown file in a client folder, with an owner and a date written in its own table but no change log. Step 20 builds the KSoR.
- Approved reminder templates, which policy 5.2 relies on, are not in the repo.
- The skills, instructions and script that restate the rules have no owner, no approval date and no link to the version they copied.
- The policy's day-60 wording needs Rosa's ruling.

## Memory: what each app remembers, what it may keep, who wins

Based on chapter 4.3 (Memory remembers). In today's products memory belongs to a person's account or a project, never to the worker.

### What each app remembers about Copperleaf now

| Place | What it holds today | How I know |
| --- | --- | --- |
| Claude account memory | Nothing: memory is not switched on | Checked from Claude's side in this session |
| Claude project memory (the `learn-ai-at-work` project) | **Unknown** | I can't see it. Check it yourself (below) |
| Claude project instructions | Not memory, but also invisible to me. The "draft only" rule from step 8 should be here | Not visible. Check it yourself |
| ChatGPT account and project memory | **Unknown** | I can't see it. Check it yourself |
| ChatGPT project files | Not memory, but they are copies of Copperleaf's rules: a "Library copy" of the policy and uploaded `customers(4).csv` and `figures(8).csv` | Named in `step-15-operating-rhythm/work/one-line-run.md` |
| The repo | No memory. The register, run history and `corrections.csv` are records of where the work stands (SSoR) | `step-09-month-end-setup/work/month-end/corrections.csv` is Rosa-confirmed allocations |

**To check yourself:** open each app's settings, find memory (and each project's memory), read every entry that mentions Copperleaf, and compare it with the policy. Write down any entry that states a rule, a figure, a status or an approval.

### What the worker may and may not remember

| May remember (continuity, preferences, where to look) | Must not remember (it lives in a record) |
| --- | --- |
| Ben wants the reminder list sorted by days overdue, with totals first | Payment terms, credit limits, thresholds (500, 2,500, 250, 10,000) and reminder day counts: KSoR |
| Amounts are written with two decimals and thousands separators | Who may approve what: KSoR (policy 11) |
| Westgate pays two invoices in one transfer and emails a remittance, so check `emails/` | Whether an invoice is paid, disputed or on hold: SSoR and the ledger |
| Riverside Deli once paid with the reference "OCT STATEMENT", so never assume the invoice | "PAY-9037 was confirmed by phone", "INV-4199 is in dispute": SSoR case file |
| Terms changed on 1 March 2026, so read `customers.csv` and policy 2 | "Terms are 30 days" or "Harbourline is on hold": stale the moment it changes |
| Harbourline asked for a payment plan, so check its status before chasing | "Rosa approved it": a typed claim, never a fact |
| | Bank details and contact names (policy 10.1, 10.2): never stored anywhere |

The test for any entry: does it say **where to look**, or does it say **what the answer is**? Only the first is allowed.

### If memory and the policy disagree

**The policy wins.** For rules, the approved knowledge (KSoR) wins: policy v4.0, and `customers.csv` for limits and terms. For where a job stands, the case file (SSoR) wins. For current state, the company's record wins. A memory entry is never the final word, even one a person reviewed.

The disagreement is not silent. The worker answers from the policy, and flags the clash to the record's owner (Rosa for the policy), so a disagreement is always flagged, never silent. The record may itself be wrong, but only its owner can change it.

### The wipe test

If all memory were wiped tonight, would tomorrow's work still be correct? For Copperleaf's setup the answer should be yes, because the rules are in the policy and the state is in files. **Not yet proven:** until you have read the project and ChatGPT memories, I can't say nothing authoritative is stored there. Also, the contract's "Memory" line should move the register, run history and corrections to the SSoR (for instruction 8). Memory keeps only preferences and pointers.

## SSoR: where each piece of work stands

Based on chapter 4.4 (SSoR tracks where the work stands). One case file for each **matter** (an invoice, a payment, a dispute). The company's system holds the fact; the case file holds the story: what happened, what it waits for, who did what, and why. Entries are checked when added, nothing is overwritten (a correction is a new entry), and a worker may record "waiting for Rosa", never "Rosa approved". The file records; it does not act.

### The two examples, traced to the repo

| Matter | Where the repo says where it stands | What is missing |
| --- | --- | --- |
| **PAY-9037** (Riverside Deli, 495.46, reference "OCT STATEMENT") | (1) `corrections.csv`: "Confirmed by Ben by phone with the customer; pays INV-4220 in full", dated 2026-11-02. This is the only place that says it was confirmed. (2) `rosas-decisions.md`: still "hold as unallocated until Ben confirms". (3) `october-report.md`: still unallocated, "reference is not a single invoice number". (4) `rhythm-run/record.md` (step 15): INV-4220 "payment status unclear", left off the chase list. (5) `invoices.csv`: INV-4220 still `Open`, nothing paid. (6) `payments-week-44.csv`: the bank fact | One place that all of these point to. The report and the step 15 run did not see Ben's confirmation, so their answers are behind. I have not re-run the report to check |
| **INV-4199** (Brickyard Bistro, 1,084.06) | (1) `invoices.csv`: status `Disputed`. (2) `copperleaf/emails/02-brickyard-dispute.md`: the customer's claim, dated 2 October: four of six cases returned on 1 September, asks for a credit note; the photo attachment is not included. (3) The figures files and reports keep it out of the age bands | A dispute log: policy 6.1 says a dispute is logged within 2 working days with invoice, reason and evidence, and I found none. No record of who decides it is valid (policy 6 doesn't say), and no credit note status (6.3) |

### Is there one case file per matter today?

**No.** What exists instead:

- **Ledger status columns** (`invoices.csv`): `Open`, `Paid` or `Disputed`. A fact flag with no date, no who and no reason. It is also the ledger *before* last week's payments, so it is behind by design (INV-4118 shows `Open` although PAY-9016 paid it).
- **`corrections.csv`:** the closest to an SSoR. Each row says who confirmed what and when. But it holds only allocations, it is one table for all matters, and anyone with the folder can edit or delete a row, so "nothing is overwritten" is not enforced.
- **Decision memos and run records** (`rosas-decisions.md`, each step's `record.md`): a story, but a snapshot, written for one run. The next run only sees them if the brief names them.
- **Memory:** must not be used for this (see the Memory section).

**What this cost already:** the step 15 run did not read `corrections.csv`, so it called INV-4220's payment status unclear after Ben had confirmed it. That is the failure 4.4 describes: a run guessing instead of reading where the matter stands.

### What a case file would look like here (a sketch, built only from lines already in the repo)

**`PAY-9037`**

- 2026-11-02: received 495.46, reference "OCT STATEMENT". Not an invoice number, so held unallocated (policy 8.1).
- 2026-11-02, Rosa: hold until Ben confirms with the customer.
- 2026-11-02, Ben: confirmed by phone that it pays INV-4220 in full.
- Waiting: the allocation in the ledger. The ledger is the fact, so this file points to it and does not say "allocated" until it shows.

**`INV-4199`**

- 2026-08-31: invoiced 1,084.06, due 2026-09-30.
- 2026-10-02: Brickyard Bistro emails a damage claim and asks for a credit note. Attachment missing.
- Ledger status `Disputed`. No date recorded.
- Waiting: a named person to decide whether the dispute is valid. Reminders stop meanwhile (policy 5.2, 6.2).

### Gaps (said honestly)

- There is no SSoR, and the book says SSoR is at the idea stage. In Part II you keep each case file by hand, one file per matter, and the worker *proposes* each entry for a person to add. Step 20 is where this gets built.
- There is no dispute log, no credit note record, no reminder history (the step 15 run said it had none) and no register of unallocated payments except what each report prints.
- Nobody is named to decide whether a dispute is valid.
- The contract's "Memory" line (register, run history, confirmed corrections) is really the worker's case files, and should be renamed in Draft 3 (instruction 8).

## DSoR: the door the worker acts through

Based on chapter 4.5 (DSoR acts). The governed door sits between the worker and the company's real systems. Its rule: **it never takes the worker's word for anything; it checks for itself.** Reading, drafting and building a register may happen outside the door. A payment, a status or an approval never should. The book also says that until Part VI, you set limits with what products already offer: read-only access, approval steps and no write access. The worker then acts under your own login, so your permissions are its limits.

### Through what does the worker act today?

| Route (as seen in this session) | What it can do | Real system? |
| --- | --- | --- |
| File connector on `mcp-hackathon` | List, read, write, edit, create and move files anywhere in the folder, including `copperleaf/`, `AGENTS.md` and the step READMEs. `write_file` overwrites without warning | The only thing it changes. The files are drafts and records, not a ledger |
| Claude Docs, published pages | Make documents and pages. A person approves each publish | No |
| Message-draft card | Shows a draft email or text with Copy and Open in Mail. A person taps | No. Nearest path to a send, and a person still sends |
| Web search and fetch | Read the open web | No |
| Connector directory | Search and suggest connectors. Does not connect one | No |
| Code in Claude's own sandbox | Calculations. Network access is off, and it does not hold Copperleaf's files | No |

**Not present:** email, chat, payment, bank, accounting-system and GitHub connectors. Nothing here can send a message, move money, change a customer's details or touch the ledger. `invoices.csv` is a file the worker reads and is told never to edit. "Applying" a payment so far means computing it in a report, or writing Rosa's or Ben's confirmation into `corrections.csv`, which people decide.

### The six checks, against our setup

| Check (4.5) | Does it exist? | What actually happens |
| --- | --- | --- |
| 1. Who is asking? Its own identity | **No** | No worker identity. It acts in the learner's Claude session. The contract says "not yet provisioned". It also can't tell who is typing: "Rosa here" is just text (step 8) |
| 2. Under whose authority? A named principal, inside delegated limits | **Partly, on paper** | The contract names Rosa as owner and the six authority verbs. In practice the instructions are the limit, and instructions are not locks (step 5) |
| 3. Which rules apply? Checked by the system, not the model | **No** | The model decides whether "never send, never commit or push, drafts only" applies. The only system control is that no sending tool is connected. The file connector can still edit the instruction files |
| 4. Does a person approve? Queue, from their own login | **Partly, by habit** | Rosa signs before anything reaches a customer (policy 5.3, 11). Changes are read in GitHub Desktop's **Changes** before a commit. Each publish needs approval. There is no approval queue, and an approval is not recorded from the approver's own login |
| 5. What do the systems show now? The door reads state itself | **Partly** | The worker reads the CSVs itself and does not rely on being told. But the CSVs are behind by design (the ledger is before last week's payments), and there is no live system |
| 6. Has this already happened? Retries must not repeat | **No** | The contract says "check for an existing output before creating another", but only as an instruction. A repeated run can overwrite or duplicate a file |

**Evidence left behind.** The book wants one system-made record per action: who asked, under whose authority, which rules ran, who approved, what happened. We have no such record. We have the git history, but only for what a person commits. We also have run records (`record.md`, `test-and-approval.md`, `who-can-send.md`), written by the worker about itself, so they are the worker's account and not the system's. Approval lines are blank ("Approved by: ______").

### Honest summary

The worker is safe today for one reason: **it has no tool that can do anything that matters.** That is a limit, not a door. It would not survive adding one: a mail or accounting connector would arrive with none of the six checks, which is why step 8 says connecting one needs Rosa's approval. The contract's Tools line says "narrowly scoped, read-only connectors", but the connector we use today can write to the whole folder, so the contract describes a setup that does not yet exist.

### Gaps and what to check yourself

- No identity for the worker, no approval queue, no action log, no retry protection. Chapter 7 turns the contract's authority lines into the Authority Envelope. Part VI teaches DSoR itself.
- Check in the app's settings whether file writes ask for permission each time (I can't see that setting), and which connectors are switched on for the project.
- Check that only Rosa can edit the project instructions, and who can edit the folder.
- Decide, for Draft 3, whether the file connector should be narrowed to `work/` or made read-only for `copperleaf/`.
