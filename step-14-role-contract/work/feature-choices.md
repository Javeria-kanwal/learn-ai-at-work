# Copperleaf Receivables Worker — Feature Choices
**Based on Chapter 2.4 of *The AI Agent Factory* | 12 December 2026**

Use the cheapest reliable feature for each job. A project carries standing instructions and approved files; a skill carries repeatable steps; code execution calculates figures exactly; a connector reads current information held in another system; research is for many external sources that need checking and citations; scheduled tasks start recurring runs. Connectors below mean narrowly scoped, read-only access and must be approved before use.

## 1. Match incoming payments (weekly)
- **Needs — Project:** shared policy, matching rules and output conventions stay available across runs.
- **Needs — Skill:** the same matching, partial-payment and exception-handling procedure must be followed each week.
- **Needs — Code execution:** calculate and reconcile amounts exactly; do not rely on mental arithmetic.
- **Needs — Connector:** read the current bank export, invoices, customer records and remittance advice from their source systems where available.
- **Needs — Scheduled task:** start the weekly run after the previous week's bank activity is available.
- **Doesn't need — Research:** this is matching against Copperleaf's own records, not research across external sources.

## 2. Prepare aged-receivables reports (weekly)
- **Needs — Project:** load the approved policy, definitions and reporting format consistently.
- **Needs — Skill:** apply the same ageing, grouping and exception-reporting steps each run.
- **Needs — Code execution:** calculate overdue days, ageing bands, balances and exposure accurately.
- **Needs — Connector:** read the latest checked invoices, payment allocations and customer records from their source systems where available.
- **Needs — Scheduled task:** produce the report on the weekly cycle after payment matching.
- **Doesn't need — Research:** the report is derived from internal ledger data and approved policy.

## 3. Prepare collection lists, statements and draft reminders (weekly)
- **Needs — Project:** keep approved policy, templates, customer-care rules and drafting constraints together.
- **Needs — Skill:** follow the reminder stages, dispute holds, statement checks and human-review steps consistently.
- **Needs — Code execution:** calculate overdue days, stage eligibility and statement totals exactly.
- **Needs — Connector:** read current balances, dispute status, reminder history and approved templates from their source systems where available.
- **Needs — Scheduled task:** prepare the weekly worklist before collection activity.
- **Doesn't need — Research:** customer communications must be based on Copperleaf's records and policy, not general web research.

## 4. Produce the month-end receivables report (monthly)
- **Needs — Project:** retain the reporting definitions, approved policy and required report structure.
- **Needs — Skill:** apply a repeatable month-end close and exception-summary procedure.
- **Needs — Code execution:** calculate total open balances, ageing bands, disputes and credit-limit exposure exactly.
- **Needs — Connector:** obtain the latest month-end ledger, payment, customer and dispute data from source systems where available.
- **Needs — Scheduled task:** start the report on the first working day of the month.
- **Doesn't need — Research:** this is an internal financial report, not a multi-source external research task.

## 5. Prepare credit-limit review packs (February and trigger-based)
- **Needs — Project:** load credit policy, approval thresholds and the standard review-pack format.
- **Needs — Skill:** follow the same evidence-gathering and review-pack procedure for each candidate.
- **Needs — Code execution:** calculate balances, recent late-payment frequency and exposure against limits.
- **Needs — Connector:** read current customer, invoice and payment history from source systems where available.
- **Needs — Scheduled task:** run the February review and periodically check for the trigger of two late payments within three months; an event trigger could replace the periodic check if a reliable source event is available.
- **Doesn't need — Research:** decisions are prepared from internal payment history and policy, not external web sources.

## Setup notes
- Build one Copperleaf project for shared instructions and approved knowledge; do not treat the project as the source of live ledger truth.
- Create task-specific skills for matching, ageing, collections, month-end and credit reviews, or a single well-tested receivables skill with clearly separated procedures.
- Keep code limited to deterministic calculations and checks; a person still decides disputed or ambiguous cases.
- Do not connect broad finance folders. Scope each connector to the minimum approved records, read-only.
- Research is not selected for any current responsibility. Reconsider only if a future job explicitly requires many external sources with citations.
- Scheduled runs must start fresh and rebuild from current source records and the durable unresolved-payment register/run history. Prevent duplicate outputs if a run is repeated.
