# CodeMySpec

Build software from a spec you can run. CodeMySpec writes what you want as
journeys: each one is something a person comes to your app to do, in stages
that say what they do and see. Every stage becomes a browser test, and the app
is done when the tests pass.

## What the server's tools can do

This plugin has one server, the CodeMySpec server at
`https://codemyspec.com/mcp/harness`. Its tools can send and change access,
each within your own CodeMySpec account and projects. They cannot publish,
delete or pay. In full:

- **Send:** yes. `send_request`, `answer_questions`, `hand_in` and `ask_manager` send your
  requests, answers, finished interviews and questions to your CodeMySpec team. No tool sends email.
- **Publish:** no. No tool writes to a repository, deploys an app or posts
  anything public.
- **Delete:** no. No tool deletes or replaces anything.
- **Pay:** no. No tool pays, charges a card or changes a subscription.
- **Change access:** yes, in one place. `create_account` creates a CodeMySpec
  account that you own. No tool invites or removes people, changes roles, or
  reads a password or key.

Every tool is listed below, under "What the tools do".

## Start here

In Claude Code, open your project's folder, new or existing, and run:

```
/codemyspec:specify A booking page where my customers pick a time and get a confirmation email
```

Then run `/codemyspec:clarify`, `/codemyspec:plan`, `/codemyspec:tasks` and
`/codemyspec:implement` in that order. Each one says when it is done and what
comes next. The spec, the plan and the tests are written to `.code_my_spec/` in
your repository, so you can read, change and commit them.

For an app that already exists, run `/codemyspec:reverse-engineer` first. It
writes down what the app does now as journeys whose tests pass against it, and
changes none of the app's files.

When you want the work done for you, a CodeMySpec build team (a product
manager, engineers, reviewers and QA) can take it instead. The same skills hand
your words to the team once its loop is connected.

## What this plugin contains

- Six skills, which are plain instructions for Claude:
  - `specify`, `clarify`, `plan`, `tasks` and `implement`: build from a spec
    you can run, in this session.
  - `reverse-engineer`: write an app that already exists down as journeys
    whose tests pass against it.
- One connector: the CodeMySpec server at `https://codemyspec.com/mcp/harness`.

It has no scripts, no hooks and no programs, and it installs nothing on your
computer. When you run the build skills, Claude writes the spec, the tests and
the code into your repository, as it would for any request.

## What the tools do

Every tool is a call to the CodeMySpec server, for your own project.

Read only:

- `start_software_development`: explains what this connection is and who does the work.
- `health`: says whether a team is connected for your project.
- `list_projects`: lists your CodeMySpec projects.
- `list_queue`: lists your project's work that is running, waiting, done or stopped.
- `list_questions` and `wait_for_questions`: read the questions your team has for you.
- `wait_for_work`: reads the work your team has waiting for Claude to do with you, such as the interview.

These send or change something in your account:

- `hand_in`: tells your team that Claude finished its step on a work, or is stuck.
- `send_request`: sends what you asked for, in your own words, to your project's
  product manager. It starts work.
- `answer_questions`: sends your answers to the team's questions.
- `ask_manager`: sends a question to your project's manager about work that is
  stopped or stuck, and returns the reply.
- `create_account` and `create_project`: create a CodeMySpec account or project
  that you own.
- `set_active_project`: chooses which project this chat works in.

Each tool acts only on your own CodeMySpec account and projects, with the rights
your sign-in has.

What the tools cannot do:

- Run code or a script.
- Read or write files, in your repository or anywhere else.
- Deploy an app.
- Send email or any other message to people outside your CodeMySpec team.
- Delete an account, a project, a repository or an issue.
- Pay, charge a card or change a subscription.
- Invite or remove people, or change roles.
- Read passwords, keys or other credentials.

## What is sent

Only what a tool call carries: your request, your answers, and the names of the
project and work they are about. The plugin does not send the rest of your
conversation, and it does not send files.

## Signing in

The first time Claude uses the connector, your browser opens so you can sign in to
CodeMySpec. You paste no key.

## Things to ask

- "/codemyspec:specify a page where customers book an appointment"
- "/codemyspec:reverse-engineer this app, so I can see what it does"
- "/codemyspec:implement and tell me how many stages pass"
- "I want customers to be able to book an appointment. Hand that to my team."

## Building

The build skills work with this plugin alone, in Claude Code. A build team works
through the CodeMySpec loop, which you install and run yourself; this plugin
connects your chat to it. The setup guide is at
https://codemyspec.com/documentation/getting-started.

## Help and privacy

- Documentation: https://codemyspec.com/documentation
- Contact: https://codemyspec.com/pages/about
- Privacy policy: https://codemyspec.com/privacy
