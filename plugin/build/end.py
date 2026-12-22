#!/usr/bin/env python3
"""The scripts when a slice stands (stages 18 and 19): each check a command of its own, and one that runs them all and keeps one record.

    python3 -I end.py done SLICE          every row of the register held by a test that ran and passes; the README followed from its first
                                          command on a clean clone; no comment citing a planning file (but a fake's naming the research its
                                          replies were copied from, which the design asks of it); what the design keeps for later slices is
                                          there; no test reads today's date
    python3 -I end.py brought SLICE       what the code brought that the plan does not name: packages (the manifest), settings (the register's
                                          entries, and the code where a reader is written for its language), log fields (the log the product
                                          wrote while the build's tests ran, in a clean copy), routes (a small reader for Python; "not read"
                                          for a stack with none)
    python3 -I end.py imports SLICE       who may import whom, from the design's parts and what each `Uses:`, and no import cycle when the
                                          code runs: the gate's own check at every step (`builder.py`), run again
    python3 -I end.py ports SLICE         each port the build fixes in its text: one its tests write fixed, and the product's own where no
                                          made-up setting holds it; two runs side by side cannot both hold one
    python3 -I end.py outside SLICE       each outside system's address the plan's research names, written in the product's code but through
                                          its setting: grave, as a test and a stand-in cannot put another there
    python3 -I end.py gaps SLICE          each gap a builder met that the plan's planner did not answer: built on the builder's reading
    python3 -I end.py scans SLICE [--advisories FILE]
                                          a secret in any commit of the branch; a value of a file of the owner's that `sources.md` lists; the
                                          lockfile held by the install, in a clean copy; each pinned version against a saved advisory list
                                          (FILE, else `advisories.json` in the build's folder)
    python3 -I end.py once SLICE          each check the stack runs once a slice, at its end (its security reading, its advisories and licences):
                                          the row's own command run once in the project, and each place it refuses a finding; a row not picked
                                          is said as not run, with the stack's reason
    python3 -I end.py screens SLICE      each page the build's tests saved for a state (`building/SLICE-NAME/pages/STATE.html`), measured as
                                          planning measured its pages, captured in the browser (`captures/STATE.png`), and every state the
                                          register's rows name reached
    python3 -I end.py journeys SLICE     where the stack picks the journeys: each journey file (under the register's `journeys-at`, marked
                                          `kd-journey: J1`) run once, alone, by `journey-one` on a clean copy of the head with the made-up
                                          settings; its video and trace kept in building/SLICE-NAME/journeys/J1/ (`video.webm`, `trace.zip`),
                                          passed or not, and for each row it names as a step a still frame (`frames/ROW.jpg`, the picture the
                                          trace holds at the step's end, taken out with Python's own zipfile: no tool is needed) and its
                                          moment in seconds from the video's start; one record, `journeys.json`, beside `end.json`, with each
                                          row no screen shows and the tests that hold it. A journey that fails is a finding (grave where a row
                                          it shows is of high harm); a shown row with no frame is one. Where the stack picks none: not run,
                                          with its reason. The files are carried to the owner's project folder by `steer.py`, never committed
    python3 -I end.py compare SLICE KEPT [--captures NOW]
                                          the captures kept at an earlier slice's merge (the folder KEPT) beside those of this one (NOW, else the
                                          build's `captures/`): a difference on a state no row of this slice names is a failure; on one a row
                                          names, it is listed for the owner as before and after
    python3 -I end.py tests SLICE         the slice's tests as built, measured, for the tests reader and the pull request:
                                          lines of tests and of helpers among them to lines of the product; the files among the tests that
                                          carry no mark and are no helper (a placeholder left in); lines that start the test runner on tests;
                                          top-level helpers whose body is in several files, and test files alike but for their quoted texts
                                          and numbers; assertions whose expected value is a pattern, markup, styling or prose of four words or
                                          more, per test, against a bar of 0.30 (kad's `test-quality-review`); those that expect markup or
                                          styling, each; every line that fakes something and what it stands for (the gate's list, `builder.py
                                          fakes`, and a function of the product swapped on an object); today's date or the clock read. Each
                                          measure says what it cannot see. Read as text, in any language; over the files the branch changed.
                                          Four are raised as findings too, never grave, one a file or a group with what to do: a file
                                          with no mark that is no helper, a test that starts the runner on tests, assertions expecting
                                          markup or styling, test files alike but for their values
    python3 -I end.py mutation SLICE      the mutation tool (mutmut) once, on the tests that import the code and start nothing (a criterion's or
                                          a branch's), over the code the slice's commits changed; its survivors are findings, each with its file,
                                          line and the nearest row. Beside them, what the builder's script recorded at each step's gate, each
                                          with its file and row: the tests never seen failing on what they assert (held already and passing
                                          without the step's code, failed by an error, not reached), those written after their code, the rows
                                          built before their tests, the marks shortened since their red, the limits knowingly not met
    python3 -I end.py all SLICE [--kept KEPT] [--advisories FILE]
                                          each of these in that order (compare only where KEPT is given), and one record of them all,
                                          `building/SLICE-NAME/end.json`

SLICE is the slice's folder, for example planning/slice-001. Every command is run inside the project's VM, in its copy of the project: what a
builder wrote is run nowhere else. `scans` alone may be run outside it too, where the owner's own files can be read; the lockfile is then not tried.

Every check gives its findings in one form, the finding format of `design/end-evals.md`, section 3: each names its place (a file and line, or an
address), what is wrong, what a person would meet, the command that showed it and whether that command was run. Beside its findings each check
says what it looked at and what it could not look at and why ("not run"): no check is silent about what it did not do. A check that cannot be
answered at all is a refusal, in one line.

The exit is 0 where nothing was found, 1 where something was found or a command refused, 2 for a command not written as above.

Settled here where the pages are silent, and said where each is used: a row is held by a test that ran when a file marked `kd-holds: ROW`
passes alone by the register's `test-one`; a README's commands are the lines of its fenced blocks of shell; a comment cites a planning file
where it names the planning folder or a planning document's file name; what the design keeps for later is checked by the names it writes
in backticks, and read by hand where it writes none; a log is "output" (what the product prints, caught through `.kd/entries.json`'s
`start`) or a file in the clean copy; a log field is a key of a line of JSON or a `name=` of a line of text, and one the plan keeps out of
its log (`the X is kept out of the log`) is a finding even where the plan names it; a route is a path an `if` of a handler's `do_` method
compares a part of the request's path with, or a framework's decorator names, and it is named where its first part is the first part of an
address the register's entries or the plan's documents write; a module belongs to the part whose title holds its name (the wiring part's
for `__main__`); the saved advisory list is JSON (below); a capture is a PNG, and what passes as no difference is `no_difference`, its
figures in one place, to be settled on real pages.

    advisories.json     {"advisories": [{"id": "...", "package": "NAME", "versions": ["1.2.3", ...], "says": "..."}]}

No model, no cost. The browser and the mutation tool are each behind one function the unit tests replace (`capture`, `measure`, `mutate`).
"""
import ast
import contextlib
import difflib
import importlib.util
import json
import os
import pathlib
import re
import shlex
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import tomllib
import urllib.parse
import zlib

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = _load("builder", _HERE / "builder.py")
start, register, last = builder.start, builder.register, builder.last
source = _load("source", _HERE.parent / "startup" / "source.py")       # reads a file of the owner's where it is, never a cell shown
sessions = _load("sessions", _HERE / "sessions.py")
planner = _load("planner", _HERE / "planner.py")
Refused = builder.Refused

RECORD, PAGES, CAPTURES, ADVISORIES = "end.json", "pages", "captures", "advisories.json"
JOURNEYS, JOURNEYED, FRAMES = "journeys", "journeys.json", "frames"       # each journey's video, trace and frames in `journeys/J1/`; the record beside end.json
ORDER = ("done", "brought", "imports", "ports", "outside", "gaps", "scans", "once", "screens", "journeys", "compare", "tests", "mutation")
JOURNEY_MARK = re.compile(r"\bkd-journey:[ \t]*([\w-]+)")
# What passes as no difference between two captures of one state: a share of the pixels at most, each pixel told apart only where a channel
# moves by more than CHANNEL. Provisional, to be settled on the reference's own pages (`design/end-evals.md`, section 4): written once, here.
CHANNEL, SHARE = 2, 0.0005
SHELL = {"", "sh", "bash", "shell", "zsh", "console", "terminal"}
FENCE = re.compile(r"^\s*(```|~~~)\s*([\w+-]*)")
README = re.compile(r"^readme(\.md|\.markdown|\.txt|\.rst)?$", re.I)
TODAY = re.compile(r"\b(date\.today|datetime\.(now|utcnow|today)|time\.(localtime|gmtime)|Date\.now|new Date\(\s*\)|LocalDate\.now|Instant\.now|"
                   r"LocalDateTime\.now|time\.Now|Time\.now|DateTime\.(Now|Today|UtcNow))\b")
OPENERS = ("#", "//", "/*", "<!--")
RESEARCH = re.compile(r"(?:^|/)(?:\d{3}_research|pages|\d{3}_tests|\d{3}_tested\.md)(?:/|$)")      # what a fake may cite of the plan: its research
LOG_IS_OUTPUT = re.compile(r"(standard )?(output|stdout|stderr)\b", re.I)
KEPT_OUT = re.compile(r"\b(?:the|a|an|her|his|their|its)\s+([A-Za-z_][\w ]{0,40}?)\s+(?:is|are)\s+kept out of (?:the log|the logs|what the product logs)", re.I)
SEGMENT = re.compile(r"/?[A-Za-z0-9][\w.~-]*(/[\w.~{}-]+)*/?")
DECORATED = {"route", "get", "post", "put", "patch", "delete", "api_route", "websocket"}
STARTS = re.compile(r"\bsubprocess\b|\bPopen\b|\bos\.system\b|\bsocket\b|\bhttp\.client\b|\burllib\.request\b|\bwebbrowser\b|\bmultiprocessing\b")
RESULT = re.compile(r"^\s*([\w.ǁ]+__mutmut_\d+)\s*:\s*(.+?)\s*$")
TEE = '''import subprocess, sys
capture = open(sys.argv[1], "ab")
process = subprocess.Popen(sys.argv[2], shell=True, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
for line in process.stdout:
    sys.stdout.buffer.write(line)
    sys.stdout.buffer.flush()
    capture.write(line)
    capture.flush()
sys.exit(process.wait())
'''


# --- one form for every finding ---------------------------------------------------------------------------------

def found(check, says, meets="", *, file="", line=0, address="", command="", run=False, row="", grave=False, commit=""):
    """A finding, in the form `design/end-evals.md` section 3 asks of every reader and script: its place, what is wrong, what a person would meet,
    the command that showed it, and whether that command was run."""
    place = address or (f"{file}:{line}" if file and line else file) or (f"the register's row {row}" if row else "the project")
    return {"check": check, "place": place, "file": file, "line": line, "address": address, "commit": commit, "row": row,
            "says": says, "meets": meets, "command": command, "run": run, "grave": grave}


def result(check, findings, looked, not_run=(), **more):
    return {"check": check, "findings": findings, "looked at": looked, "not run": list(dict.fromkeys(not_run)), **more}


def ours(read, check):
    """This script's own command for a check, as it is given in a finding."""
    return f"python3 -I end.py {check} {start.relative(read, read['folder'])}"


def say(each, out):
    print(f"\n## {each['check']}", file=out)
    for one in each["findings"]:
        print(f"- FOUND{' (grave)' if one['grave'] else ''}: {one['place']}{' in commit ' + one['commit'][:7] if one['commit'] else ''}: {one['says']}", file=out)
        if one["meets"]:
            print(f"  a person meets: {one['meets']}", file=out)
        print(f"  shown by: {one['command'] or 'reading, no command'} ({'run' if one['run'] else 'not run'})", file=out)
    for key in ("shown to the owner", "new", "not reached"):
        for one in each.get(key, []):
            print(f"- {key.upper()}: " + ", ".join(f"{name} {value}" for name, value in one.items()), file=out)
    for line in tests_said(each["measures"]) if each.get("measures") else []:
        print(line, file=out)
    for one in each["not run"]:
        print(f"- NOT RUN: {one}", file=out)
    print(f"Looked at: {each['looked at']}", file=out)


# --- what the project holds ---------------------------------------------------------------------------------------

@contextlib.contextmanager
def clean_copy(machine, commit="HEAD"):
    """A new folder holding what the commit holds and nothing else, as the gate makes one; taken away after."""
    with tempfile.TemporaryDirectory(prefix="kd-end-") as folder:
        copy = pathlib.Path(folder).resolve() / "copy"
        code, said = machine.git("worktree", "add", "--detach", str(copy), commit)
        if code != 0:
            raise Refused(f"a clean copy of {commit} could not be made ({last(said)}): it is put right in the VM's copy, and the command run again")
        try:
            yield copy
        finally:
            machine.git("worktree", "remove", "--force", str(copy))
            machine.git("worktree", "prune")


def since(machine, kept):
    """The files the branch changed since it was made, committed or not; None where the register does not say where it was made.
    What was there before (an earlier slice's, the helper the plan's own commit holds) is not this slice's to answer for, and nor is the build's own
    helper the start laid, while it is the build's copy byte for byte (`start.helper_of`)."""
    base = kept.get("from", "")
    if not base:
        return None
    code, said = machine.git("diff", "--name-only", "--no-renames", base)
    others = machine.git("ls-files", "--others", "--exclude-standard")[1]
    if code != 0:
        raise Refused(f"git could not say what the branch changed since {base[:7]} ({last(said)}): it is put right in the VM's copy, and the command run again")
    laid = {path for path in (kept.get("helper") or {}).get("laid", []) if (machine.project / path).is_file()
            and (machine.project / path).read_bytes() == (start.HELPER_FROM / pathlib.PurePosixPath(path).name).read_bytes()}
    return (set(said.splitlines()) | set(others.splitlines())) - laid


def plan_text(read):
    """Every document of the slice's plan and of the planning folder above it, as one text."""
    texts = []
    for path in sorted(read["planning"].rglob("*")):
        inside = path.relative_to(read["planning"]).as_posix()
        if path.is_file() and (path.parent == read["planning"] or inside.startswith(read["folder"].name + "/")):
            try:
                texts.append(path.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError):
                continue
    return "\n".join(texts)


def plain(words):
    return " ".join(re.sub(r"[_\-./]+", " ", words.lower()).split())


def named(word, text):
    """Whether the plan's words (`plain`) name this, as a whole word or words."""
    return bool(plain(word)) and bool(re.search(rf"(?<![a-z0-9]){re.escape(plain(word))}(?![a-z0-9])", text))


def line_of(text, words):
    """The number of the first line holding these words, from 1, or 0."""
    return next((at for at, line in enumerate(text.splitlines(), 1) if words in line), 0)


def entry(kept, name):
    return (kept["entries"].get(name) or {}).get("value", "").strip()


def quoted(word):
    return subprocess.list2cmdline([word]) if os.name == "nt" else shlex.quote(word)


# --- the done check -------------------------------------------------------------------------------------------------

def readme_commands(text):
    """[(its line, the command)] of a README: each line of a fenced block of shell, in order; in a console's block only the lines after `$`."""
    found_, fence, lines = [], None, text.splitlines()
    held = ""
    for at, line in enumerate(lines, 1):
        opened = FENCE.match(line)
        if opened and fence is None:
            fence = opened.group(2).lower()
            continue
        if opened:
            fence = None
            continue
        if fence is None or fence not in SHELL:
            continue
        bare = line.strip()
        if fence in ("console", "terminal"):
            if not bare.startswith("$ "):
                continue
        if not bare or bare.startswith("#"):
            continue
        bare = re.sub(r"^\$\s+", "", bare)
        if bare.endswith("\\"):
            held += bare[:-1] + " "
            continue
        found_.append((at, (held + bare).strip()))
        held = ""
    return found_


def follow_readme(read, machine, kept, check):
    """The README followed from its first command on a clean clone of the commit: [findings], [not run], what was looked at."""
    names = [path for path in builder.files(machine) if "/" not in path and README.match(path)]
    if not names:
        return [found(check, "the project has no README: a stranger cannot get from a clone to a running product and its checks",
                      "nothing says how to install, check or start it", command=ours(read, check))], [], "no README"
    name = names[0]
    commands = readme_commands(start.text_of(read, name) or "")
    if not commands:
        return [found(check, f"{name} gives no command in a fenced block of shell: nothing can be followed from it",
                      "a stranger is told no command to run", file=name, command=ours(read, check))], [], f"{name}: no command"
    started, address = entry(kept, "start"), entry(kept, "address")
    with clean_copy(machine) as copy:
        for at, command in commands:
            if started and command == started:
                was = machine.project
                machine.project = copy
                try:
                    process = machine.begin(command)
                    up = machine.answers(process, address) if address else False
                    words = machine.end(process)
                finally:
                    machine.project = was
                if not up:
                    return [found(check, f"`{command}`, the README's command that starts the product, gives no answer at {address or 'the register`s address'} "
                                         f"on a clean clone: {words}", "a stranger who follows the README has no product to open",
                                  file=name, line=at, command=command, run=True)], [], f"{name}: {len(commands)} commands, stopped at line {at}"
                continue
            code, said = machine.vm(command, timeout=900, at=copy)
            if code != 0:
                return [found(check, f"`{command}` fails on a clean clone: {last(said)}", "a stranger who follows the README is stopped there",
                              file=name, line=at, command=command, run=True)], [], f"{name}: {len(commands)} commands, stopped at line {at}"
    return [], [], f"{name}: its {len(commands)} commands followed in order on a clean clone, each passing"


def research_cited(line, at):
    """Whether what a line cites from `at` is research a fake's reply was copied from: a research stage's file, a page research kept, or the kept
    output of a test of an open fact. Section 4 of the design asks each reply of a fake to name it."""
    cited = re.match(r"[\w./-]*", line[at:]).group(0).rstrip(".")
    return bool(RESEARCH.search(cited))


def cites_planning(read, machine, check, changed=None):
    """A comment of the code or the tests the branch changed that names a planning file: the cold copy holds none of them. A fake's file naming the
    research its replies were copied from is not one: the design asks it to (met on the playhouse's reference build)."""
    folder = start.relative(read, read["planning"])
    cites = re.compile(rf"(?<![\w/]){re.escape(folder)}/|\b\d{{3}}_[a-z][\w-]*\.(md|html)\b")
    findings, looked, research = [], 0, 0
    for path in builder.code_files(read, machine) + builder.code_files(read, machine, tests=True):
        text = start.text_of(read, path) if changed is None or path in changed else None
        if text is None:
            continue
        looked += 1
        lines, faking = text.splitlines(), any(mark["kind"] == "fake" for mark in builder.marks(text, []))
        comment, _known = builder.comments(path, lines)
        for at, line in enumerate(lines):
            for hit in cites.finditer(line):
                if not (at in comment or any(opener in line[:hit.start()] for opener in OPENERS)):
                    continue
                if faking and research_cited(line, hit.start()):
                    research += 1
                    continue
                findings.append(found(check, f"a comment cites a planning file ({hit.group(0).rstrip('/')}): the plan is no part of what a stranger is given, so it points at nothing",
                                      "a reader of the code is sent to a file that is not there", file=path, line=at + 1, command=ours(read, check)))
                break
    return findings, f"the comments of {looked} files of code and tests; {research} citations of the research by a fake, as the design asks of a fake"


def kept_for_later(read, machine, check):
    """What the design's `## Kept for later slices` names in backticks, each found in the code: ([findings], [not run], looked at)."""
    said = " ".join(read["readiness"]["designed"]["sections"].get("kept for later slices", []))
    if not said.strip():
        return [], [], "the design keeps nothing for later slices"
    names = list(dict.fromkeys(re.findall(r"`([^`\n]+)`", said)))
    if not names:
        return [], ["what the design keeps for later slices names nothing in backticks a script could find in the code: it is read by hand (\""
                    + said[:160] + "\")"], "the design's Kept for later slices, read by hand"
    code = {path: start.text_of(read, path) or "" for path in builder.code_files(read, machine)}
    findings = [found(check, f"the design keeps `{name}` for later slices, and no file of the code holds it", "a later slice finds nothing to read",
                      address="the design's Kept for later slices", command=ours(read, check)) for name in names if not any(name in text for text in code.values())]
    return findings, [], f"the {len(names)} names the design keeps for later slices, in {len(code)} files of code"


def done(read, machine, kept):
    check, findings, not_run = "done", [], []
    marked, _helpers = builder.tests(read, machine, kept)
    by_row = {}
    for path, mark in marked.items():
        if isinstance(mark, dict) and mark["kind"] in builder.OWN:
            by_row.setdefault(mark["row"], []).append(path)
    for row, tests in builder.trace_tests(read["made"]).items():          # a principles build's rows say their tests in its trace, not by marks
        by_row.setdefault(row, []).extend(test for test in tests if test not in by_row[row])
    waits = {row for row, _stamp in builder.standing_gaps(kept)}
    ran = 0
    for row in kept["rows"]:
        name = row["name"]
        if name in waits:
            findings.append(found(check, f"{name} waits on a gap: the slice does not stand until it is settled and built", f"what {name} says is not built",
                                  row=name, command=ours(read, check)))
            continue
        if not by_row.get(name):
            findings.append(found(check, f"{name} is held by no test (no file marked `kd-{'fixes' if row.get('fix') else 'holds'}: {name}`)", f"nothing checks that {row['criterion'][:140]}",
                                  row=name, command=ours(read, check)))
        for test in by_row.get(name, []):
            try:
                command = builder.one_test(read, kept, test, proven=False)
            except Refused as error:
                not_run.append(f"no test was run alone: {error}")
                continue
            code, said = machine.vm(command, timeout=builder.WAIT)
            ran += 1
            if code != 0:
                findings.append(found(check, f"{test}, the test of {name}, does not pass: {last(said)}", f"what {name} says may not hold",
                                      file=test, row=name, command=command, run=True))
    more, also, readme = follow_readme(read, machine, kept, check)
    changed = since(machine, kept)
    cited, comments = cites_planning(read, machine, check, changed)
    later, later_not, kept_later = kept_for_later(read, machine, check)
    today = []
    tests_ = [path for path in builder.code_files(read, machine, tests=True) if changed is None or path in changed]
    for path in tests_:
        lines = (start.text_of(read, path) or "").splitlines()
        comment, _known = builder.comments(path, lines)
        for at, line in enumerate(lines):
            hit = TODAY.search(line)
            if hit and at not in comment:
                today.append(found(check, f"a test reads today's date ({hit.group(0)}): what it checks moves with the day it is run",
                                   "a test that passes today and fails another day, or the other way", file=path, line=at + 1, command=ours(read, check)))
    return result(check, findings + more + cited + later + today,
                  f"the register's {len(kept['rows'])} rows, {ran} tests run alone; {readme}; {comments}; {kept_later}; {len(tests_)} files of tests the branch changed, for today's date",
                  not_run + also + later_not)


# --- what the code brought --------------------------------------------------------------------------------------------

def packages(read, machine, text, check):
    """Each package the manifests name that the plan does not: (findings, what was looked at)."""
    findings, seen = [], []
    for name in ("pyproject.toml", "package.json", *sorted(path for path in builder.files(machine) if re.fullmatch(r"requirements[\w.-]*\.txt", path))):
        words = start.text_of(read, name)
        if words is None:
            continue
        listed = []
        try:
            if name == "pyproject.toml":
                held = tomllib.loads(words)
                listed += held.get("project", {}).get("dependencies", [])
                for group in list(held.get("project", {}).get("optional-dependencies", {}).values()) + list(held.get("dependency-groups", {}).values()):
                    listed += [each for each in group if isinstance(each, str)]
            elif name == "package.json":
                held = json.loads(words)
                for kind in ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies"):
                    listed += list(held.get(kind, {}))
            else:
                listed += [line for line in words.splitlines() if line.strip() and not line.strip().startswith(("#", "-"))]
        except (ValueError, tomllib.TOMLDecodeError) as error:
            findings.append(found(check, f"{name} cannot be read ({error}): what it brings cannot be told", file=name, command=ours(read, check)))
            continue
        for each in listed:
            package = re.split(r"[\s<>=!~;\[@(]", each.strip(), maxsplit=1)[0]
            seen.append(package)
            if package and not named(package, text):
                findings.append(found(check, f"{package} is a package the plan does not name: every package is the stack stage's to pick",
                                      file=name, line=line_of(words, package), command=ours(read, check)))
    return findings, f"{len(seen)} packages of the manifests"


ENVIRON = re.compile(r"\bos\.(?:environ(?:\.get)?\s*[\[(]|getenv\s*\()\s*[\"']([A-Za-z_][A-Za-z0-9_]*)[\"']")


def settings(read, machine, kept, text, check):
    """Each setting the code reads that neither the register's entries nor the plan name. Read in Python's code; other kinds are said."""
    declared = {each.strip(" `") for each in entry(kept, "settings").split(",") if each.strip()}
    declared |= {each.split("=", 1)[0] for each in entry(kept, "made-up-settings").split() if "=" in each}
    findings, other = [], []
    for path in builder.code_files(read, machine):
        if not path.endswith(".py"):
            other.append(path)
            continue
        for at, line in enumerate((start.text_of(read, path) or "").splitlines(), 1):
            for name in ENVIRON.findall(line):
                if name not in declared and not named(name, text):
                    findings.append(found(check, f"the code reads the setting {name}, which neither the register's `settings` nor the plan names",
                                          "a product that will not start where it is not set, and nobody told", file=path, line=at, command=ours(read, check)))
    not_run = [f"the settings the code reads are read in Python alone: {len(other)} files of other kinds were not read for them (the first: {other[0]})"] if other else []
    return findings, not_run, f"{len(declared)} settings the register names"


def path_literals(test):
    """The parts of a request's path an `if` compares with, in the order written."""
    found_ = []
    for node in ast.walk(test):
        words = []
        if isinstance(node, ast.Compare) and any(isinstance(op, (ast.Eq, ast.NotEq, ast.In)) for op in node.ops):
            words = [each for each in [node.left, *node.comparators] if isinstance(each, ast.Constant) and isinstance(each.value, str)]
            if not any(isinstance(each, (ast.Name, ast.Attribute, ast.Subscript, ast.Call)) for each in [node.left, *node.comparators]):
                words = []
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "startswith" and node.args \
                and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            words = [node.args[0]]
        found_ += [(each.lineno, each.col_offset, each.value) for each in words if SEGMENT.fullmatch(each.value)]
    return [value for _line, _col, value in sorted(found_)]


def python_routes(text):
    """[(its line, the route)] a Python module answers at: a framework's decorator or `path()`, or the parts of a path an `if` of a handler's
    `do_` method compares with (the standard library's server). The reader of routes for Python; no other language has one."""
    tree, found_ = ast.parse(text), []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for deco in node.decorator_list:
                if isinstance(deco, ast.Call) and isinstance(deco.func, ast.Attribute) and deco.func.attr in DECORATED and deco.args \
                        and isinstance(deco.args[0], ast.Constant) and isinstance(deco.args[0].value, str):
                    found_.append((deco.lineno, deco.args[0].value))
            if node.name.startswith("do_"):
                for inner in ast.walk(node):
                    if isinstance(inner, (ast.If, ast.While, ast.IfExp)):
                        parts = path_literals(inner.test)
                        if parts:
                            found_.append((inner.lineno, "/" + "/".join(part.strip("/") for part in parts)))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("path", "re_path") and node.args \
                and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
            found_.append((node.lineno, "/" + node.args[0].value.lstrip("^/")))
    return sorted(set(found_))


def first_part(address):
    path = urllib.parse.urlsplit(address).path if "://" in address else address
    return next((part.lower() for part in path.split("/") if part and not part.startswith(("{", "<", ":"))), "")


def routes(read, machine, kept, raw, check):
    """Each route whose first part no address of the register's entries or of the plan's documents begins with."""
    known = {first_part(value) for value in (each.get("value", "") for each in kept["entries"].values()) if value.startswith("/") or "://" in value}
    known |= {each.lower() for each in re.findall(r"(?<![<\w/.])/([A-Za-z][\w-]*)", raw)}
    known.discard("")
    findings, read_, other = [], 0, []
    for path in builder.code_files(read, machine):
        if not path.endswith(".py"):
            other.append(path)
            continue
        try:
            found_ = python_routes(start.text_of(read, path) or "")
        except SyntaxError as error:
            other.append(f"{path} (it cannot be read as Python: {error.msg})")
            continue
        read_ += 1
        for at, route in found_:
            if first_part(route) not in known:
                findings.append(found(check, f"the code answers at {route}, which no address of the plan or of the register begins with: a route the plan does not name",
                                      f"anyone who asks {route} is answered by what the plan never decided", file=path, line=at, command=ours(read, check)))
    not_run = [f"routes not read: no reader for this kind of code ({', '.join(other[:3])}{', ...' if len(other) > 3 else ''}); they are on the list read by hand"] if other else []
    return findings, not_run, f"the routes of {read_} Python files"


def log_fields(line):
    bare = line.strip()
    if bare.startswith("{"):
        try:
            held = json.loads(bare)
            if isinstance(held, dict):
                return list(held)
        except ValueError:
            pass
    return re.findall(r"(?<![\w.-])([A-Za-z_][\w.-]*)=(?!=)", bare)


def kept_out(raw):
    """What the plan keeps out of its log: the last word of each thing a sentence says is kept out of it."""
    return {plain(thing).split()[-1] for thing in KEPT_OUT.findall(raw) if plain(thing)}


def logged(read, machine, kept):
    """(the lines the product wrote to its log while the build's own tests ran in a clean copy, why none were read or '', what the tests did)."""
    where, test = entry(kept, "log"), start.command_of(read, "test")
    if not where:
        return [], "the register names no log (its `log` entry): no log field could be read", ""
    if not test:
        return [], "the stack names no test command: the tests could not be run to write a log", ""
    with clean_copy(machine) as copy, tempfile.TemporaryDirectory(prefix="kd-log-") as aside:
        aside = pathlib.Path(aside)
        capture = aside / "log"
        capture.write_bytes(b"")
        if LOG_IS_OUTPUT.match(where):
            entries = copy / start.ENTRIES
            try:
                held = json.loads(entries.read_text(encoding="utf-8"))
                begun = held["entries"]["start"]["value"]
            except (OSError, ValueError, KeyError):
                return [], f"the commit holds no `start` in {start.ENTRIES}: what the product prints could not be caught", ""
            (aside / "tee.py").write_text(TEE, encoding="utf-8", newline="\n")
            held["entries"]["start"]["value"] = " ".join(quoted(word) for word in (sys.executable, "-I", str(aside / "tee.py"), str(capture), begun))
            entries.write_text(json.dumps(held, indent=2) + "\n", encoding="utf-8", newline="\n")
        code, said = machine.vm(test, timeout=1800, at=copy)
        files = [capture] if LOG_IS_OUTPUT.match(where) else sorted(path for path in copy.glob(where.strip("/")) if path.is_file())
        if not LOG_IS_OUTPUT.match(where) and (copy / where.strip("/")).is_dir():
            files = sorted(path for path in (copy / where.strip("/")).rglob("*") if path.is_file())
        lines = []
        for path in files:
            lines += path.read_text(encoding="utf-8", errors="replace").splitlines()
    return lines, "", f"`{test}` ended with {code}" + (f" ({last(said)})" if code else "")


def written_at(code, field):
    """(the file, its line) of the code that writes a field into a line of the log: `field=` inside a quoted text, or `"field":`; ('', 0) where none."""
    shape = re.compile(rf"[\"'][^\"'\n]*(?<![\w.-]){re.escape(field)}=|[\"']{re.escape(field)}[\"']\s*:")
    for path, text in code.items():
        for at, line in enumerate(text.splitlines(), 1):
            if shape.search(line):
                return path, at
    return "", 0


def fields_of_log(read, machine, kept, raw, text, check):
    lines, why, ran = logged(read, machine, kept)
    if why:
        return [], [why], "no log"
    out_, findings, seen = kept_out(raw), [], {}
    for at, line in enumerate(lines, 1):
        for field in log_fields(line):
            seen.setdefault(field, at)
    code = {path: start.text_of(read, path) or "" for path in builder.code_files(read, machine)}
    for field, at in seen.items():
        words = plain(field).split()
        place = written_at(code, field)
        where = {"file": place[0], "line": place[1]} if place[0] else {"address": f"the log, line {at}"}
        if words and words[-1] in out_:
            findings.append(found(check, f"the log holds a field {field}, and the plan keeps the {words[-1]} out of what the product logs",
                                  f"whoever reads the log reads the {words[-1]}", command=ours(read, check), run=True, grave=True, **where))
        elif not named(field, text):
            findings.append(found(check, f"the log holds a field {field}, which the plan does not name", command=ours(read, check), run=True, **where))
    return findings, [], f"{len(lines)} lines of the log written while the tests ran ({ran}), {len(seen)} fields"


def brought(read, machine, kept):
    check, raw = "brought", plan_text(read)
    text = plain(raw)
    one, looked_one = packages(read, machine, text, check)
    two, not_two, looked_two = settings(read, machine, kept, text, check)
    three, not_three, looked_three = routes(read, machine, kept, raw, check)
    four, not_four, looked_four = fields_of_log(read, machine, kept, raw, text, check)
    return result(check, one + two + three + four, "; ".join((looked_one, looked_two, looked_three, looked_four)), not_two + not_three + not_four)


# --- the import rule ----------------------------------------------------------------------------------------------------

def imports(read, machine, kept):
    """Who may import whom, from the design's parts, and no import cycle when the code runs: the gate's own check at every step (`builder.py`),
    run again once the slice stands."""
    check, parts, paths = "imports", builder.parts_of(read), builder.code_files(read, machine)
    wrong, not_run = builder.wrong_imports(read, paths)
    findings = [found(check, builder.said_wrong_import(parts, *each), "a change to one part reaches another the design keeps apart", file=each[0], line=each[1],
                      command=ours(read, check)) for each in wrong]
    findings += [found(check, builder.said_cycle(cycle), "a module cannot be loaded without the other half-loaded, and neither part can change alone",
                       file=cycle[0][0], line=cycle[0][1], command=ours(read, check)) for cycle in builder.import_cycles(read, paths)]
    return result(check, findings, f"{sum(path.endswith('.py') for path in paths)} Python modules against the design's {len(parts)} parts", not_run)


def ports(read, machine, kept):
    """The ports the build fixes in its text, each a finding of its own: one its tests write fixed (`sessions.fixed_ports`), and the product's own
    where no made-up setting holds the address's port. Two runs side by side cannot both hold one, so the end's rooms, which run side by side, never
    write them anew in a copy (met in the four arms' pass 2: a room wrote every standalone 18000 anew, prices among them, and two readers reported the
    room's own breakage as the build's)."""
    check, findings = "ports", []
    for file, line, port in sessions.fixed_ports(read["project"]):
        findings.append(found(check, f"the port {port if isinstance(port, int) else port + ' port'} is fixed in {file}:{line}: rooms side by side cannot both run it",
                              "two runs of the tests at once, or a run beside the product, meet at one port, and one of them fails", file=file, line=line))
    address = (kept["entries"].get("address") or {}).get("value", "")
    own = urllib.parse.urlsplit(address).port if address else None
    settings = start.made_up_settings(kept) or {}
    if own and not any(str(value).strip() == str(own) for value in settings.values()):
        findings.append(found(check, f"the product's port ({own}) is held by no setting of `made-up-settings`: it is fixed in the product's text, and two of it "
                                     "cannot be started side by side", "a second copy of the product, or its tests beside it, cannot start",
                              address=f"the register's address ({address})"))
    return result(check, findings, f"the tests' files under tests/ and the register's address ({address or 'none'})")


def gaps(read, machine, kept):
    """Each gap a builder met that the plan's planner did not answer (`planner.py`): the step was built on the builder's own reading of the plan."""
    check = "gaps"
    findings = [found(check, f"{row}'s gap went unanswered: {each.get('question', '')} ({each.get('why', '')[:200]})",
                      "the step was built on the builder's own reading where the plan does not say", row=row) for row, each in planner.unanswered(kept)]
    return result(check, findings, f"{sum(planner.counted(kept).values())} gaps the planner was asked")


def outside(read, machine, kept):
    """An outside system's address written in the product's code but through its setting (`builder.gate_outside`), each a finding, grave: a test and a
    stand-in cannot put another address there, so what the tests prove of that system is not what the product does."""
    check = "outside"
    wrong, said = builder.gate_outside(read, machine, kept, "", {}, {}, "")
    findings = [found(check, line.split(" writes ", 1)[1], "the product sends a person, or a request, to the real system where its setting names another",
                      file=line.split(":", 1)[0], line=int(line.split(":", 2)[1].split(" ")[0]), grave=True) for line in wrong]
    return result(check, findings, said)


# --- the tests as built, measured -----------------------------------------------------------------------------------------

BAR = 0.30                  # brittle assertions a test above which the share is said over: kad's `test-quality-review` measured 0.61 and 0.57 in two
                            # suites that broke on every change of words, 0.11 in one that did not
REPEATS = 0.9               # the share of two test files' words and signs that line up, with every quoted text and number one sign, for them to be repeats
BODY_AT_LEAST = 3           # lines of a top-level function's body for its copy in another file to be counted: a one-line wrapper is no helper copied
# The shape of the measures this script keeps in `end.json`, as the audit's record keeps its own (`builder.FORM`): a record kept by an earlier copy of
# the scripts is said as one, never read key by key (met on 2026-12-15: a build carried the plugin again mid-way, and the hand-over stopped on a key
# the earlier measures did not have). 2: the fakes one a file, and the swaps apart. 1, or none: before them.
MEASURED = 2
EARLIER = "measured by an earlier copy of the scripts: `end.py tests SLICE` measures again"
SHOWN_EACH = 10             # of each list of the measures, in what is printed and handed; the record holds every one
TEST_CASE = re.compile(r"^\s*(?:async\s+)?def\s+test\w*\s*\(|(?<![\w.])(?:it|test|specify)\s*\(\s*[\"'`]|^\s*(?:it|test|specify)\s+[\"']|^\s*func\s+Test\w*\s*\(|"
                       r"#\[test\]|@Test\b|@ParameterizedTest\b|^\s*\[(?:Fact|Test|TestMethod)\]")
ASSERTING = re.compile(r"(?:^|[\s.(;])(?:assert\w*\s*[\s(!.]|expect\s*\(|must_equal\b|require\.\w+\s*\()|\.should\b|\bshould\s*\(")
LOADING = re.compile(r"^\s*(?:import|from|using|use|require|#include|const\s+\w+\s*=\s*require)\b")
REGEX_LITERAL = re.compile(r"(?<![\w)\]])/(?:\\.|\[[^\]]*\]|[^/\n\\\[])+/[gimsuy]*(?=\s*[,)])")
BY_PATTERN = re.compile(r"\b(?:assert(?:Not)?Regexp?(?:Matches)?|assert_match|assert\.(?:match|doesNotMatch)|toMatch|matches|re\.(?:search|match|fullmatch))\s*\(|=~")
MARKED_UP = re.compile(r"<[a-zA-Z][\w-]*[\s>/]|</[a-zA-Z]|class=[\"']|aria-[\w-]+=|role=[\"']")
# A class as a selector is styling where it selects (`.price strong`, `.row > td`); a lone `.none` is as likely a file's ending (met in the trial's second
# round, 2026-12-19: `errors.includes('.none')` of a file named so, counted as styling).
STYLED = re.compile(r"\b\d+(?:\.\d+)?(?:px|rem|em|vh|vw)\b|^#[\w-]+$|^\.[a-zA-Z][\w-]*(?:\s+[.#]?[a-zA-Z][\w-]*|\s*[>+~])|\brgba?\(|#[0-9a-fA-F]{3,8}\b|\b[\w-]+\s*:\s*[^;:]+;")
ONE_ARGUMENT = re.compile(r"(?i)(?:true|false|none|notnone|null|undefined|ok|truthy|falsy|empty)$")
NAMED_CASE = re.compile(r"(?<![\w.])(?:it|test|describe|specify|context)\s*\(\s*(?:\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`[^`]*`)")    # a test's own name, no expected value
TOP_DEFINED = re.compile(r"^(?:export\s+)?(?:default\s+)?(?:async\s+)?(?:def|function\*?|func|fn|sub)\s+(\w+)|"
                         r"^(?:export\s+)?(?:const|let|var)\s+(\w+)\s*(?::[^=]*)?=\s*(?:async\s*)?(?:\([^)]*\)|\w+)\s*(?::[^=]*)?=>")
CLOSING = re.compile(r"^[\s)}\];,]*(?:end)?[\s)}\];,]*$")
TOKENS = re.compile(r"\"(?:\\.|[^\"\\\n])*\"|'(?:\\.|[^'\\\n])*'|`(?:\\.|[^`\\])*`|\d+(?:\.\d+)?|\w+|[^\s\w]")
RUNNERS = re.compile(r"\b(?:pytest|unittest|nose2|jest|vitest|mocha|jasmine|karma|ava|playwright\s+test|node\s+--test|(?:npm|pnpm|yarn|bun)\s+(?:run\s+)?test|"
                     r"go\s+test|cargo\s+(?:test|nextest)|rspec|minitest|phpunit|dotnet\s+test|mvn\b[^\"']*\btest|gradlew?\b[^\"']*\btest|mix\s+test|deno\s+test|"
                     r"ctest|swift\s+test|stack\s+test|cabal\s+test|lein\s+test|busted)\b")
STARTING = re.compile(r"\b(?:subprocess|Popen|os\.system|os\.exec\w*|spawn\w*|exec(?:Sync|File\w*|a)?\s*\(|child_process|execa|Command::new|exec\.Command|"
                      r"ProcessBuilder|Runtime\.getRuntime|Process\.Start|system\s*\(|Open3|IO\.popen|shell_exec|proc_open)")
CLOCK = re.compile(TODAY.pattern + r"|\b(?:timezone\.now|Date\.today|dayjs\(\s*\)|moment\(\s*\)|DateTime\.(?:local|utc)\(\s*\)|Clock\.system\w*|"
                   r"time\.time\(\s*\)|Time\.current|new\s+Date\(\s*Date\.now)")
CANNOT_SEE = {
    "lines": "a line of a kind of file the build does not take for code (`builder.CODE_KINDS`: markup, styling and data are not counted on either side); "
             "a line the branch did not add, where the register says where the branch was made",
    "no mark": "a file whose name does not say test or spec and that carries no mark is taken for a helper, so a test left unmarked under such a name is "
               "not listed; a test whose mark names a row and that asserts nothing of it is not listed either",
    "running others": "a runner started through a word the list does not know, or one whose test files are named outside the quoted words that start "
                      "it (a list built apart, a folder found at run time) in a file that starts no process itself; a test that starts the runner on a "
                      "project of its own making (a test of a test tool) is listed too, and is the reader's to judge",
    "helpers repeated": "a top-level function of fewer than three lines, one defined inside a class or a block of tests, and a copy whose own names were "
                        "changed: only the body, all white space taken out, is compared",
    "tests repeated": "two tests of one thing written in different shapes, and a repeat inside a file that holds more besides: a file is compared whole; "
                      "two short files of one shape that test different things may be listed, and are the reader's to judge",
    "brittle": "an assertion's expected value is told by its literal text: one held in a name (a constant of the product, a table of words) is not seen, "
               "and a message given an assertion is told from its expected value only by its place (the third argument, the second of a one-value "
               "assertion, `msg=`, or after a bare assert's comma); tests are counted by their usual words, else one a file",
    "fakes": "a fake written with no `kd-fake:` mark and none of the words of faking (a second class written by hand), a function of the product "
             "swapped on an object under a name the product does not define or by a call (`setattr`, a spy) rather than `=`, and a reply of a fake "
             "whose field is a fixed made-up value where the request's own value should come back (`\"amount\": 1`): no script tells such a reply from a "
             "right one, so it is the reader's",
    "clock": "today's date or the clock read through a name of the product's own, or by a call the list does not know; `time.time()` is counted, though "
             "a test may read it only to wait",
}


def in_scope(read, machine, kept):
    """The files of code among the tests and of the product that the branch changed (all of them where the register does not say where it was made),
    and for each the numbers of the lines it added (None: every line)."""
    changed, base = since(machine, kept), kept.get("from", "")
    found = {}
    for tests_ in (True, False):
        for path in builder.code_files(read, machine, tests=tests_):
            if changed is None or path in changed:
                found[path] = set(start.added(machine, base, "HEAD", path)) if base and machine.git("ls-files", "--error-unmatch", "--", path)[0] == 0 else None
    return found


def counted_lines(read, path, added):
    lines = (start.text_of(read, path) or "").splitlines()
    return sum(1 for at, line in enumerate(lines, 1) if line.strip() and (added is None or at in added))


def outside_comments(path, text):
    """[(the number from 1, the line)] of a file's lines that are not blank and not all comment."""
    lines = text.splitlines()
    quiet, _known = builder.comments(path, lines)
    return [(at + 1, line) for at, line in enumerate(lines) if at not in quiet]


def arguments_of(words):
    """The arguments of the call `words` opens with its first bracket, split at their top-level commas: quoted text and inner brackets kept whole."""
    opened = words.find("(")
    if opened < 0:
        return []
    found, depth, part, quote = [], 0, "", None
    for sign in words[opened + 1:]:
        if quote:
            part += sign
            quote = None if sign == quote and not part.endswith("\\" + sign) else quote
            continue
        if sign in "\"'`":
            quote = sign
        elif sign in "([{":
            depth += 1
        elif sign in ")]}":
            if depth == 0:
                break
            depth -= 1
        elif sign == "," and depth == 0:
            found.append(part)
            part = ""
            continue
        part += sign
    return [*found, part] if part.strip() else found


def expected_of(statement):
    """The part of an assertion that holds what it expects, without the message given it where its place says one: a call's arguments but the
    third (`assertEqual(a, b, "message")`), the first of a one-value assertion (`assertTrue(x, "message")`), none named `msg=`; a bare assert's
    words before its comma."""
    named = re.search(r"\b((?:assert|expect)\w*(?:\.\w+)*)\s*\(", statement)
    if named and named.group(1) != "expect":
        given = [each for each in arguments_of(statement[named.start():]) if not re.match(r"\s*msg\s*=", each)]
        return ", ".join(given[:1] if ONE_ARGUMENT.search(named.group(1)) or named.group(1) == "assert" else given[:2])
    bare = re.match(r"\s*assert\s+(.*)$", statement, re.S)
    if bare:
        held = arguments_of("(" + bare.group(1) + ")")
        return held[0] if held else bare.group(1)
    return statement


def brittle(statement):
    """Why an assertion breaks on a change of words or markup that changes no behaviour, or '': its expected value a pattern, markup, styling, or
    prose of four words or more."""
    statement = NAMED_CASE.sub("", statement)
    if BY_PATTERN.search(statement) or REGEX_LITERAL.search(statement):
        return "a pattern"
    for found_ in builder.STRING.finditer(expected_of(statement)):
        said = found_.group(0)[1:-1].strip()
        if MARKED_UP.search(said):
            return "markup"
        if STYLED.search(said):
            return "styling"
        if len([word for word in said.split() if re.search(r"[^\W\d_]", word)]) >= 4:
            return "prose"
    return ""


def assertions(path, text):
    """[(the line from 1, the statement)] of a file's assertions, each joined to its closing bracket, twelve lines at most."""
    lines, found = outside_comments(path, text), []
    at = 0
    while at < len(lines):
        number, line = lines[at]
        if ASSERTING.search(line) and not LOADING.match(line):
            statement, depth, more = line, line.count("(") - line.count(")"), at
            while depth > 0 and more + 1 < len(lines) and more - at < 12:
                more += 1
                statement += "\n" + lines[more][1]
                depth += lines[more][1].count("(") - lines[more][1].count(")")
            found.append((number, statement))
            at = more + 1
        else:
            at += 1
    return found


def top_level(path, text):
    """[(the line from 1, the function's name, its body as compared)] of each function defined at a file's top level: its line and the lines after it
    that are blank or set in, and the closing line, all white space and its own name taken out."""
    lines, found = text.splitlines(), []
    for at, line in enumerate(lines):
        defined = TOP_DEFINED.match(line)
        if not defined:
            continue
        name = defined.group(1) or defined.group(2)
        body, more = [], at + 1
        while more < len(lines) and (not lines[more].strip() or lines[more][:1].isspace()):
            body.append(lines[more])
            more += 1
        if more < len(lines) and CLOSING.match(lines[more]) and lines[more].strip():
            body.append(lines[more])
        kept_ = [each for each in body if each.strip()]
        if len(kept_) >= BODY_AT_LEAST and not re.match(r"(?i)test", name):
            found.append((at + 1, name, "".join("".join(each.split()) for each in [line.replace(name, "_", 1), *kept_])))
    return found


def shape(path, text):
    """A test file's words and signs, every quoted text one sign and every number another; its comments, blank lines and the build's marks taken out."""
    words = []
    for _at, line in outside_comments(path, text):
        if builder.MARK.search(line):
            continue
        words += ['"' if each[0] in "\"'`" else "0" if each[0].isdigit() else each for each in TOKENS.findall(line)]
    return words


def repeats(shapes):
    """[[the files]] of each group of test files whose shapes line up by `REPEATS` or more, two by two; files under thirty words and signs are left out."""
    names = sorted(name for name, held in shapes.items() if len(held) >= 30)
    group = {name: name for name in names}

    def first(name):
        while group[name] != name:
            name = group[name]
        return name
    for at, one in enumerate(names):
        for other in names[at + 1:]:
            matcher = difflib.SequenceMatcher(None, shapes[one], shapes[other], autojunk=False)
            if matcher.real_quick_ratio() >= REPEATS and matcher.quick_ratio() >= REPEATS and matcher.ratio() >= REPEATS:
                group[first(other)] = first(one)
    found = {}
    for name in names:
        found.setdefault(first(name), []).append(name)
    return [files for files in found.values() if len(files) > 1]


def fakes_listed(read, machine, kept, texts):
    """(the swaps, the fakes, why not listed): each assignment in a test that swaps a function the product defines on an object (`shop.save = ...`,
    `self.kept.renewals = ...`; not one set on the test itself, `self.price = ...`), a line each; then one line a fake: each file among the tests that
    carries a `kd-fake:` mark, what it says it stands for and how many other files among the tests load it, and each line the gate's own list
    (`builder.py fakes`) would refuse. A line that only names a fake (its import, its making, its start) is no fake of its own."""
    swaps = []
    functions = builder.project_functions(read, machine)
    for path, text in texts.items():
        for number, line in outside_comments(path, text):
            swapped = re.match(r"\s*([A-Za-z_$][\w.$]*)\.(\w+)\s*=(?!=)", line)
            if swapped and swapped.group(2) in functions and swapped.group(1) not in ("self", "this", "cls"):
                swaps.append({"file": path, "line": number, "says": line.strip()[:200],
                              "swapped": f"`{swapped.group(2)}`, a function of the product's own ({functions[swapped.group(2)]}), swapped on `{swapped.group(1)}`"})
    try:
        found, _allowed = builder.fakes(read, machine, kept)
    except (Refused, start.Refused) as error:
        return swaps, None, f"the gate's list of fakes could not be read: {error}"
    every = {path: start.text_of(read, path) or "" for path in builder.files(machine) if builder.among_tests(path) and builder.no_code(read, path) != "the plan's"}
    fakes_ = []
    for path, text in sorted(every.items()):
        said = [" ".join(mark["said"].split()) for mark in builder.marks(text, []) if mark["kind"] == "fake" and mark["said"].strip()]
        if said:
            users = [other for other, held in every.items() if other != path and any(re.search(r"(?<![\w])" + re.escape(name) + r"(?![\w])", held)
                                                                                        for name in builder.called(path))]
            fakes_.append({"file": path, "stands for": "; ".join(dict.fromkeys(said)), "used by": len(users), "refused": ""})
    refused = {}
    for path, number, line, _stands, why in found:
        if why:
            refused.setdefault((path, why), (number, line))
    fakes_ += [{"file": path, "line": number, "says": line[:200], "stands for": "", "used by": 0, "refused": why} for (path, why), (number, line) in refused.items()]
    return swaps, fakes_, ""


def runs_tests(said, test_command, named, starts):
    """Whether quoted words start the test runner on tests: they hold the stack's test command, or a runner's word, followed by a name of a file
    among the tests (its path, its module, its own name), wherever the process is started (`place.run("uv run python -m unittest tests.test_x")`); or,
    in a file that starts a process itself, a runner's word alone."""
    found = [each.end() for each in RUNNERS.finditer(said)] + ([said.index(test_command) + len(test_command)] if test_command and test_command in said else [])
    return any(starts or any(re.search(r"(?<![\w])" + re.escape(name) + r"(?![\w])", said[at:]) for name in named) for at in found)


def tests(read, machine, kept):
    """The slice's tests as built, measured, deterministic and with no model: lines of tests to lines of the product; the files among the tests that
    carry no mark and are no helper; those that start the test runner on other tests; top-level helpers copied into several files, and test files
    that repeat each other but for their literals; assertions whose expected value is a pattern, markup, styling or prose, per test, against a bar;
    those that expect markup or styling, each; every fake and what it stands for; and today's date or the clock read. Each says what it cannot see
    (`CANNOT_SEE`). Four of them are raised as findings, never grave (`weak_tests`); the rest are the tests reader's to judge."""
    check = "tests"
    scope = in_scope(read, machine, kept)
    marked, helpers = builder.tests(read, machine, kept)
    among = {path: added for path, added in scope.items() if builder.among_tests(path)}
    texts = {path: start.text_of(read, path) or "" for path in among}
    lines_ = {"tests": sum(counted_lines(read, path, added) for path, added in among.items() if path not in helpers),
              "helpers": sum(counted_lines(read, path, added) for path, added in among.items() if path in helpers),
              "product": sum(counted_lines(read, path, added) for path, added in scope.items() if path not in among)}
    lines_["to one"] = round((lines_["tests"] + lines_["helpers"]) / lines_["product"], 1) if lines_["product"] else None
    lines_["of"] = "the lines the branch added" if kept.get("from") else "every line of the project"
    trivial = {(kept.get("step 0") or {}).get(name) for name in ("test", "integration", "journey")} - {None, ""}       # step 0's own trivial tests: no placeholder
    unmarked = [{"file": path, "why": why[:200]} for path, why in sorted(marked.items()) if isinstance(why, str) and path in among and path not in trivial]
    try:
        test_command = start.command_of(read, "test")
    except (KeyError, AttributeError, TypeError):
        test_command = ""
    running, named = [], {name for path in among for name in builder.called(path)}
    for path, text in texts.items():
        starts = bool(STARTING.search(text))
        for number, line in outside_comments(path, text):
            quoted = [each.group(0)[1:-1] for each in builder.STRING.finditer(line)]
            if any(runs_tests(each, test_command, named, starts) for each in quoted):
                running.append({"file": path, "line": number, "says": line.strip()[:200]})
    bodies = {}
    for path, text in texts.items():
        for number, name, body in top_level(path, text):
            bodies.setdefault(body, []).append(f"{path}:{number} {name}")
    copied = [sorted(places) for places in bodies.values() if len({place.split(":")[0] for place in places}) > 1]
    tests_ = {path: texts[path] for path in among if isinstance(marked.get(path), dict)}
    alike = repeats({path: shape(path, text) for path, text in tests_.items()})
    counts, total, worst, markup, cases, kinds = 0, 0, [], [], 0, {}
    for path, text in sorted(tests_.items()):
        held = assertions(path, text)
        why = [(number, statement, brittle(statement)) for number, statement in held]
        hits = [each for each in why if each[2]]
        for _number, _statement, kind in hits:
            kinds[kind] = kinds.get(kind, 0) + 1
        markup += [{"file": path, "line": number, "says": " ".join(statement.split())[:200], "kind": kind} for number, statement, kind in hits if kind in ("markup", "styling")]
        cases += max(1, sum(1 for line in text.splitlines() if TEST_CASE.search(line)))
        counts += len(hits)
        total += len(held)
        if hits:
            worst.append({"file": path, "brittle": len(hits), "assertions": len(held)})
    share = round(counts / cases, 2) if cases else 0.0
    worst.sort(key=lambda each: (-each["brittle"], each["file"]))
    swaps, fakes_, not_listed = fakes_listed(read, machine, kept, texts)
    clock = [{"file": path, "line": number, "says": line.strip()[:200]} for path, text in texts.items() for number, line in outside_comments(path, text) if CLOCK.search(line)]
    measures = {"form": MEASURED, "lines": lines_, "no mark": unmarked, "running others": running, "helpers repeated": copied, "tests repeated": alike,
                "brittle": {"assertions": total, "brittle": counts, "tests": cases, "per test": share, "bar": BAR,
                            "over": share > BAR, "kinds": kinds, "worst": worst},
                "markup": markup, "swaps": swaps, "fakes": fakes_, "clock": clock, "cannot see": CANNOT_SEE}
    return result(check, weak_tests(read, measures), f"{len(among)} files among the tests and {len(scope) - len(among)} of the product's code ({lines_['of']}); "
                  f"{len(tests_)} of them tests that carry a mark", [not_listed] if not_listed else [], measures=measures)


def weak_tests(read, measures):
    """What a script can hold of the tests, raised as findings, never grave, one a file or a group, each with what to do: a file among the tests that
    holds no row and is no helper; one that starts the test runner on other tests; one whose assertions expect markup or styling; and test files
    alike but for their values. The rest of the measures are for the tests reader to judge. Met in three paid rounds of the tests reader: good at
    "no test holds this rule", poor at naming weak tests, which these measures list exactly."""
    check, command, findings = "tests", ours(read, "tests"), []
    for each in measures["no mark"]:
        findings.append(found(check, f"{each['file']} holds no row: take it out, or mark what it holds", "a test that holds nothing the plan asks, kept and run as one",
                              file=each["file"], command=command))
    for path in dict.fromkeys(each["file"] for each in measures["running others"]):
        first = next(each for each in measures["running others"] if each["file"] == path)
        findings.append(found(check, f"{path} asserts the exit of other tests, nothing of the product: assert what it is for, or take it out",
                              "a test that passes whenever the others do, and holds nothing of its own", file=path, line=first["line"], command=command))
    for path in dict.fromkeys(each["file"] for each in measures["markup"]):
        held = [each for each in measures["markup"] if each["file"] == path]
        findings.append(found(check, f"{path}: {len(held)} assertions hold the page's shape, not what a person meets: assert it through the helper",
                              "a test that breaks on a change of markup or styling no person meets, and passes a page that reads wrong", file=path,
                              line=held[0]["line"], command=command))
    for files in measures["tests repeated"]:
        findings.append(found(check, f"one rule held in {len(files)} files ({', '.join(files)}): keep one, the others its cases",
                              "the same test written again for each value, each to be changed when the rule is", file=files[0], command=command))
    return findings


def of_this_shape(measures):
    """Whether kept measures are of the shape this script writes (`MEASURED`)."""
    return isinstance(measures, dict) and measures.get("form") == MEASURED


def tests_said(measures, most=SHOWN_EACH, where=""):
    """The measures as lines a person or a session reads: each, its first `most` places, how many more and where the whole is, and what it cannot see;
    one line where they were kept by an earlier copy of the scripts."""
    if not of_this_shape(measures):
        return [f"- {EARLIER}"]
    lines_, brittle_ = measures["lines"], measures["brittle"]
    more = lambda listed: [f"  - and {len(listed) - most} more" + (f": the whole is in {where}" if where else "")] if len(listed) > most else []    # noqa: E731
    said = [f"- lines: {lines_['tests']} of tests and {lines_['helpers']} of helpers among them, to {lines_['product']} of the product, "
            + (f"{lines_['to one']} to one" if lines_["to one"] is not None else "no line of the product") + f" ({lines_['of']}). Not seen: {CANNOT_SEE['lines']}"]
    said.append(f"- files among the tests with no mark of a row, a branch or a fix, and no helper: {len(measures['no mark'])}. Not seen: {CANNOT_SEE['no mark']}")
    said += [f"  - {each['file']}: {each['why']}" for each in measures["no mark"][:most]] + more(measures["no mark"])
    said.append(f"- lines of the tests that start the test runner on tests: {len(measures['running others'])}. Not seen: {CANNOT_SEE['running others']}")
    said += [f"  - {each['file']}:{each['line']}: `{each['says']}`" for each in measures["running others"][:most]] + more(measures["running others"])
    said.append(f"- top-level helpers whose body is in more than one file: {len(measures['helpers repeated'])}. Not seen: {CANNOT_SEE['helpers repeated']}")
    said += [f"  - {', '.join(places)}" for places in measures["helpers repeated"][:most]] + more(measures["helpers repeated"])
    said.append(f"- groups of test files alike but for their quoted texts and numbers ({int(REPEATS * 100)} in a hundred of their words and signs line up): "
                f"{len(measures['tests repeated'])}. Not seen: {CANNOT_SEE['tests repeated']}")
    said += [f"  - {', '.join(files)}" for files in measures["tests repeated"][:most]] + more(measures["tests repeated"])
    said.append(f"- brittle assertions (expecting a pattern, markup, styling, or prose of four words or more): {brittle_['brittle']} over {brittle_['tests']} tests, "
                f"{brittle_['per test']:.2f} a test, " + ("over" if brittle_["over"] else "within") + f" the bar of {brittle_['bar']:.2f}"
                + (f" ({', '.join(f'{kind} {count}' for kind, count in sorted(brittle_['kinds'].items()))})" if brittle_["kinds"] else "")
                + f". Not seen: {CANNOT_SEE['brittle']}")
    said += [f"  - {each['file']}: {each['brittle']} of {each['assertions']} assertions" for each in brittle_["worst"][:most]] + more(brittle_["worst"])
    said.append(f"- assertions whose expected value is markup or styling: {len(measures['markup'])}")
    said += [f"  - {each['file']}:{each['line']} ({each['kind']}): `{each['says']}`" for each in measures["markup"][:most]] + more(measures["markup"])
    swaps, fakes_ = measures.get("swaps", []), measures["fakes"]
    said.append(f"- functions of the product's own swapped on an object in a test: {len(swaps)}")
    said += [f"  - {each['file']}:{each['line']}: `{each['says']}`: {each['swapped']}" for each in swaps[:most]] + more(swaps)
    if fakes_ is None:
        said.append("- fakes: not listed (the gate's list could not be read)")
    else:
        said.append(f"- fakes, one a line: each file among the tests marked `kd-fake:`, what it says it stands for and how many files load it; and each line "
                    f"the gate would refuse: {len(fakes_)}. Not seen: {CANNOT_SEE['fakes']}")
        said += [f"  - {each['file']}:{each['line']}: `{each['says']}`: would be refused: {each['refused']}" if each["refused"] else
                 f"  - {each['file']}: stands for {each['stands for']}; loaded by {each['used by']} other files" for each in fakes_[:most]] + more(fakes_)
    said.append(f"- lines of the tests that read today's date or the clock: {len(measures['clock'])}. Not seen: {CANNOT_SEE['clock']}")
    said += [f"  - {each['file']}:{each['line']}: `{each['says']}`" for each in measures["clock"][:most]] + more(measures["clock"])
    return said


def tests_short(measures):
    """The measures in one line, for the pull request's text; where they were kept by an earlier copy of the scripts, that."""
    if not of_this_shape(measures):
        return EARLIER
    lines_, brittle_ = measures["lines"], measures["brittle"]
    return ("; ".join([(f"{lines_['to one']} lines among the tests to one of the product" if lines_["to one"] is not None else "no line of the product")
                       + f" ({lines_['tests'] + lines_['helpers']} to {lines_['product']}, {lines_['of']})",
                       f"{len(measures['no mark'])} test files with no mark", f"{len(measures['running others'])} lines starting the runner on tests",
                       f"{len(measures['helpers repeated'])} helpers in several files", f"{len(measures['tests repeated'])} groups of test files alike",
                       f"brittle assertions {brittle_['per test']:.2f} a test ({'over' if brittle_['over'] else 'within'} the bar of {brittle_['bar']:.2f})",
                       f"{len(measures['markup'])} expecting markup or styling",
                       f"{len(measures.get('swaps', []))} functions of the product swapped in a test",
                       "fakes not listed" if measures["fakes"] is None else f"{len(measures['fakes'])} fakes",
                       f"{len(measures['clock'])} reading today's date or the clock"]))


# --- the scans ------------------------------------------------------------------------------------------------------------

def commits(machine, kept):
    """The branch's commits since it was made, oldest first."""
    base = kept.get("from", "")
    code, said = machine.git("rev-list", "--reverse", f"{base}..HEAD" if base else "HEAD")
    if code != 0:
        raise Refused(f"git could not list the branch's commits ({last(said)}): it is put right in the VM's copy, and the command run again")
    return said.split()


def added_lines(machine, commit):
    """[(the file, its line, the line)] a commit added."""
    code, said = machine.git("show", "--format=", "--no-color", "-U0", "--no-renames", "--no-ext-diff", commit)
    if code != 0:
        raise Refused(f"git could not show commit {commit[:7]} ({last(said)})")
    found_, path, at = [], None, 0
    for line in said.splitlines():
        if line.startswith("+++ "):
            path = None if line[4:].strip() == "/dev/null" else re.sub(r"^b/", "", line[4:].strip())
        elif line.startswith("@@"):
            hunk = re.match(r"@@ -\S+ \+(\d+)", line)
            at = int(hunk.group(1)) if hunk else 0
        elif line.startswith("+") and path is not None:
            found_.append((path, at, line[1:]))
            at += 1
    return found_


def owners_files(read):
    """[(the path, as sources.md writes it)] of each file of the owner's that `sources.md` lists."""
    listed = read["planning"] / "sources.md"
    if not listed.is_file():
        return None
    text = listed.read_text(encoding="utf-8", errors="replace")
    return list(dict.fromkeys(match.group(1) or match.group(2) for match in
                              re.finditer(r"`([^`]+\.(?:csv|tsv|txt|xlsx|xlsm))`|((?:~|/|[A-Za-z]:\\)[^\s`,;)]+\.(?:csv|tsv|txt|xlsx|xlsm))", text, re.I)))


def owners_values(path):
    """[(a column's name, a value of it in lower case)] worth looking for, read where the file is and never shown."""
    rows = source.rows_of(pathlib.Path(os.path.expanduser(path)), None)
    names = [cell.strip() for cell in rows[0]] if rows else []
    return list(dict.fromkeys((names[at] if at < len(names) else f"column {at + 1}", " ".join(cell.split()).lower())
                              for row in rows[1:] for at, cell in enumerate(row) if cell.strip() and source.telling(cell.strip()) and cell.strip() != "0000-00-00"))


def holds_value(line, value):
    line, at = line.lower(), 0
    while True:
        at = line.find(value, at)
        if at < 0:
            return False
        if not (at and line[at - 1].isalnum()) and not line[at + len(value):at + len(value) + 1].isalnum():
            return True
        at += 1


def pins(read):
    """[(the lockfile, its line, the package, the version)] of every pinned version: uv's or poetry's lock, npm's, or a requirements file's `==`."""
    found_ = []
    for path in sorted(read["project"].glob("*")):
        if not path.is_file():
            continue
        name, text = path.name, None
        try:
            if name in ("uv.lock", "poetry.lock", "package-lock.json") or re.fullmatch(r"requirements[\w.-]*\.txt", name):
                text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if text is None:
            continue
        if name.endswith(".lock"):
            for each in tomllib.loads(text).get("package", []):
                found_.append((name, line_of(text, f'name = "{each.get("name")}"'), each.get("name", ""), each.get("version", "")))
        elif name == "package-lock.json":
            for where, each in json.loads(text).get("packages", {}).items():
                if where:
                    package = where.rsplit("node_modules/", 1)[-1]
                    found_.append((name, line_of(text, f'"{where}"'), package, each.get("version", "")))
        else:
            for at, line in enumerate(text.splitlines(), 1):
                pinned = re.match(r"\s*([A-Za-z0-9_.\-\[\]]+)\s*==\s*([^\s;#]+)", line)
                if pinned:
                    found_.append((name, at, pinned.group(1).split("[")[0], pinned.group(2)))
    return found_


def scans(read, machine, kept, advisories=None, inside=True):
    check, findings, not_run = "scans", [], []
    listed = commits(machine, kept)
    lines = {commit: added_lines(machine, commit) for commit in listed}
    for commit, added in lines.items():
        for path, at, line in added:
            kind = next((name for name, shape in start.SECRETS if shape.search(line)), None)
            if kind:
                findings.append(found(check, f"commit {commit[:7]} adds, at {path}:{at}, what reads as {kind}: a secret in any commit is pushed with the branch, "
                                             "whatever a later commit takes out. Its owner makes it new; the history is rewritten before anything is pushed",
                                      "whoever can read the repository can use it", file=path, line=at, commit=commit, command=ours(read, check), run=True, grave=True))
    files = owners_files(read)
    if files is None:
        looked_owner = "no sources.md: nothing of the owner's is listed"
    else:
        looked_owner = f"{len(files)} files sources.md lists"
        for path in files:
            try:
                values = owners_values(path)
            except (source.Refused, OSError, IndexError) as error:
                not_run.append(f"{path}, listed in sources.md, cannot be read here ({error}): it is scanned where it can be, on the owner's own machine")
                continue
            for commit, added in lines.items():
                said = set()
                for file, at, line in added:
                    for column, value in values:
                        if (file, at, column) not in said and holds_value(line, value):
                            said.add((file, at, column))
                            findings.append(found(check, f"commit {commit[:7]} adds, at {file}:{at}, a value of the column \"{column}\" of {pathlib.PurePath(path).name}, "
                                                         "a file of the owner's (sources.md): the place is rewritten with a made-up value, and the history before anything is pushed",
                                                  "the owner's own data is in what is pushed", file=file, line=at, commit=commit, command=ours(read, check), run=True, grave=True))
    install = start.command_of(read, "install")
    if not inside:
        not_run.append("the lockfile was not tried: the install is run in the VM's copy only")
        looked_lock = "the lockfile not tried"
    elif not install:
        not_run.append("the stack names no install command: the lockfile could not be tried")
        looked_lock = "the lockfile not tried"
    else:
        with clean_copy(machine) as copy:
            code, said = machine.vm(install, timeout=1800, at=copy)
            moved = machine.here(["git", "-C", str(copy), "status", "--porcelain", "--untracked-files=no"])[1].splitlines()
        if code != 0:
            findings.append(found(check, f"`{install}` fails on a clean copy: {last(said)}", "the project cannot be installed as it is pinned",
                                  command=install, run=True))
        for line in moved:
            findings.append(found(check, f"`{install}` changed {line[3:]} on a clean copy: the lockfile does not hold what is installed", "a build that installs other versions than those pinned",
                                  file=line[3:], command=install, run=True))
        looked_lock = f"`{install}` on a clean copy"
    saved = pathlib.Path(advisories) if advisories else read["made"] / ADVISORIES
    pinned = pins(read)
    if not saved.is_file():
        not_run.append(f"no saved advisory list ({start.relative(read, saved) if saved.resolve().is_relative_to(read['project'].resolve()) else saved}): "
                       f"the {len(pinned)} pinned versions were held against none")
    else:
        try:
            known = json.loads(saved.read_text(encoding="utf-8"))["advisories"]
            known = [(str(each["package"]).lower(), {str(version) for version in each["versions"]}, str(each.get("id", "")), str(each.get("says", ""))) for each in known]
        except (OSError, ValueError, KeyError, TypeError) as error:
            raise Refused(f"the saved advisory list {saved} is not as this script reads it ({error}): " + '{"advisories": [{"id": "...", "package": "NAME", "versions": ["1.2.3"], "says": "..."}]}') from None
        for file, at, package, version in pinned:
            for name, versions, number, says_ in known:
                if name == package.lower() and version in versions:
                    findings.append(found(check, f"{package} {version} is pinned, and the saved advisories list it ({number}: {says_}). Accepting it is the owner's",
                                          file=file, line=at, command=ours(read, check), run=True))
    return result(check, findings, f"{len(listed)} commits of the branch for a secret; {looked_owner}; {looked_lock}; {len(pinned)} pinned versions", not_run)


# --- the stack's checks once a slice ----------------------------------------------------------------------------------------

def once(read, machine, kept):
    """Each check the stack runs once a slice, at its end, and not at every step (`stack.ONCE_A_SLICE`: the security reading, the advisories and
    licences): its row's own command run once in the project, and what it refuses a finding; a row not picked said as not run, with the stack's reason."""
    check, findings, not_run, ran = "once", [], [], []
    rows = builder.stack.checks(read["stacked_"]) if read["stacked_"]["document"] else {}
    for kind in builder.stack.ONCE_A_SLICE:
        with_, command, limit = rows.get(kind, ("", "", ""))
        if kind not in rows:
            not_run.append(f"{kind}: not run: the stack has no row of it, and the stack stage gives every check a row or says why not")
        elif re.match(r"not picked\b", with_, re.I):
            not_run.append(f"{kind}: not run, as the stack says: {with_}")
        elif not command:
            not_run.append(f"{kind}: not run: its row names no command; the stack stage writes the command that runs it")
        else:
            code, said = machine.vm(command, timeout=1800)
            ran.append(f"{kind}: `{command}` ended with {code}")
            findings += [] if code == 0 else refused_by_tool(read, kind, command, limit, code, said, check)
    return result(check, findings, "; ".join(ran) or "no check run", not_run)


TOOL_SAYS = re.compile(r"^(?:\s*-->\s*)?(?P<file>[^\s:]+):(?P<line>\d+)(?::\d+)?(?::\s*(?P<says>\S.*))?$", re.M)


def refused_by_tool(read, kind, command, limit, code, said, check):
    """Each place a tool's words name as `FILE:LINE[:COLUMN]: WHAT` (or `--> FILE:LINE:COLUMN` under its words), in a file of the project, as a finding;
    one finding with its last words where it names none."""
    findings, before = [], ""
    for line in said.splitlines():
        hit = TOOL_SAYS.match(line)
        if hit and (read["project"] / hit["file"]).is_file():
            findings.append(found(check, f"{hit['says'] or before}: the stack's {kind} refuses it ({limit or 'its row gives no rule'})", file=hit["file"],
                                  line=int(hit["line"]), command=command, run=True))
        elif line.strip() and not line.startswith(" "):
            before = line.strip()
    return findings or [found(check, f"`{command}`, the stack's {kind}, ended with {code}: {last(said)}", "what the stack's tool refuses goes out with the slice",
                              command=command, run=True)]


# --- the built screens: measured, captured, compared ------------------------------------------------------------------------

def capture(page, png):
    """The seam: one saved page drawn in a real browser, 360 across, and its picture written to `png`. (whether it was, the browser's last words).
    The browser is the VM's; the unit tests put a stand-in here."""
    command = start.screens.browser()
    if not command:
        return False, "no browser on this machine"
    try:
        done_ = subprocess.run([command, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--window-size=360,800",
                                f"--screenshot={png}", pathlib.Path(page).resolve().as_uri()], capture_output=True, timeout=90)
    except (OSError, subprocess.SubprocessError) as error:
        return False, f"{type(error).__name__}: {error}"[:200]
    return pathlib.Path(png).is_file(), last(done_.stderr.decode("utf-8", "replace"))


def measure(page):
    """The seam: what a page shows once drawn 360 across, as planning's screens measure it ([(kind, what, detail)]), or the browser's last words."""
    command = start.screens.browser()
    return start.screens.opened(pathlib.Path(page), command) if command else "no browser on this machine"


def states_named(kept):
    """{a state: the rows that name it} of the register."""
    held = {}
    for row in kept["rows"]:
        for state in row["shown"]:
            held.setdefault(state["state"], []).append(row["name"])
    return held


def screens(read, machine, kept):
    check, findings, not_run = "screens", [], []
    pages, captures = read["made"] / PAGES, read["made"] / CAPTURES
    saved = sorted(pages.glob("*.html")) if pages.is_dir() else []
    if not saved:
        not_run.append(f"no page was saved by the build's tests in {start.made_in(read)}/{PAGES}/: the helper that drives pages is to save each page a test "
                       "compares with a plan's page, under that state's name (`design/end-evals.md`, section 10)")
    system = start.screens.system(read["planning"])
    colours = {value.lower()[:7] for name, value in (system["tokens"] if system else {}).items() if start.screens.kind_of(name) == "colour"}
    named_ = states_named(kept)
    for state in sorted(set(named_) - {page.stem for page in saved}):
        findings.append(found(check, f"{state}, which {', '.join(named_[state])} names, was reached by no test: no page of it was saved", f"{state} as a person meets it is checked by nothing",
                              address=f"state {state}", row=named_[state][0], command=ours(read, check)))
    drawn = 0
    for page in saved:
        where = start.relative(read, page)
        for each in start.screens.page_problems(start.screens.Page(page.read_text(encoding="utf-8", errors="replace")), colours):
            findings.append(found(check, f"{page.stem}: {each}", file=where, address=f"state {page.stem}", command=ours(read, check), run=True))
        measured = measure(page)
        if isinstance(measured, str):
            not_run.append(f"{page.stem} was not measured as drawn: {measured}")
        else:
            for kind, what, detail in measured:
                words = start.screens.MEASURED.get(kind, "{what}: {detail}").format(what=what, detail=detail)
                findings.append(found(check, f"{page.stem}: {words}", file=where, address=f"state {page.stem}", command=ours(read, check), run=True))
        captures.mkdir(parents=True, exist_ok=True)
        ok, said = capture(page, captures / f"{page.stem}.png")
        if ok:
            drawn += 1
        else:
            findings.append(found(check, f"{page.stem} failed to capture: {said}", "a state nobody can be shown", address=f"state {page.stem}", command=ours(read, check), run=True))
    return result(check, findings, f"{len(saved)} saved pages measured, {drawn} captured; {len(named_)} states the register's rows name", not_run)


# --- the journeys, each run once on the head with its video, its trace and a frame of each row (the owner's method of 2026-12-17) -----------------------

def journey_files(copy, at):
    """{a journey: its file, as a path from the project's folder} of the files under `at` in a copy, each by its `kd-journey:` mark."""
    found = {}
    for path in sorted((copy / at).rglob("*")) if at and (copy / at).is_dir() else []:
        if path.is_file():
            hit = JOURNEY_MARK.search(path.read_text(encoding="utf-8", errors="replace"))
            if hit:
                found.setdefault(hit.group(1), path.relative_to(copy).as_posix())
    return found


def not_shown(read, machine, kept):
    """{a row no state shows: [its tests: the row's own (through the product) and the tests of its branches]}, from the marks the project holds."""
    rows = [row["name"] for row in register.criteria(kept) if not row["shown"]]
    held = {row: [] for row in rows}
    for path, mark in sorted(builder.tests(read, machine, kept)[0].items()):
        if isinstance(mark, dict) and mark["row"] in held and mark["kind"] in ("holds", "branch"):
            held[mark["row"]].insert(0, path) if mark["kind"] == "holds" else held[mark["row"]].append(path)
    return held


def kept_file(folder, name, data):
    path = folder / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def journeys(read, machine, kept):
    """Each journey file run alone on a clean copy of the head by `journey-one`, with the made-up settings: its video and its trace kept in the build's
    folder (`journeys/J1/video.webm`, `trace.zip`), passed or not, and for each row it names as a step a still frame (`frames/ROW.jpg`, the frame as
    the trace holds it) and the moment, in seconds from the video's start. One record, `journeys.json`, beside the end's. A journey that fails is a
    finding, grave where a row it shows is of high harm; a shown row with no frame is a finding. Where the stack picks no journey tool, not run, with
    its reason, and no finding."""
    check, findings, not_run = "journeys", [], []
    base, head = read["made"] / JOURNEYS, machine.git("rev-parse", "HEAD")[1].strip()
    record = {"journeys": 1, "at": start.now(), "commit": head, "journeys run": {}, "not shown": not_shown(read, machine, kept)}
    tool = start.journeys_of(read)
    if not tool:
        why = start.not_picked_why(read, "journeys") or ("the slice has no screen" if not start.has_screens(read) else "the stack was drawn before the journeys were asked")
        record["not run"] = why
        start.write(read["made"] / JOURNEYED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        return result(check, [], "nothing", [f"not run: the stack picks no journey tool ({why})"])
    value, at = entry(kept, start.JOURNEY_ONE), entry(kept, start.JOURNEYS_AT).strip().strip("/")
    if "{file}" not in value or "{out}" not in value or not at:
        raise Refused(f"the register's `{start.JOURNEY_ONE}` and `{start.JOURNEYS_AT}` are not both written: step 0 writes and proves them")
    shown = {row["name"]: row for row in register.criteria(kept) if row["shown"]}
    names, given = list(shown), start.made_up_settings(kept) or {}
    if base.exists():
        shutil.rmtree(base)
    environ = machine.environ
    machine.environ = {**environ, **given, builder.NO_BROWSER: "1"}
    try:
        with clean_copy(machine) as copy:
            install = start.command_of(read, "install")
            if install:
                code, said = machine.vm(install, timeout=1800, at=copy)
                if code != 0:
                    raise Refused(f"`{install}` fails in a clean copy of the head ({last(said)}): the journeys cannot be run on it")
            files = journey_files(copy, at)
            for name, path in files.items():
                folder, began = base / name, time.monotonic()
                code, said = machine.vm(builder.placed(value, path, folder / "run"), timeout=1800, at=copy)
                videos, traces = start.journeys.recorded(folder / "run")
                held = {"file": path, "passed": code == 0, "seconds": round(time.monotonic() - began), "rows": {}}
                if videos:
                    held["video"] = start.relative(read, kept_file(folder, "video.webm", videos[0].read_bytes()))
                if traces:
                    held["trace"] = start.relative(read, kept_file(folder, "trace.zip", traces[0].read_bytes()))
                shutil.rmtree(folder / "run", ignore_errors=True)
                trace = None
                try:
                    trace = start.journeys.read_trace(folder / "trace.zip") if traces else None
                except ValueError as error:
                    not_run.append(f"{name}'s trace could not be read: {error}")
                text = (copy / path).read_text(encoding="utf-8", errors="replace")
                for row, title in start.journeys.step_marks(text, names):
                    # the row's step by its name and a colon, as the trace holds it (a title built at run time is there expanded); its title the trace's
                    step = start.journeys.step_of(trace, row) if trace else None
                    frame = start.journeys.frame_of(trace, row) if step else None
                    held["rows"][row] = {"title": step["title"] if step else title, "at": start.journeys.moment(trace, row) if step else None,
                                         **({"frame": start.relative(read, kept_file(folder / FRAMES, f"{frame_name(row)}.jpg", frame))} if frame else {}),
                                         **({} if step or trace is None else {"no step": f"the trace holds no step whose title opens with `{row}:`"})}
                if code != 0:
                    harms = [shown[row]["harm"] for row in held["rows"] if row in shown]
                    findings.append(found(check, f"the journey {name} ({path}) fails: {last(said)}", "a person going this way through the screens meets "
                                          "what the journey's failing step says", file=path, command=builder.placed(value, path, "OUT"), run=True,
                                          grave="high" in harms, row=next(iter(held["rows"]), "")))
                record["journeys run"][name] = held
    finally:
        machine.environ = environ
    framed = {row for held in record["journeys run"].values() for row, each in held["rows"].items() if each.get("frame")}
    for row in shown:
        if row not in framed:
            findings.append(found(check, f"{row} is shown at {', '.join(each['state'] for each in shown[row]['shown'])} and no journey kept a frame of it"
                                  + unframed_why(record, row), "what the row says is shown is seen by nobody before the merge", row=row, command=ours(read, check)))
    start.write(read["made"] / JOURNEYED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return result(check, findings, f"{len(record['journeys run'])} journeys run on {head[:7]}, {len(framed)} of {len(shown)} shown rows with a frame", not_run)


def unframed_why(record, row):
    """Why a shown row has no frame, from the journeys' record: the file that names its step and what was looked for in its trace, or that no journey
    file names it as a step; '' where no journey ran."""
    named = [(name, held) for name, held in (record.get("journeys run") or {}).items() if row in (held.get("rows") or {})]
    if not named:
        return ": no journey file names it as a step (`test.step('" + row + ": what she sees', ...)`)" if record.get("journeys run") else ""
    name, held = named[-1]
    each = held["rows"][row]
    if each.get("no step"):
        return (f": {held.get('file')} ({name}) names its step `{each.get('title')}`, and {each['no step']}" + ("" if held.get("passed") else
                ", the journey failing before it") + "; a step's title opens with its row's name and a colon, as it runs")
    if not held.get("trace"):
        return f": {held.get('file')} ({name}) names its step, and its run left no trace to take a frame from"
    return f": {held.get('file')} ({name}) names its step `{each.get('title')}`, and its trace holds no frame at or before the step's end"


def frame_name(row):
    """A row's name as a file's: `renew-and-pay / 1` is `renew-and-pay-1`."""
    return re.sub(r"[^\w.-]+", "-", row).strip("-")


def pixels(path):
    """(width, height, the pixels as bytes, four a pixel) of a PNG of eight bits a channel, not interlaced, as a browser writes one."""
    data = pathlib.Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    at, head, packed = 8, None, b""
    while at < len(data):
        length, kind = struct.unpack(">I4s", data[at:at + 8])
        body = data[at + 8:at + 8 + length]
        if kind == b"IHDR":
            head = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            packed += body
        elif kind == b"IEND":
            break
        at += 12 + length
    if head is None:
        raise ValueError("no header")
    width, height, depth, colour, _compression, _filter, interlace = head
    channels = {0: 1, 2: 3, 4: 2, 6: 4}.get(colour)
    if depth != 8 or channels is None or interlace:
        raise ValueError(f"a PNG of {depth} bits, colour type {colour}, interlaced {interlace}: not read here")
    raw, step, out, before = zlib.decompress(packed), width * channels, bytearray(), bytearray(width * channels)
    for row in range(height):
        kind, line = raw[row * (step + 1)], bytearray(raw[row * (step + 1) + 1:(row + 1) * (step + 1)])
        for at_ in range(step):
            left = line[at_ - channels] if at_ >= channels else 0
            up, corner = before[at_], (before[at_ - channels] if at_ >= channels else 0)
            if kind == 1:
                line[at_] = (line[at_] + left) & 255
            elif kind == 2:
                line[at_] = (line[at_] + up) & 255
            elif kind == 3:
                line[at_] = (line[at_] + (left + up) // 2) & 255
            elif kind == 4:
                guess = left + up - corner
                near = min((abs(guess - left), 0, left), (abs(guess - up), 1, up), (abs(guess - corner), 2, corner))[2]
                line[at_] = (line[at_] + near) & 255
        before = line
        for at_ in range(0, step, channels):
            one = line[at_:at_ + channels]
            out += {1: bytes((one[0],) * 3 + (255,)), 2: bytes((one[0],) * 3 + (one[1],)), 3: bytes(one) + b"\xff", 4: bytes(one)}[channels]
    return width, height, bytes(out)


def no_difference(one, other):
    """The rule of what passes as no difference between two captures of a state: the same size, and at most SHARE of the pixels with a channel
    moved by more than CHANNEL. Its figures are CHANNEL and SHARE above, and nowhere else."""
    (width, height, first), (width_, height_, second) = one, other
    if (width, height) != (width_, height_):
        return False
    moved = sum(1 for at in range(0, len(first), 4) if any(abs(first[at + each] - second[at + each]) > CHANNEL for each in range(4)))
    return moved <= SHARE * width * height


def compare(read, machine, kept, kept_folder, now_folder=None):
    check, findings = "compare", []
    before, after = pathlib.Path(kept_folder), pathlib.Path(now_folder) if now_folder else read["made"] / CAPTURES
    if not before.is_dir():
        raise Refused(f"{before} is no folder of captures kept at a merge: it is named as the folder that holds STATE.png for each state")
    touched, shown, new = states_named(kept), [], []
    was = {path.stem: path for path in sorted(before.glob("*.png"))}
    now = {path.stem: path for path in sorted(after.glob("*.png"))} if after.is_dir() else {}
    for state, path in was.items():
        if state not in now:
            findings.append(found(check, f"{state} was captured at the last merge and failed to capture now", "a state nobody can be shown",
                                  address=f"state {state}", command=ours(read, check)))
            continue
        try:
            same = no_difference(pixels(path), pixels(now[state]))
        except (OSError, ValueError, zlib.error) as error:
            findings.append(found(check, f"{state}'s captures cannot be read ({error})", address=f"state {state}", command=ours(read, check)))
            continue
        if same:
            continue
        if state in touched:
            shown.append({"state": state, "before": str(path), "after": str(now[state]), "named by": ", ".join(touched[state])})
        else:
            findings.append(found(check, f"{state} is drawn otherwise than when it was kept at the last merge, and no row of this slice names it: a screen this slice does not touch changed",
                                  "a screen that was right, changed by a slice that had no business with it", address=f"state {state}", command=ours(read, check), run=True))
    new = [{"state": state, "after": str(path)} for state, path in now.items() if state not in was]
    return result(check, findings, f"{len(was)} states kept, {len(now)} captured now; the rule of no difference: a channel moved by more than {CHANNEL}, "
                                   f"on at most {SHARE:.2%} of the pixels", [], **{"shown to the owner": shown, "new": new})


# --- the mutation tool's adapter ---------------------------------------------------------------------------------------------

def mutate(machine, copy):
    """The seam: mutmut run in the clean copy with our settings, and read. (how its run ended, what `mutmut results` printed,
    {a survivor: what `mutmut show` printed of it}). The unit tests put a stand-in here; it is never run outside the VM."""
    code, said = machine.vm("mutmut run", timeout=3600, at=copy)
    results = machine.vm("mutmut results", timeout=600, at=copy)[1]
    shows = {}
    for line in results.splitlines():
        hit = RESULT.match(line)
        if hit and hit.group(2) == "survived":
            shows[hit.group(1)] = machine.vm(f"mutmut show {hit.group(1)}", timeout=120, at=copy)[1]
    return code, said, results, shows


def unit_tests(read, machine, kept):
    """The tests that import the product's code and start nothing: no process, no socket, no request, in them or in a helper of the tests they import."""
    marked, _helpers = builder.tests(read, machine, kept)
    code = builder.modules([path for path in builder.code_files(read, machine) if path.endswith(".py")])
    helpers = builder.modules([path for path in builder.code_files(read, machine, tests=True) if path.endswith(".py")])
    found_ = []
    for path, mark in sorted(marked.items()):
        if not isinstance(mark, dict) or not path.endswith(".py"):
            continue
        text = start.text_of(read, path) or ""
        try:
            names = [name for _at, name in builder.imported(path, text)]
        except SyntaxError:
            continue
        reaches = [helpers[each] for each in filter(None, (builder.module_of(name, helpers) for name in names)) if helpers[each] != path]
        if any(builder.module_of(name, code) for name in names) and not STARTS.search(text) and not any(STARTS.search(start.text_of(read, each) or "") for each in reaches):
            found_.append(path)
    return found_


def settings_text(paths, tests, copies):
    """mutmut's own settings, as `[tool.mutmut]` of pyproject.toml: the code the slice changed, the tests that import it, and what those tests read beside."""
    listing = lambda items: "[" + ", ".join(json.dumps(each) for each in items) + "]"   # noqa: E731
    return ("\n[tool.mutmut]\n" f"paths_to_mutate = {listing(paths)}\n" f"pytest_add_cli_args_test_selection = {listing(tests)}\n"
            f"also_copy = {listing(copies)}\n")


def survivors(results, shows):
    """([{key, file, line, function, status}] survived, [{key, function, status}] reached by no test) of what mutmut printed."""
    alive, unreached = [], []
    for line in results.splitlines():
        hit = RESULT.match(line)
        if not hit:
            continue
        key, status = hit.groups()
        module, _, rest = key.rpartition(".")
        function = re.sub(r"__mutmut_\d+$", "", rest)
        function = function[2:] if function.startswith("x_") else function.replace("xǁ", "", 1).replace("ǁ", ".")
        if status == "survived":
            file, at = module.replace(".", "/") + ".py", 0
            diff = shows.get(key, "")
            named_file = re.search(r"^\+\+\+ (?:b/)?(\S+)", diff, re.M)
            file = named_file.group(1) if named_file else file
            hunk = re.search(r"^@@ -(\d+)", diff, re.M)
            if hunk:
                at = int(hunk.group(1))
                for each in diff[hunk.end():].split("\n")[1:]:
                    if each.startswith("-"):
                        break
                    if not each.startswith("+"):
                        at += 1
            alive.append({"key": key, "file": file, "line": at, "function": function, "status": status})
        elif status in ("no tests", "not checked"):
            unreached.append({"key": key, "function": f"{module}.{function}", "status": status})
    return alive, unreached


def nearest_row(read, machine, kept, function, module):
    """The row of the test nearest a function: a test of a branch that names it first, then a row's own test that names it, then any that imports its module."""
    marked, _helpers = builder.tests(read, machine, kept)
    bare = function.rsplit(".", 1)[-1]
    order = []
    for path, mark in sorted(marked.items()):
        if isinstance(mark, dict) and mark["kind"] in ("holds", "branch"):
            text = start.text_of(read, path) or ""
            order.append((0 if re.search(rf"\b{re.escape(bare)}\b", text) and mark["kind"] == "branch" else 1 if re.search(rf"\b{re.escape(bare)}\b", text)
                          else 2 if module and module in text else 3, path, mark["row"]))
    order = [each for each in sorted(order) if each[0] < 3]
    return order[0][2] if order else ""


def mutation(read, machine, kept):
    """The mutation tool's run (`mutated`), and beside its survivors what the builder's script recorded of each step for the tool and the readers
    (`recorded`): whether a test can fail is what the tool's survivors near its row and the readers say, since the script no longer proves it."""
    each = mutated(read, machine, kept)
    listed = [one for number, step in kept.get("steps", {}).items() for one in recorded(read, kept, number, step, each["check"])]
    return {**each, "findings": listed + each["findings"], "not seen failing": sum(len(step.get("not seen failing", [])) for step in kept.get("steps", {}).values())}


def recorded(read, kept, number, step, check):
    """What the builder's script recorded of one step, each a finding with its file and row, in one place: each test never seen failing on what it
    asserts (held already at its red and passing without the step's code, failed by an error, or not reached), each written after its code, each row
    built before its test, each mark shortened since its red, and each limit of shape knowingly not met."""
    command, firsts = ours(read, check), builder.reds_of(kept, number, last=False)
    listed = [found(check, f"{one['test']} was never seen failing on what it asserts ({one['why']} at its red, step {number}, {one['row']}): whether it can fail is "
                    "for the mutation tool's survivors near its row, and the readers", "a test that may pass whatever the code does",
                    file=one["test"], row=one["row"], command=command) for one in step.get("not seen failing", [])]
    listed += [found(check, f"{test} was written after its code: it passed at its red (step {number}, {row}) and fails on the project as the step found it "
                     f"({red['without']}), so it tells the step's code from none, and nobody saw it fail on the code it holds",
                     "a test shaped after the code it holds, which may follow its guards one for one", file=test, row=row, command=command)
               for test, (red, row) in sorted(firsts.items()) if red.get("shown") == builder.HELD and builder.failed_without(red.get("without"))]
    own = {row: test for test, (red, row) in sorted(firsts.items(), key=lambda item: -item[1][0].get("n", 0)) if red.get("kind") == "holds"}
    listed += [found(check, f"{row} was built before its test: its own test" + (f", {own[row]}," if row in own else "") + f" was held already when first run (step {number})",
                     "a row whose code no failing test asked for", file=own.get(row, ""), row=row, command=command) for row in step.get(builder.BUILT_BEFORE, [])]
    listed += [found(check, f"{one['test']}: its mark kd-{one['kind']} was shortened after its red, from \"{one['was']}\" to \"{one['now']}\" (step {number})",
                     "a test whose words say less than when it was seen red", file=one["test"], row=firsts.get(one["test"], ({}, ""))[1], command=command)
               for one in step.get(builder.SHORTENED, [])]
    return listed + [found(check, f"{each['limit']}" + (f" ({', '.join(each['rules'])})" if each.get("rules") else "") + f" is knowingly not met in step {number}, "
                           f"for {each['row']}: {each['why']}", "a reader meets code the stack's limit refused, kept as it is for the reason given",
                           file=each["file"], row=each["row"], command=command) for each in step.get("unmet", [])]


def mutated(read, machine, kept):
    check = "mutation"
    if not any((read["project"] / name).is_file() for name in ("pyproject.toml", "setup.py", "setup.cfg")):
        return result(check, [], "nothing", ["not run: no tool for this stack (the mutation tool is mutmut, for Python, and this project is not one)"])
    tests_ = unit_tests(read, machine, kept)
    if not tests_:
        return result(check, [], "nothing", ["not run: no test imports the code and starts nothing, so the tool has nothing to run"])
    base = kept.get("from", "")
    moved = start.changed(machine, base, "HEAD") if base else {path: "A" for path in builder.files(machine)}
    paths = sorted(path for path, how in moved.items() if how != "D" and path.endswith(".py") and path in builder.code_files(read, machine)
                   and (start.text_of(read, path) or "").strip())
    if not paths:
        return result(check, [], "nothing", ["not run: the slice's commits changed no Python code"])
    copies = sorted({path.split("/")[0] for path in tests_ if "/" in path} | ({start.ENTRIES.split("/")[0]} if (read["project"] / start.ENTRIES).is_file() else set()))
    began = time.monotonic()
    with clean_copy(machine) as copy:
        manifest = copy / "pyproject.toml"
        held = manifest.read_text(encoding="utf-8") if manifest.is_file() else ""
        if "[tool.mutmut]" in held:
            return result(check, [], "nothing", ["not run: the project has mutmut settings of its own, and ours would be a second"])
        manifest.write_text(held + settings_text(paths, tests_, copies), encoding="utf-8", newline="\n")
        code, said, results, shows = mutate(machine, copy)
    minutes = round((time.monotonic() - began) / 60, 1)
    alive, unreached = survivors(results, shows)
    lines = {path: set(start.added(machine, base, "HEAD", path)) if base else None for path in paths}
    findings, outside = [], 0
    for each in alive:
        if lines.get(each["file"]) is not None and each["line"] not in lines[each["file"]]:
            outside += 1
            continue
        row = nearest_row(read, machine, kept, each["function"], each["file"][:-3].replace("/", "."))
        findings.append(found(check, f"a change to {each['function']} ({each['key']}) is noticed by no test that imports the code" + ("" if row else "; no test names it"),
                              file=each["file"], line=each["line"], row=row, command=f"mutmut show {each['key']}", run=True))
    not_run = [] if code == 0 else [f"`mutmut run` ended with {code}: {last(said)}"]
    return result(check, findings, f"{len(paths)} files of code the slice changed, {len(tests_)} tests that import the code; {len(alive)} survived ({outside} on lines "
                                   f"the slice did not add), {len(unreached)} reached by no test that imports the code; {minutes} minutes", not_run,
                  **{"not reached": [{"function": each["function"], "status": each["status"]} for each in unreached], "minutes": minutes})


# --- all of them -------------------------------------------------------------------------------------------------------------

def all_(read, machine, kept, kept_folder=None, advisories=None, out=sys.stdout):
    record = {"end": 1, "at": start.now(), "commit": machine.git("rev-parse", "HEAD")[1].strip(), "checks": []}
    for check in ORDER:
        if check == "mutation" and builder.way_of_build(json.loads((read["made"] / "conducted.json").read_text(encoding="utf-8"))
                                                         if (read["made"] / "conducted.json").is_file() else {}) == "principles":
            # The principles way's end makes its own mutation of the slice's unit tests, on any stack (`conduct.py`): this check, mutmut's alone, would
            # say beside it that no mutation was run (met in the four arms' pass 4).
            record["checks"].append(result(check, [], "the slice's own mutation, made by the end of the principles way, its questions in the pull request"))
            continue
        if check == "compare" and not kept_folder:
            record["checks"].append(result(check, [], "nothing", ["not run: no captures kept at an earlier merge were named (--kept): a first slice has none"]))
            continue
        try:
            done_ = {"done": done, "brought": brought, "imports": imports, "ports": ports, "outside": outside, "gaps": gaps, "once": once, "screens": screens, "journeys": journeys, "tests": tests, "mutation": mutation}.get(check)
            each = (done_(read, machine, kept) if done_ else scans(read, machine, kept, advisories) if check == "scans"
                    else compare(read, machine, kept, kept_folder))
        except (Refused, start.Refused) as error:
            each = result(check, [], "nothing", [f"refused: {error}"], refused=str(error))
        record["checks"].append(each)
        say(each, out)
    start.write(read["made"] / RECORD, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    count = sum(len(each["findings"]) for each in record["checks"])
    stopped = [each["check"] for each in record["checks"] if each.get("refused")]
    print(f"\n{count} findings by {len(ORDER)} checks" + (f"; refused: {', '.join(stopped)}" if stopped else "") + f". Kept in {start.made_in(read)}/{RECORD}.", file=out)
    return 1 if count or stopped else 0


COMMANDS = {"done": 2, "brought": 2, "imports": 2, "ports": 2, "outside": 2, "gaps": 2, "scans": 2, "once": 2, "screens": 2, "journeys": 2, "compare": 3, "tests": 2, "mutation": 2, "all": 2}
OPTIONS = {"scans": ("--advisories",), "compare": ("--captures",), "all": ("--kept", "--advisories")}


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder, rest = arguments[0], arguments[1], list(arguments[2:])
    given, plain_ = {}, rest[:COMMANDS[command] - 2]
    rest = rest[COMMANDS[command] - 2:]
    while rest:
        if rest[0] not in OPTIONS.get(command, ()) or len(rest) < 2:
            print(__doc__, file=out)
            return 2
        given[rest[0]] = rest[1]
        rest = rest[2:]
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or start.Machine(read["project"])
    try:
        inside = machine.where() == "inside"
        if not inside and command != "scans":
            raise Refused(start.INSIDE_ONLY)
        try:
            kept = start.kept_register(read, machine)
        except (register.Unreadable, start.Unasked) as error:
            raise Refused(f"the register could not be read: {error}") from None
        if kept is None:
            raise Refused(f"the build of {read['folder'].name} has not started: there is no register yet. The start's `start` command makes it")
        kept = start.healed(read, machine, kept, out)        # stale only by the planner's answers: made again, keeping what the build wrote
        if start.state(read, kept).startswith("stale"):
            raise Refused("the plan changed after the register was made: the register is made again first, with the start's `register` command")
        machine.environ = {**machine.environ, builder.REGISTER_AT: str(read["register"])}
        if command == "all":
            with builder.settings_given(machine, kept):
                return all_(read, machine, kept, given.get("--kept"), given.get("--advisories"), out)
        if command == "scans":
            each = scans(read, machine, kept, given.get("--advisories"), inside)
        elif command == "compare":
            each = compare(read, machine, kept, plain_[0], given.get("--captures"))
        else:
            with builder.settings_given(machine, kept):
                each = {"done": done, "brought": brought, "imports": imports, "ports": ports, "outside": outside, "gaps": gaps, "once": once, "screens": screens,
                        "journeys": journeys, "tests": tests, "mutation": mutation}[command](read, machine, kept)
        say(each, out)
        return 1 if each["findings"] else 0
    except (Refused, start.Refused) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
