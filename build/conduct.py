#!/usr/bin/env python3
"""The script that conducts a slice's build: the cut into steps checked and kept, then one builder after another, a step each.

    python3 -I conduct.py cut SLICE FILE                 check the cut a session wrote (FILE, below) and keep it as the build's: two to eight steps,
                                                         each naming the register's rows it holds, and every row in one step, never none or two
    python3 -I conduct.py run SLICE --command COMMAND [--audit]
                                                         for each step of the cut not yet committed, in order: start a builder session (COMMAND, a shell's
                                                         line, run in the project's folder), wait for it to end, and see that the step's gate committed it
                                                         as the cut says. With --audit, the audit is then run on that commit. Stops at the first thing it
                                                         cannot handle, and says it in plain words, for the owner's session
    python3 -I conduct.py fix SLICE FINDING... --command COMMAND [--audit]
                                                         the fix (stage 22): one fixer session (COMMAND, handed the next step's number and the FINDINGs
                                                         as `KD_STEP` and `KD_ROWS`), which opens that step with `builder.py step SLICE N --fix
                                                         FINDING ...`; its gate's result checked as a step's is, the step a fix holding the FINDINGs;
                                                         with --audit, the audit then run on its commit, as on any step's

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


def conducted(read, machine, step, command, said, audited, out):
    """One session for one step, its gate's result checked, and the audit run on its commit where it is asked for: (the register as the session left it,
    why the build stops, or '' where it goes on). What was done is kept in `said`."""
    environ = {**machine.environ, "KD_SLICE": start.relative(read, read["folder"]), "KD_STEP": step["step"], "KD_ROWS": "\n".join(step["rows"]),
               builder.REGISTER_AT: str(read["register"])}
    code, seconds = session(command, read["project"], environ)
    said.update(ended=start.now(), session={"ended": code, "seconds": seconds})
    try:
        kept = register.load(read["register"])
    except register.Unreadable as error:
        return None, f"the register is not as the builder's script wrote it ({error}): what the session did cannot be read"
    wrong = as_committed(read, machine, kept, step)
    held = kept.get("steps", {}).get(step["step"])
    if held and step.get("fix") and builder.way_of(held) != "fix":
        wrong.append(f"step {step['step']} was opened as no fix: a fix is opened with `builder.py step SLICE {step['step']} --fix FINDING ...`")
    said["gate"] = {"holds": not wrong, "wrong": wrong}
    if wrong:
        return kept, "the gate's result is not as " + ("the fix asks" if step.get("fix") else "the cut says") + ":\n" + "\n".join(f"- {each}" for each in wrong)
    said["gate"].update(commit=held["commit"], waits=held.get("waits", []))
    print(f"- the gate committed step {step['step']} at {held['commit'][:7]}" + (f"; waiting on a gap: {', '.join(held['waits'])}" if held.get("waits") else ""), file=out)
    if audited:
        try:
            builder.audit(read, machine, kept, step["step"], out)
        except Refused as error:
            said["audit"] = {"refused": str(error)}
            return kept, f"the audit of its commit could not be run: {error}"
        findings = json.loads(builder.audit_file(read, step["step"]).read_text(encoding="utf-8"))["findings"]
        said["audit"] = {"findings": len(findings), "kept in": start.relative(read, builder.audit_file(read, step["step"]))}
    return kept, ""


def fix(read, machine, kept, findings, command, out, audited=False):
    """One fixer session for the findings that go to the fix (stage 22): the next step, opened by the session with `builder.py step SLICE N --fix
    FINDING ...`, checked as a step's gate is, and audited on its commit where it is asked for, as any step is."""
    if not command.strip():
        raise Refused("no fixer session is named: fix SLICE FINDING ... --command COMMAND, COMMAND the shell's line that starts one")
    wrong = [name for name in findings if not builder.FINDING.fullmatch(name)]
    if wrong or not findings:
        raise Refused(f"{', '.join(wrong) or 'no finding'} is not a confirmed finding's name: its reader's file's name, a colon and its line (`fix SLICE cold-1:3 --command ...`)")
    steps = kept.get("steps") or {}
    open_ = [number for number, held in steps.items() if not held.get("commit")]
    if open_:
        raise Refused(f"step {open_[0]} is open and not committed: its gate comes first, then the fix")
    number = str(max(map(int, steps or {"0": None})) + 1)
    path = read["made"] / CONDUCTED
    record = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {"conducted": 1, "steps": {}}
    said = record["steps"][number] = {"rows": list(findings), "fix": True, "began": start.now()}
    print(f"step {number}, a fix ({', '.join(findings)}): a fixer session is started", file=out)
    _kept, why = conducted(read, machine, {"step": number, "rows": list(findings), "fix": True}, command, said, audited, out)
    keep(read, record)
    if why:
        print(f"The fix stops at step {number}: {why}", file=out)
        return 1
    print(f"The fix is committed{' and audited' if audited else ''}: step {number}.", file=out)
    return 0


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
        said = record["steps"][step["step"]] = {"rows": step["rows"], "began": start.now()}
        print(f"step {step['step']} ({', '.join(step['rows'])}): a builder session is started", file=out)
        kept, wrong = conducted(read, machine, step, command, said, audited, out)
        if wrong:
            return stop(wrong)
        held = kept["steps"][step["step"]]
        keep(read, record)
        if held.get("waits"):
            return stop(f"{', '.join(held['waits'])} waits on a gap, which goes to its planning stage; once it is settled there, the register is made again, "
                        "the cut made again, and `run` called again")
    keep(read, record)
    print(f"Every step of the cut is committed{' and audited' if audited else ''}: {len(steps)} steps.", file=out)
    return 0


COMMANDS = {"cut": 3, "run": 2, "fix": 5}


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    findings = rest[:rest.index("--command")] if command == "fix" and "--command" in rest else []
    if command == "fix":
        rest = rest[len(findings):]
    if (command in ("run", "fix") and (rest[:1] != ["--command"] or len(rest) < 2 or rest[2:] not in ([], ["--audit"]))) or (command == "fix" and not findings):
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
        if command == "fix":
            return fix(read, machine, kept, findings, rest[1], out, audited=rest[2:] == ["--audit"])
        return run(read, machine, kept, rest[1], out, audited=rest[2:] == ["--audit"])
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
