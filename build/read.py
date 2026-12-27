#!/usr/bin/env python3
"""The build's readers: the cold copy each is given, the session each is run in, and their findings read back.

    python3 -I read.py findings FILE       a reader's findings read: one line of JSON a finding, {"place": "path:line, or an address of the
                                           product", "meets": "what a person or the wire would meet", "command": "the command that showed it,
                                           or empty", "ran": true | false, "grave": true | false}, no other key; `ran` is false where `command`
                                           is empty. Refused with each line that is not so, and why

The rest is `build.py read`'s: the cold copy of the project as it stands (every file git does not ignore, committed or not, but the planning
folder and `building/`, in a new repository of one commit with no remote and no history), each reader's text (`TEXTS`: the cold reader's, and the
looking reader's where the slice has screens), and each reader's session, started
with the code host's and cloud accounts' sign-ins left out of its environment (`withheld`), its file tools let write only under its folder
(`session_command`), and its record read afterwards for what it named outside (`outside`): guards and a look, not a lock.

The exit is 0 where the file read holds (whatever it says of the build), 1 where it is refused, 2 for a command not written as above. No model,
no cost.
"""
import contextlib
import importlib.util
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


machinery = _load("machinery", _HERE / "machinery.py")
TEXT = _HERE.parent / "steps" / "20-readers" / "eval" / "cold-text.md"      # the cold reader's text, its places filled by `build.py read`
# Each reader's text, in the order they are said: the cold one, who runs the product as a stranger would, and, where the slice has screens, the
# looking one, who only looks at its screens (decision 163).
TEXTS = {"cold": TEXT, "looking": TEXT.with_name("looking-text.md")}
OPUS = "claude-opus-5-5"                                                    # the model the reader runs on: the most capable


FINDING = {"place": str, "meets": str, "command": str, "ran": bool, "grave": bool}
COLD = {"GIT_AUTHOR_NAME": "A cold copy", "GIT_AUTHOR_EMAIL": "cold@copy.example", "GIT_AUTHOR_DATE": "2026-01-01T00:00:00+00:00",
        "GIT_COMMITTER_NAME": "A cold copy", "GIT_COMMITTER_EMAIL": "cold@copy.example", "GIT_COMMITTER_DATE": "2026-01-01T00:00:00+00:00"}


class Refused(Exception):
    """The command cannot be answered: the words say why, and what to do next."""


def git(folder, *arguments, environ=None):
    done = subprocess.run(["git", "-C", str(folder), *arguments], capture_output=True, env=environ)
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def cold(read, dest):
    """The cold copy at DEST: [the files it holds]."""
    project, dest = read["project"], pathlib.Path(dest)
    if dest.exists() and (not dest.is_dir() or any(dest.iterdir())):
        raise Refused(f"{dest} holds something already: a cold copy is made in a folder that is new or empty")
    code, said = git(project, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if code != 0:
        raise Refused(f"git could not list what the project holds ({machinery.last(said)})")
    planning = machinery.relative(read, read["planning"]) + "/"
    held = sorted(name for name in filter(None, said.split("\0"))
                  if not name.startswith((planning, machinery.BUILDING + "/")) and (project / name).is_file())
    dest.mkdir(parents=True, exist_ok=True)
    for name in held:
        (dest / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(project / name, dest / name)
        shutil.copymode(project / name, dest / name)
    none = dest / ".git" / "no-settings"
    environ = {**{name: value for name, value in os.environ.items() if not name.startswith("GIT_")}, **COLD, "GIT_CONFIG_NOSYSTEM": "1",
               "GIT_CONFIG_GLOBAL": str(none), "GIT_TERMINAL_PROMPT": "0"}
    for arguments in (("init", "-q", "--template="), ("symbolic-ref", "HEAD", "refs/heads/main"), ("config", "core.autocrlf", "false"),
                      ("add", "-A", "--", "."), ("commit", "-q", "--no-verify", "--no-gpg-sign", "-m", "The project as a stranger is given it")):
        if arguments[0] == "symbolic-ref":
            none.write_bytes(b"")
        code, said = git(dest, *arguments, environ=environ)
        if code != 0:
            raise Refused(f"`git {arguments[0]}` failed in {dest}: {machinery.last(said)}")
    return held


def lines_of(path, form, check=None, optional=()):
    """[(its line number, the line as read)] of a file of one line of JSON a thing, each held to `form` ({key: type}, no other key, those of
    `optional` there or not) and to `check` (a line's other wrongs, or ''); Refused with every line that is not so. Empty lines are passed over and
    counted."""
    try:
        text = pathlib.Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        raise Refused(f"{path} cannot be read: {type(error).__name__}") from None
    found, wrong = [], []
    for at, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            held = json.loads(line)
        except ValueError:
            wrong.append(f"line {at}: it is not one line of JSON")
            continue
        if not isinstance(held, dict):
            wrong.append(f"line {at}: it is not an object {{...}}")
            continue
        why = [f"it has no \"{key}\"" for key in form if key not in held and key not in optional] + [f"\"{key}\" is no key of this file" for key in held if key not in form]
        why += [f"\"{key}\" is not {'true or false' if kind is bool else 'words'}" for key, kind in form.items() if key in held and type(held[key]) is not kind]
        if not why and check:
            why = [each for each in [check(held, at)] if each]
        if why:
            wrong.append(f"line {at}: " + "; ".join(why))
            continue
        found.append((at, held))
    if wrong:
        raise Refused(f"{path} is not as asked ({len(wrong)} lines): " + " | ".join(wrong[:20]))
    return found


def finding_wrong(held, _at=0):
    if not held["place"].strip():
        return "\"place\" is empty: a file and its line, or an address"
    if not held["meets"].strip():
        return "\"meets\" is empty: what a person or the wire would meet"
    if held["ran"] and not held["command"].strip():
        return "\"ran\" is true and \"command\" is empty: a finding was run by some command"
    return ""


def read_findings(path):
    return lines_of(path, FINDING, finding_wrong)


# The reader's session command: the model's own command, headless, its text on its standard input, its record the tool's stream, its model the
# one it is handed (`ANTHROPIC_MODEL`, set from `KD_MODEL` by `withheld`), no money's ceiling (the owner's word, 2026-12-21), the shell, the files and
# the search and no other tool, nothing asked and nothing unlisted let through, and the file tools that write allowed under its folder alone. Its
# minutes are a guard against a session that hung (`STALL_MINUTES`).
TOOLS = "Bash,Read,Write,Edit,Glob,Grep"


def edit_rule(worktree):
    """The permission rule that lets the file tools write under `worktree` and nowhere else: an absolute path is written with two slashes, and a
    Windows drive as its letter (`C:/work` as `//c/work`), as the model's command reads its rules."""
    posix = pathlib.Path(worktree).resolve().as_posix()
    drive = re.match(r"([A-Za-z]):/(.*)$", posix)
    return f"Edit(//{drive.group(1).lower()}/{drive.group(2)}/**)" if drive else f"Edit(/{posix}/**)"


def session_command(worktree):
    """The one session command for a build whose worktree is `worktree`, as a line of this system's own shell."""
    return ("claude -p --output-format stream-json --verbose " + machinery.quoted(f"--tools={TOOLS}") + " "
            + machinery.quoted(f"--allowed-tools=Bash,Read,Glob,Grep,{edit_rule(worktree)}") + " --permission-mode dontAsk --setting-sources user --strict-mcp-config")


def session(command, project, environ, folder=None, given=None, minutes=None):
    """The seam: one session, started and waited for. (how it ended, or None where it was ended at its minutes' ceiling; its seconds).
    Where `folder` is given, what the session prints is kept there as `record.jsonl` (and `stderr.txt`), its text `given` handed on its standard input,
    and it is ended at `minutes`. The unit tests put a stand-in here."""
    if folder is None:
        began = time.monotonic()
        done = subprocess.run(command, shell=True, cwd=project, env=environ, stdin=subprocess.DEVNULL)
        return done.returncode, round(time.monotonic() - began, 1)
    pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
    code, seconds, _wall = run_session(command, project, withheld(environ, folder, project), pathlib.Path(folder), minutes, given)
    return code, seconds


# One ceiling of minutes for a session the build starts, and no ceiling of money: a guard that ends a session that has hung, and no
# limit on its work. Met in the owner's real build (2026-12-21): steps were cut at the minutes' ceiling (30, up to 90 for a large step) and the
# money's that grew with it, each taken up again by a second session; the owner asked for the limits to go. Four hours is several times the
# longest step a build has taken; what catches a hang sooner is the shell's own wait on each command (below) and the machine's clock beside the
# wall's (`session`).
STALL_MINUTES = 240
MARK = re.compile(r"\[\[([a-z ]+)\]\]")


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


def run_session(line, project, environ, out, minutes, given=None):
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


def main(arguments, out=sys.stdout):
    if len(arguments) != 2 or arguments[0] != "findings":
        print(__doc__, file=out)
        return 2
    try:
        found = read_findings(arguments[1])
    except Refused as error:
        print(f"- REFUSED: {error}", file=out)
        return 1
    print(f"{len(found)} findings, {sum(1 for _at, each in found if each['grave'])} grave, {sum(1 for _at, each in found if each['ran'])} run.", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
