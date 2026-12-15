---
name: tasks
description: Make the specification executable and turn it into the task list - one failing browser test for every stage of every journey, then tasks.md, where passing those tests is the work. Use after plan, before implement.
argument-hint: "Optional: which journeys"
---

```text
$ARGUMENTS
```

Read `.code_my_spec/plan.md` and the journeys under `.code_my_spec/journeys/`.

1. **Set up** the project and the browser test tool as the plan says, so the
   plan's one command runs.
2. **Write the tests**, as [references/tests.md](references/tests.md) says:
   one for each stage that has none, named `<journey slug>: <stage id>`.
   Run them. Each fails because its page is not there yet, and for no other
   reason. Commit them.
3. **Write `.code_my_spec/tasks.md`**: what has to be built first for any
   journey to work, then for each journey in order, a task for each stage
   or small group of stages. Every task is a line `- [ ] T001 [slug] what to
   build, in which file (stages it makes pass)`. Mark `[P]` what can be done
   alongside the task before it. Commit.

Tell the person how many stages and tasks there are. Next is
`/codemyspec:implement`.
