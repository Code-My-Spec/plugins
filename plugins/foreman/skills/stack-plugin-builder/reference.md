# Stack plugin reference

Taken from the source of github.com/Code-My-Spec/codemyspec-harness at commit 441aef3, on 2026-12-20. "This repository" below means a clone of it. Where this file and the source disagree, the source is right: read it. Paths are from the repository root.

Two things read a stack plugin, and they read it differently:

1. **The step executor in this repository**, `factory/src/bin/cms-step.rs` with `factory/src/copy.rs`. It calls the app's `justfile` recipes. It does not read `plugin.json`, the `guards` file, the `tests` file or `checks/`. It is given its test folders and guards as flags.
2. **The CodeMySpec server's loop**, which is not in this repository. `plugins/core/skills/codemyspec/SKILL.md` ("Plugins") describes how it reads a plugin: `plugin.json`, `skills/<role>/`, `guards`, `tests`, `.mcp.json`, `workflows/*.json`. Nothing here can check that description against code.

## The recipe contract (what the step executor calls)

Every recipe runs as `just <recipe> [args]` with its working folder at `<copy>/<project>`, where `<copy>` is the work's git worktree beside the main checkout (`root()` in `factory/src/copy.rs`) and `<project>` is `--project` (default `.`). Output is both streams together; the last 4000 characters become the note on a failure (`tail()`).

| Recipe | Called as | When | What the executor does with it | Evidence |
|---|---|---|---|---|
| `copy-setup` | `just copy-setup` (no argument) | Once, when a work's copy is first made. Again after a merge of main that changed the copy. | Non-zero exit: the copy is deleted and the step's verdict is `error`. Missing recipe: also `error`, with "this project has no copy-setup recipe". | `copy_setup()` and `own()` in `factory/src/copy.rs`; `merge_main()` reruns it |
| `copy-build` | `just copy-build` (no argument) | Right after `copy-setup` passes. | Optional. Missing is fine. Present and failing: `error`, copy deleted. | `copy_setup()`, `missing()` in `factory/src/copy.rs` |
| `run` | `just run <folder>` | At every `run` step (all three lines), and by the executor itself after a tester's turn and after a dispute. | Exit 0: `done`. Non-zero: `failed`. Then it reads the reports left in `<folder>` (see below). | `recipe()` in `factory/src/copy.rs`; `"recipe"` arm and the tester and dispute arms in `cms-step.rs` |
| `certify` | `just certify <folder>` | At every `certify` step. The executor merges the main checkout's branch into the copy first. | Exit 0: `done`. Non-zero: `failed`. A merge conflict: `failed` before the recipe runs. | `certify()` in `factory/src/copy.rs` |
| `demo` | `just demo <folder>` | At the `demo` step: the `journey` workflow in `factory/line.json`, the `interview` workflow in `factory/flow.json`. `lean.json` has none. | Exit 0 is not enough: the folder must then hold at least one `.png`, `.jpg`, `.jpeg`, `.webp`, `.gif`, `.webm` or `.mp4`, at any depth, or the verdict becomes `failed`. | `demo()` and `shows()` in `factory/src/copy.rs`; the `name == "demo"` check in `cms-step.rs` |
| `copy-teardown` | `just copy-teardown` (no argument) | When the copy is removed after its merge. | Failure, or a missing recipe, is written in the note and the copy is removed anyway. | `remove()` in `factory/src/copy.rs` |
| `latch` | `just latch story <name>` | When a `story` work's copy is made, and only if `.code_my_spec/stories/<name>.yml` or `stories/<name>.yml` exists. | Optional and silent. If it exits 0 and changed the story file, the executor commits that file as `latch <name>`. | `latch()` in `factory/src/copy.rs`; called from the `copy` arm of `cms-step.rs` |

`<folder>` is `<git common dir>/factory/analysis/<tree>/<recipe>`: one folder per tree and recipe. The recipe may write anything there. It is also the step's pointer.

### "No demo recipe" in practice

`demo()` in `copy.rs` answers `done` with no pointer when the justfile has no `demo` recipe, and its comment and the test `certify_checks_what_would_land_and_keeps_what_it_found_by_tree` (`factory/tests/copy.rs`) treat that as no failure. But the `"recipe"` arm in `cms-step.rs` then checks the pointer for a picture, and an empty pointer has none, so the step's verdict becomes `failed`. Read from the code, not run: a stack with no `demo` recipe will fail the demo step of a journey or interview work. Treat `demo` as required for any stack that will run journeys.

### What `run` must leave in its folder

`report::failures()` (`factory/src/report.rs`) reads every `.json` and `.sarif` file directly in the folder (not in subfolders):

- **CTRF JSON**: `results.tests[]`, each with `name`, `status` (`failed` counts) and optionally `message` and `trace`.
- **SARIF**: `runs[].results[]` with `level: "error"`, whose `message.text` is the test's name on its first line, then the failure.

A failed test is matched to a part of the work by its name containing `<key>: stage <N>` (journeys) or `<key>: criterion <N>` (stories). When the tester's tests make `run` fail and no failed test in the folder names a part, the executor says the tests did not run as tests and sends the tester back. So a `run` that only prints to the terminal works for exit codes but breaks test-first work.

A failure whose first lines contain one of the `--unsound` patterns (default: `TypeError`, `ReferenceError`, `SyntaxError`, `(CompileError)`, `(KeyError)` and others, in `cms-step.rs`) is judged the test's own fault. A new stack whose broken tests fail with other words needs its own `--unsound` list.

### Environment a recipe gets

- `EVIDENCE_CONTEXT` (`<step>/<key>`) and `EVIDENCE_CORRELATION` (a fresh uuid), set by the `"recipe"` arm of `cms-step.rs`.
- `CODEMYSPEC_PLUGIN` (the packaged `core` plugin) and cargo on `PATH`, but only when the app has a `Cargo.toml`: `plant()` in `factory/package/workflow`.
- After the recipe, with `FACTORY_SERVER` and `FACTORY_TOKEN` set, files in `.code_my_spec/evidence/` (`<guid>.sarif` and `<guid>/` pictures) are uploaded and deleted (`upload()` in `copy.rs`). Without them they stay.

`plugins/core/skills/codemyspec/SKILL.md` says every recipe also gets `CODEMYSPEC_PLUGINS` and `CODEMYSPEC_PLUGIN_<NAME>`. Nothing in this repository sets those; that is the server's loop.

### Flags the executor takes per stack

| Flag | Default | Meaning |
|---|---|---|
| `--tests` | `test` | Folders searched for a test naming each part. |
| `--journeys` | `test/journeys` | The tester's own folders. Only the tester writes there. |
| `--guards` | none | Paths whose changes the reviewer is shown. |
| `--unsound` | see above | Failure text that means the test broke, not the app. |

`factory/package/workflow` (`settings()`) passes `--tests tests,browser/tests --journeys tests/journeys,browser/tests` for a `Cargo.toml` app and nothing for others. It passes no `--guards`. The plugin's `guards` and `tests` files are not read by it.

### Recipes the step executor does not call

- `ci`: run by the app's own CI in a clean checkout. `plugins/ash/skills/coder/scaffold.md` step 10 says so; the Dioxus scaffold's `.github/workflows/deploy.yml` waits on a workflow named `ci`.
- `static`, `enforce`, `walk`, `build`, `server`, `database`: helpers that `certify`, `run` and `demo` call, and that the skills tell agents to run.
- `provision`: named in `plugins/core/skills/codemyspec/SKILL.md`. Neither scaffold justfile has one.

## Wiring a stack into the packaged line (outside the plugin)

The plugin folder alone does not reach an app. In this repository:

- `factory/scaffold-kit/<kit>/.claude/skills/<name>` are links into `plugins/<plugin>/skills/<role>`. The `kit` step copies them into the app, following links (`"kit"` arm in `cms-step.rs`). Today the kits link coder skills only: `ash-coder`, `rust-coder`, `dioxus-coder`.
- `factory/package/build` copies the kits `codemyspec`, `ash` and `rust` into the package by name.
- `factory/package/workflow` (`settings()`) picks kits by sniffing the app: `{:ash,` in `mix.exs` adds `ash`, a `Cargo.toml` adds `rust`.

A new stack needs a kit folder, a line in `build`, and a test in `settings()`. Those are changes to the line, so the person must agree to them.

## The plugin folder

```
plugins/<name>/
  .claude-plugin/plugin.json   name, description, version
  skills/<role>/SKILL.md       role: coder, qa, architect, design (ash's has no SKILL.md)
  skills/coder/scaffold.md     how to start an app (framework plugins)
  skills/coder/scaffold/...    the files a new app gets, the justfile among them
  guards                       optional: paths a reviewer is shown changes to
  tests                        optional: folders the tests live in (rust, elixir)
  checks/<kind>                optional: scripts per kind of work (rust, elixir, core)
  ci/                          optional: CI image (rust, elixir)
```

`checks/<kind>` scripts are not called by anything in this repository. Each skill's frontmatter `name` is `<plugin>-<role>` (`ash-coder`, `dioxus-qa`), except `phoenix-web`'s `design`.

A stack is usually a language plugin plus a framework plugin. `rust` holds cargo, nextest and test tagging; `dioxus` holds the app and its justfile. `elixir` holds mix and ExUnit; `ash` or `phoenix-contexts` with `phoenix-web` hold the framework. Language plugins have no scaffold or justfile.

## How ash and dioxus fill each slot

| Slot | ash | dioxus |
|---|---|---|
| `plugin.json` version | 0.3.0 | 0.1.0 |
| Language plugin beside it | `elixir` | `rust` |
| Skills | `coder` (with `scaffold.md`, topic files), `qa`, `design/` (a script, no SKILL.md) | `coder` (with `scaffold.md`, `dioxus.md`), `qa` |
| How an app starts | Steps in `skills/coder/scaffold.md`: `mix igniter.new`, installers, then `client_utils`' hosting installer | `skills/coder/scaffold/new <app>`: a Python script that copies `scaffold/files/`, replacing `__app__` and `__title__` |
| justfile | `skills/coder/scaffold/justfile`, which imports `deps/client_utils/priv/ci.just` and overrides some recipes | `skills/coder/scaffold/files/justfile`, whole |
| `copy-setup` | `mix deps.get`, `MIX_ENV=test mix ash.setup` | Clone the main checkout's `target`, `cargo fetch --locked`, install the pinned `dx`, create the copy's own database |
| `copy-build` | none | none |
| `run <dir>` | ExUnit through `mix client_utils.sarif`, SARIF into `<dir>`; journeys too when `test/journeys` has tests | `cargo nextest` through core's `bin/evidence` (SARIF to `.code_my_spec/evidence/`); browser walks write CTRF into `<dir>` via `WALK_REPORT_DIR` |
| `certify <dir>` | Not in the justfile. Comes from client_utils' `ci.just`, where it is `just static` (no tests). Ash overrides `static` to add `mix ash.codegen --check` | `just static`: fmt, clippy on both halves, core's enforcer, core's structure check when the project has a structure file |
| `demo <dir>` | none (client_utils' `ci.just` has none either) | Builds, then walks each journey in Playwright, a screenshot per stage into `<dir>` |
| `copy-teardown` | `@true`: copies share one test database | Drops the copy's database |
| `latch` | From client_utils' `ci.just`: `mix client_utils.enforcer latch` | core's `bin/enforcer latch` |
| Enforcer (latched parts need a tagged test) | client_utils' `ClientUtils.Enforcer` | core's `bin/enforcer`, which reads Rust `#[test]` functions and `//` tag comments only |
| Evidence writer | client_utils (`mix client_utils.sarif`, `evidence.exs`) | core's `bin/evidence`: any command, JUnit in, SARIF and CTRF out |
| `guards` file | `priv/resource_snapshots` | `justfile`, `Dioxus.toml`, `tests/main.rs`, the daisyUI files |
| `ci` | `mix deps.get`, then client_utils' shared `ci` | static, the tests with CTRF, a release bundle (browser walks skipped) |
| Picked by the package | `{:ash,` in `mix.exs` | `Cargo.toml` (as `rust`, which links `rust-coder` and `dioxus-coder`) |

client_utils was read from a local checkout at version 0.7.19. An Ash app gets whichever version its `mix.exs` pins.

## Core tools a new stack can reuse

All in `plugins/core/bin`, Python 3 standard library only:

- `evidence run <analyzer> [--junit <file>] [--ctrf] [--scan <folder>] [--decl <regex>] [--attach <folder>] -- <command>`: any language. Give it the test runner's JUnit XML and a `--decl` regex for how a test is declared. It writes `<guid>.sarif` (and `<id>.ctrf.json` with `--ctrf`) to `.code_my_spec/evidence/`, not to the recipe's folder.
- `structure check --references <file>`: judges a list of references any tool found. `structure rust` finds them itself. Another language needs its own finder.
- `enforcer`: Rust only, as written. Another language needs its own, or a change to this one.
