#!/usr/bin/env python3
"""The `principles` way of building a step: what its builder calls, and nothing that judges how it worked.

One of the four arms the builder's texts are compared by (`steps/17-build/eval/README.md`, "The four arms"): its text is `principles-text.md`, and
the step is opened by the conductor (`conduct.py run SLICE --way principles`), never by its builder. The builder runs its tests as it likes; what
the script holds is the outcome. No `red` or `green`, no mark in any file.

    python3 -I principles.py test SLICE [TEST ...]     each test file (or those named) run alone by `test-one`, each run logged
    python3 -I principles.py test SLICE --before [TEST ...]
                                                       the same on the code as it was when the step was opened (its base laid out alone, the
                                                       tests as they are now): a test failing there was seen failing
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
                                                       (`OUTCOMES`); the product started and answering as at every commit; where
                                                       the stack's drawing changed since step 0 was proven, step 0's proofs made
                                                       again first (`builder.step0_again`)

    python3 -I principles.py gap SLICE ROW STAGE QUESTION [FILE ...]
                                                       `[[gap]]`: what the plan does not say that ROW needs, asked of the plan's planner, which answers
                                                       it in the plan at once while this waits (`planner.py`), never a stop; STAGE names whose question
                                                       it is, FILE what the builder points at; one of research is first sent to the kept pages, once

The trace (`[[trace]]`): `building/SLICE-NAME/trace.json`, written by the builder with its file tool, the rows of every step so far:

    {"rows": {"ROW": ["tests/renewal.test.js", "tests/unit/price.test.js::rounds to the penny"], ...}}

each test a file from the project's folder, or a file and a test's name after `::`. At the commit, every row of the step is there or waits on a gap,
each test file named is there and passed at the step's last check, and each criterion of the slice's own document (`from: the slice`) names at least
one integration test (`builder.integration_tests`); a row an answer adds is proved at the cheapest level that reaches it. The audit and the pull request read the rows' tests from it (`builder.trace_tests`).
A mend of the end's own checks (`mend-N:K`, `builder.is_mend`) is held by the check that said no, which the end runs again after the commit: the
trace names no test for it.

The journeys (`journeys_run`): in the journeys' step every journey, and in a fix step each journey file it changes, run alone by `journey-one`; each
row the file names as a step has, in the trace that run wrote, a step whose title opens with the row's name and a colon and a frame (at or before its
end, or else the first after), or `check` says which file, row and title (met in a real build, 2026-12-21: a step named `A3: ${said}` was first found framed by nothing at the
slice's end).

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
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = _load("builder", _HERE / "builder.py")
sessions = _load("sessions", _HERE / "sessions.py")
planner = _load("planner", _HERE / "planner.py")
start, register, last, Refused = builder.start, builder.register, builder.last, builder.Refused

WAY = "principles"
LOG, TRACE = "test-runs.jsonl", "trace.json"
KINDS = ("whole", "unseen", "changed", "check")
OUTCOMES = ("gate_plan", "gate_secrets", "gate_entries", "gate_loosened", "gate_defaults", "gate_examples", "gate_handover")


def open_step(kept):
    number, held = builder.open_step(kept)
    if not builder.principled(held):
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


def run_tests(read, machine, kept, tests, out, at=None):
    """Each test file run alone by `test-one`, each run logged: {test: passed}. With `at`, run in that folder (the step's base laid out, its tests as
    they are now): a run there that fails is the test seen failing on the code as it was."""
    found = {}
    with open(read["made"] / LOG, "a", encoding="utf-8", newline="\n") as log:
        for test in tests:
            code, said = machine.vm(builder.one_test(read, kept, test, proven=False), timeout=builder.WAIT, **({"at": at} if at else {}))
            found[test] = code == 0
            log.write(json.dumps({"test": test, "passed": code == 0, "at": start.now(), "hash": digest(read, test), **({"before": True} if at else {})}) + "\n")
            print(f"- {test}: {'passed' if code == 0 else 'failed: ' + last(said)}", file=out)
    return found


def before(read, machine, kept, held, tests, out):
    """Each test run on the code as it was when the step was opened: the step's base laid out alone, the tests as they are now copied in, the
    install's folder borrowed from the project; logged as any run, so that a test that fails there was seen failing."""
    with tempfile.TemporaryDirectory(prefix="kd-before-") as folder:
        copy = pathlib.Path(folder) / "copy"
        code, said = machine.git("worktree", "add", "--detach", str(copy), held["base"])
        if code != 0:
            raise Refused(f"the step's base could not be laid out ({last(said)})")
        try:
            for path in builder.files(machine):
                if builder.among_tests(path):
                    (copy / path).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(read["project"] / path, copy / path)
            installed = start.installed_folder(read)
            if installed and (read["project"] / installed).is_dir() and not (copy / installed).exists():
                (copy / installed).symlink_to(read["project"] / installed, target_is_directory=True)
            return run_tests(read, machine, kept, tests, out, at=copy)
        finally:
            machine.git("worktree", "remove", "--force", str(copy))
            machine.git("worktree", "prune")


def settings_wrong(kept):
    """What can be checked by script of the `settings` entry, where a build has one (the outside tests' names of an outside system's settings): the
    form, names a comma between; and no name the register's `made-up-settings` gives the product's own port or data folder. Which names are an
    outside system's the plan does not say (they are the build's own to choose), so no more is checked. Met in the four arms' pass 4: `PORT,DATA_DIR`."""
    value = ((kept["entries"].get("settings") or {}).get("value") or "").strip()
    if not value:
        return []
    names = [each.strip() for each in value.split(",")]
    if not all(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", each) for each in names):
        return [f"the register's `settings` is `{value}`: the names of settings, a comma between and nothing else (as `PAYRIGHT_URL,PAYRIGHT_SECRET_KEY`)"]
    given = start.made_up_settings(kept) or {}
    port = str(urllib.parse.urlsplit((kept["entries"].get("address") or {}).get("value", "")).port or "")
    data = ((kept["entries"].get("data") or {}).get("value") or "").strip().strip("/")
    own = [name for name in names if name in given and ((port and given[name].strip() == port) or (data and given[name].strip().strip("/") == data))]
    return [f"the register's `settings` names {', '.join(own)}, which `made-up-settings` gives the product's own port or data folder: `settings` is "
            f"{(kept['entries']['settings'].get('holds') or 'the names of an outside system settings').rstrip('.')}"] if own else []


def owed(kept):
    """[(an entry of the register still owed, what it is for)]: each one with no value yet, but the build's own `load` where no page is built."""
    return [(name, entry.get("holds", "")) for name, entry in (kept.get("entries") or {}).items() if not entry.get("value") and name != "load"]


def free_port():
    with socket.socket() as held:
        held.bind(("127.0.0.1", 0))
        return held.getsockname()[1]


def started_elsewhere(read, machine, kept):
    """'' where the product, started by `start` with the port and the data folder the system gives (the settings of `made-up-settings` that hold
    the address's port and the `data` entry's folder), answers there; else what failed, in plain words. A product that fixes its port or its data
    folder in its source cannot be started twice, nor its tests run side by side."""
    given = start.made_up_settings(kept) or {}
    address = (kept["entries"].get("address") or {}).get("value", "")
    port = str(urllib.parse.urlsplit(address).port or "")
    data = (kept["entries"].get("data") or {}).get("value", "").strip().strip("/")
    port_name = next((name for name, value in given.items() if value == port), None)
    data_name = next((name for name, value in given.items() if data and value.strip().strip("/") == data), None)
    if not port:
        return "the register's `address` names no port, so the product cannot be asked at another"
    if port_name is None:
        return (f"no setting of `made-up-settings` holds the address's port ({port}): the product fixes its port in its source, and cannot be started at "
                "another port the system gives. A setting it reads its port from, written there with that value, lets it")
    if data and data_name is None:
        return (f"no setting of `made-up-settings` holds the `data` folder ({data}): the product fixes where it keeps what it is given, and two of it would "
                "share one. A setting it reads that folder from, written there with that value, lets it")
    other = free_port()
    with tempfile.TemporaryDirectory(prefix="kd-data-") as folder:
        environ = machine.environ
        machine.environ = start.product_environ(environ, {**given, port_name: str(other), **({data_name: folder} if data_name else {})})[0]
        try:
            process = machine.begin(kept["entries"]["start"]["value"])
        finally:
            machine.environ = environ
        answered = machine.answers(process, f"http://127.0.0.1:{other}/")
        machine.end(process)
    if not answered:
        return (f"started with {port_name}={other}" + (f" and {data_name} a new folder" if data_name else "") + f", the product did not answer at "
                f"http://127.0.0.1:{other}: it reads its port, or its data folder, from somewhere else than those settings")
    return ""


def seen(read, held, tests):
    """({a test file the step adds: why it is reported}): one whose first run in the step passed was never seen failing; one changed after its first
    failing run was changed after its red. From the log of runs alone."""
    since, found = held.get("opened", ""), {}
    runs = [each for each in logged(read) if each.get("at", "") >= since]
    for test in tests:
        mine = [each for each in runs if each["test"] == test]
        if not mine or any(not each["passed"] and each.get("before") for each in mine):
            continue        # failing on the code as it was is seen failing
        failed = next((each for each in mine if not each["passed"]), None)
        if mine[0]["passed"] and failed is None:
            found[test] = "never seen failing: its first run passed"
        elif failed is not None and any(each["hash"] != failed["hash"] for each in mine[mine.index(failed) + 1:]):
            found[test] = "changed after its red"
    return found


def entry_points(read, machine, kept, now):
    """{each entry point of the product: why the script leaves its lines to the product whole}: the file the register's `start` runs, the serving
    module it loads (it opens the port) and the composition root (it makes the product whole of its parts), as `builder.wiring` reads them."""
    product = builder.among_tests_at(machine, read, now, tests=False)
    begun, wired = builder.wiring(read, kept, product)
    found = {begun: "the file the register's `start` runs"} if begun else {}
    found.update({path: "the serving module: it opens the port" if opens else "the composition root: it makes the product whole of its parts"
                  for path, opens in wired.items()})
    return found


def counted(held):
    """{a kind of exception: how many} the step holds: those written (`exception`) and the entry points the script leaves to the product whole."""
    found = {}
    for each in held.get("exceptions", []):
        found[each["kind"]] = found.get(each["kind"], 0) + 1
    points = len((held.get("unit lines") or {}).get("entry points") or [])
    return {**found, **({"entry points": points} if points else {})}


def floor_wrong(held, missed):
    """The commit's refusal of a step under the floor of the lines unit tests run, in one line: the figure, the files, the two honest ways out."""
    lines = held.get("unit lines") or {}
    run, of, floor = lines.get("run", 0), lines.get("of", 0), lines.get("floor", builder.UNIT_FLOOR)
    share = 100.0 * run / of if of else 100.0
    files = ", ".join(f"{path} ({(lines.get('missed') or {}).get(path, 0)} lines)" for path in missed)
    return (f"unit tests run {run} of the {of} lines of the product's code the step adds or changes ({share:.0f}%), under the floor of {floor:g}%; the "
            f"lines no unit test runs are in {files}. Two honest ways out: a direct unit test of the behaviour those lines hold, seen failing first, that "
            "imports the code and starts nothing; or, where only the product whole reaches them, `principles.py exception SLICE whole FILE WHY`")


def journeys_run(read, machine, kept, held, moved=None):
    """The journeys step's outcome, by script (the owner's choice of 2026-12-19: no red asked of a journey): every journey `.kd/journeys.json` draws
    has its file and every row a state shows is a named step of one (`builder.gate_journeys`), and each journey file, run alone by `journey-one` with
    the made-up settings, passes and leaves its video and its trace, and that trace holds a frame of each row the file names as a step (`unframed`).
    In a fix step, the journey files it changes (`moved`) are run and held so too, and nothing else of the journeys. [what does not hold, a line each];
    each run kept in the step's record."""
    if builder.way_of(held) == "journeys":
        now = builder.tree(read, machine)
        wrong = builder.gate_journeys(read, machine, kept, open_step(kept)[0], held, builder.changed(machine, held["base"], now), now)[0]
        only = None
    elif builder.way_of(held) == "fix" and moved:
        wrong, only = [], set(moved)
    else:
        return []
    value = (kept["entries"].get(start.JOURNEY_ONE) or {}).get("value", "")
    names = list(builder.drawn_journeys(read)) if only is None or (read["project"] / start.JOURNEYS).is_file() else []
    files = {path: text for path, text in sorted(builder.journey_files(read, machine, kept).items()) if only is None or path in only}
    if only is not None and not files:
        return []
    if "{file}" not in value or "{out}" not in value:
        return wrong + [f"the register's `{start.JOURNEY_ONE}` does not run one journey with its video and trace ({{file}} and {{out}}): step 0 writes and proves it"]
    rows = [row["name"] for row in register.criteria(kept)]
    runs, environ = {}, machine.environ
    machine.environ = {**environ, **(start.made_up_settings(kept) or {})}
    try:
        for path, text in files.items():
            name = next((mark["row"] for mark in builder.marks(text, names) if mark["kind"] == "journey"), None) if names else None
            if name is None and only is None:
                continue
            name = name or path
            with tempfile.TemporaryDirectory(prefix="kd-journey-") as folder:
                code, said = machine.vm(builder.placed(value, path, folder), timeout=builder.WAIT)
                videos, traces = start.journeys.recorded(folder)
                unframed_ = unframed(path, text, rows, traces[0]) if code == 0 and traces else []
            runs[name] = {"file": path, "passed": code == 0, "video": bool(videos), "trace": bool(traces), "at": start.now()}
            if code != 0:
                wrong.append(f"the journey {name} ({path}) fails run alone by `{start.JOURNEY_ONE}`: {last(said)}")
            elif not videos or not traces:
                wrong.append(f"the journey {name} ({path}) passes and leaves no " + " and no ".join(each for each, there in (("video", videos), ("trace", traces)) if not there)
                             + ": the journey tool's settings record both, as step 0 left them")
            wrong += unframed_
    finally:
        machine.environ = environ
    held["journeys run"] = {**(held.get("journeys run") or {}), **runs} if only is not None else runs
    return wrong


def unframed(path, text, rows, trace_path):
    """Each row a journey file names as a step whose trace, as this run of it wrote it, holds no frame of that step, a line each, naming the file, the
    row and what was looked for: read here from the trace the step's own run left, so that the step's builder mends it, never first at the slice's end
    (met in a real build, 2026-12-21: a step named `A3: ${said}` was found by no frame at the end, and nothing could mend it there)."""
    try:
        trace = start.journeys.read_trace(trace_path)
    except ValueError as error:
        return [f"the trace of {path}'s run cannot be read ({error}): the end takes each row's frame from it"]
    wrong = []
    for row, title in start.journeys.step_marks(text, rows):
        step = start.journeys.step_of(trace, row)
        if step is None:
            wrong.append(f"{path} names {row}'s step `{title}`, and the trace of its run holds no step whose title opens with `{row}:` ("
                         + (f"its steps: {', '.join(each['title'][:60] for each in trace['steps'][:4])}" if trace["steps"] else "it holds no step")
                         + f"): the step is named with its row's name and a colon at the front, as it runs (`test.step('{row}: what she sees', ...)`), so "
                         "that the end finds its frame")
        elif not start.journeys.is_jpeg(start.journeys.frame_of(trace, row)):
            wrong.append(f"{path} names {row}'s step, and the trace of its run holds the step `{step['title'][:80]}` and no frame of the page: "
                         "the page is shown while the step runs, so that the end finds its frame")
    return wrong


def browsing(read, kept, moved):
    """Each test file the step adds that drives a browser outside the journeys' folder, a line each (the owner's word for 0.1.30, met in their build on
    0.1.27: 24 of 60 test files drove a browser inside the one shuffled, parallel run of the fast tests). A browser's test is a journey, or a screen's
    own test where its row is about what the screen does, and runs by the journeys' command, apart from the fast tests; one added before is left."""
    at = ((kept["entries"].get(start.JOURNEYS_AT) or {}).get("value") or "").strip().strip("/")
    found = []
    for path, how in sorted(moved.items()):
        if how != "A" or not builder.among_tests(path) or (at and (path + "/").startswith(at + "/")):
            continue
        try:
            text = (read["project"] / path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        hit = builder.DRIVERS.search(text)
        if hit:
            found.append(f"{path} drives a browser (it names {hit.group(0)}): a test that drives a browser is a journey, or a screen's own test, and is "
                         f"written where the journeys are ({at + '/' if at else 'none here: the stack picks no journey tool'}), run by their command apart "
                         "from the fast tests; what the page's code does is tested directly, and a row through the product with the stack's client")
    return found


def fixed_here(read, moved):
    """Each port a test file or helper the step added or changed fixes (`sessions.fixed_ports`, as the end's `ports` check reads them), a line each:
    met in the four arms' pass 3, both builds' helpers started the product at a fixed port, and the end's rooms then found `npm test` failing there."""
    return [f"{path}:{line} fixes " + (f"the {port}" if isinstance(port, int) else port) + " port: a test that starts or reaches the product takes its port from the "
            "system (port 0, or a free one it asks for), as tests run side by side, and the end's readers run them in rooms side by side, meet at one "
            "fixed port and fail" for path, line, port in sessions.fixed_ports(read["project"]) if moved.get(path)]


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
    elsewhere = started_elsewhere(read, machine, kept) if kept["entries"].get("start", {}).get("value") else ""
    wrong += [f"the product cannot be started elsewhere: {elsewhere}"] if elsewhere else []
    wrong += journeys_run(read, machine, kept, held, moved)
    wrong += builder.gate_outside(read, machine, kept, number, held, moved, now)[0]
    wrong += fixed_here(read, moved)
    wrong += browsing(read, kept, moved)
    wrong += settings_wrong(kept)
    floor, floor_said = builder.unit_lines(read, machine, kept, number, held, now, entry_points(read, machine, kept, now))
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
        print(f"- reported: {test} was {why}: run it now on the code as it was when the step was opened, `principles.py test SLICE --before {test}` "
              f"(where it fails there it was seen failing), or record why, `exception SLICE {'unseen' if why.startswith('never') else 'changed'} {test} WHY`",
              file=out)
    for line in [each for each in trace_wrong(read, machine, kept, number, held, passed) if "trace names no test through the product" in each]:
        print(f"- reported: {line}; the commit refuses it", file=out)
    for name, what in owed(kept):
        print(f"- reported: the register's `{name}` is still owed: {what}. Written with `start.py set SLICE {name} VALUE`", file=out)
    print("The check holds." if not wrong else "The check does not hold: what it says above is mended, then `check` again.", file=out)
    return not wrong, missed + list(unseen)


def trace_wrong(read, machine, kept, number, held, passed):
    """What does not hold of the trace for the step's rows, a line each. A mend of the end's own checks (`builder.is_mend`) is held by the check
    that said no, run again after the commit: a step of mends alone asks no trace."""
    if held["rows"] and all(builder.is_mend(row) for row in held["rows"]):
        return []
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
        if row in waits or builder.is_mend(row):        # a check of the end's own that said no: held by that check, run again after the commit
            continue
        named = [each.split("::")[0] for each in rows.get(row) or []]
        if not named:
            wrong.append(f"{row} is in no row of the trace: the tests that prove it are named there, or the row waits on a `gap`")
            continue
        wrong += [f"{row} names {test}, which is no test file of the project" for test in named if test not in files]
        wrong += [f"{row} names {test}, which did not pass at the last check" for test in named if test in files and not passed.get(test)]
        # As the protocol's gate holds every row's own test (`gate_outer`): each requirement of the step has, among the tests its trace names, one that
        # goes through the product whole (`builder.integration_tests`), where the stack picks a client to speak to it with (the owner's choice of
        # 2026-12-19: from the protocol's way, the trace the record, no mark in a test file).
        # Only a criterion of the slice itself (the owner's word for 0.1.30: 87 rows each with a test through the product, the tests twice the code):
        # a row an answer adds is proved at the cheapest level that reaches it, and through the product only where nothing lower can.
        client = start.client_of(read) if own_criterion(kept, row) else None
        if client and not any(test in through for test in named):
            wrong.append(f"{row}'s trace names no test through the product: one of its tests speaks to the product whole with {client['pick']}, as a "
                         "person or an outside system meets it, and the direct tests beneath it prove the rest")
    return wrong


def own_criterion(kept, row):
    """Whether a row is a criterion of the slice's own document (`from: the slice`), not one an answer of the plan adds."""
    return ((register.row(kept, row) or {}).get("from") or "the slice") == "the slice"


def commit(read, machine, kept, message, out):
    number, held = open_step(kept)
    builder.a_sentence(message, "what the step now does")
    again = builder.step0_again(read, machine, kept, out)       # where the stack changed since step 0 was proven: before the tree is taken
    if again:
        print(f"- NO: {again}\nThe commit is not made.", file=out)
        return 1
    start.keep_drawn(read, kept)
    holds, reported = check(read, machine, kept, out)
    if not holds:
        print("The commit is not made: the check does not hold.", file=out)
        return 1
    now = builder.tree(read, machine)
    moved = builder.changed(machine, held["base"], now)
    missed = held["last check"]["missed"]
    wrong = [*([floor_wrong(held, missed)] if missed else []),
             *(f"{each} (reported by `check`, with no exception)" for each in reported if each not in missed),
             *(trace_wrong(read, machine, kept, number, held, held["last check"]["passed"]) if builder.way_of(held) != "journeys" else [])]
    for name in OUTCOMES:
        wrong += getattr(builder, name)(read, machine, kept, number, held, moved, now)[0]
    if builder.keep_refused(read, held, wrong):
        register.save(read["register"], kept)
    if last_step(read, kept, number):
        wrong += [f"the register's `{name}` is still owed at the cut's last step: {what}" for name, what in owed(kept)]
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
    builder.kept_anew(read, kept)
    held.update(commit=made, at=start.now(), waits=builder.waiting(kept, number), counted=counted(held),
                marks={row: (register.row(kept, row) or {}).get("mark") for row in held["rows"]})      # each row's words as built: it stands while they do
    register.save(read["register"], kept)
    start.write(read["made"] / "exists.md", start.exists(read, start.built(read, machine, "HEAD"))[0])
    tally = ", ".join(f"{kind} {count}" for kind, count in held["counted"].items())
    print(f"Step {number} is committed: {made[:7]} {message.strip()}" + (f" (exceptions counted: {tally})" if tally else ""), file=out)
    return 0


def after_commit(read, machine, kept, number, out):
    """What a session changed after its step's commit, committed on that step by script, the step's commit then the new one: None, or why it was not
    (met in the owner's build on 0.1.27: a line added to a document after step 8's commit stopped the build, and the session committed it by hand).
    The commit is made as any is (`builder.commit_of`: checked alone in a new folder first); the step keeps its first commit as `after commit`."""
    held = (kept.get("steps") or {}).get(number) or {}
    if not held.get("commit") or not builder.principled(held):
        return f"step {number} is no committed step of the principles way"
    now = builder.tree(read, machine)
    made, said = builder.commit_of(read, machine, held["commit"], now, f"Step {number}: what its session changed after its commit", "the step's commit")
    if made is None:
        return said
    held.update({"after commit": held["commit"], "commit": made})
    register.save(read["register"], kept)
    print(f"- what step {number}'s session changed after its commit is committed on it, by script: {made[:7]}", file=out)
    return None


def last_step(read, kept, number):
    """Whether this is the cut's last step of rows (the journeys' step after it aside)."""
    try:
        steps = [each for each in json.loads((read["made"] / builder.CUT).read_text(encoding="utf-8")).get("steps", []) if not each.get("journeys")]
    except (OSError, ValueError):
        return False
    return bool(steps) and steps[-1].get("step") == number


def exception(read, machine, kept, kind, target, why, out):
    number, held = open_step(kept)
    if kind not in KINDS:
        raise Refused(f"'{kind}' is no kind of exception: one of {', '.join(KINDS)}")
    if kind == "whole":
        return builder.whole(read, machine, kept, target, why, out) or record(read, kept, held, number, kind, target, why, out)
    if len(why.split()) < builder.WHY_AT_LEAST:
        raise Refused(f"why is said in {builder.WHY_AT_LEAST} words or more")
    return record(read, kept, held, number, kind, target, why, out)


def gap(read, machine, kept, row, stage, question, files, out):
    """`[[gap]]`: what the plan does not say that a requirement needs, answered in the plan at once by its planner (`planner.py`), while this command
    waits; never a stop, never the owner's (the owner's choice of 2026-12-19, met in the four arms' pass 4: both runs stopped mid-slice on a gap). A
    question of what an outside system does is first sent to the plan's kept pages, once. The step goes on: on the plan's answer, or, where the
    planner did not return, on the reading that fits the plan best, the gap recorded unanswered for the end's scripts."""
    number, held = open_step(kept)
    if row not in held["rows"]:
        raise Refused(f"{row} is not held by step {number} (it holds {', '.join(held['rows'])}): a gap is asked in the step that meets it")
    stage = stage.strip().lower().replace("-", " ")
    if stage not in builder.STAGES:
        raise Refused(f"'{stage}' is no stage of planning: the question is the stage's whose it is, one of: {', '.join(builder.STAGES)}. A question about "
                      "the build's own scripts is no gap: the plan has nothing to answer of it, and it is said in the step's report")
    if len(question.split()) < 3:
        raise Refused("the question is said in a sentence: `gap SLICE ROW STAGE \"QUESTION\" [FILE ...]`")
    pages = [start.relative(read, path) for path in sorted([*(read["folder"] / "pages").glob("*.txt"), *read["folder"].glob("*_research/*.md")])
             if path.is_file()] if stage == "research" else []
    asked = held.setdefault(builder.GAP_SHOWN, [])
    if pages and row not in asked:
        asked.append(row)
        register.save(read["register"], kept)
        raise Refused(f"what an outside system sends or reads is looked for first in the plan's kept pages and research, {len(pages)} of them: "
                      + ", ".join(pages) + ". Where one says it, it is built from that page; where none does, the same `gap` again asks the planner")
    print(f"the planner is asked ({stage}), and this command waits for its answer, {planner.MINUTES} minutes at most: {question.strip()}", file=out)
    said = planner.ask(read, machine, kept, row, stage, question, files, number, out)
    if "unanswered" in said:
        print(f"{row}: the planner did not return an answer that holds ({said['unanswered']}). Take the reading that fits the plan best, build on it, and go on: "
              "the gap is recorded unanswered, and the end's scripts report it.", file=out)
        return 0
    if said["says"] == "later":
        print(f"{row}: not in this slice: placed for {said['slice']} ({said['why']}). Build without it: nothing is built for it, no setting, no screen. "
              "Go on with the step.", file=out)
        return 0
    if said.get("commit"):
        kept = register.load(read["register"])
        kept["steps"][number]["base"] = said["commit"]        # the plan's answer is its own commit, under the step's work
        register.save(read["register"], kept)
        if start.restacked(start.load(str(read["folder"])), kept):
            said["answer"] = (f"{said['answer']} The stack's drawing changed: the step lays what it now says, as step 0 would (the workflow's lines, the "
                              "tools' settings), and its commit proves step 0 again.")
    print(f"{row}: {said['says']} ({said['where']}): {said['answer']}" + (" It is no gap: a defect of this slice, built as the plan says." if said["says"] == "the plan says" else "") + (" The plan's change is committed on the branch, and the register made again from it."
                                                                           if said.get("commit") else "") + " Go on with the step on this answer.", file=out)
    return 0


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


COMMANDS = {"test": 2, "check": 2, "exception": 5, "mutation": 2, "commit": 3, "gap": 5}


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
                _number, held = open_step(kept)
                if rest[:1] == ["--before"]:
                    passed = before(read, machine, kept, held, rest[1:] or test_files(read, machine, kept), out)
                    return 0
                passed = run_tests(read, machine, kept, rest or test_files(read, machine, kept), out)
                return 0 if all(passed.values()) else 1
            if command == "check":
                return 0 if check(read, machine, kept, out)[0] else 1
            if command == "exception":
                return exception(read, machine, kept, rest[0], rest[1], " ".join(rest[2:]), out)
            if command == "gap":
                return gap(read, machine, kept, rest[0], rest[1], rest[2], rest[3:], out)
            if command == "mutation":
                return mutation(read, machine, kept, out)
            return commit(read, machine, kept, " ".join(rest), out)
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
