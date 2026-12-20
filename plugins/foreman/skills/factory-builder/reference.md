# Factory reference

Taken from the engine's source (`src/lib.rs`, `harness/src/main.rs`). If this file and the source disagree, the source is right: read it.

## The words

| Word | Meaning |
|---|---|
| Line | A row of stations. A factory can have several. |
| Station | Where work stops to be worked on or to wait. |
| Worker | Who works a station, and how many travelers they take at once. |
| Workflow | The steps done at a station, in order. |
| Step | One piece of work, done by whoever its `actor` says. |
| Routing | The stations one kind of work visits, and what runs at each. |
| Traveler | The ticket for one piece of work, with everything that happened to it. |
| Evidence | One record on a traveler: a name, a verdict, a note, a pointer to a file. |
| Hold | The station every factory has, where anything unplanned goes. |

## factory.json

```json
{
  "lines": [
    {"name": "features", "stations": [
      {"name": "orders"},
      {"name": "build", "worker": "line"},
      {"name": "review", "worker": "person", "buffer": 3, "manual": false},
      {"name": "done"}
    ]}
  ],
  "workers": [{"name": "line"}, {"name": "person"}],
  "workflows": [
    {"name": "build", "steps": [
      {"name": "write", "actor": "agent", "model": "sonnet", "timeout": 1800, "retries": 2},
      {"name": "test", "actor": "script", "on": {"failed": "write"}, "limit": 3}
    ]},
    {"name": "review", "steps": [{"name": "approve", "actor": "person"}]},
    {"name": "fix", "steps": [{"name": "fix", "actor": "person"}]}
  ],
  "routings": [
    {"kind": "feature", "version": 1, "operations": [
      {"at": "orders"},
      {"at": "build", "run": "build"},
      {"at": "review", "run": "review", "on": {"rejected": "build"}},
      {"at": "done"}
    ]}
  ],
  "hold": {"worker": "person", "run": "fix"},
  "hooks": {"perform": ["python3", "step.py"], "check": [], "parts": []},
  "events": []
}
```

### Fields

**Station**: `name`; `worker` (leave out for a station where nothing is worked); `buffer` (a number: holds at most that many; `"all"`: takes everything and it is one run; left out: takes what its worker has free); `manual` (true: only a traveler someone pulled in may enter).

**Worker**: `name`; `person` (true or false, a label for whoever reads the config). How many a worker takes at once is not here: it is `--free name=N` on `harness work`.

**Step**: `name`; `actor` (any word: the engine does not read it, your step runner does); `on` (verdict to the step it goes back to, in the same workflow); `limit` (how many times it may be worked in one visit, 0 for no limit; past it the workflow ends `stuck`); `timeout` (seconds the command may run, 0 for none); `retries` (how many more times a command that ends in `error` is run); `model` (any word, for your step runner).

**Operation** (in a routing): `at` (a station); `run` (the workflow there; left out, the traveler is finished on arrival); `on` (outcome to station: where the work goes when the workflow ends with that verdict); `demands` (evidence that must exist before the traveler is taken on: `{"own": "name"}` or `{"parts": "name"}`); `produces` (evidence names that must exist before the operation counts as done).

**Hold**: `worker` and `run`. `done` at hold sends the traveler back where it came from.

**Hooks**: each is a command as a list of words. `perform`, `check` and `parts` must all be there: write `[]` for one you do not use, or the engine refuses the file with "missing field". `perform` does a step. `check` judges what `perform` left: any verdict but `done` overrules the step's. `parts` lists what a workpiece is made of. `message` handles a message to a worker.

**Events**: URLs. Every change to a traveler is posted to each.

### What the engine refuses

A station named `hold` or named twice. A station's worker that is not in `workers`. A workflow with no steps. A step named `arrived` or named twice in its workflow. A step whose `on` points at a step not in the same workflow. A routing defined twice at the same version. An operation at a station that does not exist, or that visits a station twice, or that runs a workflow that does not exist, or that runs a workflow at a station with no worker. An operation whose `on` points at something that is neither a station nor `hold`.

### How work moves

- A step is done when its latest evidence this visit is `done`. The work is at the first step that is not.
- A verdict in the step's `on` sends the work back to that step. Steps after it run again.
- When the last step is `done`, the workflow ends `done` and the traveler is finished at that station. The next station on its routing takes it when it has room.
- When a step ends with a verdict that its `on` does not name, the workflow ends with that verdict. If the operation's `on` names it, the traveler goes to that station. If nothing names it, it goes to hold.
- A step past its `limit`, or the same failure three times, ends the workflow `stuck`.
- Each time a traveler comes to rest at a station it is given evidence named `arrived`. "This visit" means since the last `arrived`.

## The step contract

Your `perform` command is run once per step.

**In**, on standard input:

```json
{"step": {"name": "write", "actor": "agent", "model": "sonnet"},
 "traveler": {"kind": "feature", "key": "delete-note", "note": "what the person asked for",
              "station": "build", "evidence": [{"name": "approve", "verdict": "rejected", "note": "why"}]}}
```

Also in the environment: `FACTORY_STEP`, `FACTORY_KIND`, `FACTORY_KEY`.

**Out**, on standard output, one JSON object:

- `{"verdict": "done"}`: the step is done.
- `{"verdict": "failed", "note": "12 tests failed"}`: any other word. The config says where it goes.
- `{}`: no verdict. The step waits on someone outside. The traveler is parked until evidence named for the step is recorded over HTTP.
- `"evidence": [{"name": "spec", "verdict": "done", "pointer": "specs/x/spec.md", "note": "..."}]` beside the verdict records more.

A command that exits with an error, or prints something that is not JSON, is `error`: tried again `retries` times, then the traveler goes to hold.

The last rejection note is in the traveler's evidence: the latest record whose verdict is `rejected`.

## Running it

```sh
harness serve factory.json --db work.db --port 7879
harness work --url http://127.0.0.1:7879 --name loop --free line=1 --free person=1
```

`--free worker=N` is how many travelers that worker takes at once. A worker with no `--free` never claims anything. The workers print each step as it starts and ends.

## HTTP

| Call | Body | What it does |
|---|---|---|
| `POST /travelers` | `{"kind", "key", "station", "note"}` | Orders work: puts a traveler at a station. |
| `GET /travelers` | | Every traveler. |
| `GET /travelers/<key>` | | One, as `{"step", "traveler"}`. |
| `POST /travelers/<key>/evidence` | `{"evidence": [{"name", "verdict", "note"}]}` | A person's answer, or a result from outside. |
| `POST /travelers/<key>/pull_in` | `{"on": true}` | Lets it enter a manual station. |
| `POST /stations/<station>/order` | `{"keys": ["a", "b"]}` | Puts those first, in that order. |
| `GET /config` | | The config the server loaded. |

Approve: `{"evidence": [{"name": "approve", "verdict": "done"}]}`. Reject: the same with `"verdict": "rejected", "note": "why"`. Clear a hold: `{"name": "fix", "verdict": "done", "note": "what to do differently"}`.

The server has no sign-in and listens on this machine only.
