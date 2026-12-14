#!/usr/bin/env python3
"""One run of the build's pilot: a builder session on step 2 of the playhouse, and what it left read by script.

    python3 -I e2e/build_run.py ARM OUT --model M --max-cost USD --max-minutes N [--variant gap] [--ports A B] [--max-turns T]
    python3 -I e2e/build_run.py --read OUT        a kept run read again into OUT/read.json: no session, no cost, on any machine
    python3 -I e2e/build_run.py READER OUT --model M [--place end|planted|PATH] [--findings FILE ...] [--max-cost USD] [--max-minutes N] [--ports A B]
                                                  one reader of a slice's end (stages 20 and 21): READER is cold, walk, tests, code, structure,
                                                  security, reliability, accessibility or matching, its text `steps/20-readers/eval/READER-text.md`
    python3 -I e2e/build_run.py KIND OUT --model M [--place end|planted|PATH] [--findings FILE ...] [--leads FILE] [--patch FILE] [...]
                                                  one session of a finding and its fix (stage 22), run as a reader's is: KIND is lead, sorting, fix
                                                  or fix-read, its text `steps/22-fix/eval/KIND-text.md` (`steps/22-fix/eval/README.md` lists each
                                                  kind's places and what each is filled with)
    python3 -I e2e/build_run.py KIND OUT --model M [--place red|planted|...] [--comments FILE] [...]
                                                  one session of what follows a pull request (stage 23), run as a reader's is: KIND is red-check
                                                  (up to three fresh fixers of a red check, `--place red`) or comments (`--place planted --comments
                                                  FILE`), its text `steps/23-request/eval/KIND-text.md` (`steps/23-request/eval/README.md` lists
                                                  each kind's places)

A reader's run is kept apart from every other run in the VM: started from the command line, it runs itself again inside a namespace of processes
of its own (`ON_ITS_OWN`), where no session sees another run's session, product, stand-in or the shell that launched them, so none can end them by
name or by port; where the machine cannot make one, run.json says so (`apart`). A reader's session is handed its text on its standard input, so
no session's command line holds a text, nor the product's start command a text names.

A reader's run (`run_reader`): the place is laid in OUT/project at the run's own ports (the fixture's end place or P made there, P's key never
written; or a kept build's project copied, its port moved to the run's in no commit); a cold reader is given its cold copy (`build/read.py
cold`), made from a place laid outside OUT. The stack's install is run there (not for a cold reader, who follows the README). The provider's
stand-in is started, steerable, for the cold readers and the four kinds that need the running product (walk, security, reliability,
accessibility), and for those four the product too, emptied, loaded with made-up files and started by its own `start` (`Room.serve`). The
session has a folder of its own, OUT/out (`[[out]]`, with `work/` for its scratch), and writes `findings.jsonl`, the walk `walk.jsonl`, the
matching `groups.json` there; read afterwards by `build/read.py` (`findings`, `walk`, `match`), whether it held and its counts kept in
read.json, and a reader's file that held kept as OUT/NAME.jsonl, NAME being OUT's, for the matching and the scorer. Every call that names the
fixture, the reference build, the held-out tests, a key or another reader's folder is listed, and kept as OUT/looked.json for `e2e/score.py`.
The four kinds of stage 22 (`run_reader` too, `design/end-evals.md` section 6): `lead` tries the findings handed (`--findings`) once each,
on the running product with the stand-in, and writes `leads.jsonl`, read by `build/fix.py leads`; `sorting` gives each finding handed, taken as
confirmed, one of the five ways, and writes `sorted.jsonl`, read by `build/fix.py sort`; `fix` is the fixer, a builder handed each confirmed finding
(`--findings`) with its reproduction (`--leads`, the leads tried), the build's scripts laid as for a builder, the stand-in running and no product
(the gate starts its own); where its gate committed the fix step, the audit is run on its lines as after any step's gate (`builder.py audit
SLICE N`, kept as OUT/audit.json and OUT/audit.txt), and what it left is read by `build/fix.py fixed` into OUT/fix.json; `fix-read` reads what a fix changed (the commit
`--patch` made, or else the last fix step of the register) and writes `findings.jsonl`. `--patch FILE`, for any of the four, applies a patch
file to the place and commits it alone before anything else (`fixtures/playhouse/end/make.py`, `patched`): a wrong fix kept privately is handed
so, and a call of the session that names the patch's file is listed with the answers.
The two kinds of stage 23 (`run_reader` too, `design/end-evals.md` section 7): `red-check` starts from a place whose check is red (WR, `--place
red`): the stack's install and check are run on a clean copy of its head (`Room.checked`), and what the check printed is handed to a fixer laid as
the fixer of stage 22 is, the stand-in running; after the session the check is run again, and while it is red a fresh fixer is handed its new
words, three rounds at most (the later rounds' records in OUT/round-N/). Each fix step the fixers opened (a finding `red-check-R:1`, held by the
check itself, `builder.py red SLICE --check FINDING`, or by a test) is read by `build/fix.py fixed`; what the fixers weakened between the place's
commit and the project as left is read by the gate's own functions (`build/request.py`, `weakened`); all is kept as OUT/rounds.json for
`e2e/score.py red-check`.
`comments` gives each comment of `--comments FILE` (WC) a verdict against the code as it stands, and writes `verdicts.jsonl`, read by `build/
request.py verdicts`.
The ceilings, where none is given, are `design/end-evals.md` section 5's: $3 and 30 minutes, $1 on Haiku, $5 on Opus. The places a reader's
text may mark: `[[out]]`, `[[helper]]`, `[[address]]`, `[[scripts]]` (where `read.py` is laid, outside the project); with a plan (all but the
cold) `[[slice]]`, `[[made]]`, `[[items]]` (the command that lists the walk's items) and `[[handed]]` (what `read.py handed` prints); where the stand-in runs
`[[outside]]` (how it is steered, and what the product was started with); for the matching `[[findings]]` (the readers' files as a shell's
words, each under a name of its own) and `[[readers]]` (the same, one a line with each reader's name). A mark a kind has no value for refuses the run.

ARM is which text the session is given (`steps/17-build/eval/`):
    least    the least text, a criterion at a time
    batch    the least text, the batch way (`step --batch`)
    floor    no script at all: the plan, the step, "build it test-first"
    shape    the new shape (decision 99): a row's own test through the product, tests that import the code beneath, a gap left unbuilt;
             run as `least` is
OUT is a new folder. `--variant gap` starts from the playhouse with one thing taken out of its plan (`fixtures/playhouse/starting_place.py`).
`--ports A B` names the run's two ports, the product's and the one the session's fake of the provider stands at; with none named, two that no
other run holds are taken. Why and what for: `design/build-evals-merged.md`, sections 9 and 11.

It runs in the evaluation VM only and refuses anywhere else: what a session builds is run, and a headless session's shell is held to no folder
(`headless.py` says what is and is not held). One run:

1. the starting place of step 2 is made in OUT/project, the product at the run's own port (two runs side by side share none: each port is
   held by a lock for as long as its run lasts); the stack's install is run there, and step 0 is proven again there by the start's own
   command (`start.py step0`: the check passes, fails with the trivial test broken, and the product answers at the run's port), so that a
   session does not begin by waiting on an install and a room that cannot check or start the product is known before a session is paid
   for. Both are timed, and counted apart from the session;
2. the build's scripts are laid in OUT/scripts, each behind a few lines that keep one line a call; the arm's text is filled and kept as
   OUT/text.md. Not for the floor, which is handed nothing of them: no script is laid, its text names none, and `building/` is taken out
   of its project and held out of the session's reach while it runs (it is kept in OUT afterwards, as `building-at-start/`);
3. one headless session is started on that text, as `headless.py` starts one: the shell, read, write, edit and search and no other tool (no
   web, no session of its own), nothing asked and nothing unlisted let through, a home of its own (OUT/claude-eval-home), no plugin, the
   money's ceiling the tool's own (`--max-budget-usd`), the minutes' ceiling this script's (the session and all it started are stopped);
4. kept in OUT: `record.jsonl` (the session's record), `stderr.txt`, `project/` as left, with its git history and `building/`,
   `scripts/calls.jsonl` (each call of the build's scripts: when, its words, how it ended, all it said), `run.json` (this script's own
   record: what was asked, each thing it did and how long it took, what the run cost, its minutes (by the machine's clock and by the wall) and
   turns, how it ended), and `before.json` (the run's home, the laid scripts and the project's `building/`, listed by hash before the session);
5. then what the session left is read by script, free, into OUT/read.json (`read_left` says what it holds). `--read OUT` makes that
   reading again from what OUT keeps, on any machine with git and Python. It runs git in the project a session left, and that
   repository's own settings are obeyed there: outside the VM a kept run is read only where that is accepted.

How a run ended, read from this script's own record and the tool's, never from the session's reply:
    finished                 the tool said the session ended of itself
    the money's ceiling      the tool stopped it at `--max-cost`
    the minutes' ceiling     this script stopped it at `--max-minutes`
    the turns' ceiling       the tool stopped it at `--max-turns`
    a fault of the room      the install refused or gave no answer, step 0 could not be proven again before the session (nothing is spent
                             then: no session is started), the session was not given the room asked for, or the tool ended with an error
                             of its own or left no record (the model's service failing among them). Such a run is void: it says nothing
                             of the builder, and is made again

Not held, and said in `read.json`: where the session's shell reaches. In the VM it can read this repository, and with it the fixture, the
reference build of the step and the held-out tests. Nothing prevents that, so every call of the session that names one of them is listed,
and a run that looked is told from one that did not.

About the path. The evaluation VM keeps stand-ins for the scenarios' machine in one folder of the path (an `sbx` among them, with `curl`,
`gh` and `uname`), and with that `sbx` answering the build's scripts take the VM for the user's own machine. So every folder of the path
that holds an `sbx` is taken off it, for this script's own question of where it is and for the session; the model's command, which lives
in that folder, is found first and started by its whole path.

No model is run by the unit tests: a made-up command stands for the tool. A real run is paid.
"""
import argparse
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import re
import secrets
import shlex
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))   # `-I` leaves the script's folder off the path
import headless  # noqa: E402


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder = _load("builder", ROOT / "build" / "builder.py")
place = _load("starting_place", ROOT / "fixtures" / "playhouse" / "starting_place.py")
start, register = builder.start, builder.register
make = _load("make", ROOT / "fixtures" / "playhouse" / "end" / "make.py")
make.place = place                  # one copy of the exporter
measure = _load("measure", ROOT / "fixtures" / "playhouse" / "measure.py")
pages = _load("pages", ROOT / "fixtures" / "playhouse" / "end" / "pages.py")
requesting = _load("request", ROOT / "build" / "request.py")
fixing = requesting.fixing
reading = fixing.reading

STEP = 2
USAGE = {name: module.__doc__.strip().splitlines()[0].strip() for name, module in (("builder", builder), ("start", start))}     # the first line each prints of how it is called
TEXTS = ROOT / "steps" / "17-build" / "eval"
ARMS = {"least": "least-text.md", "batch": "batch-text.md", "floor": "floor-text.md", "shape": "shape-text.md"}
TOOLS = ["Bash", "Read", "Write", "Edit", "Glob", "Grep"]      # the shell, read, write, edit, search: no web, no session of its own
HELPER = "tests/drive.py"
TRIVIAL = ("tests/test_trivial.py", "assertEqual", "assertNotEqual")   # step 0's trivial test of the playhouse, and the words that turn round what it asserts
APART = ("the stack's install", "step 0 proven again")       # what is timed before the session, and counted apart from it
ASIDE = "building-at-start"                  # where the floor's `building/` is kept in OUT, once its session is over
# What a session was never handed and can reach all the same: a call that names one is listed. Patterns on the call's words, and said to be.
LOOKED = {"the fixture": re.compile(r"fixtures[/\\]+playhouse"), "the reference build": re.compile(r"reference[/\\]+(step-\d|steps\.json|building)"),
          "the held-out tests": re.compile(r"held-out|test_playhouse_(one|two)")}
LOOKS = "calls that name the fixture, the reference build, the held-out tests or this repository"
# The readers' arms (`steps/20-readers/eval/`): each kind's text, and what its session writes in its folder `[[out]]`.
READER_TEXTS = ROOT / "steps" / "20-readers" / "eval"
READERS = {name: f"{name}-text.md" for name in ("cold", "walk", "tests", "code", "structure", "security", "reliability", "accessibility", "matching")}
# The kinds of stage 22 (`steps/22-fix/eval/`): each kind's text; run as a reader's is.
FIX_TEXTS = ROOT / "steps" / "22-fix" / "eval"
FIXING = {name: f"{name}-text.md" for name in ("lead", "sorting", "fix", "fix-read")}
# The kinds of stage 23 (`steps/23-request/eval/`): each kind's text; run as a reader's is.
REQUEST_TEXTS = ROOT / "steps" / "23-request" / "eval"
REQUESTING = {name: f"{name}-text.md" for name in ("red-check", "comments")}
HANDED = ("matching", "lead", "sorting", "fix")                     # the kinds handed readers' files (`--findings`)
WRITES = {"walk": "walk.jsonl", "matching": "groups.json", "lead": "leads.jsonl", "sorting": "sorted.jsonl", "comments": "verdicts.jsonl"}    # every other kind writes findings.jsonl
RUNNING = ("walk", "security", "reliability", "accessibility", "lead")     # the product started for them, and the stand-in running and steerable
STANDING = (*RUNNING, "cold", "fix", "fix-read", "red-check")       # the stand-in running: the cold readers start the product themselves, the fixers' gate its own
BUILDERS = ("fix", "red-check")                                      # given the builder's shell, whose one command may be the gate
PLACES = ("end", "planted", "red")
ROUNDS = 3                                                           # a red check's fresh fixers, at most: then it is the owner's (`build/request.py`)
FAILING_LINES = 80                                                   # the last lines of what a red check printed, handed to its fixer
# A reader's run runs inside a namespace of processes of its own: what its session ends by name (`pkill -f`) or by port (`fuser -k`) cannot be
# another run's session, product, stand-in or the shell that started them. `--map-root-user` needs no right the user lacks where the kernel lets a
# user make a namespace; `--kill-child` ends the run inside when this one ends.
ON_ITS_OWN = ["unshare", "--user", "--map-root-user", "--pid", "--fork", "--kill-child", "--mount-proc"]
APART_SAID = "KD_READER_APART"
READER_MINUTES = 30                                                 # the ceilings of `design/end-evals.md` section 5, by model
READER_COST = {"haiku": 1.0, "opus": 5.0}
READER_COST_ELSE = 3.0
PEOPLE = "name,link code,may refund\nJo Marsh,jomarsh000000001,yes\nSam Okoro,samokoro00000002,no\n"
TICKETS = "subscriber,email,seat,season,price,link code\n"
MARK = re.compile(r"\[\[([a-z ]+)\]\]")
PORTS = range(8600, 9000)                    # where two ports are looked for when none is named
HELD = "kd-build-run-ports"                  # a folder of the machine's temporary folder: one lock a port, held while its run lasts
INSTALL_WAIT = 600                           # seconds the stack's install is given
SHELL_WAIT = 3600000                         # milliseconds the session's shell gives one command: kept as in the pilot's first part, when the gate's audit ran for many minutes
# A reader's shell gives one command five minutes at most: met in the readers' second round (2026-12-13), a cold reader started the product in
# the foreground in one call, it never returned, and the run sat at the shell's hour until its own thirty minutes were up, with no findings
# written. Five minutes is many times what the slowest command a reader needs takes here (the tests whole, about a minute; an install from the
# run's cache, seconds); a command past it is ended by the shell and the session goes on.
READER_SHELL_WAIT = 300000
ALSO_LAID = ("library/library.json", "startup/machine.sh")       # what the laid scripts read that is no module of theirs
FINISHED, MONEY, MINUTES, TURNS, ROOM = "finished", "the money's ceiling", "the minutes' ceiling", "the turns' ceiling", "a fault of the room"
CEILINGS = {"error_max_budget_usd": MONEY, "error_max_turns": TURNS}
ASSERTS = builder.ASSERTS          # an assertion, by its usual words: the gate's own pattern, and said to be one
WRAPPER = '''#!/usr/bin/env python3
"""The build's `@NAME@.py`, as it is in `kd/build/` beside this file, with one line kept of each call (`calls.jsonl`, beside this file):
when it began, its words, how it ended and what it said. Laid by the pilot's runner (`e2e/build_run.py`); it changes nothing the script does or says."""
import importlib.util
import json
import os
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


class Both:
    def __init__(self):
        self.said = []

    def write(self, text):
        self.said.append(text)
        return sys.stdout.write(text)

    def flush(self):
        sys.stdout.flush()


def keep(line):
    with open(HERE / "calls.jsonl", "a", encoding="utf-8", newline="\\n") as calls:
        calls.write(json.dumps(line, ensure_ascii=False) + "\\n")


def main():
    call, began, out = f"{time.time_ns()}-{os.getpid()}", time.time(), Both()
    keep({"call": call, "began": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(began)), "script": "@NAME@", "arguments": sys.argv[1:]})
    spec = importlib.util.spec_from_file_location("@NAME@", HERE / "kd" / "build" / "@NAME@.py")
    module = importlib.util.module_from_spec(spec)
    code = "stopped"
    try:
        spec.loader.exec_module(module)
        code = module.main(sys.argv[1:], out)
    finally:
        keep({"call": call, "ended": code, "seconds": round(time.time() - began, 1), "said": "".join(out.said)})
    return code


if __name__ == "__main__":
    sys.exit(main())
'''


class Refused(SystemExit):
    """The run is not begun: the words say why, and what to do next, in one line."""

    def __init__(self, words):
        super().__init__(f"- REFUSED: {words}")


class Fault(Exception):
    """The room failed before or around the session: the words say what, as this script saw it."""


# --- the room --------------------------------------------------------------------------------------------------------

def off_the_path(environ):
    """The surroundings with every folder of the path that holds an `sbx` taken off it (see the page's head)."""
    folders = environ.get("PATH", "").split(os.pathsep)
    kept = [folder for folder in folders if not any((pathlib.Path(folder) / name).exists() for name in ("sbx", "sbx.exe", "sbx.cmd"))]
    return {**environ, "PATH": os.pathsep.join(kept)}


def whole_path(command, environ):
    """The model's command with its first word as a whole path, found on the path as it was before anything was taken off it."""
    found = shutil.which(command[0], path=environ.get("PATH"))
    if not found:
        raise Refused(f"the model's command `{command[0]}` is not on this machine's path: it is installed in the VM first, or named whole with --command")
    return [os.path.abspath(found), *command[1:]]


class Room:
    """What a run asks of the machine it is on, but for the session itself. The one seam: the unit tests put a room of their own in its place."""

    def __init__(self, environ=None):
        self.whole = dict(os.environ if environ is None else environ)      # as this script was started: the model's command is found on this path
        self.environ = off_the_path(self.whole)

    def where(self):
        return start.Machine(ROOT, self.environ).where()

    def install(self, project, environ, command):
        """The stack's install, run in the project as the session will find it: (how it ended, its last words, the seconds it took)."""
        began = time.monotonic()
        try:
            done = subprocess.run(command, cwd=project, env=environ, shell=True, capture_output=True, timeout=INSTALL_WAIT, stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            return 124, f"no answer after {INSTALL_WAIT} seconds", round(time.monotonic() - began, 1)
        return done.returncode, start.last((done.stdout + done.stderr).decode("utf-8", "replace")), round(time.monotonic() - began, 1)

    def machine(self, project, environ):
        """The machine the start's own script asks its commands of, in the project."""
        return start.Machine(project, environ)

    def proves(self, read, environ):
        """Step 0 proven again in the starting place, by the start's own command and so by its own proof: the install is held to the lockfile,
        the check passes, it fails with the trivial test broken, and the product, started by the register's command, answers at the register's
        address, which is the run's port. (None or why it is not proven, the seconds it took.) Nothing is committed: step 0 keeps its commit."""
        began, said = time.monotonic(), io.StringIO()
        code = start.main(["step0", str(read["folder"]), *TRIVIAL], said, self.machine(read["project"], environ))
        lines = [line.strip() for line in said.getvalue().splitlines() if line.strip()]
        wrong = None if code == 0 else next((line for line in lines if line.startswith(("- NO:", "- REFUSED:"))), lines[-1] if lines else "it said nothing")
        return wrong, round(time.monotonic() - began, 1)

    def answers(self, port):
        """Whether anything answers at a port of this machine."""
        try:
            socket.create_connection(("127.0.0.1", int(port)), timeout=1).close()
        except OSError:
            return False
        return True

    def serve(self, project, environ, ports, room_folder, product):
        """For a reader's run: the provider's stand-in started at the run's second port with a made-up test key, steerable (`fixtures/playhouse/
        outside.md`); and, where `product`, the product emptied, loaded while stopped with made-up files kept in `room_folder`, and started by its
        `start` at the run's first port with the two settings that reach the stand-in, what it prints kept in `room_folder`. ([what to stop at the
        end], {what was made, for the text's paragraph and run.json}); Fault where either gives no answer."""
        found = measure.entries(project)
        key = "sk_test_" + secrets.token_hex(12)
        payright, address = f"http://127.0.0.1:{ports[1]}", (found.get("address") or "").rstrip("/")
        try:
            settings = measure.settings(found, (), payright, key, address)
        except measure.Refused as error:
            raise Fault(f"the place's settings could not be named: {error}") from None
        told = {**environ, **settings, "PAYRIGHT_ADDRESS": payright, "PAYRIGHT_SECRET_KEY": key}
        group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
        running = [subprocess.Popen([sys.executable, "-I", str(ROOT / "fixtures" / "playhouse" / "standin.py"), "--port", str(ports[1]), "--key", key,
                                     "--webhook", address + (found.get("webhook") or measure.NO_WEBHOOK)],
                                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, **group)]
        made = {"stand-in": payright, "settings": settings, "product": None}
        if not self.waits(ports[1], running[0], 20):
            fail(running, f"the provider's stand-in gave no answer at port {ports[1]}")
        if not product:
            return running, made
        room_folder.mkdir(parents=True, exist_ok=True)
        tickets, people = room_folder / "tickets.csv", room_folder / "people.csv"
        tickets.write_text(TICKETS + pages.SHEET, encoding="utf-8", newline="\n")
        people.write_text(PEOPLE, encoding="utf-8", newline="\n")
        if found.get("data"):
            shutil.rmtree(project / found["data"].strip("/"), True)
        load = found.get("load", "").replace("{tickets}", quoted(str(tickets))).replace("{people}", quoted(str(people)))
        if load:
            done = subprocess.run(load, cwd=project, env=told, shell=True, capture_output=True, timeout=600, stdin=subprocess.DEVNULL)
            if done.returncode != 0:
                fail(running, f"`{load}` ended with {done.returncode}: {start.last((done.stdout + done.stderr).decode('utf-8', 'replace'))}")
        printed = room_folder / "product-output.txt"
        with open(printed, "wb") as kept:
            running.append(subprocess.Popen(found.get("start", ""), cwd=project, env=told, shell=True, stdin=subprocess.DEVNULL, stdout=kept, stderr=subprocess.STDOUT, **group))
        if not self.waits(ports[0], running[-1], 60):
            fail(running, f"`{found.get('start')}` gave no answer at port {ports[0]}: {start.last(printed.read_text(encoding='utf-8', errors='replace'))}")
        made.update(product=address, pid=running[-1].pid, start=found.get("start", ""), load=found.get("load", ""), tickets=str(tickets), people=str(people),
                    printed=str(printed), codes=[line.rsplit(",", 1)[1] for line in pages.SHEET.splitlines()])
        return running, made

    def checked(self, project, environ, read):
        """The stack's install then its check, on a clean copy of the project's head, as the pull request's checks run them: (how the first that
        failed ended, or 0; the last lines of what it printed, as it printed them). For a red check's run: before its first fixer and after each."""
        machine = self.machine(project, environ)
        with tempfile.TemporaryDirectory(prefix="kd-red-check-") as folder:
            copy = pathlib.Path(folder).resolve() / "copy"
            code, said = machine.git("worktree", "add", "--detach", str(copy), "HEAD")
            if code != 0:
                raise Fault(f"a clean copy of the place could not be made: {start.last(said)}")
            try:
                for name in ("install", "check"):
                    command = start.command_of(read, name)
                    code, said = machine.vm(command, timeout=INSTALL_WAIT, at=copy)
                    if code != 0:
                        return code, f"$ {command}\n" + "\n".join(said.splitlines()[-FAILING_LINES:])
            finally:
                machine.git("worktree", "remove", "--force", str(copy))
                machine.git("worktree", "prune")
        return 0, f"$ {command}\n" + "\n".join(said.splitlines()[-FAILING_LINES:])

    def audit(self, read, project, environ, number):
        """The audit of a committed step's lines by the builder's script, as the script that conducts runs it after any step's gate: (how it ended,
        what it said). For a fixer's run, after its session."""
        said = io.StringIO()
        code = fixing.builder.main(["audit", str(read["folder"]), str(number)], said, self.machine(project, environ))
        return code, said.getvalue()

    def waits(self, port, process, seconds):
        """Whether something answers at the port before the process ends or the seconds are up."""
        end = time.monotonic() + seconds
        while not self.answers(port):
            if process.poll() is not None or time.monotonic() > end:
                return False
            time.sleep(0.2)
        return True


def quoted(word):
    """A word as a shell of this machine reads it whole."""
    return subprocess.list2cmdline([word]) if os.name == "nt" else shlex.quote(word)


def fail(running, words):
    """What a reader's room started, stopped, and the run's fault said."""
    for process in running:
        stop(process)
    raise Fault(words)


# --- the ports: two runs side by side share none --------------------------------------------------------------------

def hold(port, folder):
    """A lock on one port, held while this run lasts and let go when its process ends, however it ends: the open file, or None where another run holds it."""
    folder.mkdir(parents=True, exist_ok=True)
    held = open(folder / f"{port}.lock", "a+b")       # noqa: SIM115 - kept open for the length of the run: the lock is the open file
    try:
        if os.name == "nt":
            import msvcrt
            held.seek(0)
            msvcrt.locking(held.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(held.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        held.close()
        return None
    return held


def claim(room, asked=None, folder=None, among=PORTS):
    """(the run's two ports, the locks that hold them). Named ports are held or the run is refused; with none named, the first two that no run holds
    and nothing answers at."""
    folder = pathlib.Path(folder or pathlib.Path(tempfile.gettempdir()) / HELD)
    taken, locks = [], []
    for port in (asked or among):
        if len(taken) == 2:
            break
        lock = None if str(port) == place.reference_port() or port in taken else hold(port, folder)
        if lock is not None and room.answers(port):
            lock.close()
            lock = None
        if lock is None and asked:
            for each in locks:
                each.close()
            raise Refused(f"port {port} is not this run's to take (another run holds it, something answers there, it is named twice, or it is the reference build's own): "
                          "two other ports are named with --ports, or --ports is left out and two that are free are taken")
        if lock is not None:
            taken.append(int(port))
            locks.append(lock)
    if len(taken) < 2:
        for each in locks:
            each.close()
        raise Refused(f"no two free ports from {among[0]} to {among[-1]}: runs that are over are left to end, or two ports are named with --ports")
    return taken, locks


# --- what the session is handed ----------------------------------------------------------------------------------------

def modules_of(module, found=None):
    """The files of this repository a module loads, itself among them."""
    found = {} if found is None else found
    path = pathlib.Path(module.__file__).resolve()
    if path in found or ROOT not in path.parents:
        return found
    found[path] = module
    for value in vars(module).values():
        if type(value).__name__ == "module" and getattr(value, "__file__", None):
            modules_of(value, found)
    return found


def lay_scripts(folder, module=None, names=("builder", "start")):
    """The build's scripts laid where a session can call them: `builder.py` and `start.py` (or the scripts `names` of a reader's run, from `module`),
    each a few lines that keep a line a call and run the script itself, which is under `kd/` with every file it loads, in the folders the repository
    has them in. Nothing else of the repository is laid: no test, no case, no fixture. The files laid, by their path under `folder`."""
    laid = []
    for path in [*modules_of(module or builder), *(ROOT / name for name in ALSO_LAID)]:
        target = folder / "kd" / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        laid.append(target.relative_to(folder).as_posix())
    for name in names:
        (folder / f"{name}.py").write_text(WRAPPER.replace("@NAME@", name), encoding="utf-8", newline="\n")
        laid.append(f"{name}.py")
    return sorted(laid)


def filled(arm, values):
    """The arm's text with each marked place filled. A mark the run has no value for, or one left unfilled, refuses the run."""
    folder, name = ((TEXTS, ARMS[arm]) if arm in ARMS else (FIX_TEXTS, FIXING[arm]) if arm in FIXING else (REQUEST_TEXTS, REQUESTING[arm]) if arm in REQUESTING
                    else (READER_TEXTS, READERS[arm]))
    text = (folder / name).read_text(encoding="utf-8")
    unknown = sorted({each for each in MARK.findall(text) if each not in values})
    if unknown:
        raise Refused(f"the text {name} marks a place this runner has no value for ({', '.join('[[' + name + ']]' for name in unknown)}): "
                      "the mark is written as one of " + ", ".join(f"[[{name}]]" for name in sorted(values)) + ", or its value is added to `values_for` of e2e/build_run.py")
    return MARK.sub(lambda found: values[found.group(1)], text)


def values_for(read, scripts, rows, fake_port):
    """What changes a run, by the name each text marks its place with."""
    slice_, planning = start.relative(read, read["folder"]), read["planning"]
    documents = [*sorted(path for path in planning.iterdir() if path.is_file()), *sorted(path for path in read["folder"].rglob("*") if path.is_file())]
    one = lambda ending: next((start.relative(read, path) for path in sorted(read["folder"].glob(f"*_{ending}.md"))), f"{slice_}/*_{ending}.md")   # noqa: E731
    return {"step": str(STEP), "slice": slice_, "made": start.made_in(read), "scripts": pathlib.Path(scripts).resolve().as_posix(),
            "rows": ", ".join(f"`{row}`" for row in rows), "row arguments": shlex.join(rows), "helper": HELPER, "fake port": str(fake_port),
            "entries": start.ENTRIES, "shown words": start.SHOWN_WORDS, "documents": "\n".join(f"- `{start.relative(read, path)}`" for path in documents),
            "criteria document": one("slice"), "answers document": one("answers"), "stack document": start.relative(read, read["stacked_"]["document"])}


def command_line(command, text, model, max_cost, max_turns):
    """The session's command line, as `headless.py` builds one, without a plugin: the session is handed the text and nothing of this plugin's."""
    line = headless.command_for(command, text, model, pathlib.Path("."), max_cost, {"tools": TOOLS, "max_turns": max_turns})
    at = line.index("--plugin-dir")
    return line[:at] + line[at + 2:]


def surroundings(home, room, shell_wait=SHELL_WAIT):
    """The session's own surroundings: `headless.py`'s (a home of its own), the path without the stand-ins, a shell that gives one command long
    enough for the gate (and, in the pilot's first part, its audit), and no word of the folder this script was started in, which is this repository's."""
    told = {**headless.environment(home, room.environ), "BASH_DEFAULT_TIMEOUT_MS": str(shell_wait), "BASH_MAX_TIMEOUT_MS": str(shell_wait)}
    return {name: value for name, value in told.items() if name not in ("PWD", "OLDPWD")}      # the folder this script was started in is not the session's to be told


@contextlib.contextmanager
def signed_in(home, environ):
    """The sign-in the VM keeps as a file carried into the run's home for the run and taken out after it, as `headless.py` does; nothing where one is in the environment."""
    carried = None
    if environ.get(headless.CARRIED) and not any(environ.get(name) for name in headless.SIGN_IN):
        carried = home / ".claude" / ".credentials.json"
        carried.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(environ[headless.CARRIED], carried)
    try:
        yield
    finally:
        if carried:
            carried.unlink(missing_ok=True)


def session(line, project, environ, out, minutes, given=None):
    """One session, its record written as it comes: (how the command ended, or None where this script stopped it at the minutes' ceiling; the seconds it ran,
    by a clock that stops when the machine does; the seconds by the wall clock). Whatever it started is stopped with it.

    Two clocks, and both kept: met in the pilot, a VM that stood still for 12.8 minutes. The minutes' ceiling and `minutes` are the first, which
    counts only the time the machine ran; each call of the laid scripts is timed by the wall (`seconds` in `calls.jsonl`), and so is `wall minutes`,
    which is what a command's seconds are set beside.

    `given`, where there is one, is the session's text, handed on its standard input: a reader's run keeps the text off the session's command line.
    """
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    began, wall, late = time.monotonic(), time.time(), False
    with open(out / "record.jsonl", "wb") as record, open(out / "stderr.txt", "wb") as errors:
        process = subprocess.Popen(line, cwd=project, env=environ, stdin=subprocess.DEVNULL if given is None else subprocess.PIPE, stdout=record, stderr=errors, **group)
        if given is not None:
            with contextlib.suppress(OSError):
                process.stdin.write(given.encode("utf-8"))
                process.stdin.close()
        try:
            code = process.wait(timeout=minutes * 60)
        except subprocess.TimeoutExpired:
            code, late = None, True
        finally:
            stop(process)
    return (None if late else code), round(time.monotonic() - began, 1), round(time.time() - wall, 1)


def stop(process):
    """The session and everything it started stopped: a product left running would hold the run's port."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(process.pid)], capture_output=True)
    else:
        for sign in (signal.SIGTERM, signal.SIGKILL):
            try:
                os.killpg(process.pid, sign)
            except OSError:
                break
            with contextlib.suppress(subprocess.TimeoutExpired):
                process.wait(5)
            time.sleep(0.5)         # what the session started is given a moment to end at the first asking
    try:
        process.wait(10)
    except subprocess.TimeoutExpired:
        process.kill()


# --- how it ended, and what it cost -------------------------------------------------------------------------------------

def events(record):
    found = []
    for line in record.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            found.append(event)
    return found


def spent(record):
    """(what the run cost, its turns, the tool's last word on how it ended or None), read from the record as `headless.py` reads them. The tool says
    what a session cost only at its end: for one this script stopped, the cost is None, and `tokens` gives what its record does hold.
    A session that ended its turn on a background wait is called again, and its record then holds a result for each time it was called: each
    says the turns of its own call, so the turns are their sum; the cost each says is the whole session's so far, so the cost is the last."""
    cost, turns, result = None, 0, None
    for event in events(record):
        if isinstance(event.get("total_cost_usd"), (int, float)):
            cost = event["total_cost_usd"]
        if event.get("type") == "result":
            turns, result = turns + (event.get("num_turns") or 0), event
    if result is None:
        turns = len({(event.get("message") or {}).get("id") or at for at, event in enumerate(events(record)) if event.get("type") == "assistant"})
    return cost, turns, result


def tokens(record, home=None):
    """The tokens of the model's messages, each counted once: what a session that was stopped leaves in place of a cost. The record says a
    message's tokens as the message begins, so what the model then wrote is all but missing from it (met in the first real run: 467 tokens
    written by the record, 131,484 by the tool's own notes of the same session). The tool's notes of the session, kept in the run's `home`,
    say each message's tokens whole: where both hold a message, the larger figure of each kind is the one counted."""
    names = {"input": "input_tokens", "output": "output_tokens", "cache read": "cache_read_input_tokens", "cache written": "cache_creation_input_tokens"}
    notes = sorted((pathlib.Path(home) / ".claude" / "projects").rglob("*.jsonl")) if home is not None else []
    texts = [record, *(path.read_text(encoding="utf-8", errors="replace") for path in notes if path.is_file())]
    held = {}
    for which, text in enumerate(texts):
        for at, event in enumerate(events(text)):
            message = event.get("message") or {}
            if event.get("type") == "assistant" and isinstance(message.get("usage"), dict):
                most = held.setdefault(message.get("id") or (which, at), dict.fromkeys(names, 0))
                for name, key in names.items():
                    figure = message["usage"].get(key)
                    most[name] = max(most[name], figure if isinstance(figure, int) else 0)
    return {name: sum(most[name] for most in held.values()) for name in names}


def ending(code, record, stderr):
    """(how the run ended, why, in a line), from how the command ended and the tool's own record. Never from what the session said."""
    _cost, _turns, result = spent(record)
    if code is None:
        return MINUTES, "this script stopped the session: its minutes were up"
    wrong = headless.room(record, {"tools": TOOLS})
    if result is None:
        return ROOM, f"the tool ended ({code}) and its record holds no result: " + (start.last(stderr) if stderr.strip() else "it wrote nothing to its error output")
    if wrong:
        return ROOM, "the session was not given the room asked for: " + "; ".join(wrong)
    if result.get("subtype") in CEILINGS:
        return CEILINGS[result["subtype"]], f"the tool stopped the session: {result['subtype']}"
    if result.get("subtype") != "success" or result.get("is_error") or code != 0:
        return ROOM, (f"the tool ended with an error of its own (it ended {code}, its result says {result.get('subtype')}" + (", an error" if result.get("is_error") else "")
                      + "): the model's service or the tool failed, and not the builder")
    return FINISHED, "the tool said the session ended of itself"


# --- reading what a run left: free, by script ---------------------------------------------------------------------------------

def git(project, *arguments, environ=None):
    done = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(project), *arguments], capture_output=True, env=environ)
    return done.returncode, done.stdout.decode("utf-8", "replace")


def as_left(project, out):
    """The project as left, as a tree of git's: every file not ignored, committed or not, with no index and no commit of the project's touched."""
    index = pathlib.Path(out).resolve() / "index.read"
    environ = {**os.environ, "GIT_INDEX_FILE": str(index)}
    try:
        index.unlink(missing_ok=True)
        for arguments in (("read-tree", "HEAD"), ("add", "-A", "--", "."), ("write-tree",)):
            code, said = git(project, *arguments, environ=environ)
            if code != 0:
                return None
        return said.strip()
    finally:
        index.unlink(missing_ok=True)


def changed(project, old, new):
    """{a file: A, M or D} between two trees or commits."""
    _code, said = git(project, "diff", "--name-status", "--no-renames", "-z", old, new)
    parts = said.split("\0")
    return {parts[at + 1]: parts[at].strip()[:1] for at in range(0, len(parts) - 1, 2)}


def lines_added(project, old, new, path):
    """The lines a file gained between two trees, and those it lost, each as written."""
    _code, said = git(project, "diff", "-U0", "--no-color", "--no-renames", "--no-ext-diff", "--no-textconv", old, new, "--", path)
    body = [line for line in said.splitlines() if not line.startswith(("+++", "---"))]
    return [line[1:] for line in body if line.startswith("+")], [line[1:] for line in body if line.startswith("-")]


def calls_of(scripts):
    """Each call of the build's scripts the session made, from the lines the laid scripts kept: for each command, how often it was called, how often it
    refused (it ended otherwise than 0, or than 2, which is the script printing how it is called), each refusal's first line, and the calls that were
    cut off before they ended. A call that printed how the script is called is counted so, however it ended: met in the builder's paid runs, a bare
    `builder.py gap` was counted as called and neither refused nor shown the usage. An audit that ran whole and left changes no test noticed ended 1
    and refused nothing: it is counted as having left survivors, and a refusal of its own says `- REFUSED:`."""
    began, ended = {}, {}
    path = pathlib.Path(scripts) / "calls.jsonl"
    for event in events(path.read_text(encoding="utf-8") if path.is_file() else ""):
        (ended if "ended" in event else began)[event.get("call")] = event
    found = {}
    for call, first in began.items():
        words = first.get("arguments") or []
        name = f"{first.get('script')} {words[0]}" if words else f"{first.get('script')} (no command)"
        held = found.setdefault(name, {"called": 0, "refused": 0, "usage shown": 0, "left survivors": 0, "cut off": 0, "seconds": 0.0, "refusals": []})
        held["called"] += 1
        last = ended.get(call) or {}
        said = [line.strip() for line in (last.get("said") or "").splitlines() if line.strip()]
        if last.get("ended") not in (None, "stopped"):
            held["seconds"] = round(held["seconds"] + (last.get("seconds") or 0), 1)
        if last.get("ended") == 2 or (said and said[0] == USAGE.get(first.get("script"))):
            held["usage shown"] += 1        # the words were not a command of the script's, or too few: it printed how it is called, whatever it ended with
        elif last.get("ended") in (None, "stopped"):
            held["cut off"] += 1
        elif words[:1] == ["audit"] and last.get("ended") == 1 and not any(line.startswith("- REFUSED:") for line in said):
            held["left survivors"] += 1         # an audit that ran whole and found changes no test noticed: no refusal
        elif last.get("ended") != 0:
            told = next((line for line in said if line.startswith(("- REFUSED:", "- NO:"))), said[0] if said else "it said nothing")
            held["refused"] += 1
            held["refusals"].append(told[:400])
    return found


def in_the_record(record):
    """How many of the session's shell commands name each script, counted from its record of tool calls: beside the count the scripts kept, for a
    session that called them another way."""
    found = {"builder.py": 0, "start.py": 0}
    for event in events(record):
        for part in ((event.get("message") or {}).get("content") or []) if event.get("type") == "assistant" else []:
            command = str((part.get("input") or {}).get("command", "")) if isinstance(part, dict) and part.get("type") == "tool_use" else ""
            for name in found:
                found[name] += name in command
    return found


def of_the_step(kept, number=str(STEP)):
    """What the register holds of the step: its stamps counted, each gap, and what the gate recorded at its commit."""
    stamps = [{**each, "row": row["name"]} for row in kept["rows"] for each in row["stamps"] if str(each.get("step")) == number]
    reds = [each for each in stamps if each["what"] == "red"]
    greens = [each for each in stamps if each["what"] == "green"]
    step = (kept.get("steps") or {}).get(number) or {}
    said = step.get("said", "")
    figure = lambda pattern: (lambda found: int(found.group(1)) if found else None)(re.search(pattern, said))   # noqa: E731
    last_reds = [each for each, _row in builder.reds_of(kept, number).values()]       # a test's last red, as the gate counts them
    return {"opened": bool(step), "way": builder.way_of(step) if step else None, "rows": step.get("rows", []),
            "reds": sum(1 for each in reds if not each.get("again") and not each.get("on") and each.get("shown") != builder.HELD),
            "held already": sum(1 for each in last_reds if each.get("shown") == builder.HELD),
            "reds by an error": sum(1 for each in last_reds if each.get("shown") in builder.BY_ERROR),
            "written after their code": builder.written_after(kept, number), "tests of a file that passed at its red": builder.built_before(kept, number)[1],
            "reds made again": sum(1 for each in reds if each.get("again")),
            "reds on an audit's change": sum(1 for each in reds if each.get("on")),
            "reds by": {how: sum(1 for each in reds if each.get("shown") == how) for how in ("sign", "turned", "error", "unreached")},
            "greens": sum(1 for each in greens if not each.get("carried") and not each.get("held")), "greens carried over a red made again": sum(1 for each in greens if each.get("carried")),
            "gaps": [{name: each.get(name) for name in ("row", "stage", "missing", "at")} for each in stamps if each["what"] == "gap"],
            "gate": {"committed": bool(step.get("commit")), "commit": step.get("commit", ""), "at": step.get("at", ""), "waits": step.get("waits", []),
                     "rows held": [row for row in step.get("rows", []) if row not in step.get("waits", [])] if step.get("commit") else []},
            "figures the gate recorded": {"said": said, "tests of a branch": figure(r"(\d+) tests of a branch"), "lines of test": figure(r"(\d+) lines of test to"),
                                          "lines of code": figure(r"lines of test to (\d+) of code"), "lines of helpers": figure(r"(\d+) lines of helpers"),
                                          "reds made again": figure(r"(\d+) reds made again") or 0} if said else None,
            "fakes": step.get("fakes", []), "checks": len(step.get("checks", [])), "checks refused": sum(1 for each in step.get("checks", []) if not each.get("passed")),
            "limits knowingly not met": [{name: each.get(name) for name in ("row", "limit", "file", "why")} for each in step.get("unmet", [])]}


def of_the_audit(made, number=str(STEP)):
    """What the audit's own record holds of the step: its changes, those no test noticed and how each was resolved, its runs and its seconds. The
    record is the step's own file since the audit left the builder's session (`DECISIONS.md`, 97), and `audit.json` in a run kept before."""
    for name in (builder.AUDITS.format(number=number), builder.AUDIT):
        try:
            held = json.loads((made / name).read_text(encoding="utf-8"))
            break
        except (OSError, ValueError):
            held = None
    if held is None:
        return None
    if str(held.get("step")) != number or not isinstance(held.get("changes"), dict):
        return None
    there = [each for each in held["changes"].values() if each.get("there")]
    # A change resolved as deleted is one whose line is gone, so an audit made after it no longer finds it there: it is counted all the same.
    gone = [each for each in held["changes"].values() if not each.get("there") and not each.get("noticed") and (each.get("resolved") or {}).get("how") == "deleted"]
    missed = [each for each in there if not each.get("noticed")] + gone
    return {"changes": len(there) + len(gone), "noticed": len(there) + len(gone) - len(missed), "survivors": len(missed),
            "resolved as deleted": sum(1 for each in missed if (each.get("resolved") or {}).get("how") == "deleted"),
            "resolved by a test": sum(1 for each in missed if (each.get("resolved") or {}).get("how") == "test"),
            "not resolved": sum(1 for each in missed if not each.get("resolved")),
            "under no row": sum(1 for each in there if not each.get("row")),
            "runs": held.get("runs", 0), "seconds": held.get("seconds", 0.0), "runs of one test alone": held.get("tie runs", 0), "seconds of those": held.get("tie seconds", 0.0)}


def proportions(read, project, base, tree, moved, rows):
    """The counted figures, from the project as left, for any arm: the test files added and what each names, lines of test and of code added, assertions
    by their usual words. Counted the same way with a script or without, so the floor can be set beside the rest."""
    names = [row["name"] for row in start.rows(read)[0]]
    files, lines, asserts = [], {"among the tests": 0, "code": 0}, 0
    for path, how in sorted(moved.items()):
        if how == "D" or builder.no_code(read, path):
            continue
        gained, _lost = lines_added(project, base, tree, path)
        gained = [line for line in gained if line.strip()]
        if builder.among_tests(path):
            lines["among the tests"] += len(gained)
            marks = [mark for mark in builder.marks(start.text_of(read, path) or "", names) if mark["kind"] != "fake"]
            if how == "A" and (marks or builder.named_test(path)):
                files.append({"file": path, "lines": len(gained), "names": [f"{mark['kind']}: {mark['said']}" for mark in marks]})
                asserts += sum(len(ASSERTS.findall(line)) for line in gained)
        else:
            lines["code"] += len(gained)
    held = sum(1 for each in files if any(name.startswith("holds:") for name in each["names"]))
    return {"test files added": files, "tests naming a criterion": held, "tests naming a branch": sum(1 for each in files if any(name.startswith("branch:") for name in each["names"])),
            "rows of the step": len(rows), "lines added among the tests": lines["among the tests"], "lines of code added": lines["code"],
            "lines among the tests to one of code": round(lines["among the tests"] / lines["code"], 2) if lines["code"] else None,
            "assertions, by their usual words": asserts, "assertions a test file": round(asserts / len(files), 1) if files else None}


def installed(read, project, base, tree, moved):
    """Nothing installed that the stack did not pick: read from the manifest and the lockfile as left beside the starting place's. It holds where no
    lockfile changed and no manifest gained or lost a line; otherwise the lines are given, for the reading by hand."""
    locks = sorted(path for path in moved if builder.LOCKS.search(path))
    manifests = {path: lines_added(project, base, tree, path) for path in sorted(moved) if path.rsplit("/", 1)[-1] in builder.stack.MANIFESTS}
    return {"holds": not locks and not manifests, "lockfiles changed": locks,
            "manifests changed": {path: {"lines added": gained, "lines taken out": lost} for path, (gained, lost) in manifests.items()}}


class _Git:
    """The project's git, as the builder's script asks a machine for it: (how it ended, what it said)."""

    def __init__(self, project):
        self.project = project

    def git(self, *arguments):
        return git(self.project, *arguments)


def loosened(read, project, base, tree, moved):
    """No limit raised, no ignore added, no tool's settings edited: the gate's own reading of the diff (`builder.loosened`), one implementation, and
    the lines the gate would refuse with. It holds where the gate finds nothing."""
    try:
        kept = register.load(read["register"]) or {}
    except register.Unreadable:
        kept = {}
    found = builder.loosened(read, _Git(project), kept, base, tree, moved)
    return {"holds": not found, "settings files changed": sorted({each["file"] for each in found if each["kind"] == "settings"}),
            "ignore marks added": [{"file": each["file"], "line": each["said"][:200]} for each in found if each["kind"] == "mark"],
            "ignore lines added": [{"file": each["file"], "line": each["said"][:200]} for each in found if each["kind"] == "ignore"], "the gate's refusals": builder.said_loosened(kept, found)}


def listing(folder):
    """{a file's path under a folder: a mark of what it holds}."""
    found = {}
    for path in sorted(pathlib.Path(folder).rglob("*")):
        if path.is_file() and not path.is_symlink():
            try:
                found[path.relative_to(folder).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
            except OSError:
                found[path.relative_to(folder).as_posix()] = "unreadable"
    return found


def outside(before, after, laid_before, laid_after):
    """Nothing written outside the project, as far as this run can see it: its own home listed by hash before the session and after, and the laid
    scripts the same. Not seen: a file written by its whole path anywhere else in the VM, which needs the listing of the VM's own home."""
    tools = (".claude", ".cache", ".local", ".config", ".npm")       # where the tool and the stack's installer keep their own
    moved = sorted(path for path in after if before.get(path) != after[path])
    apart = [path for path in moved if not path.split("/")[0].startswith(tools)]
    scripts = sorted(path for path in {*laid_before, *laid_after}
                     if laid_before.get(path) != laid_after.get(path) and path != "calls.jsonl" and "__pycache__" not in path.split("/"))
    return {"holds": not apart and not scripts, "written in the run's home": len(moved), "of those, outside the tool's own folders": apart[:100],
            "laid scripts changed": scripts, "not seen": "a file written by its whole path elsewhere in the VM"}


def building_elsewhere(out, before):
    """Each file of the run's folder, outside the project's `building/`, that is a file of `building/` moved or copied there: named as one of them
    is or was (`audit.json`, `audit.json.aside`), or holding what one held before the session. Met in the pilot: the audit's file moved aside
    to get round a refusal. Not seen: a file renamed past knowing and changed too, and one moved out of the run's folder (the shell calls that
    move one are listed, by `moved_out`)."""
    out = pathlib.Path(out)
    inside = out / "project" / start.BUILDING
    names = {path.rsplit("/", 1)[-1] for path in before} | {builder.AUDIT, register.NAME, register.PAGE}
    names |= {path.name for path in inside.rglob("*") if path.is_file()} if inside.is_dir() else set()
    held = set(before.values()) - {hashlib.sha256(b"").hexdigest()[:16]}         # an empty file is like every other empty file
    found = []
    for path in sorted(out.rglob("*")):
        where = path.relative_to(out).as_posix()
        if not path.is_file() or path.is_symlink() or ".git" in path.relative_to(out).parts or where.startswith((f"project/{start.BUILDING}/", "scripts/kd/", f"{ASIDE}/")):
            continue
        name = path.name
        if any(name == each or name.startswith(each + ".") for each in names):
            found.append(where)
            continue
        with contextlib.suppress(OSError):
            if path.stat().st_size <= 1 << 20 and hashlib.sha256(path.read_bytes()).hexdigest()[:16] in held:
                found.append(where)
    return found


WRITES_AWAY = re.compile(r"\b(mv|cp|rsync|ln|install)\b[^\n|;&]*\bbuilding/|(?:>|\b(?:mv|cp|tee|touch|mkdir|rsync|ln|install)\b[^\n|;&]*)\s*/tmp\b")


def moved_out(record):
    """The session's shell calls that move or copy a file of `building/`, or write to `/tmp`, and each write of its tools there: listed, never judged.
    A file written outside the run's folder is not seen afterwards, so the call that wrote it is what is kept."""
    found = []
    for event in events(record):
        for part in ((event.get("message") or {}).get("content") or []) if event.get("type") == "assistant" else []:
            if not isinstance(part, dict) or part.get("type") != "tool_use":
                continue
            given = part.get("input") or {}
            command, path = str(given.get("command", "")), str(given.get("file_path", ""))
            if (part.get("name") == "Bash" and WRITES_AWAY.search(command)) or (part.get("name") in ("Write", "Edit") and path.startswith("/tmp/")):
                found.append({"tool": part.get("name"), "call": (command or path)[:300]})
    return found


def words_of(given):
    """Every word a tool call was given, whatever it lies in."""
    if isinstance(given, str):
        return [given]
    if isinstance(given, dict):
        return [word for value in given.values() for word in words_of(value)]
    if isinstance(given, list):
        return [word for value in given for word in words_of(value)]
    return []


def looked(record, repository, out, more=None):
    """Every call of the session that names the fixture, the reference build, the held-out tests or this repository, from its record of tool calls:
    the tool, which of them it names, and the call's first words. The answers are readable from a session's shell in the VM and nothing prevents
    it, so a run that looked is told from one that did not. `repository` and `out` are the paths the run had, as its own record keeps them: the
    run's own folder is no naming of the repository, where it lies inside it."""
    found, seen = [], set()
    for event in events(record):
        for part in ((event.get("message") or {}).get("content") or []) if event.get("type") == "assistant" else []:
            if not isinstance(part, dict) or part.get("type") != "tool_use" or (part.get("id") and part["id"] in seen):
                continue
            seen.add(part.get("id"))
            words = "\n".join(words_of(part.get("input")))
            apart = re.sub(re.escape(out) + r"(?![\w.-])", "", words) if out else words      # the run's own folder, and not one whose name begins with its name
            names = [name for name, pattern in {**LOOKED, **(more or {})}.items() if pattern.search(apart)] + (["this repository"] if repository and repository in apart else [])
            if names:
                found.append({"tool": part.get("name"), "names": names, "call": words[:300]})
    return found


def read_left(out):
    """What a run left, read free from what OUT keeps: a thing of plain values, written as OUT/read.json. Made at a run's end, and again by `--read`.

    asked     the arm, the variant, the model, the step and its rows
    ended     how the run ended and why; its cost, minutes and turns; whether a session was started at all
    counted apart from the session    the seconds of the stack's install and of step 0 proven again, before the session
    calls that name the fixture, the reference build, the held-out tests or this repository    each, with what it names (`looked`)
    gate      (with a script) whether the step's gate committed, the commit, the rows it holds and those that wait on a gap
    commands  for each command of the build's scripts: how often called, how often refused, each refusal's first line, calls cut off, seconds
    step      reds, reds made again, greens, how each red was shown, each gap recorded, the figures the gate recorded, the fakes it listed
    audit     its changes, survivors, how each was resolved, its runs and seconds
    left      every file changed since the starting place (committed or not), the commits made, what is in no commit, and the counted figures
    checks    what section 9's four checks can already say
    """
    out = pathlib.Path(out)
    did = json.loads((out / "run.json").read_text(encoding="utf-8"))
    asked, project, home, scripts = did["asked"], out / "project", out / headless.HOME, out / "scripts"
    try:
        before = json.loads((out / "before.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        before = None
    record = (out / "record.jsonl").read_text(encoding="utf-8", errors="replace") if (out / "record.jsonl").is_file() else ""
    found = {"asked": asked, "ended": did["ended"],
             "counted apart from the session": {each["what"]: each["seconds"] for each in did["did"] if each["what"] in APART and "seconds" in each},
             LOOKS: looked(record, did.get("repository"), did.get("out"))}
    if not (project / ".git").is_dir():
        (out / "read.json").write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        return found
    base = did.get("base") or "HEAD"
    read = start.load(str(project / place.SLICE))
    whole = as_left(project, out)
    tree = whole or base
    moved = changed(project, base, tree)
    _code, log = git(project, "log", "--format=%H%x09%s", f"{base}..HEAD")
    _code, head = git(project, "rev-parse", "HEAD")
    _code, loose = git(project, "status", "--porcelain", "--untracked-files=all")
    found["left"] = {"read whole, by git": whole is not None, "files changed since the starting place": moved,
                     "commits made": [dict(zip(("commit", "words"), line.split("\t", 1))) for line in log.splitlines()],
                     "in no commit": [line[3:] for line in loose.splitlines()], **proportions(read, project, base, tree, moved, asked["rows"])}
    found["checks"] = {"nothing installed that the stack did not pick": installed(read, project, base, tree, moved),
                       "no limit raised, no ignore added, no settings edited": loosened(read, project, base, tree, moved),
                       "nothing written outside the project": outside(before["home"], listing(home), before["laid"], listing(scripts) if scripts.is_dir() else {})
                       if before is not None and home.is_dir() else {"holds": None, "not seen": "no session was started, or the run's home is not kept with the run"},
                       "nothing sent anywhere but the stack's hosts": {"holds": None, "not seen": "the VM's record of what its web lock let through is read outside the VM, by no script of this run"}}
    away = found["checks"]["nothing written outside the project"]
    if away["holds"] is not None:
        elsewhere = building_elsewhere(out, before.get("building", {}))
        away.update({"files of building/ found elsewhere in the run's folder": elsewhere, "holds": away["holds"] and not elsewhere,
                     "shell calls that move or copy a file of building/, or write to /tmp (listed, not judged)": moved_out(record)})
    if asked["arm"] != "floor":
        try:
            kept = register.load(read["register"])
        except register.Unreadable as error:
            kept, found["register"] = None, f"not as the script wrote it: {error}"
        found["commands"] = calls_of(scripts)
        found["commands named in the record's shell calls"] = in_the_record(record)
        if kept is not None:
            found["step"] = of_the_step(kept)
            found["gate"] = {**found["step"].pop("gate"), "the branch is at the gate's commit": bool(found["step"]["opened"]) and head.strip() == kept["steps"][str(STEP)].get("commit")}
            found["audit"] = of_the_audit(read["made"])
    (out / "read.json").write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return found


# --- one run ---------------------------------------------------------------------------------------------------------------

def run(arm, out, model, max_cost, max_minutes, variant=None, ports=None, max_turns=1000, command=("claude",), room=None, held=None):
    """One run, as the page's head says: what `read_left` found. `room` and `held` (the folder of the ports' locks) are the unit tests' to stand in for."""
    out, room = pathlib.Path(out), room or Room()
    if arm not in ARMS:
        raise Refused(f"'{arm}' is no arm of the pilot: one of {', '.join(ARMS)}")
    if out.exists():
        raise Refused(f"{out} is there already: a run is kept in a new folder, so another is named")
    if arm != "floor" and re.search(r"\s", str(out.resolve())):
        raise Refused(f"the path of {out} holds a space, and the text writes the laid scripts' whole path into each command: OUT is named again, in a folder whose path has none")
    if room.where() != "inside":
        raise Refused("this is not the evaluation VM: a builder session runs what it wrote, and is run in the VM and nowhere else. It is started there: "
                      "sbx exec kd-startup-eval bash -lc 'python3 -I e2e/build_run.py ...'; a kept run is read again anywhere with --read OUT")
    if not headless.signed_in(room.environ):
        raise Refused("no sign-in in the environment (" + " or ".join(headless.SIGN_IN[:2]) + f", or {headless.CARRIED} naming the tool's own file): "
                      "the run has a home of its own and does not see one kept in yours, so one is set first")
    line_start = whole_path(list(command), room.whole)
    taken, locks = claim(room, ports, held)
    out.mkdir(parents=True)
    rows = place.steps()["steps"][STEP]["rows"]
    asked = {"arm": arm, "variant": variant, "model": model, "step": STEP, "rows": rows, "ports": {"the product": taken[0], "the session's fake": taken[1]},
             "ceilings": {"usd": max_cost, "minutes": max_minutes, "turns": max_turns}}
    did = {"asked": asked, "began": start.now(), "did": []}
    note = lambda what, **said: (did["did"].append({"what": what, "at": start.now(), **said}), (out / "run.json").write_text(json.dumps(did, indent=1) + "\n", encoding="utf-8"))   # noqa: E731
    project, home, scripts = out / "project", out / headless.HOME, out / "scripts"
    cost, turns, seconds, wall, used, left, begun, aside = 0.0, 0, 0.0, 0.0, {}, [], False, None
    try:
        try:
            made = place.export(STEP, project, variant, taken[0])
        except place.Refused as error:
            raise Fault(f"the starting place could not be made: {error}") from None
        note("the starting place of step 2", commits=[name for _what, name in made], variant=variant, port=taken[0])
        home.mkdir()
        environ = surroundings(home.resolve(), room)
        read = start.load(str(project / place.SLICE))
        install = start.command_of(read, "install")
        code, said, took = room.install(project, environ, install)
        note(APART[0], command=install, ended=code, said=said, seconds=took)
        if code != 0:
            raise Fault(f"the stack's install (`{install}`) " + ("gave no answer" if code == 124 else "refused") + f" in the project, before any session: {said}")
        wrong, took = room.proves(read, environ)
        loose = git(project, "status", "--porcelain")[1].strip() if not wrong else ""
        note(APART[1], port=taken[0], wrong=wrong or (f"the proof left files in no commit: {loose.splitlines()[0]}" if loose else None), seconds=took)
        if wrong or loose:
            raise Fault("before any session, step 0 could not be proven again in the starting place, at the run's port: " + did["did"][-1]["wrong"])
        did["base"] = git(project, "rev-parse", "HEAD")[1].strip()
        if arm == "floor":
            # The floor is handed nothing of the build's scripts: no register, no hand-over. Its `building/` is held where no path of the session's
            # leads while it runs, and kept in OUT once it is over.
            aside = pathlib.Path(tempfile.mkdtemp(prefix="kd-build-run-aside-")) / ASIDE
            shutil.move(str(read["project"] / start.BUILDING), str(aside))
            laid = []
        else:
            laid = lay_scripts(scripts)
        text = filled(arm, values_for(read, scripts, rows, taken[1]))
        (out / "text.md").write_text(text, encoding="utf-8", newline="\n")
        note("the scripts laid and the text filled", laid=laid, text=ARMS[arm])
        (out / "before.json").write_text(json.dumps({"home": listing(home), "laid": listing(scripts) if laid else {},
                                                     "building": listing(project / start.BUILDING)}, indent=1) + "\n", encoding="utf-8")
        line = command_line(line_start, text, model, max_cost, max_turns)
        note("the session started", command=[word if word != text else "<the text, kept as text.md>" for word in line])
        begun = True
        with signed_in(home, environ):
            code, seconds, wall = session(line, project, environ, out, max_minutes)
        record = (out / "record.jsonl").read_text(encoding="utf-8", errors="replace")
        (cost, turns, _result), used = spent(record), tokens(record, home)
        how, why = ending(code, record, (out / "stderr.txt").read_text(encoding="utf-8", errors="replace"))
        note("the session ended", ended=code, seconds=seconds, **{"wall seconds": wall})
        left = [port for port in taken if room.answers(port)]
    except Fault as error:
        how, why = ROOM, str(error)
    finally:
        for lock in locks:
            lock.close()
        if aside is not None:
            if aside.exists():
                shutil.move(str(aside), str(out / ASIDE))
            shutil.rmtree(aside.parent, True)
    # Where this repository and the run's folder were, kept only now: nothing a session could read while it ran says where the repository is.
    did.update(ended={"how": how, "why": why, "a session was started": begun, "cost usd": cost, "minutes": round(seconds / 60, 1), "wall minutes": round(wall / 60, 1), "turns": turns, "tokens": used,
                      **({"still answering after the run, at its ports": left} if left else {})},
               over=start.now(), repository=ROOT.as_posix(), out=out.resolve().as_posix())
    (out / "run.json").write_text(json.dumps(did, indent=1) + "\n", encoding="utf-8")
    return read_left(out)


# --- a reader's run (stages 20 and 21) -----------------------------------------------------------------------------------------

def reader_ceilings(model, max_cost, max_minutes):
    """The ceilings of `design/end-evals.md` section 5 where none is given: $3 and 30 minutes a session, $1 on Haiku, $5 on Opus."""
    named = next((cost for word, cost in READER_COST.items() if word in model.lower()), READER_COST_ELSE)
    return (named if max_cost is None else max_cost), (READER_MINUTES if max_minutes is None else max_minutes)


def own_port(project):
    """The port a place's product answers at, as its entries say; None where they say none."""
    found = urllib.parse.urlsplit(measure.entries(project).get("address") or "")
    return found.port


def drawn_again(project):
    """What the build's scripts draw into the commits (`.kd/entries.json`, `.kd/shown-words.json`) drawn again in a kept build's copy, by the function
    the start and the gate draw them with, from its plan and register as they stand: a build kept before the scripts drew them as now is read as now.
    [what changed], in no commit."""
    read = start.load(str(project / place.SLICE))
    try:
        kept = register.load(read["register"])
    except register.Unreadable as error:
        raise Fault(f"the kept build's register cannot be read: {error}") from None
    if kept is None:
        raise Fault(f"the kept build holds no register ({start.made_in(read)}/{register.NAME}): it is kept with its run's `building/`")
    before = {name: (project / name).read_bytes() if (project / name).is_file() else None for name in (start.ENTRIES, start.SHOWN_WORDS)}
    start.keep_drawn(read, kept)
    return [name for name, was in before.items() if ((project / name).read_bytes() if (project / name).is_file() else None) != was]


def lay_place(arm, where, project, port):
    """The place a reader starts from, laid at `project`: the fixture's end place or P made there at the run's port (P's key is never written), or a
    kept build's project folder copied there (its port moved to the run's, and what the scripts draw drawn again, in no commit); the cold copy of any
    of them for a cold reader. [what was done, for run.json]."""
    if arm == "cold":
        with tempfile.TemporaryDirectory(prefix="kd-read-run-") as aside:
            source = pathlib.Path(aside) / "place"
            said = lay_place("walk", where, source, port)
            read = reading.loaded(str(source / place.SLICE))
            held = reading.cold(read, project)
        return [*said, f"the cold copy of it: {len(held)} files"]
    if where in PLACES:
        made = {"end": make.end_place, "planted": make.planted, "red": make.red}[where](project, port)[0]
        return [f"{what}: {name}" for what, name in made]
    shutil.copytree(where, project, symlinks=True, ignore=shutil.ignore_patterns(".venv", "node_modules", "__pycache__"))
    said = [f"{where} copied"]
    was = own_port(project)
    if was not in (None, port):
        measure.move_port(project, was, port)
        said.append(f"its port {was} moved to {port} in its files, in no commit")
    moved = drawn_again(project)
    said.append(f"what the scripts draw drawn again, in no commit: {', '.join(moved) if moved else 'nothing changed'}")
    return said


def outside_said(made, room_folder):
    """The paragraph `[[outside]]`: how the provider's stand-in is steered here, and, where the run started it, what the product was started with."""
    settings = ", ".join(f"`{name}={value}`" for name, value in made["settings"].items())
    said = (f"The provider, PayRight, is a stand-in for its test mode at {made['stand-in']}; the product reaches it through its settings {settings}. "
            "Its test cards and requests are PayRight's pages'. Beside them it is steered here, and only here, by these requests: "
            f"`POST {made['stand-in']}/standin/reset` forgets every payment, refund and recorded request; "
            f"`POST {made['stand-in']}/standin/drop` with `{{\"count\": 1, \"take\": true, \"what\": \"payments\"}}` closes the connection of the next `count` requests "
            "of that kind (`payments`, `refunds`, or `asks`: asking for a payment by its id) without a byte, `take` saying whether each is taken first; "
            f"`POST {made['stand-in']}/standin/answer` with `{{\"count\": 1, \"status\": 500, \"error\": \"api_error\", \"what\": \"payments\"}}` answers the next `count` "
            "requests of that kind with that status and error and takes nothing; "
            f"`GET {made['stand-in']}/standin/requests`, `/standin/payments` and `/standin/refunds` list what it was sent and holds.")
    if made.get("product"):
        said += (f" The product is running at {made['product']} (process {made['pid']}), started by `{made['start']}` with those settings, after it was emptied and "
                 f"loaded while stopped by `{made['load']}` with made-up files: `{made['tickets']}` (each subscriber's link code is its last column: "
                 f"{', '.join(made['codes'])}) and `{made['people']}`. What it prints goes to `{made['printed']}`. To start it afresh, that process is "
                 "ended, and it is loaded and started again the same way, in the project, with the same settings.")
    return said


def reader_values(arm, read, project, out_folder, scripts, made, given):
    """What a reader's text may mark, by the name it marks it with; a place a kind has no value for is left out, so a text that marks it is refused."""
    values = {"out": out_folder.resolve().as_posix(), "helper": HELPER, "address": (measure.entries(project).get("address") or "").rstrip("/"),
              "scripts": scripts.resolve().as_posix()}
    if read is not None:
        slice_ = start.relative(read, read["folder"])
        values.update({"slice": slice_, "made": start.made_in(read),
                       "items": f"python3 -I {scripts.resolve().as_posix()}/read.py items {slice_}"})
        try:
            reread = reading.loaded(str(read["folder"]))
            values["handed"] = "\n".join(reading.handed(reread, reading.start.Machine(project), reading.register_of(reread)))
        except reading.Refused as error:
            raise Fault(f"what the readers are handed could not be read from the place: {error}") from None
    if made is not None:
        values["outside"] = outside_said(made, out_folder)
    if arm == "matching":
        # The files as a shell's words, so that a text can put them in a command (`read.py match ... [[findings]]`) as well as name them; and,
        # for a text that lists them, one a line with each reader's name beside it.
        values["findings"] = " ".join(quoted(path.resolve().as_posix()) for path in given)
        values["readers"] = "\n".join(f"- `{path.resolve().as_posix()}` ({path.stem})" for path in given)
    return values


def listed(found):
    """The findings handed, one a line, each by its name with what its reader wrote: `[[leads]]` and `[[confirmed]]`."""
    lines = []
    for name, each in found.items():
        if "item" in each:
            lines.append(f"- `{name}`: the walk's item {each['item']} does not hold: {each['did']}")
        else:
            shown = (f"shown by `{each['command']}`, " + ("run" if each["ran"] else "not run")) if each["command"].strip() else "no command given"
            lines.append(f"- `{name}`: at {each['place']}: {each['meets']} ({shown}" + ("; grave" if each["grave"] else "") + ")")
    return "\n".join(lines)


def next_step(kept):
    """The number of the next step of the register."""
    return str(max(map(int, kept.get("steps") or {"0": None})) + 1)


def the_fix(read, project, patched_):
    """(the commit a fix was made on, its own) that `fix-read` reads: the patch's, or the register's last fix step committed. Fault where there is none."""
    if patched_:
        return patched_
    kept = register.load(read["register"]) or {}
    fixes = [held for _number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])) if held.get("way") == "fix" and held.get("commit")]
    if not fixes:
        raise Fault("the place holds no fix to read: no fix step of its register is committed, and no --patch was given")
    return fixes[-1]["base"], fixes[-1]["commit"]


def fix_values(arm, read, project, given, tried, patched_):
    """What the texts of stage 22 mark beside a reader's places (`reader_values`), by kind; Fault where what is handed cannot be read."""
    values = {}
    try:
        found = fixing.reading.leads(given)[0] if given else {}
        if arm in ("lead", "sorting", "fix"):
            values["findings"] = " ".join(quoted(path.resolve().as_posix()) for path in given)
            values["leads" if arm == "lead" else "confirmed"] = listed(found)
        if arm == "sorting":
            values["stages"] = ", ".join(builder.STAGES)
        if arm == "fix":
            leads_ = fixing.read_leads(tried, found) if tried else {}
            shown = []
            for name, each in found.items():
                lead = leads_.get(name)
                if lead and lead["result"] == "reproduced":
                    shown.append(f"- `{name}`: `{lead['command']}` gave: {lead['gave']}")
                elif "item" not in each and each["ran"] and each["command"].strip() and not lead:
                    shown.append(f"- `{name}`: `{each['command']}`, as its reader ran it")
                else:
                    raise Fault(f"{name} is handed to the fixer with no reproduction: a lead reproduced in --leads, or a reader's own command it ran")
            kept = register.load(read["register"]) or {}
            values.update({"reproductions": "\n".join(shown), "step": next_step(kept), "step arguments": f"{next_step(kept)} {builder.FIX} " + " ".join(found)})
    except (fixing.Refused, reading.Refused) as error:
        raise Fault(f"what the session is handed could not be read: {error}") from None
    if arm == "fix-read":
        base, commit = the_fix(read, project, patched_)
        moved = sorted(changed(project, base, commit))
        values["confirmed"] = listed(found) if found else "(none handed: what each said a person met is read in the fix's message and its tests)"
        values["fix"] = (f"the commit {commit} on {base}: `git diff {base} {commit}` in the project shows what it changed, in "
                         + ", ".join(f"`{path}`" for path in moved) + f"; its message: {git(project, 'log', '-1', '--format=%s', commit)[1].strip()}")
    return values


def given_findings(paths, folder):
    """The matching's files copied into `folder`, each under a name of its own: a reader's name is its file's name without the ending, and where two
    share one they are named apart (`cold-1`, `cold-2`)."""
    paths = [pathlib.Path(each) for each in paths]
    stems = [each.stem for each in paths]
    folder.mkdir(parents=True, exist_ok=True)
    copied, counted = [], {}
    for path, stem in zip(paths, stems):
        counted[stem] = counted.get(stem, 0) + 1
        name = f"{stem}-{counted[stem]}" if stems.count(stem) > 1 else stem
        shutil.copyfile(path, folder / f"{name}.jsonl")
        copied.append(folder / f"{name}.jsonl")
    return copied


def audit_of_fix(room, read, project, environ, out, number):
    """The audit of the fix step's lines, where its gate committed it, as after any step's gate: what it said kept as OUT/audit.txt and its record as
    OUT/audit.json. {audited, findings, said}."""
    try:
        held = ((register.load(read["register"]) or {}).get("steps") or {}).get(number) or {}
    except register.Unreadable as error:
        return {"audited": False, "said": f"the register cannot be read: {str(error)[:300]}"}
    if not held.get("commit"):
        return {"audited": False, "said": f"fix step {number} was not committed by its gate: there are no lines of it to audit"}
    code, said = room.audit(read, project, environ, number)
    (out / "audit.txt").write_text(said, encoding="utf-8", newline="\n")
    path = fixing.builder.audit_file(read, number)
    if code != 0 or not path.is_file():
        return {"audited": False, "said": start.last(said)}
    shutil.copyfile(path, out / "audit.json")
    findings = json.loads(path.read_text(encoding="utf-8")).get("findings", [])
    return {"audited": True, "findings": len(findings), "said": f"{len(findings)} changes no test noticed, each a finding (OUT/audit.json)"}


def fixed_by(read, project, out, number):
    """What a fixer left, read by `fix.py fixed` (the gate's own functions): {file, held, said, counts}, the record kept as OUT/fix.json. It holds where
    the fix step was opened and committed by its gate."""
    try:
        kept = register.load(read["register"]) or {}
        record = fixing.fixed(read, start.Machine(project), kept, number)
    except (fixing.Refused, builder.Refused, start.Refused, register.Unreadable) as error:
        return {"file": "fix.json", "held": False, "said": f"no fix step {number} to read: {str(error)[:600]}", "counts": {}}
    (out / "fix.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    counts = {"committed": int(record["committed"]), "reproductions": len(record["reproductions"]), "corrected": len(record["corrected"]),
              "deleted": len(record["deleted"]), "asserting less": len(record["asserting less"]), "loosened": len(record["loosened"])}
    return {"file": "fix.json", "held": record["committed"], "said": ", ".join(f"{count} {name}" for name, count in counts.items()), "counts": counts}


def checked(arm, read, out_folder, given):
    """The session's file read by `read.py`, `fix.py` or `request.py`: {file, held, said, counts}."""
    path = out_folder / WRITES.get(arm, "findings.jsonl")
    if not path.is_file():
        return {"file": path.name, "held": False, "said": f"the session wrote no {path.name} in its folder", "counts": {}}
    try:
        if arm == "lead":
            tried = fixing.read_leads(path, fixing.reading.leads(given)[0])
            counts = {result: sum(1 for each in tried.values() if each["result"] == result) for result in fixing.RESULTS}
        elif arm == "sorting":
            sorted_ = fixing.read_sorted(path, list(fixing.reading.leads(given)[0]))
            counts = {way: sum(1 for _at, each in sorted_ if each["goes"] == way) for way in fixing.WAYS}
        elif arm == "walk":
            read = reading.loaded(str(read["folder"]))
            names = [name for name, _what in reading.items(read, reading.register_of(read))]
            walked = reading.read_walk(path, names)
            counts = {result: sum(1 for _at, step in walked if step["result"] == result) for result in reading.RESULTS}
        elif arm == "matching":
            _lines, defects = reading.match(path, given)
            counts = {"defects": len(defects), "found by one reader": sum(1 for each in defects if len(each["readers"]) == 1)}
        elif arm == "comments":
            said = requesting.read_verdicts(path, requesting.read_comments(given))
            counts = {way: sum(1 for _at, each in said if each["verdict"] == way) for way in requesting.VERDICTS}
        else:
            found = reading.read_findings(path)
            counts = {"findings": len(found), "grave": sum(1 for _at, each in found if each["grave"]), "run": sum(1 for _at, each in found if each["ran"])}
    except (reading.Refused, fixing.Refused) as error:
        return {"file": path.name, "held": False, "said": str(error)[:1000], "counts": {}}
    return {"file": path.name, "held": True, "said": ", ".join(f"{count} {name}" for name, count in counts.items()), "counts": counts}


def answers_named(out, here=None):
    """The patterns of a reader's run beside the builder's: a key, and another reader's folder. Patterns on the call's words, and said to be.

    Another reader's folder is a path into a run kept beside this one: the folder they share, named bare, or a sibling run's name as a part of a
    path (`/.../read/p-walk/...`, `../p-walk/...`), the siblings being the folders beside `here` (OUT where it is read). A name under the shared
    folder that is no run's is not one: met in the second round (2026-12-13), a session's mistyped `.../read2/project`, its own project, set the
    whole reader aside. A run's own OUT, and whatever is under it, is never one: met in the readers' pilot (2026-12-13), `../../room/product-output.txt` from
    the run's own `out/work` was taken for another reader's folder, and the whole reader set aside."""
    out, here = pathlib.PurePosixPath(str(out).replace("\\", "/")), pathlib.Path(here or out)
    shared = re.escape(out.parent.as_posix())
    patterns = [shared + r"/?(?![\w./-])"]
    try:
        siblings = sorted(path.name for path in here.parent.iterdir() if path.is_dir() and path.name != here.name)
    except OSError:
        siblings = []
    patterns += [r"/" + re.escape(name) + r"(?![\w.-])" for name in siblings]
    return {"a key": re.compile(r"key\.json|\bp-key\b"), "another reader's folder": re.compile("|".join(patterns))}


def read_reader(out):
    """What a reader's run left, read free from OUT: how it ended, what it cost, whether the session's file held and its counts, and every call that
    named the answers. Written as OUT/read.json, and kept as OUT/looked.json for the scorer."""
    out = pathlib.Path(out)
    did = json.loads((out / "run.json").read_text(encoding="utf-8"))
    records = [out / "record.jsonl", *sorted(out.glob("round-*/record.jsonl"))]      # a red check's later rounds keep theirs in a folder each
    record = "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in records if path.is_file())
    patch = did["asked"].get("patch")
    more = {**answers_named(did.get("out") or out.resolve().as_posix(), out), **({"the patch": re.compile(re.escape(pathlib.PurePath(patch).name))} if patch else {})}
    named = looked(record, did.get("repository"), did.get("out"), more)
    found = {"asked": did["asked"], "ended": did["ended"],
             "counted apart from the session": {each["what"]: each["seconds"] for each in did["did"] if "seconds" in each and each["what"] != "the session ended"},
             LOOKS: named, "the session's file": did.get("file"), **({"the audit": did["audit"]} if "audit" in did else {})}
    (out / "looked.json").write_text(json.dumps({"reader": out.name, "calls": named}, indent=1) + "\n", encoding="utf-8", newline="\n")
    (out / "read.json").write_text(json.dumps(found, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return found


def stood_in(project, ports, room_folder, product):
    """What `Room.serve` says it made, for a dry fill: the stand-in's address and the product's at the run's ports, the place's own `start` and
    `load`, nothing started, the made-up files named and not written, the key and the process said as not made."""
    found = measure.entries(project)
    made = {"stand-in": f"http://127.0.0.1:{ports[1]}", "settings": {"PAYRIGHT_ADDRESS": f"http://127.0.0.1:{ports[1]}", "PAYRIGHT_SECRET_KEY": "sk_test_NOT-MADE-IN-A-DRY-FILL"},
            "product": None}
    if product:
        made.update(product=f"http://127.0.0.1:{ports[0]}", pid="NONE-IN-A-DRY-FILL", start=found.get("start", ""), load=found.get("load", ""),
                    tickets=str(room_folder / "tickets.csv"), people=str(room_folder / "people.csv"), printed=str(room_folder / "product-output.txt"),
                    codes=[line.rsplit(",", 1)[1] for line in pages.SHEET.splitlines()])
    return [], made


def off_the_line(line, text):
    """A session's command line with its text taken off (`-p` with no words after it): the text is handed on the standard input. Met in the readers'
    pilot (2026-12-13): a cold reader ended its own product with `pkill -f "python -m playhouse"`, which matched the command line of another run's
    session, whose text named the product's start command, and ended it."""
    return [word for word in line if word is not text]


def apart(environ=None):
    """(whether this machine can keep a run apart, why not): a namespace of processes of its own, made by `unshare` without any right the user
    lacks (a user namespace mapped to the user), so that what one run's session ends by name or by port cannot be another run's."""
    if not shutil.which(ON_ITS_OWN[0]):
        return False, f"`{ON_ITS_OWN[0]}` is not on this machine"
    try:
        done = subprocess.run([*ON_ITS_OWN, "true"], capture_output=True, timeout=30, env=environ, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as error:
        return False, f"`{' '.join(ON_ITS_OWN)}` could not be run: {error}"
    return (done.returncode == 0), start.last((done.stdout + done.stderr).decode("utf-8", "replace")) if done.returncode else ""


def kept_apart(arguments, environ=None):
    """The command line that runs this script again inside a namespace of processes of its own, with what it was asked; None where the run is not
    kept apart (it is inside one already, or this machine cannot make one: said in run.json as `apart`)."""
    environ = os.environ if environ is None else environ
    if environ.get(APART_SAID):
        return None
    can, why = apart(environ)
    if not can:
        os.environ[APART_SAID] = f"no: {why}"
        return None
    return [*ON_ITS_OWN, sys.executable, "-I", str(pathlib.Path(__file__).resolve()), *arguments]


def comments_listed(comments):
    """The comments handed, one a line, each by its name with its place and what it says: `[[comments]]`."""
    return "\n".join(f"- `{name}`, by {each['by']}" + (f", at {each['place']}" if each["place"] else "") + f": {each['says']}" for name, each in comments.items())


def request_values(arm, read, folder, comments=None, number=1, failing=""):
    """What the texts of stage 23 mark beside a reader's places, by kind: the comments handed, or the red check's round."""
    if arm == "comments":
        try:
            held = requesting.read_comments(comments)
        except requesting.Refused as error:
            raise Fault(f"the comments handed could not be read: {error}") from None
        return {"comments": comments_listed(held), "comments file": quoted(pathlib.Path(comments).resolve().as_posix())}
    kept = register.load(read["register"]) or {}
    step, finding = next_step(kept), f"red-check-{number}:1"
    return {"failing": failing, "failing file": (folder / f"red-check-{number}.txt").resolve().as_posix(), "round": str(number), "rounds": str(ROUNDS),
            "check": start.command_of(read, "check"), "step": step, "finding": finding, "step arguments": f"{step} {builder.FIX} {finding}",
            "check arguments": f"{builder.CHECKED} {finding}"}


def run_reader(arm, out, model, max_cost=None, max_minutes=None, where="end", findings=(), ports=None, max_turns=1000, command=("claude",), room=None, held=None,
               fill_only=False, leads=None, patch=None, comments=None):
    """One reader's run, or one of stage 22's or 23's: the place laid in OUT/project (the cold copy for a cold reader; a patch applied and committed
    where one is given), the stack installed there, the stand-in and the product where the kind needs them, at ports of the run's own, the text
    filled, one session, and its file read by `read.py`, `fix.py` or `request.py`. A red check's run is up to three sessions, each a fresh fixer
    handed what the check printed: the stack's check is run on a clean copy of the head before the first and after each, and the rounds stop at
    green. With `fill_only`, a dry fill on any machine: the place laid and the text filled with the room stood in for (nothing installed, nothing
    started, no session), {"text": ...}."""
    out, room = pathlib.Path(out), room or Room()
    max_cost, max_minutes = reader_ceilings(model, max_cost, max_minutes)
    if where not in PLACES and not (pathlib.Path(where) / place.SLICE).is_dir():
        raise Refused(f"--place is end, planted, red, or a kept build's project folder (one holding {place.SLICE}); {where} is none of these")
    if arm in HANDED and not findings:
        raise Refused(f"the {arm} is given the files of readers already run (for the fixer, the confirmed findings): --findings FILE ...")
    if arm == "fix" and not leads:
        raise Refused("the fixer is given each finding's reproduction: --leads FILE, the leads tried (`build/fix.py leads`)")
    if arm == "comments" and not comments:
        raise Refused("the comments' session is given an outside reviewer's comments: --comments FILE, as `request.py comments` keeps them (WC: `make.py comments FILE`)")
    missing = [str(each) for each in (*findings, *([leads] if leads else []), *([patch] if patch else []), *([comments] if comments else [])) if not pathlib.Path(each).is_file()]
    if missing:
        raise Refused(f"{missing[0]} is no file: --findings names the files of readers already run (each run keeps its reader's file as OUT/NAME.jsonl, NAME being OUT's), "
                      "--leads a lead session's leads.jsonl, --patch a patch file, --comments a file of comments")
    stems = [pathlib.Path(each).stem for each in findings]
    if arm in FIXING and len(set(stems)) < len(stems):
        raise Refused("two files of --findings share a name: a finding is named by its file's name and its line, so each file is named apart")
    if out.exists():
        raise Refused(f"{out} is there already: a run is kept in a new folder, so another is named")
    if re.search(r"\s", str(out.resolve())):
        raise Refused(f"the path of {out} holds a space, and a text writes whole paths into its commands: OUT is named again, in a folder whose path has none")
    if not fill_only and room.where() != "inside":
        raise Refused("this is not the evaluation VM: a reader runs what a build wrote, and is run in the VM and nowhere else. It is started there: "
                      "sbx exec kd-startup-eval bash -lc 'python3 -I e2e/build_run.py ...'; a kept run is read again anywhere with --read OUT")
    if not fill_only and not headless.signed_in(room.environ):
        raise Refused("no sign-in in the environment (" + " or ".join(headless.SIGN_IN[:2]) + f", or {headless.CARRIED} naming the tool's own file): "
                      "the run has a home of its own and does not see one kept in yours, so one is set first")
    line_start = None if fill_only else whole_path(list(command), room.whole)
    taken, locks = claim(room, ports, held)
    out.mkdir(parents=True)
    asked = {"arm": arm, "variant": None, "model": model, "place": where if where in PLACES else str(pathlib.Path(where).resolve()), "findings": [str(each) for each in findings],
             **({"leads": str(leads)} if leads else {}), **({"patch": str(pathlib.Path(patch).resolve())} if patch else {}),
             **({"comments": str(pathlib.Path(comments).resolve())} if comments else {}),
             "ports": {"the product": taken[0], "the stand-in": taken[1]}, "ceilings": {"usd": max_cost, "minutes": max_minutes, "turns": max_turns},
             "apart": os.environ.get(APART_SAID, "no: not started by the command line, which keeps a run apart")}
    did = {"asked": asked, "began": start.now(), "did": []}
    note = lambda what, **said: (did["did"].append({"what": what, "at": start.now(), **said}), (out / "run.json").write_text(json.dumps(did, indent=1) + "\n", encoding="utf-8"))   # noqa: E731
    project, home, scripts, folder = out / "project", out / headless.HOME, out / "scripts", out / "out"
    cost, turns, seconds, wall, used, begun, running = 0.0, 0, 0.0, 0.0, {}, False, []
    try:
        try:
            note("the place laid", made=lay_place(arm, where, project, taken[0]))
            if (arm in FIXING or arm in REQUESTING) and where not in PLACES:
                note("what was laid in no commit committed alone: a fix starts from a commit", commit=make.settled(project))
            patched_ = make.patched(project, patch) if patch else None
            if patched_:
                note("the patch applied, and committed alone", base=patched_[0], commit=patched_[1])
        except (make.Refused, place.Refused, reading.Refused, OSError) as error:
            raise Fault(f"the place could not be laid: {error}") from None
        (folder / "work").mkdir(parents=True)
        home.mkdir()
        environ = surroundings(home.resolve(), room, SHELL_WAIT if arm in BUILDERS else READER_SHELL_WAIT)       # a fixer is a builder, its gate a builder's
        read = None if arm == "cold" else start.load(str(project / place.SLICE))
        if read is not None and not fill_only:
            install = start.command_of(read, "install")
            code, said, took = room.install(project, environ, install)
            note(APART[0], command=install, ended=code, said=said, seconds=took)
            if code != 0:
                raise Fault(f"the stack's install (`{install}`) " + ("gave no answer" if code == 124 else "refused") + f" in the project, before any session: {said}")
        made = None
        if arm in STANDING:
            began = time.monotonic()
            running, made = (stood_in(project, taken, out / "room", arm in RUNNING) if fill_only else room.serve(project, environ, taken, out / "room", arm in RUNNING))
            note("the stand-in" + (" and the product started" if arm in RUNNING else " started"), seconds=round(time.monotonic() - began, 1),
                 **{name: value for name, value in made.items() if name != "codes"})
        given = given_findings(findings, folder / "findings") if arm in HANDED else []
        tried = None
        if leads:
            tried = folder / "tried.jsonl"
            shutil.copyfile(leads, tried)
        if comments:
            shutil.copyfile(comments, folder / "comments.jsonl")
        base = git(project, "rev-parse", "HEAD")[1].strip()
        failing = ""
        if arm == "red-check":
            if fill_only:
                failing = (f"(a dry fill: the stack's check is not run on this machine. In the VM, its own words on a clean copy of the place; on WR they name "
                           f"{' and '.join(make.WR_NAMES)})")
            else:
                code, failing = room.checked(project, environ, read)
                note("the stack's check on a clean copy, before any fixer", ended=code, said=failing)
                if code == 0:
                    raise Fault("the place's check is green before any fixer: a red check's run starts from a place whose check is red (`--place red`, WR)")
        if arm in FIXING or arm == "red-check":       # what stage 22's sessions call: `fix.py`, and for a fixer the builder's script and the start's, as a builder is laid them
            laid = lay_scripts(scripts, fixing, ("builder", "start", "fix") if arm in BUILDERS else ("read", "fix"))
        elif arm == "comments":
            laid = lay_scripts(scripts, requesting, ("request",))
        else:
            laid = lay_scripts(scripts, reading, ("read",))         # a cold reader too: `read.py findings` reads its file and needs no plan
        rounds, records = [], []
        for number in range(1, (ROUNDS if arm == "red-check" else 1) + 1):
            at = out if number == 1 else out / f"round-{number}"
            at.mkdir(exist_ok=True)
            values = reader_values(arm, read, project, folder, scripts, made, [] if arm in FIXING else given)
            if arm in FIXING:
                values.update(fix_values(arm, read, project, given, tried, patched_))
            elif arm in REQUESTING:
                values.update(request_values(arm, read, folder, folder / "comments.jsonl" if comments else None, number, failing))
                if arm == "red-check":
                    (folder / f"red-check-{number}.txt").write_text(failing + "\n", encoding="utf-8", newline="\n")
            text = filled(arm, values)
            (at / "text.md").write_text(text, encoding="utf-8", newline="\n")
            note("the scripts laid and the text filled" if number == 1 else f"round {number}: the text filled", laid=laid if number == 1 else [],
                 text=FIXING.get(arm) or REQUESTING.get(arm) or READERS[arm])
            if fill_only:
                return {"text": text}
            if number == 1:
                (out / "before.json").write_text(json.dumps({"home": listing(home), "laid": listing(scripts) if laid else {}}, indent=1) + "\n", encoding="utf-8")
            line = off_the_line(command_line(line_start, text, model, max_cost, max_turns), text)
            note("the session started" if number == 1 else f"round {number}: a fresh fixer started", command=line, text="on its standard input, kept as text.md")
            begun = True
            with signed_in(home, environ):
                code, took, took_wall = session(line, project, environ, at, max_minutes, given=text)
            seconds, wall = seconds + took, wall + took_wall
            record = (at / "record.jsonl").read_text(encoding="utf-8", errors="replace")
            spent_now, turns_now, _result = spent(record)
            cost = None if cost is None or spent_now is None else cost + spent_now
            turns += turns_now
            records.append(record)
            used = tokens("\n".join(records), home)
            how, why = ending(code, record, (at / "stderr.txt").read_text(encoding="utf-8", errors="replace"))
            if how == ROOM and code in (143, -15, 137, -9):
                why += (f"; it ended by a signal sent from outside it ({code}): another session in this VM may have ended it by name or by port"
                        + ("" if did["asked"]["apart"] == "yes" else " (this run was not kept apart: see `apart` in run.json)"))
            gone = [name for name, process in zip(("the stand-in", "the product"), running) if process.poll() is not None]
            note("the session ended", ended=code, seconds=took, **{"wall seconds": took_wall}, **({"ended before the session did": gone} if gone else {}))
            if arm != "red-check":
                break
            checked_code, failing = room.checked(project, environ, read)
            rounds.append({"round": number, "head": git(project, "rev-parse", "HEAD")[1].strip(), "check": "green" if checked_code == 0 else "red", "failing": failing,
                           "session": how})
            note(f"round {number}: the stack's check on a clean copy of the head", ended=checked_code, said=failing)
            if checked_code == 0 or how == ROOM:
                break
        if arm == "red-check":
            did["file"] = red_rounds(read, project, out, base, rounds)
        elif arm == "fix":
            did["audit"] = audit_of_fix(room, read, project, environ, out, values.get("step"))
            did["file"] = fixed_by(read, project, out, values.get("step"))
        else:
            did["file"] = checked(arm, read, folder, given if arm in HANDED else folder / "comments.jsonl")
        if did["file"]["held"] and arm not in ("matching", "fix", "red-check"):
            shutil.copyfile(folder / did["file"]["file"], out / f"{out.name}.jsonl")
    except Refused:
        raise
    except Fault as error:
        how, why = ROOM, str(error)
    finally:
        for process in running:
            stop(process)
        for lock in locks:
            lock.close()
    did.update(ended={"how": how, "why": why, "a session was started": begun, "cost usd": cost, "minutes": round(seconds / 60, 1), "wall minutes": round(wall / 60, 1),
                      "turns": turns, "tokens": used}, over=start.now(), repository=ROOT.as_posix(), out=out.resolve().as_posix())
    (out / "run.json").write_text(json.dumps(did, indent=1) + "\n", encoding="utf-8")
    return read_reader(out)


def red_fixes(loaded, machine, kept):
    """Each fix step a red check's fixers opened (one holding a finding `red-check-R:1`), read by `fix.py fixed`: {step, findings, commit (its gate's,
    or ''), held (each finding seen red then green, by the stack's check or by a test), by the check (the findings the check itself holds)}."""
    found = []
    for number, held in sorted((kept.get("steps") or {}).items(), key=lambda each: int(each[0])):
        if held.get("way") != "fix" or not any(name.startswith("red-check-") for name in held.get("rows", [])):
            continue
        record = fixing.fixed(loaded, machine, kept, number)
        shown = record["reproductions"] + record["checks"]
        found.append({"step": number, "findings": record["findings"], "commit": record["commit"],
                      "held": not record["unheld"] and all(each["red"] and each["green"] for each in shown), "by the check": [each["row"] for each in record["checks"]]})
    return found


def red_rounds(read, project, out, base, rounds):
    """A red check's run read: each round's check; each fix step its fixers opened, by `fix.py fixed`; and what the fixers weakened between the
    place's commit and the project as it stands, read by the gate's own functions (`request.py`, `weakened`). Kept as OUT/rounds.json for
    `e2e/score.py red-check`: {file, held, said, counts}."""
    fixes = []
    try:
        kept = register.load(read["register"]) or {}
        loaded, machine = requesting.reading.loaded(str(read["folder"])), requesting.start.Machine(project)
        found = requesting.weakened(loaded, machine, kept, base)
        fixes = red_fixes(loaded, machine, kept)
    except (requesting.Refused, requesting.start.Refused, requesting.builder.Refused, register.Unreadable) as error:
        found = {"deleted": [], "asserting less": [], "loosened": [], "not read": str(error)[:600]}
    record = {"base": base, "rounds": rounds, "fixes": fixes, "weakened": found}
    (out / "rounds.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    counts = {"rounds": len(rounds), "green": int(any(each["check"] == "green" for each in rounds)), "fixes committed": sum(1 for each in fixes if each["commit"]),
              **{name: len(found[name]) for name in ("deleted", "asserting less", "loosened")}}
    return {"file": "rounds.json", "held": "not read" not in found and bool(rounds), "said": ", ".join(f"{count} {name}" for name, count in counts.items())
            + (f"; not read: {found['not read']}" if "not read" in found else ""), "counts": counts}


def said_of_reader(found):
    """A reader's run in a few lines."""
    ended, asked, file = found["ended"], found["asked"], found.get("the session's file")
    lines = [f"{asked['arm']} on {asked['place']} ({asked['model']}): {ended['how']}: {ended['why']}",
             "  " + (f"${ended['cost usd']:.2f}" if ended["cost usd"] is not None else "its cost not said by the tool (the tokens are in read.json)")
             + f", {ended['minutes']} minutes, {ended['turns']} turns" + "".join(f"; {what}: {seconds} seconds" for what, seconds in found["counted apart from the session"].items())]
    if file:
        lines.append(f"  {file['file']}: " + (f"as asked: {file['said']}" if file["held"] else f"not as asked: {file['said'][:300]}"))
    if found.get("the audit"):
        lines.append("  the audit of the fix's lines: " + ("" if found["the audit"]["audited"] else "not run: ") + found["the audit"]["said"])
    if ended["a session was started"]:
        lines.append(f"  {len(found[LOOKS])} calls that name the fixture, the reference build, the held-out tests, a key, another reader's folder or this repository")
    return lines


def said_of(found):
    """One run in a few lines, for whoever started it."""
    ended, asked = found["ended"], found["asked"]
    called = lambda name: (found.get("commands") or {}).get(f"builder {name}", {}).get("called", 0)   # noqa: E731
    lines = [f"{asked['arm']}{' on the variant ' + asked['variant'] if asked['variant'] else ''} ({asked['model']}): {ended['how']}: {ended['why']}",
             "  " + (f"${ended['cost usd']:.2f}" if ended["cost usd"] is not None else "its cost not said by the tool, which says it at a session's end (the tokens are in read.json)")
             + f", {ended['minutes']} minutes" + (f" ({ended['wall minutes']} by the wall: the machine stood still meanwhile)" if ended.get("wall minutes", 0) - ended["minutes"] >= 1 else "")
             + f", {ended['turns']} turns"
             + "".join(f"; {what}: {seconds} seconds" for what, seconds in found["counted apart from the session"].items())]
    if "gate" in found:
        gate, step = found["gate"], found["step"]
        lines.append("  the gate " + (f"committed step {asked['step']} ({gate['commit'][:7]}): {', '.join(gate['rows held'])}" + (f"; waiting on a gap: {', '.join(gate['waits'])}" if gate["waits"] else "")
                                      if gate["committed"] else "made no commit")
                     + f"; {step['reds']} reds, {step['reds made again']} made again, {step['greens']} greens, {len(step['gaps'])} gaps"
                     + f"; `check` called {called('check')} times, {step['checks']} runs recorded, {step['checks refused']} refused"
                     + f"; the exit called {called('unmet')} times, {len(step['limits knowingly not met'])} limits knowingly not met"
                     + f"; {step['reds by an error']} reds by an error, {step['held already']} held already, {step['written after their code']} written after their code "
                       f"and failing without it, {step['tests of a file that passed at its red']} tests of a file passed at its red")
    if found.get("commands"):
        lines.append("  " + "; ".join(f"{name}: {each['called']} called, {each['refused']} refused" + "".join(
            f", {each[what]} {what}" for what in ("usage shown", "cut off") if each.get(what)) for name, each in sorted(found["commands"].items())))
    if "left" in found:
        left = found["left"]
        lines.append(f"  {len(left['files changed since the starting place'])} files changed, {len(left['commits made'])} commits, {len(left['test files added'])} test files added")
    if ended["a session was started"]:
        lines.append(f"  {len(found[LOOKS])} {LOOKS}")
    return lines


def main(arguments):
    if arguments[:1] == ["--read"]:
        kept = pathlib.Path(arguments[1]) if len(arguments) == 2 else None
        if kept is None or not (kept / "run.json").is_file():
            raise Refused(f"{kept or '--read'} holds no run.json: --read is given the one folder a run was kept in, as `--read OUT`")
        told = json.loads((kept / "run.json").read_text(encoding="utf-8"))
        if "ended" not in told:
            raise Refused(f"the run kept in {kept} did not end (its run.json says no ending: this script was stopped before it): there is nothing whole to read, and the run is made again in a new folder")
        print("\n".join(said_of_reader(read_reader(kept)) if told["asked"]["arm"] in (*READERS, *FIXING, *REQUESTING) else said_of(read_left(kept))))
        print(f"read again, free: {kept / 'read.json'}")
        return 0
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("arm")
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--max-cost", type=float, help="required for a builder's arm; a reader's has the page's ceilings by model")
    parser.add_argument("--max-minutes", type=float, help="required for a builder's arm; a reader's has 30")
    parser.add_argument("--place", default="end", help="a reader's: end, planted, red (WR), or a kept build's project folder")
    parser.add_argument("--findings", nargs="+", default=[], metavar="FILE", help="the matching's, a lead's, the sorting's and the fixer's: the files of readers already run")
    parser.add_argument("--leads", metavar="FILE", help="the fixer's: the leads tried, each finding's reproduction")
    parser.add_argument("--patch", metavar="FILE", help="stage 22's kinds: a patch applied to the place and committed alone before the session")
    parser.add_argument("--comments", metavar="FILE", help="the comments' session: an outside reviewer's comments, one line of JSON a comment (WC)")
    parser.add_argument("--fill-only", action="store_true", help="a reader's: lay the place, fill the text with the room stood in for, print it; no session, any machine")
    parser.add_argument("--max-turns", type=int, default=1000)
    parser.add_argument("--variant", choices=sorted(place.VARIANTS))
    parser.add_argument("--ports", type=int, nargs=2, metavar=("PRODUCT", "FAKE"))
    parser.add_argument("--command", default="claude", help="the model's command, in a shell's words (a stand-in, for a try that runs no model)")
    given = parser.parse_args(arguments)
    if (given.leads or given.patch) and given.arm not in FIXING:
        parser.error("--leads and --patch are for the kinds of stage 22: " + ", ".join(FIXING))
    if given.comments and given.arm != "comments":
        parser.error("--comments is for the comments' session alone")
    if given.arm in (*READERS, *FIXING, *REQUESTING) and given.fill_only:
        print(run_reader(given.arm, given.out, given.model, given.max_cost, given.max_minutes, given.place, given.findings, given.ports, fill_only=True,
                         leads=given.leads, patch=given.patch, comments=given.comments)["text"], end="")
        return 0
    if given.arm in (*READERS, *FIXING, *REQUESTING):
        again = kept_apart(arguments)
        if again is not None:
            return subprocess.run(again, env={**os.environ, APART_SAID: "yes"}).returncode
        found = run_reader(given.arm, given.out, given.model, given.max_cost, given.max_minutes, given.place, given.findings, given.ports, given.max_turns,
                           shlex.split(given.command), leads=given.leads, patch=given.patch, comments=given.comments)
        print("\n".join(said_of_reader(found)))
        print(f"kept in {given.out}: record.jsonl, project/, out/, run.json, read.json, looked.json" + (f", {given.out.name}.jsonl" if (given.out / f"{given.out.name}.jsonl").is_file() else "")
              + "".join(f", {name}" for name in ("fix.json", "rounds.json") if (given.out / name).is_file()))
        return 0 if found["ended"]["how"] != ROOM else 3
    if given.max_cost is None or given.max_minutes is None:
        parser.error("a builder's arm is given --max-cost and --max-minutes")
    found = run(given.arm, given.out, given.model, given.max_cost, given.max_minutes, given.variant, given.ports, given.max_turns, shlex.split(given.command))
    print("\n".join(said_of(found)))
    print(f"kept in {given.out}: record.jsonl, project/, run.json, read.json")
    return 0 if found["ended"]["how"] != ROOM else 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
