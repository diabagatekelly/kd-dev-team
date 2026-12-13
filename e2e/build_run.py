#!/usr/bin/env python3
"""One run of the build's pilot: a builder session on step 2 of the playhouse, and what it left read by script.

    python3 -I e2e/build_run.py ARM OUT --model M --max-cost USD --max-minutes N [--variant gap] [--ports A B] [--max-turns T]
    python3 -I e2e/build_run.py --read OUT        a kept run read again into OUT/read.json: no session, no cost, on any machine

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
import shlex
import shutil
import signal
import socket
import subprocess
import sys
import tempfile
import time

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
MARK = re.compile(r"\[\[([a-z ]+)\]\]")
PORTS = range(8600, 9000)                    # where two ports are looked for when none is named
HELD = "kd-build-run-ports"                  # a folder of the machine's temporary folder: one lock a port, held while its run lasts
INSTALL_WAIT = 600                           # seconds the stack's install is given
SHELL_WAIT = 3600000                         # milliseconds the session's shell gives one command: kept as in the pilot's first part, when the gate's audit ran for many minutes
ALSO_LAID = ("library/library.json", "startup/machine.sh")       # what the laid scripts read that is no module of theirs
FINISHED, MONEY, MINUTES, TURNS, ROOM = "finished", "the money's ceiling", "the minutes' ceiling", "the turns' ceiling", "a fault of the room"
CEILINGS = {"error_max_budget_usd": MONEY, "error_max_turns": TURNS}
ASSERTS = re.compile(r"\bassert\w*\b|\bexpect\(|\.should\b")       # an assertion, by its usual words: a pattern, and said to be one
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


def lay_scripts(folder):
    """The build's scripts laid where a session can call them: `builder.py` and `start.py`, each a few lines that keep a line a call and run the script
    itself, which is under `kd/` with every file it loads, in the folders the repository has them in. Nothing else of the repository is laid: no test,
    no case, no fixture. The files laid, by their path under `folder`."""
    laid = []
    for path in [*modules_of(builder), *(ROOT / name for name in ALSO_LAID)]:
        target = folder / "kd" / path.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        laid.append(target.relative_to(folder).as_posix())
    for name in ("builder", "start"):
        (folder / f"{name}.py").write_text(WRAPPER.replace("@NAME@", name), encoding="utf-8", newline="\n")
        laid.append(f"{name}.py")
    return sorted(laid)


def filled(arm, values):
    """The arm's text with each marked place filled. A mark the run has no value for, or one left unfilled, refuses the run."""
    text = (TEXTS / ARMS[arm]).read_text(encoding="utf-8")
    unknown = sorted({name for name in MARK.findall(text) if name not in values})
    if unknown:
        raise Refused(f"the text {ARMS[arm]} marks a place this runner has no value for ({', '.join('[[' + name + ']]' for name in unknown)}): "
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


def session(line, project, environ, out, minutes):
    """One session, its record written as it comes: (how the command ended, or None where this script stopped it at the minutes' ceiling; the seconds it ran,
    by a clock that stops when the machine does; the seconds by the wall clock). Whatever it started is stopped with it.

    Two clocks, and both kept: met in the pilot, a VM that stood still for 12.8 minutes. The minutes' ceiling and `minutes` are the first, which
    counts only the time the machine ran; each call of the laid scripts is timed by the wall (`seconds` in `calls.jsonl`), and so is `wall minutes`,
    which is what a command's seconds are set beside."""
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    began, wall, late = time.monotonic(), time.time(), False
    with open(out / "record.jsonl", "wb") as record, open(out / "stderr.txt", "wb") as errors:
        process = subprocess.Popen(line, cwd=project, env=environ, stdin=subprocess.DEVNULL, stdout=record, stderr=errors, **group)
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


def looked(record, repository, out):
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
            apart = words.replace(out, "") if out else words
            names = [name for name, pattern in LOOKED.items() if pattern.search(apart)] + (["this repository"] if repository and repository in apart else [])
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
        if "ended" not in json.loads((kept / "run.json").read_text(encoding="utf-8")):
            raise Refused(f"the run kept in {kept} did not end (its run.json says no ending: this script was stopped before it): there is nothing whole to read, and the run is made again in a new folder")
        print("\n".join(said_of(read_left(kept))))
        print(f"read again, free: {kept / 'read.json'}")
        return 0
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("arm")
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--max-cost", type=float, required=True)
    parser.add_argument("--max-minutes", type=float, required=True)
    parser.add_argument("--max-turns", type=int, default=1000)
    parser.add_argument("--variant", choices=sorted(place.VARIANTS))
    parser.add_argument("--ports", type=int, nargs=2, metavar=("PRODUCT", "FAKE"))
    parser.add_argument("--command", default="claude", help="the model's command, in a shell's words (a stand-in, for a try that runs no model)")
    given = parser.parse_args(arguments)
    found = run(given.arm, given.out, given.model, given.max_cost, given.max_minutes, given.variant, given.ports, given.max_turns, shlex.split(given.command))
    print("\n".join(said_of(found)))
    print(f"kept in {given.out}: record.jsonl, project/, run.json, read.json")
    return 0 if found["ended"]["how"] != ROOM else 3


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
