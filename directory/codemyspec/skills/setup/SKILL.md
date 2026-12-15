---
name: setup
description: Explain what CodeMySpec needs before it can build, and where its setup guide is. Use when the user wants to start using CodeMySpec, or when CodeMySpec tools say no loop is connected.
---

This plugin connects the chat to the person's CodeMySpec project. It installs
nothing on their machine. In a project folder, it works on the project that
folder's `.code_my_spec/config.yml` names.

Building needs one more thing: the CodeMySpec loop, a program the person installs
and runs themselves. The team works through the loop, so it needs to be running
before the team can take their work.

1. Call `health`. It says whether a loop is connected for this project.
2. If none is, tell the person plainly that nothing is built until they set the
   loop up, and point them to the setup guide at
   https://codemyspec.com/documentation/getting-started. They follow it themselves; do not run
   install commands for them.
3. Once `health` says a loop is connected, carry on with what they asked for.
