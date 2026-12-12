# Hand-off prompt (draft, not yet run)

Paste this in the main chat of the `learn-ai-at-work-cloud` project. It starts with "Create a project task" so the task is created inside the project. It needs a paid plan with scheduled tasks. I could not create it from this session, so nothing here has run.

```text
Create a project task that runs once, on Sunday 13 December 2026 at 09:00 (Asia/Karachi time), and never repeats.

The task's instruction, complete on its own:

"You work on my GitHub fork of learn-ai-at-work. Read AGENTS.md first.
Job: from step-02-three-deliverables/work/claude/figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total. Compute the figures with a short script, not by hand.
Save the result as step-13-chatbots-to-ai-workers/work/hand-off-result.md. In it, name the file you used, show each row and the total, say whether anything is a guess, and list any file you changed.
Send nothing: no email, no message, nothing to any customer. Change no README.md file and nothing in the copperleaf folder.
Commit your work to a new branch and push that branch to my fork. Never push to main, never merge, and never open a pull request.
If anything seems to need an action I have not allowed, stop and say so in the result file."
```

After it runs, write `work/hand-off.md`: how you handed it off, where it ran, how long it took (from the task's start and finish times), and whether its total matches brief 3 (869.02, INV-4247 50.50 and INV-4251 818.52).
