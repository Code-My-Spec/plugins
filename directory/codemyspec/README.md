# CodeMySpec

Build software from a spec you can run. CodeMySpec writes what you want as
journeys: each one is something a person comes to your app to do, in stages
that say what they do and see. Every stage becomes a browser test, and the app
is done when the tests pass.

## What the server's tools can do

This plugin has one server, the CodeMySpec server at
`https://codemyspec.com/mcp/harness`. Its tools can send, publish, delete and
change access, each within your own CodeMySpec account and projects. They
cannot pay. In full:

- **Send:** yes. `send_request`, `answer_questions` and `ask_manager` send your
  requests, answers and questions to your CodeMySpec team, and `create_issue`
  files an issue with it. No tool sends email: `create_mail_draft` writes a
  draft that a person sends from the app.
- **Publish:** yes. `commit_files` writes files to your project's GitHub
  repository, `deploy` deploys your app to its dev, UAT or production
  environment, which can change your live site, and `run_ci` runs your
  project's tests again.
- **Delete:** yes, in two places. `commit_files` replaces a file's content in
  your repository, and `update_project` removes a repository source you leave
  out of its list. No tool deletes an account, a project, a repository or an
  issue.
- **Pay:** no. No tool pays, charges a card or changes a subscription.
- **Change access:** yes, in two places. `provision_environment` sets up one of
  your environments again and writes that environment's keys and DNS record
  again, and `create_account` creates a CodeMySpec account that you own. No
  tool invites or removes people, changes roles, or reads a password or key.

`deploy`, `update_project` and `provision_environment` work only for a
project's owner or admin. Every tool is listed below, under "What the tools
do".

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
- `run_script`: runs a short script on the CodeMySpec server that calls the
  project tools listed below. The script runs on the server, limited to those
  tools: it cannot run anything on your computer.

## What `run_script` can do

`run_script` reaches the tools above and the ones in this list, and no others.
Each acts only on your own CodeMySpec account and projects, with the rights your
sign-in has.

Read only:

- `list_projects`, `get_project`, `list_issues`, `get_issue`, `read_files`,
  `ci_status`, `deploy_status`, `list_mail_conversations` and
  `read_mail_conversation`: read your projects, issues, the files in your
  project's repository, CI and deploy results, and your project's mailbox.

Create:

- `create_account` and `create_project`: create a CodeMySpec account or project
  that you own.
- `create_issue`: files an issue in your project. Your product manager then
  reviews it.
- `create_mail_draft`: writes a draft in your project's mailbox. It sends
  nothing: a person reviews the draft in the app and sends it.

Change:

- `set_active_project`: chooses which project this chat works in.
- `update_project`: changes your project's settings, such as its name, domain
  and repositories. A repository source you leave out of the list is removed
  from the project. Owner or admin only.
- `pull_in`: marks one story, journey, issue or task as ready for your team to
  build, or sets it aside again.

Publish:

- `commit_files`: writes files to your project's repository on GitHub. Each
  file's content replaces what was at that path.
- `deploy`: deploys a commit of your app to its dev, UAT or production
  environment, which can change your live site. Owner or admin only.
- `provision_environment`: sets up one of your project's environments again,
  including its keys and DNS record.
- `run_ci`: runs your project's tests again for a commit.

What the tools cannot do:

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
