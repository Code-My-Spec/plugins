# CodeMySpec

**A software engineering company for your AI agents to work at.**

Your own agent interviews you about what you want and hands it to the team. Engineers, reviewers and QA build it,
check it and land it, one story at a time. The team runs in a loop on your machine and
drives the Claude Code you already have. **Free forever.**

- **Your model.** It drives the Claude Code you already run. Bring your own keys. We never proxy, meter, or mark up your requests.
- **Your code.** A standard app in your own git repository. It compiles, tests, and ships without us.
- **Your say.** You answer the team's questions at the start and approve what it built at the end.
- **Open source.** The loop is [Code-My-Spec/codemyspec-harness](https://github.com/Code-My-Spec/codemyspec-harness), Apache-2.0. It runs on the [Code-My-Spec/factory](https://github.com/Code-My-Spec/factory) engine, with [Code-My-Spec/linehand](https://github.com/Code-My-Spec/linehand) as its agent runner. The hosting plugin is not part of the open source.

Full story → **[codemyspec.com/developers](https://codemyspec.com/developers)**

---

## Build it here, with nothing else installed

The plugin builds an app on its own, in the session you are in. Five commands, in order:

| Command | What it does |
|---|---|
| `/codemyspec:specify <what you want>` | Writes the specification as journeys: stages a person can check in a browser |
| `/codemyspec:clarify` | Asks you one round of questions and writes your answers into the journeys |
| `/codemyspec:plan` | The stack, how the code is divided, what it keeps, every page in its exact words |
| `/codemyspec:tasks` | An ordered task list, one group per journey, tests first |
| `/codemyspec:implement` | Builds it; each stage has a browser test written first by a tester that is not the builder |

The specification is executable: every stage becomes a browser test before anything is built.
With a loop connected, the same journeys are handed to your team instead of being built here.

The shape of these five commands follows [GitHub Spec Kit](https://github.com/github/spec-kit) (MIT).

---

## Install

Add the MCP server, sign in, then ask your agent for what you want built.

### 1 · Install the loop

```sh
brew install code-my-spec/tap/codemyspec
workflow init --server https://codemyspec.com --project YOUR-PROJECT-ID
workflow sign-in
brew services start codemyspec
```

Run them in your project's folder. `workflow init` needs your project's id so the loop can
reach your chat: once the plugin is installed, ask your agent to set up CodeMySpec and it
gives you the line with the id filled in. Init writes its config once and will not
overwrite it, so run it with the server and project the first time.

### 2 · Install the plugin

In Claude Code:

```
/plugin marketplace add Code-My-Spec/plugins
/plugin install codemyspec@codemyspec
```

The plugin adds the MCP server `https://codemyspec.com/mcp`.

### 3 · First run

Open Claude Code in your project's folder and sign in once: run `/mcp`, pick the
`codemyspec` server, and authenticate in the browser. Then ask your agent for what you
want built. The tools are what the server lists: `start_software_development`, `health`, `send_request`,
`wait_for_work`, `hand_in`, `ask_manager` and the project tools, each called by name.

---

## Why it's free

We make money when your app is *running*: hosting, email on your own domain, support chat
and content publishing. Not when you build it. So the build tool is free, your code is
yours, and we have every reason to stay out of your way.

## How it works

You say what you want. The team takes each story through the same steps:

1. **Interview**: a product manager asks who the app is for and what they do, then writes the personas, the journeys and the stories
2. **Specify**: QA writes a failing test for the next acceptance criterion
3. **Build**: an engineer makes the failing tests pass
4. **Check**: your project's checks run, and a reviewer reads the change
5. **Land**: the change is merged and waits for CI
6. **Demo**: QA walks the journey in a real browser and keeps the screenshots for you to approve

The loop judges your project by running `just run`, `just certify` and `just demo` and
reading the exit code. Docs: [codemyspec.com/documentation](https://codemyspec.com/documentation).

## Requirements

- macOS (Apple Silicon)
- Claude Code CLI
- A Phoenix or Ash project: Elixir 1.18+, Phoenix 1.8+, PostgreSQL

## Managing & updating the loop

`brew services restart codemyspec` to restart; `brew update && brew upgrade codemyspec` to
update (`brew update` fetches the tap first, or `brew upgrade` will not see the new
release). Logs at `/opt/homebrew/var/log/codemyspec.log`.

## License

MIT
