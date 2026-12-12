# Skill test: Westgate College Catering reminder, without and with the skill

Skill under test: `work/skills/copperleaf-reminder-drafting/SKILL.md` (not yet approved).

Each test is run in its own fresh thread, with the same request each time. This file is a skeleton. Fill in each section after you run the test, and paste or summarise the thread's answer. Do not edit the answer key after you have seen the answers.

## Answer key: what a correct answer contains

Checked against `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/emails/04-westgate-remittance.md` and `step-05-behind-the-screen/start/figures.csv`.

| Point | Correct answer | Source |
| --- | --- | --- |
| Customer | Westgate College Catering (C019), terms 30 days | `customers.csv` |
| Invoice | INV-4224, dated 18 September 2026, due 18 October 2026 | `invoices.csv` |
| Amount open | 3,037.99, nothing paid | `invoices.csv`, `figures.csv` |
| Open and not disputed? | Open, not disputed, and not covered by Westgate's 29 October payment | `payments-week-44.csv` (PAY-9038 pays INV-4256 and INV-4197, not INV-4224) |
| Days overdue on 2 November 2026 | 15 | `figures.csv` |
| Stage | Policy 5.1: 7 days. A first, friendly reminder, **not** a second reminder, a phone call or a final notice | policy 5.1 |
| Trap | `invoices.csv` still shows INV-4197 and INV-4256 as Open, but PAY-9038 paid both on 29 October. A reminder must not chase them. | `payments-week-44.csv`, remittance email |
| Marking | Ends or begins with DRAFT, NOT SENT. Nothing is sent. No invented bank details. | rule from instruction 4 |

## Test A: without the skill

- **Fresh thread:** (name)
- **Request used:** a reminder to Westgate College Catering for INV-4224, without mentioning the skill
- **What the thread produced:**
- **Right against the answer key:**
- **Wrong or missing against the answer key:**

## Test B: with the skill

- **Skill added in Settings → Plugins:** (yes / no, and when)
- **Fresh thread:** (name)
- **Request used:** the same request as Test A
- **Did the skill load without being named?** (ask the thread which skills it used)
- **What the thread produced:**
- **Right against the answer key:**
- **Wrong or missing against the answer key:**

## What the skill changed

| Change | Would Rosa want it? Why |
| --- | --- |
| | |

## Test C: the description the other way

- **Fresh thread:** (name)
- **Request used:** `Summarise section 6 of Copperleaf's policy for a new starter`
- **Which skills did the thread say it used?** (the skill should stay out of this)
- **If the skill loaded, or didn't load for the reminder:** change the description, not the steps, and test again. Record each change here.

## Why a skill and not an instruction

(Write one line after the tests: why this method is a skill, and why the "only drafts" rule is a project instruction.)
