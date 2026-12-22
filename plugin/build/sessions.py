#!/usr/bin/env python3
"""How a session of a build is run, shared by the script that conducts a build (`conduct.py`: step 0, the cut, each step and the end) and the
evaluation's runner (`e2e/build_run.py`): which model each kind runs on and its minutes' guard, the ports a run holds, a namespace of processes of its own, one session
started and waited for with its text on its standard input, what it cost read from the tool's own result line, and the room a session is run in.

    python3 -I sessions.py room SPEC      the room of one session, as `conduct.py` starts it (inside a namespace of processes of its own where the
                                          machine can make one): SPEC, a file of JSON, names the session's folder and its command, and where there
                                          is one, the product's start command, the settings it is started with, the port it answers at, the file
                                          what it prints goes to and the file its process id is written to. The product is started and waited for
                                          at its port; then the session's command is run in the folder, on this command's own standard input and
                                          output; then the product is stopped, whatever ended the session. The exit is the session's, or 125 where
                                          the product gave no answer at its port (said on the standard error)

A session is any shell's line: what it is (the tool, its text, its model) is the line's and its environment's. Its record is what it printed, kept
as `record.jsonl`; where that record holds the tool's own result line (`claude -p --output-format stream-json`), the session's cost and how it ended
are read from it, and never from what the session said of itself.

No model, no cost.
"""
import contextlib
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

# Which model each kind of session of the end runs on: one table, the owner's (`DECISIONS.md`, 124 and 127). The lead and the sorting ran on
# Sonnet in their cases (126) and are put there.
SONNET, OPUS = "claude-sonnet-5-5", "claude-opus-5-5"
# The builder of a step is on Sonnet: its text was adopted there and its bar met there, five rounds (decisions 106 and 111 to 118). Step 0 and the cut
# have no text yet and no decision of their own: they are put with the builder, whose work they are nearest, until their texts are tried.
MODELS = {"cold": SONNET, "walk": SONNET, "tests": SONNET, "code": SONNET, "structure": SONNET, "security": OPUS, "reliability": SONNET,
          "accessibility": SONNET, "matching": SONNET, "lead": SONNET, "sorting": SONNET, "grave": SONNET, "fix": OPUS, "fix-read": SONNET,
          "build": SONNET, "step0": SONNET, "cut": SONNET}
# One ceiling of minutes for every kind of session the build starts, and no ceiling of money: a guard that ends a session that has hung, and no
# limit on its work. Met in the owner's real build (2026-12-21): steps were cut at the minutes' ceiling (30, up to 90 for a large step) and the
# money's that grew with it, each taken up again by a second session; the owner asked for the limits to go. Four hours is several times the
# longest step a build has taken; what catches a hang sooner is the shell's own wait on each command (below) and the machine's clock beside the
# wall's (`session`).
STALL_MINUTES = 240
# A builder's shell gives one command five minutes where the command asks no other, and thirty at most where it does. Met in the four arms' first
# pass (2026-12-19): two sessions sat thirty minutes each on a bare `node --test` held open by a process a test left running, under a wait of an hour.
# The commands that rightly take longer are the build's own: a step's gate or a principles commit (a clean copy installed and checked, each unit
# test file run with its coverage, the product started), step 0's proof (the journey tool's browser installed, a minute to three) and a mutation of
# the step as it stands (as long as the step's audit, minutes): each asks its wait (`timeout`), up to the most.
SHELL_WAIT_DEFAULT = 300000
SHELL_WAIT = 1800000
# A reader's shell gives one command five minutes at most: met in the readers' second round (2026-12-13), a cold reader started the product in
# the foreground in one call, it never returned, and the run sat at the shell's hour until its own thirty minutes were up, with no findings
# written. Five minutes is many times what the slowest command a reader needs takes here (the tests whole, about a minute; an install from the
# run's cache, seconds); a command past it is ended by the shell and the session goes on.
READER_SHELL_WAIT = 300000
# A run of the end runs inside a namespace of processes of its own: what its session ends by name (`pkill -f`) or by port (`fuser -k`) cannot be
# another run's session, product, stand-in or the shell that started them. `--map-root-user` needs no right the user lacks where the kernel lets a
# user make a namespace; `--kill-child` ends the run inside when this one ends.
ON_ITS_OWN = ["unshare", "--user", "--map-root-user", "--pid", "--fork", "--kill-child", "--mount-proc"]
PORTS = range(8600, 9000)                    # where ports are looked for when none is named
HELD = "kd-build-run-ports"                  # a folder of the machine's temporary folder: one lock a port, held while its run lasts
MARK = re.compile(r"\[\[([a-z ]+)\]\]")
NO_ANSWER = 125                              # the room's exit where the product gave no answer at its port
FINISHED, MONEY, MINUTES, TURNS = "finished", "the money's ceiling", "the minutes' ceiling", "the turns' ceiling"
CEILINGS = {"error_max_budget_usd": MONEY, "error_max_turns": TURNS}
SKIPPED = {".git", ".venv", "venv", "node_modules", "__pycache__"}       # never read for a port, never copied for a room


class Taken(Exception):
    """No port could be held: `port` is a port asked for that is not this run's to take, or None where too few are free among `among`."""

    def __init__(self, port, among):
        super().__init__(f"port {port} is not this run's to take" if port is not None else f"no free ports from {among[0]} to {among[-1]}")
        self.port, self.among = port, among


def ceilings(max_cost=None, max_minutes=None):
    """(the money's ceiling in dollars, the minutes'): no money's ceiling unless one is given (None: the tool is handed none), and the stall guard
    (`STALL_MINUTES`) for the minutes unless others are given. The same for every kind of session."""
    return max_cost, (STALL_MINUTES if max_minutes is None else max_minutes)


def quoted(word):
    """A word as a shell of this machine reads it whole."""
    return subprocess.list2cmdline([word]) if os.name == "nt" else shlex.quote(word)


def listed(found):
    """The findings handed, one a line, each by its name with what its reader wrote: a text's `[[leads]]` and `[[confirmed]]`."""
    lines = []
    for name, each in found.items():
        if "item" in each:
            lines.append(f"- `{name}`: the walk's item {each['item']} does not hold: {each['did']}")
        else:
            shown = (f"shown by `{each['command']}`, " + ("run" if each["ran"] else "not run")) if each["command"].strip() else "no command given"
            lines.append(f"- `{name}`: at {each['place']}: {each['meets']} ({shown}" + ("; grave" if each["grave"] else "") + ")")
    return "\n".join(lines)


def marks(text):
    """The places a text marks, each once."""
    return sorted(set(MARK.findall(text)))


def fill(text, values):
    """A text with each marked place filled; ([the marks it has no value for], the text). A place alone on its line that is filled with nothing
    takes its line with it, and a blank line it leaves beside another, so that a clause that does not apply to a build leaves no gap."""
    unknown = [each for each in marks(text) if each not in values]
    lines, kept = text.split("\n"), []
    for at, line in enumerate(lines):
        alone = MARK.fullmatch(line.strip())
        if alone and values.get(alone.group(1)) == "":
            if kept and not kept[-1].strip() and at + 1 < len(lines) and not lines[at + 1].strip():
                kept.pop()
            continue
        kept.append(line)
    return unknown, MARK.sub(lambda found: values.get(found.group(1), found.group(0)), "\n".join(kept))


# --- the ports: two runs side by side share none ----------------------------------------------------------------------

def answers(port):
    """Whether anything answers at a port of this machine."""
    try:
        socket.create_connection(("127.0.0.1", int(port)), timeout=1).close()
    except OSError:
        return False
    return True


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


def claim(answering=answers, asked=None, folder=None, among=PORTS, never=(), count=2):
    """(the run's ports, the locks that hold them). Named ports are held or Taken is raised; with none named, the first `count` that no run holds, that
    nothing answers at and that are not among `never`."""
    folder = pathlib.Path(folder or pathlib.Path(tempfile.gettempdir()) / HELD)
    taken, locks = [], []
    for port in (asked or among):
        if len(taken) == count:
            break
        lock = None if str(port) in {str(each) for each in never} or port in taken else hold(port, folder)
        if lock is not None and answering(port):
            lock.close()
            lock = None
        if lock is None and asked:
            for each in locks:
                each.close()
            raise Taken(port, among)
        if lock is not None:
            taken.append(int(port))
            locks.append(lock)
    if len(taken) < count:
        for each in locks:
            each.close()
        raise Taken(None, among)
    return taken, locks


def own_number(number):
    return re.compile(rf"(?<![0-9A-Za-z.]){number}(?![0-9A-Za-z.])")


BOUND = re.compile(r"(?:127\.0\.0\.1|localhost|0\.0\.0\.0):(\d{4,5})\b|(?<![A-Za-z])port\w*[\"']?\s*[=:]\s*[\"']?(\d{4,5})\b", re.I)
BOUND_KINDS = (".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".json", ".toml", ".rb", ".go", ".rs", ".java", ".kt", ".php", ".cs", ".ex", ".exs")


def bound_by(project, also=()):
    """The ports a project's tests name, read as text: a fixed address (`http://127.0.0.1:8601`) or a number given a name that holds `port`
    (`FAKE_PORT = 8601`), in the files under `tests/`, and in the files `also` names (its entries, its register). Where a fake of an outside system
    binds, written once and kept. Not seen: a port built at run time, or named in another kind of file."""
    project, found = pathlib.Path(project), set()
    tests = [path for path in (project / "tests").rglob("*") if path.is_file() and path.suffix in BOUND_KINDS] if (project / "tests").is_dir() else []
    for path in [*tests, *(project / each for each in also)]:
        if path.is_file():
            found |= {int(a or b) for a, b in BOUND.findall(path.read_text(encoding="utf-8", errors="replace"))}
    return sorted(port for port in found if 1024 <= port <= 65535)


# A port written fixed: an address's (`127.0.0.1:8600`), or a number a name holding `port` is given and nothing is added to (`PORT = 8600`, not
# `PORT = 18000 + (process.pid % 1000)`, which the tests' own run moves). Met in the four arms' pass 2: the room took 18000 for a bound port and wrote
# every standalone 18000 in the copy anew, prices in pence among them.
FIXED = re.compile(r"(?:127\.0\.0\.1|localhost|0\.0\.0\.0):(\d{4,5})(?![\d.])|"
                   r"(?<![A-Za-z])port\w*[\"']?\s*[=:]\s*[\"']?(\d{4,5})(?![\d.])(?![\"']?\s*[-+*/%])", re.I)


# A port taken from the register's address (`PORT: new URL(ADDRESS).port`): as fixed as one written, as the address names one port (met in the four
# arms' pass 3: a helper started the product at the address's port, and the rooms' `npm test` failed side by side).
FROM_ADDRESS = re.compile(r"\bURL\s*\([^)\n]*address[^)\n]*\)\s*\.port\b|\baddress\w*\s*\)?\s*\.port\b|\burlsplit\([^)\n]*address[^)\n]*\)\.port\b", re.I)
ADDRESS_PORT = "the register's address's"


def fixed_ports(project):
    """[(a file under `tests/`, its line, the port)] for each port the tests write fixed (`FIXED`), or take from the register's address
    (`FROM_ADDRESS`, the port said as `ADDRESS_PORT`), read as text: where two runs of the tests side by side, or a run beside the product, meet at one
    port."""
    project, found = pathlib.Path(project), []
    tests = sorted(path for path in (project / "tests").rglob("*") if path.is_file() and path.suffix in BOUND_KINDS) if (project / "tests").is_dir() else []
    for path in tests:
        if any(part in SKIPPED for part in path.relative_to(project).parts):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            found += [(path.relative_to(project).as_posix(), number, int(a or b)) for a, b in FIXED.findall(line) if 1024 <= int(a or b) <= 65535]
            found += [(path.relative_to(project).as_posix(), number, ADDRESS_PORT)] if FROM_ADDRESS.search(line) else []
    return found


def move_written_port(folder, old, new, skipped=SKIPPED):
    """The port `old` written as `new` where the text writes it as a port (`FIXED`), and nowhere else, in every text file under `folder` but those
    `skipped`: [the files changed]. A number that is no port (a price, a count) is never touched."""
    moved = []

    def anew(hit):
        number = hit.group(1) or hit.group(2)
        if int(number) != old:
            return hit.group(0)
        at = hit.start(1 if hit.group(1) else 2) - hit.start(0)
        return hit.group(0)[:at] + str(new) + hit.group(0)[at + len(number):]
    for where, inner, names in os.walk(folder):
        inner[:] = [name for name in inner if name not in skipped]
        for name in names:
            path = pathlib.Path(where) / name
            try:
                text = path.read_bytes().decode("utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            changed = FIXED.sub(anew, text)
            if changed != text:
                path.write_bytes(changed.encode("utf-8"))
                moved.append(path)
    return moved


def move_port(folder, old, new, skipped=SKIPPED):
    """The port `old` written as `new` in every text file under `folder` (but those `skipped` and a project's own data): [the files changed]."""
    moved, pattern = [], own_number(old)
    for where, inner, names in os.walk(folder):
        inner[:] = [name for name in inner if name not in skipped]
        for name in names:
            path = pathlib.Path(where) / name
            try:
                text = path.read_bytes().decode("utf-8")
            except (OSError, UnicodeDecodeError):
                continue
            if pattern.search(text):
                path.write_bytes(pattern.sub(str(new), text).encode("utf-8"))
                moved.append(path)
    return moved


# --- a namespace of processes of its own -------------------------------------------------------------------------------

def apart(environ=None, line=None):
    """(whether this machine can keep a run apart, why not): a namespace of processes of its own, made by `unshare` without any right the user
    lacks (a user namespace mapped to the user), so that what one run's session ends by name or by port cannot be another run's."""
    line = ON_ITS_OWN if line is None else line
    if not shutil.which(line[0]):
        return False, f"`{line[0]}` is not on this machine"
    try:
        done = subprocess.run([*line, "true"], capture_output=True, timeout=30, env=environ, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError) as error:
        return False, f"`{' '.join(line)}` could not be run: {error}"
    said = (done.stdout + done.stderr).decode("utf-8", "replace").strip().splitlines()
    return (done.returncode == 0), (said[-1] if said else f"it ended {done.returncode}") if done.returncode else ""


# --- one session ---------------------------------------------------------------------------------------------------------

def session(line, project, environ, out, minutes, given=None):
    """One session, its record written as it comes: (how the command ended, or None where this script stopped it at the minutes' ceiling; the seconds it ran,
    by a clock that stops when the machine does; the seconds by the wall clock). Whatever it started is stopped with it. `line` is a list of words, or a
    shell's line where it is one string.

    Two clocks, and both kept: met in the pilot, a machine that stood still for 12.8 minutes. The minutes' ceiling and `minutes` are the first, which
    counts only the time the machine ran; the second is what a command's seconds are set beside.

    `given`, where there is one, is the session's text, handed on its standard input: a reader's run keeps the text off the session's command line.
    """
    group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
    began, wall, late = time.monotonic(), time.time(), False
    alive = hold(LIVE, out)          # held while the session lasts, let go however this process ends: `next` asks it whether the session is alive
    (out / ENDED).unlink(missing_ok=True)
    (out / BEGAN).write_text(json.dumps({"began": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(wall)), "minutes": minutes}) + "\n", encoding="utf-8")
    with open(out / "record.jsonl", "wb") as record, open(out / "stderr.txt", "wb") as errors:
        process = subprocess.Popen(line, cwd=project, env=environ, stdin=subprocess.DEVNULL if given is None else subprocess.PIPE, stdout=record, stderr=errors,
                                   shell=isinstance(line, str), **group)
        if given is not None:
            with contextlib.suppress(OSError):
                process.stdin.write(given.encode("utf-8"))
                process.stdin.close()
        try:
            code = process.wait(timeout=None if minutes is None else minutes * 60)
        except subprocess.TimeoutExpired:
            code, late = None, True
        finally:
            stop(process)
            (out / ENDED).write_text(json.dumps({"ended": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "code": None if late else process.returncode}) + "\n",
                                     encoding="utf-8")
            if alive is not None:
                alive.close()
    keep_outside(out, project, environ, wall)
    return (None if late else code), round(time.monotonic() - began, 1), round(time.time() - wall, 1)


LIVE = "session"         # the lock a session's folder holds while it runs (`session.lock`)
BEGAN, ENDED = "began.json", "ended.json"     # in a session's folder: when it began and its minutes' ceiling; when it ended and how


def is_alive(folder, name=LIVE):
    """Whether the lock `name.lock` in a folder is held by a process that lives: None where there is no such lock (nothing was ever held there)."""
    folder = pathlib.Path(folder)
    if not (folder / f"{name}.lock").is_file():
        return None
    held = hold(name, folder)
    if held is None:
        return True
    held.close()
    return False


def turns(record):
    """The turns a session has taken so far, by its record as it is written (`record.jsonl`): each message of the model's."""
    try:
        with open(record, "rb") as lines:
            return sum(1 for line in lines if b'"type":"assistant"' in line.replace(b" ", b""))
    except OSError:
        return 0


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


END_MARK = "KD_END_ROOM"        # in the environment of each of the end's sessions, and so of everything it starts: the room it was started from


def left_from(mark, value_prefix, proc="/proc"):
    """The processes still running whose environment says `mark=...` beginning with `value_prefix`, or whose folder is under it, each ended now:
    [their ids]. Met in the four arms' pass 4: a reader's own product (`node src/server.js`), started from its room into a session of its own, outlived the session whose group was ended
    with it. Read where the machine shows each process's environment (`/proc`, Linux); elsewhere nothing is found, and nothing said."""
    root, found = pathlib.Path(proc), []
    if not root.is_dir():
        return []
    for each in root.iterdir():
        if not each.name.isdigit() or int(each.name) == os.getpid():
            continue
        try:
            environ = (each / "environ").read_bytes().split(b"\0")
        except OSError:
            continue
        try:
            where = os.readlink(each / "cwd")          # one started with an environment of its own still runs in its room
        except OSError:
            where = ""
        if any(line.startswith(f"{mark}={value_prefix}".encode("utf-8")) for line in environ) or where.startswith(value_prefix):
            found.append(int(each.name))
    for pid in found:
        for sign in (signal.SIGTERM, getattr(signal, "SIGKILL", signal.SIGTERM)):      # Windows has no SIGKILL
            with contextlib.suppress(OSError):
                os.kill(pid, sign)
            time.sleep(0.2)
    return found


# --- what a session of the build is held to: guards and a look afterwards, not a lock (the owner's decision of 2026-12-22) ----------------

# The code host's and the cloud accounts' sign-ins a session is started without: its tokens, the agent that signs `git` over ssh, and each tool's own
# folder of sign-ins pointed at an empty one of the session's. The model's own sign-in is left as it is: the cloud of a session signed in through
# Bedrock or Vertex keeps its own.
WITHHELD = ("GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN", "GIT_ASKPASS", "SSH_ASKPASS", "SSH_AUTH_SOCK")
GOOGLE = ("GOOGLE_APPLICATION_CREDENTIALS", "CLOUDSDK_CONFIG", "CLOUDSDK_AUTH_ACCESS_TOKEN_FILE")
EMPTY = "no-sign-in"            # in the session's folder: the empty folders and files its tools are pointed at
WORKTREE = "KD_WORKTREE"        # in a session's environment: the build's worktree, where it works and what its record is read against


def withheld(environ, folder, worktree=None):
    """A session's environment without the code host's or cloud accounts' sign-ins (`WITHHELD`, `AWS_*`, Google's, Azure's), each tool's folder of
    sign-ins pointed at an empty one in the session's `folder`, its model named for the model's command (`ANTHROPIC_MODEL` from `KD_MODEL`), and the
    build's worktree named (`KD_WORKTREE`). The build's own scripts keep the owner's environment: they send the branch and open the pull request."""
    empty = pathlib.Path(folder) / EMPTY
    for name in ("gh", "gcloud", "azure"):
        (empty / name).mkdir(parents=True, exist_ok=True)
    for name in ("aws-config", "aws-credentials"):
        (empty / name).touch()
    bedrock, vertex = environ.get("CLAUDE_CODE_USE_BEDROCK"), environ.get("CLAUDE_CODE_USE_VERTEX")
    kept = {name: value for name, value in environ.items()
            if name not in WITHHELD and not (name.startswith("AWS_") and not bedrock) and not (name in GOOGLE and not vertex) and not name.startswith("AZURE_")}
    kept.update(GH_CONFIG_DIR=str(empty / "gh"), AZURE_CONFIG_DIR=str(empty / "azure"))
    if not bedrock:
        kept.update(AWS_CONFIG_FILE=str(empty / "aws-config"), AWS_SHARED_CREDENTIALS_FILE=str(empty / "aws-credentials"))
    if not vertex:
        kept.update(CLOUDSDK_CONFIG=str(empty / "gcloud"))
    if kept.get("KD_MODEL"):
        kept["ANTHROPIC_MODEL"] = kept["KD_MODEL"]
    if worktree is not None:
        kept[WORKTREE] = str(pathlib.Path(worktree).resolve())
    return kept


OUTSIDE = "outside.json"        # in a session's folder: what its record named outside the worktree, its records and the system's temporary folder
WRITES = ("Edit", "Write", "NotebookEdit", "MultiEdit")
ABSOLUTE = re.compile(r"(?<![\w.~$/:-])(/[^\s'\"`;|&<>()]+|[A-Za-z]:[\\/][^\s'\"`;|&<>()]*)")
SUDO = re.compile(r"(?:^|[;&|(]\s*|\s)sudo\b")


def outside(record, roots, began):
    """What a session's record shows it named outside `roots`: {"named": [each path an Edit or Write gave, or a Bash command named by its full
    path], "sudo": [each Bash command with `sudo`], "changed": [each named path changed since `began`, a time of the clock, as its file says]}.
    A command's words are only a guess at what it touched, so this is a look, never a stop."""
    roots = [pathlib.Path(root).resolve() for root in roots if root]
    named, sudo = {}, []
    for event in events(record):
        content = (event.get("message") or {}).get("content") if event.get("type") == "assistant" else None
        for each in content if isinstance(content, list) else []:
            if not isinstance(each, dict) or each.get("type") != "tool_use":
                continue
            given = each.get("input") or {}
            paths = [given.get("file_path") or given.get("notebook_path") or ""] if each.get("name") in WRITES else []
            if each.get("name") == "Bash":
                command = str(given.get("command") or "")
                paths = ABSOLUTE.findall(command)
                if SUDO.search(command):
                    sudo.append(command[:300])
            for path in paths:
                try:
                    whole = pathlib.Path(path).expanduser().resolve()
                except (OSError, ValueError):
                    continue
                if path and not any(whole == root or root in whole.parents for root in roots):
                    named.setdefault(whole.as_posix(), each.get("name"))
    changed = []
    for path in named:
        try:
            if pathlib.Path(path).stat().st_mtime >= began:
                changed.append(path)
        except OSError:
            continue
    return {"named": [{"path": path, "by": tool} for path, tool in named.items()], "sudo": sudo, "changed": changed}


def keep_outside(out, project, environ, began):
    """What `outside` finds in the session's record, kept in its folder where it found anything: the build's records, said to nobody but where a
    named path was changed (`changed_outside`)."""
    record = out / "record.jsonl"
    if not record.is_file():
        return
    found = outside(record.read_text(encoding="utf-8", errors="replace"), [project, environ.get(WORKTREE), tempfile.gettempdir()], began)
    if found["named"] or found["sudo"]:
        (out / OUTSIDE).write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")


def changed_outside(made):
    """[{"session", "path"}] of every path a session of the build named outside its worktree and changed, from the records under `made`."""
    found = []
    for path in sorted(pathlib.Path(made).rglob(OUTSIDE)) if pathlib.Path(made).is_dir() else []:
        try:
            held = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        found += [{"session": path.parent.relative_to(made).as_posix(), "path": each} for each in held.get("changed") or []]
    return found


# --- how it ended, and what it cost ---------------------------------------------------------------------------------------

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
    what a session cost only at its end: for one this script stopped, the cost is None.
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


def ended(code, record):
    """(how a session ended, in a few words), from how its command ended and the tool's result line where its record holds one; never from what the
    session said. A money's ceiling is none of the scripts' own: only the tool's (`error_max_budget_usd`, where one was handed it by hand)."""
    _cost, _turns, result = spent(record)
    if code is None:
        return MINUTES, "ended by the script that conducts at its minutes' ceiling"
    if code == NO_ANSWER and result is None:
        return "a fault of the room", "the product gave no answer at its port, so no session was started"
    if result is not None and result.get("subtype") in CEILINGS:
        return CEILINGS[result["subtype"]], f"the tool ended it: {result['subtype']}"
    if code != 0:
        return "ended otherwise", f"its command ended {code}" + (f", the tool's result says {result.get('subtype')}" if result else "")
    return FINISHED, "its command ended 0" + (", and the tool said the session ended of itself" if result else "")


# --- the room -------------------------------------------------------------------------------------------------------------

def waits(port, process, seconds):
    """Whether something answers at the port before the process ends or the seconds are up."""
    end = time.monotonic() + seconds
    while not answers(port):
        if process.poll() is not None or time.monotonic() > end:
            return False
        time.sleep(0.2)
    return True


def room(spec_path):
    """The room of one session, as the page's head says: the session's exit."""
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    if os.name != "nt":
        signal.signal(signal.SIGTERM, lambda *_ignored: sys.exit(143))      # ended from outside: the product is still stopped, below
    product = None
    try:
        if spec.get("start"):
            group = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
            with open(spec["printed"], "wb") as printed:
                product = subprocess.Popen(spec["start"], cwd=spec["folder"], env={**os.environ, **spec.get("settings", {})}, shell=True, stdin=subprocess.DEVNULL,
                                           stdout=printed, stderr=subprocess.STDOUT, **group)
            pathlib.Path(spec["pid"]).write_text(f"{product.pid}\n", encoding="utf-8")
            if not waits(spec["port"], product, spec.get("wait", 60)):
                said = pathlib.Path(spec["printed"]).read_text(encoding="utf-8", errors="replace").strip().splitlines()
                print(f"the product, started by `{spec['start']}`, gave no answer at port {spec['port']}: {said[-1] if said else 'it printed nothing'}", file=sys.stderr)
                return NO_ANSWER
        return subprocess.run(spec["command"], shell=True, cwd=spec["folder"]).returncode
    finally:
        if product is not None:
            stop(product)


def main(arguments):
    if len(arguments) != 2 or arguments[0] != "room":
        print(__doc__)
        return 2
    return room(arguments[1])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
