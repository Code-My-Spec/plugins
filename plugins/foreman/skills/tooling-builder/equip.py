#!/usr/bin/env python3
"""Hands a worker its tooling. Import it from your step runner, or run it to look.

  python3 equip.py check tooling/builder     says what is missing or wrong
  python3 equip.py show  tooling/builder     prints the command the worker runs under

A worker's tooling is one folder:

  tooling/<worker>/
    guard.json                    model, budget, tools, keep_out (see reference.md)
    .claude-plugin/plugin.json    makes the folder a plugin, so skills/ is loaded
    skills/<name>/SKILL.md        what the worker knows how to do
    mcp.json                      the only MCP servers the worker may reach (optional)
    scripts/                      commands the worker may run (optional)
"""
import fnmatch
import hashlib
import json
import pathlib
import sys


def guard(tooling):
    return json.loads((pathlib.Path(tooling) / "guard.json").read_text())


def command(tooling):
    """The argv that runs a Claude Code agent carrying this tooling and nothing else."""
    tooling = pathlib.Path(tooling).resolve()
    g = guard(tooling)
    argv = ["claude", "-p", "--output-format", "json",
            "--model", g.get("model", "sonnet"),
            "--max-budget-usd", str(g.get("budget", 2)),
            "--permission-mode", g.get("permission", "acceptEdits"),
            "--setting-sources", g.get("settings", ""),
            "--strict-mcp-config"]
    if (tooling / "mcp.json").exists():
        argv += ["--mcp-config", str(tooling / "mcp.json")]
    if (tooling / ".claude-plugin" / "plugin.json").exists():
        argv += ["--plugin-dir", str(tooling)]
    if g.get("tools"):
        argv += ["--allowedTools", ",".join(g["tools"])]
    if g.get("deny"):
        argv += ["--disallowedTools", ",".join(g["deny"])]
    return argv


def snapshot(tooling, work):
    """Before the run: a fingerprint of every file the guard says to keep out of."""
    keep_out = guard(tooling).get("keep_out", [])
    work = pathlib.Path(work)
    seen = {}
    for path in work.rglob("*"):
        name = path.relative_to(work).as_posix()
        if "__pycache__" in path.parts:  # Python writes these whenever a worker runs the tests
            continue
        if path.is_file() and not name.startswith(".git/") and any(fnmatch.fnmatch(name, p) for p in keep_out):
            seen[name] = hashlib.sha1(path.read_bytes()).hexdigest()
    return seen


def broke(tooling, work, before):
    """After the run: kept-out files the worker added, changed or removed since `before`."""
    after = snapshot(tooling, work)
    return sorted(name for name in before.keys() | after.keys() if before.get(name) != after.get(name))


def check(tooling):
    tooling = pathlib.Path(tooling)
    wrong = []
    try:
        g = guard(tooling)
        for field, kind in (("tools", list), ("deny", list), ("keep_out", list)):
            if field in g and not isinstance(g[field], kind):
                wrong.append(f"guard.json: {field} must be a list")
        if not g.get("tools"):
            wrong.append("guard.json: no tools listed, so the worker can do nothing unattended")
    except FileNotFoundError:
        wrong.append("guard.json is missing")
    except json.JSONDecodeError as error:
        wrong.append(f"guard.json is not JSON: {error}")
    skills = sorted(tooling.glob("skills/*/SKILL.md"))
    if skills and not (tooling / ".claude-plugin" / "plugin.json").exists():
        wrong.append(".claude-plugin/plugin.json is missing, so the skills will not load")
    for skill in skills:
        if not skill.read_text().startswith("---"):
            wrong.append(f"{skill.relative_to(tooling)}: no frontmatter, so the agent cannot find it")
    if (tooling / "mcp.json").exists():
        try:
            if "mcpServers" not in json.loads((tooling / "mcp.json").read_text()):
                wrong.append("mcp.json: no mcpServers key")
        except json.JSONDecodeError as error:
            wrong.append(f"mcp.json is not JSON: {error}")
    return wrong


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("check", "show"):
        sys.exit(__doc__)
    if sys.argv[1] == "show":
        print(" ".join(command(sys.argv[2])))
    else:
        wrong = check(sys.argv[2])
        print("\n".join(wrong) if wrong else f"ok: {sys.argv[2]}")
        sys.exit(1 if wrong else 0)
