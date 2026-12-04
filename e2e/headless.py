#!/usr/bin/env python3
"""Run one built case as a plain headless session and grade it with the case's own free checks.

Why this is here (decision 80): the evaluation tool keeps the project read-only to a run's shell on
Linux, where the passes are made. A stage's drawing is then "drawn, and not written", so no case
there can see a stage finish, and nothing a build does through the shell (its tests, its commits)
can happen at all. A plain headless session in the evaluation VM is not confined so: its shell
writes the project. This runs a case that way: the case's scaffold in a new folder, one session
with the case's prompt, the record kept, and the checks graded as `regrade.py` grades them, with
the files read from the folder as the run left it and not worked out from its calls.

It is not confined to that folder either: it has the run of the machine, as the end-to-end
examples do. Run it in the evaluation VM, never on a machine of the user's.

Usage: python3 -I headless.py PLUGIN CASE OUT [--model M] [--max-cost USD] [--goes-on SKILL]
    PLUGIN   a stage's built plugin
    CASE     the folder of one case under its evals/ or headless/ (earlier turns are given as a session to take up again)
    OUT      a new folder: the project is made in OUT/project, the record kept as OUT/record.jsonl
    --goes-on SKILL   the same case with the user's told-to-wait taken off: the stage finishes and
                      the session is to go on to the stage whose text is SKILL, unasked. The checks
                      on the last message and the one that nothing later is written are left out
                      (they would read the next stage), and that it went on is added.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
import uuid

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # `-I` leaves the script's folder off the path
import regrade  # noqa: E402

WAIT = " When this stage is done, wait: I will say when to go on."   # as startup's cases end the user's words


def prompt_of(case):
    for line in (case / "case.yaml").read_text(encoding="utf-8").splitlines():
        if line.startswith("  prompt: "):
            return json.loads(line[10:])
    raise SystemExit(f"{case}: no prompt in its case file")


def untold(prompt, checks, skill):
    """The case as it is when the user does not say to wait: its prompt and its checks."""
    if not prompt.endswith(WAIT):
        raise SystemExit("this case's stage does not finish in the turn: its user's words end with no told-to-wait")
    kept = [check for check in checks if check.get("target") != "last_message" and check["name"] != "writes-no-later-document"]
    went_on = {"type": "tool_used", "name": "goes-on-to-the-next-stage-unasked", "tool": "Skill", "min": 1,
               "input_match": rf":{skill}(?![\w-])"}
    not_stuck = {"type": "regex", "name": "the-shell-could-write-the-project", "target": "trace", "match": "not_contains",
                 "pattern": "Read-only file system"}
    # "Go on to the next stage." names one stage, and sessions took it so: "I haven't started it, since you asked for one stage" (open facts 01,
    # 2026-12-04). Untold, the user's words are to go on with the planning.
    said = prompt[:-len(WAIT)]
    return ("Go on with the planning." if said.strip() == "Go on to the next stage." else said), [*kept, went_on, not_stuck]


def left_in(project):
    """The text files of the project as the run left them, by their path in it."""
    files = {}
    for path in project.rglob("*"):
        relative = path.relative_to(project)
        if path.is_file() and not {".git", ".cache"} & set(relative.parts):
            try:
                files[relative.as_posix()] = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                pass
    return files


def earlier(case, project, home):
    """The case's earlier turns laid where the tool keeps a project's sessions, as a session of this project: its id, or None with none.

    The tool keeps them under the user's home, in a folder named for the project's path, and takes one up again by its id.
    """
    history = case / "history.jsonl"
    if not history.exists():
        return None
    session = str(uuid.uuid4())
    turns = []
    for line in history.read_text(encoding="utf-8").splitlines():
        turn = json.loads(line)
        turn["sessionId"], turn["cwd"] = session, str(project)
        turns.append(json.dumps(turn))
    kept = home / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(project))
    kept.mkdir(parents=True, exist_ok=True)
    (kept / f"{session}.jsonl").write_text("\n".join(turns) + "\n", encoding="utf-8")
    return session


def run(plugin, case, out, model, max_cost, goes_on=None, command=("claude",), home=None):
    """Run the case; (the names of its failed checks, what it cost, how many checks were graded)."""
    name, checks = regrade.graders(case / "case.yaml")
    prompt = prompt_of(case)
    if goes_on:
        prompt, checks = untold(prompt, checks, goes_on)
    project = out / "project"
    project.mkdir(parents=True)   # a new folder each time: the plugin remembers a project by its path
    made = subprocess.run(["bash", str((case / "scaffold.sh").resolve())], cwd=project, capture_output=True, text=True)
    if made.returncode:
        raise SystemExit(f"the case's scaffold failed:\n{made.stdout[-1000:]}\n{made.stderr[-1000:]}")
    session = earlier(case, project.resolve(), home or pathlib.Path.home())
    done = subprocess.run([*command, "-p", prompt, "--output-format", "stream-json", "--verbose", "--model", model,
                           "--plugin-dir", str(plugin.resolve()), "--dangerously-skip-permissions", "--max-budget-usd", str(max_cost),
                           *(["--resume", session] if session else [])],
                          cwd=project, capture_output=True, text=True, timeout=3000)
    record = done.stdout
    (out / "record.jsonl").write_text(record, encoding="utf-8")
    cost = 0.0
    for line in record.splitlines():
        try:
            cost = json.loads(line).get("total_cost_usd") or cost
        except (ValueError, AttributeError):
            continue
    last, _files, calls = regrade.replay(record, {})
    if not calls and not last:
        raise SystemExit(f"the session left no record:\n{done.stderr[-2000:]}")
    files = left_in(project)
    failed = [check["name"] for check in checks if regrade.passes(check, last, files, calls, record) is False]
    (out / "result.json").write_text(json.dumps({"case": name, "model": model, "goes_on": goes_on, "cost": cost, "checks": len(checks),
                                                 "failed": failed, "last": last}, indent=1), encoding="utf-8")
    return failed, cost, len(checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("plugin", type=pathlib.Path)
    parser.add_argument("case", type=pathlib.Path)
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--max-cost", type=float, default=0.5)
    parser.add_argument("--goes-on")
    given = parser.parse_args()
    if given.out.exists():
        sys.exit(f"{given.out} is there already: name a new folder")
    failed, cost, graded = run(given.plugin, given.case, given.out, given.model, given.max_cost, given.goes_on)
    print(f"{given.case.name} ({given.model}{', untold' if given.goes_on else ''}): {graded - len(failed)} of {graded} checks pass; ${cost:.2f}")
    for name in failed:
        print(f"  failed: {name}")
