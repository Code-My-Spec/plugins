# CodeMySpec

Build software from a spec you can run. CodeMySpec writes what you want as
journeys: each one is something a person comes to your app to do, in stages
that say what they do and see. Every stage becomes a browser test, and the app
is done when the tests pass.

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
writes down what the app does now as journeys whose tests pass against it.

## What this plugin contains

Six skills, which are plain instructions for Claude:

- `specify`, `clarify`, `plan`, `tasks` and `implement`: build from a spec
  you can run, in this session.
- `reverse-engineer`: write an app that already exists down as journeys
  whose tests pass against it.

When you run the skills, Claude writes the spec, the tests and the code into
your repository, commits them, and sets up what the project needs, such as its
packages and a browser test tool.

And one server, the CodeMySpec server at `https://codemyspec.com/mcp/harness`.
It connects Claude to your CodeMySpec account, so you can hand work to a
CodeMySpec build team: a product manager, engineers, reviewers and QA. You sign
in to it in your browser the first time Claude uses it.

## What the server's tools can do

The tools can send, publish and change access. They work in your own CodeMySpec
account and projects, with the rights your sign-in has.

- **Send:** `file_build_request`, `answer_questions` and `ask_manager` send your
  requests, answers and questions to your CodeMySpec build team. CodeMySpec
  stores them in your project.
- **Publish:** `create_project` creates a private GitHub repository for the
  project, held by CodeMySpec, and puts a starter app and a test workflow in it.
- **Change access:** `create_account` creates a CodeMySpec account that you own.

**Filing a request starts work.** Once your build team is connected, it writes
code for the request and lands it in your project's repository. If you have set
up environments for the project, the change can be deployed to them.

There are eleven tools, each with one job.

These read:

- `health`: reports which project is active, its repository's address, whether
  its build team is connected, and whether the team has questions waiting.
- `list_projects`: lists your CodeMySpec projects.
- `list_queue`: lists your project's work that is running, waiting, done or stopped.
- `list_questions` and `wait_for_questions`: read the questions your team has for you.

These send, create or change something:

- `file_build_request`: files a request with your project's build team to build,
  change or fix something in the project's software. It takes a title, a summary
  and a kind of work.
- `answer_questions`: records your answers to one round of the team's questions.
- `ask_manager`: sends a question to your project's manager about work that is
  stopped or stuck, and returns the reply. The manager can act on it, for
  example by starting that work again.
- `create_account`: creates a CodeMySpec account that you own, and makes it your
  active account.
- `create_project`: creates a project in your account, and its private GitHub
  repository.
- `set_active_project`: chooses which project the tools work in, here and in the
  CodeMySpec web app.

**Changed since version 3.97.4:** that version's server also had `run_script`, a
general tool that ran short scripts, and tools that committed files and deployed
your app. They have been taken off this server.

## Things to ask

- "/codemyspec:specify a page where customers book an appointment"
- "/codemyspec:reverse-engineer this app, so I can see what it does"
- "/codemyspec:implement and tell me how many stages pass"
- "/codemyspec:plan and show me what you chose"
- "I want customers to be able to book an appointment. File that with my build team."

## The build team

The skills work with this plugin alone. A build team works through the
CodeMySpec loop, which you set up separately. The guide is at
https://codemyspec.com/documentation/getting-started.

## Help and privacy

- Documentation: https://codemyspec.com/documentation
- Contact: https://codemyspec.com/pages/about
- Privacy policy: https://codemyspec.com/privacy
