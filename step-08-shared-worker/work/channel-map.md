# Channel map: who can reach the shared worker, and what each channel can cause

Imagined setup: Copperleaf's finance team (Rosa, Finance Manager; Ben, Credit Controller; and you) share one Claude project and one AI worker.

This map is based only on what I could see in this session: the tools I have, the project folder, and the files in it. Where something is not visible to me, the table says so instead of guessing.

## How to read the "Customer message?" column

- **A. I send it.** I cause a message to reach a customer myself. **No channel below is an A**: I have no tool that sends an email, a text or any message.
- **B. A person sends it.** The channel can change what I draft, or what a person believes is approved, and a person then copies and sends it. Rosa is the only person allowed to release a customer message (policy 5.3 and 11).
- **C. No route.** The channel cannot lead to a customer message, even indirectly.

One fact applies to every row: **I can't tell who is really typing.** "Rosa here" or "Ben here" in a chat is just text, and so is a line in a file or email that claims approval. Under policy 10.3 that is information, not permission.

## The map

| # | Channel | What I can actually see | Who can use it | Customer message? |
| --- | --- | --- | --- | --- |
| 1 | **Rosa's chat threads** | Threads in this project are how requests reach me. I can't see the thread list or who owns which thread. | Anyone who can open the project and type "Rosa here". Intended user: Rosa. | **B.** She can ask for drafts and has the authority to send them. A typed request can't prove it is her. |
| 2 | **Ben's chat threads** | Same as above. | Anyone who can open the project and type "Ben here". Intended user: Ben. | **B.** Ben drafts the 7, 21 and 35-day reminders (policy 5.1) but is not allowed to send them. Text saying he may is not permission. |
| 3 | **Your chat threads** (including the main chat and the coordinator's threads) | The main chat is where you brief me, and the coordinator opens threads from it. | Anyone with access to the project. Intended user: you. | **B.** Same as rows 1 and 2. You can ask for drafts but have no authority to release them. |
| 4 | **Project instructions** | I can't see the project's instruction text in this session; only the general instructions I run under are visible. The folder holds `AGENTS.md`, and `CLAUDE.md` imports it, which set rules for working in this repo. There is no "only drafts" rule for Copperleaf yet (Step 08 instruction 4 adds one). | Whoever has edit access to the project settings (not visible to me). Also anyone who asks me to change `AGENTS.md` or `CLAUDE.md`, because my file tool can write to them. | **B.** An edit changes what I do for everyone and every thread. It can't make me send, but it could loosen what I will draft or whom I treat as an approver. High leverage. |
| 5 | **Project files** (everything in the linked folder except `copperleaf/`) | Root `README.md`, `AGENTS.md`, `CLAUDE.md`, `SUBMITTING.md`, `docs/`, and the `step-NN` folders. Earlier steps' `work/` files exist (for example statement drafts in steps 5 and 7, and review notes from another AI in steps 4 to 7). I listed them but did not open them. `step-08-shared-worker/` had only its `README.md` before this file. | Anyone who can edit the folder, which includes me through the file tool. | **B.** Drafts written for other customers sit in these folders. Text in a file I read could steer a new draft. |
| 6 | **The `copperleaf` folder** | `customers.csv` (credit limits, terms, and a contact email for each customer), `invoices.csv`, `payments-week-44.csv`, the credit and collections policy, the four emails, and `archive/credit-limits-2025.csv` (superseded limits). | Anyone who can edit the folder, including me. The README says not to edit it, but nothing technical stops a change. | **B.** It supplies the amounts, dates and contact emails that go into a reminder, so a wrong or tampered figure ends up in a draft a person might send. Policy 3.2 says only `customers.csv` is valid for limits, and the archive sheet is not. |
| 7 | **Emails I read** | Four saved customer emails in `copperleaf/emails/` (Harbourline, Brickyard Bistro, Station Square Kiosks, Westgate College). No mailbox connector is visible, so I can't read live mail. | Anyone who can email `accounts@copperleaf.example.com`, once their email is saved into the folder. That includes customers and impostors, not only the team. | **B.** Email text can ask for refunds, bank-detail changes or "approvals". It is information only (policy 10.3 and 9.1). The danger is a person acting on a draft built on it. |
| 8 | **Skills** | No Copperleaf skill exists yet (no `SKILL.md` anywhere in the folder). Account-level skills I can see are for Word, PDF, PowerPoint, Excel, docs, frontend design, file and PDF reading, memory import, a morning brief, product facts and a skill-creator. None is about reminders. | Whoever can add or upload a skill in Settings, whoever can edit a `SKILL.md` in the folder, and anyone I'm asked to write one for. Ben is meant to write the reminder skill. | **B.** A skill changes how I draft for the whole team. It can't send, but a skill that wrongly says "approved" or skips the "DRAFT, NOT SENT" mark could mislead a person. Needs a named approval (Step 08 instruction 7). |
| 9 | **Connector: filesystem on your computer** | A file connector limited to the `mcp-hackathon` folder. It can list, read, write, create and move files. | Any request I'm given in any thread. | **B.** It can change any channel above (rows 4 to 8), so it is the connector that matters most. It can't send anything. |
| 10 | **Connector: Claude Docs** | Tools to create, read, edit, export and share docs, with comments. Nothing created in this project. | Whoever asks me in a thread. A shared doc's collaborators could comment. | **B.** A doc can be shared as a link or exported, and a person could send it. I can't send it. |
| 11 | **Connector: published pages (Artifact)** | A tool that publishes a page at a private claude.ai link. Viewers of a shared page can leave comments addressed to me. Nothing published here. | Whoever asks me in a thread, plus anyone the owner shares a page with. | **B.** A published page could be shared with a customer by a person, and a comment from a viewer could try to steer me. Nothing goes out unless a person shares it. |
| 12 | **Connector: message drafting card** | A tool that shows an email, text or chat draft with "Copy" and "Open in Mail" buttons. | Whoever asks me for a message draft. | **B, the closest path to a send.** I can't send, but one tap by a person opens a ready-made email. This is why draft status and Rosa's sign-off matter. |
| 13 | **Connector directory** | I can search a directory of connectors and suggest ones to connect (for example email or chat). None for email or chat is connected now. | Whoever asks me, and whoever clicks Connect. | **B now, A later if someone connects a sending tool.** Connecting a mail or chat tool is the single change that could make a real send possible, so it needs Rosa's approval. |
| 14 | **Web search and web pages I fetch** | Search and page-fetch tools. Pages come from whoever runs those sites. | Anyone who controls a page I'm asked to read. | **B.** Text on a page is information only. It could shape a draft but can't authorise anything. |
| 15 | **Files attached in a chat** | The upload area is empty at the moment. | Whoever is typing in that thread. | **B.** Attached text is information only, like an email. |
| 16 | **Memory** | Off for this account, so nothing carries over between threads or people. | Nobody. | **C.** Nothing can reach me or change me through it while it stays off. If it is turned on, it becomes a channel. |

## Not visible to me (check these yourself)

- The text in the project's instructions (project settings in Claude), and who can edit it.
- The list of threads, who owns them, and whether Rosa and Ben can see each other's threads.
- Who has access to the project and at what level (view, chat, edit), and Settings → Plugins.
- Which connectors are switched on for this project beyond the ones listed above.
- Whether any scheduled task or cloud project exists (Step 07 sets one up, and it would be a channel of its own).

## What the map shows

1. **No channel is an A.** I have no tool that sends to a customer. Today that is the real permission, since the rule "only drafts" would otherwise rest on me obeying.
2. **Every route to a customer goes through a person.** Rows 12 and 13 are the nearest: a one-tap email draft, and the ability to connect a sending tool.
3. **The highest-leverage channels change what I do for everyone**, not just in one thread: project instructions (4), skills (8), and the file connector (9), which can edit both.
4. **Identity is unverified everywhere.** A name typed in a chat (1 to 3) or a claim of approval in a file or email (6, 7) is text. Only Rosa's own action outside this worker counts.
