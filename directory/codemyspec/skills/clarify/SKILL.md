---
name: clarify
description: Ask the person the few questions whose answers would change the journeys, and write the answers into them. Use after specify, before plan.
argument-hint: "Optional: what to ask about"
---

```text
$ARGUMENTS
```

Read `.code_my_spec/request.md` and the journeys under
`.code_my_spec/journeys/`.

Ask, in one message, the questions whose answers would change what a person
sees or can do: what the team calls its things, what is kept about each,
who can do what, the rules, what is left out. Always ask for the team's own
names for its things and for the steps they move through, where they gave
none: those names are used everywhere after this, in the journeys, the
pages and the code. Beyond that, only what you could not reasonably choose yourself; give your
recommendation with each. If there is
nothing worth asking, say so.

When they answer, add their answers to `request.md` in their words, change
the journeys to match, and commit. Keep the id of any stage that already has
a test. Next is `/codemyspec:plan`.
