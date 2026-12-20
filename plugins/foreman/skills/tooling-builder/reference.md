# Tooling reference

How a worker's folder becomes the command it runs under. The flags are Claude Code's, checked by running them (Claude Code 2.x, December 2026). Run `claude --help` to see whether yours still has them. Another agent tool needs its own `command()`; the folder stays the same.

## guard.json

| Field | What it is | Default | Becomes |
| --- | --- | --- | --- |
| `model` | Which model does the work | `sonnet` | `--model` |
| `budget` | Dollars one try may spend | `2` | `--max-budget-usd` |
| `tools` | The tools it may use without asking | none | `--allowedTools` |
| `deny` | Tools taken away outright | none | `--disallowedTools` |
| `keep_out` | File patterns it may not change | none | checked by `equip.snapshot()` and `equip.broke()` around the run |
| `permission` | Permission mode | `acceptEdits` | `--permission-mode` |
| `settings` | Which settings files load | none | `--setting-sources` |

Example, a builder that may not touch tests or the deploy config:

```json
{
  "model": "sonnet",
  "budget": 3,
  "tools": ["Read", "Write", "Edit", "Glob", "Grep", "Skill", "Bash"],
  "keep_out": ["tests/acceptance/*", "config/deploy.yml", ".github/*"]
}
```

`keep_out` patterns are matched against paths from the top of the work folder, with shell wildcards. `*` also matches `/`, so `tests/*` covers every file under `tests`.

## What each piece does to the agent

| Piece | Flag | What was seen when run |
| --- | --- | --- |
| `.claude-plugin/plugin.json` and `skills/` | `--plugin-dir <folder>` | The skill shows up as `<plugin name>:<skill name>` and the agent followed it when the prompt named it |
| `mcp.json` | `--mcp-config <file> --strict-mcp-config` | With no `mcp.json`, the agent reported no MCP servers, though the machine had several set up |
| `settings` left empty | `--setting-sources ""` | The person's own plugins and skills did not load. Skills built into Claude Code itself still show |
| `deny: ["Bash"]` | `--disallowedTools Bash` | The agent reported it had no shell |
| `keep_out` | none, checked after | The agent was asked to edit a file under `tests/`. It did. `broke()` named the file |

That last row is the point. `acceptEdits` lets the agent write any file in the work folder, and a rule in a skill did not stop it. The check afterwards did.

## plugin.json

```json
{"name": "builder", "version": "0.1.0", "description": "What the builder carries"}
```

The `name` is the prefix on every skill in the folder.

## SKILL.md

```markdown
---
name: house-style
description: House rules for writing code in this app. Use before writing any file.
---

The rules, with real commands and real paths.
```

The description is the only part the agent sees before it decides to read the rest. Write it in the words the step's prompt uses.

## mcp.json

```json
{"mcpServers": {"tracker": {"command": "npx", "args": ["-y", "some-tracker-mcp"], "env": {"TRACKER_TOKEN": "${TRACKER_TOKEN}"}}}}
```

Keep tokens out of the file. Name an environment variable and set it where the line runs. Add the server's tools to `tools` in `guard.json` as `mcp__<server>__<tool>`, or the agent will stop to ask and nobody is there.

## When the app brings its own skills

Some tools install skills into the app's own `.claude/` folder (Spec Kit does). Set `"settings": "project"` so those load too. The worker then also gets whatever else the app's `.claude/` holds, so look at it first.

## equip.py

| Call | What it does |
| --- | --- |
| `equip.command(folder)` | The argv to run the agent. Feed the prompt on stdin, set `cwd` to the work folder |
| `equip.snapshot(folder, work)` | Before the run: a fingerprint of every file under `work` that matches `keep_out` |
| `equip.broke(folder, work, before)` | After the run: the kept-out files that were added, changed or removed |
| `python3 equip.py check <folder>` | Says what is missing or wrong, exits 1 if anything is |
| `python3 equip.py show <folder>` | Prints the command |

The check compares file contents before and after one run, so it does not need git and it does not blame this worker for what the last one left behind.

## Not covered

- A guard that stops a bad action before it happens. Claude Code hooks can do that. This skill checks afterwards, which is simpler and enough when work is on a branch.
- Workers that are not Claude Code. The folder shape holds. `command()` does not.
- Network limits. A worker with a shell can reach anything the machine can.
