---
name: reverse-engineer
description: Turn an app that already exists into an executable specification - read its code, use it in the browser, and write the journeys it already provides, each stage with a browser test that passes against the app as it is. Use when the person has a repository with a working app and no journeys, wants to know what their app does, or wants to bring an existing app under CodeMySpec before changing it.
argument-hint: "Optional: which part of the app, or where it lives"
---

```text
$ARGUMENTS
```

The app is the answer. You write down what it does, as **journeys**: each a
thing a person comes to do, in stages that say what the person does and
sees. Each stage gets a browser test, and the specification is right when
every test passes against the app unchanged.

Change no file of the app. You add `.code_my_spec/` and the tests, nothing
else.

1. **Read it.** How it starts, its routes and pages, what it keeps, its
   forms, and its rules: who may do what, what is required, what is refused.
   Write `.code_my_spec/plan.md` as the `plan` skill shapes it (stack,
   structure, data, pages), saying what is there. Its one command runs every
   browser test against a fresh, empty database, starting the app itself;
   use the app's browser test tool, or add one in a folder of its own.
2. **Use it.** Start it on an empty database and go through it in the
   browser as each kind of person who uses it. The pages show what the code
   does not: the words, the order, what happens after a form is sent.
3. **Write the journeys** to `.code_my_spec/journeys/<slug>.yml`, as
   [journey-template.md](../specify/references/journey-template.md) says:
   one for each reason someone comes to the app, in the app's own names for
   its things. Follow [references/finding.md](references/finding.md), so
   that nothing the app does is left out.
4. **Write the tests**, as [tests.md](../tasks/references/tests.md) says:
   one for each stage, named `<journey slug>: <stage id>`. Run them. A test
   that fails means the stage is wrong about the app: put the stage right,
   never the app.
5. Commit. Tell the person the journeys, how many stages pass of how many,
   how to run them, and what in the app looked like a mistake. A mistake is
   written down as the app does it and listed in
   `.code_my_spec/found.md`; it is theirs to decide.

From here a change to the app is `/codemyspec:specify`: a new stage in these
journeys, then `plan`, `tasks`, `implement`.
