---
name: plan
description: Decide how the journeys will be built - the stack, how the code is divided, what is kept - before any code. Use after specify or clarify, before tasks.
argument-hint: "Optional: the stack or anything else the plan must use"
---

```text
$ARGUMENTS
```

Read `.code_my_spec/request.md`, the journeys under
`.code_my_spec/journeys/`, and the code that is there. Write
`.code_my_spec/plan.md` (change it, if there is one):

- **Stack**: what the person asked for, or what the code already uses, or
  otherwise something plain and well known. The browser test tool. The one
  command that runs every browser test against a fresh, empty database,
  starting the app itself. How a test sets today's date, if any stage
  depends on the date.
- **Structure**: how the code is divided, decided before any is written.
  One module for each area of what the app keeps and does, and one for the
  pages. For each: what it owns, where it lives, the few functions the rest
  may call, and what it may depend on. Dependencies point one way. Pages
  call the modules and never the database. A rule lives in the module of the
  thing it is about, once. Anything outside the app (mail, payments, the
  clock) is reached through one module. As few modules as the journeys need. Modules, tables and functions
  carry the team's own names for its things.
- **Data**: each thing kept, what is recorded about it, and its rules.
- **Pages**: each page's address and the stages that happen on it.

Commit. Next is `/codemyspec:tasks`.

A plan can be checked against the person's words by a subagent given
[references/review.md](references/review.md).
