#!/usr/bin/env python3
"""The start of a build: what is checked before any code is written, what a builder is handed, and step 0's proofs.

A slice's plan is merged. Before a builder writes anything, this script answers each check with a yes, a no or a
later and a plain sentence, and refuses the start on any no. It then makes the slice's branch, the register (a row a
criterion, under the name planning gave it), the list of what exists and the hand-over a builder is given, all from
the plan's documents and never from a summary. After a builder has made step 0 it proves that the one check command
passes, that it fails when a test is broken, and that the product starts by the registered command and answers at
the registered address. It changes no document of the plan.

Where each command is run:

    on the user's own machine, in the project's folder, and nowhere else (the code host is signed in to there, and
    the VM's locks and the hosts it may reach are set and read there):
    python3 -I start.py next SLICE      each check before the start: yes, no or later
    python3 -I start.py start SLICE     refuse on any no; else the branch, the register, what exists and the hand-over,
                                        made in the VM's copy of the project and committed nowhere; and the name and address
                                        this folder's git commits as, set in the VM's copy
    python3 -I start.py start SLICE --proof            the start for the stack's proof, before the plan's merge (`steer.py prove`, 0.1.34): the plan
                                        drawn ready and not merged; its documents as they stand here (and the project's `.gitignore`) laid
                                        in the VM's copy as one commit on the default branch, by git's plumbing alone, and the branch made
                                        from it; the register keeps `before the merge`. The other checks are as before
    python3 -I start.py start SLICE --kept NAME...     the same, where the owner was asked of each file this folder holds that
                                        the repository does not, and said to keep it there: each is named as the check named it

    inside the project's VM, in its copy of the project, and nowhere else (what a builder wrote is run nowhere else):
    python3 -I start.py set SLICE ENTRY VALUE          the builder writes an entry of the register: start, address, load,
                                                       or another the project's tests from outside need. The value is kept
                                                       as written, its ends too
    python3 -I start.py unset SLICE ENTRY              the builder takes an entry out again
    python3 -I start.py step0 SLICE TEST OLD NEW       the proofs of step 0. TEST is the trivial test's file, OLD the words
                                                       in it to change and NEW what they become, so that it fails. It commits
                                                       nothing: step 0's commit is the builder's script's to make, at its gate
                                                       (`builder.py gate SLICE MESSAGE`, before any step is opened). Among its
                                                       proofs, each limit the stack gives (below), and `test-one-covered`
                                                       (how one test file is run with line coverage, written as an lcov file in
                                                       {out}): run on the trivial test, it passes and its lcov names a file of the
                                                       product with a line run; or `none: WHY` where the stack has no coverage tool.
                                                       Not asked of a build whose step 0 was committed before it was
    python3 -I start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2 [--journey TEST3 OLD3 NEW3]
                                                       the same, where the stack picks an integration client (`For: integration`):
                                                       TEST is then read as a unit test (it imports the code and starts nothing);
                                                       TEST2, the trivial integration test, makes the product whole with the client (or
                                                       starts it at a free port), asks its address and reads the answer with the parser,
                                                       and is proven by `test-one`: it passes, fails with OLD2 turned to NEW2, is read as
                                                       an integration test by the audit's own reading, and names the client and the parser
                                                       (or a helper it uses does). Where the stack picks the journeys, the journey tool's
                                                       browser is installed first by the stack's `browser` command (its time and size kept
                                                       in the register, `browser`), and TEST3, the trivial journey in `journeys-at`, with one
                                                       step `step 0: it answers`, is proven by `journey-one`: it passes, writes a video and a
                                                       trace in {out}, the step is found in the trace and a frame of it read (the trace's
                                                       form of the stack's own version, proven before any journey is written), and it fails
                                                       with OLD3 turned to NEW3; the stack's test command still passes beside it. A trace this
                                                       version writes otherwise than the scripts read, or with no frame, is no builder's to
                                                       put right: step 0 stops for the owner (`for the owner` in the register), and nothing
                                                       is guessed. None of this is asked where the stack picks no client
    python3 -I start.py load SLICE FIND AT NAME=FILE   the proof of the load command: a FILE that is made up, for each `{NAME}`
                                                       of the command, FIND a value written in one (free words, a number, an
                                                       amount or a code: a made-up value of the same form is put in its place),
                                                       AT the path of the page that shows it (where FIND is in the path, the
                                                       made-up value is put there too)
    python3 -I start.py next SLICE      once started: what step 0 still lacks, and which entries are written and not proven
    python3 -I start.py register SLICE  the register, what exists and the hand-over made again from the plan as it stands
                                        (after a gap went back to planning), keeping what the build wrote
    python3 -I start.py onto SLICE REF [--merged]      a register the proof made before the merge: step 0 put on the commit REF names, the plan laid
                                        again (`refs/kd/plan`) or merged (`refs/kd/merged`, with `--merged`): its commits rebased, or the
                                        branch moved keeping what is in no commit; proven again where the stack's drawing changed since;
                                        the register made again

    in either place (outside, the VM is asked):
    python3 -I start.py state SLICE     none | started, step 0 not proven | step 0 proven | stale

SLICE is the slice's folder, for example planning/slice-001.

What the start asks of the VM it asks from outside, as plain shell commands through the VM tool: no word is carried
into the VM saying that the outside checks passed, and the start needs nothing of this plugin inside the VM. What it
makes goes in building/SLICE-NAME of the VM's copy, beside the planning folder, and is kept out of every commit by a
line of that copy's own `.git/info/exclude` (never the project's `.gitignore`): register.json (the record, written
only by this script; see `register.py`), register.md (drawn from it, for reading), exists.md and handover.md. Nothing
is written, switched or committed in the user's own folder.

Two files of the build's are in the commits, in `.kd/`, so that a test finds them in a clean copy, in a copy as a step
found it, and in the project's own workflow, where there is no register. Neither is written by hand: each is drawn over,
and neither is anyone's work left uncommitted.

    .kd/entries.json        the register's entries as they stand (each entry's value, and nothing else of the register), drawn
                            at every `set` and before every commit the builder's script makes. A test that reaches the product from
                            outside reads `start` and `address` there
    .kd/shown-words.json    what each state of a screen says, drawn from the plan's pages at the start, at `register` and before
                            every commit, where the slice has a screen:
                            {"drawn": "...", "states": {"S1": {
                              "entered": "the subscriber opens her link ...; or she follows Renew it now from S6",
                              "leaves": [{"by": "Pay {the sheet's price} and renew", "to": "S2"}, ...],
                              "says": [{"kind": "heading", "says": "Renew your season ticket", "places": []},
                                       {"kind": "text", "says": "... runs until {the season's last day}.", "places": ["the season's last day"],
                                        "note": "(left out when she came from S6)"}, ...]}, ...}}
                            `entered` is how the state is entered and `leaves` each way out (by what, to which state), as the screens
                            document writes them; a state with no way out has `"leaves": []` and `ends`, why. A state entered two ways
                            is reached by a test both ways. `says` is in its page's order: each sentence of its `Says:`, and the words
                            of every button and link of its page, said or not, the same words of one kind once. `kind` is what holds
                            the words on the page: a heading, a button, a link, or text (anything else). Each entry is one sentence,
                            read alone: a name in braces is a place where the page shows an example of the product's data, `places`
                            names them, and `note` is what its `Says:` line writes after the words, where it writes something. No
                            example's value is in the file: it is the plan's (the pages, and `exists.md`'s list), never a test's data,
                            since a product that held it would pass. A test takes the one sentence it needs, puts its own data in that
                            sentence's places, and compares it with what the product's page says

Where the stack picks an integration client (`For: integration`, the owner's method of 2026-12-17), no helper that drives pages is laid: a test speaks
to the product with the client and reads its pages with the stack's parser, and a browser is driven by the journey tool alone. Where it picks the
journeys too, `.kd/journeys.json` is drawn beside the shown words, from the screens' states and the register's rows (`journeys.py`), at the start, at
`register` and before every commit: the journeys step's builder writes one journey file a drawn journey.

The helper that drives pages (a person at a browser that runs no script: `helper/drive.py` beside this file, with the two files it loads) is the
build's own, one copy. The start lays it into the VM's copy as `tests/drive.py`, `tests/drive_page.py` and `tests/drive_wire.py`, in no commit (step
0's commit holds it, as it holds `.kd/shown-words.json`), where the plan's stack serves pages such a browser can read: the slice has a screen, the
stack's language is Python (the helper's own: a test of another language cannot load it), and no page of the plan loads a script. A file of one of
those names the project holds already is left as it is, and then none is laid. The register says which (`helper`: the files laid and the one a test
loads, or why there is none), and every text that names the helper is filled from there (`helper_said`): where none is laid, the place says so
plainly, and why.

Not settled here: how this plugin's `build` folder comes to be inside the VM, for the commands that run there. That
belongs with how a builder is launched, and is decided with it. The start does not need it.

Each limit the stack gives is proven at step 0 as the check is, by running it (`DECISIONS.md`, 110 and 111): no script can tell from a row's words
that its rule counts what the row says. For each limit of a picked row that a file can be written to break (`PROVABLE`: the six size limits, a
function's counted in lines unless the row says statements; cognitive complexity; duplication; an unused import; a to-do; a file the formatter would
change), a small file in the stack's language is written within the limit and the row's own command must pass it, then one past it by a clear margin
(`over`) and the command must refuse it, naming the rule the row's brackets give it where they give one. Both go where the project's code of that
language most is, are named `kd_limit_...`, are in no commit, and are taken away however the run ends (a run stopped dead leaves their list in
the build's folder, and the next command of this script or the builder's takes them away). A limit nothing refused is a gap of the stack stage,
kept in the register (`limits`), and step 0 is refused: either step 0's settings of the tool are put right and step 0 proven again, or the stack
is drawn again. A command that refuses the file within the limit too proves nothing, and is said as not proved. A language is one more entry of
`BREAKING`; for one it has none, and for each kind no file can be written to break (`NOT_PROVED`), it says so, a line each. Not held: that a
tool's number is no looser than the row's (the files are written well within and well past it); that a stack drawn again after step 0 was proven
is proven again before a step is built.

What it asks of the machine goes through one class, `Machine`, which the unit tests stand in for.

No model, no cost.
"""
import base64
import contextlib
import datetime
import fnmatch
import hashlib
import html
import importlib.util
import io
import json
import os
import pathlib
import posixpath
import re
import shlex
import shutil
import signal
import subprocess
import tarfile
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


plan_ = _load("plan", _HERE.parent / "plan" / "plan.py")
register = _load("register", _HERE / "register.py")
journeys = _load("journeys", _HERE / "journeys.py")
readiness = plan_.readiness
stack, design, answers, questions, screens = readiness.stack, readiness.design, readiness.answers, readiness.questions, readiness.screens
one = design.one

STARTUP = _HERE.parent / "startup"
RULES = _HERE / "rules.md"          # the one page of rules, the same for every project: written with the builder's text, not yet
BUILDING = "building"
OWN_FOLDERS = (BUILDING + "/", ".kd/")   # the build's records and what its scripts draw into its commits (`.kd/entries.json`, `.kd/journeys.json`): its own
KEPT_TEST = "test-as-it-was"        # the trivial test as the builder wrote it, kept while it is broken for the proof
STAMP = "<!-- drawn from: %s -->"
YES, NO, LATER = "yes", "no", "later"
TOOL = "sbx"                        # the VM tool's own command (Docker Sandboxes)
OWN_MACHINE = ("127.0.0.1", "localhost", "::1")
HOST = re.compile(r"[a-z0-9]([a-z0-9-]*[a-z0-9])?(\.[a-z0-9]([a-z0-9-]*[a-z0-9])?)+$", re.I)
TESTS = re.compile(r"(^|[/_.-])(tests?|specs?|helpers?|fixtures?|conftest|testing)([/_.-]|$)", re.I)
WORKFLOWS = (".github/workflows/*.yml", ".github/workflows/*.yaml", ".gitlab-ci.yml", ".circleci/config.yml")
BROWSERS = "chromium chromium-browser google-chrome google-chrome-stable chrome msedge microsoft-edge brave-browser"
# The VM's own system packages, where the browser the screens are checked in is installed from (`screens.INSTALL`) when a slice has screens and
# the VM has none: the sites of the apt sources of the VM tool's image, Debian 13 (`http://deb.debian.org/debian`, `http://deb.debian.org/debian-security`,
# `http://dhi.io/deb/debian/main`, as a VM made by `sbx` had them on 2026-12-15). Named here, never read from the VM: a list the VM gave would be
# the VM naming what it may reach, which is what the VM's check holds it against.
PACKAGE_SITES = ("deb.debian.org", "dhi.io")
# What the VM tool adds to an answer and is no answer: a notice it boxes into anything, and the line it prints when it
# had to start a stopped VM. No answer of its own starts a line with a box's edge.
EDGES = "╭│├╰"
WOKEN = re.compile(r"\s*✓ sandbox \S+ — started\s*")
NO_REGISTER = "KD-NO-REGISTER"
ANSWER_ONLY = "an answer with no criterion of its own: the screens stage was not asked which state shows it"
# Run in the VM by `sh -c`, with the file's path as its one argument and the file's text on its standard input.
PUT = 'mkdir -p "$(dirname "$1")" && cat > "$1"'
# The build's own folder kept out of every commit of the VM's copy, by that copy's own list and never the project's.
EXCLUDE = ('f=$(git rev-parse --git-path info/exclude) && mkdir -p "$(dirname "$f")" && if ! grep -qxF /%s/ "$f" 2>/dev/null; then '
           '[ -z "$(tail -c 1 "$f" 2>/dev/null)" ] || echo >> "$f"; echo /%s/ >> "$f"; fi') % (BUILDING, BUILDING)
OUTSIDE_ONLY = ("this session is inside a VM, and the VM's locks and the hosts it may reach are set and read outside it: "
                "the start is run on the user's own machine, in the project's folder")
INSIDE_ONLY = ("this command reads and writes the build's own records and runs what a builder wrote, and that is done inside the project's VM and nowhere else: "
               "run it inside the VM, in its copy of the project")
OUTSIDE, INSIDE = ("start",), ("set", "unset", "step0", "load", "register", "onto")
GITIGNORE = ".gitignore"
DRAWN = ".kd/"                      # what the scripts draw into the commits, and nothing else: no one's work, and never written by hand
ENTRIES = DRAWN + "entries.json"     # the register's entries as the commits hold them
SHOWN_WORDS = DRAWN + "shown-words.json"     # each state's sentences with a place for each example, for a test in any language
JOURNEYS = DRAWN + "journeys.json"           # the journeys drawn from the screens' states, where the stack picks the journeys (`journeys.py`)
JOURNEY_ONE, JOURNEYS_AT = "journey-one", "journeys-at"     # how one journey file is run with its video and trace in {out}; the folder journeys live in
TEST_ONE = "test-one"
COMMANDS_OF = ("start", "load", "test-one", "test-one-covered", "journey-one")     # the entries that hold a command, each run without a shell where it can be               # how one test file is run alone: the builder's `prove` proves it, and step 0 runs the trivial integration test by it
PLACES = ("{file}", "{folder}", "{name}", "{stem}")
TRIVIAL_STEP = "step 0"             # the trivial journey's one step mark opens with these words: `test.step('step 0: it answers', ...)`
NO_HELPER_LAID = ("the build's tests speak to the product with the stack's client and read its pages with the stack's parser, and a browser is driven "
                  "by the journey tool alone")
REGISTER_AT = "KD_REGISTER"         # handed to every run this script and the builder's make: where the register is
ZERO_COMMIT = register.ZERO_COMMIT  # where step 0's commit is kept while step 0 waits to be proven again
MADE_UP = "made-up-settings"        # an entry of the builder's: NAME=VALUE for each setting the product needs to start, every value made up
PROVEN_BY = {"start": "the `step0` command proves it", "address": "the `step0` command proves it", "load": "the `load` command proves it",
             "test-one": "the builder's `prove` command proves it", "asserted": "the builder's `prove` command proves it",
             "errored": "the builder's `prove` command proves it", "test-one-covered": "the `step0` command proves it on the trivial test",
             JOURNEY_ONE: "the `step0` command proves it on the trivial journey", JOURNEYS_AT: "the `step0` command proves it with the trivial journey in it"}
COVERED, NO_COVERAGE = "test-one-covered", re.compile(r"none:\s*(.*)\Z", re.S)     # how one test file is run with line coverage; or the stack has no coverage tool, and why
COVERED_HOW = ("the stack's own command for one test file with line coverage written as an lcov file, with {file} where the test file goes and {out} where "
               "the folder for its lcov goes, written with `start.py set SLICE test-one-covered \"...\"` (for vitest: `pnpm exec vitest run {file} --coverage "
               "--coverage.reporter=lcov --coverage.reportsDirectory={out} --coverage.thresholds.lines=0 --coverage.thresholds.perFile=false`). The stack's own "
               "coverage settings must not fail the run: a threshold is turned off in this command, as `--coverage.thresholds.lines=0` does for vitest. Where "
               "the stack has no coverage tool, it is written `none: WHY`, why in words. The audit reads it, for its map of which test runs which line")
SECRET_NAME = re.compile(r"(SECRET|TOKEN|PASSWORD|PASSWD|API_?KEY|PRIVATE_?KEY)", re.I)     # a variable of this machine whose value is never written in a file
SECRET_FILE = re.compile(r"^\.env(\.(?!example$|sample$|template$)[\w.-]+)?$|\.pem$|\.key$", re.I)
SECRETS = (("a private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
           ("a cloud access key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
           ("a code host's token", re.compile(r"\b(gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})")),
           ("a live payment key", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{16,}")),
           ("a chat service's token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
           ("a model service's key", re.compile(r"\bsk-(ant-)?[A-Za-z0-9_-]{32,}")),
           ("a signed token", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
           ("a value written beside a secret's name", re.compile(r"(?i)\b\w*(passwd|password|secret|token|api[_-]?key|private[_-]?key)\w*[\"']?\s*[:=]\s*[\"'](?![sr]k_test_)"
                                                                 r"(?=[^\"'\s]*[0-9])(?=[^\"'\s]*[A-Za-z])[^\"'\s]{12,}[\"']")))
# A payment provider's key for its test mode, where no money moves (the playhouse's provider's page: "A secret key that begins sk_test_ works in test
# mode"). Read by its form and never by the name beside it: met in the builder's paid runs, `SECRET_KEY = "sk_test_..."` in a test's fake was refused and
# `KEY = "sk_test_..."` in another passed. Among the tests and in the entries' file it is made up, a fake's own; anywhere else it is refused, since the
# product reads its key from its settings.
TEST_KEY = re.compile(r"\b[sr]k_test_[A-Za-z0-9]{8,}")
# The helper that drives pages: a person at a browser that runs no script, Python's standard library alone. The build's own copy, the one there is;
# the start lays it into the project's tests (`HELPER_AT`) where the plan's stack serves pages such a browser can read, and the register says so.
HELPER_FROM = _HERE / "helper"
HELPER = ("drive.py", "drive_page.py", "drive_wire.py")
HELPER_AT = "tests"
HELPER_LANGUAGE = "python"
SCRIPT = re.compile(r"<script\b", re.I)
NO_HELPER = "(none: {why}; what helpers it has are among its tests)"
# The folders an install makes, by their usual names: copied out of a copy of the project, a stack's install makes them again there.
INSTALLED = (".venv", "venv", "node_modules", "vendor", ".bundle")


class Refused(Exception):
    """A command refuses: the words say what is wrong and what to do next."""


def quiet(said):
    """What a command said, without the lines the VM tool adds to any answer, and without empty lines."""
    lines = said.replace("\r\n", "\n").split("\n")
    return "\n".join(line for line in lines if line.strip() and line.lstrip()[:1] not in EDGES and not WOKEN.fullmatch(line)).rstrip()


def ended(process):
    """A command and everything it started ended, and its pipes closed. On POSIX its session's process group is killed: what it started is ended
    unless that made a session of its own. On Windows `taskkill /T` ends it and the processes it started, as long as their parent is still
    there to find them by; one whose parent has already ended is out of reach there."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)], stdin=subprocess.DEVNULL, capture_output=True, timeout=30)
        else:
            os.killpg(process.pid, signal.SIGKILL)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        process.kill()
    except OSError:
        pass
    try:
        process.communicate(timeout=5)
    except subprocess.TimeoutExpired:      # a pipe still held by something out of reach: not waited on for ever
        for pipe in (process.stdin, process.stdout, process.stderr):
            if pipe:
                pipe.close()
        process.wait()


def left_behind(group):
    """How many processes a command left running in its own process group once it ended, each ended now; 0 where none. Met in the trial's second
    round (2026-12-19): a test's helper started the product through a shell and stopped only the shell, and 895 servers left behind filled the VM's
    memory until the session was killed. On POSIX (Linux, macOS) the group is asked by `ps` and ended by a signal to it; on Windows none is looked
    for, as a process whose parent has ended cannot be found there by its tree."""
    if os.name == "nt":
        return 0
    try:
        os.killpg(group, 0)
    except OSError:
        return 0
    try:
        listed = subprocess.run(["ps", "-A", "-o", "pgid="], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=30).stdout.split()
        count = sum(1 for each in listed if each == str(group))
    except (OSError, subprocess.SubprocessError):
        count = 0
    for sign in (signal.SIGTERM, signal.SIGKILL):
        try:
            os.killpg(group, sign)
        except OSError:
            break
        time.sleep(0.3)
    return max(count, 1)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


class Machine:
    """Everything the start asks of the machine it is on, of the VM tool and of the project's VM: a command run, and what it said.

    The one seam of this script. The tests put a machine of their own in its place; nothing else is stood in for."""
    wait = 30          # seconds a product is given to answer at its address

    def __init__(self, project, environ=None):
        self.project = pathlib.Path(project)
        self.environ = {**(os.environ if environ is None else environ), "GIT_TERMINAL_PROMPT": "0"}

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        """A command run on this machine, in the project's folder: (how it ended, what it said). `given` is bytes for its standard input.
        `at` is another folder to run it in: the clean copy the gate at a step's commit makes (`builder.py`).

        A list of arguments, and no shell, for anything run on the user's own machine; a shell's line only inside the VM, which is Linux."""
        # Started in a session of its own, so that a time run out ends all it started, not only its shell: a shell's line that ran the tests, killed
        # alone, left a test looping for ever at a full processor for up to an hour (a real build, 2026-12-15). As `apart.py` does.
        try:
            process = subprocess.Popen(command, cwd=self.project if at is None else at, env=self.environ, stdin=subprocess.DEVNULL if given is None else subprocess.PIPE,
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=shell, **({} if os.name == "nt" else {"start_new_session": True}))
        except OSError:
            return 127, f"`{command if shell else command[0]}` is not on this machine"
        try:
            out, err = process.communicate(given, timeout=timeout)
        except subprocess.TimeoutExpired:
            ended(process)
            return 124, f"no answer after {timeout} seconds"
        except BaseException:          # interrupted here: in a session of its own, the command never had the interrupt from the terminal
            ended(process)
            raise
        left = left_behind(process.pid)
        if left:
            self.left = [*getattr(self, "left", []), {"command": command if shell else " ".join(command), "processes": left}]
        return process.returncode, quiet((out + err).decode("utf-8", "replace"))

    def git(self, *arguments):
        return self.here(["git", *arguments])

    def where(self):
        """inside | outside: whether this session is inside a VM the tool made, as the startup scripts tell it."""
        code, said = self.here(["sh", str(STARTUP / "machine.sh"), "where"])
        return "inside" if code == 0 and said == "inside" else "outside"

    def inspect(self):
        """What the startup's own script says of this machine: the VM tool, its locks, the project's VM."""
        return self.here(["sh", str(STARTUP / "machine.sh"), "inspect"])

    def tracker(self):
        """What the startup's own script says is open on the project's tracker."""
        return self.here(["sh", str(STARTUP / "tracker.sh")])

    def tool(self, *arguments, timeout=120, given=None):
        """The VM tool, asked on this machine."""
        return self.here([TOOL, *arguments], timeout, given=given)

    def named(self):
        """(0, the name of the project's VM, as the startup's own script gives it), or (how the script ended, what it said)."""
        code, name = self.here(["sh", str(STARTUP / "machine.sh"), "name"])
        return code, name.strip()

    def vm(self, command, timeout=1800, at=None):
        """A shell command run in the project's VM, in its copy of the project (or in the folder `at`). Inside the VM that is here; outside it, through the VM tool."""
        if self.where() == "inside":
            return self.here(command, timeout, shell=True) if at is None else self.here(command, timeout, shell=True, at=at)
        code, name = self.named()
        if code != 0:
            return code, name
        # The copy sits in the VM at the path the project has on this machine; a login shell, so that what the VM installed is found.
        return self.tool("exec", "-w", pathlib.Path(at or self.project).as_posix(), name, "bash", "-lc", command, timeout=timeout)

    def put(self, path, text):
        """A file written into the VM's copy of the project, at a path taken from the project's folder, its folder made where it is not there.

        Written through the VM tool's `exec` with the text on its standard input, as UTF-8, so that the file is the VM user's own:
        a file copied in with the tool's `cp` belongs to another user there, and a builder could not write it. Inside the VM it is written here."""
        data = text.encode("utf-8")
        if self.where() == "inside":
            target = self.project / path
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
            except OSError as error:
                return 1, f"{path} could not be written ({error.strerror or error})"
            return 0, ""
        code, name = self.named()
        if code != 0:
            return code, name
        return self.tool("exec", "-i", "-w", self.project.as_posix(), name, "sh", "-c", PUT, "sh", path, given=data)

    def begin(self, command):
        """The product started by its command, in the project's folder; what it prints is kept, to be said if it does not answer."""
        kept = tempfile.TemporaryFile()
        group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
        process = subprocess.Popen(command, cwd=self.project, env=self.environ, shell=True, stdin=subprocess.DEVNULL, stdout=kept, stderr=subprocess.STDOUT, **group)
        process.kept = kept
        return process

    def end(self, process):
        """The product stopped, with everything it started, even where the command that started it has ended already (a shell or a package runner
        that left the product running in its group); its last words."""
        if process.poll() is None:
            if os.name == "nt":
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
            else:
                try:
                    os.killpg(process.pid, 15)
                except OSError:
                    pass
            try:
                process.wait(10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(10)
        if os.name != "nt":
            left_behind(process.pid)        # what it left in its group, the command itself ended (met in the four arms' pass 4)
        process.kept.seek(0)
        said = process.kept.read().decode("utf-8", "replace").strip().splitlines()
        process.kept.close()
        return said[-1].strip() if said else "it printed nothing"

    def ask(self, address):
        """What answers at an address: (the status, the page), or None where nothing does."""
        try:
            with urllib.request.urlopen(address, timeout=5) as reply:
                return reply.status, reply.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as error:      # an answer all the same: the product is there
            with error:
                return error.code, error.read().decode("utf-8", "replace")
        except (OSError, ValueError):
            return None

    def answers(self, process, address):
        """Whether the product answers at its address before the wait is over; given up at once where it has stopped."""
        until = time.monotonic() + self.wait
        while time.monotonic() < until:
            if self.ask(address) is not None:
                return True
            if process.poll() is not None:
                return False
            time.sleep(0.2)
        return False


# --- the plan, as its own scripts read it -------------------------------------------------------------------

def plan_mark(planning, name):
    """A number for the plan as it stands in this copy: every file of the planning folder but another slice's, by path and by what it holds.
    An end of line is counted the same however a system writes it, so that the user's machine and the VM agree."""
    held = []
    for path in sorted(planning.rglob("*")):
        inside = path.relative_to(planning).as_posix()
        if path.is_file() and (path.parent == planning or inside.startswith(name + "/")):
            held.append(inside.encode("utf-8") + b"\0" + path.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return str(zlib.crc32(b"".join(held)))


def load(folder):
    """The plan of the slice, read by planning's own readers, and where the build's own files go."""
    read = plan_.load(folder)
    folder = read["folder"]
    project = design.project_of(folder.parent)
    made = project / BUILDING / folder.name
    return {**read, "project": project, "planning": folder.parent, "made": made, "register": made / register.NAME, "branch": f"build/{folder.name}",
            "stacked_": read["readiness"]["stacked"], "plan mark": plan_mark(folder.parent, folder.name)}


def relative(read, path):
    return pathlib.Path(path).resolve().relative_to(read["project"].resolve()).as_posix()


def made_in(read):
    """The build's own folder, as a path taken from the project's folder: the same in the user's folder and in the VM's copy."""
    return f"{BUILDING}/{read['folder'].name}"


def command_of(read, name):
    """A command of the stack, as written under `## Commands`, without the words the stack adds after it."""
    line = stack.lines_of(read["stacked_"]["sections"].get("commands", []), name)
    ticked = re.match(r"`([^`]+)`", line)
    return ticked.group(1).strip() if ticked else re.split(r",\s|;\s|\s\(|:\s", line, maxsplit=1)[0].strip()


def repository(read, name):
    return stack.lines_of(read["stacked_"]["sections"].get("repository", []), name)


def hosts(read):
    """The hosts the stack lists for an install to fetch from, read as its own script reads them (`stack.hosts_of`): each host its `Hosts:` line
    names, whatever words stand between them (met on the owner's build: a line in prose, `nodejs.org (the runtime); registry.npmjs.org (...)`,
    was read as no site at all, and preflight said the stack listed none)."""
    return [each for each in stack.hosts_of(read["stacked_"]["sections"].get("the vm", [])) if HOST.match(each)]


def pick_of(read, name):
    """The stack's pick for one of the running product's names (`stack.RUNNING`: integration, parser, journeys): {"block": P7, "pick": its
    `Pick:`, "names": the words a test file uses for it}, or None where nothing is picked for it (a stack drawn before they were asked, or one
    that says under `## Not picked` why not)."""
    stacked = read["stacked_"]
    given, _none = stack.picked(stacked) if stacked.get("document") else ({}, {})
    block = next((each for each in stacked.get("blocks", []) if each["name"] in given.get(name, [])), None)
    if block is None:
        return None
    pick = one(block, "Pick")
    return {"block": block["name"], "pick": pick, "names": pick_names(pick)}


def pick_names(pick):
    """The words of a pick a test file names it by: each word of its `Pick:` in backticks or with a dot, a stroke or an at (`urllib.request`,
    `@playwright/test`, `html.parser`), else its first word that is no prose (`supertest over the app object`: supertest)."""
    ticked = re.findall(r"`([^`\s]+)`", pick)
    words = [word.strip("`'\".,;()") for word in re.split(r"\s+|,", pick)]
    modules = [word for word in words if re.fullmatch(r"@?[A-Za-z][\w@-]*(?:[./][\w@-]+)+", word)]
    bare = [word for word in words if re.fullmatch(r"[A-Za-z][\w-]*", word) and word.lower() not in stack.PROSE]
    return list(dict.fromkeys(ticked + modules)) or bare[:1]


def not_picked_why(read, name):
    """Why the stack picks nothing for one of the running product's names, as `## Not picked` says, or ''."""
    stacked = read["stacked_"]
    return (stack.picked(stacked)[1].get(name, "") if stacked.get("document") else "")


def client_of(read):
    """The stack's integration client (`For: integration`), or None: a build planned before it was asked is built as before."""
    return pick_of(read, "integration")


def parser_of(read):
    return pick_of(read, "parser")


def journeys_of(read):
    """The stack's journey tool (`For: journeys`), or None where it picks none."""
    return pick_of(read, "journeys") if has_screens(read) else None


def picks_said(read):
    """The running product's picks as a text names them (`[[client]]`, `[[parser]]`, `[[journey tool]]`, `[[journeys]]`, `[[browser]]`): the pick
    or the command, or `(none: WHY)`."""
    tool = journeys_of(read)

    def why(name):
        return (not_picked_why(read, name) or ("the slice has no screen" if name != "integration" and not has_screens(read) else
                                               "the stack was drawn before the running product's picks were asked"))
    said = {place: (held["pick"] if held else f"(none: {why(name)})")
            for place, name, held in (("client", "integration", client_of(read)), ("parser", "parser", parser_of(read)), ("journey tool", "journeys", tool))}
    for name in ("journeys", "browser"):
        command = command_of(read, name)
        said[name] = command if tool and command else f"(none: {why('journeys') if not tool else 'the stack names no `' + name + '` command'})"
    return said


def same_runner(read, value, whole):
    """Whether a command of the register (`test-one`, `test-one-covered`) runs the stack's own test runner, as the stack's `test` command does: its
    first word is that command's first word, or, where that command runs a script of the project (`./test.sh`, `sh scripts/test.sh`, `npm test`
    reading `package.json`'s `test`), a word that script runs. Read as text; nothing is run."""
    first, words = (value.split() or [""])[0], (whole or "").split()
    if not words or first == words[0]:
        return True
    texts = [text_of(read, word.lstrip("./")) or "" for word in words[:2] if (read["project"] / word.lstrip("./")).is_file()]
    if words[0] in ("npm", "pnpm", "yarn", "bun") and (read["project"] / "package.json").is_file():
        try:
            texts.append(" ".join((json.loads((read["project"] / "package.json").read_text(encoding="utf-8")).get("scripts") or {}).values()))
        except ValueError:
            pass
    return any(re.search(r"(?<![\w./-])" + re.escape(first) + r"(?![\w-])", text) for text in texts)


def has_screens(read):
    screened = read["readiness"]["screened"]
    return bool(screened["document"] and not screens.NO_SCREEN.search(screened["document"].read_text(encoding="utf-8"))
                and any(block["letter"] == "S" for block in screened["blocks"]))


def blob_of(data):
    """git's name for a file's bytes, as `git hash-object` gives it."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def helper_of(read, machine, branch):
    """What the register says of the helper that drives pages, from the plan and from what `branch` holds: {"laid": [its files, as paths from the
    project's folder], "uses": the one a test loads, "how": where it came from}, or {"laid": [], "why": why there is none, in a plain sentence}.

    It is laid where the slice has a screen, the stack's language is the helper's own (Python: a test of another language cannot load it) and no page
    of the plan loads a script (the helper runs none, so a page drawn by script would show it nothing a person sees). A file of that name the branch
    holds already is left as it is, and the helper is laid only where each is absent or is the build's copy byte for byte."""
    if not has_screens(read):
        return {"laid": [], "why": "the slice has no screen, so there is no page to drive"}
    if client_of(read):
        return {"laid": [], "why": NO_HELPER_LAID}
    language = language_of(read)
    if not language.strip().lower().startswith(HELPER_LANGUAGE):
        return {"laid": [], "why": f"the build's helper is written in Python, and the stack's language is {language.strip() or 'not named'}: a test of this stack cannot load it"}
    scripted = sorted(name for name, path in (read["readiness"]["screened"].get("files") or {}).items()
                      if SCRIPT.search(pathlib.Path(path).read_text(encoding="utf-8", errors="replace")))
    if scripted:
        return {"laid": [], "why": f"the plan's pages load a script ({', '.join(scripted[:3])}), and the build's helper runs none: it would not see what a person sees"}
    held = {}
    for name in HELPER:
        code, said = machine.git("rev-parse", "-q", "--verify", f"{branch}:{HELPER_AT}/{name}")
        held[name] = said.strip() if code == 0 and said.strip() else None
    other = [name for name, blob in held.items() if blob and blob != blob_of((HELPER_FROM / name).read_bytes())]
    if other:
        return {"laid": [], "why": f"{HELPER_AT}/{other[0]} is there already and is not the build's helper, and what the project holds is left as it is"}
    paths = [f"{HELPER_AT}/{name}" for name in HELPER]
    return {"laid": paths, "uses": paths[0], "how": "there already, the build's copy byte for byte" if all(held.values())
            else "laid by the start in the VM's copy, in no commit: step 0's commit holds it"}


def helper_said(kept):
    """The register's helper, as a text names it (`[[helper]]`): the file a test loads, or a plain sentence that there is none, and why."""
    held = (kept or {}).get("helper") or {}
    if held.get("uses"):
        return held["uses"]
    return NO_HELPER.format(why=held.get("why") or "the register says nothing of a helper, as it was made before the start laid one")


def installed_folder(read):
    """The folder the stack's install makes, as its `Ignored:` line names it (a folder an install makes by its usual name, else the first folder named),
    or '' where it names none."""
    named = [each.strip().strip("`").strip() for each in repository(read, "Ignored").split(",")]
    folders = [each.rstrip("/") for each in named if each.endswith("/") and each.rstrip("/")]
    return next((each for each in folders if each in INSTALLED), folders[0] if folders else "")


def stack_values(read):
    """The stack's install as the hand-over holds it (`[[install]]`), and the folder it makes, which a copy of the project is made without
    (`[[installed]]`), for a text that copies the project and installs it again: no text names one stack's words."""
    return {"install": command_of(read, "install") or "(none: the stack names no `install` command)",
            "installed": installed_folder(read) or "(none: the stack's `Ignored:` line names no folder an install makes)"}


def default_branch(read, machine):
    """The project's default branch: what the remote says, else what the stack wrote, else the usual names; None where none is known here."""
    code, said = machine.git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD")
    named = re.match(r"[A-Za-z0-9._/-]+", repository(read, "Branch").strip("` "))
    for each in (said[len("origin/"):] if code == 0 and said.startswith("origin/") else "", named.group(0) if named else "", "main", "master"):
        if each and machine.git("rev-parse", "-q", "--verify", f"refs/heads/{each}^{{commit}}")[0] == 0:
            return each
    return None


def built(read, machine, branch):
    """The files the branch holds that are neither the plan's nor the scripts': what earlier slices built."""
    code, said = machine.git("ls-tree", "-r", "--name-only", branch)
    apart = (relative(read, read["planning"]) + "/", BUILDING + "/", DRAWN)
    return [name for name in said.splitlines() if not name.startswith(apart) and name != ".gitignore"] if code == 0 else []


COLOURS = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")       # a terminal's colours and moves, which a runner prints even into a file


def last(said, most=200):
    """The last words of what a command said, for a refusal: its colours taken out, and lines with no letter or figure in them (a runner's
    rule of dashes or box lines) passed over, so the words are the error and not the frame around it. Met on a real build, 2026-12-17: an
    audit's reason for running one change at a time read only `(⎯⎯⎯⎯⎯⎯)`. Where the command's last lines say what failed, the last of those
    with the word error or fail in it is given before the last line."""
    lines = [COLOURS.sub("", line).strip() for line in said.splitlines()]
    lines = [line for line in lines if any(char.isalnum() for char in line)]
    if not lines:
        return "it said nothing"
    failed = [line for line in lines if re.search(r"error|fail", line, re.I)]
    told = lines[-1] if not failed or failed[-1] == lines[-1] else f"{failed[-1]} ... {lines[-1]}"
    return told[:most]


# --- what the project holds, a commit checked alone, a secret looked for: step 0's commit and every step's -------

def text_of(read, path):
    """A file's words, or None where it is not there or is no text."""
    try:
        held = (read["project"] / path).read_bytes()
        return None if b"\0" in held else held.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def lines_in(text):
    """A file's lines with their ends, cut where git cuts them: at a line feed and nowhere else."""
    return re.findall(r"[^\n]*\n|[^\n]+", text)


def tree(read, machine):
    """The project as it stands, as a tree of git's: every file that is not ignored, with no index and no commit touched."""
    index, environ = read["made"] / "index.kept", machine.environ
    machine.environ = {**environ, "GIT_INDEX_FILE": str(index)}
    try:
        index.unlink(missing_ok=True)
        for arguments in (("read-tree", "HEAD"), ("add", "-A", "--", "."), ("write-tree",)):
            code, said = machine.git(*arguments)
            if code != 0:
                raise Refused(f"git could not say what the project holds (`git {' '.join(arguments)}`: {last(said)}): it is put right in the VM's copy, and the command run again")
        return said.split()[-1]
    finally:
        machine.environ = environ
        index.unlink(missing_ok=True)


def changed(machine, old, new):
    """{a file: A, M or D} between two trees or commits."""
    code, said = machine.git("diff", "--name-status", "--no-renames", "-z", old, new)
    if code != 0:
        raise Refused(f"git could not say what changed ({last(said)}): it is put right in the VM's copy, and the command run again")
    parts = said.split("\0")
    return {parts[at + 1]: parts[at].strip()[:1] for at in range(0, len(parts) - 1, 2)}


def added(machine, old, new, path):
    """The numbers of the lines a file gained between two trees, from 1."""
    code, said = machine.git("diff", "-U0", "--no-color", "--no-renames", "--no-ext-diff", old, new, "--", path)
    if code != 0:
        raise Refused(f"git could not say which lines of {path} were added ({last(said)}): it is put right in the VM's copy, and the command run again")
    found = []
    for first, count in re.findall(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@", said, re.M):
        found += range(int(first), int(first) + (1 if count == "" else int(count)))
    return found


def never_committed(path, pattern):
    """Whether a path is one the stack's `Ignored:` line names: a folder (`.venv/`), a path, or a name with a star, at any depth."""
    parts = path.split("/")
    if pattern.endswith("/"):
        return pattern.strip("/") in parts[:-1]
    return fnmatch.fnmatch(path, pattern.lstrip("/")) if "/" in pattern else any(fnmatch.fnmatch(part, pattern) for part in parts)


def secrets(read, machine, kept, base, now, moved):
    """(what would be committed that never is, a line each; what was looked at) for the tree `now`, and the lines it gained since `base`."""
    wrong = []
    patterns = [each.strip().strip("`") for each in re.split(r"[,;]", repository(read, "Ignored")) if each.strip().strip("`")]
    code, listed = machine.git("ls-tree", "-r", "--name-only", "-z", now)
    if code != 0 or not patterns:
        return [("git could not list what the commit would hold" if code != 0 else "the stack's `Ignored:` line names nothing, so what is never committed cannot be told")
                + ": cannot be answered, and a gate does not pass on a guess. " + ("It is put right in the VM's copy" if code != 0 else "That goes back to the stack stage")], ""
    ignored = {line.strip() for line in (text_of(read, ".gitignore") or "").splitlines()}
    for each in patterns:
        if not {each, each.rstrip("/"), "/" + each} & ignored:
            wrong.append(f"`.gitignore` no longer holds `{each}`, which the stack says is never committed: the line is put back as the stack wrote it")
    data = kept["entries"].get("data", {}).get("value", "").strip().strip("/")
    for path in filter(None, listed.split("\0")):
        hit = next((each for each in patterns if never_committed(path, each)), None)
        if hit:
            wrong.append(f"{path} would be committed, and the stack says `{hit}` is never committed: it is taken out of the tree, and the line is put back in .gitignore")
        elif data and (path == data or path.startswith(data + "/")):
            wrong.append(f"{path} would be committed, and `{data}/` is where the product keeps what it is given (the register's `data`): what a product stored is never committed. "
                         "It is taken out of the tree; a made-up file for the tests is kept with the tests")
        elif SECRET_FILE.search(path.rsplit("/", 1)[-1]):
            wrong.append(f"{path} would be committed, and a file of that name holds settings or a key: it is taken out of the tree; whether its name goes in .gitignore is the stack stage's to say")
    named = {each.strip(" `") for each in kept["entries"].get("settings", {}).get("value", "").split(",")}
    values = {name: value for name, value in machine.environ.items() if len(value) >= 8 and (name in named or SECRET_NAME.search(name))}
    for path, how in moved.items():
        text = text_of(read, path) if how in ("A", "M") and path != SHOWN_WORDS else None       # each state's sentences hold the plan's examples, by design
        lines = lines_in(text or "")
        made_up = bool(TESTS.search(path)) or path == ENTRIES        # where a provider's test key is a fake's, or a made-up setting's
        for at in (added(machine, base, now, path) if text else []):
            line = lines[at - 1] if at <= len(lines) else ""
            kind = next((name for name, shape in SECRETS if shape.search(line)), None)
            if kind:
                wrong.append(f"{path}:{at} holds what reads as {kind}: no secret is in the tree. A real one is taken out and made new by its owner; a made-up one is made at run time or read from the environment, "
                             "since no script can tell it from a real one")
            elif TEST_KEY.search(line) and not made_up:
                wrong.append(f"{path}:{at} holds a provider's test key ({TEST_KEY.search(line).group(0)[:8]}...) outside the tests: the product reads its key from its settings, "
                             f"and a made-up one is written once in the register's `{MADE_UP}` (`start.py set SLICE {MADE_UP} \"NAME=VALUE ...\"`); a fake among the tests keeps its own")
            for name in (name for name, value in values.items() if value in line):
                wrong.append(f"{path}:{at} holds the value this machine has for {name}: a secret is read from the settings where it is used and written in no file. It is taken out")
    return wrong, ("no file the stack says is never committed is in the tree (" + ", ".join(patterns) + "), and each of those lines is still in .gitignore; nothing under the register's `data`, "
                   "and no file named as settings or a key; no added line reads as a secret or holds the value this machine has for a setting, and none outside the tests "
                   "holds a provider's test key. "
                   "Not looked at, since no script can: whether a made-up file is made up")


RAISED = re.compile(r"^(?:E\s+)?\s*([A-Za-z_][\w.]*(?:Error|Exception|Exit|Interrupt|Iteration)\b.*)$", re.M)
# The heading a runner gives a test that failed or erred: unittest's `FAIL: NAME (WHERE)` and `ERROR: NAME (WHERE)`, pytest's `___ NAME ___`; and the
# line of pytest's short summary, `FAILED FILE::NAME - WHY`. Where the next heading begins.
FAILED = re.compile(r"^(?:(?:FAIL|ERROR): \w+ \([\w.]+\)|_{3,} (?:ERROR at (?:setup|teardown) of )?\S+ _{3,})\s*$", re.M)
SUMMED = re.compile(r"^(?:FAILED|ERROR) (\S+::\S+)(?: - (.+))?$", re.M)
NEXT_HEADING = re.compile(r"^(?:={20,}|_{3,} \S.* _{3,})\s*$", re.M)


def first_failure(said):
    """The first test a run says failed or erred, with the line that names why (`ERROR: test_x (tests.test_y.T.test_x): FileNotFoundError: ...`), or ''
    where the runner names none. Met in the builder's paid runs: the gate's refusal of the clean copy said only `FAILED (errors=N)`, and sessions spent
    calls finding which file the copy lacked."""
    summed = SUMMED.search(said)
    if summed:
        return f"{summed.group(1)}" + (f": {summed.group(2).strip()}" if summed.group(2) else "")
    heading = FAILED.search(said)
    if not heading:
        return ""
    block = NEXT_HEADING.split(said[heading.end():], maxsplit=1)[0]
    raised = RAISED.findall(block)
    return f"{heading.group(0).strip().strip('_ ')}: {raised[-1].strip() if raised else last(block)}"[:300]


def clean_check(read, machine, commit, tests=False, again=None):
    """The stack's check run on the commit itself, in a new folder that holds what the commit holds and nothing else: (how it ended, what it said).
    With `tests`, the stack's test command too, after the check: every test, the integration tests among them (`request.py ready`, before a slice is
    delivered)."""
    install, check, test = command_of(read, "install"), command_of(read, "check"), command_of(read, "test")
    if not install or not check or (tests and not test):
        return 1, f"the stack names no install, no check{' or no test' if tests else ''} command under `## Commands`: that goes back to the stack stage"
    with tempfile.TemporaryDirectory(prefix="kd-clean-") as folder:
        copy = pathlib.Path(folder).resolve() / "copy"
        code, said = machine.git("worktree", "add", "--detach", str(copy), commit)
        if code != 0:
            return code, f"a clean copy of the commit could not be made ({last(said)})"
        try:
            for command in (install, check, *([test] if tests else [])):
                code, said = machine.vm(command, at=copy)
                if code != 0 and again is not None and command == test:
                    unsteady = again(copy, said)         # each test that failed run again alone, once: [] where one fails alone too, or none is named
                    if unsteady:
                        passed = f"`{check}` and `{test}` (every test, the integration tests among them) pass"
                        return 0, (f"{passed} on the commit itself, in a new folder that held what the commit holds and nothing else, after `{install}`; "
                                   f"{len(unsteady)} test{'s' if len(unsteady) > 1 else ''} failed in the whole run and passed run again alone, unsteady: "
                                   + ", ".join(unsteady))
                if code != 0:
                    first = first_failure(said)
                    return code, f"`{command}` fails there: {last(said)}" + (f"; the first: {first}" if first else "")
        finally:
            machine.git("worktree", "remove", "--force", str(copy))
            machine.git("worktree", "prune")
    passed = f"`{check}` and `{test}` (every test, the integration tests among them) pass" if tests else f"`{check}` passes"
    return 0, f"{passed} on the commit itself, in a new folder that held what the commit holds and nothing else, after `{install}`"


def named(machine):
    """Whether this copy's git is set a name and an address to commit as. One git would guess from the machine is none: a commit is made as the owner said."""
    return all(machine.git("config", name)[1].strip() for name in ("user.name", "user.email"))


NO_NAME = ("the VM's copy has no name and address to commit as: the start sets them from the user's own folder; in a copy started before it did, they are set there with: "
           "git config user.name \"...\" && git config user.email \"...\", as the stack's `Commits as:` says")


def entries_text(kept):
    """The register's entries as the commits hold them: each one's value, and nothing else of the register."""
    held = {name: {"value": entry["value"]} for name, entry in kept["entries"].items() if entry.get("value")}
    return json.dumps({"drawn": "from the build's register, by its script, at every `set` and before every commit: never written by hand",
                       "entries": held}, indent=2, ensure_ascii=False) + "\n"


def keep_entries(read, kept):
    """`.kd/entries.json` drawn again in the project, where the register has an entry written; whether the file changed."""
    path, text = read["project"] / ENTRIES, entries_text(kept)
    if not any(entry.get("value") for entry in kept["entries"].values()) and not path.is_file():
        return False
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    write(path, text)
    return True


# --- the checks before a start: each (yes | no | later, the sentence) ------------------------------------------

def check_ready(read, machine):
    folder = read["folder"]
    waits = [f"{name}: {said}" for name, said, done in readiness.stages(read["readiness"]) if not done]
    if waits:
        return NO, ("a stage of the plan is not drawn as its documents stand (" + "; ".join(waits) + "): it is drawn again by its own command, "
                    "then readiness and the plan after it, and the plan is merged again")
    if read.get("proof"):
        # The stack's proof comes after readiness and before the plan is drawn (0.1.34): readiness is asked, and the plan's own drawing is not yet.
        first = readiness.state(folder)
        if first != "drawn, 0 back":
            return NO, f"readiness is not drawn with nothing going back ({first}): it is drawn at its own stage, before the stack is proven"
        return YES, "readiness is drawn Ready and no drawing is stale; the plan itself is drawn after the proof, and need not be before it"
    said = plan_.state(folder)       # readiness first, as the plan's own command asks it
    if said.startswith("stale: readiness comes first") or said == "none" or said.startswith("written"):
        first = readiness.state(folder)
        if first != "drawn, 0 back":
            return NO, f"readiness is not drawn with nothing going back ({first}): it is drawn at its own stage, before anything is built from the plan"
    if not said.startswith("drawn"):
        return NO, f"the plan is not drawn from readiness as it stands ({said}): it is drawn again by its own command, and merged again"
    skipped = next((line.strip() for line in read["readiness"]["text"].splitlines() if answers.SKIPPED.match(line)), "")
    return YES, ((f"readiness was skipped at the user's recorded word ({skipped})" if read["ready"].startswith("# Skipped") else "readiness is drawn Ready")
                 + f", no drawing is stale, and the plan is {said}")


def check_merged(read, machine):
    name = read["folder"].name
    if plan_.NO_PULL in plan_.text_of(read["plan"]):
        return YES, "no pull request was opened for this plan, at the user's recorded word: it goes with the pull request of what is built from it"
    if machine.git("rev-parse", "--show-toplevel")[0] != 0:
        return NO, "this project has no repository, so the plan was never merged: the plan's pull request is opened by the plan's open command, and merging it is the owner's"
    default = default_branch(read, machine)
    if default is None:
        return NO, ("no default branch with a commit is known here, so the plan is not merged: the plan's pull request is opened by the plan's open command, "
                    "and merging it is the owner's")
    inside = relative(read, read["folder"])
    if read.get("proof"):
        return YES, (f"the plan of {name} is not merged, and need not be for the stack's proof: its documents as they stand here are laid on the build's "
                     f"branch in the VM as one commit of their own, which no pull request holds, and never on {default}")
    changed = machine.git("status", "--porcelain", "--", inside)[1]
    if changed:
        return NO, (f"{len(changed.splitlines())} documents of the plan were changed here after it was committed (the first: {changed.splitlines()[0][3:]}): "
                    "a change to the plan is made at the stage whose it is, drawn again and merged, never made under a build")
    if machine.git("diff", "--quiet", default, "--", inside)[0] == 0:
        return YES, f"the plan of {name} is merged: its documents are on {default} as they stand here"
    if machine.git("diff", "--quiet", f"origin/{default}", "--", inside)[0] == 0:
        return NO, f"the plan of {name} is merged at the code host and {default} here does not hold it yet: bring it here with: git checkout {default} && git pull"
    return NO, f"the plan of {name} is not merged: {default} does not hold its documents as they stand here. Merging its pull request is the owner's, and nothing is built before"


def check_folder(read, machine):
    """Before a start, and never once a build is started: the user's own folder, which the VM can read, holds nothing the repository does not.
    A file is named as git names it and never opened."""
    if machine.where() == "inside":
        return NO, "cannot be answered from here: " + OUTSIDE_ONLY
    code, said = machine.git("status", "--porcelain", "--ignored")
    if code != 0:
        return NO, f"cannot be answered: git could not say what this folder holds that the repository does not ({last(said)}). It is asked again once git answers here"
    plan = relative(read, read["planning"]) + "/"           # the plan's own documents are the checks' before this one: a change to one is never made under a build
    # The build's own folder is its scripts' (the records, `steer.py did`'s acts.md): never the owner's to be asked of, on any path to the start (met on the
    # owner's build on 0.1.32: acts.md, written before the start, stopped `next --do`, and the session ran the start by hand with `--kept building/`).
    names = [line[3:].strip() for line in said.splitlines() if len(line) > 3 and not line[3:].strip().strip('"').startswith((plan, *OWN_FOLDERS))]
    if read.get("proof"):       # the project's `.gitignore` goes with the plan's documents, as the plan's pull request carries it (`plan/open.sh`)
        names = [name for name in names if name.strip('"') != GITIGNORE]
    kept = [name for name in names if name in read.get("kept by the owner", [])]
    unknown = [name for name in read.get("kept by the owner", []) if name not in names]
    stray = [name for name in names if name not in kept]
    if unknown:
        return NO, (f"{', '.join(unknown)} is named as kept by the owner, and is no file this folder holds that the repository does not: each name after `--kept` is one this check "
                    f"named, written as it named it ({', '.join(names) or 'it names none now'})")
    if stray:
        return NO, (f"{len(stray)} things are in this folder that the repository does not hold, or holds otherwise (the first: {stray[0]}; all: {', '.join(stray)}). None was opened. "
                    "The VM can read this folder, so the owner is asked what each is before going on: it is committed, or moved out of the folder, or, where the owner says "
                    "it stays, the start is run again with each named after `--kept`")
    return YES, ("this folder holds nothing the repository does not hold" + (f", but for what the owner was asked of and said stays ({', '.join(kept)}), none of it opened" if kept else "")
                 + ". Not held by this script: that the owner was in fact asked")


def number(name):
    found = re.search(r"(\d+)\s*$", name)
    return int(found.group(1)) if found else None


def check_tracker(read, machine):
    code, said = machine.tracker()
    lines = said.splitlines()
    if code != 0 or any("REFUSED" in line for line in lines):
        return NO, f"the tracker could not be read, so what is open on it is not known ({last(said)}): it is read again once the code host's tool answers"
    if any(line.startswith(("- repository: none", "- repository: a git repository with no remote named origin")) for line in lines):
        return YES, "this project has no code host, so no pull request and no issue can be open on one"
    unread = next((line for line in lines if line.startswith("- tracker: not read")), None)
    pulls = next((line for line in lines if line.startswith("- open pull requests: ")), None)
    issues = next((line for line in lines if line.startswith("- open issues: ")), None)
    if unread or pulls is None or issues is None:
        why = unread[len("- tracker: "):] if unread else "its answer names neither the open pull requests nor the open issues"
        return NO, (f"cannot be answered: the tracker was {why}. What is open there is not known, and a build does not start on a guess: "
                    "the code host's tool is installed and signed in first (`gh auth login`, in the user's own terminal)")
    for line, what in ((pulls, "pull request"), (issues, "issue")):
        if "(the first" in line:
            return NO, f"cannot be answered: not every open {what} could be read ({line[2:]}), and one not read could be what stops this slice. The oldest are closed first"
    mine, found = number(read["folder"].name), []
    for number_, title, branch in re.findall(r'^  - #(\d+) "(.*)" \(branch (\S+)\): ', said, re.M):
        named = re.match(r"(?:plan|build)/(.+)$", branch)
        if named and number(named.group(1)) is not None and mine is not None and number(named.group(1)) < mine:
            found.append(f"the pull request #{number_} of an earlier slice (\"{title}\", branch {branch})")
    blocking = re.findall(r'^  - #(\d+) "(.*)" \[([^\]]*)\]$', said, re.M)
    found += [f"the issue #{number_} (\"{title}\", labelled {labels})" for number_, title, labels in blocking]
    if found:
        return NO, (f"{len(found)} things are open that come before this slice: " + "; ".join(found) + ". Each is finished first: a pull request merged or closed by the owner, "
                    "an issue fixed and closed, or its label taken off by the owner")
    return YES, f"no pull request of an earlier slice and no issue labelled critical, high or blocking is open ({pulls[2:]}; {issues[2:]})"


def own_rules(machine, name, listed):
    """What the VM tool lists of the rules made for this VM alone: (how many of them speak of a host, [(the host, its rule's kind, the resource as
    the rule has it)] for each host somebody added that the stack does not list), or (None, why the list cannot be read)."""
    asked = f"sbx policy ls {name} --json"
    code, said = machine.tool("policy", "ls", name, "--json")
    if code != 0:
        return None, f"`{asked}` failed ({last(said)})"
    try:
        rules = json.loads(said)["rules"]
    except (ValueError, KeyError, TypeError):
        return None, f"`{asked}` did not answer with its rules as JSON ({last(said, 80)})"
    if not isinstance(rules, list) or not all(isinstance(rule, dict) for rule in rules):
        return None, f"`{asked}` answered with rules in a form this script does not know"
    wanted, read, beyond = {host.lower() for host in listed}, 0, []
    for rule in rules:
        if rule.get("scope") != f"sandbox:{name}" or rule.get("resource_type") not in ("network", "http"):
            continue
        via = rule["provenance"].get("created_via") if isinstance(rule.get("provenance"), dict) else None
        resources = rule.get("resources")
        if not all(isinstance(each, str) for each in (rule.get("decision"), rule.get("status"), via)) \
                or not isinstance(resources, list) or not all(isinstance(each, str) for each in resources):
            return None, f"`{asked}` answered with a rule of this VM's in a form this script does not know"
        read += 1
        if rule["decision"] != "allow" or rule["status"] != "active" or via != "added":
            continue
        for resource in resources:
            host = re.sub(r":\d+$", "", resource).lower()
            if host not in wanted:
                beyond.append((host, rule["resource_type"], resource))
    return read, beyond


def check_vm(read, machine):
    if machine.where() == "inside":
        return NO, "cannot be answered from here: " + OUTSIDE_ONLY
    code, said = machine.inspect()
    lines = said.splitlines()
    if code != 0 or any("REFUSED" in line for line in lines):
        return NO, f"the machine could not be read ({last(said)}): nothing is guessed from an answer the startup's script cannot read"
    stops = {"NOT supported by the VM tool": "the VM tool does not run on this system, and a build runs nowhere but in a VM",
             "): not installed": "the VM tool is not installed: it is installed with the user's yes (the startup's machine script, `install`)",
             "signed in to the VM tool: no": "the VM tool is not signed in: `sbx login`, in the user's own terminal"}
    for words, what in stops.items():
        if any(words in line for line in lines):
            return NO, what
    locks = next((line for line in lines if line.startswith("- locks: ")), "")
    if not re.match(r"- locks: all \d+ on$", locks):
        off = "; ".join(line.strip()[len("- OFF: "):] for line in lines if line.strip().startswith("- OFF: "))
        return NO, f"a lock is off ({off or locks[2:] or 'the locks were not read'}): every lock is turned on first, by the startup's machine script, `secure`"
    name = next((line.split(": ", 1)[1].split()[0] for line in lines if line.startswith("- VM for this project: ")), "none")
    if name == "none":
        return NO, "this project has no VM: it is made with the user's yes, by the startup's machine script, `create`"
    if not any(line.startswith("- websites from this VM: only the few on its list") for line in lines):
        return NO, ("the VM can still read any website, as it could while the project was planned: it is locked to its list before anything is built, "
                    "by the startup's machine script, `web lock`")
    listed, refused = hosts(read), []
    for host in listed:
        code, said = machine.tool("policy", "check", "http", "--sandbox", name, f"https://{host}/")
        if "Allowed:" not in said:
            refused.append(host)
    if refused:
        return NO, (f"the VM is refused {', '.join(refused)}, which the stack lists for its install: allowing a host is the owner's, on their own machine: "
                    f"sbx policy allow network --sandbox {name} {','.join(refused)}")
    # Where the slice has screens, the system's package sites too: the browser the screens are checked in is installed from them (`steer.py`).
    packages = list(PACKAGE_SITES) if has_screens(read) else []
    # And the journeys' tool's own download sites, which the build allows (`steer.wanted_hosts`): met on the owner's build on 0.1.32, the build allowed
    # them and this check then refused them as no host of the stack's.
    tool = str((journeys_of(read) or {}).get("pick", "")).lower()
    packages += [host for kind, hosts in stack.JOURNEY_HOSTS.items() if kind in tool for host in hosts if host not in listed]
    rules, beyond = own_rules(machine, name, listed + packages)
    if rules is None:
        return NO, (f"cannot be answered: whether the VM {name} may reach a host beyond the stack's is not known, since {beyond}. "
                    "It is asked again once the VM tool answers with its rules; a build does not start on a guess")
    also = f" and the system's package sites the browser the screens are checked in is installed from ({', '.join(packages)})" if packages else ""
    if beyond:
        removed = "; ".join(f"sbx policy rm {kind} --sandbox {name} --resource {resource} --force" for _host, kind, resource in beyond)
        return NO, (f"the VM {name} is allowed {', '.join(host for host, _kind, _resource in beyond)} by a rule added for it alone, and the stack does not list "
                    f"{'it' if len(beyond) == 1 else 'them'}: its hosts are the stack's{also} and no more. Removing a rule is the owner's, on their own machine: {removed}")
    return YES, (f"the VM {name} is there with {locks[len('- locks: '):]}; it reaches " + (f"the stack's hosts ({', '.join(listed)})" if listed else "no host of the stack's, which lists none")
                 + f", an address on no list is refused, and no host beyond the stack's{also} was added for this VM alone ({rules} of its own rules read). "
                 "That it is up is shown by the checks that follow, which are answered from inside it")


def check_copy(read, machine):
    default = default_branch(read, machine)
    if default is None:
        return NO, "cannot be answered: no default branch is known here to hold the VM's copy against"
    here = machine.git("rev-parse", default)[1]
    code, said = machine.vm("git rev-parse --abbrev-ref HEAD && git rev-parse HEAD && git status --porcelain --ignored")
    lines = said.splitlines()
    if code != 0 or len(lines) < 2:
        return NO, f"the VM's copy of the project could not be read ({last(said)}): it is asked again once the VM answers"
    branch, commit, extra = lines[0].strip(), lines[1].strip(), [line[3:] for line in lines[2:]]
    if extra:
        return NO, (f"{len(extra)} things are in the VM's copy that the repository does not hold, or holds otherwise (the first: {extra[0]}): the product could be started on them. "
                    "They are looked at and removed inside the VM (`git status --ignored` lists them, `git clean -xfd` removes what is not committed)")
    if commit != here and branch != read["branch"]:
        return NO, (f"the VM's copy is not the project as it stands here (it is on {branch} at {commit[:7]}; {default} here is at {here[:7]}): "
                    f"brought there inside the VM with: git fetch /run/sandbox/source {default} && git checkout {default} && git merge --ff-only FETCH_HEAD "
                    "(the user's own folder is there to be read; the VM's `origin` is the code host, which it is never signed in to)")
    return YES, ("the VM's copy holds what the repository holds and nothing else: no settings file, no stored data and no log is there for the product to start on, "
                 "so whatever it is started on, the build made. Not looked at: the VM's environment, and the user's own folder, which the VM can read at /run/sandbox/source")


def check_install(read, machine):
    install, check = command_of(read, "install"), command_of(read, "check")
    if not install or not check:
        return NO, "the stack names no " + ("install" if not install else "check") + " command under `## Commands`: that goes back to the stack stage"
    default = default_branch(read, machine)
    if not (built(read, machine, default) if default else []):
        tool = shlex.split(install)[0]
        code, _said = machine.vm(f"command -v {shlex.quote(tool)}")
        if code != 0:
            runtime = stack.lines_of(read["stacked_"]["sections"].get("the vm", []), "Runtime")
            return NO, (f"`{tool}`, which the stack's install runs, does not answer in the VM: it is installed there first, as the stack says. "
                        f"The stack says of the VM: {runtime or 'nothing'}")
        return LATER, (f"nothing is built yet, so there is no lockfile to hold an install to: `{tool}` answers in the VM, and the install (`{install}`) "
                       f"and the check (`{check}`) are proven at step 0, before any step leans on them")
    code, said = machine.vm(install)
    if code != 0:
        return NO, (f"the stack's install (`{install}`) fails in the VM: {last(said)}. A host that was refused is allowed by the owner or the stack is changed at its stage: "
                    "no builder finds a way round it")
    changed = machine.vm("git status --porcelain")[1]
    if changed:
        return NO, (f"the stack's install (`{install}`) changed what the repository holds ({changed.splitlines()[0][3:]}): it is not held to the lockfile. "
                    "The lockfile is made whole and merged first")
    code, said = machine.vm(check)
    if code != 0:
        return NO, f"the stack's check (`{check}`) fails in the VM before anything is built: {last(said)}. What earlier slices left is put right first"
    return YES, f"the stack's install (`{install}`) works in the VM and changes nothing the lockfile holds, and its check (`{check}`) passes"


CAPTURE = ("b=${KD_BROWSER:-}; for each in %s; do [ -n \"$b\" ] || b=$(command -v \"$each\" 2>/dev/null); done; "
           "[ -n \"$b\" ] || { echo KD-NO-BROWSER; exit 4; }; d=$(mktemp -d) || exit 5; "
           "printf '<!doctype html><html lang=\"en\"><title>A page</title><h1>A page</h1></html>' > \"$d/page.html\"; "
           "\"$b\" --headless --disable-gpu --no-sandbox --window-size=360,800 \"--user-data-dir=$d/profile\" \"--screenshot=$d/page.png\" \"file://$d/page.html\" > \"$d/said\" 2>&1; "
           "if [ \"$(head -c 4 \"$d/page.png\" 2>/dev/null | tail -c 3)\" = PNG ]; then echo \"KD-CAPTURED $(wc -c < \"$d/page.png\" | tr -d ' ')\"; rm -rf \"$d\"; "
           "else tail -1 \"$d/said\"; rm -rf \"$d\"; exit 6; fi") % BROWSERS


def check_browser(read, machine):
    if not has_screens(read):
        return YES, "the slice has no screen, so no browser is asked for"
    code, said = machine.vm(CAPTURE, timeout=180)
    captured = re.search(r"KD-CAPTURED (\d+)", said)
    if code == 0 and captured and int(captured.group(1)) > 0:
        return YES, f"a real browser in the VM opened a page and captured it ({captured.group(1)} bytes of picture)"
    if "KD-NO-BROWSER" in said:
        return NO, f"the slice has screens and the VM has no browser: one is installed in the VM first, with: {screens.INSTALL}"
    return NO, f"the slice has screens and the browser in the VM opened no page: {last(said)}. It is put right in the VM first: no browser, no start"


CHECKS = (("the plan", check_ready), ("merged", check_merged), ("the user's own folder", check_folder), ("the tracker", check_tracker), ("the VM", check_vm),
          ("made-up data", check_copy), ("install and check", check_install), ("a browser", check_browser))
IN_THE_VM = ("made-up data", "install and check", "a browser")


def checks(read, machine):
    """[(the check, yes, no or later, the sentence)], in the order they are asked. What is asked of the VM is not asked while the VM's own check says no."""
    found, vm = [], True
    for name, check in CHECKS:
        if name in IN_THE_VM and not vm:
            found.append((name, NO, "not asked: it is asked of the VM, and the VM's own check comes first"))
            continue
        answer, said = check(read, machine)
        vm = vm and (answer != NO or name != "the VM")
        found.append((name, answer, said))
    return found


def say_checks(found, out):
    for name, answer, said in found:
        print(f"- {'NO' if answer == NO else answer}: {name}: {said}", file=out)


def tally(found):
    """How many of the checks hold, and which wait for step 0. A later does not refuse."""
    later = [name for name, answer, _said in found if answer == LATER]
    return (f"{sum(1 for _name, answer, _said in found if answer == YES)} of {len(found)} hold"
            + (f", and {' and '.join(later)} is proven later, at step 0" if later else ""))


# --- the register ---------------------------------------------------------------------------------------------

def rows(read):
    """(the register's rows, one a criterion under the name planning gave it; what stops a row being made, a line each)."""
    rd, found, wrong = read["readiness"], [], []
    homes, no_home = design.homes(rd["designed"])
    shows, hidden = screens.shown(rd["screened"])
    titles = {block["name"]: block["title"] for block in rd["screened"]["blocks"] if block["letter"] == "S"}
    with_screens = has_screens(read)
    given, built = design.rows(rd["slice"]["slice"], rd["facts"]["answers"], homes)   # the criteria; the answers that are rows by their home alone
    if not given:
        wrong.append(f"the plan of {read['folder'].name} names no criterion, so there is no row to make and nothing to build: it goes back to the slice stage, "
                     "and the slice's own document is brought back as it was merged where it is missing")
        built = []
    unasked = {row[0] for row in built}         # the screens were never asked which state shows them
    given += built                              # after the criteria, in the answers' own order
    for name, criterion, source, under, harm in given:
        row = {"name": name, "criterion": criterion.strip(), "from": source, "under": under, "homes": list(homes.get(name, [])), "no home": no_home.get(name, ""),
               "shown": [{"state": state, "title": titles.get(state, "")} for state in shows.get(name, [])],
               "not shown": hidden.get(name, "") or ("" if with_screens or shows.get(name) else "the slice has no screen"), "harm": harm}
        if name in unasked and not row["shown"] and not row["not shown"]:
            row["not shown"] = ANSWER_ONLY
        if not row["criterion"]:
            wrong.append(f"{name} has no words: a criterion is written at its own stage, as Given, when, then")
        if not row["homes"] and not row["no home"]:
            wrong.append(f"{name} has no home in the design, and the design does not say why: a builder cannot be told where its code goes. It goes back to the design stage "
                         "(`Home of:` in a part, or a line under `## No home`)")
        if not row["shown"] and not row["not shown"]:
            wrong.append(f"{name} is shown by no state of a screen, and the screens do not say why: it goes back to the screens stage (`Shows:` in a state, or a line under `## Not shown`)")
        found.append(row)
    return found, wrong


def parts(read):
    """The design's parts by name, with the title each has there."""
    return {block["name"]: block["title"] for block in read["readiness"]["designed"]["blocks"] if block["letter"] == "C"}


class Unasked(Exception):
    """The VM could not be asked for the register; the words say why."""


def kept_register(read, machine):
    """The register as the build keeps it, or None where there is none: read here inside the VM, and asked of the VM from outside it.

    A register that is not as the script wrote it is `register.Unreadable`, never taken for none; a VM that does not answer is `Unasked`."""
    if machine.where() == "inside":
        return register.load(read["register"])
    path = f"{made_in(read)}/{register.NAME}"
    code, said = machine.vm(f"if [ -f {shlex.quote(path)} ]; then cat {shlex.quote(path)}; else echo {NO_REGISTER}; fi", timeout=120)
    if code != 0 or not said.strip():
        raise Unasked(last(said) if said.strip() else "it answered nothing")
    if said.strip() == NO_REGISTER:
        return None
    return register.parse(said, f"{path}, in the VM's copy of the project")


def state(read, kept):
    if kept is None:
        return "none"
    if kept.get("plan") != read["plan mark"]:
        return "stale: the plan changed after the register was made"
    return "step 0 proven" if kept.get("step 0") else "started, step 0 not proven"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


# --- what exists, and what a builder is handed ------------------------------------------------------------------

def exists(read, files):
    """The list of what exists, for a builder: the exact words of every screen state, and whatever code is already there."""
    screened = read["readiness"]["screened"]
    lines = [f"# What exists: {plan_.title(read)}", "", STAMP % read["plan mark"], "",
             "Written by script at the start of the build, from the plan and from the files the repository holds. Nothing here is written by hand.", "", "## Shown words", ""]
    states = [block for block in screened["blocks"] if block["letter"] == "S"]
    pages = screens.read_pages(screened) if states else {}
    marked, placed = screens.examples(screened, pages), screens.templates(screened, pages) if states else {}
    if states:
        lines += [f"The exact words of every state of a screen, as `{relative(read, screened['document'])}` writes them. A word a person reads is never typed anew: "
                  "it is taken from here, held once and by name.", ""]
    else:
        lines += ["None: the slice has no screen."]
    if marked:
        lines += [f"Where a page shows the product's data and not its own words, the place is named in braces, `{{what it stands for}}`: the product puts its own data "
                  f"there, and a test its own, so no built file holds the example. Each sentence with its places, for a test to read: `{SHOWN_WORDS}`. "
                  "The examples, as the pages have them: the plan's, and never a test's data, since a product that held one would pass a test that used it:", "",
                  *[f"- \"{value}\": {' / '.join(held['stands for'])}" for value, held in marked.items()], ""]
    for block in states:
        mockup = one(block, "Mockup")
        page = f", its page `{relative(read, screened['pages'] / mockup)}`" if mockup and screened["pages"] else ""
        shapes = {sentence: shape for sentence, shape, _values in placed.get(block["name"], [])}
        said = [re.sub(r'"([^"]+)"', lambda found: '"' + shapes.get(found.group(1), found.group(1)) + '"', screens.plain(line)) if marked else line
                for line in block["fields"].get("Says", [])]
        lines += [f"### {block['name']}: {block['title']}", "", f"The screen \"{one(block, 'Screen')}\"{page}.", "",
                  f"Enters by: {screens.placed(one(block, 'Enters by'), marked)}", f"Leaves by: {screens.placed(one(block, 'Leaves by'), marked)}", "",
                  *([f"- {each}" for each in said] or ["- no `Says` line: the state says nothing of its own"]), ""]
    tests = [name for name in files if TESTS.search(name)]
    code = [name for name in files if name not in tests]
    lines += ["## Test files and helpers", "", *([f"- `{name}`" for name in tests] or ["None yet: nothing is built. The first step that needs a helper makes it, and it is listed here when the list is made again."]), "",
              "## Code already there", "", *([f"- `{name}`" for name in code] or ["None yet: this is the first slice built."])]
    kept = [line for line in read["readiness"]["designed"]["sections"].get("kept for later slices", []) if line.strip()]
    if files and kept:
        lines += ["", "Read before writing anything like it: what is there is used, not written again."]
    said = f"{len(states)} states of a screen with their exact words" + (f", {len(marked)} examples named by what they stand for" if marked else "") + "; " + (f"{len(tests)} test files and helpers and {len(code)} other files already there" if files else "no code yet")
    return "\n".join(lines).rstrip("\n") + "\n", said


def shown_words(read):
    """The file a test in any language reads (`SHOWN_WORDS`), as `start.py`'s help gives its shape: for each state, how it is entered and each way out,
    and in its page's order each sentence it says and the words of every button and link of its page, with what holds it there, the names of its places
    and its note. No example's value: a test fills the places with its own data and compares it with what the product's page says. A line a sentence."""
    held = screens.states_words(read["readiness"]["screened"]) if has_screens(read) else {}
    one_ = lambda value: json.dumps(value, ensure_ascii=False)    # noqa: E731
    listed = lambda name, items: f"      {one_(name)}: [" + (",".join(f"\n        {one_(each)}" for each in items) + "\n      ]" if items else "]")   # noqa: E731
    states = ",\n".join(f"    {one_(state)}: {{\n      \"entered\": {one_(held_['entered'])},\n" + listed("leaves", held_["leaves"]) + ",\n"
                        + (f"      \"ends\": {one_(held_['ends'])},\n" if "ends" in held_ else "") + listed("says", held_["says"]) + "\n    }"
                        for state, held_ in held.items())
    return ("{\n  \"drawn\": " + one_("from the plan's pages, by the build's script, at the start and before every commit: never written by hand")
            + ",\n  \"states\": {\n" + states + ("\n" if held else "") + "  }\n}\n")


def keep_shown_words(read):
    """`.kd/shown-words.json` drawn again in the project from the plan as it stands, where the slice has a screen; whether the file changed."""
    path = read["project"] / SHOWN_WORDS
    if not has_screens(read):
        return False
    text = shown_words(read)
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    write(path, text)
    return True


def keep_journeys(read, kept):
    """`.kd/journeys.json` drawn again from the screens' states and the register's rows, where the stack picks the journeys; whether it changed."""
    if not journeys_of(read) or kept is None:
        return False
    held = screens.states_words(read["readiness"]["screened"])
    text = journeys.drawn(held, register.criteria(kept))
    path = read["project"] / JOURNEYS
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    write(path, text)
    return True


def keep_drawn(read, kept):
    """What the scripts draw into the commits (`DRAWN`), drawn again: the register's entries, each state's sentences and, where the stack picks the
    journeys, the journeys drawn from them."""
    keep_entries(read, kept)
    keep_shown_words(read)
    keep_journeys(read, kept)


def held_to(read):
    """The lines of the checks a step is held to, as the stack's own script reads its table (decision 109): each kind by its row's name, its numbers,
    where it runs, and the one command that runs them. Told before they are checked, from the document the gate's command comes from."""
    rows = stack.checks(read["stacked_"]) if read["stacked_"]["document"] else {}
    if not rows:
        return ["The stack has no table of checks: a step is held to its `check` command alone."]

    def said(kind, with_, command, limit):
        if re.match(r"not picked\b", with_, re.I):
            return f"- {kind}: {with_}"
        numbers = stack.numbers(kind, limit)
        by = stack.holders(kind, limit)
        held = ", ".join(f"{name} {number:g}" + ("%" if name == "coverage" else "") + (f" ({by[name]})" if stack.NOT_HELD.match(by.get(name, "")) else "")
                         for name, number in numbers.items() if number is not None) or limit or "no number"
        why = re.search(r"\blooser\s*:\s*(.+)", limit, re.I)
        return f"- {kind}: {held}" + (f" (looser: {why.group(1).rstrip('. ')})" if why else "") + f"; with {with_}" + (f": `{command}`" if command else "")

    every = [said(kind, *row) for kind, row in rows.items() if kind not in stack.ONCE_A_SLICE]
    once = [said(kind, *row) for kind, row in rows.items() if kind in stack.ONCE_A_SLICE]
    return [f"As `{relative(read, read['stacked_']['document'])}` sets them, read by the stack stage's own script. One command runs every check of a step: "
            f"`{command_of(read, 'check')}`, before each row's `green` and at the gate.",
            "", "At every step:", *every, "", "Once a slice, at its end:", *(once or ["- none"])]


def handover(read, rules=None):
    """What a builder is handed: every document of the plan by its path, the register, what exists, the stack's commands, the checks a step is held to
    and the page of rules. Never a summary."""
    rules = RULES if rules is None else rules
    planning, folder, made = read["planning"], read["folder"], made_in(read)
    whole = sorted(path for path in planning.iterdir() if path.is_file())
    slice_ = sorted(path for path in folder.rglob("*") if path.is_file())
    commands = [line for line in read["stacked_"]["sections"].get("commands", []) if line.strip()]
    lines = [f"# What a builder is handed: {plan_.title(read)}", "", STAMP % read["plan mark"], "",
             "Written by script at the start of the build. Every path is taken from the project's folder. Each document is read where it is, as it was merged: "
             "nothing here is a summary, and no earlier finding or opinion is handed.", "",
             "## The plan's documents", "", "Of the project:", *[f"- `{relative(read, path)}`" for path in whole], "",
             "Of the slice:", *[f"- `{relative(read, path)}`" for path in slice_], "",
             "## The register", "", f"- `{made}/{register.NAME}`: one row a criterion, under the name planning gave it, with its home in the design, the state of a screen that shows it "
             "and the harm of the answer it came from; and the build's own entries. Written by the build's script only: an entry with its `set` command",
             f"- `{made}/{register.PAGE}`: the same, drawn for reading",
             f"- `{ENTRIES}`: the entries alone, as each commit holds them, drawn by the script at every `set`: a test that reaches the product from outside reads "
             "`start` and `address` there, so that it runs in a clean copy and in the workflow, where there is no register", "",
             "## What exists", "", f"- `{made}/exists.md`: the exact words of every state of a screen, and the code and test helpers already there",
             f"- `{SHOWN_WORDS}`: for each state, how it is entered (`entered`) and each way out (`leaves`: by what, to which state), and in its page's order "
             "each sentence it says and the words of every button and link of its page (`says`), each with what holds it there (`kind`: `heading`, `button`, "
             "`link` or `text`), a place in braces for each example the page marks (`{what it stands for}`), the places' names (`places`) and the note its "
             "`Says:` line writes (`note`). No example's value: each sentence is read alone, a test puts its own data in its places and compares with what "
             "the product's page says, and a state entered two ways is reached both ways. Drawn by the script and in every commit, as the entries are", "",
             "## The stack's commands", "", f"As `{relative(read, read['stacked_']['document'])}` writes them:" if read["stacked_"]["document"] else "The stack names none.",
             *[f"- {line.lstrip('-* ')}" for line in commands], "",
             "## The checks a step is held to", "", *held_to(read), "",
             "## The rules", "",
             "- the build's one page of rules, the same for every project: `build/rules.md` of this plugin" if rules.is_file()
             else "- the build's one page of rules is not written yet: it comes with the builder's text, and until then a builder is handed the documents above and nothing in its place"]
    return "\n".join(lines) + "\n"


def drawn(read, machine, branch, kept=None, said_at_start=None):
    """Everything the start makes, as text, from the plan as it stands here: ({file: its text}, what is said of each, a line each), or (None, what stops it).

    The register comes last of the files: a build is started once it is there."""
    found, wrong = rows(read)
    if wrong:
        return None, wrong
    made, dropped = register.new(read["folder"].name, plan_.title(read), read["plan mark"], found, kept, parts(read))
    made.update(said_at_start or {})        # at the start alone: the commit the branch was made from, and what the owner said stays in their folder
    made["helper"] = (kept or {}).get("helper") or helper_of(read, machine, branch)     # decided once, at the start, and kept when made again
    listed, about = exists(read, built(read, machine, branch))
    own = sum(1 for row in found if row["from"] == "the slice")
    bare = {answer["name"] for answer in read["readiness"]["facts"]["answers"] if not answer["fields"].get("Criterion")}
    criteria = sum(1 for row in found if row["from"] == "the slice" or row["name"] not in bare)
    folder = made_in(read)
    said = [f"the register: {folder}/{register.NAME}: {criteria} criteria ({own} the slice's, {criteria - own} from the answers), each with its home and where it is shown"
            + (f", and {len(found) - criteria} answers the design gives a home, each a row under its own name with the answer's words; " if len(found) > criteria else "; ")
            + f"the build's own entries: {', '.join(name + (' (written)' if entry['value'] else ' (empty)') for name, entry in made['entries'].items())}",
            *[f"not kept: {line}" for line in dropped],
            f"what exists: {folder}/exists.md: {about}",
            f"what a builder is handed: {folder}/handover.md"]
    said += [f"what each state says: {SHOWN_WORDS}, which the next commit holds"] if has_screens(read) else []
    helper = made["helper"]
    said.append(f"the helper that drives pages: {', '.join(helper['laid'])}, {helper['how']}" if helper["laid"] else f"no helper that drives pages: {helper['why']}")
    return {"handover.md": handover(read), "exists.md": listed, register.PAGE: register.drawing(made), register.NAME: register.text(made)}, said


# --- the start ------------------------------------------------------------------------------------------------

def strays(read, machine, default):
    """The plan's documents the default branch does not hold as they stand here, or None where git could not say.

    The VM's copy is that branch's commit, and the register is marked with every document of the plan as it stands here: one that differs
    would make the register stale the moment it is read in the VM, and a builder would be handed a path that is not there."""
    paths = [relative(read, read["folder"]), f":(glob){relative(read, read['planning'])}/*"]
    code, changed = machine.git("status", "--porcelain", "--", *paths)
    differs, said = machine.git("diff", "--name-only", default, "--", *paths)
    if code != 0 or differs != 0:
        return None
    names = [line[3:] for line in changed.splitlines()]
    return names + [name for name in said.splitlines() if name not in names]


# --- the stack's proof, before the plan's merge (0.1.34) ---------------------------------------------------------------
#
# Step 0 is run as the last thing of planning, before the plan's pull request is opened (the owner's word, 2026-12-21: six plan pull requests in one
# project before any step ran, each mending one fault step 0 met). The plan is not merged yet, so the build's branch in the VM is made from a commit of
# the plan's documents as they stand here, laid on the default branch's commit there and never sent anywhere; once the plan is merged, step 0's commit
# is put on the plan as merged (`onto`). Nothing is written, switched or committed in the user's own folder.

LAID = "refs/kd/plan"           # in the VM's copy: the commit of the plan's documents as they stand on the user's machine
MERGED = "refs/kd/merged"       # in the VM's copy: the default branch as the user's machine holds it once the plan is merged
LAID_MESSAGE = "The plan as it stood before its merge, laid for the stack's proof: in no pull request"
# Run in the VM's copy: the plan's files, a gzipped tar written as base64 at {archive}, made a commit on {base} by git's own plumbing, with an index and
# a folder of their own, so that the copy's files and index are not touched; its name kept at {ref}. Every file is added as it is, ignored or not: the
# list is the one the user's own git would add.
LAY = ('d=$(mktemp -d) && i="$d.index" && base64 -d < {archive} | tar -xzf - -C "$d" && GIT_INDEX_FILE="$i" git read-tree {base} '
       '&& GIT_INDEX_FILE="$i" git rm -r -q --cached --ignore-unmatch -- {planning} && GIT_INDEX_FILE="$i" git --work-tree="$d" add -A -f -- {paths} '
       '&& t=$(GIT_INDEX_FILE="$i" git write-tree) && c=$(git commit-tree "$t" -p {base} -m {message}) && git update-ref {ref} "$c" && echo "KD-LAID $c"; '
       's=$?; rm -rf "$d" "$i" {archive}; exit $s')
FETCH_BUNDLE = ('f=$(mktemp) && base64 -d < {archive} > "$f" && git fetch -q "$f" "+refs/heads/{branch}:{ref}"; s=$?; rm -f "$f" {archive}; exit $s')


def stack_mark(read):
    """The mark of the stack's drawing as it stands, the number the system's `cksum` prints for it, as the stage script reads it; '' where none."""
    path = read["stacked_"].get("stacked")
    return str(questions.cksum(pathlib.Path(path).read_bytes())) if path and pathlib.Path(path).is_file() else ""


def proven_mark(kept):
    """The mark of the stack's drawing step 0 was proven on: kept with step 0 in every register (0.1.36), else the one a proof's register keeps before
    the merge; '' where neither is kept (a register of an older release)."""
    return ((kept or {}).get("step 0") or {}).get("stack") or ((kept or {}).get(register.BEFORE_MERGE) or {}).get("stack") or ""


def restacked(read, kept):
    """Whether the stack's drawing is no longer the one step 0 was proven on: what step 0 laid is then laid again to match it, and step 0 proven again
    (before any step, by `onto`; in a step, at its commit: `builder.step0_again`)."""
    mark = proven_mark(kept)
    return bool(mark) and mark != stack_mark(read)


def plan_files(read, machine):
    """{path from the project's folder: its bytes as a commit would hold them} of the plan's documents and the project's `.gitignore`, as the user's own
    git would add them (`plan/open.sh` commits these and nothing else), or None and why. An end of line is written as git keeps a text file."""
    planning = relative(read, read["planning"])
    code, said = machine.git("ls-files", "-z", "-co", "--exclude-standard", "--", planning, GITIGNORE)
    if code != 0:
        return None, f"git could not list the plan's documents here ({last(said)})"
    found = {}
    for name in dict.fromkeys(each for each in said.split("\0") if each):
        path = read["project"] / name
        if path.is_file():
            data = path.read_bytes()
            found[name] = data if b"\0" in data else data.replace(b"\r\n", b"\n")
    return found, ""


def lay_plan(read, machine, base, out):
    """The plan's documents as they stand here made one commit on `base` in the VM's copy (`LAY`), its name kept at `LAID`, and held against what is here,
    file for file: (the commit, '') or (None, why)."""
    files, why = plan_files(read, machine)
    if files is None:
        return None, why
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w:gz") as tar:
        for name, data in sorted(files.items()):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(data), 0o644, 0
            tar.addfile(info, io.BytesIO(data))
    archive = f"{made_in(read)}/plan-laid.b64"
    code, said = machine.put(archive, base64.b64encode(raw.getvalue()).decode("ascii"))
    if code != 0:
        return None, f"the plan's documents could not be put in the VM's copy ({last(said)})"
    planning = relative(read, read["planning"])
    paths = [planning] + ([GITIGNORE] if GITIGNORE in files else [])
    code, said = machine.vm(LAY.format(archive=shlex.quote(archive), base=shlex.quote(base), planning=shlex.quote(planning), paths=shlex.join(paths),
                                       message=shlex.quote(LAID_MESSAGE), ref=LAID), timeout=300)
    laid = re.search(r"KD-LAID ([0-9a-f]{40})", said)
    if code != 0 or not laid:
        return None, f"the plan's documents could not be made a commit in the VM's copy ({last(said)})"
    code, said = machine.vm(f"git -c core.quotePath=false ls-tree -r {laid.group(1)} -- {shlex.join(paths)}", timeout=120)
    there = {line.split("\t", 1)[1]: line.split()[2] for line in said.splitlines() if "\t" in line and len(line.split()) >= 3} if code == 0 else {}
    there = {name: blob for name, blob in there.items() if name in files or name.startswith(planning + "/")}
    wrong = sorted(name for name in files if there.get(name) != blob_of(files[name])) + sorted(set(there) - set(files))
    if code != 0 or wrong:
        return None, (f"the plan laid in the VM's copy is not the plan as it stands here (the first: {wrong[0]})" if wrong else
                      f"the plan laid in the VM's copy could not be read back ({last(said)})")
    print(f"- the plan's documents as they stand here ({len(files)} files), laid in the VM's copy as one commit ({laid.group(1)[:7]}) on {base[:7]}, and found "
          "there file for file: in no pull request, and nothing sent anywhere", file=out)
    return laid.group(1), ""


def start(read, machine, kept, unasked, out):
    title = plan_.title(read)
    if kept is not None:
        said = state(read, kept)
        print(f"The build of {title} has started already ({said}): nothing is made. What step 0 still lacks is said by the `next` command"
              + ("; the plan changed since, and the register is made again inside the VM, with the `register` command" if said.startswith("stale") else "") + ".", file=out)
        return 0
    found = checks(read, machine)
    print(f"The checks before the build of {title}:", file=out)
    say_checks(found, out)
    stopped = [name for name, answer, _said in found if answer == NO]
    if stopped:
        print(f"\n{tally(found)}. The build does not start: nothing is made, and no builder is launched, until each of these says yes: "
              f"{', '.join(stopped)}.", file=out)
        return 1
    print(f"\n{tally(found)}.", file=out)
    refuse = lambda text: (print(f"- REFUSED: {text}", file=out), 1)[1]   # noqa: E731
    if unasked:
        return refuse(f"whether a build of this slice is already started could not be asked of the VM ({unasked}): the start is run again once the VM answers")
    default = default_branch(read, machine)
    stray = [] if read.get("proof") else strays(read, machine, default)       # the proof lays the plan as it stands here: no branch need hold it
    if stray is None or stray:
        return refuse((f"{default} does not hold {len(stray)} of the plan's documents as they stand here (the first: {stray[0]})" if stray
                       else f"git could not say whether {default} holds the plan's documents as they stand here")
                      + ", and the VM's copy is that branch's commit: a builder would be handed what is not there. The change is merged first, or taken back "
                      f"(a plan with no pull request of its own is committed on {default} by its owner), and the start is run again")
    commit = machine.git("rev-parse", default)[1]
    who = [machine.git("config", name)[1].strip() for name in ("user.name", "user.email")]
    if not all(who):
        return refuse("this folder's git has no " + " and no ".join(name for name, value in zip(("name", "address"), who) if not value) + " to commit as, and step 0's commit and every "
                      f"step's is made in the VM's copy under them (the stack says: {repository(read, 'Commits as') or 'nothing of it'}): the owner sets them here "
                      "(git config user.name, git config user.email), and the start is run again")
    kept_here = [name for name in read.get("kept by the owner", [])]
    texts, said = drawn(read, machine, default, None, {"from": commit, **({"kept by the owner": kept_here} if kept_here else {})})
    if texts is None:        # before anything is made: a branch is not left behind for a register that cannot be
        return refuse("the register cannot be made from the plan as it stands:\n" + "\n".join(f"  - {line}" for line in said))
    branch, folder = shlex.quote(read["branch"]), made_in(read)
    if read.get("proof"):
        # The build's own folder kept out of every commit and the name to commit as set first: the plan's commit is made with them, then the branch from it.
        for command, what in ((EXCLUDE, f"told to keep {BUILDING}/ out of its commits"), (f"git config user.name {shlex.quote(who[0])} && git config user.email "
                                                                                       f"{shlex.quote(who[1])}", "given the name and address to commit as")):
            code, answer = machine.vm(command, timeout=120)
            if code != 0:
                return refuse(f"the VM's copy could not be {what} ({last(answer)}): the start is run again once it can")
        laid, why = lay_plan(read, machine, commit, out)
        if laid is None:
            return refuse(f"{why}: nothing of the build is made, and the start is run again once it is put right")
        data = json.loads(texts[register.NAME])
        data.update({"from": laid, register.BEFORE_MERGE: {"default": commit, "stack": stack_mark(read), "at": now()}})
        texts[register.NAME] = register.text(data)
        texts[register.PAGE] = register.drawing(data)
        commit = laid
    code, answer = machine.vm(f"if git rev-parse -q --verify refs/heads/{branch} >/dev/null; then git checkout -q {branch} && echo KD-THERE; "
                              f"else git checkout -q -b {branch} {shlex.quote(commit)} && echo KD-MADE; fi", timeout=120)
    if code != 0:
        return refuse(f"the VM's copy could not be put on the branch {read['branch']} ({last(answer)}): what stands in the way is looked at inside the VM, and the start is run again")
    print(f"- the branch: {read['branch']}, in the VM's copy, " + (f"made from {default}" if "KD-MADE" in answer else "there already"), file=out)
    code, answer = machine.vm(EXCLUDE, timeout=120)
    if code != 0:
        return refuse(f"the VM's copy could not be told to keep {BUILDING}/ out of its commits ({last(answer)}): the start is run again once it can")
    code, answer = machine.vm(f"git config user.name {shlex.quote(who[0])} && git config user.email {shlex.quote(who[1])}", timeout=120)
    if code != 0:
        return refuse(f"the VM's copy could not be given the name and address to commit as ({last(answer)}): the start is run again once it can")
    print("- commits as: the name and address this folder's git commits as, set in the VM's copy for step 0's commit and every step's", file=out)
    # What goes in the commits first (each state's sentences, and the helper where the start lays it), then the build's own folder, the register
    # last: a build is started once the register is there.
    helper = json.loads(texts[register.NAME])["helper"]
    laid = {path: (HELPER_FROM / pathlib.PurePosixPath(path).name).read_bytes().decode("utf-8") for path in helper["laid"]} if helper.get("how", "").startswith("laid") else {}
    paths = {**({SHOWN_WORDS: shown_words(read)} if has_screens(read) else {}), **laid, **{f"{folder}/{name}": text for name, text in texts.items()}}
    for path, text in paths.items():
        code, answer = machine.put(path, text)
        if code == 0 and path == f"{folder}/{register.NAME}":     # read back out of the VM: what a builder is given there is what was made here
            try:
                code, answer = (0, "") if kept_register(read, machine) == json.loads(text) else (1, "read back out of the VM, it is not what was written")
            except (register.Unreadable, Unasked) as error:
                code, answer = 1, f"read back out of the VM: {error}"
        if code != 0:
            written = shlex.join([folder, *(each for each in paths if not each.startswith(folder + "/"))])
            gone = machine.vm(f"rm -rf {written}", timeout=120)[0] == 0
            return refuse(f"{path} could not be written in the VM's copy ({last(answer)}). "
                          + ("What was written of the start is taken out again" if gone else f"What was written of it is removed inside the VM (rm -rf {written})")
                          + ", and the start is run again once the VM answers")
    print("\n".join(f"- {line}" for line in said), file=out)
    in_zero = [SHOWN_WORDS] * has_screens(read) + list(laid)
    print("- all of it is in the VM's copy of the project and in no commit" + (f" ({', '.join(in_zero)} go{'es' if len(in_zero) == 1 else ''} in step 0's)" if in_zero else "")
          + "; nothing was written, switched or committed in this folder", file=out)
    print(f"\nNext is step 0, inside the VM, by a builder handed {folder}/handover.md and nothing else: the manifest and the lockfile from the stack as drawn, "
          "the checks behind the one check command, the workflow, one trivial test, and the register's `start` and `address`. Then the `step0` command proves it, "
          "and the builder's `gate` command makes its commit.", file=out)
    return 0


def left(read, kept, out):
    """Once started: what step 0 still lacks."""
    print(f"The build of {plan_.title(read)} has started: {state(read, kept)}.", file=out)
    own = {name: holds for name, holds, _by in register.OWN}
    for name in [*own, *(name for name in kept["entries"] if name not in own)]:
        entry = kept["entries"].get(name, {})
        if not entry.get("value"):
            print(f"- {name}: not written yet ({own.get(name, 'taken out')})" + ("" if name != "load" else ". Left empty where every test makes what it needs through a page"), file=out)
        elif name in PROVEN_BY and not entry.get("proven") and not (name == COVERED and NO_COVERAGE.match(entry["value"])):
            print(f"- {name}: written (`{entry['value']}`), and not proven as it stands: {PROVEN_BY[name]}" + ("; a step's gate refuses while it is so" if name == "load" else ""), file=out)
        elif entry.get("proven"):
            print(f"- {name}: proven: {entry['proven']['how']}", file=out)
        else:
            print(f"- {name}: written (`{entry['value']}`), held as written: no script proves it", file=out)
    print("- step 0: " + (kept["step 0"]["how"] if kept.get("step 0") else "not proven yet: a builder makes it inside the VM, writes `start` and `address` with the `set` command, "
                                                                      "and the `step0` command proves it there"), file=out)
    if kept.get(FOR_THE_OWNER):
        print(f"- step 0 stops for the owner: {kept[FOR_THE_OWNER]['why']}", file=out)
    if not kept.get("step 0"):
        for each in running_lacking(read, kept, None, None):
            print(f"- {each}", file=out)
    for gap in (kept.get("limits") or {}).get("gaps", []) if (kept.get("limits") or {}).get("plan") == kept.get("plan") else []:
        print(f"- a gap of the stack stage, found by step 0's proof of the limits: {gap['limit']} ({gap['kind']}) refused nothing written to break it", file=out)
    if kept.get("step 0") and not kept["step 0"].get("commit"):
        print("- step 0's commit: not made yet: the builder's `gate` command makes it, after checking it alone in a new folder and looking through it for a secret: "
              "builder.py gate SLICE \"what step 0 holds, in a line\"", file=out)


# --- what the builder writes, and the proofs ----------------------------------------------------------------------

def step_now(kept):
    """The step whose commit will hold an entry written now: the open one, else the next to be opened; 0 until step 0 is committed."""
    steps = kept.get("steps", {})
    if not steps:           # what is written after step 0's commit is held by step 1's
        return "1" if (kept.get("step 0") or {}).get("commit") else "0"
    return next((number for number, step in steps.items() if not step.get("commit")), str(max(int(number) for number in steps) + 1))


def unset_entry(read, kept, name, out):
    """An entry taken out again: one of the builder's own is gone; one every build has (`start`, `address`, `load`) is empty, and proven no longer."""
    if not kept["entries"].get(name, {}).get("value"):
        print(f"the register has no entry `{name}` written: the entries written are {', '.join(each for each, entry in kept['entries'].items() if entry['value']) or 'none'}", file=out)
        return 1
    was = kept["entries"][name]["value"]
    said = register.drop(kept, name)
    register.save(read["register"], kept)
    keep_entries(read, kept)
    print(f"taken out: {name} (it was `{was}`)" + (f"\n{said}" if said else ""), file=out)
    return 0


def set_entry(read, kept, name, value, out):
    if not register.ENTRY.match(name):
        if re.fullmatch(r"[A-Z_][A-Z0-9_]*", name):        # a setting's name (met in the owner's build on 0.1.27, with no word of where it goes)
            held = (kept["entries"].get(MADE_UP) or {}).get("value", "").strip()
            whole = " ".join(each for each in [held, f"{name}={value.strip()}"] if each)
            print(f"{name} is a setting, not an entry: it is written in `{MADE_UP}`, with every setting the product reads, as `start.py set SLICE {MADE_UP} "
                  f"\"{whole}\"`; that entry is written whole, so the settings it holds already are given again with it", file=out)
            return 1
        print(f"'{name}' is not the name of an entry: small letters, figures and hyphens, as `start`, `address`, `load` or `office-link`", file=out)
        return 1
    if not value.strip() or "\n" in value:
        print(f"the entry {name} is one line, and not empty: what is not needed is taken out of the register with the `unset` command, not written as nothing", file=out)
        return 1
    if name in ("start", "address", "load", "test-one", "test-one-covered"):
        value = value.strip()            # a command or an address: a space at its end says nothing. Any other entry is kept as written, its ends too
    before = re.match(r"(?:env\s+(?:-\S+\s+)*)?([A-Za-z_][A-Za-z0-9_]*=\S*)\s", value)
    if name in COMMANDS_OF and before:
        # Met in the four arms' pass 1b: `RENEWALS_STORE=data node src/load.js ...`, which a shell reads and no list of arguments does, and no
        # Windows shell at all: the outside tests' load failed on it. And in pass 3, `env DATA_DIR=data/ node src/load.js ...`, the same written
        # otherwise, because the load's proof ran it without the made-up settings; every script now gives them.
        print(f"`{name}` begins with a setting written before the command ({before.group(1)}): a command is run without a shell, and on Windows "
              f"no shell reads it so, nor `env` there. The setting is written in `{MADE_UP}` (NAME=VALUE, every value made up), which every script "
              "gives each command it runs (the load and its proof, the product's start, the tests), and the command without it", file=out)
        return 1
    if name == COVERED and NO_COVERAGE.match(value) and not NO_COVERAGE.match(value).group(1).strip():
        print(f"`{COVERED}` written `none:` says why the stack has no coverage tool, in words after it (`none: the stack's runner has no line coverage`)", file=out)
        return 1
    if name == "address":
        wrong = address_wrong(value)
        if wrong:
            print(wrong, file=out)
            return 1
    was = kept["entries"].get(name, {}).get("value", "")
    said = register.fill(kept, name, value, step_now(kept))
    register.save(read["register"], kept)
    keep_entries(read, kept)
    print(f"written: {name}: `{value}`" + (f" (it was `{was}`)" if was and was != value else "")
          + (f": not proven as it stands; {PROVEN_BY[name]}" if name in PROVEN_BY else
             ": held as written; the audit runs it on each test file of a step's commit, and says where it fails" if name in register.KNOWN else
             ": held as written; no script proves it")
          + f". It is in {ENTRIES} too, which the next commit holds" + (f"\n{said}" if said else ""), file=out)
    return 0


def address_wrong(value):
    try:
        parts_ = urllib.parse.urlsplit(value)
        host, port = parts_.hostname, parts_.port
    except ValueError:
        host, port, parts_ = None, None, None
    if parts_ is None or parts_.scheme not in ("http", "https") or not host or not port:
        return f"the address is written whole, with its port, as http://127.0.0.1:8000; it says '{value}'"
    if host not in OWN_MACHINE:
        return (f"the address is one of the machine the product runs on (127.0.0.1 or localhost), and it names {host}: "
                "an answer from anywhere else would say nothing of the product")
    return None


def missing(kept, *names):
    return [name for name in names if not kept["entries"].get(name, {}).get("value")]


def page_at(kept, path=""):
    return kept["entries"]["address"]["value"].rstrip("/") + path


# What of the machine's environment the product is started with beside the register's made-up settings: the system's own and its tools', never a
# setting given by hand in front of a command (met in the owner's build on 0.1.27: the fix sessions passed a setting the product came to need that
# way, the commit's start held, and the end's rooms, given the register's settings alone, had no product).
SYSTEM_NAMES = {"PATH", "HOME", "USER", "LOGNAME", "SHELL", "LANG", "LANGUAGE", "TERM", "TZ", "TMPDIR", "TMP", "TEMP", "PWD", "SYSTEMROOT", "SYSTEMDRIVE",
                "COMSPEC", "PATHEXT", "WINDIR", "APPDATA", "LOCALAPPDATA", "USERPROFILE", "PROGRAMDATA", "PROGRAMFILES", "NODE_EXTRA_CA_CERTS", "SSL_CERT_FILE",
                "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE", "VIRTUAL_ENV", "NVM_DIR", "JAVA_HOME", "GOPATH", "GOROOT", "CARGO_HOME", "RUSTUP_HOME",
                "HOSTNAME", "DISPLAY", "LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH", "NODE_OPTIONS", "NODE_PATH", "CI"}
SYSTEM_PREFIXES = ("LC_", "XDG_", "UV_", "NPM_CONFIG_", "PIP_", "PLAYWRIGHT_", "COREPACK_", "PNPM_", "YARN_", "BUN_", "DENO_")
QUIET_PREFIXES = ("KD_", "SBX_", "CLAUDE", "ANTHROPIC", "BASH_", "OTEL_", "GIT_", "SSH_", "PYTHON", "DOCKER", "GH_", "GITHUB_", "SUDO_", "MAIL", "OLDPWD", "SHLVL", "_")


def product_environ(environ, given):
    """(the environment the product is started with: the system's and its tools' own, and the register's made-up settings; the names left out that
    read as a setting given by hand)."""
    handed, left = {}, []
    for name, value in environ.items():
        upper = name.upper()
        if upper in SYSTEM_NAMES or upper.startswith(SYSTEM_PREFIXES) or upper.endswith("_PROXY") or name != upper:
            handed[name] = value
        elif not upper.startswith(QUIET_PREFIXES) and name not in given:
            left.append(name)
    return {**handed, **given}, sorted(left)


def not_registered(left):
    """The words for settings given to a command and not in the register, or ''."""
    return (f"{', '.join(left)} {'was' if len(left) == 1 else 'were'} given to this command and {'is' if len(left) == 1 else 'are'} not in the register: the "
            "product is started with the register's made-up settings alone, so a setting it needs is written there once, with every setting it reads, "
            f"`start.py set SLICE {MADE_UP} \"NAME=VALUE ...\"`, and nothing is given by hand in front of a command") if left else ""


def started(read, machine, kept):
    """The product started by the registered command: (the process, None) once it answers at the registered address, or (None, why it did not)."""
    command, address = kept["entries"]["start"]["value"], page_at(kept)
    if machine.ask(address) is not None:
        return None, f"something answers at {address} before the product is started: it is stopped first, or its answer would be taken for the product's"
    environ, given = machine.environ, made_up_settings(kept)
    if given is None:
        return None, (f"the register's `{MADE_UP}` is not NAME=VALUE for each setting, a space between (`{kept['entries'][MADE_UP]['value']}`): it is put right with the `set` command")
    machine.environ, left = product_environ(environ, given)
    try:
        process = machine.begin(command)
    finally:
        machine.environ = environ
    if machine.answers(process, address):
        return process, None
    said = machine.end(process)
    return None, (f"started by `{command}`, the product did not answer at {address} within {machine.wait} seconds. Its last words: {said}. "
                  "The register's `start` and `address` say how it is started and where it answers: one of them is put right, with the `set` command; "
                  f"where the product now needs a setting to start, a made-up value for it is written in the entry `{MADE_UP}`, as NAME=VALUE"
                  + (f". {not_registered(left)}" if left else ""))


@contextlib.contextmanager
def settings_given(machine, kept):
    """Each command a script runs meanwhile (the load and its proof, the product's start, a red, a green, the audit's, `check`, the gate's, the end's)
    given the register's made-up settings, for that run alone: a setting the product needs fails nowhere that it passes elsewhere, and no command needs
    a setting written before it (met in the four arms' pass 3: `env DATA_DIR=data/ node src/load.js`, as the load's proof ran it without them). The
    machine's own environment, which the look for a secret reads, keeps none."""
    vm, given = machine.vm, made_up_settings(kept) or {}

    def run(command, *more, **named):
        environ = machine.environ
        machine.environ = {**environ, **given}
        try:
            return vm(command, *more, **named)
        finally:
            machine.environ = environ

    machine.vm, machine.settings = run, given          # `settings`: what the audit hands each command it keeps apart, which it runs without `vm`
    try:
        yield
    finally:
        machine.vm = vm
        del machine.settings


def made_up_settings(kept):
    """{a setting: its made-up value} from the builder's entry, {} where there is none, None where it cannot be read."""
    value = kept["entries"].get(MADE_UP, {}).get("value", "")
    try:
        parts_ = shlex.split(value)
    except ValueError:
        return None
    if not all(re.match(r"[A-Za-z_][A-Za-z0-9_]*=", each) for each in parts_):
        return None
    return dict(each.split("=", 1) for each in parts_)


def kept_test(read):
    return read["made"] / KEPT_TEST


_MOVED = [0.0]


def moved_on(path):
    """A file's time of change moved on, two seconds at least past now and past any this script gave before. A file changed and put back within one second,
    to the same length, is otherwise taken by whatever keeps a reading of it (a runtime's compiled copy, a build's cache) for the file it read before:
    the broken test would pass, or the test put back would fail."""
    _MOVED[0] = max(time.time(), _MOVED[0]) + 2
    os.utime(path, (_MOVED[0], _MOVED[0]))


def put_back(read):
    """A test left broken by a proof that was stopped: put back as the builder wrote it. Its path where one was, else None."""
    kept = kept_test(read)
    if not kept.is_file():
        return None
    path, _line, held = kept.read_text(encoding="utf-8").partition("\n")
    (read["project"] / path).write_bytes(base64.b64decode(held))
    moved_on(read["project"] / path)
    kept.unlink()
    return path


def held_files(read, machine):
    """Every file of the project that is not ignored, committed yet or not, with a mark of what it holds: {path: mark}.
    At step 0 the lockfile may be in no commit yet, so what is committed is not all an install could change."""
    listed = machine.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")[1]
    found = {}
    for name in filter(None, listed.split("\0")):
        path = read["project"] / name
        found[name] = str(zlib.crc32(path.read_bytes())) if path.is_file() else "gone"
    return found


def not_there(read, kept, test, old, new):
    """What step 0 lacks that can be seen without running anything, a line each."""
    project, lacking = read["project"].resolve(), []
    install, check = command_of(read, "install"), command_of(read, "check")
    lacking += [f"the stack names no {name} command under `## Commands`: that goes back to the stack stage" for name, named in (("install", install), ("check", check)) if not named]
    if not stack.manifests(read["project"]):
        lacking.append(f"no manifest is at the project's root ({', '.join(stack.MANIFESTS[:4])}, ...): step 0 makes it and its lockfile, from the stack as drawn")
    flows = [path.read_text(encoding="utf-8", errors="replace") for pattern in WORKFLOWS for path in sorted(read["project"].glob(pattern))]
    systems = list(dict.fromkeys(each.lower() for each in stack.SYSTEMS.findall(repository(read, "Systems"))))
    if not flows:
        lacking.append("no workflow is there (.github/workflows/): step 0 writes the one that runs the check command on the stack's systems")
    elif check and not any(check in text for text in flows):
        lacking.append(f"no workflow runs `{check}`: the workflow runs the same one command a builder runs, and no list of its own")
    elif systems and not any(all(each in text.lower() for each in systems) for text in flows):
        lacking.append(f"no workflow names every system the stack does ({', '.join(systems)}): the one that runs the check command names each")
    absent = missing(kept, "start", "address")
    if absent:
        lacking.append(f"the register does not say how the product is started ({' and '.join(absent)} not written): the builder writes them with the `set` command")
    if covered_asked(kept) and missing(kept, COVERED):
        lacking.append(f"the register has no `{COVERED}`: it is {COVERED_HOW}")
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        lacking.append(f"there is no test file '{test}' in the project: the path of the one trivial test is given from the project's folder")
    else:
        times = path.read_bytes().count(old.encode("utf-8"))
        if old == new or times != 1:
            lacking.append(f"the words to change (\"{old}\") are in {test} {times} times and become \"{new}\": "
                           "they name one place in the test, and become something else there, so that what the test asserts no longer holds")
    return lacking


def covered_asked(kept):
    """Whether step 0 holds `test-one-covered`: not where its commit was made already (a build started before it was asked keeps going)."""
    return not ((kept.get("step 0") or {}).get("commit") or (kept.get(ZERO_COMMIT) or {}).get("commit"))


def covered_proven(read, machine, kept, test, out):
    """`test-one-covered` proven on the trivial test, as `builder.py prove` proves `test-one`: run on it, it passes and writes an lcov report under
    {out} that names at least one file of the product (in the project, not among the tests) with a line run. Proven, the register says so; '' then,
    else what is wrong. Written `none: WHY`, nothing is run and it is said. Asked at step 0 alone: a build whose step 0 was committed before this
    was asked is not asked again, and its audit tries every change as before."""
    if not covered_asked(kept):
        print(f"- `{COVERED}` is not asked: step 0 was committed before it was, and the audit tries every change as before where it is not set", file=out)
        return ""
    value = kept["entries"][COVERED]["value"]
    if NO_COVERAGE.match(value):
        print(f"- `{COVERED}`: none ({NO_COVERAGE.match(value).group(1).strip()}): the audit makes no map of which test runs which line, says so, and tries every change "
              "as before", file=out)
        return ""
    if "{out}" not in value or "{file}" not in value or not same_runner(read, value, command_of(read, "test")):
        return f"the register's `{COVERED}` ('{value}') is not it: it is {COVERED_HOW}"
    project = read["project"].resolve()
    test = relative(read, project / test)
    with tempfile.TemporaryDirectory(prefix="kd-covered-") as folder:
        command = value.replace("{file}", shlex.quote(test)).replace("{out}", shlex.quote(pathlib.Path(folder).as_posix()))
        code, said = machine.vm(command, timeout=600)
        report = reports(folder)
    if code != 0:
        return (f"`{COVERED}`, run on {test} (`{command}`), fails ({last(said)}): the stack's own coverage settings must not fail the run, so a threshold is turned "
                f"off in this command, as `--coverage.thresholds.lines=0` does for vitest. It is {COVERED_HOW}")
    if report is None:
        return f"`{COVERED}`, run on {test} (`{command}`), passes and writes no lcov file under {{out}}: it is {COVERED_HOW}"
    ran = sorted(path for path, lines in lcov(report, project).items()
                 if not TESTS.search(path) and (project / path).is_file() and any(hits > 0 for hits in lines.values()))
    if not ran:
        return (f"`{COVERED}`, run on {test}, writes an lcov that names no file of the product with a line run: the trivial test is made to run some of the "
                f"product's code (it loads the product's module, as its tests will), or the command is put right. It is {COVERED_HOW}")
    register.proved(kept, COVERED, now(), f"run on {test}, it passed and its lcov named {ran[0]}" + (f" and {len(ran) - 1} more files" if len(ran) > 1 else "")
                    + " of the product with a line run")
    print(f"- yes: `{COVERED}` run on {test} writes an lcov naming {', '.join(ran[:3])} with a line run", file=out)
    return ""


def lcov(text, project):
    """{a file of the project, taken from its folder: {a line: how many times it ran}} of an lcov report: `SF:` opens a file's record, `DA:LINE,HITS`
    is one line, `end_of_record` closes it; every other line is passed over. A path is taken from the project's folder whatever form it is written in
    (absolute, relative, with back slashes, as a `file://` address); a file outside the project is left out."""
    found, path = {}, None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("SF:"):
            path = of_project(line[3:], project)
            if path is not None:
                found.setdefault(path, {})
        elif line.startswith("DA:") and path is not None:
            parts = line[3:].split(",")
            try:
                number, hits = int(parts[0]), int(float(parts[1]))
            except (IndexError, ValueError):
                continue
            found[path][number] = found[path].get(number, 0) + hits
        elif line == "end_of_record":
            path = None
    return found


def of_project(name, project):
    """A path an lcov report names, taken from the project's folder, or None where it is outside it."""
    name = name.strip().replace("\\", "/")
    if name.startswith("file://"):
        name = urllib.parse.unquote(name[len("file://"):])
        name = name[1:] if re.match(r"/[A-Za-z]:/", name) else name
    drive = bool(re.match(r"[A-Za-z]:/", name))
    if name.startswith("/") or drive:
        for root in dict.fromkeys(each.replace("\\", "/").rstrip("/") for each in (pathlib.Path(project).as_posix(), os.path.realpath(project))):
            head = name[:len(root)]
            if (head.lower() == root.lower() if drive else head == root) and name[len(root):len(root) + 1] == "/":
                name = name[len(root) + 1:]
                break
        else:
            return None
    name = posixpath.normpath(name)
    return None if name in (".", "..") or name.startswith("../") else name


def reports(folder):
    """The text of every lcov report a run wrote in its folder (empty where a test ran none of the project's code), or None where it wrote none."""
    found = sorted(path for path in pathlib.Path(folder).rglob("*") if path.is_file() and (path.name == "lcov.info" or path.suffix in (".info", ".lcov")))
    return "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in found) if found else None


# --- each limit the stack gives, shown to refuse a small file written to break it (`DECISIONS.md`, 110 and 111) ------------------------

LIMIT_FILES = "limit-files"     # in the build's folder, while the proof's files are in the project: their paths, a line each, for the next command to take away
PROOF = "kd_limit_"             # how the proof names the files it writes: within, over, and the over file's twin
HEAD = '"""Made to prove a limit."""\n'
# The limits a file can be written to break, by kind of check and as the stack's script names each number; the others are said, with why.
PROVABLE = {"size limits": ("complexity", "depth", "parameters", "a function", "a file", "a line"), "cognitive complexity": ("cognitive complexity",),
            "duplication": ("duplication",), "unused code": ("an unused import",), "code in comments and to-dos": ("a to-do",),
            "format": ("a file the formatter would change",)}
NOT_PROVED = {"type-aware lint": "its rules are many and the tool's own; those of the size limits, unused code and to-dos are proved under their own rows",
              "strict types": "what a checker refuses depends on its own settings, and a file one refuses another passes",
              "coverage of changed lines": "it is a share of a step's own changed lines, measured with the step's tests: met at the gate, on the step's code",
              "test timeouts and order": "breaking it is a test that waits past its limit, written in the runner's own form among the tests",
              "secrets and workflows": "a secret's shape is each scanner's own, and one written to break it would be refused by the gate as real",
              "imports and cycles": "who may import whom is the design's: the build's import rule holds it at every step, with tests of its own",
              "unused and undeclared packages": "a package used and not declared needs a package installed that the project does not hold",
              "tests that cannot fail": "a test with no assertion is written in the runner's own form among the tests, and only that runner's tool finds it",
              "marks that silence a check": "which mark a tool takes for unused is the tool's own word; a new mark is refused by the gate",
              "code left in a comment": "what looks like code in a comment is each tool's own call, and the row says in words whether one holds it"}
RULE = re.compile(r"\b[A-Z]{1,4}\d{3,4}\b")
REPORTED = re.compile(r"\breported\b|\bno threshold\b", re.I)      # a check's figure said, never a gate (coverage and duplication, 0.1.30)


def over(number):
    """The number a file is written to, to break a limit by a clear margin."""
    return number + max(2, number // 2)


def within(number):
    return max(1, number // 2)


def python_function(signature, body, returns="int"):
    """A Python function as a formatter writes it, after the file's head: `body` its lines, each indented by four."""
    return f"{HEAD}\n\ndef kd_proof({signature}) -> {returns}:\n    \"\"\"Work it out.\"\"\"\n" + "".join(f"    {line}\n" for line in body)


def python_complexity(count, _unit, _breaking):
    body = ["total = 0", *[line for at in range(1, count) for line in (f"if value > {at}:", f"    total += {at}")], "return total"]
    return {"": python_function("value: int", body)}, f"a function of {count - 1} branches"


def python_depth(count, _unit, _breaking):
    loops = [" " * 4 * at + f"for _level_{at + 1} in items:" for at in range(count)]
    return {"": python_function("items: list[int]", ["total = 0", *loops, " " * 4 * count + "total += 2", "return total"])}, f"loops {count} deep"


def python_parameters(count, _unit, _breaking):
    names = [f"value_{at}" for at in range(1, count + 1)]
    text = python_function("", ["total = 0", *[f"total += {name}" for name in names], "return total"])
    return {"": text.replace("kd_proof()", "kd_proof(\n" + "".join(f"    {name}: int,\n" for name in names) + ")")}, f"a function of {count} parameters"


def python_function_size(count, unit, _breaking):
    if unit == "statements":
        return {"": python_function("", ["total = 0", *["total += 2"] * max(1, count - 3), "return total"])}, f"a function of {count} statements"
    items = [f"    {at}," for at in range(max(1, count - 4))]
    return {"": python_function("", ["return [", *items, "]"], "list[int]")}, f"a function of {count} lines and two statements"


def python_file(count, _unit, _breaking):
    return {"": HEAD + "\n" + "".join(f"VALUE_{at} = {at}\n" for at in range(1, max(2, count - 1)))}, f"a file of {count} lines"


def python_line(count, _unit, _breaking):
    words = ("word " * (count // 5 + 2))[: max(1, count - 10)].rstrip() or "word"
    return {"": f'{HEAD}\nWORDS = "{words.ljust(max(1, count - 10), "s")}"\n'}, f"a line of {count} columns"


def python_cognitive(count, _unit, _breaking):
    branches = [line for at in range(1, max(1, -(-(count - 3) // 4)) + 1) for line in (f"        if first > {at} and second > {at}:", "            total += 2")]
    body = ["total = 0", "for first in items:", "    for second in items:", *branches, "return total"]
    return {"": python_function("items: list[int]", body)}, f"a function of cognitive complexity {count} or more"


def python_duplication(_count, _unit, breaking):
    steps = [f"total {('+=', '*=', '-=', '//=', '%=')[at % 5]} {at + 2}" for at in range(20)]
    text = python_function("value: int", ["total = value", *steps, "return total"])
    return ({"": text, "_twin": text} if breaking else {"": text}), f"two files the same, a function of {len(steps) + 4} lines in each"


def python_unused(_count, _unit, breaking):
    body = ["return 2"] if breaking else ["return len(json.dumps(2))"]
    return {"": python_function("", body).replace(HEAD + "\n", HEAD + "\nimport json\n\n", 1)}, "a module imported and not used"


def python_to_do(_count, _unit, breaking):
    return {"": python_function("", ["# TODO: take this away.", "return 2"] if breaking else ["return 2"])}, "a to-do in a comment"


def python_format(_count, _unit, breaking):
    return {"": f"{HEAD}\nVALUE{'=' if breaking else ' = '}1\n"}, "an assignment written without its spaces"


# A language is one more entry: the ending of its files, and a maker for each limit of PROVABLE, given the number to write to (None for a limit
# with no number), the unit a function's size is counted in, and whether the file breaks the limit; it gives {a name's ending: the text}, and what it is.
BREAKING = {"python": (".py", {"complexity": python_complexity, "depth": python_depth, "parameters": python_parameters, "a function": python_function_size,
                               "a file": python_file, "a line": python_line, "cognitive complexity": python_cognitive, "duplication": python_duplication,
                               "an unused import": python_unused, "a to-do": python_to_do, "a file the formatter would change": python_format})}


def language_of(read):
    """The language the stack picks, as its pick names it, or ''."""
    for block in read["stacked_"]["blocks"]:
        if block["letter"] == "P" and "language" in stack.FORCES.findall(one(block, "For")):
            return one(block, "Pick")
    return ""


# A limit with no number of its own, as a row's words name it: the row may say of it too that no rule holds it.
WORDS_OF = {"a to-do": r"\bto-?dos?\b", "an unused import": r"\bunused imports?\b", "duplication": r"\bduplicat", "cognitive complexity": r"\bcognitive\b"}


def said_not_held(name, limit):
    """Whether the part of a row's limit that names this one says `(not held: <why>)` (met on 2026-12-14: "to-dos (not held: no rule read)" was
    proved all the same, and step 0 stopped on a rule the stack had said was not there)."""
    return name in WORDS_OF and any(re.search(WORDS_OF[name], part, re.I) and re.search(r"\(not held\b", part, re.I) for part in limit.split(";"))


def limits_of(read):
    """([(the kind, the limit's name, its number or None, the unit a function is counted in, the row's command, the rule its brackets name)] for each limit a
    file can be written to break; [what is not proved and why, a line each]), from the stack's table as its own script reads it. A row not picked says so itself."""
    rows = stack.checks(read["stacked_"]) if read["stacked_"]["document"] else {}
    found, not_proved = [], []
    for kind, (with_, command, limit) in rows.items():
        if re.match(r"not picked\b", with_, re.I):
            continue
        if kind == "code in comments and to-dos":
            not_proved.append(f"code left in a comment ({kind}): {NOT_PROVED['code left in a comment']}")
        if REPORTED.search(limit) and not re.search(r"\d", stack.masked(limit)):
            not_proved.append(f"{kind}: a figure reported, no threshold: nothing is refused for it")       # the owner's word for 0.1.30
            continue
        if kind in stack.ONCE_A_SLICE or kind not in PROVABLE:
            not_proved.append(f"{kind}: " + ("it runs once a slice, at its end, and not at step 0" if kind in stack.ONCE_A_SLICE else NOT_PROVED.get(kind, "no file is written to break it")))
            continue
        numbers, holders = stack.numbers(kind, limit), stack.holders(kind, limit)
        unit = "statements" if re.search(r"\bfunction\b[^,;|]*?\d+\s*statements?\b", stack.masked(limit), re.I) else "lines"
        for name in PROVABLE[kind]:
            number = numbers.get(name)
            said = f"{name} {number}" + (f" {unit}" if name == "a function" else "") if number is not None else name
            if name in numbers and number is None:
                not_proved.append(f"{name} ({kind}): the row gives it no number")
            elif stack.NOT_HELD.match(holders.get(name, "")) or said_not_held(name, limit):
                not_proved.append(f"{said} ({kind}): the stack says no rule holds it")
            else:
                found.append((kind, name, number, unit, command, said, holders.get(name, "")))
    return found, not_proved


def proof_place(read, machine, ending):
    """The folder the project's code of this kind is most in (not among the tests, the plan's or the build's), as a path from the project's folder; '' for its own."""
    counted, apart = {}, (relative(read, read["planning"]) + "/", BUILDING + "/")
    for name in filter(None, machine.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")[1].split("\0")):
        if name.endswith(ending) and not name.startswith(apart) and not TESTS.search(name):
            counted[name.rpartition("/")[0]] = counted.get(name.rpartition("/")[0], 0) + 1
    return max(sorted(counted), key=counted.get) if counted else ""


def take_away(read):
    """The files a proof of the limits wrote, taken away, and its record of them: the paths that were still there."""
    record = read["made"] / LIMIT_FILES
    if not record.is_file():
        return []
    there = [name for name in record.read_text(encoding="utf-8").splitlines() if name and (read["project"] / name).is_file()]
    for name in there:
        (read["project"] / name).unlink()
    record.unlink()
    return there


def say_taken_away(read, out):
    for path in take_away(read):
        print(f"- {path} had been left by a proof of the stack's limits that was stopped: it is taken away", file=out)


@contextlib.contextmanager
def thrown_away(read, place, ending, files, breaking):
    """The proof's files written into the project for as long as a command runs on them, and taken away however that ends."""
    paths = {f"{place}/" * bool(place) + f"{PROOF}{'over' if breaking else 'within'}{name}{ending}": text for name, text in files.items()}
    write(read["made"] / LIMIT_FILES, "".join(f"{path}\n" for path in paths))
    try:
        for path, text in paths.items():
            write(read["project"] / path, text)
            moved_on(read["project"] / path)
        yield
    finally:
        take_away(read)


def run_row(machine, command):
    """A row's command, each of its parts in turn: (the part that refused, what it said), or (None, what the last said) where none did."""
    said = ""
    for part in (each.strip() for each in re.split(r";|&&", command) if each.strip()):
        code, said = machine.vm(part)
        if code != 0:
            return part, said
    return None, said


def prove_limit(read, machine, make, place, ending, limit):
    """One limit shown to refuse a file written to break it: (yes | NO | not proved, what was seen and what to do)."""
    _kind, _name, number, unit, command, _said, holder = limit
    files, _what = make(within(number) if number is not None else None, unit, False)
    with thrown_away(read, place, ending, files, False):
        refused, said = run_row(machine, command)
    if refused:
        return "not proved", (f"`{refused}` refused the file within the limit too ({last(said)}): it breaks another rule of the stack there, so whether this one "
                              "holds cannot be told by this file")
    files, what = make(over(number) if number is not None else None, unit, True)
    with thrown_away(read, place, ending, files, True):
        refused, said = run_row(machine, command)
    rules = RULE.findall(holder)
    if refused and (not rules or any(rule in said for rule in rules)):
        return "yes", f"`{refused}` refused a file written to break it ({what}), and passed one within it"
    seen = (f"`{refused}` refused a file written to break it ({what}), but not by {', '.join(rules)}, the rule the row names for it ({last(said)})" if refused
            else f"nothing refused a file written to break it ({what}): `{command}` passed")
    return "NO", (f"{seen}. Where step 0's settings of the tool do not turn on the rule that holds it at that number, they are put right and step 0 proven "
                  "again; where they do, the rule counts another thing than the row says: a gap of the stack stage, recorded in the register")


def prove_limits(read, machine, kept, out):
    """Each limit the stack gives, shown to refuse a small file written to break it in the stack's language, and to pass one within it, by the row's own
    command. Said a line each and kept in the register (`limits`); the gaps, for the stack stage, returned."""
    limits, not_proved = limits_of(read)
    language = language_of(read)
    ending, makers = BREAKING.get((language.lower().split() or [""])[0], (None, None))
    if limits and makers is None:
        not_proved.insert(0, f"no breaking file known for {language or 'the language, which the stack does not name'}: {len(limits)} limits "
                             f"({', '.join(each[5] for each in limits)}) are not proved, and are held by their tools unproven")
        limits = []
    place = proof_place(read, machine, ending) if limits else ""
    record = {"at": now(), "plan": kept.get("plan", ""), "proved": [], "gaps": [], "not proved": not_proved}
    for limit in limits:
        how, words = prove_limit(read, machine, makers[limit[1]], place, ending, limit)
        print(f"- {how}: {limit[5]} ({limit[0]}): {words}", file=out)
        if how == "yes":
            record["proved"].append(f"{limit[5]} ({limit[0]})")
        elif how == "NO":
            record["gaps"].append({"what": "gap", "stage": "stack", "kind": limit[0], "limit": limit[5], "missing": words, "plan": kept.get("plan", "")})
        else:
            record["not proved"].append(f"{limit[5]} ({limit[0]}): {words}")
    for line in not_proved:
        print(f"- not proved: {line}", file=out)
    kept["limits"] = record
    return record["gaps"]


def limits_said(kept):
    record = kept.get("limits") or {}
    return (f"{len(record.get('proved', []))} of the stack's limits each refused a file written to break it, and passed one within it"
            + (f" ({len(record['not proved'])} not proved, each said)" if record.get("not proved") else ""))


def install_held(read, machine, out):
    """Step 0's install run and held to the lockfile, and its check passing with nothing broken: None, each said, or why not."""
    install, check = command_of(read, "install"), command_of(read, "check")
    before = held_files(read, machine)
    code, said = machine.vm(install)
    if code != 0:
        return f"the stack's install (`{install}`) fails: {last(said)}. A host that was refused is allowed by the owner: no way round it is found here"
    after = held_files(read, machine)
    moved = sorted(name for name in {*before, *after} if before.get(name, "gone") != after.get(name, "gone"))
    if moved:
        return (f"the stack's install (`{install}`) changed {len(moved)} files the repository holds ({moved[0]}): an install held to the lockfile changes none. "
                "The lockfile is made whole and committed first")
    print(f"- yes: the stack's install (`{install}`) works, and changes no file the repository holds: it is held to the lockfile", file=out)
    code, said = machine.vm(check)
    if code != 0:
        return f"`{check}` fails with nothing broken: {last(said)}. It is put right by a builder, and proven again"
    print(f"- yes: `{check}` passes", file=out)
    return None


def check_refuses(read, machine, test, old, new, out):
    """The check shown to fail with the trivial test broken, and the test put back byte for byte: None, said, or why not."""
    check, tests = command_of(read, "check"), command_of(read, "test")
    path = (read["project"].resolve() / test).resolve()
    whole = path.read_bytes()
    # The test as it was is kept in the build's folder while it is broken: a run stopped here leaves it for the next command to put back.
    write(kept_test(read), relative(read, path) + "\n" + base64.b64encode(whole).decode("ascii"))
    try:
        path.write_bytes(whole.replace(old.encode("utf-8"), new.encode("utf-8")))
        moved_on(path)
        broken, said = machine.vm(check)
        alone, _said = machine.vm(tests) if tests else (1, "")
    finally:
        put_back(read)
    if path.read_bytes() != whole:
        return f"{test} could not be put back as it was: put it back from the repository before anything else"
    if broken == 0:
        return (f"`{check}` still passes with {test} broken: it does not run the tests, or not that one. The gate cannot refuse yet. The test is put back; "
                "the check command is made to run the tests, and proven again")
    if alone == 0:
        return (f"with {test} changed, `{check}` fails and the stack's own test command (`{tests}`) still passes: the change broke something else than what the test "
                "asserts. The test is put back; words are given that turn round what it asserts")
    print(f"- yes: `{check}` fails when {test} is broken ({last(said, 120)}), and the test is put back as it was", file=out)
    return None


# --- the running product's trivial tests, where the stack picks an integration client (the owner's method of 2026-12-17) ------------------------

FOR_THE_OWNER = "for the owner"     # in the register while step 0 stops for the owner: {"at", "why"}: what no builder can put right
BROWSER_SIZE = 'du -sm "${PLAYWRIGHT_BROWSERS_PATH:-$HOME/.cache/ms-playwright}" 2>/dev/null | cut -f1'      # the journey tool's browsers, in the VM's user's cache
_BUILDER = []


def builder_():
    """The builder's script, loaded once, for its reading of which test is an integration test (`integration_tests`, decision 140)."""
    if not _BUILDER:
        _BUILDER.append(_load("builder_read", _HERE / "builder.py"))
    return _BUILDER[0]


def placed(value, test, out=None):
    """A command of the register with a test file's places filled, and the folder `out` where it has {out}."""
    path = pathlib.PurePosixPath(test)
    for place, word in zip(PLACES, (test, path.parent.as_posix(), path.name, path.name.split(".")[0])):
        value = value.replace(place, shlex.quote(word))
    return value if out is None else value.replace("{out}", shlex.quote(pathlib.Path(out).as_posix()))


def broken_run(read, machine, test, old, new, command, timeout=600):
    """(the exit, what it said) of a command run with the words OLD of a test turned to NEW, the test put back byte for byte after, as the check's
    own proof does; a run stopped here leaves the test for the next command to put back."""
    path = (read["project"].resolve() / test).resolve()
    whole = path.read_bytes()
    write(kept_test(read), relative(read, path) + "\n" + base64.b64encode(whole).decode("ascii"))
    try:
        path.write_bytes(whole.replace(old.encode("utf-8"), new.encode("utf-8")))
        moved_on(path)
        return machine.vm(command, timeout=timeout)
    finally:
        put_back(read)


def words_once(read, test, old, new, what):
    """What is wrong with a named trivial test and its words, or ''."""
    project = read["project"].resolve()
    path = (project / test).resolve()
    if project not in path.parents or not path.is_file():
        return f"there is no file '{test}' in the project: {what} is given by its path from the project's folder"
    times = path.read_bytes().count(old.encode("utf-8"))
    if old == new or times != 1:
        return (f"the words to change in {test} (\"{old}\") are there {times} times and become \"{new}\": they name one place in {what}, and become "
                "something else there, so that what it asserts no longer holds")
    return ""


def running_lacking(read, kept, integration, journey):
    """What step 0 lacks of the running product's trivial tests that can be seen without a run, a line each: none where the stack picks no
    integration client (a build planned before they were asked is proven as before)."""
    if not client_of(read) or not covered_asked(kept):
        return []
    lacking, entries = [], kept["entries"]
    one = (entries.get(TEST_ONE) or {}).get("value", "")
    if not any(place in one for place in PLACES):
        lacking.append(f"the register has no `{TEST_ONE}` with {{file}}`: where the stack picks an integration client, step 0 runs the trivial integration test "
                       f"by it; it is the stack's own test command with {{file}} where the file goes, written with `start.py set SLICE {TEST_ONE} \"...\"`")
    if integration is None:
        lacking.append(f"no trivial integration test is named: `start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2`, TEST2 a test that makes "
                       f"the product whole with {client_of(read)['pick']} (or starts it at a port the system gives), asks its address and reads the answer"
                       + (f" with {parser_of(read)['pick']}" if parser_of(read) else ""))
    else:
        lacking += [each for each in [words_once(read, *integration, "the trivial integration test")] if each]
    tool = journeys_of(read)
    if not tool:
        return lacking
    if not command_of(read, "browser"):
        lacking.append("the stack names no `browser` command under `## Commands`, and picks the journeys: that goes back to the stack stage")
    value, at = (entries.get(JOURNEY_ONE) or {}).get("value", ""), (entries.get(JOURNEYS_AT) or {}).get("value", "").strip().strip("/")
    if "{file}" not in value or "{out}" not in value:
        lacking.append(f"the register's `{JOURNEY_ONE}` is not written with {{file}} and {{out}}: {register.KNOWN[JOURNEY_ONE]}. Written with `start.py set "
                       f"SLICE {JOURNEY_ONE} \"...\"`")
    if not at:
        lacking.append(f"the register has no `{JOURNEYS_AT}`: {register.KNOWN[JOURNEYS_AT]}. Written with `start.py set SLICE {JOURNEYS_AT} tests/journeys`")
    if journey is None:
        lacking.append(f"no trivial journey is named: `start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2 --journey TEST3 OLD3 NEW3`, TEST3 a "
                       f"journey of {tool['pick']} in `{at or JOURNEYS_AT}` that opens the address in the browser and asserts its heading by its role, in "
                       f"one step named `{TRIVIAL_STEP}: it answers`")
    else:
        wrong = words_once(read, *journey, "the trivial journey")
        lacking += [wrong] if wrong else [] if not at or journey[0].startswith(at + "/") else [f"the trivial journey {journey[0]} is not in `{at}`, where the journeys live"]
    return lacking


def browser_proven(read, machine, kept, out):
    """The journey tool's own browser installed by the stack's `browser` command, its time and size kept in the register: '' or why not."""
    command = command_of(read, "browser")
    began = time.monotonic()
    code, said = machine.vm(command, timeout=1800)
    seconds = round(time.monotonic() - began)
    if code != 0:
        if code == 100 or re.search(r"^E: |Unable to locate package|has no installation candidate|Package '?[\w.+-]+'? has no", said, re.M):
            # Met in the trial's second round (2026-12-19): Playwright 1.49.1 asked Debian 13's apt for font packages it no longer has, and exited 100.
            return (f"the journey tool's browser could not be installed (`{command}` ended {code}: {last(said)}): the system's package manager does not "
                    "have the packages this version of the journey tool asks for, so the version does not support the VM's system. That goes back to the "
                    "stack stage: a version whose page names the VM's system (`Agrees with:`), and step 0 is proven again")
        return (f"the journey tool's browser could not be installed (`{command}` ended {code}: {last(said)}): a host it is refused is allowed by the owner, "
                "from the stack's `Hosts:` (preflight lists them); no way round it is found here")
    code, size = machine.vm(BROWSER_SIZE, timeout=120)
    megabytes = int(size.split()[0]) if code == 0 and size.strip()[:1].isdigit() else None
    kept[register.BROWSER] = {"at": now(), "command": command, "seconds": seconds, "megabytes": megabytes}
    print(f"- yes: the journey tool's browser is installed by `{command}` ({seconds} seconds" + (f", {megabytes} MB in its cache" if megabytes is not None else "")
          + ")", file=out)
    return ""


def helpers_used(read, machine, test):
    """The test's text and the text of each file among the tests it uses, however many lie between, read as the gate reads them."""
    builder = builder_()
    among = [path for path in builder.files(machine) if TESTS.search(path)]
    seen, todo = {}, [test]
    while todo:
        path = todo.pop()
        if path in seen:
            continue
        seen[path] = text_of(read, path) or ""
        todo += [other for other, _names in builder.uses_of(path, seen[path], among)]
    return seen


def unit_proven(read, machine, kept, test, out):
    """The trivial unit test read as a unit test by the audit's own reading: '' or why not."""
    found = builder_().integration_tests(read, machine, kept, read, tree(read, machine), [test])
    if test in found:
        return (f"the trivial unit test, {test}, is read as an integration test ({found[test]}): the trivial unit test imports the code and starts nothing; "
                "the product made whole is the trivial integration test's")
    print(f"- yes: {test} is read as a unit test: it imports the code and starts nothing", file=out)
    return ""


def integration_proven(read, machine, kept, given, out):
    """The trivial integration test: `test-one` passes it and fails it with its words turned; the audit's reading takes it for an integration test;
    it, or a helper it uses, names the stack's client and parser. '' or why not."""
    test, old, new = relative(read, read["project"].resolve() / given[0]), given[1], given[2]
    client, parser = client_of(read), parser_of(read)
    command = placed(kept["entries"][TEST_ONE]["value"], test)
    code, said = machine.vm(command, timeout=600)
    if code != 0:
        return f"the trivial integration test, run alone by `{TEST_ONE}` (`{command}`), fails as written: {last(said)}"
    code, said = broken_run(read, machine, test, old, new, command)
    if code == 0:
        return f"the trivial integration test still passes with \"{old}\" turned to \"{new}\": what it asserts is not what it reads of the product's answer"
    found = builder_().integration_tests(read, machine, kept, read, tree(read, machine), [test])
    if test not in found:
        return (f"the build's scripts read {test} as a unit test: it makes the product whole as the register's `start` makes it (it loads the file that "
                "command runs, or what that file makes or serves the product with) and speaks to it with the client. Where it does so already, the "
                "scripts cannot read how this stack reaches its product, and the gate and the audit would err on every row's test: the build stops "
                "here for the owner, and nothing is guessed")
    texts = "\n".join(helpers_used(read, machine, test).values())
    named = lambda pick: any(re.search(r"(?<![\w.@/-])" + re.escape(name) + r"(?![\w-])", texts) for name in pick["names"])   # noqa: E731
    if not named(client):
        return f"neither {test} nor a helper it uses names the stack's integration client ({client['pick']}): a row's own test speaks to the product with it"
    if parser and not named(parser):
        return f"neither {test} nor a helper it uses names the stack's parser ({parser['pick']}): what the product answers is read with it"
    print(f"- yes: {test} goes through the product ({found[test]}) with {client['pick']}" + (f" and {parser['pick']}" if parser else "")
          + f"; run alone by `{TEST_ONE}` it passes, and fails with \"{old}\" turned to \"{new}\"", file=out)
    return ""


def for_the_owner(kept, why):
    """Step 0 stopped on what no builder can put right: kept in the register, and said so."""
    kept[FOR_THE_OWNER] = {"at": now(), "why": why}
    return f"for the owner: {why}"


def journey_proven(read, machine, kept, given, out):
    """The trivial journey: `journey-one` passes it, writes one video and one trace in {out}, the trace's step `step 0: ...` is found and a frame of
    it read (the trace's form of the stack's own version, proven before any journey is written), and it fails with its words turned; and the
    stack's test command still passes with it there. '' or why not; what no builder can put right is the owner's (`for_the_owner`)."""
    test, old, new = relative(read, read["project"].resolve() / given[0]), given[1], given[2]
    value = kept["entries"][JOURNEY_ONE]["value"]
    with tempfile.TemporaryDirectory(prefix="kd-journey-") as folder:
        command = placed(value, test, folder)
        code, said = machine.vm(command, timeout=900)
        if code != 0:
            return f"the trivial journey, run alone by `{JOURNEY_ONE}` (`{command}`), fails as written: {last(said)}"
        videos, traces = journeys.recorded(folder)
        if not videos or not traces:
            return (f"`{JOURNEY_ONE}` run on {test} passes and writes " + ("no video (`.webm`)" if not videos else "no trace (`trace.zip`)") + " under {out}: "
                    "the journey tool's settings record a video and a trace of every test, and the command writes them in {out}")
        try:
            trace = journeys.read_trace(traces[0])
        except ValueError as error:
            return for_the_owner(kept, f"the trace the journey tool wrote cannot be read by the build's scripts ({error}): its form is the tool's own, and "
                                       "this version writes it otherwise than the scripts read it. The build stops here: nothing is guessed")
        marks = [step["title"] for step in trace["steps"] if step["title"].startswith(TRIVIAL_STEP)]
        if not marks:
            return for_the_owner(kept, f"the trace of {test} holds no step named `{TRIVIAL_STEP}: ...` ({len(trace['steps'])} steps read" + (
                f", the first: {trace['steps'][0]['title'][:60]}" if trace["steps"] else "") + "): where the journey names its step so, this version "
                "of the journey tool keeps it otherwise than the scripts read it (a group of another binding than Node's among them), and the build "
                "stops here: nothing is guessed")
        frame = journeys.frame_of(trace, marks[-1])
        if not journeys.is_jpeg(frame):
            return for_the_owner(kept, f"the trace of {test} holds its step `{marks[-1]}` and no picture of the page: this version of "
                                       "the journey tool records no frames the scripts can read, and no row's frame could be cut for the walk. The build "
                                       "stops here: nothing is guessed")
        moment_ = journeys.moment(trace, marks[-1])
    with tempfile.TemporaryDirectory(prefix="kd-journey-") as folder:
        code, said = broken_run(read, machine, test, old, new, placed(value, test, folder), timeout=900)
    if code == 0:
        return f"the trivial journey still passes with \"{old}\" turned to \"{new}\": what it asserts is not what the browser shows"
    tests = command_of(read, "test")
    code, said = machine.vm(tests, timeout=900)
    if code != 0:
        return f"the stack's test command (`{tests}`) fails with the trivial journey there ({last(said)}): the unit runner is told not to run `{kept['entries'][JOURNEYS_AT]['value']}`"
    at = now()
    register.proved(kept, JOURNEY_ONE, at, f"run on {test}, it passed, wrote a video and a trace, and its step `{marks[-1]}` was read with a frame at {moment_} s")
    register.proved(kept, JOURNEYS_AT, at, f"the trivial journey is there, and the stack's test command passes beside it")
    print(f"- yes: {test} runs alone by `{JOURNEY_ONE}`, writes a video and a trace, its step `{marks[-1]}` is read with a frame (at {moment_} s), and it fails "
          f"with \"{old}\" turned to \"{new}\"; `{tests}` passes beside it", file=out)
    return ""


def running_proven(read, machine, kept, test, integration, journey, out, browser=True):
    """Step 0's proofs of the running product's trivial tests, where the stack picks an integration client: [what failed], each run whatever the others
    said (0.1.34: a real build met one fault of the stack at a time); the journey only where the journey tool's browser was installed."""
    if not client_of(read) or not covered_asked(kept):
        return []
    found = [unit_proven(read, machine, kept, relative(read, read["project"].resolve() / test), out), integration_proven(read, machine, kept, integration, out)]
    if journeys_of(read) and browser:
        found.append(journey_proven(read, machine, kept, journey, out))
    return [each for each in found if each]


def step0(read, machine, kept, test, old, new, out, integration=None, journey=None, again=False):
    """The proofs of step 0, each said as it is made. An install that fails stops them, since nothing else can run; past it, every proof is made
    whatever an earlier one said, and all that failed are said together and kept in the register (`step 0 refused`), so that several faults met in
    one run are put right in one go (0.1.34). Any refuses step 0. Nothing is committed here: step 0's commit is the gate's (`builder.py gate`), which
    checks it as it checks a step. Proven again, step 0 keeps the commit it has. Step 0 keeps the mark of the stack's drawing it was proven on and
    the words it was proven with (`stack`, `proved with`, 0.1.36), so that a step after it can prove it again: `again`, at a step's commit
    (`builder.step0_again`), where the mark is kept anew only once that commit is made."""
    proved_with = {"test": [test, old, new], **({"integration": list(integration)} if integration else {}), **({"journey": list(journey)} if journey else {})}
    previous = dict(kept.get("step 0") or {})
    def refuse(found):
        kept[register.REFUSED] = {"at": now(), "said": [each[len(FOR_THE_OWNER) + 2:] if each.startswith(f"{FOR_THE_OWNER}: ") else each for each in found]}
        register.save(read["register"], kept)
        for each in found:
            print(f"- STOPS FOR THE OWNER: {each[len(FOR_THE_OWNER) + 2:]}" if each.startswith(f"{FOR_THE_OWNER}: ") else f"- NO: {each}", file=out)
        if any(each.startswith(f"{FOR_THE_OWNER}: ") for each in found):
            print(f"Step 0 is refused, and no builder can put it right: it is kept in the register (`{FOR_THE_OWNER}`) for the owner, and said by the conductor.",
                  file=out)
        else:
            print("Step 0 is refused: no step is built on it until every proof holds." + (f" {len(found)} proofs failed, each said above." if len(found) > 1 else ""),
                  file=out)
        return 1
    lacking = not_there(read, kept, test, old, new) + running_lacking(read, kept, integration, journey)
    if lacking:
        print("\n".join(f"- NO: {each}" for each in lacking) + "\nStep 0 is refused: no step is built on it until every proof holds. Nothing was run.", file=out)
        return 1
    kept.pop(FOR_THE_OWNER, None)
    wrong = install_held(read, machine, out)
    if wrong and wrong.startswith("the stack's install"):       # nothing past it can run
        return refuse([wrong])
    found = [wrong] if wrong else []
    browser = browser_proven(read, machine, kept, out) if journeys_of(read) and covered_asked(kept) else ""
    found += [browser] if browser else []
    if not wrong:                   # the check passing as it stands comes first: broken, it proves nothing
        found += [each for each in [check_refuses(read, machine, test, old, new, out)] if each]
    found += [each for each in [covered_proven(read, machine, kept, test, out)] if each]
    found += running_proven(read, machine, kept, test, integration, journey, out, browser=not browser)
    gaps = prove_limits(read, machine, kept, out)
    if gaps:
        found.append(f"{len(gaps)} of the stack's limits refused nothing written to break them, and are recorded in the register as gaps of the stack stage: "
                     "where step 0's settings of a tool are wrong, they are put right and step 0 proven again; else no step is built until the stack is drawn again")
    process, wrong = started(read, machine, kept)
    if process is None:
        return refuse([*found, wrong])
    machine.end(process)
    if found:
        return refuse(found)
    kept.pop(register.REFUSED, None)
    command, address = kept["entries"]["start"]["value"], page_at(kept)
    print(f"- yes: started by `{command}`, the product answers at {address}; it is stopped again", file=out)
    at, head = now(), machine.git("rev-parse", "HEAD")
    made = kept.pop(ZERO_COMMIT, None) or {name: (kept.get("step 0") or {}).get(name, "") for name in ("base", "commit")}
    register.proved(kept, "start", at, f"started by it, the product answered at {address}")
    register.proved(kept, "address", at, "the product answered there once started by `start`")
    install, check, test = command_of(read, "install"), command_of(read, "check"), relative(read, read["project"].resolve() / test)
    running = ""
    if client_of(read) and covered_asked(kept):
        running = (f"the trivial integration test `{integration[0]}` goes through the product with {client_of(read)['pick']}"
                   + (f", and the trivial journey `{journey[0]}` leaves a video, a trace and a frame of its step" if journeys_of(read) else "") + "; ")
    kept["step 0"] = {"at": at, "how": f"`{install}` is held to the lockfile; `{check}` passes, and fails when `{test}` is broken; {limits_said(kept)}; {running}"
                      f"the product starts by `{command}` and answers at {address}.", "check": check, "test": test, "head": head[1] if head[0] == 0 else "", **made,
                      **({"integration": integration[0]} if running else {}), **({"journey": journey[0]} if running and journeys_of(read) else {}),
                      "stack": stack_mark(read), "proved with": proved_with}
    if again:           # at a step's commit: step 0 stays as committed, its mark kept anew by that commit
        kept["step 0"] = {**previous, **kept["step 0"], "head": previous.get("head", kept["step 0"]["head"]), "stack": previous.get("stack", "")}
    register.save(read["register"], kept)
    keep_drawn(read, kept)
    print("Step 0 is proven, and the register says so." + ("" if made["commit"] else " Its commit is the gate's to make, after checking it alone in a new folder and looking "
          "through it for a secret: builder.py gate SLICE \"what step 0 holds, in a line\"."), file=out)
    return 0


def made_up(find, turn=0):
    """A value no code could know, of the same form as the one it takes the place of: each letter another letter of the same case, each figure another
    figure, everything else as it was. So a code stays a code and an amount an amount, which a load that checks its columns does not refuse."""
    found = []
    for at, each in enumerate(find):
        by = zlib.crc32(f"{find}\x1f{at}\x1f{turn}".encode("utf-8"))
        if each.isascii() and each.isdigit():
            each = str((int(each) + 1 + by % 9) % 10)
        elif each.isascii() and each.isalpha():
            first = ord("a") if each.islower() else ord("A")
            each = chr(first + (ord(each) - first + 1 + by % 25) % 26)
        found.append(each)
    return "".join(found)


def load_proof(read, machine, kept, find, at, given, out):
    """The load command proven: a made-up file is loaded, with a value in it no code could know, and the product shows that value."""
    refuse = lambda text: (print(f"- NO: {text}\nThe load command is not proven.", file=out), 1)[1]   # noqa: E731
    lacking = missing(kept, "start", "address", "load")
    if lacking:
        return refuse(f"the register does not hold {' and '.join(lacking)}: the builder writes them with the `set` command")
    command, project = kept["entries"]["load"]["value"], read["project"].resolve()
    files = dict(each.split("=", 1) for each in given if "=" in each)
    wanted = re.findall(r"\{([A-Za-z0-9_-]+)\}", command)
    outside = [f"{name}={where}" for name, where in files.items() if project not in (project / where).resolve().parents]
    if outside:
        return refuse(f"{', '.join(outside)} is not a file inside the project: a load is proven on a made-up file a builder wrote here, never on a file of anyone's from outside. "
                      "A made-up file of the project is given in its place")
    absent = [name for name in wanted if name not in files or not (project / files[name]).is_file()]
    if absent or len(files) != len(given) or not at.startswith("/"):
        return refuse(f"the load command is `{command}`: a made-up file is given for each `{{name}}` in it, as NAME=FILE ({', '.join(absent) or 'every name'} has none that is there), "
                      "and the page that shows the value is given as a path, as /ticket/CODE")
    texts = {name: (project / files[name]).read_bytes() for name in wanted}
    if not find.strip() or not any(find.encode("utf-8") in text for text in texts.values()):
        return refuse(f"\"{find}\" is in none of the files given: the value to find is one written in a made-up file, a name or a title, as written there")
    token = next((each for each in (made_up(find, turn) for turn in range(8)) if not any(each.encode("utf-8") in text for text in texts.values())), None)
    if token is None or token == find:
        return refuse(f"no made-up value could be put in place of \"{find}\": it holds no letter and no figure, or every one tried is in the files already. "
                      "A value with letters or figures in it is given to find: free words, a number, an amount or a code")
    at = at.replace(find, token)          # a value that is in the page's path (a link's code) is made up there too
    data = kept["entries"].get("data", {}).get("value", "")
    data = (project / data).resolve() if data else None
    aside = data.with_name(data.name + ".set-aside-for-the-proof") if data and project in data.parents and data.exists() else None
    with tempfile.TemporaryDirectory() as folder:
        made = {}
        for name, text in texts.items():
            made[name] = pathlib.Path(folder) / pathlib.Path(files[name]).name
            made[name].write_bytes(text.replace(find.encode("utf-8"), token.encode("utf-8")))
        process = None
        try:
            if aside:
                shutil.move(str(data), str(aside))
            code, said = machine.vm(re.sub(r"\{([A-Za-z0-9_-]+)\}", lambda name: shlex.quote(made[name.group(1)].as_posix()), command))
            if code != 0:
                return refuse(f"the load command (`{command}`) refused the made-up files: {last(said)}. Where the value put in place of \"{find}\" ({token}: each letter "
                              "another letter, each figure another figure) is what it refused, as a day that is no day any more, another value is given to find: "
                              "free words, a number, an amount or a code")
            process, wrong = started(read, machine, kept)
            if process is None:
                return refuse(wrong)
            answer = machine.ask(page_at(kept, at))
        finally:
            if process is not None:
                machine.end(process)
            if aside:
                shutil.rmtree(data, ignore_errors=True) if data.is_dir() else data.unlink(missing_ok=True)
                shutil.move(str(aside), str(data))
    shown = html.unescape(re.sub(r"<[^>]+>", " ", answer[1])) if answer else ""
    if token not in " ".join(shown.split()):
        return refuse(f"the files were loaded with \"{token}\" where they said \"{find}\", and the page at {at} does not show it"
                      + (f" (it answered {answer[0]})" if answer else " (nothing answered there)") + ": what the command loads is not what the product shows there. "
                      "The command or the page is put right by a builder, or a value that page does show is given to find (an amount, a seat, a name), and it is proven again")
    how = f"a made-up file was loaded with \"{token}\" in place of \"{find}\", and the page at {at} showed it"
    register.proved(kept, "load", now(), how)
    register.save(read["register"], kept)
    print(f"- yes: {how}" + ("; what the product kept before was set aside and is put back" if aside else "; what was loaded for the proof stays in what the product keeps: "
                                                                                                 "made-up, and removed with the rest when the product is made empty"), file=out)
    print("The load command is proven, and the register says so.", file=out)
    return 0


GAP_SUBJECT = "The plan answers a gap: "       # the subject of each commit the plan's planner makes during a build (`planner.py`)
# what such a commit may change: the slice's criteria and the stack's document and drawing too, for a gap of the stack stage (0.1.36)
ANSWERED = re.compile(r"(?:^|/)(?:\d+_answers\.md|\d+_answered\.md|gaps-answered\.md|\d+_questions/.+|\d+_slice\.md|\d+_stack\.md|\d+_stacked\.md)$")


def answered_only(read, machine, kept):
    """Whether the plan differs from the register's mark only by the commits its planner made answering gaps (`GAP_SUBJECT`, each changing the
    answers, their drawing, the questions or `gaps-answered.md` alone): the newest commits that touched the slice's plan are all such, nothing of
    the plan is changed in no commit, and the plan as it stood before the first of them holds the register's mark. Met in the owner's build on 0.1.27:
    the register kept the plan's mark from before an answer, and no command could make it again."""
    inside = relative(read, read["folder"])
    if machine.git("status", "--porcelain", "--", inside)[1].strip():
        return False
    code, said = machine.git("log", "--format=%H %s", "--", inside)
    commits = []
    for line in said.splitlines() if code == 0 else []:
        sha, _, subject = line.partition(" ")
        if not subject.startswith(GAP_SUBJECT):
            break
        names = machine.git("diff-tree", "--no-commit-id", "--name-only", "-r", sha, "--", inside)[1].split()
        if not names or not all(ANSWERED.search(name[len(inside) + 1:] if name.startswith(inside + "/") else name) for name in names):
            return False
        commits.append(sha)
    planning = relative(read, read["planning"])
    for sha in commits:            # the register made again after some of them: the plan before any one of them may hold its mark
        done = subprocess.run(["git", "-C", str(read["project"]), "archive", f"{sha}^", "--", planning], capture_output=True, stdin=subprocess.DEVNULL)
        if done.returncode != 0:
            return False
        with tempfile.TemporaryDirectory() as folder:
            with tarfile.open(fileobj=io.BytesIO(done.stdout)) as archive:
                try:
                    archive.extractall(folder, filter="data")
                except TypeError:          # a Python before 3.12
                    archive.extractall(folder)
            if plan_mark(pathlib.Path(folder) / planning, read["folder"].name) == kept.get("plan"):
                return True
    return False


def row_marks_at(read, commit):
    """{each row of the plan: its mark (`register.row_mark`: its words, its home, where it is shown)} as the plan stood at a commit, read from git:
    the register a build keeps is in no commit, but the plan is. {} where the plan cannot be read there."""
    planning = relative(read, read["planning"])
    done = subprocess.run(["git", "-C", str(read["project"]), "archive", commit, "--", planning], capture_output=True, stdin=subprocess.DEVNULL)
    if done.returncode != 0:
        return {}
    with tempfile.TemporaryDirectory() as folder:
        with tarfile.open(fileobj=io.BytesIO(done.stdout)) as archive:
            try:
                archive.extractall(folder, filter="data")
            except TypeError:          # a Python before 3.12
                archive.extractall(folder)
        try:
            found, wrong = rows(load(str(pathlib.Path(folder) / planning / read["folder"].name)))
        except Exception:         # noqa: BLE001 - a plan of then this copy cannot read: no mark, and the row is taken as changed
            return {}
    return {} if wrong else {row["name"]: register.row_mark({**row, "stamps": []}) for row in found}


def healed(read, machine, kept, out):
    """The register made again where it is stale only by the planner's answers (`answered_only`), without asking the plan's later stages to be current,
    keeping what the build wrote: the register as it stands then. Any other change to the plan is left to refuse as before."""
    if kept is None or not state(read, kept).startswith("stale") or not answered_only(read, machine, kept):
        return kept
    said = io.StringIO()
    if make_again(read, machine, kept, said, checked=False) != 0:
        return kept
    print("- the register is made again: the plan changed only by the answers its planner gave during the build, its later stages carried as drawn", file=out)
    return register.load(read["register"])


def make_again(read, machine, kept, out, checked=True):
    """Inside the VM: the register, what exists and the hand-over made again from the plan as it stands, keeping what the build wrote. With `checked`
    false, the plan's readiness is not asked first: a gap answered mid-build by the plan's planner, its answers drawn again and its later stages
    carried as drawn (`planner.py`)."""
    read = {**read, "proof": bool((kept or {}).get(register.BEFORE_MERGE))}        # a proof's register before the merge: the plan is not drawn yet
    answer, said = check_ready(read, machine) if checked else (YES, "")
    if answer == NO:
        print(f"The register is not made again from a plan that does not hold: {said}", file=out)
        return 1
    texts, said = drawn(read, machine, "HEAD", kept)
    if texts is None:
        print("The register cannot be made from the plan as it stands:\n" + "\n".join(f"- {line}" for line in said), file=out)
        return 1
    data = json.loads(texts[register.NAME])
    arrived = plan_arrived(read, machine, data)
    register.save(read["register"], data)
    for name in ("exists.md", "handover.md"):
        write(read["made"] / name, texts[name])
    keep_shown_words(read)
    keep_journeys(read, data)
    print("\n".join(f"- {line}" for line in [*said, *([arrived] if arrived else [])]), file=out)
    return 0


def plan_arrived(read, machine, data):
    """Before step 0 has its commit, a plan merged again reaches the build's branch as the default branch's own commits, and the branch is then made
    from where they end: the register's `from` follows, where every commit since changed the plan's documents and the project's `.gitignore` and
    nothing else (met on 2026-12-14: a gap of the stack went back, the plan was merged again, and step 0's gate refused the plan's own commits as
    made by hand). Once a step is committed, nothing here moves it."""
    base, head = data.get("from", ""), machine.git("rev-parse", "HEAD")[1].strip()
    if not base or head == base or (data.get("step 0") or {}).get("commit") or data.get("steps") or data.get(register.ZERO_COMMIT):
        return None
    if machine.git("merge-base", "--is-ancestor", base, "HEAD")[0] != 0:
        return None
    plan = relative(read, read["planning"]) + "/"
    code, names = machine.git("diff", "--name-only", base, "HEAD")
    if code != 0 or any(name and name != ".gitignore" and not name.startswith(plan) for name in names.splitlines()):
        return None
    data["from"] = head
    return (f"the build's branch is made from {head[:7]} now: the commits since {base[:7]} changed the plan's documents and nothing else, "
            "so they are the plan merged again, and step 0's commit is made on them")


def onto(read, machine, kept, ref, merged, out):
    """Inside the VM: step 0 put on the commit `ref` names, which holds the plan as it stands now: the plan as merged (`merged`, once its pull request
    is merged: `MERGED`), or as laid again before its merge (`LAID`, a stage of the plan changed during the proof). Step 0's commits are carried onto it
    (`git rebase --onto`), or, before step 0 has its commit, the branch is moved to it keeping what is in no commit (`git reset --keep`); the register's
    `from`, and step 0's base and commit, follow. Where the stack's drawing is not the one step 0 was proven on, step 0 is proven again, its commit kept
    (`step 0 commit`), as a builder's changed `start` does. Then the register is made again from the plan as it stands. 0 or 1."""
    refuse = lambda text: (print(f"- REFUSED: {text}", file=out), 1)[1]   # noqa: E731
    before = (kept or {}).get(register.BEFORE_MERGE)
    if not before:
        return refuse("the register was not made by the stack's proof before the plan's merge: nothing is moved")
    if kept.get("steps"):
        return refuse("a step is opened already, and the proof ends at step 0: nothing is moved")
    code, target = machine.git("rev-parse", "-q", "--verify", f"{ref}^{{commit}}")
    target = target.strip()
    if code != 0 or not target:
        return refuse(f"{ref} names no commit in the VM's copy: it is laid or fetched there first (`steer.py` does it from the user's machine)")
    base, zero = kept.get("from", ""), kept.get("step 0") or {}
    committed = zero.get("commit") or (kept.get(ZERO_COMMIT) or {}).get("commit")
    if committed:
        code, said = machine.git("rebase", "-q", "--onto", target, base)
        if code != 0:
            machine.git("rebase", "--abort")
            return refuse(f"step 0's commit does not go onto {target[:7]} on its own ({last(said)}): the rebase is taken back, the branch is as it was, and "
                          "what stands in the way is looked at by hand")
    else:
        code, said = machine.git("reset", "-q", "--keep", target)
        if code != 0:
            return refuse(f"the branch could not be moved to {target[:7]} keeping what is in no commit ({last(said)}): a file step 0's session changed is "
                          "one the plan's commit changes too. It is looked at by hand")
    head = machine.git("rev-parse", "HEAD")[1].strip()
    kept["from"] = target
    if zero.get("commit"):
        zero.update(base=target, commit=head)
    if (kept.get(ZERO_COMMIT) or {}).get("commit"):
        kept[ZERO_COMMIT] = {"base": target, "commit": head}
    fresh = load(str(read["folder"]))
    mark = stack_mark(fresh)
    said = [f"step 0 is on {target[:7]}, the plan " + ("as merged" if merged else "as it stands on the user's machine, laid again") + (f": its commit is {head[:7]}" if committed else "")]
    if restacked(fresh, kept) and kept.get("step 0"):
        if zero.get("commit"):
            kept[ZERO_COMMIT] = {"base": target, "commit": head}
        kept["step 0"] = None
        said.append("the stack's drawing is not the one step 0 was proven on: step 0 is proven again, its commit kept")
    if merged:
        kept.pop(register.BEFORE_MERGE)
    else:
        before["stack"] = mark
    register.save(fresh["register"], kept)
    print("\n".join(f"- {line}" for line in said), file=out)
    return make_again(fresh, machine, kept, out, checked=True)


COMMANDS = {"next": 2, "start": 2, "state": 2, "register": 2, "set": 4, "unset": 3, "step0": 5, "load": 5, "onto": 3}
STEP0_OPTIONS = ("--integration", "--journey")


def step0_options(words):
    """{`--integration`: (TEST, OLD, NEW), `--journey`: (TEST, OLD, NEW)} of what follows step 0's three words, or None where it is not so written."""
    given = {}
    while words:
        if words[0] not in STEP0_OPTIONS or words[0] in given or len(words) < 4:
            return None
        given[words[0]], words = tuple(words[1:4]), words[4:]
    return given


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in COMMANDS or len(arguments) < COMMANDS[arguments[0]]:
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    proof = command == "start" and "--proof" in arguments      # the stack's proof, before the plan's merge (`steer.py prove`)
    merged_ = command == "onto" and "--merged" in arguments
    arguments = [each for each in arguments if each not in (("--proof",) if command == "start" else ("--merged",) if command == "onto" else ())]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    read = {**load(folder), "proof": proof}
    if command in ("start", "next") and "--kept" in arguments:         # what the owner was asked of and said stays in their folder, each as the check named it
        read["kept by the owner"] = arguments[arguments.index("--kept") + 1:]
    machine = machine or Machine(read["project"])
    place = machine.where()
    if command == "next" and place == "inside" and not read["register"].is_file():
        print(f"- REFUSED: {OUTSIDE_ONLY}", file=out)
        return 1
    if command in OUTSIDE and place == "inside":
        print(f"- REFUSED: {OUTSIDE_ONLY}", file=out)
        return 1
    if command in INSIDE and place != "inside":
        print(f"- REFUSED: {INSIDE_ONLY}", file=out)
        return 1
    if command in INSIDE:
        machine.environ = {**machine.environ, REGISTER_AT: str(read["register"])}
        back = put_back(read)
        if back:
            print(f"- {back} had been left broken by a proof that was stopped: it is put back as it was", file=out)
        say_taken_away(read, out)
    kept, unreadable, unasked = None, None, None
    try:
        kept = kept_register(read, machine)
    except register.Unreadable as error:
        unreadable = str(error)
    except Unasked as error:
        unasked = str(error)
    if command == "state":
        if unasked:
            print(f"not known: the VM could not be asked for the register ({unasked}): it is asked again once the VM answers", file=out)
            return 1
        print("stale: the register cannot be read, and is made again by the `register` command, inside the VM" if unreadable else state(read, kept), file=out)
        return 0
    if command == "register" and unreadable:
        aside = register.set_aside(read["register"])
        print(f"- the register that was there could not be read, and is set aside as {relative(read, aside)}: {unreadable}", file=out)
        return make_again(read, machine, None, out)
    if unreadable:
        print(unreadable, file=out)
        return 1
    if command == "start":
        return start(read, machine, kept, unasked, out)
    if command == "next":
        if kept is not None:
            left(read, kept, out)
            return 0
        found = checks(read, machine)
        print(f"The checks before the build of {plan_.title(read)}:", file=out)
        say_checks(found, out)
        if any(answer == NO for _name, answer, _said in found):
            print(f"\n{tally(found)}. The build does not start until each says yes.", file=out)
        elif unasked:
            print(f"\n{tally(found)}. Whether a build of this slice is already started could not be asked of the VM ({unasked}): it is asked again once the VM answers.", file=out)
        else:
            print(f"\n{tally(found)}. The build can start: the `start` command asks them again and makes the branch, the register, what exists and the hand-over, "
                  "in the VM's copy of the project.", file=out)
        return 0
    if kept is None:
        print(f"the build of {read['folder'].name} has not started: there is no register yet. The `start` command makes it, on the user's own machine, once every check says yes", file=out)
        return 1
    if command == "register":
        return make_again(read, machine, kept, out, checked=not answered_only(read, machine, kept))
    if command == "onto":
        return onto(read, machine, kept, arguments[2], merged_, out)
    kept = healed(read, machine, kept, out)
    if state(read, kept).startswith("stale"):
        print("the plan changed after the register was made: the register is made again first, with the `register` command, and what the build wrote in it is kept", file=out)
        return 1
    if command == "set":
        return set_entry(read, kept, arguments[2], " ".join(arguments[3:]), out)
    if command == "unset":
        return unset_entry(read, kept, arguments[2], out)
    if command == "step0":
        given = step0_options(arguments[5:])
        if given is None:
            print(__doc__, file=out)
            return 2
        with settings_given(machine, kept):
            return step0(read, machine, kept, arguments[2], arguments[3], arguments[4], out, given.get("--integration"), given.get("--journey"))
    with settings_given(machine, kept):
        return load_proof(read, machine, kept, arguments[2], arguments[3], arguments[4:], out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
