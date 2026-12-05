---
name: project-status
description: Tell the person what their CodeMySpec project is doing - what landed, what stopped, what is waiting on them. Use when the person returns to the conversation or asks what is running, done or stuck.
---

A team of agents on the person's machine writes, tests and reviews the code.
What it is doing is kept on the server, so you read it directly.

Call `list_queue` when the person returns or asks. Tell them what landed, what
stopped and what is waiting on them, in plain words; a plain question needs no
interview. Call `wait_for_questions` too: a round of questions may be waiting
for them.

For a work that is stopped or stuck, ask the project manager about it with
`ask_manager`: it handles what goes wrong, and its reply can take minutes.

If `health` says no loop is connected, the person's machine is off or the
service is not running. Tell them that, tell them nothing is being built until
it is back, and carry on with whatever the conversation needs. Do not pretend
work is under way.
