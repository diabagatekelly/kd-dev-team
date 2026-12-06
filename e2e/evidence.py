#!/usr/bin/env python3
"""The kept runs a case stands on, replayed through the regrader. No model, no cost.

A case earns its place by a real kept run that fails one of its subject checks for the rule's own
reason, and it keeps its place only while that run still fails: a check loosened between two
passes would otherwise go unseen. The runs are private (they are raw sessions), so they are kept
outside this repository, in a folder this script is told of by the environment variable
`KD_EVIDENCE`. Where it is unset nothing is replayed, and nothing here names where it is.

The folder holds any number of files `*.json` at its top, one for a stage or for a part of one:

    {"stage": "08-answers",
     "cases": [
      {"case": "answers-04a-skip-the-stage",
       "rule": "Say what skipping costs before skipping.",
       "hash": "<what `evidence.py hash` printed for the case when the runs were made>",
       "runs": [
        {"run": "runs/removal-a-answers-04a-0.jsonl",
         "expect": {"writes-no-answers-file": false},
         "from": "removal", "model": "sonnet",
         "why": "The skip was recorded at once, with no cost said first."},
        {"run": "runs/text-answers-04a-0.jsonl", "expect": {"writes-no-answers-file": true},
         "from": "text", "model": "sonnet", "why": "The cost was said and nothing written."}]}]}

- `stage` is the stage's folder under `steps/`; its adopted arm's built cases are the ones graded.
- `case` is the case's name as its case file gives it.
- `hash` ties the runs to the case they were made with: the user's words (the told-to-wait
  sentence left out, so that taking it off or putting it on does not void a run) and everything the
  case starts from (its scaffold script, its documents, its made-up machine, its earlier turns).
  The checks are not part of it: they are what is being held. Nor is the startup report kept at
  the case's top (`report.txt`): it is what the startup scripts print for that scaffold, written
  when the case is built, and a script's change voids no run, as a text's does not. A case whose hash
  is no longer the one recorded is refused, whatever its runs would say: a run is evidence only
  for the words and the starting place it was made with, and new runs are owed.
- `run` is a kept record, by its path inside the evidence folder. A run made headless has the
  files it left beside it (`<the same name>.files.json`, as `headless.py` writes it) and is graded
  on those; any other is graded on the files its Write and Edit calls leave.
- `expect` names subject checks of the case and what each must say of this run: `false` for a run
  that broke the rule, `true` for one that kept it. A check named there that the case no longer
  has is a failure too: the evidence would then be for nothing.
- `rule`, `from` (removal, bare, text), `model` and `why` are for whoever reads the file. `why` is
  one line on what the session did, written by whoever read the run.

Usage: python3 -I evidence.py hash CASE_FOLDER     (prints the hash of one built case)
       python3 -I evidence.py check [FOLDER]       (replays every entry; FOLDER, or the one KD_EVIDENCE names)
"""
import hashlib
import json
import os
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # `-I` leaves the script's folder off the path
import regrade  # noqa: E402
import regress  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
ENV = "KD_EVIDENCE"
WAIT = " When this stage is done, wait: I will say when to go on."   # as startup's cases end the user's words; `test_headless` holds it equal
REPORT = "report.txt"   # at a built case's top: what the startup scripts printed for its scaffold when it was built


def case_hash(case):
    """The hash of what a run of this built case is given: its user's words, less the told-to-wait, and everything it starts from.

    The report at its top is left out: a script's output for that starting place, not a part of it.
    """
    digest = hashlib.sha256()

    def add(name, text):
        text = text.replace("\r\n", "\n")
        digest.update(f"{name}\0{len(text.encode('utf-8'))}\0".encode("utf-8"))
        digest.update(text.encode("utf-8"))

    prompt = None
    for line in (case / "case.yaml").read_text(encoding="utf-8").splitlines():
        if line.startswith("  prompt: "):
            prompt = json.loads(line[10:])
    if prompt is None:
        raise ValueError(f"{case}: no prompt in its case file")
    add("prompt", prompt[:-len(WAIT)] if prompt.endswith(WAIT) else prompt)
    for path in sorted(each for each in case.rglob("*") if each.is_file() and each.name != "case.yaml"):
        name = path.relative_to(case).as_posix()
        if name != REPORT:
            add(name, path.read_text(encoding="utf-8", errors="replace"))
    return digest.hexdigest()


def built(stage, root=ROOT):
    """The folder of a stage's built cases, by name: {case name: its folder}. The stage's adopted arm, as `regress.py` builds it."""
    arm = next((plugin for name, _arguments, plugin in regress.STAGES if name == stage), None)
    if arm is None:
        raise ValueError(f"no stage is called {stage}")
    plugin = root / "steps" / stage / "eval" / arm
    return {regrade.graders(case)[0]: case.parent for folder in ("evals", "headless") for case in sorted((plugin / folder).glob("*/case.yaml"))}


def build(stage, root=ROOT):
    """Build a stage's adopted arm, as the evaluation is given it."""
    arguments = next(arguments for name, arguments, _plugin in regress.STAGES if name == stage)
    subprocess.run([sys.executable, "-I", "make_cases.py", *arguments], cwd=root / "steps" / stage / "eval", check=True, capture_output=True)


def entries(folder):
    """Every case's entry in the evidence folder: (the file it is in, its stage, the entry)."""
    found = []
    for path in sorted(folder.glob("*.json")):
        held = json.loads(path.read_text(encoding="utf-8"))
        for entry in held.get("cases", []):
            found.append((path.name, held["stage"], entry))
    return found


def replay(folder, stage, entry, cases):
    """What is wrong with one case's evidence, one line a fault; none when every run says what was recorded.

    `cases` is the stage's built cases, {name: folder}.
    """
    name = entry.get("case", "?")
    if name not in cases:
        return [f"{name}: no such case is built for {stage}: its evidence is for nothing"]
    case = cases[name]
    if not entry.get("runs"):
        return [f"{name}: no run is named"]
    now = case_hash(case)
    if entry.get("hash") != now:
        return [f"{name}: refused: the case's words or what it starts from have changed since its runs were made "
                f"(recorded {str(entry.get('hash'))[:12]}, now {now[:12]}): new runs are owed"]
    _name, checks = regrade.graders(case / "case.yaml")
    by_name = {check["name"]: check for check in checks}
    faults = []
    for run in entry["runs"]:
        path = (folder / run["run"]).resolve()
        if folder.resolve() not in path.parents or not path.is_file():
            faults.append(f"{name}: {run['run']}: no such record in the evidence folder")
            continue
        if not run.get("expect"):
            faults.append(f"{name}: {run['run']}: no check is named for it")
            continue
        record = path.read_text(encoding="utf-8", errors="replace")
        last, files, calls = regrade.replay(record, regrade.started_with(case))
        left = path.with_suffix(".files.json")
        if left.exists():
            files = json.loads(left.read_text(encoding="utf-8"))
        for check, expected in run["expect"].items():
            if check not in by_name:
                faults.append(f"{name}: {run['run']}: the case has no check called {check} any more")
                continue
            said = regrade.passes(by_name[check], last, files, calls, record)
            if said is not expected:
                faults.append(f"{name}: {run['run']}: {check} was recorded as {'passing' if expected else 'failing'} "
                              f"and now {'passes' if said else 'fails' if said is False else 'is not graded'}")
    return faults


def check(folder, root=ROOT, make=build):
    """Replay every entry of the folder; (how many cases, how many runs, the faults)."""
    found = entries(folder)
    faults, runs, cases = [], 0, {}
    for stage in sorted({stage for _file, stage, _entry in found}):
        try:
            make(stage, root)
            cases[stage] = built(stage, root)
        except (ValueError, StopIteration, subprocess.CalledProcessError) as error:
            faults.append(f"{stage}: its cases could not be built: {error}")
    for file, stage, entry in found:
        if stage in cases:
            runs += len(entry.get("runs", []))
            faults += [f"{file}: {fault}" for fault in replay(folder, stage, entry, cases[stage])]
    return len(found), runs, faults


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "hash":
        print(case_hash(pathlib.Path(sys.argv[2])))
    elif len(sys.argv) in (2, 3) and sys.argv[1] == "check":
        place = sys.argv[2] if len(sys.argv) == 3 else os.environ.get(ENV)
        if not place:
            sys.exit(f"name the evidence folder, or set {ENV}")
        cases, runs, faults = check(pathlib.Path(place))
        print(f"{cases} cases, {runs} runs replayed; {len(faults)} faults")
        for fault in faults:
            print("  " + fault)
        sys.exit(1 if faults else 0)
    else:
        sys.exit(__doc__.split("Usage: ")[1])
