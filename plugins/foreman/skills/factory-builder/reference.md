# Factory reference

Taken from the engine's source (`src/lib.rs`, `harness/src/main.rs`). If this file and the source disagree, the source is right: read it.

## The words

| Word | Meaning |
|---|---|
| Line | Stations a work goes through without being set down. How many of a line there are is how much is worked at once. |
| Stock | An ordered list of work waiting between lines. A free line takes the top. |
| Station | Where work is done, by one worker. |
| Worker | Who works a station. |
| Workflow | The steps done at a station, in order. |
| Step | One piece of work, done by whoever its `actor` says. |
| Routing | The stocks and stations one kind of work visits, and what runs at each. |
| Traveler | The ticket for one piece of work, with everything that happened to it. |
| Evidence | One record on a traveler: a name, a verdict, a note, a pointer to a file. |
| Hold | The station every factory has, where anything unplanned goes. |

## factory.json

```json
{
  "stocks": ["orders", "built", "done"],
  "lines": [
    {"name": "production", "count": 2, "stations": [{"name": "build", "worker": "builder"}]},
    {"name": "review", "count": 1, "stations": [{"name": "review", "worker": "person"}]}
  ],
  "workers": [{"name": "builder"}, {"name": "person"}],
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
      {"at": "built"},
      {"at": "review", "run": "review", "on": {"rejected": "orders"}},
      {"at": "done"}
    ]}
  ],
  "hold": {"worker": "person", "run": "fix"},
  "hooks": {"perform": ["python3", "step.py"], "check": [], "parts": []},
  "events": []
}
```

### Fields

**Stocks**: names, in order. Work rests in a stock until a line has a place for it. A line two stocks feed takes from the one named first. Give every routing a stock to start in and one to end in.

**Line**: `name`; `count` (how many of this line there are, each carrying one work: the throughput; 0 or left out is no limit); `stations`. A work holds its place on the line until it leaves the line, also while it waits on a person or an outside system. To let the line go on instead, end it there, put a stock after it, and let another line take from that.

**Station**: `name`; `worker`; `buffer` (left out: takes what its worker has free; `"all"`: takes everything waiting, and it is one run; a number: takes that many whether or not its worker is free).

**Worker**: `name`; `person` (true or false, a label for whoever reads the config).

**Step**: `name`; `actor` (any word: the engine does not read it, your step runner does); `on` (verdict to the step it goes back to, in the same workflow); `limit` (how many times it may be worked in one visit, 0 for no limit; past it the workflow ends `stuck`); `timeout` (seconds the command may run, 0 for none); `retries` (how many more times a command that ends in `error` is run); `model` (any word, for your step runner).

**Operation** (in a routing): `at` (a station); `run` (the workflow there; left out, the traveler is finished on arrival); `on` (outcome to station: where the work goes when the workflow ends with that verdict); `demands` (evidence that must exist before the traveler is taken on: `{"own": "name"}`, `{"parts": "name"}`, or `{"kit": "name"}`: that evidence on every traveler this one needs first); `produces` (evidence names that must exist before the operation counts as done).

**A full kit**: when some works cannot be started before others have finished, record evidence named `needs` on the traveler, its `pointer` the others' keys with commas between, and put `"demands": [{"kit": "landed"}]` on the stock they are taken from (`landed` being whatever evidence your last step leaves). Give the traveler a stock to rest in before that one.

**Hold**: `worker` and `run`. `done` at hold sends the traveler back where it came from.

**Hooks**: each is a command as a list of words. `perform`, `check` and `parts` must all be there: write `[]` for one you do not use, or the engine refuses the file with "missing field". `perform` does a step. `check` judges what `perform` left: any verdict but `done` overrules the step's. `parts` lists what a workpiece is made of. `message` handles a message to a worker.

**Events**: URLs. Every change to a traveler is posted to each.

### What the engine refuses

A station or stock named `hold`, or a name used twice. A station whose worker is not in `workers`. A workflow with no steps. A step named `arrived` or named twice in its workflow. A step whose `on` points at a step not in the same workflow. A routing defined twice at the same version. An operation at a place that is neither a station nor a stock, or that visits one twice, or that runs a workflow that does not exist, or that runs a workflow at a stock. An operation whose `on` points at something that is not a station, a stock or `hold`.

### How work moves

- A step is done when its latest evidence this visit is `done`. The work is at the first step that is not.
- A verdict in the step's `on` sends the work back to that step. Steps after it run again.
- When the last step is `done`, the workflow ends `done` and the traveler is finished at that station. The next place on its routing takes it: a stock at once, a station when its line has a place.
- When a step ends with a verdict that its `on` does not name, the workflow ends with that verdict. If the operation's `on` names it, the traveler goes there. Sent back to a stock it keeps its old place in the order, so it is near the top. If nothing names it, it goes to hold.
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
harness work --url http://127.0.0.1:7879 --name loop
```

That is every worker, as many as the lines have places for. To split the workers over several loops, name each loop's with `--free worker=N`: it then claims for no other. The workers print each step as it starts and ends.

## HTTP

| Call | Body | What it does |
|---|---|---|
| `POST /travelers` | `{"kind", "key", "station", "note"}` | Orders work: puts a traveler in a stock, or at a station. |
| `GET /travelers` | | Every traveler. |
| `GET /travelers/<key>` | | One, as `{"step", "traveler"}`. |
| `POST /travelers/<key>/evidence` | `{"evidence": [{"name", "verdict", "note"}]}` | A person's answer, or a result from outside. |
| `POST /order` | `{"keys": ["a", "b", "c"]}` | Puts those in that order among themselves. Name everything in a stock to order the stock. |
| `GET /config` | | The config the server loaded. |

Approve: `{"evidence": [{"name": "approve", "verdict": "done"}]}`. Reject: the same with `"verdict": "rejected", "note": "why"`. Clear a hold: `{"name": "fix", "verdict": "done", "note": "what to do differently"}`.

The server has no sign-in and listens on this machine only.
