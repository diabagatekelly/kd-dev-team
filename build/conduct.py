#!/usr/bin/env python3
"""The script that conducts a slice's build: the cut into steps checked and kept, then one builder after another, a step each.

    python3 -I conduct.py cut SLICE FILE                 check the cut a session wrote (FILE, below) and keep it as the build's: two to eight steps,
                                                         each naming the register's rows it holds, and every row in one step, never none or two
    python3 -I conduct.py run SLICE --command COMMAND [--audit]
                                                         for each step of the cut not yet committed, in order: start a builder session (COMMAND, a shell's
                                                         line, run in the project's folder), wait for it to end, and see that the step's gate committed it
                                                         as the cut says. With --audit, the audit is then run on that commit. Stops at the first thing it
                                                         cannot handle, and says it in plain words, for the owner's session

SLICE is the slice's folder, for example planning/slice-001.

FILE, the cut, as one session writes it along the design's parts (`design/build-phase.md`, section 4), in JSON:

    {"steps": [{"rows": ["ROW", ...], "ends with": "what runs at the end of the step, in a line"}, ...]}

The steps are numbered from 1 in the order given; step 0 is the start's. A row is named as the register names it.

The builder session is started by one seam, `session`: COMMAND, with what the step is in its environment (`KD_SLICE`, `KD_STEP`, `KD_ROWS`, a
row a line, and `KD_REGISTER`). What COMMAND is (the builder's text, its model, its ceilings) is not this script's: the text is written at step 8
of the order of work, and until then COMMAND is a stand-in or the pilot's runner. This script reads nothing a session says: what a step did is
read from the register the builder's script keeps, and from git.

After each session, the gate's result is checked: the step is opened with the rows the cut gives it, committed, the branch at its commit, and
nothing left in no commit. The audit (`builder.py audit SLICE N`) is run on the commit only where --audit asks (`DECISIONS.md`, 99: it took most
of a step's minutes): its findings are kept in the step's record in the build's folder and go to the lane findings go to; they stop nothing. A step that leaves a row waiting on a gap stops the build there: the gap goes
to its planning stage, the plan is drawn again, and the register made again, before `run` is called again.

What it keeps, in `building/SLICE-NAME/` and in no commit: `cut.json`, the cut as checked, and `conducted.json`, each step's session, the gate's
result as checked, and, where the audit was asked for, its findings counted.

Not held by this script, and said: that the cut follows the design's parts and that each step ends in something that runs (a session's judgement,
read by no script); how a row that waited on a gap finds its later step once the plan is drawn again (the cut is made again then, by hand);
a ceiling on a session's minutes or money (the command's own).

No model, no cost: COMMAND is whatever is given.
"""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import time

_HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("builder", _HERE / "builder.py")
builder = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(builder)
start, register, last = builder.start, builder.register, builder.last

CUT, CONDUCTED = "cut.json", "conducted.json"
FEWEST, MOST = 2, 8          # steps a slice is cut into
Refused = builder.Refused


def cut(read, kept, path, out):
    """The cut a session wrote, checked against the register, and kept as the build's."""
    try:
        given = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise Refused(f"the cut cannot be read as JSON ({error}): it is written as {{\"steps\": [{{\"rows\": [\"ROW\", ...], \"ends with\": \"...\"}}, ...]}}") from None
    steps = given.get("steps") if isinstance(given, dict) else None
    if not isinstance(steps, list) or not all(isinstance(each, dict) and isinstance(each.get("rows"), list) and each["rows"] for each in steps):
        raise Refused("the cut is a list of steps under \"steps\", each with the rows it holds under \"rows\", at least one: {\"steps\": [{\"rows\": [\"ROW\", ...], \"ends with\": \"...\"}, ...]}")
    names = [row["name"] for row in register.criteria(kept)]
    wrong = []
    if not FEWEST <= len(steps) <= MOST:
        wrong.append(f"the cut has {len(steps)} steps: a slice is cut into {FEWEST} to {MOST}, along the design's parts")
    held = {}
    for number, each in enumerate(steps, 1):
        if not str(each.get("ends with", "")).strip():
            wrong.append(f"step {number} does not say what runs at its end (\"ends with\"): each step ends in something that runs")
        for row in each["rows"]:
            if row not in names:
                wrong.append(f"step {number} names {row}, which is no row of the register")
            held.setdefault(row, []).append(number)
    wrong += [f"{row} is in steps {', '.join(map(str, at))}: a row is in one step" for row, at in held.items() if len(at) > 1]
    wrong += [f"{row} is in no step: every row of the register is in one" for row in names if row not in held]
    if wrong:
        print("\n".join(f"- NO: {each}" for each in wrong), file=out)
        print("The cut is refused: nothing is kept. It is written again, each line above put right.", file=out)
        return 1
    kept_cut = {"cut": 1, "plan": kept["plan"], "at": start.now(),
                "steps": [{"step": str(number), "rows": list(dict.fromkeys(each["rows"])), "ends with": each["ends with"].strip()} for number, each in enumerate(steps, 1)]}
    start.write(read["made"] / CUT, json.dumps(kept_cut, indent=2, ensure_ascii=False) + "\n")
    for each in kept_cut["steps"]:
        print(f"- step {each['step']}: {', '.join(each['rows'])}; it ends with: {each['ends with']}", file=out)
    print(f"The cut is kept: {len(steps)} steps, every one of the register's {len(names)} rows in one.", file=out)
    return 0


def the_cut(read, kept):
    path = read["made"] / CUT
    try:
        held = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        raise Refused("there is no cut yet: the slice is cut into steps first (`conduct.py cut SLICE FILE`)") from None
    if held.get("plan") != kept["plan"]:
        raise Refused("the plan was drawn again after the cut was made: the cut is made again first (`conduct.py cut SLICE FILE`), its rows as the register names them now")
    return held["steps"]


def session(command, project, environ):
    """The seam: one builder session, started and waited for. (how it ended, its seconds). The unit tests put a stand-in here."""
    began = time.monotonic()
    done = subprocess.run(command, shell=True, cwd=project, env=environ, stdin=subprocess.DEVNULL)
    return done.returncode, round(time.monotonic() - began, 1)


def as_committed(read, machine, kept, step):
    """What is wrong with the gate's result for a step of the cut, a line each: none where the step is opened with the cut's rows, committed by the
    gate, the branch at that commit, and nothing left in no commit."""
    held = kept.get("steps", {}).get(step["step"])
    if not held:
        return [f"step {step['step']} was never opened: the session ended before `builder.py step`"]
    wrong = []
    if sorted(held["rows"]) != sorted(step["rows"]):
        wrong.append(f"step {step['step']} was opened with {', '.join(held['rows'])}, and the cut gives it {', '.join(step['rows'])}")
    if not held.get("commit"):
        wrong.append(f"step {step['step']} is not committed: its gate made no commit before the session ended")
        return wrong
    head = machine.git("rev-parse", "HEAD")[1].strip()
    if head != held["commit"]:
        wrong.append(f"the branch is at {head[:7]}, and the gate committed step {step['step']} at {held['commit'][:7]}: something was committed or moved after the gate")
    loose = builder.not_committed(read, machine, kept)
    if loose:
        wrong.append(f"{len(loose)} files are changed and in no commit after the step's gate (the first: {loose[0][3:]})")
    return wrong


def keep(read, record):
    start.write(read["made"] / CONDUCTED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")


def run(read, machine, kept, command, out, audited=False):
    if not command.strip():
        raise Refused("no builder session is named: run SLICE --command COMMAND, COMMAND the shell's line that starts one")
    if not kept["step 0"].get("commit"):
        raise Refused("step 0 is not committed: the start's `step0` proves it and the builder's `gate` commits it, before any step is built")
    steps = the_cut(read, kept)
    path = read["made"] / CONDUCTED
    record = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"conducted": 1, "steps": {}}
    stop = lambda words: (print(f"The build stops at step {step['step']}: {words}", file=out), keep(read, record), 1)[2]   # noqa: E731
    for step in steps:
        held = kept.get("steps", {}).get(step["step"])
        if held and held.get("commit"):
            continue
        environ = {**machine.environ, "KD_SLICE": start.relative(read, read["folder"]), "KD_STEP": step["step"], "KD_ROWS": "\n".join(step["rows"]),
                   builder.REGISTER_AT: str(read["register"])}
        said = record["steps"][step["step"]] = {"rows": step["rows"], "began": start.now()}
        print(f"step {step['step']} ({', '.join(step['rows'])}): a builder session is started", file=out)
        code, seconds = session(command, read["project"], environ)
        said.update(ended=start.now(), session={"ended": code, "seconds": seconds})
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            return stop(f"the register is not as the builder's script wrote it ({error}): what the session did cannot be read")
        wrong = as_committed(read, machine, kept, step)
        said["gate"] = {"holds": not wrong, "wrong": wrong}
        if wrong:
            return stop("the gate's result is not as the cut says:\n" + "\n".join(f"- {each}" for each in wrong))
        held = kept["steps"][step["step"]]
        said["gate"].update(commit=held["commit"], waits=held.get("waits", []))
        print(f"- the gate committed step {step['step']} at {held['commit'][:7]}" + (f"; waiting on a gap: {', '.join(held['waits'])}" if held.get("waits") else ""), file=out)
        if audited:
            try:
                builder.audit(read, machine, kept, step["step"], out)
            except Refused as error:
                said["audit"] = {"refused": str(error)}
                return stop(f"the audit of its commit could not be run: {error}")
            findings = json.loads(builder.audit_file(read, step["step"]).read_text(encoding="utf-8"))["findings"]
            said["audit"] = {"findings": len(findings), "kept in": start.relative(read, builder.audit_file(read, step["step"]))}
        keep(read, record)
        if held.get("waits"):
            return stop(f"{', '.join(held['waits'])} waits on a gap, which goes to its planning stage; once it is settled there, the register is made again, "
                        "the cut made again, and `run` called again")
    keep(read, record)
    print(f"Every step of the cut is committed{' and audited' if audited else ''}: {len(steps)} steps.", file=out)
    return 0


COMMANDS = {"cut": 3, "run": 2}


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    if command == "run" and (rest[:1] != ["--command"] or len(rest) < 2 or rest[2:] not in ([], ["--audit"])):
        print(__doc__, file=out)
        return 2
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        if machine.where() != "inside":
            raise Refused(start.INSIDE_ONLY)
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            raise Refused(str(error)) from None
        if kept is None:
            raise Refused(f"the build of {read['folder'].name} has not started: there is no register yet. The start's `start` command makes it")
        if start.state(read, kept).startswith("stale"):
            raise Refused("the plan changed after the register was made: the register is made again first, with the start's `register` command")
        machine.environ = {**machine.environ, builder.REGISTER_AT: str(read["register"])}
        if command == "cut":
            return cut(read, kept, rest[0], out)
        return run(read, machine, kept, rest[1], out, audited=rest[2:] == ["--audit"])
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
