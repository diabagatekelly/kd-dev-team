#!/usr/bin/env python3
"""What the build asks of the machine it runs on: a command run and what it said, git and the build's worktrees, a clean copy of a commit that is
always taken away, the environment a product is started with, a page drawn in this machine's browser, and the code host's own tool with the
pull request's checks watched to a settled result. It reads no plan: what it is given of one is a folder's path.

No command of its own: `build.py` runs it, and the unit tests stand in for the machine at its one seam (`Machine`). No model, no cost.
"""
import contextlib
import datetime
import importlib.util
import json
import os
import pathlib
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time

_HERE = pathlib.Path(__file__).resolve().parent
ROOT = _HERE.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


screens = _load("screens", ROOT / "screens" / "screens.py")       # how the screens stage finds this machine's browser
OPENED, WATCHED = "opened.json", "watched.jsonl"                  # in the build's records: the pull request opened, and each look at its checks


class Refused(Exception):
    """A command refuses: the words say what is wrong and what to do next."""


BUILDING = "building"


def quoted(word):
    """A word as this system's own shell reads it whole: the stack's commands are run by it."""
    return subprocess.list2cmdline([word]) if os.name == "nt" else shlex.quote(word)


def quiet(said):
    """What a command said, without empty lines."""
    return "\n".join(line for line in said.replace("\r\n", "\n").split("\n") if line.strip()).rstrip()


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
    round (2026-12-19): a test's helper started the product through a shell and stopped only the shell, and 895 servers left behind filled the machine's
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
    """Everything the build asks of the machine it is on, in the folder it is given (the owner's project, or the build's worktree): a command run,
    and what it said.

    The one seam of the build's scripts. The tests put a machine of their own in its place."""

    def __init__(self, project, environ=None):
        self.project = pathlib.Path(project)
        self.environ = {**(os.environ if environ is None else environ), "GIT_TERMINAL_PROMPT": "0"}

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        """A command run on this machine, in the project's folder: (how it ended, what it said). `given` is bytes for its standard input.
        `at` is another folder to run it in: a clean copy of a commit.

        A list of arguments, and no shell, for what the scripts run; a shell's line (`shell`) only for the stack's own commands."""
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

    def within(self, folder):
        """The same machine, for another folder: the build's worktree."""
        return type(self)(folder, self.environ)

    def shell(self, command, timeout=1800, at=None):
        """A shell's line run in the build's folder (or in the folder `at`), by this system's own shell: the stack's commands are written for it."""
        return self.here(command, timeout, shell=True, at=at)

    def which(self, name):
        """Where a command is on this machine's path, or None."""
        return shutil.which(name, path=self.environ.get("PATH"))

    def browser(self):
        """The browser of Chrome's kind pages are opened with, as the screens stage finds it, or None."""
        found = screens.browser()
        return None if found == "none" else found



def relative(read, path):
    return pathlib.Path(path).resolve().relative_to(read["project"].resolve()).as_posix()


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


# --- a clean copy of a commit, always taken away ---------------------------------------------------------------
# Every clean copy the scripts make is a git worktree, `copy` in a folder of its own in the machine's temporary folder, under one of these names,
# with the process that made it named in the file MAKER beside it. Met after a real build, 2026-12-26: a check cut off while it ran (its command
# ended by a signal, once by a time limit) left three copies registered as worktrees of the project.
COPIES = ("kd-end-", "kd-audit-", "kd-before-", "kd-clean-")
MAKER = "made-by"
UNRECORDED = 86400        # seconds after which a copy made before its maker was recorded is taken as left behind: no check runs a day


def alive(pid):
    """Whether a process of this number is running on this machine."""
    if pid == os.getpid():
        return True
    if os.name == "nt":       # os.kill would end it there
        import ctypes
        kernel = ctypes.windll.kernel32
        handle = kernel.OpenProcess(0x1000, False, pid)          # PROCESS_QUERY_LIMITED_INFORMATION
        if not handle:
            return kernel.GetLastError() == 5                    # refused: it is there, and another's
        code = ctypes.c_ulong()
        kernel.GetExitCodeProcess(handle, ctypes.byref(code))
        kernel.CloseHandle(handle)
        return code.value == 259                                 # STILL_ACTIVE
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OverflowError:
        return False
    return True


def made_and_running(folder):
    """Whether the process that made a clean copy's folder still runs; where none is named (a copy made before they were), whether it is recent."""
    try:
        return alive(int((folder / MAKER).read_text(encoding="utf-8").strip()))
    except (OSError, ValueError):
        try:
            return time.time() - folder.stat().st_mtime < UNRECORDED
        except OSError:
            return False


def take_away_left(machine):
    """What earlier runs cut off before they could take their clean copies away left of this project: the registrations whose folder is gone,
    pruned, and each copy of these names in the temporary folder whose maker no longer runs, removed with its folder. Nothing else is touched:
    a worktree of another name or place, or of another project, is not listed here. ([the copies taken away], how many registrations pruned)."""
    code, said = machine.git("worktree", "prune", "--verbose")
    pruned = len([line for line in said.splitlines() if line.strip()]) if code == 0 else 0
    code, said = machine.git("worktree", "list", "--porcelain")
    temporary, taken = pathlib.Path(tempfile.gettempdir()).resolve(), []
    for line in said.splitlines() if code == 0 else []:
        if not line.startswith("worktree "):
            continue
        copy = pathlib.Path(line[len("worktree "):].strip())
        folder = copy.parent
        if copy.name != "copy" or not folder.name.startswith(COPIES) or folder.parent.resolve() != temporary or made_and_running(folder):
            continue
        if machine.git("worktree", "remove", "--force", str(copy))[0] == 0:
            shutil.rmtree(folder, ignore_errors=True)
            taken.append(copy)
    return taken, pruned


def stopped(number, _frame):
    """A signal that ends the command, turned into an exit that runs what takes a copy away."""
    raise SystemExit(128 + number)


@contextlib.contextmanager
def temporary_copy(machine, commit, prefix, out=None):
    """A detached worktree of the commit at `copy` in a new folder of the temporary folder named `prefix...`: (its path, how git ended, what it
    said; the path is None where git did not make it). Taken away with its registration however the command ends that Python can catch (an
    error, an interrupt, a signal to end it: a handler stands for the time the copy does, and the one before is put back). What earlier runs left
    is taken away first, said in one line."""
    taken, pruned = take_away_left(machine)
    if taken or pruned:
        print("Taken away first, left by a run cut off before it could: " + ", and ".join(
            ([f"{len(taken)} clean cop{'y' if len(taken) == 1 else 'ies'} ({', '.join(each.as_posix() for each in taken)})"] if taken else [])
            + ([f"{pruned} registration{'' if pruned == 1 else 's'} of a worktree whose folder was gone"] if pruned else [])), file=out or sys.stdout)
    folder = pathlib.Path(tempfile.mkdtemp(prefix=prefix)).resolve()
    handlers = {}
    try:
        if threading.current_thread() is threading.main_thread():
            for name in ("SIGTERM", "SIGHUP"):
                if hasattr(signal, name):
                    handlers[getattr(signal, name)] = signal.signal(getattr(signal, name), stopped)
        (folder / MAKER).write_text(f"{os.getpid()}\n", encoding="utf-8")
        copy = folder / "copy"
        code, said = machine.git("worktree", "add", "--detach", str(copy), commit)
        try:
            yield (copy if code == 0 else None), code, said
        finally:
            if code == 0:
                machine.git("worktree", "remove", "--force", str(copy))
                machine.git("worktree", "prune")
    finally:
        shutil.rmtree(folder, ignore_errors=True)
        for number, before in handlers.items():
            signal.signal(number, before if before is not None else signal.SIG_DFL)


def text_of(read, path):
    """A file's words, or None where it is not there or is no text."""
    try:
        held = (read["project"] / path).read_bytes()
        return None if b"\0" in held else held.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return None


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


BUILDS = "-builds"          # the folder beside the project the builds' worktrees are made in: `<project>-builds/slice-NNN`


def worktree_place(read):
    """Where the build's worktree is made: beside the project, `<project>-builds/<the slice's folder>`, outside the project and any folder git tracks."""
    project = read["project"].resolve()
    return project.parent / f"{project.name}{BUILDS}" / read["folder"].name


def worktrees(machine):
    """[{"path", "head", "branch"}] of every worktree of the project, as `git worktree list --porcelain` lists them, the project's own first; None
    where git could not say."""
    code, said = machine.git("worktree", "list", "--porcelain")
    if code != 0:
        return None
    found = []
    for line in said.splitlines():
        if line.startswith("worktree "):
            found.append({"path": pathlib.Path(line[len("worktree "):]), "head": "", "branch": ""})
        elif found and line.startswith("HEAD "):
            found[-1]["head"] = line[len("HEAD "):].strip()
        elif found and line.startswith("branch "):
            found[-1]["branch"] = line[len("branch "):].strip()
    return found


def worktree_of(read, machine):
    """The build's worktree, found among git's worktrees by its branch, or None: never by a remembered path alone."""
    return next((each["path"] for each in worktrees(machine) or [] if each["branch"] == f"refs/heads/{read['branch']}"), None)


def tracked_above(machine, place):
    """The folder git tracks that `place` would be in, or None: asked of the nearest folder above it that is there."""
    above = place.parent
    while not above.exists() and above.parent != above:
        above = above.parent
    code, said = machine.here(["git", "-C", str(above), "rev-parse", "--show-toplevel"])
    return said.strip() if code == 0 and said.strip() else None


def exclude_building(machine):
    """`building/` kept out of every commit by the repository's own list, which its worktrees share (never the project's `.gitignore`)."""
    code, path = machine.git("rev-parse", "--git-path", "info/exclude")
    if code != 0:
        raise Refused(f"git could not say where this repository keeps what it leaves out ({last(path)})")
    path = pathlib.Path(path.strip())
    path = path if path.is_absolute() else machine.project / path
    text = path.read_text(encoding="utf-8") if path.is_file() else ""
    line = f"/{BUILDING}/"
    if line not in text.splitlines():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text + ("" if not text or text.endswith("\n") else "\n") + line + "\n", encoding="utf-8", newline="\n")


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


@contextlib.contextmanager
def clean_copy(machine, commit="HEAD", out=None):
    """A new folder holding what the commit holds and nothing else, as the gate makes one; taken away after, however the command ends that can
    be caught, and what an earlier run cut off left taken away first (`temporary_copy`)."""
    with temporary_copy(machine, commit, "kd-end-", out) as (copy, code, said):
        if code != 0:
            raise Refused(f"a clean copy of {commit} could not be made ({last(said)}): it is put right in the build's worktree, and the command run again")
        yield copy


def capture(page, png):
    """The seam: one saved page drawn in a real browser, 360 across, and its picture written to `png`. (whether it was, the browser's last words).
    The browser is this machine's; the unit tests put a stand-in here."""
    command = screens.browser()
    if not command:
        return False, "no browser on this machine"
    try:
        done_ = subprocess.run([command, "--headless", "--disable-gpu", "--no-sandbox", "--hide-scrollbars", "--window-size=360,800",
                                f"--screenshot={png}", pathlib.Path(page).resolve().as_uri()], capture_output=True, timeout=90)
    except (OSError, subprocess.SubprocessError) as error:
        return False, f"{type(error).__name__}: {error}"[:200]
    return pathlib.Path(png).is_file(), last(done_.stderr.decode("utf-8", "replace"))


ROUNDS = 3                      # a red check goes to a fresh fixer three times at most; then it is the owner's
MINUTES = 30                    # how long `watch` waits for the checks to settle, where no other figure is given
PAUSE = 30                      # seconds between two looks at the checks
SETTLED = {"pass": "passed", "fail": "failed", "cancel": "cancelled", "skipping": "skipped"}       # `gh pr checks`'s buckets that are a result
GH = ("gh",)


def sleep(seconds):
    """The one wait between two looks at the checks; the unit tests put none in its place."""
    time.sleep(seconds)


def load_json(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def short(words, most=220):
    words = " ".join(str(words).split())
    return words if len(words) <= most else words[:most - 1].rstrip() + "…"


def host(machine, gh, *arguments, timeout=300):
    """The code host's own tool asked, on this machine: (how it ended, what it said)."""
    return machine.here([*gh, *arguments], timeout)


def as_json(said, what):
    try:
        return json.loads(said)
    except ValueError:
        raise Refused(f"the code host's answer to {what} could not be read ({last(said)}): its tool is signed in and answering, and this is run again") from None


def opened_of(dest):
    held = load_json(pathlib.Path(dest) / OPENED)
    if not held or not held.get("url"):
        raise Refused(f"{dest} holds no {OPENED}: the pull request is opened first")
    return held


BLOCKED = re.compile(r"\b403\b|Forbidden|blocked|denied", re.I)          # the log's site refused this machine: the log may well be there
MISSING = re.compile(r"\b404\b|BlobNotFound|Not Found|no logs?\b", re.I)    # the code host keeps no log for the job
STEP_RAN = ("success", "failure", "timed_out")          # a step's conclusion that says it ran; a step never begun has none, or `skipped`


def ids_of(check):
    """(the run, the job) a check's link names, each None where it names none."""
    link = check.get("link", "")
    job, run = re.search(r"/job/(\d+)", link), re.search(r"/runs/(\d+)", link)
    return (run.group(1) if run else None), (job.group(1) if job else None)


def steps_ran(machine, gh, check):
    """Whether any step of a check's job ran, asked of the code host (`gh api .../actions/jobs/JOB`, its `steps`): False where none did (met on
    2026-12-15: a job cancelled after fifteen minutes with no step run and no log), None where the code host could not say."""
    _run, job = ids_of(check)
    if not job:
        return None
    code, said = host(machine, gh, "api", f"repos/{{owner}}/{{repo}}/actions/jobs/{job}", timeout=120)
    try:
        steps = json.loads(said).get("steps") if code == 0 else None
    except (ValueError, AttributeError):
        steps = None
    if not isinstance(steps, list):
        return None
    return any(isinstance(step, dict) and step.get("conclusion") in STEP_RAN for step in steps)


def failing_lines(machine, gh, check):
    """What a failed check printed, as the code host keeps it, for the fixer; where nothing could be fetched, a line that says so plainly, and whether
    the log's site refused this machine (it may well be there) or the code host keeps none."""
    link = check.get("link", "")
    run, job = ids_of(check)
    if not job and not run:
        return f"NO LINES COULD BE FETCHED: the code host gives no run for this check ({link or 'no link'})"
    code, said = host(machine, gh, "run", "view", *(("--job", job) if job else (run,)), "--log-failed", timeout=600)
    if code == 0 and said.strip():
        return said
    last_ = last(said) if said.strip() else "nothing was answered"
    if BLOCKED.search(said):
        return (f"NO LINES COULD BE FETCHED: the site the code host keeps its logs at refused this machine ({last_}). The log is likely there, and is read "
                f"on the code host ({link}); the site refused this machine")
    if MISSING.search(said):
        return f"NO LINES COULD BE FETCHED: the code host keeps no log for this job ({last_}): {link}"
    return f"NO LINES COULD BE FETCHED ({last_}): {link}"


NEVER_RAN = "cancelled with no step run; that is the code host's or the workflow's, not the code's"
REASON_MOST = 300               # characters of the code host's own reason for a check that never ran, in a line said


def host_says(machine, gh, check):
    """The code host's own reason for a check that never ran: its annotations' messages (`gh api .../check-runs/JOB/annotations`; a check run's id
    is its job's), joined and cut to `REASON_MOST`, or '' where none can be fetched. Met on 2026-12-15: "The job was not acquired by Runner of type
    hosted even after multiple attempts", and a notice that macOS arm64 runners were short."""
    _run, job = ids_of(check)
    if not job:
        return ""
    code, said = host(machine, gh, "api", f"repos/{{owner}}/{{repo}}/check-runs/{job}/annotations", timeout=120)
    try:
        held = json.loads(said) if code == 0 else []
    except ValueError:
        held = []
    words = "; ".join(dict.fromkeys(" ".join(str(each.get("message", "")).split()) for each in held if isinstance(each, dict) and each.get("message")))
    return short(words.rstrip(". "), REASON_MOST) if words else ""


def why_never(reasons, name):
    """The code host's own words for a check that never ran, as a clause, or none."""
    return f"; the code host says: {reasons[name]}" if reasons.get(name) else ""


def watched_lines(dest):
    path = pathlib.Path(dest) / WATCHED
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.is_file() else []


def watch(read, machine, gh, minutes=MINUTES):
    """(green or not, the lines said): the checks waited on to a settled result."""
    dest = read["made"]
    held = opened_of(dest)
    branch, head = held["branch"], held["head"]
    until, rerun, before_rerun, told, reasons = time.monotonic() + minutes * 60, [], set(), [], {}
    while True:
        code, said = host(machine, gh, "pr", "checks", branch, "--json", "name,bucket,link")
        if code != 0 and "no checks reported" in said:
            checks_ = []
        else:
            checks_ = as_json(said, "the pull request's checks")
        settled = bool(checks_) and all(each.get("bucket") in SETTLED for each in checks_)
        if settled and rerun and any(each.get("link", "") in before_rerun for each in checks_):
            settled = False         # the code host still shows the jobs that were run again: their new jobs have not begun
        if settled and not rerun:
            failed = [each for each in checks_ if each["bucket"] in ("fail", "cancel")]
            if failed and all(steps_ran(machine, gh, each) is False for each in failed):
                # A check that never ran says nothing of the code: it is run again once, and watched again; no round is counted.
                runs = list(dict.fromkeys(run for run, _job in map(ids_of, failed) if run))
                for run in runs:
                    host(machine, gh, "run", "rerun", run, "--failed", timeout=120)
                rerun, before_rerun = [each.get("name", "") for each in failed], {each.get("link", "") for each in failed}
                reasons = {each.get("name", ""): host_says(machine, gh, each) for each in failed}
                told.append(f"{', '.join(rerun)} never ran on {head[:7]} ({NEVER_RAN}"
                            + "".join(why_never(reasons, name) for name in rerun) + "): run again once on the code host (`gh run rerun "
                            f"{' '.join(runs) or 'RUN'} --failed`), and watched again")
                until = time.monotonic() + minutes * 60
                sleep(PAUSE)
                continue
        if settled or time.monotonic() >= until:
            break
        sleep(PAUSE)
    before = watched_lines(dest)
    red_heads = list(dict.fromkeys(each["head"] for each in before if each["result"] == "red"))
    line = {"at": now(), "head": head, "checks": [{"name": each.get("name", ""), "bucket": each.get("bucket", ""), "link": each.get("link", "")} for each in checks_],
            **({"run again": rerun} if rerun else {})}
    failed = [each for each in checks_ if each.get("bucket") in ("fail", "cancel")]
    never = [each for each in failed if rerun and steps_ran(machine, gh, each) is False] if settled else []
    if never and len(never) == len(failed):
        line["result"] = "never ran"
        reasons = {each.get("name", ""): host_says(machine, gh, each) or reasons.get(each.get("name", ""), "") for each in never}
        line["the code host says"] = {name: words for name, words in reasons.items() if words}
        said = [*told, *(f"The check {each.get('name')} never ran on the code host twice: {NEVER_RAN}{why_never(reasons, each.get('name', ''))}. "
                         "No fixer is started and no round is counted; it is the owner's to look at on the code host (the workflow's runner, the "
                         "account's minutes)" for each in never)]
    elif not checks_:
        line["result"] = "none"
        said = [f"No check ran on {head[:7]}: no result is never green. The workflow is looked at (it runs on a pull request), and `watch` run again"]
    elif not settled:
        line["result"] = "not settled"
        running = [each.get("name", "") for each in checks_ if each.get("bucket") not in SETTLED]
        said = [f"{len(running)} checks still running on {head[:7]} after {minutes} minutes ({', '.join(running)}): not settled, and not green. `watch` is run again"]
    elif all(each["bucket"] in ("pass", "skipping") for each in checks_) and any(each["bucket"] == "pass" for each in checks_):
        line["result"] = "green"
        said = [f"Green on {head[:7]}: " + ", ".join(f"{each.get('name')} {SETTLED[each['bucket']]}" for each in checks_) + ". Merging is the owner's"]
    else:
        line["result"] = "red"
        # The rounds fixed so far travel with the build's records (`conduct.py red` keeps each as `red-R.jsonl` in the build's folder, which `out`
        # copies): a round watched in a new folder is counted after them, not as the first again.
        fixed = [int(found.group(1)) for path in dest.glob("red-*.jsonl") for found in [re.fullmatch(r"red-([1-9]\d*)\.jsonl", path.name)] if found]
        number = red_heads.index(head) + 1 if head in red_heads else max([len(red_heads), *fixed]) + 1
        path = dest / f"red-{number}.txt"
        write(path, "".join(f"## {each.get('name')} ({SETTLED[each['bucket']]})\n\n"
                                  + (f"It never ran: {NEVER_RAN}. Nothing in the code is to be mended for it." if steps_ran(machine, gh, each) is False
                                     else failing_lines(machine, gh, each).rstrip()) + "\n\n" for each in failed))
        line.update(round=number, failing=path.name)
        said = [f"Red on {head[:7]}, round {number} of {ROUNDS}: " + ", ".join(f"{each.get('name')} {SETTLED[each['bucket']]}" for each in failed) + f". Its failing lines are kept in {path}"]
        said.append(f"{ROUNDS} rounds were red: it is the owner's now, with the failing lines of each round (red-1.txt to red-{ROUNDS}.txt), and no further fixer is started"
                    if number >= ROUNDS else
                    f"They are mended in the build's worktree, no test weakened, from {path.name} where it is kept; then the branch is sent and its checks "
                    "watched again")
    with open(dest / WATCHED, "a", encoding="utf-8", newline="\n") as kept:
        kept.write(json.dumps(line, ensure_ascii=False) + "\n")
    return line["result"] == "green", (said if line["result"] == "never ran" else [*told, *said])

