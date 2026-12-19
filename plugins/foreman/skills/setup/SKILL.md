---
name: setup
description: Use when there are no Foreman tools, or when the person asks how to set Foreman up.
---

# Set up Foreman

- Foreman runs on this machine: a Mac with Apple silicon, for now. On any other machine, say that Foreman does not run there yet, and do not try to install it.
- Install it with `brew install code-my-spec/tap/foreman`.
- Start it: type `foreman` in a folder that holds a factory. It prints the board address and the address Claude Code uses.
- The plugin looks at port 4747.
- After Foreman starts, the Foreman tools appear. If they do not, reconnect the plugin's server with `/mcp`.
- You may run the brew command and start `foreman` for the person, after asking them. Never do either without asking.
- If the current folder holds no factory, ask which folder holds it, and start `foreman` there.
