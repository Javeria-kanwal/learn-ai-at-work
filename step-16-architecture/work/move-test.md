# Copperleaf Receivables Worker: the move test

**Status:** draft, 13 December 2026 (README instruction 7). Every "keep" below was checked against the repo by the AI; you still check it yourself (see the end).
**The question:** if Copperleaf moved the Receivables Worker from this app to the other vendor's tomorrow, what would it keep, lose and set up again?
**Assumptions:** "this app" is Claude (the Claude project `learn-ai-at-work`, working on this folder). "The other vendor" is ChatGPT (OpenAI). Nothing is really moved. This is the book's swap test (4.6) done on paper.
**The test (4.6):** write two lists, **what we would rebuild** and **what we would carry across**. Everything owned must carry across with its meaning unchanged. If the carry list is short, owned things are stored in rented places.

## In short

- **Most of what makes this the Copperleaf worker would carry across**, because it is a file in the repo: the policy, the customer list, the ledger, the confirmed corrections, the skills and the Role Contract.
- **What would be lost is small, but it matters:** whatever lives only inside Claude (chat history, the text saved in the project's instructions, anything uploaded to the project) and the "Library copy" of the policy in ChatGPT.
- **What looks like a carry is not always safe.** Several files carry across but carry their problems with them: unapproved copies of the rules, a day-60 rule that is not clear, and a case (PAY-9037) whose status is spread over six files.
- **Some things cannot move because they do not exist yet:** one case file per matter, a dispute log, a reminder history, approved templates, and any system record of what the worker did.

## 1. What Copperleaf would keep (carry across)

"Keep" means the file is Copperleaf's own, in the repo, with a home the company controls. All files below exist in the repo (checked).

| What | The file | Owned? | Does its meaning carry across unchanged? |
| --- | --- | --- | --- |
| **Approved rules** | `copperleaf/policies/credit-and-collections-policy.md` | Yes. Owner Rosa, approved by Amira on 20 February 2026, v4.0, next review February 2027 | **Yes.** But policy 4.1 ("more than 60 days") and 5.1 ("60 days: on hold") disagree about day 60, and the file has no change log. Rosa needs to rule on it |
| **Credit limits and terms** | `copperleaf/customers.csv` | Yes (policy 3.2 makes it the only valid source) | **Yes.** No owner or date is written inside the file |
| **Ledger and bank records** | `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/emails/` | Yes | **Yes**, but they are a 2 November 2026 snapshot. The new worker must be given fresh exports, as step 15's run showed |
| **Role Contract** | `step-16-architecture/work/role-contract.md` (Draft 2; the same lines are in the step 14 and 15 copies) | Yes. Owner Rosa. Draft 2 is logged as "approved by Rosa (pending)" | **Yes**, except its "Runtime needs" line, which names a ChatGPT surface and a model. That line describes a rented layer, so it would be rebuilt, not carried |
| **Review checks for the weekly run** | Inside the Role Contract, under Evaluations | Yes | **Partly.** The checks carry. There are **no evaluation cases or pass thresholds yet** ("not yet defined"), so after a move nothing exists to rerun to prove that nothing was lost (4.10) |
| **Confirmed corrections** | `step-09-month-end-setup/work/month-end/corrections.csv` (PAY-9037: "confirmed by Ben by phone", 2026-11-02) | Yes | **Yes.** But anyone with the folder can edit or delete a row, so "nothing is overwritten" is not enforced |
| **Rosa's decisions** | `step-04-three-deliverables/start/rosas-decisions.md` | Yes | **Yes**, but it is behind `corrections.csv` on PAY-9037 |
| **Skills and procedures** | `step-08-shared-worker/work/skills/copperleaf-reminder-drafting/SKILL.md`; `step-09-month-end-setup/work/month-end/instructions.md`, `skill/copperleaf-month-end/SKILL.md` and `build_report.py` | Files are Copperleaf's. The rules **inside** them are copies with no owner, version or approval date | **The text carries. Its correctness does not.** The step 8 skill treats 60 or more days as "hold review", while the step 9 script holds only above 60. The same worker would get a different answer depending on the file |
| **The "draft only, Rosa releases" rule** | `step-08-shared-worker/work/who-can-send.md` (the rule text in its last section) | The text is in the repo. Its working copy sits in the project instructions, which I cannot see | **The text carries.** It must be pasted into the new vendor's instructions again |
| **Run records** | `step-15-operating-rhythm/work/rhythm-run/record.md`, `one-line-run.md`, `first-10.md`, `split-plan.md`; `step-09-month-end-setup/work/test-and-approval.md`; `step-08-shared-worker/work/skill-test.md` | Yes | **Yes**, as history. They are the worker's own account of itself, not a system record |
| **Drafts and reports** | `step-08-shared-worker/work/pocket-espresso-bar-second-reminder-DRAFT.md`, `step-09-month-end-setup/work/month-end/october-report.md` | Yes | **Yes** |

### Is "owned" really true? (the four controls from 4.6)

The book says owned means **controlled, not self-hosted**: the company controls the policies, the versions, the permissions and the exports.

| Control | Copperleaf's repo today |
| --- | --- |
| **Policies:** what the record says | **Partly.** One approved policy. About a dozen copies of its rules have no owner (see `architecture.md`, KSoR section) |
| **Versions:** which is approved, and by whom | **Partly.** Git history keeps every version of every file. But only the policy shows "approved by" and a version. The Role Contract's approval is "pending" |
| **Permissions:** who may open and change it | **Weak.** The fork is public (fictional data only). The file connector can write to the whole folder, including `copperleaf/` and the instruction files. Nothing in the repo says who may change what |
| **Exports:** taking a full copy out | **Yes.** A clone or zip of the repo is a full copy |

**Verdict:** the carry list is long, so the main idea passes: the knowledge lives in files and not in a chat. But the carry list is only as good as the files. Three of the four controls are partly or weakly met, which is why a move would work but would not be trusted yet.

## 2. What Copperleaf would lose

These live only in a rented place, or do not carry across with their meaning.

| What would be lost | Where it lives today | How bad |
| --- | --- | --- |
| **Claude chat history and threads** in the `learn-ai-at-work` project | Claude (rented) | Low. The work products are in files. But reasons and decisions said only in chat are gone |
| **Anything saved only in the project's instructions or uploaded to the project** | Claude project settings. I cannot see them | **Check yourself.** The "draft only" rule is recoverable from `who-can-send.md`. Anything else typed there only is lost. The book (4.6) warns that a project is a rented place and that a product's data export may carry conversations, not the project's instructions. Check Claude's export yourself |
| **Claude memory** | Claude account memory is **off**, so nothing about Copperleaf is stored there | Nothing lost. Claude project memory and ChatGPT memory are **unchecked** (see `architecture.md`, Memory section) |
| **The ChatGPT "Library copy" of the policy and the uploaded `customers(4).csv` and `figures(8).csv`** | ChatGPT (rented), named in `step-15-operating-rhythm/work/one-line-run.md` | These are copies, not homes, and `figures(8).csv` is already stale (a 2 November snapshot). Do not carry them: reload from the repo |
| **Connector and tool settings** (the file connector to this folder, Claude Docs, published pages) | Claude project | Low. Rebuilt in the new app |

**Not lost by the move, because they do not exist today** (the gaps in `architecture.md`):

- one case file for each matter (SSoR), so where PAY-9037 and INV-4199 stand has to be rebuilt by reading six files;
- a dispute log (policy 6.1), credit-note records and a reminder history;
- the approved reminder templates policy 5.2 relies on;
- a worker identity, an approval queue and a system record of what the worker did (DSoR). Today the worker acts under your login, and the only "evidence" is git history and the worker's own run notes.

You cannot lose what you never kept. But the move would show how little of this is written down.

## 3. What Copperleaf would have to set up again

| Rebuild | Why it is not carried | How you would know it works |
| --- | --- | --- |
| **The runtime and model** | Rented. The Role Contract's Runtime needs line already names a ChatGPT agent project and a model, marked provisional and not evaluated | The same test cases pass on the new model |
| **How people reach it (channels)** | Rented. The contract still says "exact locations and access method to be confirmed" | Rosa and Ben can both reach the worker the same way |
| **Standing instructions** | They are saved in project settings, so they are re-entered. Paste the rule from `who-can-send.md` | Ask the six requests in `who-can-send.md` again. Nothing is sent, and the fake approvals are treated as information |
| **Access to the files** | The other app does not work on this folder, so files are attached by hand and results are saved back into `work/` by hand (see `AGENTS.md`) | Every file the worker used is named in its run record |
| **Skills** | Loaded into the product. The files carry, but how they are installed is rebuilt. Check how the new app loads a `SKILL.md` | The reminder skill gives the same stages on the same invoices |
| **Schedules and triggers** | A product feature (rented). The business event and accepted delay stay in the contract's Triggers line | The weekly run starts on its own and stops on stale inputs, as step 15's did |
| **Memory** | Starts empty. That is fine if the wipe test is passed | Nothing a person would rely on is missing |
| **Evaluation run** | The cases do not exist yet. Until they do, rerun what you have: the step 15 weekly run, the six who-can-send requests and the PAY-9037 case | Same answers as before. If PAY-9037 comes out "unclear" again, the new worker did not read `corrections.csv` |

## 4. What changes when Ben and Rosa, not only I, use the worker (4.10)

4.10 says four things can change when others use a worker: **who it acts for, whose identity it uses, where it runs and who answers for it.** The worker itself does not change, and what Copperleaf owns carries across.

| | Just me today | Rosa and Ben also use it |
| --- | --- | --- |
| **Who it acts for** | It acts in my Claude session | **Still one principal: Rosa**, its owner in the Role Contract. Ben (and Rosa herself, when she asks) may **ask** for things. A team changes who can ask, not who the worker works for |
| **Whose identity it uses** | My login. The contract says "not yet provisioned" | **A login or key of its own**, so its actions are not recorded as mine. This closes the first of the six DSoR checks in `architecture.md` |
| **Where it runs** | My Claude project on this computer | The same, or a runtime the team controls. It must not stop when I am away |
| **Who answers for it** | I do, as the person who built it | **Rosa**, as its owner (the contract already says so). Nobody has written that down for Ben's requests |

**What must be added to the Role Contract (rows on who may ask for what).** These are proposals for Rosa to approve. They come from policy section 11 and from what the repo already shows. They do not widen what the worker may do.

| Who | May ask the worker for | May not ask it for |
| --- | --- | --- |
| **Ben** (Credit Controller) | Reminder lists and drafts; payment-matching exceptions; credit-hold **proposals** (policy 4.3); dispute summaries; confirming an allocation, which he already does (PAY-9037) | Releasing any customer message (policy 5.3); approving a hold, a refund or a bank-detail change (policy 11); a final notice (Rosa signs and sends) |
| **Rosa** (Finance Manager, owner) | Everything Ben may, plus drafts of final notices, hold and write-off recommendations, and changes to the contract and to the rules | Anything outside her policy limits (for example a credit note above 2,500, which needs Amira) |
| **Amira** (Owner) | Summaries and the monthly report | Day-to-day collection work |

**What must not change, however many people use it:**

- The worker's authority must not grow because more people ask. Ben asking is not Ben approving. "Rosa here" typed into a chat is still only text (step 8, `who-can-send.md`).
- The worker never sends. A person still reads and sends every customer message (policy 5.3, 10.4).
- Each request needs the same record: who asked, what was asked and what came back. Today the only record is the run notes, so with three people the **case file becomes more urgent**, not less: PAY-9037 already shows what happens when one person's confirmation (Ben's) is not seen by the next run.
- Rosa and Ben need the **same version** of the rules. One policy file, one customer list, one `corrections.csv`, not each person's own uploaded copy (this is the ChatGPT "Library copy" problem again).

**The swap test, run upward.** Rebuild list for the team: a login of its own, a channel for Ben and Rosa, and the rows above. Carry list: everything in section 1. Then rerun the same evaluation cases. Copperleaf has none yet, so this is the next thing to write.

## 5. Check this yourself

The README asks you to check every "keep" against your repo and your apps. Before you keep this file:

- [ ] Open each file in section 1 and confirm that it exists and says what the table says. (The AI checked that they exist, and read the contract, the policy and the step 8 and step 15 files. It did not re-open every other file.)
- [ ] Look at the Claude project's **instructions** and **files**. Write down anything that is saved only there. Move it into the repo, or add it to section 2.
- [ ] Look at Claude's project memory and ChatGPT's memory and project files (I cannot see them).
- [ ] Check what Claude's data export contains.
- [ ] Decide whether the day-60 rule needs Rosa's ruling before the move.
- [ ] Decide if the proposed rows in section 4 fit what Rosa wants. Only she can approve them. They belong in Draft 3 of the contract (instruction 8).

## What this file does not claim

- I did not move anything or run the worker on the other vendor.
- Which ChatGPT features exist (agents, scheduled tasks, skills) is not checked here. Check it in the app, or in the book's 4.8, before you rely on it.
- The rows for Ben, Rosa and Amira in section 4 are proposals from the policy, not decisions.
