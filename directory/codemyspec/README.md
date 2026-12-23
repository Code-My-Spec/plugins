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
writes down what the app does now as journeys whose tests pass against it, and
changes none of the app's files.

## What this plugin contains

Six skills, which are plain instructions for Claude:

- `specify`, `clarify`, `plan`, `tasks` and `implement`: build from a spec
  you can run, in this session.
- `reverse-engineer`: write an app that already exists down as journeys
  whose tests pass against it.

That is all of it. It has no server, no connector, no tools, no scripts, no
hooks and no programs. When you run the skills, Claude writes the spec, the
tests and the code into your repository, as it would for any request.

## Things to ask

- "/codemyspec:specify a page where customers book an appointment"
- "/codemyspec:reverse-engineer this app, so I can see what it does"
- "/codemyspec:implement and tell me how many stages pass"
- "/codemyspec:plan and show me what you chose"

## Help and privacy

- Documentation: https://codemyspec.com/documentation
- Contact: https://codemyspec.com/pages/about
- Privacy policy: https://codemyspec.com/privacy
