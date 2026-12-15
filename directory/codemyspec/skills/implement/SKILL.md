---
name: implement
description: Build the app by working through tasks.md until every stage's browser test passes. Use after tasks, or to carry on a build that was started.
argument-hint: "Optional: which journey to build"
---

```text
$ARGUMENTS
```

Read `.code_my_spec/plan.md`, `.code_my_spec/tasks.md` and the journeys.

Work through the tasks in order from the first one not ticked, building what
the plan says where the plan says. After each journey run its tests and the
ones before it, and put right what fails. Tick each task `[X]` and commit as you go. Do
not stop to ask between tasks.

When every task is done, run every test once more from an empty database,
start the app and look at it yourself, and tell the person how many stages
pass of how many, how to start it, how to run the tests, and what is left.
