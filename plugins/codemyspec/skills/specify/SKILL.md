---
name: specify
description: Write what a person wants built as an executable specification - journeys whose stages each become a browser test. Use when no CodeMySpec loop is connected (or there are no CodeMySpec tools) and the person describes an app, a feature or a change they want. First of five steps - specify, clarify, plan, tasks, implement. With a loop connected, it hands the person's words to their team instead.
argument-hint: "What the person wants built, in their own words"
---

```text
$ARGUMENTS
```

That text is what the person wants. If it is empty, it is in the conversation.

A plain specification says what the app must do and leaves someone to judge
later whether it does. This one can be run: it is written as **journeys**,
each a thing a person comes to do, in stages that say what the person does
and sees. Each stage becomes a browser test, and the app is built when the
tests pass.

If you have a `health` tool and it says a loop is connected, pass the
person's words on with `send_request` and stop: their team builds it.
Otherwise:

1. Add the person's words, as they said them, to `.code_my_spec/request.md`.
2. Write the journeys to `.code_my_spec/journeys/<slug>.yml`, in the shape in
   [references/journey-template.md](references/journey-template.md). As many
   as the request needs: one for each reason someone comes to the app, most
   important first. A small change is a stage or two in a journey that
   exists. Every thing the person said someone does, sees, enters or is
   refused ends up in a stage.
3. Where they did not say, choose what is usual and keep it simple.
4. Commit, and tell the person the journeys, what you chose for them, and
   that `/codemyspec:clarify` or `/codemyspec:plan` comes next.
