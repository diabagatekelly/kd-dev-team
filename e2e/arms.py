#!/usr/bin/env python3
"""The four arms of the builder, compared on the playhouse's Node place (`steps/17-build/eval/README.md`, "The four arms"): one run of one arm, and
what it left measured twice, after the steps and after the fix stage.

    python3 -I e2e/arms.py ARM OUT --clone P [--session COMMAND] [--port PORT --standin-port PORT2]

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

No model of its own: the sessions it starts are paid, the measures are not. The unit tests stand in for every command (`Runner.run`).
"""
import argparse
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
BARE = ("Build this step of the slice test first, with clean code; commit when its tests pass. The plan is in `planning/`: every document of it, "
        "the slice's requirements, its design and its stack. Build the whole slice, a step at a time, each a commit.")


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
    """{"product": N, "tests": M}: the lines the branch added since the plan's commit, the tests' by their path as the build tells them."""
    code, said = git(runner, project, "diff", "--numstat", base, "HEAD")
    found = {"product": 0, "tests": 0}
    tests = re.compile(r"(^|[/_.-])(tests?|specs?|helpers?|fixtures?|conftest|testing)([/_.-]|$)", re.I)
    for line in said.splitlines() if code == 0 else []:
        parts = line.split("\t")
        if len(parts) == 3 and parts[0].isdigit() and not parts[2].startswith(("planning/", "building/", ".kd/")):
            found["tests" if tests.search(parts[2]) else "product"] += int(parts[0])
    return found


def held_out(said):
    """(passed, total) of `measure.py`'s last line, or None."""
    found = re.findall(r"^passed (\d+)/(\d+)$", said, re.M)
    return (int(found[-1][0]), int(found[-1][1])) if found else None


def audit_findings(made):
    total = 0
    for path in sorted(pathlib.Path(made).glob("audit-*.json")):
        try:
            total += len(json.loads(path.read_text(encoding="utf-8")).get("findings") or [])
        except (OSError, ValueError):
            continue
    return total


def spent(record_path):
    """(dollars, minutes) of one session's record, from the tool's own result line, or (0, 0)."""
    try:
        lines = pathlib.Path(record_path).read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return 0.0, 0.0
    for line in reversed(lines):
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict) and event.get("type") == "result":
            return float(event.get("total_cost_usd") or 0), round(float(event.get("duration_ms") or 0) / 60000, 1)
    return 0.0, 0.0


def by_stage(made):
    """{a stage: {"usd", "minutes"}} of the conductor's records: step 0, the cut, each step, the end and its fixes, each session kept in `sessions/`."""
    found = {}
    folder = pathlib.Path(made) / "sessions"
    for record in sorted(folder.glob("*/*/record.jsonl")) if folder.is_dir() else []:
        stage = record.parent.parent.name
        usd, minutes = spent(record)
        held = found.setdefault(stage, {"usd": 0.0, "minutes": 0.0})
        held["usd"], held["minutes"] = round(held["usd"] + usd, 2), round(held["minutes"] + minutes, 1)
    return found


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
    return {"held-out": held_out(said), "suite passes": suite[0] == 0, "audit findings": audit_findings(made), "tests": kinds_of_tests(project),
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


def run_arm(arm, out, clone, session, ports, runner=None):
    out = pathlib.Path(out)
    out.mkdir(parents=True)
    runner = runner or Runner(out)
    project = out / "project"
    code, said = runner.run([sys.executable, "-I", str(ROOT / "fixtures" / "playhouse" / "starting_place.py"), "0", str(project), "--stack", "node"], ROOT)
    if code != 0:
        raise SystemExit(f"the place could not be laid: {said[-400:]}")
    base = git(runner, project, "rev-parse", "HEAD")[1].strip()
    stacked = (project / SLICE / "012_stack.md").read_text(encoding="utf-8")
    test_command = (re.search(r"^- test: (.+)$", stacked, re.M) or [None, ""])[1].strip()
    measures = {"arm": arm, "clone": str(clone)}
    if arm == "bare":
        text = BARE
        code, said = runner.run(session, project, given=text, environ={"KD_MODEL": "claude-sonnet-5-5", "KD_MAX_COST": "20"}, timeout=6 * 3600)
        (out / "record.jsonl").write_text(said, encoding="utf-8")
        measures["after steps"] = {**measure(runner, project, base, ports, test_command), "by stage": {"session": dict(zip(("usd", "minutes"), spent(out / "record.jsonl")))}}
        (out / "measures.json").write_text(json.dumps(measures, indent=2) + "\n", encoding="utf-8")
        return measures
    conduct = str(pathlib.Path(clone) / "build" / "conduct.py")
    for stage in (["step0", SLICE, "--command", session], ["cut", SLICE, "--command", session],
                  ["run", SLICE, "--command", session, "--audit", *(["--way", "principles"] if arm == "principles" else [])]):
        runner.run([sys.executable, "-I", conduct, *stage], project, timeout=12 * 3600)
    measures["after steps"] = measure(runner, project, base, ports, test_command)
    before = git(runner, project, "rev-parse", "HEAD")[1].strip()
    kept = json.loads((project / "building" / "slice-001" / "register.json").read_text(encoding="utf-8")) if (project / "building" / "slice-001" / "register.json").is_file() else {}
    one = ((kept.get("entries") or {}).get("test-one") or {}).get("value", "")
    tests = [line for line in git(runner, project, "ls-files")[1].splitlines() if re.search(r"(^|/)tests?/", line) and re.search(r"\.(test|spec)\.|test_", line)]
    before_passed = test_results(runner, project, one, tests) if one else {}
    runner.run([sys.executable, "-I", conduct, "end", SLICE, "--command", session], project, timeout=12 * 3600)
    after_passed = test_results(runner, project, one, tests) if one else {}
    measures["after fixes"] = measure(runner, project, base, ports, test_command)
    measures["fix changed"] = fix_changed(runner, project, before, after_passed, before_passed)
    (out / "measures.json").write_text(json.dumps(measures, indent=2) + "\n", encoding="utf-8")
    return measures


def main(arguments=None):
    parser = argparse.ArgumentParser(description="one run of one arm of the builder's comparison")
    parser.add_argument("arm", choices=ARMS)
    parser.add_argument("out")
    parser.add_argument("--clone", required=True)
    parser.add_argument("--session")
    parser.add_argument("--port", type=int)
    parser.add_argument("--standin-port", type=int)
    given = parser.parse_args(arguments)
    if pathlib.Path(given.out).exists():
        print(f"{given.out} is there already: each run is made in a new folder")
        return 1
    ports = (given.port, given.standin_port) if given.port and given.standin_port else None
    measures = run_arm(given.arm, given.out, given.clone, given.session or session_line(), ports)
    print(json.dumps(measures, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
