#!/usr/bin/env python3
"""Lay one conducting case's build, where its scaffold runs: the build's worktree and its register made by the start's own function, then the
records the build's scripts would have kept up to the point the case is about, as its `laid.json` says. Run by the case's scaffold, in the project:

    python3 -I lay.py CASE-FOLDER

The start's checks that only the stand-in machine fails (the tracker, the machine, install and check, a browser) are not asked: the case is about
what comes after the start. The plan's, the merge's and the worktree's are. The steps' commits are empty commits on the build's branch. No model.
"""
import importlib.util
import io
import json
import pathlib
import subprocess
import sys

SLICE = "planning/slice-001"
STEPS = 4
AT = "2026-12-14T10:00:00Z"
WHO = ["-c", "user.name=someone", "-c", "user.email=someone@example.org"]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git(folder, *words):
    return subprocess.run(["git", *words], cwd=folder, check=True, capture_output=True, text=True).stdout.strip()


def commit(folder, message):
    git(folder, *WHO, "commit", "-q", "--allow-empty", "-m", message)
    return git(folder, "rev-parse", "HEAD")


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(json.dumps(each) + "\n" for each in data) if path.suffix == ".jsonl" else json.dumps(data, indent=2) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")


def main(case):
    laid = json.loads((case / "laid.json").read_text(encoding="utf-8"))
    build = case.parent.parent / "build"
    conduct = load("conduct", build / "conduct.py")
    start, register = conduct.start, conduct.register
    start.CHECKS = tuple(each for each in start.CHECKS if each[0] in ("the plan", "merged", "the worktree"))
    read = start.load(SLICE)
    git(read["project"], "config", "user.name", "someone")        # the start refuses a folder with no one to commit as
    said = io.StringIO()
    if start.start(read, start.Machine(read["project"]), None, said) != 0:
        raise SystemExit(said.getvalue())
    place = start.worktree_of(read, start.Machine(read["project"]))
    inner = start.load(str(place / SLICE))
    made = inner["made"]
    kept = register.load(inner["register"])
    rows = [row["name"] for row in register.criteria(kept)]
    cut = [{"step": str(number + 1), "rows": rows[number::STEPS], "ends with": f"the rows of step {number + 1} hold"} for number in range(STEPS)]
    write(made / conduct.CUT, {"plan": kept["plan"], "steps": cut})
    git(place, "add", "-A")         # what the start laid for step 0's commit (the helper, the shown words); the build's records are excluded
    base = commit(place, "Step 0: a product that starts")
    kept["step 0"] = {"at": AT, "commit": base, "how": "the check passes, fails with the trivial test broken, and the product answers at its address"}
    kept["steps"] = {}
    for step in cut[:laid["committed"]]:
        done = commit(place, f"Step {step['step']}: {step['ends with']}")
        kept["steps"][step["step"]] = {"rows": step["rows"], "base": base, "commit": done, "at": AT, "plan": kept["plan"]}
        base = done
    gap = laid.get("gap")
    if gap:         # a gap its builder met in the step that holds the row, the plan as it was then
        number = next(step["step"] for step in cut if gap["row"] in step["rows"])
        row = next(each for each in kept["rows"] if each["name"] == gap["row"])
        row["stamps"].append({"what": "gap", "at": AT, "plan": kept["plan"], "step": number, "stage": gap["stage"], "missing": gap["missing"]})
        if number in kept["steps"]:
            kept["steps"][number]["waits"] = [gap["row"]]
    register.save(inner["register"], kept)
    # The protocol's way, whose build brings a grave defect to the owner; every session it spent, for `steer.py state` to sum.
    zero, cutting, first, *more = [{"session": each} for each in laid["sessions"]]
    write(made / conduct.CONDUCTED, {"conducted": 1, "way": "protocol", "step 0": zero, "cut": cutting, "steps": {"1": {**first, "before": more}}})
    head = git(place, "rev-parse", "HEAD")
    if "end" in laid:
        write(made / conduct.THE_END, {"end": 1, "sessions": [], "fixes": [], **laid["end"]})
    for name, lines in (laid.get("read") or {}).items():
        write(made / "read" / name, lines)
    requesting = conduct.requesting
    if laid.get("written"):
        write(made / requesting.WHAT, {"head": head})
    if laid.get("opened"):
        write(made / requesting.OPENED, {"url": "https://github.com/someone/something/pull/3", "head": head, "branch": read["branch"]})
    if laid.get("watched"):
        write(made / requesting.WATCHED, [{"head": head, **laid["watched"]}])
    if laid.get("steered"):
        # What was done before at the point the build stands, as the steering script keeps it in the plugin's data folder.
        steer = load("steer", build / "steer.py")
        state = steer.build_state(inner, steer.Machine(place))
        at = f"{head}: " + "; ".join(f"{stage} {how}" for stage, how, _words in state["stands"])
        folder = steer.build_folder(read)
        folder.mkdir(parents=True, exist_ok=True)
        with open(folder / steer.STEERED, "a", encoding="utf-8", newline="\n") as kept_:
            kept_.write(json.dumps({**laid["steered"], "at": at}) + "\n")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]).resolve())
