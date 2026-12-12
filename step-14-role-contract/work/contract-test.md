# Copperleaf Receivables Worker — Contract Test
**Test date: 12 December 2026**
**Document tested:** `step-14-role-contract/work/role-contract.md` (Draft 1)
**Method:** Chapter 2.6's four first-draft checks.

## 1. Every field has an entry or is an open question
**PASS**

The six headings are present. The contract supplies identity, role, kind, mission and owner; responsibilities and KPIs; knowledge, memory, procedures and tools; authority, escalation and evaluations; channels, triggers and runtime needs. Unsettled details are explicitly listed under Open questions.

Quoted lines:
- “**KPIs:** Accuracy, completeness, timeliness and unresolved exceptions; targets and evaluation cases remain to be agreed.”
- “**Evaluations:** Test cases, pass thresholds and review cadence are not yet defined.”
- “Which dedicated account, approved source systems and operating permissions will be provisioned?”

The Change log is intentionally empty, as required for a first draft.

## 2. The owner is a named person, not a team
**PASS**

Quoted line:
- “**Owner:** Rosa, Finance Manager.”

Rosa is an individual with a named role, rather than a department or team.

## 3. Authority uses the six verbs, one rung per action
**PASS — with a point to tighten in a later revision**

Quoted line:
- “**Authority:** Observe — read records and identify exceptions. Recommend — propose matches, holds, credit-limit reviews and next steps. Draft — prepare allocations for review, statements, reminders, final notices, refund requests, dispute summaries, credit-note/write-off recommendations and customer communications. Execute — internal calculations, reports and registers explicitly authorised for the role. Escalate — suspected fraud, missing evidence, disputed or ambiguous records, policy conflicts and approval decisions. Never — send customer reminders or final notices, pay refunds, approve credits/write-offs/holds, change bank or customer details, allocate unidentified payments by guesswork, or make decisions reserved for people.”

The six required rungs are used and the prohibited customer-sending, payment and bank-detail actions are not granted to the worker. However, “internal calculations, reports and registers explicitly authorised” is broad: a later version should name the exact permitted executions and their conditions. This is a clarity improvement, not a failure of the first-draft verb check.

## 4. No vendor or model appears outside Runtime needs
**PASS**

The only explicit platform and model references are inside the dated Runtime needs line:
- “**Runtime needs (12 December 2026):** **Surface:** ChatGPT agent runs started by scheduled tasks, using a dedicated **Copperleaf Receivables Worker** project...”
- “**Model and effort:** GPT-6, Instant/default effort (provisional, not yet evaluated)...”

The other sections describe the role, responsibilities, knowledge, procedures and limits without naming a vendor or model.

## Could someone else run this worker on another vendor's app using only this page?

**Not as written.** The role itself is substantially portable: it names the worker, mission, owner, responsibilities, knowledge, procedures, authority, escalation and open questions. But the Runtime needs specify “ChatGPT agent runs”, a ChatGPT project and “GPT-6, Instant/default effort”. Another vendor would need its own surface, project/knowledge arrangement, model and effort configuration, and equivalent connector and scheduling capabilities. The exact work-folder/channel locations and access method are also still open questions.

A person could use the role and limits as a strong starting specification on another vendor, but could not configure and run the worker from this page alone without translating and resolving those runtime details.

## Overall result

- **Check 1:** Pass
- **Check 2:** Pass
- **Check 3:** Pass, with a clarity improvement noted
- **Check 4:** Pass
- **Cross-vendor portability:** Not yet; runtime-specific details and unresolved setup questions remain.

No changes have been made to `role-contract.md`.
