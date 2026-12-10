---
name: run-codemyspec
description: Explain how CodeMySpec runs and what each part does. Use when the person asks how to start or run CodeMySpec, or asks about deploying, hosting or operating what they built.
---

## Say how it runs

- **This plugin** connects the chat to the person's CodeMySpec project. With it
  alone they can plan: who the product is for, how it looks, what to build.
- **The loop** is a program on the person's own machine that runs the agents
  that write and test the code, on their own model subscription. When the
  machine is off or asleep, nothing is built and the project manager cannot be
  reached. The person installs it themselves from the guide at
  https://codemyspec.com/documentation (the `setup` skill says when it is needed).
- **Hosting** is optional and separate: deploys, environments and work that
  continues while their machine is off. It is described at
  https://codemyspec.com/pricing.

## Keep to what is true of their project

Call `health` to see whether a loop is connected before saying anything is
running. Answer what the person asked. Do not bring up hosting unless they ask
about deploying, hosting or operating what they built, and never claim a
feature you have not seen in the project.
