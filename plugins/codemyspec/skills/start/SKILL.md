---
name: start
description: Start building an app, website or other software with CodeMySpec, from this chat. Use when the person has just connected CodeMySpec's server, asks what it can do, or wants something built for themselves or their business and has no project yet - call the start_software_development tool, then take them from no account to a project and an interview, in the chat.
---

This skill is for when a loop is connected, which `health` says. With no
loop connected, use the `specify` skill instead: it builds here, in this
session.

The person wants to start. Everything happens in this chat: they do not need
the web app, a repository, GitHub or a developer.

1. Call `start_software_development`. It says what this connection is and the steps for a
   person with no account or project yet. Follow it.
2. If they have not said what they want to build, ask them in one short
   question, in plain words: what it is for and who uses it. A sentence or two
   is enough.
3. Do what `start_software_development` says with their answer: make the account and the
   project, then hand what they want to the team with `send_request` in their
   own words, and give them the link it answers.

Do not write the app, a spec or a plan yourself, and do not send them to
install anything before their project exists. Call `health` when you need to
know where they are.
