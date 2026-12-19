#!/usr/bin/env python3
"""The four arms of the builder, compared on the playhouse's Node place (`steps/17-build/eval/README.md`, "The four arms"): one run of one arm, and
what it left measured twice, after the steps and after the fix stage.

    python3 -I e2e/arms.py ARM OUT --clone P [--session COMMAND] [--port PORT --standin-port PORT2] [--stop-at DOLLARS] [--no-end]
                                             [--readers NAMES] [--no-fix] [--read-built | --fix-built]

ARM is `bare`, `principles`, `current`, `drafted` or `based`; P a clone of the repository whose scripts build it (for `current`, `main` at 0.1.26; else this
branch's head); OUT a new folder, where the place is laid (`OUT/project`, by this repository's `starting_place.py 0 --stack node`), each command's
words kept (`OUT/commands.log`) and the measures written (`OUT/measures.json`). COMMAND is the session line (the plugin's own, `steer.SESSION`, where
none is given).

    bare        one session in the place, handed the plan and one paragraph (`BARE`), nothing of the build's scripts: measured after it
    principles  the conductor's step 0, the cut, the steps built the principles way (`conduct.py run --way principles`), then its end and fix stage
    based       the owner's base (2026-12-19): the principles way's steps with no audit of each, its journeys step, and its lean end (`conduct.py
                end` as that way runs it), with the floor, the exceptions, the journeys and the grave findings measured beside the rest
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

`--readers cold-1,cold-3,structure` names the end's readers to run, and `--no-fix` runs no fixer after them (`conduct.py end --readers --no-fix`):
the findings each reader kept are counted. On `bare` they run only so, after its sessions, on the least the end reads that bare lays not, laid by
this runner in the build's records, in no commit (`lay_for_reading`: the register's entries from `.kd/entries.json`, made-up settings for
the two it names, step 0 as the plan's commit, one step holding every row at the head); the build's code is not touched. `--read-built` runs the
readers alone on an arm already built in OUT (`OUT/read-measures.json`); `--fix-built` then runs the fix stage on that same build, going on from the
readers' files kept, and measures it after the fixes (`OUT/fix-measures.json`).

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
ARMS = ("bare", "principles", "current", "drafted", "based")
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
# Dollars a million tokens of each kind, as Sonnet 5.5's real result lines fit them (the four arms' pass 1b): the table an estimate falls back on where
# no session of the run has a result line to take its own cost per token from.
PRICES = {"input_tokens": 2.0, "output_tokens": 10.0, "cache_read_input_tokens": 0.10, "cache_creation_input_tokens": 4.0}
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


def tokens_of(lines):
    """{a kind of token: how many} the record's messages count."""
    tokens = dict.fromkeys(PRICES, 0)
    for line in lines:
        try:
            event = json.loads(line)
        except ValueError:
            continue
        usage = ((event.get("message") or {}).get("usage") or {}) if isinstance(event, dict) and event.get("type") == "assistant" else {}
        for name in tokens:
            tokens[name] += int(usage.get(name) or 0)
    return tokens


def by_table(tokens):
    return sum(tokens[name] * PRICES[name] for name in tokens) / 1e6


def spent(record_path, factor=1.0):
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
    return round(by_table(tokens) * factor, 2), minutes, True


def by_stage(made):
    """{a stage: {"usd", "minutes"}} of the conductor's records: step 0, the cut, each step, the end and its fixes, each session kept in `sessions/`."""
    found = {}
    folder = pathlib.Path(made) / "sessions"
    records = sorted(folder.glob("*/*/record.jsonl")) if folder.is_dir() else []
    factor = run_factor(records)
    for record in records:
        stage = record.parent.parent.name
        usd, minutes, estimated = spent(record, factor)
        held = found.setdefault(stage, {"usd": 0.0, "minutes": 0.0})
        held["usd"], held["minutes"] = round(held["usd"] + usd, 2), round(held["minutes"] + minutes, 1)
        if estimated:
            held["estimated"] = True
    return found


def run_factor(records):
    """How this run's own sessions with a result line cost beside what the table gives their tokens: the factor a cut-off session's estimate is
    taken by, so that it is the run's own cost per token; 1 (the table) where no session of the run has a result line."""
    paid = table = 0.0
    for record in records:
        lines = pathlib.Path(record).read_text(encoding="utf-8", errors="replace").splitlines()
        usd, _minutes, estimated = spent(record)
        if not estimated and usd:
            paid, table = paid + usd, table + by_table(tokens_of(lines))
    return paid / table if paid and table else 1.0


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


def based_measures(runner, project, before=None):
    """What the base's way holds, measured from its records: the floor's figure of each step (`unit lines`), the exceptions each counted, the
    journeys (the journeys step's runs and the end's `journeys.json`: present, passed, with a video and a trace), the grave findings (the end's
    scripts' and the readers'), and, with `before` (the head before the fixes), what the fixes weakened, read by `request.weakened`."""
    made = pathlib.Path(project) / "building" / "slice-001"
    kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
    floor, counted, journeys = {}, {}, {}
    for number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])):
        lines = held.get("unit lines") or {}
        if lines.get("of"):
            floor[number] = {"run": lines["run"], "of": lines["of"], "share": round(100.0 * lines["run"] / lines["of"], 1),
                             "whole": len(lines.get("whole") or []), "entry points": len(lines.get("entry points") or [])}
        if held.get("counted"):
            counted[number] = held["counted"]
        for name, run in (held.get("journeys run") or {}).items():
            journeys[name] = {"at the step": bool(run.get("passed") and run.get("video") and run.get("trace"))}
    ended = json.loads((made / "journeys.json").read_text(encoding="utf-8")) if (made / "journeys.json").is_file() else {}
    for name, run in (ended.get("journeys run") or {}).items():
        journeys.setdefault(name, {})["at the end"] = bool(run.get("passed") and run.get("video") and run.get("trace"))
    record = json.loads((made / "end.json").read_text(encoding="utf-8")) if (made / "end.json").is_file() else {}
    grave = {"scripts": sum(1 for each in record.get("checks", []) for one in each.get("findings", []) if one.get("grave")), "readers": 0}
    for path in sorted((made / "read").glob("*.jsonl")) if (made / "read").is_dir() else []:
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                grave["readers"] += bool(json.loads(line).get("grave"))
            except (ValueError, AttributeError):
                continue
    found = {"floor": floor, "exceptions": counted, "journeys": journeys, "grave": grave}
    if before:
        try:
            requesting = _load("request_arms", ROOT / "build" / "request.py")
            read = requesting.start.load(str(pathlib.Path(project) / SLICE))
            machine = requesting.start.Machine(read["project"])
            found["weakened by the fixes"] = {kind: len(lines) for kind, lines in requesting.weakened(read, machine, requesting.register.load(read["register"]), before).items()}
        except Exception as error:     # noqa: BLE001 - said, not raised: the measures are written whatever happens
            found["weakened by the fixes"] = {"not read": str(error)[:200]}
    return found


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


def end_words(session, readers=None, fix=True, stop_at=None):
    """The end's command; with a stop, the end checks it before each of its own sessions (`conduct.py end --stop-at`)."""
    return ["end", SLICE, "--command", session, *(["--readers", ",".join(readers)] if readers else []), *([] if fix else ["--no-fix"]),
            *(["--stop-at", f"{stop_at:g}"] if stop_at is not None else [])]


def plan_commit(runner, project, made):
    """The plan's commit, as the register holds it (`from`), else the branch's first."""
    try:
        held = json.loads((made / "register.json").read_text(encoding="utf-8")).get("from") or ""
    except (OSError, ValueError):
        held = ""
    return held or (git(runner, project, "rev-list", "--max-parents=0", "HEAD")[1].strip().splitlines() or ["HEAD"])[0]


def findings_read(made):
    """{each reader whose file is kept: how many findings it holds}."""
    folder = pathlib.Path(made) / "read"
    return {path.stem: sum(1 for line in path.read_text(encoding="utf-8").splitlines() if line.strip())
            for path in sorted(folder.glob("*.jsonl")) if folder.is_dir() and not path.stem.startswith(("fix-read-", "red-"))}


def read_arm(arm, out, clone, session, readers=None, runner=None, stop_at=None):
    """The end's readers on an arm already built in OUT (its `project`), no fixer: for `bare`, what the end needs laid first (`lay_for_reading`);
    then `conduct.py end --readers ... --no-fix`. Written in `OUT/read-measures.json`."""
    out = pathlib.Path(out)
    runner = runner or Runner(out)
    project = out / "project"
    made = project / "building" / "slice-001"
    measures = {"arm": arm, "clone": str(clone), "readers": readers or "all"}
    try:
        if arm == "bare":
            measures["laid"] = lay_for_reading(runner, project, plan_commit(runner, project, made))
        measures["code"] = stage(runner, out, project, str(pathlib.Path(clone) / "build" / "conduct.py"), "read", end_words(session, readers, fix=False, stop_at=stop_at), stop_at, made)
    except Stopped as error:
        measures["stopped"] = str(error)
    finally:
        measures["findings"] = findings_read(made)
        measures["by stage"] = {name: held for name, held in by_stage(made).items()}
        (out / "read-measures.json").write_text(json.dumps(measures, indent=2) + "\n", encoding="utf-8")
    return measures


def fix_arm(arm, out, clone, session, ports, readers=None, runner=None, stop_at=None):
    """The fix stage on an arm already built and read in OUT (`--readers ... --no-fix` before): `conduct.py end` again without `--no-fix`, which
    goes on from the readers' files kept, then measured after the fixes as a whole run is. Written in `OUT/fix-measures.json`."""
    out = pathlib.Path(out)
    runner = runner or Runner(out)
    project = out / "project"
    made = project / "building" / "slice-001"
    measures = {"arm": arm, "clone": str(clone), "readers": readers or "the way's own"}
    try:
        stacked = (project / SLICE / "012_stack.md").read_text(encoding="utf-8")
        test_command = (re.search(r"^- test: (.+)$", stacked, re.M) or [None, ""])[1].strip()
        base = plan_commit(runner, project, made)
        before = git(runner, project, "rev-parse", "HEAD")[1].strip()
        kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
        one = ((kept.get("entries") or {}).get("test-one") or {}).get("value", "")
        tests = [line for line in git(runner, project, "ls-files")[1].splitlines() if re.search(r"(^|/)tests?/", line) and re.search(r"\.(test|spec)\.|test_", line)]
        before_passed = test_results(runner, project, one, tests) if one else {}
        measures["code"] = stage(runner, out, project, str(pathlib.Path(clone) / "build" / "conduct.py"), "fix", end_words(session, readers, True, stop_at), stop_at, made)
        after_passed = test_results(runner, project, one, tests) if one else {}
        measures["after fixes"] = measure(runner, project, base, ports, test_command)
        measures["fix changed"] = fix_changed(runner, project, before, after_passed, before_passed)
        if arm in ("based", "principles"):
            measures["after fixes"]["based"] = based_measures(runner, project, before)
    except Stopped as error:
        measures["stopped"] = str(error)
    finally:
        (out / "fix-measures.json").write_text(json.dumps(measures, indent=2) + "\n", encoding="utf-8")
    return measures


def run_arm(arm, out, clone, session, ports, runner=None, stop_at=None, end=True, readers=None, fix=True):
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
            if end and (readers or not fix):         # the end's readers alone on what bare built, its records laid by the runner
                measures["laid"] = lay_for_reading(runner, project, base)
                stage(runner, out, project, str(pathlib.Path(clone) / "build" / "conduct.py"), "end", end_words(session, readers, fix=False, stop_at=stop_at), stop_at, made)
                measures["findings"] = findings_read(made)
            return measures
        conduct = str(pathlib.Path(clone) / "build" / "conduct.py")
        stages = [("step0", ["step0", SLICE, "--command", session]), ("cut", ["cut", SLICE, "--command", session]),
                  ("run", ["run", SLICE, "--command", session, *([] if arm == "based" else ["--audit"]),
                           *(["--way", "principles"] if arm in ("principles", "based") else [])])]
        for name, words in stages:
            stage(runner, out, project, conduct, name, words, stop_at, made)
            if name == "run" and arm == "current" and once_more(runner, project, made):
                stage(runner, out, project, conduct, "run-again", words, stop_at, made)
        measures["after steps"] = measure(runner, project, base, ports, test_command)
        if arm == "based":
            measures["after steps"]["based"] = based_measures(runner, project)
        if not end:
            return measures
        before = git(runner, project, "rev-parse", "HEAD")[1].strip()
        kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
        one = ((kept.get("entries") or {}).get("test-one") or {}).get("value", "")
        tests = [line for line in git(runner, project, "ls-files")[1].splitlines() if re.search(r"(^|/)tests?/", line) and re.search(r"\.(test|spec)\.|test_", line)]
        before_passed = test_results(runner, project, one, tests) if one else {}
        stage(runner, out, project, conduct, "end", end_words(session, readers, fix, stop_at), stop_at, made)
        if not fix:
            measures["findings"] = findings_read(made)
            ended = json.loads((made / "end-conducted.json").read_text(encoding="utf-8")) if (made / "end-conducted.json").is_file() else {}
            measures["mutation"] = ended.get("mutation")
            return measures
        after_passed = test_results(runner, project, one, tests) if one else {}
        measures["after fixes"] = measure(runner, project, base, ports, test_command)
        measures["fix changed"] = fix_changed(runner, project, before, after_passed, before_passed)
        if arm == "based":
            measures["after fixes"]["based"] = based_measures(runner, project, before)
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
    """Whether the steps' run is given one more go: its last session ended within a minute, or at a ceiling, and nothing was committed since the cut (met in the four
    arms' first pass: under `dontAsk`, a read refused outside the project made 0.1.26's builder stop at once)."""
    try:
        record = json.loads((made / "conducted.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    steps = record.get("steps") or {}
    if not steps:
        return False
    last = steps[max(steps, key=int)].get("session") or {}
    quick = float(last.get("seconds") or 0) < 60
    # Met in the four arms' pass 1b: a session cut at its ceiling (its minutes', its money's or its turns') having committed nothing is no more
    # a build than one that stopped at once.
    cut = last.get("ended", 0) is None or last.get("how") in CEILINGS
    kept = json.loads((made / "register.json").read_text(encoding="utf-8")) if (made / "register.json").is_file() else {}
    committed = any(held.get("commit") for held in (kept.get("steps") or {}).values())
    return (quick or cut) and not committed


CEILINGS = ("the minutes' ceiling", "the money's ceiling", "the turns' ceiling")     # as `build/sessions.py` names how a session ended


def lay_for_reading(runner, project, base):
    """What the end's scripts and readers need of a build made without the protocol's records (`bare`), laid by the runner in the build's records
    folder (`building/`, which the place keeps out of every commit), nothing of the build's own code or history touched: the register's entries from the build's `.kd/entries.json`; made-up settings
    for the two it names (`settings`), for a room to start the product with; step 0 as the plan's commit; and one step holding every row, its base the
    plan's commit and its commit the head. Returns what was laid, a line each; nothing where the register holds a committed step already."""
    register_at = project / "building" / "slice-001" / "register.json"
    kept = json.loads(register_at.read_text(encoding="utf-8"))
    if any(held.get("commit") for held in (kept.get("steps") or {}).values()):
        return []
    try:
        written = json.loads((project / ".kd" / "entries.json").read_text(encoding="utf-8")).get("entries") or {}
    except (OSError, ValueError):
        written = {}
    laid = []
    for name, held in written.items():
        value = str((held or {}).get("value") or "").strip()
        if value and name in kept["entries"] and not kept["entries"][name].get("value"):
            kept["entries"][name]["value"] = value
            laid.append(f"the entry {name} from .kd/entries.json")
    names = [each for each in re.split(r"[,\s]+", (kept["entries"].get("settings") or {}).get("value", "")) if each]
    if len(names) == 2 and not (kept["entries"].get("made-up-settings") or {}).get("value"):
        kept["entries"].setdefault("made-up-settings", {"holds": "made-up settings for a run", "by": "the runner"})
        kept["entries"]["made-up-settings"]["value"] = f"{names[0]}=http://127.0.0.1:9 {names[1]}=sk_test_madeupforreading0000"
        laid.append(f"made-up settings for {names[0]} and {names[1]}")
    head = git(runner, project, "rev-parse", "HEAD")[1].strip()
    if not (kept.get("step 0") or {}).get("commit"):
        kept["step 0"] = {**(kept.get("step 0") or {}), "commit": base}
        laid.append("step 0 as the plan's commit")
    kept["steps"] = {"1": {"rows": [row["name"] for row in kept["rows"]], "way": "bare", "base": base, "commit": head}}
    laid.append(f"one step holding every row ({len(kept['rows'])}), committed at the head {head[:7]}")
    register_at.write_text(json.dumps(kept, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return laid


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
    parser.add_argument("--readers", type=lambda words: [each.strip() for each in words.split(",") if each.strip()])
    parser.add_argument("--no-fix", action="store_true")
    parser.add_argument("--read-built", action="store_true")
    parser.add_argument("--fix-built", action="store_true")
    given = parser.parse_args(arguments)
    if given.fix_built:
        if not (pathlib.Path(given.out) / "project" / ".git").exists():
            print(f"{given.out} holds no built project (`OUT/project`): --fix-built fixes an arm already built and read there")
            return 1
        ports = (given.port, given.standin_port) if given.port and given.standin_port else None
        print(json.dumps(fix_arm(given.arm, given.out, given.clone, given.session or session_line(), ports, given.readers, stop_at=given.stop_at), indent=2))
        return 0
    if given.read_built:
        if not (pathlib.Path(given.out) / "project" / ".git").exists():
            print(f"{given.out} holds no built project (`OUT/project`): --read-built reads an arm already built there")
            return 1
        print(json.dumps(read_arm(given.arm, given.out, given.clone, given.session or session_line(), given.readers, stop_at=given.stop_at), indent=2))
        return 0
    if pathlib.Path(given.out).exists():
        print(f"{given.out} is there already: each run is made in a new folder")
        return 1
    ports = (given.port, given.standin_port) if given.port and given.standin_port else None
    measures = run_arm(given.arm, given.out, given.clone, given.session or session_line(), ports, stop_at=given.stop_at, end=not given.no_end,
                       readers=given.readers, fix=not given.no_fix)
    print(json.dumps(measures, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
