# CodeMySpec — Claude Code Plugin Marketplace

CodeMySpec is a spec-driven software factory. It is like owning your own software company.

This marketplace ships one plugin, `codemyspec`. It connects your chat to
a team that builds your app: a product manager interviews you, and
engineers, reviewers and QA build, check and land one story at a time. The
team runs in a loop on your machine. The loop is open source:
[Code-My-Spec/codemyspec-harness](https://github.com/Code-My-Spec/codemyspec-harness), Apache-2.0.
It runs on the [Code-My-Spec/factory](https://github.com/Code-My-Spec/factory)
engine, with [Code-My-Spec/linehand](https://github.com/Code-My-Spec/linehand)
as its agent runner. The hosting plugin is not part of the open source.

## Installation

Add the MCP server, sign in, then ask your agent for what you want built.
The tools are what the server lists (`start_software_development`, `health`, `send_request`,
`ask_manager` and the project tools, each called by name).

### 1. Install the loop

```
brew install code-my-spec/tap/codemyspec
workflow init --server https://codemyspec.com --project YOUR-PROJECT-ID
workflow sign-in
brew services start codemyspec
```

Run them in your project's folder. `workflow init` needs your project's id
so the loop can reach your chat: once the plugin is installed, ask your
agent to set up CodeMySpec and it gives you the line with the id filled
in. Init writes its config once and will not overwrite it, so run it with
the server and project the first time.

### 2. Install the plugin

For Claude (the Claude app and Claude Code), install CodeMySpec from
Anthropic's plugin directory:
https://claude.ai/customize/plugins/id/27709160-274d-4235-8937-7e7ca17d1a07%40anthropic-plugin-directory?via=directory
The `codemyspec` plugin in this marketplace is retired and kept only for
existing installs. Codex and Antigravity install from here, below.

### Google Antigravity

One-liner (installs into `~/.gemini/config/plugins/`, plus the Antigravity
CLI's plugin directory if present):

```
curl -fsSL https://raw.githubusercontent.com/Code-My-Spec/plugins/main/install-antigravity.sh | bash
```

Or manually: the plugin lives under `antigravity/codemyspec/` — with this
repo checked out, `agy plugin install ./antigravity/codemyspec`, or copy
that directory into your workspace's `.agents/plugins/` (workspace-scoped)
or `~/.gemini/config/plugins/` (global). The loop install from step 1 is
required either way.

### OpenAI Codex

The Codex port lives under `codex/codemyspec/`, and this repo doubles as
a Codex plugin marketplace:

```
codex plugin marketplace add Code-My-Spec/plugins
```

Then install `codemyspec` from the `/plugins` picker. The loop install
from step 1 is required.

## Layout

- `.claude-plugin/marketplace.json` — Claude Code marketplace manifest
- `.agents/plugins/marketplace.json` — Codex marketplace catalog
- `plugins/codemyspec/` — the CodeMySpec Claude Code plugin (manifest, MCP
  config)
- `antigravity/codemyspec/` — the Google Antigravity port (rules, MCP
  config)
- `codex/codemyspec/` — the OpenAI Codex port (MCP config)

## Getting Started

Open Claude Code in your project's folder, sign in to the `codemyspec`
MCP server (https://codemyspec.com/mcp) with `/mcp`, then ask your
agent for what you want built.

The team writes what you agree on into your repository, under
`.code_my_spec/`: the personas, the journeys and the stories. The docs are
at [codemyspec.com/documentation](https://codemyspec.com/documentation).

## Requirements

- macOS (Apple Silicon)
- Claude Code CLI, installed and signed in
- A Phoenix or Ash project: Elixir 1.18+, Phoenix 1.8+, PostgreSQL
- A CodeMySpec account (sign in through the MCP server)

## License

MIT. See [LICENSE](LICENSE).
