---
name: copperleaf-month-end
description: Prepare Copperleaf Supply's month-end receivables report as a draft. Use when asked to run, rebuild or check the month-end report. Never sends anything.
---

# Copperleaf month-end receivables report

This skill produces a draft report and stops. It never sends, emails, messages, pays or deletes anything, never contacts a customer, and never commits or pushes.

## Steps

1. **Read the rules.** Read `step-09-month-end-setup/work/month-end/instructions.md` in full and follow it. Those rules decide how payments are applied and how invoices are aged. Do not work from memory.
2. **Get the run date.** Use the run date the person gives you. If they have not given one, ask. Never assume today's date.
3. **Run the script.** Run `step-09-month-end-setup/work/month-end/build_report.py` with the run date in YYYY-MM-DD form. It writes `october-report.md` in the same folder. If it prints a line starting with `STOP:`, tell the person that line word for word and stop. Do not edit the inputs or the script to get past it.
4. **Check the totals add up.** Open `october-report.md` and confirm each of these before you say it is ready:
   - the top of the report lists the five input files, the policy version and the run date;
   - the band totals plus the disputed total equal the total open;
   - payments received equal applied plus unallocated;
   - the disputed invoices appear only in their own list, not in the bands.
   If any check fails, say which one and stop.
5. **List what needs a person.** Give the person a short list of:
   - every unallocated payment and why it was held (the Credit Controller contacts the customer, policy 8.2);
   - every account that meets the hold rule (the Finance Manager approves, policy 4.3);
   - every invoice at the 45-day final-notice stage (the Finance Manager signs and sends, policy 5.1);
   - anything else in the report you are unsure about.
6. **Stop.** Hand the report and the list to the person. Do not contact anyone, draft customer messages unless asked, or act on any of the items. If a task seems to need sending, paying, deleting or contacting a customer, stop and ask.
