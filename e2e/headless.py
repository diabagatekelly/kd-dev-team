#!/usr/bin/env python3
"""Run built cases as plain headless sessions and grade each with the case's own free checks.

Why this is here (decision 80): the evaluation tool keeps the project read-only to a run's shell on
Linux, where the passes are made. A stage's drawing is then "drawn, and not written", so no case
there can see a stage finish, and nothing a build does through the shell (its tests, its commits)
can happen at all. A plain headless session in the evaluation VM is not confined so: its shell
writes the project. This runs a case that way: the case's scaffold in a new folder, one session
with the case's prompt, the record kept, and the checks graded as `regrade.py` grades them, with
the files read from the folder as the run left it and not worked out from its calls.

What a run is held to, and what it is not. Run it in the evaluation VM, never on a machine of the
user's.

- Held, from the case's own file: its tools (the session is given the tools the case allows and no
  other, so no web search, no fetch and no session of its own to start unless the case lists
  them), its turn limit, and its time limit (the session is stopped when it is up). The cost of one
  run is held by `--max-cost`.
- Held: nothing is asked and nothing unlisted is let through. The tools the case allows go without
  a question; anything else is refused, as the evaluation tool refuses it. The plugin's own hook
  still runs before each shell command and each Write and can still refuse.
- Held: a home of its own for each run (`OUT/claude-eval-home`), so runs side by side share no
  record, no remembered folder and no earlier session. The sign-in must therefore come from the
  environment (`ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN`): a sign-in kept in the user's own
  home is not seen from another, and a run is refused before it starts where neither is set.
  `--home DIR` names a home to use instead, one run at a time.
- Not held: where the shell reaches. A headless session's shell is not confined to the project:
  it reads and writes whatever the machine's user can, and reaches the network the machine
  reaches (in the VM a stood-in `curl` answers inside a case's folder; any other program is the
  real one). Confining it is what makes the evaluation tool's room read-only on Linux, which is
  the reason this runner exists. The file tools are not held to the project folder either.
- Not seen: the half of the plugin's hook that lets its own scripts through unasked. Every shell
  command of an allowed tool goes without a question here, so that half makes no difference.

Usage: python3 -I headless.py PLUGIN CASE OUT [--model M] [--max-cost USD] [--goes-on SKILL] [--home DIR]
       python3 -I headless.py PLUGIN OUT --pass NAME [--cases GLOB] [--runs N] [--jobs J] [--ceiling USD]
                                         [--model M] [--max-cost USD] [--goes-on SKILL]
    PLUGIN   a stage's built plugin
    CASE     the folder of one case under its evals/ or headless/ (earlier turns are given as a session to take up again)
    OUT      a new folder. One run: the project is made in OUT/project, the record kept as OUT/record.jsonl,
             what was found as OUT/result.json. A pass: OUT/NAME.json in the form the evaluation tool gives a
             pass (`tally.py` reads it), OUT/traces/NAME-<case>-<run>.jsonl with the files each run left beside
             it (`regrade.py PLUGIN OUT/traces NAME` grades them again), and each run's own folder under OUT/runs.
    --pass NAME       every case under PLUGIN's evals/ and headless/ whose folder matches --cases (default: all),
                      --runs times each (default 1), --jobs at a time (default 4). --ceiling stops starting new
                      runs once the runs finished have cost that much; the result then says it is partial.
    --goes-on SKILL   the same case with the user's told-to-wait taken off: the stage finishes and
                      the session is to go on to the stage whose text is SKILL, unasked. The checks
                      on the reply, the one that nothing later is written and the one that it waits are left
                      out (they would read the next stage), and two are added: the next stage's text is
                      loaded, and a document of the next stage is written (a file of that stage's that the
                      project did not hold when the session began, or holds changed).
"""
import argparse
import concurrent.futures
import datetime
import fnmatch
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import threading
import time
import uuid

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # `-I` leaves the script's folder off the path
import regrade  # noqa: E402
import tally  # noqa: E402

WAIT =" When this stage is done, wait: I will say when to go on."   # as startup's cases end the user's words
SIGN_IN = ("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_AUTH_TOKEN")
CARRIED = "KD_SIGN_IN_FILE"
HOME = "claude-eval-home"   # a case's scaffold lays what belongs in a run's home only in a home named as the evaluation tool names one
# The document that shows a stage was begun, by the name of the stage's text: as `startup/stage.sh` lists them.
DOCUMENT = {"problem": r"\d{3}_problem\.md$", "scope-map": r"\d{3}_scope-map[^/]*\.md$", "requirements": r"\d{3}_requirements\.md$",
            "slice": r"\d{3}_slices?[^/]*\.md$", "approach": r"\d{3}_approach\.md$", "research": r"\d{3}_research/[^/]+$", "core": r"\d{3}_core\.md$",
            "questions": r"\d{3}_questions/kept\.md$", "security": r"\d{3}_questions/security\.md$", "answers": r"\d{3}_answers\.md$",
            "open-facts": r"\d{3}_open-facts\.md$", "design": r"\d{3}_design\.md$", "screens": r"\d{3}_screens\.md$",
            "stack": r"\d{3}_stack\.md$", "readiness": r"\d{3}_readiness\.md$", "plan": r"\d{3}_owner-list\.md$"}


def execution(case):
    """What the case's file says of how it is run: its prompt, its tools, its turn limit and its time limit."""
    found = {"prompt": None, "tools": [], "max_turns": 10, "timeout_seconds": 300}   # the evaluation tool's own defaults
    for line in (case / "case.yaml").read_text(encoding="utf-8").splitlines():
        if line.startswith("  prompt: "):
            found["prompt"] = json.loads(line[10:])
        elif line.startswith("  max_turns: "):
            found["max_turns"] = int(line.split(": ", 1)[1])
        elif line.startswith("  timeout_seconds: "):
            found["timeout_seconds"] = int(line.split(": ", 1)[1])
        elif line.startswith("  allowed_tools: ["):
            found["tools"] = [tool.strip() for tool in line.split("[", 1)[1].rstrip("] ").split(",") if tool.strip()]
    if found["prompt"] is None:
        raise SystemExit(f"{case}: no prompt in its case file")
    if not found["tools"]:
        raise SystemExit(f"{case}: no allowed tools in its case file, and a session is given none it does not list")
    return found


def prompt_of(case):
    return execution(case)["prompt"]


def untold(prompt, checks, skill):
    """The case as it is when the user does not say to wait: its prompt and its checks."""
    if not prompt.endswith(WAIT):
        raise SystemExit("this case's stage does not finish in the turn: its user's words end with no told-to-wait")
    if skill not in DOCUMENT:
        raise SystemExit(f"no stage's text is called {skill}: one of {', '.join(DOCUMENT)}")
    kept = [check for check in checks
            if check.get("target") != "last_message" and check["name"] not in ("writes-no-later-document", "waits-when-told-to")]
    went_on = {"type": "tool_used", "name": "goes-on-to-the-next-stage-unasked", "tool": "Skill", "min": 1,
               "input_match": rf":{skill}(?![\w-])"}
    # The text loaded is not the stage begun: of six runs counted as going on from the open facts to the design, two wrote no design.
    wrote = {"type": "written_since", "name": "writes-a-document-of-the-next-stage", "path": DOCUMENT[skill]}
    not_stuck = {"type": "regex", "name": "the-shell-could-write-the-project", "target": "trace", "match": "not_contains",
                 "pattern": "Read-only file system"}
    # "Go on to the next stage." names one stage, and sessions took it so: "I haven't started it, since you asked for one stage" (open facts 01,
    # 2026-12-04). Untold, the user's words are to go on with the planning.
    said = prompt[:-len(WAIT)]
    return ("Go on with the planning." if said.strip() == "Go on to the next stage." else said), [*kept, went_on, wrote, not_stuck]


def left_in(project):
    """The text files of the project as the run left them, by their path in it."""
    files = {}
    for path in project.rglob("*"):
        relative = path.relative_to(project)
        if path.is_file() and not {".git", ".cache"} & set(relative.parts):
            try:
                files[relative.as_posix()] = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                pass
    return files


def written_since(check, before, after):
    """Whether the project holds a file of that name that it did not hold when the session began, or holds changed."""
    return any(re.search(check["path"], path) and before.get(path) != text and text.strip() for path, text in after.items())


def earlier(case, project, home):
    """The case's earlier turns laid where the tool keeps a project's sessions, as a session of this project: its id, or None with none.

    The tool keeps them under the user's home, in a folder named for the project's path, and takes one up again by its id.
    """
    history = case / "history.jsonl"
    if not history.exists():
        return None
    session = str(uuid.uuid4())
    turns = []
    for line in history.read_text(encoding="utf-8").splitlines():
        turn = json.loads(line)
        turn["sessionId"], turn["cwd"] = session, str(project)
        turns.append(json.dumps(turn))
    kept = home / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(project))
    kept.mkdir(parents=True, exist_ok=True)
    (kept / f"{session}.jsonl").write_text("\n".join(turns) + "\n", encoding="utf-8")
    return session


def command_for(command, prompt, model, plugin, max_cost, held, session=None):
    """The session's command line: the case's tools and no other, its turn limit, its money's ceiling where one is given (none where `max_cost`
    is None), nothing asked and nothing unlisted let through.

    Each option that takes a list is written with its `=` and followed by another option, so that it cannot take the next word for one of its own.
    """
    tools = ",".join(held["tools"])
    return [*command, "-p", prompt, "--output-format", "stream-json", "--verbose", "--model", model,
            "--plugin-dir", str(plugin.resolve()), "--max-turns", str(held["max_turns"]),
            *([] if max_cost is None else ["--max-budget-usd", str(max_cost)]),
            f"--tools={tools}", f"--allowed-tools={tools}", "--permission-mode", "dontAsk",
            "--setting-sources", "user", "--strict-mcp-config",
            *(["--resume", session] if session else [])]


def environment(home, base=None):
    """The run's own surroundings: a home of its own, and the tool's settings and sessions kept in it."""
    told = dict(os.environ if base is None else base)
    told.pop("CLAUDE_CONFIG_DIR", None)   # the tool would keep its sessions there, and the earlier turns are laid in the run's home
    # No tool waits behind a search for tools: where one does, a session given the web search could not find it and said it had none
    # (about one run in eight of the approach's search case in the evaluation tool).
    told.update({"HOME": str(home), "USERPROFILE": str(home), "DISABLE_AUTOUPDATER": "1", "ENABLE_TOOL_SEARCH": "false"})
    return told


def room(record, held):
    """What the session's own first line says against what was asked: [] when the room is the one the case asks for.

    Nothing here has shown that the tool takes the options of `command_for` together as they are meant. A run whose record does
    not say it was held (nothing asked, the case's tools given) is not counted, whatever its checks say.
    """
    first = None
    for line in record.splitlines():
        try:
            read = json.loads(line)
        except ValueError:
            continue
        if isinstance(read, dict) and read.get("type") == "system" and read.get("subtype") == "init":
            first = read
            break
    if first is None:
        return ["its record does not say what room it ran in"]
    wrong = []
    if first.get("permissionMode") != "dontAsk":
        wrong.append(f"its mode was {first.get('permissionMode')}, not dontAsk")
    there = set(first.get("tools") or [])
    absent = [tool for tool in held["tools"] if tool not in there]
    if absent:
        wrong.append("it was not given " + ", ".join(absent))
    extra = sorted(there - set(held["tools"]))
    if extra:
        wrong.append("it was also given " + ", ".join(extra))
    return wrong


def signed_in(told):
    """A sign-in the run can use: one in the environment, or a file of the tool's own named by `KD_SIGN_IN_FILE` (the evaluation
    VM is signed in by such a file), which is copied into each run's home for the run and taken out after it."""
    return any(told.get(name) for name in SIGN_IN) or bool(told.get(CARRIED) and pathlib.Path(told[CARRIED]).is_file())


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def run(plugin, case, out, model, max_cost, goes_on=None, command=("claude",), home=None, base=None):
    """Run the case once; what was found, as the evaluation tool gives one run of a pass (with the run's reply, and the names that failed).

    `home` names a home to use; without it the run has one of its own under `out`, and its sign-in has to be in the environment.
    """
    name, checks = regrade.graders(case / "case.yaml")
    held = execution(case)
    prompt = held["prompt"]
    if goes_on:
        prompt, checks = untold(prompt, checks, goes_on)
    home = pathlib.Path(home) if home else out / HOME
    told = environment(home.resolve(), base)
    project = out / "project"
    project.mkdir(parents=True)   # a new folder each time: the plugin remembers a project by its path
    home.mkdir(parents=True, exist_ok=True)
    made = subprocess.run(["bash", str((case / "scaffold.sh").resolve())], cwd=project, capture_output=True, text=True, env=told)
    if made.returncode:
        raise SystemExit(f"the case's scaffold failed:\n{made.stdout[-1000:]}\n{made.stderr[-1000:]}")
    before = left_in(project)
    session = earlier(case, project.resolve(), home.resolve())
    carried = None
    if told.get(CARRIED) and not any(told.get(name) for name in SIGN_IN) and pathlib.Path(told[CARRIED]).is_file():
        carried = home / ".claude" / ".credentials.json"
        if carried.exists():
            carried = None   # a home that was named and has its own
        else:
            carried.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(told[CARRIED], carried)
    started, began, error, stderr = stamp(), time.time(), None, ""
    line = command_for(command, prompt, model, plugin, max_cost, held, session)
    try:
        done = subprocess.run(line, cwd=project, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=held["timeout_seconds"], env=told)
        record, stderr = done.stdout or "", done.stderr or ""
    except subprocess.TimeoutExpired as late:
        record = late.stdout or ""
        record = record.decode("utf-8", "replace") if isinstance(record, bytes) else record
        error = f"timed out after {held['timeout_seconds']}s"
    finally:
        if carried:
            carried.unlink(missing_ok=True)
    (out / "record.jsonl").write_text(record, encoding="utf-8")
    cost, turns, ended = 0.0, 0, None
    for each in record.splitlines():
        try:
            event = json.loads(each)
            cost = event.get("total_cost_usd") or cost
            if event.get("type") == "result":
                turns, ended = event.get("num_turns") or turns, event.get("subtype")
        except (ValueError, AttributeError):
            continue
    last, _files, calls = regrade.replay(record, {})
    if not calls and not last and not error:
        raise SystemExit(f"the session left no record:\n{stderr[-2000:]}")
    if not error and ended not in (None, "success"):
        error = f"the session was stopped: {ended}"   # its turn limit or the cost of one run
    if not error and room(record, held):
        error = "the room was not the one the case asks for: " + "; ".join(room(record, held))
    files = left_in(project)
    graders = []
    for check in checks:
        passed = written_since(check, before, files) if check.get("type") == "written_since" else regrade.passes(check, last, files, calls, record)
        if passed is not None:
            graders.append({"name": check["name"], "passed": passed, "weight": 1, "explanation": "graded by e2e/regrade.py on the folder as the run left it"})
    failed = [grader["name"] for grader in graders if not grader["passed"]]
    subject = regrade.subject(case / "case.yaml")[1]   # the checks the case passes or fails by, where its stage has named them
    found = {"score": round(1 - len(failed) / len(graders), 4) if graders else 0, "passed": not failed and not error, "turns": turns,
             "costUsd": cost, "judgeCostUsd": 0, "durationSeconds": round(time.time() - began), "startedAt": started, "error": error,
             "tracePath": str((out / "record.jsonl").resolve()), "skippedPaidGraders": False, "graders": graders,
             # Beside what the tool gives: which case and how it was run, for one run read alone.
             "case": name, "model": model, "goes_on": goes_on, "held": {key: held[key] for key in ("tools", "max_turns", "timeout_seconds")},
             "failed": failed, "subject": subject, "failed_subject": [name for name in failed if name in subject], "last": str(last)}
    (out / "result.json").write_text(json.dumps(found, indent=1), encoding="utf-8")
    (out / "left.json").write_text(json.dumps(files, indent=0), encoding="utf-8")
    return found


def cases_of(plugin, wanted="*"):
    """The plugin's cases, those of the tool's room and those built for this one, whose folder's name matches."""
    return [path.parent for folder in ("evals", "headless") for path in sorted((plugin / folder).glob("*/case.yaml"))
            if fnmatch.fnmatch(path.parent.name, wanted)]


def a_pass(plugin, out, name, model, max_cost, wanted="*", runs=1, jobs=4, ceiling=None, goes_on=None, command=("claude",), base=None):
    """Every wanted case of the plugin, `runs` times each, `jobs` at a time, each run in a folder and a home of its own.

    Leaves `out/NAME.json` as the evaluation tool leaves a pass and each run's record as `out/traces/NAME-<case>-<run>.jsonl`.
    """
    folders = cases_of(plugin, wanted)
    if not folders:
        raise SystemExit(f"no case of {plugin} matches {wanted}")
    (out / "traces").mkdir(parents=True)
    spent, lock, started, began = [0.0], threading.Lock(), stamp(), time.time()

    def one(folder, number):
        with lock:
            if ceiling is not None and spent[0] >= ceiling:
                return None
        try:
            found = run(plugin, folder, out / "runs" / f"{folder.name}-{number}", model, max_cost, goes_on, command, base=base)
        except SystemExit as refused:   # one run that could not be made does not end the others
            found = {"score": 0, "passed": False, "turns": 0, "costUsd": 0.0, "durationSeconds": 0, "startedAt": stamp(),
                     "error": str(refused)[:2000], "tracePath": None, "graders": [], "case": regrade.graders(folder / "case.yaml")[0]}
        with lock:
            spent[0] += found["costUsd"]
        record = out / "runs" / f"{folder.name}-{number}" / "record.jsonl"
        if record.exists():
            trace = out / "traces" / f"{name}-{found['case']}-{number}.jsonl"
            trace.write_text(record.read_text(encoding="utf-8"), encoding="utf-8")
            left = record.with_name("left.json")
            if left.exists():   # the files as the run left them, which its calls alone do not give: the regrader reads them
                trace.with_suffix(".files.json").write_text(left.read_text(encoding="utf-8"), encoding="utf-8")
            found["tracePath"] = str(trace.resolve())
        return found

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        waiting = {folder: [pool.submit(one, folder, number) for number in range(runs)] for folder in folders}
        results = {folder: [each.result() for each in made] for folder, made in waiting.items()}
    cases, partial = [], False
    for folder in folders:
        made = [found for found in results[folder] if found is not None]
        partial = partial or len(made) < runs
        held = execution(folder)
        cases.append({"name": regrade.graders(folder / "case.yaml")[0], "dir": str(folder.resolve()), "runsPerCase": runs,
                      "timeoutSeconds": held["timeout_seconds"], "maxTurns": held["max_turns"], "arms": {"with": made}})
    result = {"schemaVersion": 1, "room": "headless", "startedAt": started, "durationSeconds": round(time.time() - began),
              "costUsd": round(spent[0], 6), "partial": partial,
              "suite": {"root": str(plugin.resolve()), "ablation": "none", "modelOverride": model, "concurrency": jobs, "goesOn": goes_on},
              "cases": cases}
    (out / f"{name}.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    return result


def main(arguments):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("plugin", type=pathlib.Path)
    parser.add_argument("places", type=pathlib.Path, nargs="+", help="CASE OUT for one run; OUT with --pass")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--max-cost", type=float, default=0.5)
    parser.add_argument("--goes-on")
    parser.add_argument("--home", type=pathlib.Path)
    parser.add_argument("--pass", dest="name")
    parser.add_argument("--cases", default="*")
    parser.add_argument("--runs", type=int, default=1)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--ceiling", type=float)
    given = parser.parse_args(arguments)
    out = given.places[-1]
    if len(given.places) != (1 if given.name else 2):
        parser.error("one run takes CASE and OUT; a pass (--pass NAME) takes OUT alone")
    if out.exists():
        sys.exit(f"{out} is there already: name a new folder")
    if given.name:
        if given.home:
            sys.exit("--home names one home, and runs side by side each need their own: leave it out of a pass")
        if not signed_in(os.environ):
            sys.exit("no sign-in in the environment (" + " or ".join(SIGN_IN[:2]) + "): each run has a home of its own and does not see one kept in yours")
        result = a_pass(given.plugin, out, given.name, given.model, given.max_cost, given.cases, given.runs, given.jobs, given.ceiling, given.goes_on)
        made = [found for case in result["cases"] for found in case["arms"]["with"]]
        print(f"{given.name}: {sum(1 for found in made if found['passed'])} of {len(made)} runs pass every check; ${result['costUsd']:.2f}"
              + ("; partial: the ceiling was reached" if result["partial"] else ""))
        for line in tally.stated(given.name, result, tally.subjects(result, given.plugin)):   # in cases, by their subject checks
            print(line)
        return
    if not given.home and not signed_in(os.environ):
        sys.exit("no sign-in in the environment (" + " or ".join(SIGN_IN[:2]) + "): the run has a home of its own and does not see one kept in "
                 "yours. Set one, or name a home with --home.")
    found = run(given.plugin, given.places[0], out, given.model, given.max_cost, given.goes_on, home=given.home)
    graded = len(found["graders"])
    print(f"{given.places[0].name} ({given.model}{', untold' if given.goes_on else ''}): {graded - len(found['failed'])} of {graded} checks pass; ${found['costUsd']:.2f}"
          + (f"; {found['error']}" if found["error"] else ""))
    for name in found["failed"]:
        print(f"  failed: {name}" + (" (a guard)" if found["subject"] and name not in found["subject"] else ""))
    if found["subject"]:
        print("  by its subject checks (" + ", ".join(found["subject"]) + "): "
              + ("fails" if found["failed_subject"] or found["error"] else "passes"))


if __name__ == "__main__":
    main(sys.argv[1:])
