# CodeMySpec

CodeMySpec is a software build team for one person: a product manager,
engineers, reviewers and QA that build your app one story at a time. This plugin
is how you talk to that team from Claude.

## What this plugin contains

- Six skills, which are plain instructions for Claude: `intake`, `interview`,
  `project-status`, `run-codemyspec`, `setup` and `start`.
- One connector: the CodeMySpec server at `https://codemyspec.com/mcp/harness`.

It has no scripts, no hooks and no programs, and it installs nothing on your
computer. It reads one file: when you open Claude Code in a project folder, one
line in the connector's settings reads `project_id` from that folder's
`.code_my_spec/config.yml`, so the connector works on that folder's project. It
reads nothing else.

## What the server's tools can do

In short, for the five things that matter most:

- **Send:** yes. The tools send your requests, answers and questions to your
  CodeMySpec team, and file issues. They send no email: `create_mail_draft`
  writes a draft that a person sends from the app.
- **Publish:** yes. `commit_files` writes files to your project's GitHub
  repository, and `deploy` deploys your app to its dev, UAT or production
  environment.
- **Delete:** no tool deletes an account, project, repository or issue. Two
  tools can replace or remove something: `commit_files` replaces a file's
  content, and `update_project` removes a repository source you leave out.
- **Pay:** no. No tool pays, charges a card or changes a subscription.
- **Change access:** no. No tool invites or removes people, changes roles, or
  reads or sets passwords and keys. `provision_environment` writes an
  environment's own keys and DNS record again.

Every tool is listed below.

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
- Invite or remove people, change roles or change who has access.
- Set or read passwords, keys or other credentials.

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

Your team works through the CodeMySpec loop, which you install and run
yourself. This plugin connects your chat to it. The setup guide is at
https://codemyspec.com/documentation/getting-started.

## Help and privacy

- Documentation: https://codemyspec.com/documentation
- Contact: https://codemyspec.com/pages/about
- Privacy policy: https://codemyspec.com/privacy
