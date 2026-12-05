#!/usr/bin/env python3
"""Count one pass of a stage from the tool's own result: runs that pass every check, runs that
pass every check but those of form (named `form-...`: what nothing tells a bare model to write),
the cost, and each run's failed checks by name. No model, no cost.

Where a case names its subject (the one rule it is for and the one to three checks that hold it:
the comment its builder ends the case file with, `regrade.subject`), the pass is also stated in
cases, by those checks alone: a case's runs that pass its subject checks, of its runs. Every other
check is a guard: one that failed is listed apart and is no part of whether the case passes. A
case that names no subject is counted by every check, and said to be.

The subject is read from the case's own folder: the one the result names where it is still there
(a pass counted where it was made), or the same case under PLUGIN.

Usage: python3 -I tally.py [--cases PLUGIN] RESULT.json [RESULT.json ...]
    --cases PLUGIN   the stage's built plugin, where the results were made elsewhere
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # `-I` leaves the script's folder off the path
import regrade  # noqa: E402

ENOUGH = (4, 5)   # a case holds at four runs of five


def tally(result):
    """(runs, runs passing every check, runs passing all but the checks of form, cost,
    [(case, run, [failed checks])]) for one result of `claude plugin eval`."""
    runs = passed = held = 0
    failures = []
    for case in result.get("cases", []):
        for number, run in enumerate(case.get("arms", {}).get("with", [])):
            failed = [grader["name"] for grader in run.get("graders", []) if not grader.get("passed")]
            if run.get("error") and not failed:
                failed = ["the run itself: " + str(run["error"])[:80]]
            runs += 1
            passed += not failed
            held += all(name.startswith("form-") for name in failed)
            if failed:
                failures.append((case.get("name", "?"), number, failed))
    return runs, passed, held, round(result.get("costUsd") or 0.0, 2), failures


def subjects(result, plugin=None):
    """Each case's subject checks, by the case's name: from the folder the result names, or the same case of `plugin`. No entry where none is named."""
    built = {}
    if plugin is not None:
        for file in sorted(pathlib.Path(plugin).glob("*/*/case.yaml")):
            built[regrade.graders(file)[0]] = file
    found = {}
    for case in result.get("cases", []):
        name = case.get("name", "?")
        there = pathlib.Path(case["dir"]) / "case.yaml" if case.get("dir") else None
        file = built.get(name) or (there if there is not None and there.is_file() else None)
        checks = regrade.subject(file)[1] if file else []
        if checks:
            found[name] = checks
    return found


def by_subject(result, named):
    """The pass stated in cases: ([(case, runs passing its subject checks, its runs, whether a subject was named,
    [(run, [failed subject checks])])], {guard: [(case, run)] where it failed}).

    A run that did not finish fails its case whatever its checks say. A case with no subject named is counted by every check.
    """
    cases, guards = [], {}
    for case in result.get("cases", []):
        name = case.get("name", "?")
        subject = named.get(name)
        runs = case.get("arms", {}).get("with", [])
        passing, failures = 0, []
        for number, run in enumerate(runs):
            failed = [grader["name"] for grader in run.get("graders", []) if not grader.get("passed")]
            graded = {grader["name"] for grader in run.get("graders", [])}
            mine = [check for check in failed if subject is None or check in subject]
            if subject:
                mine += [f"{check} (not graded)" for check in subject if check not in graded and not run.get("error")]
            if run.get("error"):
                mine = mine + ["the run itself: " + str(run["error"])[:80]]
            for check in failed:
                if subject is not None and check not in subject:
                    guards.setdefault(check, []).append((name, number))
            passing += not mine
            if mine:
                failures.append((number, mine))
        cases.append((name, passing, len(runs), subject is not None, failures))
    return cases, guards


def holds(passing, runs):
    """Whether a case holds: every run of fewer than five, four of five."""
    return runs > 0 and passing * ENOUGH[1] >= runs * ENOUGH[0] if runs >= ENOUGH[1] else runs > 0 and passing == runs


def stated(name, result, named):
    """The lines that state one pass in cases."""
    cases, guards = by_subject(result, named)
    if not any(has for _name, _passing, _runs, has, _failures in cases):
        return []
    lines = [f"{name} by subject checks: {sum(1 for _n, passing, runs, _h, _f in cases if holds(passing, runs))} of {len(cases)} cases hold"]
    for case, passing, runs, has, failures in cases:
        lines.append(f"  {case}: {passing} of {runs}" + ("" if has else " (no subject named: by every check)")
                     + "".join(f"; run {number}: {', '.join(failed)}" for number, failed in failures))
    if guards:
        lines.append("  guards that failed, counted in no case:")
        lines += [f"    {check}: " + ", ".join(f"{case} run {number}" for case, number in where) for check, where in sorted(guards.items())]
    return lines


if __name__ == "__main__":
    arguments, plugin = sys.argv[1:], None
    if arguments[:1] == ["--cases"]:
        plugin, arguments = arguments[1], arguments[2:]
    for path in arguments:
        result = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        runs, passed, held, cost, failures = tally(result)
        print(f"{pathlib.Path(path).stem}: {passed} of {runs} pass every check; {held} of {runs} but for form; ${cost}")
        for case, number, failed in failures:
            print(f"  {case} run {number}: {', '.join(failed)}")
        for line in stated(pathlib.Path(path).stem, result, subjects(result, plugin)):
            print(line)
