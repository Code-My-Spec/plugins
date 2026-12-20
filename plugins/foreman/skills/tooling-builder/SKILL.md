---
name: tooling-builder
description: Equip one worker at one station of a factory built on the open-source Factory engine (github.com/Code-My-Spec/factory). Writes that worker's skills, MCP config, scripts and guardrails, and wires the step runner to hand them over. Use when the person says "equip this station", "give the agent tools", "the builder keeps doing X wrong", "add a skill for this step", "lock down what this agent can touch", or after factory-builder has a line that runs but whose workers are not good at the job yet.
---

# Tooling builder

The engine moves the work. The tooling at each station is what makes the worker good at it.

Tooling is what an agent carries to its station: what it knows (skills), what it can reach (MCP servers), what it can run (scripts), and what it may not do (guardrails). You are building that for one worker at a time, as one folder, and wiring the step runner to hand it over.

This skill starts where `factory-builder` stops. You need a `factory.json` that already runs. Read `reference.md` in this folder before you write a file.

## The order of work

### 1. Pick one worker and watch it work

Do not equip a worker you have not watched. Run one real order through the line, or read the evidence from past runs (`GET /travelers/<key>`). Write down in `tooling/<worker>/notes.md`:

- What it got wrong, in its own output. A check that failed, a demo a person sent back.
- What it wasted time on. Looking for a command, reading the whole repo, asking a question nobody is there to answer.
- What it touched that it should not have.

Each line you write is a reason for one piece of tooling. If there is no line, there is no tooling to write.

### 2. Interview the person who does this job

Ask the person, a few questions at a time:

1. When you do this step yourself, what do you look at first?
2. What do you know about this codebase or this work that a new hire would not?
3. What commands do you run, in what order?
4. What outside system do you read or write? Does it have an MCP server or a command line?
5. What must this worker never change? Files, branches, settings, live systems.
6. How much may one try cost, in dollars and in minutes?

### 3. Decide what kind of tooling each need is

| The worker needs | Give it | Because |
| --- | --- | --- |
| To know how the work is done here | A skill | Read only when it applies, so it costs nothing on other steps |
| The same thing on every single step | A line in the step's prompt | Short, and always in front of it |
| An exact result every time | A script | A command gives the same answer twice. A prompt does not |
| To read or write an outside system | An MCP server, or a command if one exists | Prefer the command. It is easier to test |
| To stay out of something | A guardrail a script checks | A rule in a prompt is a request. Only a check is a rule |

The last row is the one people skip. "Never change the tests" in a prompt will be broken on a bad day. Take the tool away, or check afterwards and fail the step.

### 4. Write the folder

```
tooling/<worker>/
  guard.json                   model, budget, tools, deny, keep_out
  .claude-plugin/plugin.json   makes the folder a plugin, so skills/ loads
  skills/<name>/SKILL.md       one skill per thing the worker knows how to do
  mcp.json                     the only MCP servers it may reach (leave out for none)
  scripts/                     commands it may run
  notes.md                     why each piece exists
```

Rules for what goes in:

- **Skills are small.** One job each. The description says when to use it, in the words the step's prompt will use. Put the how in the body, with real commands from this repo.
- **Scripts do the exact parts.** If the worker must produce a file in a fixed shape, write the script that produces or checks the shape. Tell the skill to call it.
- **Start with the fewest tools.** List only the tools the job needs in `guard.json`. A tester that only writes test files does not need a shell.
- **One worker, one MCP config.** Do not let a worker inherit the servers on your own machine. It will work for you and fail for everyone else.
- **Name what to keep out of.** `keep_out` is a list of file patterns. The step runner fails the step when the worker changes one.
- **Set a budget.** Dollars per try. A worker with no budget has no end.

Then run:

```sh
python3 <this skill's folder>/equip.py check tooling/<worker>
```

### 5. Hand it over in the step runner

`equip.py` in this folder is the hand-over. Copy it next to your step runner. For an agent step:

```python
import equip

tooling = f"tooling/{worker}"
before = equip.snapshot(tooling, work)              # the files it may not change, as they are now
subprocess.run(equip.command(tooling), input=prompt, text=True, cwd=work, check=True)
kept_out = equip.broke(tooling, work, before)       # the ones it changed anyway
if kept_out:
    return {"verdict": "failed", "note": "changed files it may not: " + ", ".join(kept_out)}
```

Route `failed` back to the same step in `factory.json`, with a `limit`, so the worker gets the note and tries again. Which worker does a step is yours to map: the step's `actor`, the station's `worker`, or the step name.

### 6. Prove it

Tooling you have not seen used is a guess. For each piece:

- **Skill:** run the step once and read the output. Did the agent use it? If not, the description does not match the prompt. Fix the description, not the prompt.
- **Script:** run it by hand on a good input and a bad one.
- **MCP server:** ask the equipped agent to list the servers it can reach. It should name yours and no others.
- **Guardrail:** ask the equipped agent to break it, on a scratch copy. The step must fail and say which file.
- **Budget:** check the cost in the agent's output against the number you set.

Then run the same order that went wrong in step 1. Write in `notes.md` what changed. If nothing changed, take the piece out.

### 7. Hand over

Add to the factory's README: one line per worker saying what it carries and what it is kept out of. Commit `tooling/` with the factory. It is part of the line.

## Rules of thumb

- Equip the worker whose mistakes cost the most first. That is usually the one right before a person's approval.
- When a person sends work back twice for the same reason, that reason is a skill or a check you have not written.
- Do not give two workers the same folder. The tester and the builder carrying the same tools will make the same mistake.
- Less is better. Every skill is something the agent has to decide whether to read.
