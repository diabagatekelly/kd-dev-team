#!/usr/bin/env python3
"""The `principles` way of building a step: what its builder calls, and nothing that judges how it worked.

One of the four arms the builder's texts are compared by (`steps/17-build/eval/README.md`, "The four arms"): its text is `principles-text.md`, and
the step is opened by the conductor (`conduct.py run SLICE --way principles`), never by its builder. The builder runs its tests as it likes; what
the script holds is the outcome. No `red` or `green`, no mark in any file.

    python3 -I principles.py test SLICE [TEST ...]     each test file (or those named) run alone by `test-one`, each run logged
    python3 -I principles.py check SLICE               `[[check]]`: the stack's check whole, every test file alone (logged), the design's import
                                                       rule and what the runs left running; refused on any of those. Reported, never refused:
                                                       the lines the step adds or changes that unit tests do not run, against the floor
                                                       (decision 141), and the new test files never seen failing or changed after their red, as
                                                       the log of runs shows them
    python3 -I principles.py exception SLICE KIND TARGET WHY...
                                                       `[[exception]]`: KIND `whole` (a file whose lines only the product whole reaches), `unseen`
                                                       (a test never seen failing), `changed` (a test changed after its red) or `check` (a check
                                                       held wrong for this code), TARGET the file, test or check, WHY eight words or more:
                                                       counted, in the step's record and the pull request's text
    python3 -I principles.py mutation SLICE            `[[mutation]]`: the audit on the step's changes as they stand, against its base, unit tests
                                                       only and the same map, printing what no test noticed; nothing recorded on the step
    python3 -I principles.py commit SLICE MESSAGE      `[[commit]]`: the step's commit, made where `check` passes, the trace holds, every line and
                                                       test `check` reports is mended or has its exception, and the outcome checks of the gate pass
                                                       (`OUTCOMES`); the product started and answering as at every commit

`[[gap]]` is the builder's script's (`builder.py gap SLICE ROW STAGE WORDS`), as in every way.

The trace (`[[trace]]`): `building/SLICE-NAME/trace.json`, written by the builder with its file tool, the rows of every step so far:

    {"rows": {"ROW": ["tests/renewal.test.js", "tests/unit/price.test.js::rounds to the penny"], ...}}

each test a file from the project's folder, or a file and a test's name after `::`. At the commit, every row of the step is there or waits on a gap,
each test file named is there and passed at the step's last check, and each row a person meets (one a state shows) names at least one integration
test (`builder.integration_tests`). The audit and the pull request read the rows' tests from it (`builder.trace_tests`).

Which of the gate's checks hold here, and why (the outcomes alone; `OUTCOMES`):
    kept: the tests and the stack's check pass (`check`); the design's import rule (`gate_imports`); no secret in the tree (`gate_secrets`); the
    plan's documents untouched (`gate_plan`); the entries proven (`gate_entries`); no check's settings loosened (`gate_loosened`); no made-up
    setting read with a default (`gate_defaults`); no example of the plan's pages held in the product's code (`gate_examples`); the README and
    `assumed.md` at the last step (`gate_handover`); nothing left running by the tests (`left_running`); the product starts and answers.
    dropped: a red and a green recorded for each test (`gate_tests`) and the marks that name a row (`gate_names`), which are the process's; a
    branch's test through the product (`gate_inner`) and a row's own test through the client (`gate_outer`), held here by the trace's integration
    test; the journeys' places (`gate_journeys`, `gate_journeys_placed`), the journeys' step's own; the fakes' marks (`gate_fakes`), a mark in a
    file; the share of comments (`gate_comments`), the stack's own linters' if anyone's; a file of the tests that nothing needs (`idle`), told by
    marks.

No model, no cost.
"""
import copy
import hashlib
import importlib.util
import io
import json
import pathlib
import re
import sys
import time

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = _load("builder", _HERE / "builder.py")
start, register, last, Refused = builder.start, builder.register, builder.last, builder.Refused

WAY = "principles"
LOG, TRACE = "test-runs.jsonl", "trace.json"
KINDS = ("whole", "unseen", "changed", "check")
OUTCOMES = ("gate_plan", "gate_secrets", "gate_entries", "gate_loosened", "gate_defaults", "gate_examples", "gate_handover")


def open_step(kept):
    number, held = builder.open_step(kept)
    if builder.way_of(held) != WAY:
        raise Refused(f"step {number} is not built the principles way: its builder's own commands are `builder.py`'s")
    return number, held


def test_files(read, machine, kept):
    """Every test file of the project (among the tests, its name saying test or spec), but the journeys."""
    at = builder.journeys_at(kept)
    return [path for path in builder.files(machine) if builder.among_tests(path) and builder.named_test(path) and not builder.no_code(read, path)
            and path.rsplit(".", 1)[-1].lower() in builder.CODE_KINDS and not (at and path.startswith(at + "/"))]


def digest(read, path):
    return hashlib.sha256((read["project"] / path).read_bytes()).hexdigest() if (read["project"] / path).is_file() else ""


def logged(read):
    path = read["made"] / LOG
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def run_tests(read, machine, kept, tests, out):
    """Each test file run alone by `test-one`, each run logged: {test: passed}."""
    found = {}
    with open(read["made"] / LOG, "a", encoding="utf-8", newline="\n") as log:
        for test in tests:
            code, said = machine.vm(builder.one_test(read, kept, test, proven=False), timeout=builder.WAIT)
            found[test] = code == 0
            log.write(json.dumps({"test": test, "passed": code == 0, "at": start.now(), "hash": digest(read, test)}) + "\n")
            print(f"- {test}: {'passed' if code == 0 else 'failed: ' + last(said)}", file=out)
    return found


def seen(read, held, tests):
    """({a test file the step adds: why it is reported}): one whose first run in the step passed was never seen failing; one changed after its first
    failing run was changed after its red. From the log of runs alone."""
    since, found = held.get("opened", ""), {}
    runs = [each for each in logged(read) if each.get("at", "") >= since]
    for test in tests:
        mine = [each for each in runs if each["test"] == test]
        if not mine:
            continue
        failed = next((each for each in mine if not each["passed"]), None)
        if mine[0]["passed"] and failed is None:
            found[test] = "never seen failing: its first run passed"
        elif failed is not None and any(each["hash"] != failed["hash"] for each in mine[mine.index(failed) + 1:]):
            found[test] = "changed after its red"
    return found


def excepted(held, kind, target):
    return any(each["kind"] == kind and each["target"] == target for each in held.get("exceptions", []))


def check(read, machine, kept, out, record=True):
    """(whether it holds, what it reports): the check, every test alone, the import rule, what was left running; reported, the floor and the tests."""
    number, held = open_step(kept)
    command = start.command_of(read, "check")
    machine.left = []
    code, said = machine.vm(command, timeout=builder.WAIT)
    print(f"`{command}`: " + ("passes" if code == 0 else f"fails: {last(said)}"), file=out)
    passed = run_tests(read, machine, kept, test_files(read, machine, kept), out)
    now = builder.tree(read, machine)
    moved = builder.changed(machine, held["base"], now)
    imports, _said = builder.gate_imports(read, machine, kept, number, held, moved, now)
    left = builder.left_running(machine)
    wrong = ([f"`{command}` fails"] if code != 0 else []) + [f"{test} fails" for test, ok in passed.items() if not ok] + imports + ([left] if left else [])
    floor, floor_said = builder.unit_lines(read, machine, kept, number, held, now)
    missed = [path for path in ((held.get("unit lines") or {}).get("missed") or {}) if not excepted(held, "whole", path)] if floor else []
    added = [path for path, how in moved.items() if how == "A" and path in passed]
    reported = seen(read, held, added)
    unseen = {test: why for test, why in reported.items() if not excepted(held, "unseen" if why.startswith("never") else "changed", test)}
    held["last check"] = {"at": start.now(), "holds": not wrong, "passed": passed, "missed": missed, "reported": reported}
    if record:
        register.save(read["register"], kept)
    for line in wrong:
        print(f"- NO: {line}", file=out)
    print(f"- reported: {floor_said or 'the floor of the lines unit tests run is not held here'}", file=out)
    for path in missed:
        print(f"- reported: {path} has lines no unit test runs: a test of the behaviour they hold, or `exception SLICE whole {path} WHY`", file=out)
    for test, why in unseen.items():
        print(f"- reported: {test} was {why}: `exception SLICE {'unseen' if why.startswith('never') else 'changed'} {test} WHY`, or seen failing", file=out)
    print("The check holds." if not wrong else "The check does not hold: what it says above is mended, then `check` again.", file=out)
    return not wrong, missed + list(unseen)


def trace_wrong(read, machine, kept, number, held, passed):
    """What does not hold of the trace for the step's rows, a line each."""
    path = read["made"] / TRACE
    try:
        rows = json.loads(path.read_text(encoding="utf-8")).get("rows") or {}
    except (OSError, ValueError, AttributeError):
        return [f"the trace ({start.made_in(read)}/{TRACE}) is not there or is not JSON: {{\"rows\": {{\"ROW\": [\"TEST\", ...]}}}}, each row of the step "
                "with the tests that prove it"]
    waits, wrong = builder.waiting(kept, number), []
    files = list(test_files(read, machine, kept))
    through = builder.integration_tests(read, machine, kept, read, builder.tree(read, machine), files)
    for row in held["rows"]:
        if row in waits:
            continue
        named = [each.split("::")[0] for each in rows.get(row) or []]
        if not named:
            wrong.append(f"{row} is in no row of the trace: the tests that prove it are named there, or the row waits on a `gap`")
            continue
        wrong += [f"{row} names {test}, which is no test file of the project" for test in named if test not in files]
        wrong += [f"{row} names {test}, which did not pass at the last check" for test in named if test in files and not passed.get(test)]
        meets = (register.row(kept, row) or {}).get("shown")
        if meets and not any(test in through for test in named):
            wrong.append(f"{row} is met by a person and its trace names no test through the product: one with {(start.client_of(read) or {}).get('pick', 'the client')}")
    return wrong


def commit(read, machine, kept, message, out):
    number, held = open_step(kept)
    builder.a_sentence(message, "what the step now does")
    start.keep_drawn(read, kept)
    holds, reported = check(read, machine, kept, out)
    if not holds:
        print("The commit is not made: the check does not hold.", file=out)
        return 1
    now = builder.tree(read, machine)
    moved = builder.changed(machine, held["base"], now)
    wrong = [*(f"{each} (reported by `check`, with no exception)" for each in reported),
             *trace_wrong(read, machine, kept, number, held, held["last check"]["passed"])]
    for name in OUTCOMES:
        wrong += getattr(builder, name)(read, machine, kept, number, held, moved, now)[0]
    if not wrong:
        problem = builder.start_again(read, machine, kept)
        wrong += [f"the product does not start as `start` says: {problem}"] if problem else []
    if wrong:
        print("\n".join(f"- NO: {each}" for each in wrong) + "\nThe commit is not made.", file=out)
        return 1
    made, said = builder.commit_of(read, machine, held["base"], now, message, "the step was opened")
    if made is None:
        print(f"- NO: {said}\nThe commit is not made.", file=out)
        return 1
    held.update(commit=made, at=start.now(), waits=builder.waiting(kept, number))
    register.save(read["register"], kept)
    start.write(read["made"] / "exists.md", start.exists(read, start.built(read, machine, "HEAD"))[0])
    print(f"Step {number} is committed: {made[:7]} {message.strip()}", file=out)
    return 0


def exception(read, machine, kept, kind, target, why, out):
    number, held = open_step(kept)
    if kind not in KINDS:
        raise Refused(f"'{kind}' is no kind of exception: one of {', '.join(KINDS)}")
    if kind == "whole":
        return builder.whole(read, machine, kept, target, why, out) or record(read, kept, held, number, kind, target, why, out)
    if len(why.split()) < builder.WHY_AT_LEAST:
        raise Refused(f"why is said in {builder.WHY_AT_LEAST} words or more")
    return record(read, kept, held, number, kind, target, why, out)


def record(read, kept, held, number, kind, target, why, out):
    held["exceptions"] = [each for each in held.get("exceptions", []) if (each["kind"], each["target"]) != (kind, target)] + \
        [{"kind": kind, "target": target, "why": why.strip(), "at": start.now()}]
    register.save(read["register"], kept)
    print(f"recorded in step {number}: {kind} {target}: {why.strip()}. Counted, and in the pull request's text.", file=out)
    return 0


def mutation(read, machine, kept, out):
    """The audit on the step's changes as they stand: a commit of the tree made apart (no branch moves), and the audit run on it under a step of its
    own name, so that the step's own record is not touched; what no test noticed printed."""
    number, held = open_step(kept)
    began = time.monotonic()
    code, made = machine.git("commit-tree", builder.tree(read, machine), "-p", held["base"], "-m", "the step as it stands, for its mutation")
    if code != 0:
        raise Refused(f"the step as it stands could not be laid as a commit ({last(made)})")
    trial = copy.deepcopy(kept)
    name = f"{number}-as-it-stands"
    trial["steps"][name] = {**copy.deepcopy(held), "commit": made.strip()}
    said = io.StringIO()
    builder.audit(read, machine, trial, name, said)
    print(said.getvalue().rstrip(), file=out)
    print(f"The mutation of step {number} as it stands took {time.monotonic() - began:.0f} seconds. What no test noticed is a question about the tests.", file=out)
    return 0


COMMANDS = {"test": 2, "check": 2, "exception": 5, "mutation": 2, "commit": 3}


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], arguments[2:]
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        if machine.where() != "inside":
            raise Refused(start.INSIDE_ONLY)
        kept = register.load(read["register"])
        if kept is None:
            raise Refused("the build has not started: there is no register yet")
        machine.environ = {**machine.environ, builder.REGISTER_AT: str(read["register"])}
        with builder.settings_given(machine, kept):
            if command == "test":
                open_step(kept)
                passed = run_tests(read, machine, kept, rest or test_files(read, machine, kept), out)
                return 0 if all(passed.values()) else 1
            if command == "check":
                return 0 if check(read, machine, kept, out)[0] else 1
            if command == "exception":
                return exception(read, machine, kept, rest[0], rest[1], " ".join(rest[2:]), out)
            if command == "mutation":
                return mutation(read, machine, kept, out)
            return commit(read, machine, kept, " ".join(rest), out)
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
