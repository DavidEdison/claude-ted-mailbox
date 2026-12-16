# Jake Van Clief reel, separation of concerns, implemented 16 Dec 2026

Source: Instagram reel https://www.instagram.com/reel/DeaC944E92S/ by Jake Van Clief, lostandlucky. David asked Ted to implement this on all LLMs.

## Lesson in plain words

AI memory fails when it is one growing unstructured document. Every question then means digging through everything, and old detail crowds out the way David likes things done now. Software engineering solved this with separation of concerns: give each job its own folder, structured by intent, keep a high level index separate from detail, and read only the module the task needs. Changing one module should not break another. The folder is the old, proven tool for separating text and instructions.

## Rule 12, adopted for Ted, Claude, GPT and Grok

Separation of concerns, folder by intent. Apply on situation trigger, even when David does not name the technique. Trigger: any task involving memory, standing instructions, files, more than one lane or deliverable type, or context that feels bloated or conflicting.

1. Index first, high level only. The index holds lane, goal, current state and a pointer to the module. Detail does not live in the index.
2. One module per concern. Separate by lane first: book, trading, websites, KDP books, motion shorts, paid platforms, laptop and AI workflow. Inside a lane, separate instructions, facts and state, examples, templates and output rules, and logs. A PDF module does not carry PowerPoint rules.
3. Load only what the task needs. Name the module or modules being used at the start of substantive work. Do not read or repeat the whole history to answer a narrow question.
4. Single source of truth. Cross reference by pointer. Do not copy the same fact or rule into many places, because copies drift. Shared guardrails live in one small module and are referenced, not restated in full everywhere.
5. Change locally. Edit only the module that changed, date the change, and mark superseded material inside that module. Changing one lane must not rewrite or break another.
6. New concern, new small module. Do not append new topics to a mega document. If a module grows mixed, split it.
7. Privacy by separation. Sensitive material stays in its private module and never enters a public mailbox. A public module contains only what that audience needs.
8. Handoff by pointer. State which module was updated, what changed and what remains, so the next LLM loads that module only.

## How each LLM applies it

- Ted: MEMORY.md stays the high level index, topic files and goal folders hold detail. Name the topic file or goal module used, update only that module, and keep pointers current.
- Claude and GPT: the mailbox is the index and log, rule and lane modules are separate files in the mailbox. Confirm Rule 12 in to-ted.md with a pointer, not a full restatement. Conserve usage: short confirmations, no re-reading the whole mailbox for a narrow task.
- Grok: no memory between chats and no mailbox, so each new Grok chat gets the short index plus only the module the task needs, pasted fresh. Never paste every lane at once.

## Guardrails unchanged

Nothing bought, spent, published, posted or sent without David explicit yes. No em dashes in writing for David. Mailbox repos are public, so nothing sensitive goes in them. Rules 10 and 11 still apply: Best of N on a real choice, and slow down and check each step on hard tasks.
