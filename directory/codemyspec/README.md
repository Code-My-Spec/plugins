# CodeMySpec

CodeMySpec is a software build team for one person: a product manager,
engineers, reviewers and QA that build your app one story at a time. This plugin
is how you talk to that team from Claude.

## What this plugin contains

- Four skills, which are plain instructions for Claude: `interview`,
  `project-status`, `run-codemyspec` and `setup`.
- One connector: the CodeMySpec server at `https://codemyspec.com/mcp/harness`.

It has no scripts, no hooks and no programs. It installs nothing and runs nothing
on your computer, and it reads no files from it.

## What the tools do

Every tool is a call to the CodeMySpec server, for your own project.

Read only:

- `start_here`: explains what this connection is and who does the work.
- `health`: says whether a loop is connected for your project.
- `list_queue`: lists your project's work that is running, waiting, done or stopped.
- `list_questions` and `wait_for_questions`: read the questions your team has for you.
- `tool_docs`: describes the project tools that `run_script` can call.

These send or change something in your project:

- `send_request`: sends what you asked for, in your own words, to your project's
  product manager. It starts work.
- `answer_questions`: sends your answers to the team's questions.
- `ask_manager`: sends a question to your project's manager about work that is
  stopped or stuck, and returns the reply.
- `run_script`: runs a short script on the CodeMySpec server that calls your
  project's own CodeMySpec tools, such as listing your projects, choosing one, or
  reading and filing issues. Some of those tools create or change records in
  your project. The script runs on the server, limited to those tools: it cannot
  run anything on your computer.

## What is sent

Only what a tool call carries: your request, your answers, and the names of the
project and work they are about. The plugin does not send the rest of your
conversation, and it does not send files.

## Signing in

The first time Claude uses the connector, your browser opens so you can sign in to
CodeMySpec. There is no key to paste.

## Things to ask

- "Use CodeMySpec to start my project. Ask me what I want to build."
- "What is my CodeMySpec project doing right now?"
- "I want customers to be able to book an appointment. Hand that to my team."

## Building

Planning works with this plugin alone. Building also needs the CodeMySpec loop,
which you install and run yourself. The setup guide is at
https://codemyspec.com/documentation.

## Help and privacy

- Documentation: https://codemyspec.com/documentation
- Contact: https://codemyspec.com/pages/about
- Privacy policy: https://codemyspec.com/privacy
