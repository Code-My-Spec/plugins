"""A step runner to start from. Named in factory.json as "hooks": {"perform": ["python3", "step.py"]}.

In, on stdin:   {"step": {"name", "actor", ...}, "traveler": {"key", "note", "evidence", ...}}
Out, on stdout: {"verdict": "done"}, another verdict, or {} to wait on a person.
FACTORY_DRY=1 makes agent steps write a placeholder, so every route can be walked for nothing.
"""
import json, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
DRY = os.environ.get("FACTORY_DRY") == "1"
# Swap in any agent here. It is given the prompt on stdin.
AGENT = ["claude", "-p", "--permission-mode", "acceptEdits"]


def rejection(traveler):
    """The latest thing said about this work: a rejection, a failed check, or a note clearing a hold. Or ''."""
    notes = [e.get("note") or "" for e in traveler.get("evidence", [])
             if e.get("verdict") in ("rejected", "failed") or e.get("name") == "fix"]
    return notes[-1] if notes else ""


def agent(step, traveler, work):
    """Runs prompts/<step>.md with the person's request and the last rejection filled in."""
    if DRY:
        (work / f"{step}.md").write_text(f"dry run of {step}\n")
        return {"verdict": "done"}
    prompt = (ROOT / "prompts" / f"{step}.md").read_text().format(
        request=traveler.get("note") or traveler["key"], rejection=rejection(traveler), key=traveler["key"])
    subprocess.run(AGENT, input=prompt, text=True, cwd=work, check=True, stdout=subprocess.DEVNULL)
    return {"verdict": "done"}


def script(command, work):
    """A check: done if the command exits 0, failed with the end of its output if not."""
    out = subprocess.run(command, shell=True, cwd=work, capture_output=True, text=True)
    if out.returncode == 0:
        return {"verdict": "done"}
    return {"verdict": "failed", "note": (out.stdout + out.stderr)[-1500:]}


def main():
    given = json.load(sys.stdin)
    step, traveler = given["step"], given["traveler"]
    work = ROOT / "work" / traveler["key"]
    work.mkdir(parents=True, exist_ok=True)
    if step["actor"] == "person":
        return {}
    if step["actor"] == "agent":
        return agent(step["name"], traveler, work)
    # One line per script step: its name and the command that checks it.
    checks = {"test": "true"}
    return script(checks[step["name"]], work)


if __name__ == "__main__":
    print(json.dumps(main()))
