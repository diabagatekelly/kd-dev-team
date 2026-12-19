#!/usr/bin/env python3
"""The four arms of the builder, compared on the playhouse's Node place (`steps/17-build/eval/README.md`, "The four arms"): one run of one arm, and
what it left measured twice, after the steps and after the fix stage.

    python3 -I e2e/arms.py ARM OUT --clone P [--session COMMAND] [--port PORT --standin-port PORT2] [--stop-at DOLLARS] [--no-end]

ARM is `bare`, `principles`, `current` or `drafted`; P a clone of the repository whose scripts build it (for `current`, `main` at 0.1.26; else this
branch's head); OUT a new folder, where the place is laid (`OUT/project`, by this repository's `starting_place.py 0 --stack node`), each command's
words kept (`OUT/commands.log`) and the measures written (`OUT/measures.json`). COMMAND is the session line (the plugin's own, `steer.SESSION`, where
none is given).

    bare        one session in the place, handed the plan and one paragraph (`BARE`), nothing of the build's scripts: measured after it
    principles  the conductor's step 0, the cut, the steps built the principles way (`conduct.py run --way principles`), then its end and fix stage
    current     the same with P's scripts and texts as they are (0.1.26)
    drafted     the same with P's scripts and texts as they are (this branch)

Measured each time (`measure`): the held-out tests of steps 1 and 2 passed (`fixtures/playhouse/measure.py`); the stack's test command, passing or
not; the audit's findings, summed over the steps' records; the test files that are unit tests and those that are integration tests
(`builder.integration_tests`); the lines of the product's code and of the tests the branch added since the plan; and the minutes and dollars of
each stage, from the conductor's records (`conducted.json`, `end-conducted.json`) or, for `bare`, the session's own record. After the fix stage too:
what it changed (files and lines) and each test that passed before it and fails after.

What each stage printed is kept (`OUT/STAGE.out`), so the reason a run stopped can be read. `--stop-at DOLLARS` stops the run, itself, once its
sessions have spent that much (summed after each stage, and after each of `bare`'s sessions); `--no-end` measures an arm after its steps alone, with
no end and no fix stage. The measures are written whatever happens, a stopped run's too (`"stopped"` says why).

No model of its own: the sessions it starts are paid, the measures are not. The unit tests stand in for every command (`Runner.run`).
"""
import argparse
import calendar
import importlib.util
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
SLICE = "planning/slice-001"
ARMS = ("bare", "principles", "current", "drafted")
BARE = ("Build the whole slice of the plan in `planning/`, test first, with clean code; commit each step when its tests pass. The plan holds every "
        "document of it: the slice's requirements, its design and its stack.\n\n"
        "Tests from outside will run the product once it is built. They find it by one file, `.kd/entries.json`, which you write and commit: "
        '{"entries": {"NAME": {"value": "..."}}}, with `start` (the command that starts the product, from this folder), `address` (where it then '
        "answers), `load` (the command that loads the season tickets' file and the office's people's file, with {tickets} and {people} where their "
        "paths go, run with the product stopped), `subscriber-link` and `office-link` (the path of a subscriber's and of an office person's link, with "
        "{code} where the link code goes), `webhook` (the path PayRight's events are posted to), `log` (a file's path, or `output`), `data` (the one "
        "folder holding everything the product keeps) and `settings` (the names of the two settings it reads for PayRight's address and secret key, a "
        "comma between).\n\n"
        "End your last message with the line DONE once the whole slice is built and committed, or MORE where there is more to build.")
BARE_SESSIONS = 8           # `bare` is started again while it says MORE, this many sessions at most
PRICES = {"input_tokens": 3.0, "output_tokens": 15.0, "cache_read_input_tokens": 0.30, "cache_creation_input_tokens": 3.75}   # dollars a million, Sonnet's, for an estimate
CONFIGS = re.compile(r"(^|/)(package(-lock)?\.json|[^/]*\.lock|[^/]*-lock\.[^/]+|pnpm-lock\.yaml|go\.sum|[^/]*\.config\.[^/]+|\.[^/]*rc[^/]*|tsconfig[^/]*\.json|"
                     r"pyproject\.toml|setup\.cfg|requirements[^/]*\.txt|Makefile)$|^\.github/|^\.gitignore$")
SOURCE = re.compile(r"\.(py|[cm]?[jt]sx?|rb|go|rs|java|kt|cs|php|ex|exs|swift|scala|html?|css)$")


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Runner:
    """The one seam: every command run, its words kept. The unit tests put a stand-in here."""

    def __init__(self, out):
        self.out = pathlib.Path(out)

    def run(self, words, at, given=None, environ=None, timeout=None):
        with open(self.out / "commands.log", "a", encoding="utf-8") as log:
            log.write(json.dumps({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "in": str(at), "words": words}) + "\n")
        done = subprocess.run(words, cwd=at, input=None if given is None else given.encode("utf-8"), capture_output=True, timeout=timeout,
                              env={**os.environ, **(environ or {})}, shell=isinstance(words, str))
        return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def session_line():
    return _load("steer", ROOT / "build" / "steer.py").SESSION


def git(runner, at, *words):
    return runner.run(["git", "-C", str(at), *words], at)


def lines_added(runner, project, base):
    """{"product": N, "tests": M}: the lines of source the branch added since the plan's commit, the product's and the tests' apart by their path as
    the build tells them; lockfiles, settings, linters' and tools' configs and the workflow left out (met in the four arms' first pass: the lockfile
    counted as the product's lines)."""
    code, said = git(runner, project, "diff", "--numstat", base, "HEAD")
    found = {"product": 0, "tests": 0}
    tests = re.compile(r"(^|[/_.-])(tests?|specs?|helpers?|fixtures?|conftest|testing)([/_.-]|$)", re.I)
    for line in said.splitlines() if code == 0 else []:
        parts = line.split("\t")
        if len(parts) != 3 or not parts[0].isdigit() or parts[2].startswith(("planning/", "building/", ".kd/")) or CONFIGS.search(parts[2]) \
                or not SOURCE.search(parts[2]):
            continue
        found["tests" if tests.search(parts[2]) else "product"] += int(parts[0])
    return found


def held_out(said):
    """(passed, total) of `measure.py`'s last line, or None."""
    found = re.findall(r"^passed (\d+)/(\d+)$", said, re.M)
    return (int(found[-1][0]), int(found[-1][1])) if found else None


def held_out_why(said):
    """Why the held-out tests measured nothing, as `measure.py` says it (the entries the build lacks, by name), or ''."""
    found = re.search(r"not measured: (.+)$", said, re.M)
    return found.group(1).strip() if found else ("" if held_out(said) else (said.strip().splitlines() or ["it said nothing"])[-1][:300])


def audit_findings(made):
    total = 0
    for path in sorted(pathlib.Path(made).glob("audit-*.json")):
        try:
            total += len(json.loads(path.read_text(encoding="utf-8")).get("findings") or [])
        except (OSError, ValueError):
            continue
    return total


def spent(record_path):
    """(dollars, minutes, estimated) of one session's record: from the tool's own result line; where it has none (a session cut at its ceiling),
    its minutes from its folder's `began.json` and the record's last write, and its dollars from the tokens its messages count (`PRICES`), said
    estimated. (0, 0, False) where nothing can be read."""
    path = pathlib.Path(record_path)
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return 0.0, 0.0, False
    tokens = dict.fromkeys(PRICES, 0)
    for line in reversed(lines):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if not isinstance(event, dict):
            continue
        if event.get("type") == "result" and event.get("total_cost_usd") is not None:
            return float(event.get("total_cost_usd") or 0), round(float(event.get("duration_ms") or 0) / 60000, 1), False
        usage = ((event.get("message") or {}).get("usage") or {}) if event.get("type") == "assistant" else {}
        for name in tokens:
            tokens[name] += int(usage.get(name) or 0)
    minutes = 0.0
    try:
        began = json.loads((path.parent / "began.json").read_text(encoding="utf-8"))["began"]
        began = calendar.timegm(time.strptime(began, "%Y-%m-%dT%H:%M:%SZ"))
        minutes = round(max(0.0, path.stat().st_mtime - began) / 60, 1)
    except (OSError, ValueError, KeyError):
        pass
    return round(sum(tokens[name] * PRICES[name] for name in tokens) / 1e6, 2), minutes, True


def by_stage(made):
    """{a stage: {"usd", "minutes"}} of the conductor's records: step 0, the cut, each step, the end and its fixes, each session kept in `sessions/`."""
    found = {}
    folder = pathlib.Path(made) / "sessions"
    for record in sorted(folder.glob("*/*/record.jsonl")) if folder.is_dir() else []:
        stage = record.parent.parent.name
        usd, minutes, estimated = spent(record)
        held = found.setdefault(stage, {"usd": 0.0, "minutes": 0.0})
        held["usd"], held["minutes"] = round(held["usd"] + usd, 2), round(held["minutes"] + minutes, 1)
        if estimated:
            held["estimated"] = True
    return found


def dollars(made):
    return round(sum(each["usd"] for each in by_stage(made).values()), 2)


def kinds_of_tests(project):
    """{"unit": N, "integration": M}: the test files of the project at its head, by the build's own reading; None where it cannot be read."""
    try:
        builder = _load("builder_arms", ROOT / "build" / "builder.py")
        read = builder.start.load(str(pathlib.Path(project) / SLICE))
        machine = builder.start.Machine(read["project"])
        kept = builder.register.load(read["register"]) or {"entries": {}, "rows": []}
        head = machine.git("rev-parse", "HEAD")[1].strip()
        tests = [path for path in builder.among_tests_at(machine, read, head) if builder.named_test(path)]
        through = builder.integration_tests(read, machine, kept, read, head, tests)
    except Exception as error:     # noqa: BLE001 - a build of another arm may have no register or a plan this copy reads otherwise: said, not raised
        return {"not read": str(error)[:200]}
    return {"unit": len(tests) - len(through), "integration": len(through)}


def measure(runner, project, base, ports, test_command):
    made = pathlib.Path(project) / "building" / "slice-001"
    words = [sys.executable, "-I", str(ROOT / "fixtures" / "playhouse" / "measure.py"), str(project), "--step", "2", *(
        ["--port", str(ports[0]), "--standin-port", str(ports[1])] if ports else [])]
    _code, said = runner.run(words, project, timeout=3600)
    suite = runner.run(test_command, project, timeout=3600) if test_command else (None, "no test command")
    return {"held-out": held_out(said), **({"held-out why": held_out_why(said)} if held_out(said) is None else {}), "suite passes": suite[0] == 0, "audit findings": audit_findings(made), "tests": kinds_of_tests(project),
            "lines": lines_added(runner, project, base), "by stage": by_stage(made)}


def test_results(runner, project, command, tests):
    """{a test file: whether it passed alone} by the register's `test-one`."""
    return {test: runner.run(command.replace("{file}", shlex.quote(test)), project, timeout=1800)[0] == 0 for test in tests}


def fix_changed(runner, project, before, after_passed, before_passed):
    code, said = git(runner, project, "diff", "--numstat", before, "HEAD")
    files = [line.split("\t") for line in said.splitlines() if code == 0 and line.count("\t") == 2]
    return {"files": len(files), "lines added": sum(int(each[0]) for each in files if each[0].isdigit()),
            "lines removed": sum(int(each[1]) for each in files if each[1].isdigit()),
            "broke": sorted(test for test, ok in before_passed.items() if ok and after_passed.get(test) is False)}


class Stopped(Exception):
    """The run is stopped by the runner itself: the words say why."""


def run_arm(arm, out, clone, session, ports, runner=None, stop_at=None, end=True):
    out = pathlib.Path(out)
    out.mkdir(parents=True)
    runner = runner or Runner(out)
    project = out / "project"
    measures = {"arm": arm, "clone": str(clone)}
    try:
        code, said = runner.run([sys.executable, "-I", str(ROOT / "fixtures" / "playhouse" / "starting_place.py"), "0", str(project), "--stack", "node"], ROOT)
        if code != 0:
            raise Stopped(f"the place could not be laid: {said[-400:]}")
        base = git(runner, project, "rev-parse", "HEAD")[1].strip()
        stacked = (project / SLICE / "012_stack.md").read_text(encoding="utf-8")
        test_command = (re.search(r"^- test: (.+)$", stacked, re.M) or [None, ""])[1].strip()
        made = project / "building" / "slice-001"
        if arm == "bare":
            bare(runner, out, project, session, stop_at, measures)
            measures["after steps"] = measure(runner, project, base, ports, test_command)
            measures["after steps"]["by stage"] = measures.pop("sessions")
            return measures
        conduct = str(pathlib.Path(clone) / "build" / "conduct.py")
        stages = [("step0", ["step0", SLICE, "--command", session]), ("cut", ["cut", SLICE, "--command", session]),
                  ("run", ["run", SLICE, "--command", session, "--audit", *(["--way", "principles"] if arm == "principles" else [])])]
        for name, words in stages:
            stage(runner, out, project, conduct, name, words, stop_at, made)
            if name == "run" and arm == "current" and once_more(runner, project, made):
                stage(runner, out, project, conduct, "run-again", words, stop_at, made)
        measures["after steps"] = measure(runner, project, base, ports, test_command)
        if not end:
            return measures
        before = git(runner, project, "rev-parse", "HEAD")[1].strip()
        kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
        one = ((kept.get("entries") or {}).get("test-one") or {}).get("value", "")
        tests = [line for line in git(runner, project, "ls-files")[1].splitlines() if re.search(r"(^|/)tests?/", line) and re.search(r"\.(test|spec)\.|test_", line)]
        before_passed = test_results(runner, project, one, tests) if one else {}
        stage(runner, out, project, conduct, "end", ["end", SLICE, "--command", session], stop_at, made)
        after_passed = test_results(runner, project, one, tests) if one else {}
        measures["after fixes"] = measure(runner, project, base, ports, test_command)
        measures["fix changed"] = fix_changed(runner, project, before, after_passed, before_passed)
        return measures
    except Stopped as error:
        measures["stopped"] = str(error)
        if (project / ".git").exists() and "after steps" not in measures:
            base = git(runner, project, "rev-list", "--max-parents=0", "HEAD")[1].strip().splitlines()[:1]
            measures["after steps"] = measure(runner, project, base[0] if base else "HEAD", ports, "") if base else {}
        return measures
    finally:
        (out / "measures.json").write_text(json.dumps(measures, indent=2) + "\n", encoding="utf-8")


def stage(runner, out, project, conduct, name, words, stop_at, made):
    """One stage of the conductor run, what it printed kept as `OUT/NAME.out`; Stopped where the run's sessions have spent `stop_at` dollars."""
    code, said = runner.run([sys.executable, "-I", conduct, *words], project, timeout=12 * 3600)
    (out / f"{name}.out").write_text(said, encoding="utf-8")
    if stop_at is not None and dollars(made) >= stop_at:
        raise Stopped(f"stopped after {name}: ${dollars(made)} spent, at or past the run's ${stop_at:g}")
    return code


def once_more(runner, project, made):
    """Whether the steps' run is given one more go: its last session ended within a minute and nothing was committed since the cut (met in the four
    arms' first pass: under `dontAsk`, a read refused outside the project made 0.1.26's builder stop at once)."""
    try:
        record = json.loads((made / "conducted.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    steps = record.get("steps") or {}
    if not steps:
        return False
    last = steps[max(steps, key=int)]
    quick = float((last.get("session") or {}).get("seconds") or 0) < 60
    kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
    committed = any(held.get("commit") for held in (kept.get("steps") or {}).values())
    return quick and not committed


def bare(runner, out, project, session, stop_at, measures):
    """`bare`'s sessions, each handed the paragraph, started again while the last says MORE (`BARE_SESSIONS` at most); their spend summed."""
    total, minutes, estimated = 0.0, 0.0, False
    for number in range(1, BARE_SESSIONS + 1):
        _code, said = runner.run(session, project, given=BARE, environ={"KD_MODEL": "claude-sonnet-5-5", "KD_MAX_COST": "20"}, timeout=6 * 3600)
        record = out / f"record-{number}.jsonl"
        record.write_text(said, encoding="utf-8")
        usd, spent_minutes, guessed = spent(record)
        total, minutes, estimated = round(total + usd, 2), round(minutes + spent_minutes, 1), estimated or guessed
        measures["sessions"] = {"session": {"usd": total, "minutes": minutes, "sessions": number, **({"estimated": True} if estimated else {})}}
        if stop_at is not None and total >= stop_at:
            raise Stopped(f"stopped after bare's session {number}: ${total} spent, at or past the run's ${stop_at:g}")
        if not re.search(r"\bMORE\b", last_words(said)):
            return


def last_words(record):
    """The text of a session's last result, or its last lines."""
    for line in reversed(record.splitlines()):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            return str(event.get("result") or "")
    return record[-500:]


def main(arguments=None):
    parser = argparse.ArgumentParser(description="one run of one arm of the builder's comparison")
    parser.add_argument("arm", choices=ARMS)
    parser.add_argument("out")
    parser.add_argument("--clone", required=True)
    parser.add_argument("--session")
    parser.add_argument("--port", type=int)
    parser.add_argument("--standin-port", type=int)
    parser.add_argument("--stop-at", type=float)
    parser.add_argument("--no-end", action="store_true")
    given = parser.parse_args(arguments)
    if pathlib.Path(given.out).exists():
        print(f"{given.out} is there already: each run is made in a new folder")
        return 1
    ports = (given.port, given.standin_port) if given.port and given.standin_port else None
    measures = run_arm(given.arm, given.out, given.clone, given.session or session_line(), ports, stop_at=given.stop_at, end=not given.no_end)
    print(json.dumps(measures, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
