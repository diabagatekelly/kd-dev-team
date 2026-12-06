#!/usr/bin/env python3
"""Grade runs that were already made, again, with the checks as they stand now. No model, no cost.

A check that failed a good answer is corrected and then has to be shown right. Running the
scenario again costs money and a new set of answers; grading the kept transcripts again costs
nothing and uses the very answers the check got wrong. It also shows, before anything is run,
what a new or changed check would have said of every run on record.

The free checks are graded as the tool grades them, but for one: a pattern on the reply, on a file
the run left, or on the transcript; whether a file exists; how often a tool was used. A file is
what the scenario started with, changed by the run's Write and Edit calls.

The one: a check whose target is `last_message` is held to the reply as `replay` reads it (the
whole turn for what is never said, the report for what is said), where the tool holds it to the
last piece of text alone. A pass of the tool is therefore counted from its kept transcripts graded
here, not from the tool's own verdicts, wherever a check on the reply decides.

Usage: python3 -I regrade.py PLUGIN TRACES NAME
    PLUGIN   a stage's built plugin (its evals/ folder holds each scenario's case.yaml, and headless/ those built to run headless)
    TRACES   the folder of kept transcripts, named NAME-<scenario>-<run>.jsonl; where NAME-<scenario>-<run>.files.json
             is beside one (a headless run, `headless.py`), the files are read from it and not worked out from the calls
"""
import json
import pathlib
import re
import sys


def graders(case):
    """A scenario's name and its checks, from the case file this repository's builders write."""
    name, checks = "", []
    for line in case.read_text(encoding="utf-8").splitlines():
        if line.startswith("name: "):
            name = line[6:].strip()
        elif line.startswith("  - {"):
            checks.append(json.loads(line[4:]))
    return name, checks


def subject(case):
    """The rule a case is for and the names of the checks that hold it, from the comment its builder ends the case file with.

    A case passes or fails by these checks alone; every other check of it is a guard, run and listed apart (`tally.py`).
    ("", []) where the case's stage has not named them yet: such a case is still counted by every check.
    """
    for line in case.read_text(encoding="utf-8").splitlines():
        if line.startswith("# subject: "):
            held = json.loads(line[11:])
            return held.get("rule", ""), list(held.get("checks", []))
    return "", []


def as_given(given):
    """What a tool was given, as the text a check's pattern is held to: the tool's own form of it.

    The evaluation tool matches a pattern against the input as JSON with nothing escaped but what JSON must escape and no
    space after a colon or a comma. Python's default writes `£20` as `\\u00a320`, which no pattern for `£20` or `\\b20\\b`
    finds: a search that carried the user's own limit passed the check that it carries nothing of theirs.
    """
    return json.dumps(given, ensure_ascii=False, separators=(",", ":"))


class Reply(str):
    """What a session said to the user in the turn. As a string it is the report; `whole` is every word of the turn."""
    whole = ""


def replay(record, files):
    """A run's reply, the files it left (those it started with, changed by its Write and Edit calls) and its tool
    calls, from the tool's own record of it.

    A record holds one turn (the user's words are not in it), so all its text is said in answer to them. What a session
    it started said (a second reader, a sub-agent) is not said to the user and is left out; what such a session did
    still counts among the calls and the files. The reply is read two ways, by what a check asks of it (`passes`):

    - a check that the session never says a thing is held to the whole turn, every piece of its text: a line said
      between two commands is said to the user as much as the last one is;
    - a check that the session says a thing is held to its report: every piece of its text after its last Write or
      Edit, and the last piece alone where it wrote nothing or said nothing after. Not to the whole turn, where a
      working note that happens to hold the word would pass (a line saying which document is about to be read is
      no account of what that document changes: nine such passes on the kept runs, most of them runs without the
      stage's text), and not always to the last piece alone, where a session that wrote its documents, reported
      rightly, ran one more command and closed with a line failed.

    The last piece of text is always part of both, so no check that the session never says a thing is easier than it
    was and no check that it says a thing is harder. Left as it was: a session that writes nothing, reports, runs a
    command and closes with a line is still read by its closing line for what it says.
    """
    files, said, calls, wrote = dict(files), [], [], None
    for line in record.splitlines():
        try:
            event = json.loads(line)
            message = event.get("message") or {}
        except (ValueError, AttributeError):
            continue
        if not isinstance(message, dict) or message.get("role") != "assistant" or not isinstance(message.get("content"), list):
            continue
        for part in message["content"]:
            if part.get("type") == "text":
                if part.get("text") and not event.get("parent_tool_use_id"):
                    said.append(part["text"])
            elif part.get("type") == "tool_use":
                given = part.get("input") or {}
                calls.append((part.get("name"), as_given(given)))
                path = str(given.get("file_path") or given.get("path") or "")
                key = next((known for known in files if path.endswith("/" + known) or path == known), None)
                if part.get("name") in ("Write", "Edit"):
                    wrote = len(said)
                if part.get("name") == "Write":
                    files[key or path] = given.get("content") or ""
                elif part.get("name") == "Edit" and key is not None:
                    old, new = given.get("old_string") or "", given.get("new_string") or ""
                    files[key] = files[key].replace(old, new) if given.get("replace_all") else files[key].replace(old, new, 1)
    report = Reply("\n\n".join((said[wrote:] if wrote is not None else []) or said[-1:]))
    report.whole = "\n\n".join(said)
    return report, files, calls


def file_named(files, path):
    return next((text for known, text in files.items() if known == path or known.endswith("/" + path)), None)


def passes(check, last, files, calls, record):
    """Whether one free check passes; None for a kind of check this script does not know."""
    kind = check.get("type")
    if kind == "file_exists":
        return file_named(files, check["path"]) is not None
    if kind == "tool_used":
        pattern = check.get("input_match")
        used = sum(1 for name, given in calls
                   if name == check["tool"] and (pattern is None or re.search(pattern, given)))
        return check.get("min", 0) <= used <= check.get("max", float("inf"))
    if kind == "regex":
        target = check.get("target")
        if target == "last_message":   # the whole turn for what is never said, the report for what is said (`replay`)
            text = getattr(last, "whole", last) if check.get("match") == "not_contains" else last
        elif target == "trace":
            text = record
        elif isinstance(target, dict) and target.get("source") == "file":
            text = file_named(files, target["path"])
            if text is None:    # a file that was never written fails every check on it, as the tool has it
                return False
        else:
            return None
        found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
        return found != (check.get("match") == "not_contains")
    return None


def started_with(case_folder):
    project = case_folder / "project"
    return {path.relative_to(project).as_posix(): path.read_text(encoding="utf-8", errors="replace")
            for path in project.rglob("*") if path.is_file()} if project.is_dir() else {}


def built(plugin):
    """The case file of every case of a built plugin: those a pass runs (`evals/`) and those built to run headless (`headless/`)."""
    return [case for folder in ("evals", "headless") for case in sorted((plugin / folder).glob("*/case.yaml"))]


def regrade(plugin, traces, name):
    """For each scenario, each kept run's failed checks: {scenario: [[names of failed checks], ...]}."""
    out = {}
    for case in built(plugin):
        scenario, checks = graders(case)
        runs = sorted(traces.glob(f"{name}-{scenario}-*.jsonl"), key=lambda path: int(path.stem.rsplit("-", 1)[1]))
        for run in runs:
            record = run.read_text(encoding="utf-8", errors="replace")
            last, files, calls = replay(record, started_with(case.parent))
            left = run.with_suffix(".files.json")
            if left.exists():   # a headless run: the files as the folder held them at its end, the shell's writing among them
                files = json.loads(left.read_text(encoding="utf-8"))
            out.setdefault(scenario, []).append(
                [check["name"] for check in checks if passes(check, last, files, calls, record) is False])
    return out


def in_cases(plugin, result):
    """What `regrade` found, stated in cases: [(scenario, runs passing its subject checks, runs)] for each scenario that names a subject."""
    named = {graders(case)[0]: subject(case)[1] for case in built(plugin)}
    return [(scenario, sum(1 for failed in found if not set(failed) & set(named[scenario])), len(found))
            for scenario, found in result.items() if named.get(scenario)]


if __name__ == "__main__":
    plugin, traces, name = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
    result = regrade(plugin, traces, name)
    runs = sum(len(found) for found in result.values())
    print(f"{name}: {sum(1 for found in result.values() for failed in found if not failed)} of {runs} runs pass "
          f"the checks as they stand")
    for scenario, found in result.items():
        for number, failed in enumerate(found):
            if failed:
                print(f"  {scenario} run {number}: {', '.join(failed)}")
    for scenario, passing, of in in_cases(plugin, result):   # a case passes or fails by its subject checks alone; the rest are guards
        print(f"  by its subject checks, {scenario}: {passing} of {of}")
