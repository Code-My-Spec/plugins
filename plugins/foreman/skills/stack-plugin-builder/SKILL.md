---
name: stack-plugin-builder
description: Add a new language or framework (a "stack") to the CodeMySpec software factory harness as a plugin, modelled on the ash and dioxus plugins. Use when the person says "add a stack", "support Django" (or Rails, Go, Laravel, any framework), "write a stack plugin", "new framework plugin", "make the line build <language> apps", or asks what recipes a project's justfile needs for the line.
---

# Stack plugin builder

You are adding a stack to the CodeMySpec harness (github.com/Code-My-Spec/codemyspec-harness). Work in a clone of it. Every path below is from that clone's top folder. You are writing a plugin folder under `plugins/`, a scaffold that starts an app in that stack, and a `justfile` in that scaffold whose recipes the line calls. You work with a person who knows the stack, or who wants it learned.

Read `reference.md` in this folder before you write anything. It is the recipe contract as the step executor calls it, with the file and function for each fact. Do not guess a recipe's arguments or what its exit code means.

The models are `plugins/ash` (with `plugins/elixir`) and `plugins/dioxus` (with `plugins/rust`). Read both justfiles and both `skills/coder/scaffold.md` before you start. They solve the same problems two different ways, and the table at the end of `reference.md` lines them up.

## The order of work

Do these in order. Write no plugin file before step 3.

### 1. Interview

Ask a few questions at a time. Write the answers in `plugins/<name>/NOTES.md` as you go; delete it at the end or keep it, as the person likes.

1. What is the stack? A language, a framework, or both? If the language has no plugin yet, you are writing two: one for the language, one for the framework.
2. How does a new app start? A generator command, or files you copy? Can it run with nobody at the keyboard?
3. How is it run locally, and what does it need running beside it (a database, a cache)?
4. How are tests run? Which runner, and can it write JUnit XML, CTRF or SARIF?
5. How does a browser test walk the app? Which tool, and can it save a screenshot per step?
6. What must pass before work lands? Format, lint, type check, build, tests.
7. What does one work's copy need before anything runs in it? Dependencies, a database of its own, built assets.
8. What must be removed when a copy goes? A database, a container, a port.
9. Can two copies run side by side on one machine without sharing a database or port?

If they do not know, propose an answer from the stack's own docs and say why.

### 2. Research the stack's tools

For every command a recipe will run, check its `--help` and its docs. Do not trust memory.

- The exact command, and that it runs unattended.
- Its exit code on failure. A recipe is judged by exit code alone.
- Whether the test runner can name each test so its name holds the text `<key>: stage <N>` or `<key>: criterion <N>`. The line finds a part's test by that text (`factory/src/parts.rs`, `factory/src/report.rs`).
- How its report becomes CTRF JSON or SARIF in the folder `run` is given. Core's `plugins/core/bin/evidence` turns any JUnit XML into SARIF and CTRF.
- What a broken test (not a missing feature) prints, for the `--unsound` list.

Write what you found and where in `NOTES.md`. Mark what you could not check as unverified.

### 3. Write the plugin

1. `plugins/<name>/.claude-plugin/plugin.json`: `name`, `description`, `version` (start at `0.1.0`).
2. `skills/coder/SKILL.md`: where code lives, how to run one test and the checks, the stack's rules. Frontmatter `name: <plugin>-coder` and a description that says when to read it.
3. `skills/qa/SKILL.md`: where a test lives, how it is named and tagged so the line finds it, how a journey's stages are walked.
4. `skills/architect/SKILL.md`, only if the language plugin is new: how the structure file names modules in this language, and the command that checks it.
5. `skills/coder/scaffold.md` and `skills/coder/scaffold/`: how a new app starts, and the files it gets. Ash writes steps for an agent to follow. Dioxus ships every file and a `new` script that copies them. Prefer the Dioxus way when the stack's generator is slow, needs answers, or changes between versions.
6. The scaffold's `justfile`, with these recipes:
   - `copy-setup` (no argument): dependencies, and this copy's own database. Required.
   - `run <dir>`: every test. Leave CTRF or SARIF in `<dir>`, one entry per test. Required.
   - `certify <dir>`: everything that must pass before work lands. Required.
   - `demo <dir>`: walk each journey in a browser and leave a picture per stage in `<dir>`. Needed by any line that runs journeys (see `reference.md`).
   - `copy-teardown`: remove what `copy-setup` made for this copy only. Optional, but a missing one leaves databases behind.
   - `copy-build`, `latch`: optional. See `reference.md`.
   - `ci`: what the app's own CI runs in a clean checkout.
7. `guards` at the plugin root: files whose change would weaken every test (the test runner's config, the shared test helpers).

Keep each skill short. The core plugin's skills already give every role its rules; a stack skill says only what this stack adds.

### 4. Prove it

On a scratch repository outside this one, with the person's yes:

1. Start an app from the scaffold.
2. Run `just copy-setup`, then `just run "$(mktemp -d)"`, `just certify "$(mktemp -d)"` and `just demo "$(mktemp -d)"`. Each must exit 0 on the fresh app.
3. Look in each folder. `run`'s must hold a `.json` or `.sarif` report. `demo`'s must hold a picture or a video.
4. Break one test on purpose. `run` must exit non-zero, and its report must name that test as failed.
5. Make a second copy with `git worktree add`, run `just copy-setup` there, and run both copies' tests at once. They must not share a database or a port.
6. Run `just copy-teardown` in the second copy and check its database is gone.
7. Run `sh <this skill's folder>/check.sh plugins/<name>`. It checks the files and that each recipe exists and takes its folder. It does not run them.

Write down each command and what it printed. A step you could not run is unverified: say so.

### 5. Hand over

Tell the person:

- The files written, and the commands from step 4 with their results.
- What is still outside the plugin. A new stack reaches an app only through a scaffold kit (`factory/scaffold-kit/`), `factory/package/build` and the stack test in `settings()` in `factory/package/workflow`. Those change the line itself: propose the change, do not make it unasked.
- Anything unverified, and anything where the stack could not do what the line expects.

## Rules

- Change no existing plugin. A new stack is new folders.
- A recipe is judged only by its exit code and what it leaves in its folder. Never print "passed" from a recipe that did not check.
- Copies run side by side. Anything a copy makes (a database, a port, a build folder) is named for that copy.
- Do not claim the stack is supported until step 4 has passed on a real app.
