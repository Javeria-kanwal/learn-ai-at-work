# Where the five briefs ran and where their results live

## Where the work ran
All five briefs ran in a Claude cloud session (a private Linux workspace in Anthropic's cloud), working on a fresh clone of your fork. None of it ran on your own computer, and this session was not linked to your computer.

## Brief by brief

| Brief | Where it ran | Where the result is kept now |
|---|---|---|
| 1. Credit limits | Cloud workspace; a short script read `copperleaf/customers.csv` | `work/briefs/01-credit-limits.md`: a file on your fork's branch `step-13-five-briefs` on GitHub, and a copy in the cloud workspace. Not yet in your folder on your computer. Also in this chat. |
| 2. Overdue spreadsheet | Cloud workspace; script read `figures.csv`, openpyxl built the file, LibreOffice recalculated it | `work/briefs/02-overdue.xlsx` and `02-overdue.md`: on the branch and in the cloud workspace. The xlsx was also sent to you as a download in this chat. |
| 3. Due 2 to 6 November | Cloud workspace; script filtered `figures.csv` | `work/briefs/03-due-this-week.md`: on the branch and in the cloud workspace. Also in this chat. |
| 4. Westgate remittance | Cloud workspace; read the email, the payments file and `invoices.csv` | `work/briefs/04-westgate-remittance.md`: on the branch and in the cloud workspace. Also in this chat. |
| 5. Note for Rosa | Cloud workspace; written from the results of briefs 1 to 4 | `work/briefs/05-note-for-rosa.md`: on the branch and in the cloud workspace. Also sent to you as a download in this chat. It is a draft and was never sent to Rosa. |

The check prompt answers for every brief are inside each brief's own file, so they live in the same places.

## What is kept where
- **Safe: the branch on your fork.** `step-13-five-briefs` on GitHub holds all six files from `work/briefs/`. It survives whatever happens to this thread. It reaches your computer only when you fetch it in GitHub Desktop (Fetch origin, then choose the branch).
- **Temporary: the cloud workspace.** The clone and its files can be reached for up to 30 days, sometimes less, and are not shared with any other session.
- **Only in this chat:** my explanations, the two download cards, and the notes on the wrong `step-04` path and the disputed invoice (the path note and the disputed-invoice note are also written into `02-overdue.md`). Scratch files, such as the recalculated CSV I used to check the xlsx, were not kept.
- **Downloads:** `02-overdue.xlsx` and `05-note-for-rosa.md` were sent to you as files. Whether you saved them depends on your app.

## If you deleted this thread
- **Lost:** the conversation itself, my explanations, the download cards, and probably the cloud workspace copy.
- **Not lost:** everything pushed to your fork, so the six `work/briefs/` files on the branch, and any file you already downloaded or fetched.
- **Lost for good if not pushed:** anything in the workspace that was never pushed. This file is pushed to the same branch in the next commit.
- **Not done by me:** the checks you have to do yourself, re-adding one total and opening one source row. They are not recorded anywhere yet.
