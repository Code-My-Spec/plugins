---
name: factory-builder
description: Design and build a working factory on the open-source Factory engine (github.com/Code-My-Spec/factory) for any repeatable knowledge work, such as building software, writing posts or answering tickets. Use when the person says "build a factory", "software factory", "put this process on a line", "automate this workflow with agents", or asks to add a station, a check or a person's approval to an existing factory.json.
---

# Factory builder

You are building a factory: one `factory.json`, one step runner, and a README that says how to run it. The engine moves each piece of work (a traveler) down a line of stations. At each station a workflow of steps runs. Every step is done by an agent, a script or a person, and nothing moves on until its step says `done`.

You need the engine: clone github.com/Code-My-Spec/factory and build it with `cargo build --release --workspace`. The harness is then at `target/release/harness` in that clone.

Read `reference.md` in this folder before you write any config. It is the exact shape of `factory.json`, the step contract and the HTTP calls, taken from the engine's source. Do not guess a field.

## The order of work

Do these in order. Do not write config before step 3.

### 1. Interview

Ask the person, a few questions at a time, and write the answers down in `process.md`:

1. What is the piece of work? One feature, one post, one ticket. That is the traveler's `kind`.
2. Where do orders come from? A person typing, an issue tracker, a form, a webhook.
3. What are the columns on the board they already use? Those are probably the stations.
4. At each station, what happens, in order? Each of those is a step.
5. For each step, who does it: an agent, a script or a person?
6. How do you know each step was done right? Push for a command that exits 0 or not. "The agent says so" is not a check.
7. When a check fails, which step does the work go back to? How many times before a person looks?
8. Where must a person say yes? What do they need in front of them to decide?
9. What does finished mean, and where does the result go?

If they do not know an answer, propose one and say why. Keep going.

### 2. Research what you are unsure of

For every outside tool a step will call (a spec tool, an issue tracker, a deploy tool, a test runner), find out from its own docs and its `--help`, not from memory:

- The exact command, and whether it runs without a person at the keyboard.
- What it reads and writes, so a script can tell the step finished.
- Its machine-readable output, if it has one.

Write what you found, with where you found it, in `research/<tool>.md`. Mark anything you could not check as unverified. If a tool cannot run unattended, say so and make that step a person's.

### 3. Design the line on paper

Write a table in `process.md` before any JSON: station, step, who, how it is checked, where a failure goes. Show it to the person. Then check it against these rules:

- **A script checks, an agent does.** Never let the agent that did the work be the only judge of it. Tests, linters, a build, a deploy health check: all scripts.
- **Whoever writes the tests is not whoever builds.** Use a second agent conversation for tests or review, and stop the builder changing them.
- **Every loop has an end.** Give a step that can be sent back a `limit`, or count rounds in the step runner. Past the end, the work goes to hold for a person.
- **A person decides at least once**, with something to look at: the spec before the build, the demo after it.
- **Steps are small.** One command or one prompt each. If a step's prompt has "and then", split it.
- **One station per worker's job, not per step.** Steps that run back to back with nobody waiting belong in one workflow at one station.
- **Put a stock where work waits.** For a person, for capacity, or for another system: end the line there, name a stock, and let the next line take from it. Something that must come first is put first in the stock.
- **How many lines is how much gets done at once.** Set each line's `count` with the person. Ask what one of these costs them to have running.
- **Checks run before anything is shared.** Run CI on the work's own branch and merge after it passes, or a failure leaves broken work on the main branch.
- **A person's note must reach the next agent.** Whatever was last said about the work (a rejection, a failed check, the note that cleared a hold) goes into the prompt of every step that runs after it.
- **Old tests can be wrong.** A new feature can break an earlier one's tests honestly. The builder may not touch tests, so say who may: the tester, on a person's word.
- **Anything nobody planned for goes to hold.** Do not invent routes for errors. Let them stop.

### 4. Write `factory.json`

Start from the smallest config that could work. Copy the shape from `reference.md`. Then check it:

```sh
sh <this skill's folder>/check.sh path/to/factory.json
```

It starts the engine on a spare port and prints the engine's own complaint if the config is wrong.

### 5. Write the step runner

One file, named in `hooks.perform`. Start from `step.py` in this folder. The rules:

- It reads the step and the traveler as JSON on standard input, and prints one JSON object: `{"verdict": "done"}`, another verdict the config routes, or `{}` to wait on a person.
- A step may run again after a crash or a rejection. Make each one safe to repeat: check whether its work is already there.
- Keep what a step needs later in a folder per traveler key, not in memory.
- Put each agent's prompt in its own file under `prompts/`. Give the agent the person's own words (the traveler's `note`) and any rejection note.
- A crash is not a verdict. Let the command fail; the engine sends the traveler to hold with the reason.
- Support a dry run: with `FACTORY_DRY=1`, agent steps write a placeholder and say `done`. You will use it in step 6.

### 6. Prove every route before spending money

With `FACTORY_DRY=1`, order one traveler and walk it by hand through every route in the config: the straight path, each failure that sends work back, each rejection by a person, and one trip to hold. Use the HTTP calls in `reference.md`. Write down in `process.md` which routes you walked and what the traveler's station and state were after each.

Then do one real, small order end to end. Read what the agents produced. Fix the prompts, not the output.

### 7. Hand it over

Write a README beside the config with: what the line does as a table, what must be installed, the commands to start it, order work, see where it is, answer, approve, reject and clear a hold. Every command in it must be one you ran. Say what you did not test.

## When changing a factory that exists

Read its `factory.json` and step runner first. Make one change, run `check.sh`, and walk the changed route dry. A traveler already on the line keeps the routing `version` it was issued from, so raise `version` when you change a routing's operations and old work is still moving.

## What to tell the person

Say what the factory will not do. It does not decide the work is good enough: a person does. It does not make an agent smarter: it makes its mistakes cheap to catch. And an agent step costs money each time it loops, so say what the limits are.
