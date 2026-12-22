#!/usr/bin/env python3
"""The one script a session on the owner's machine calls to take a merged plan to a pull request: it says what the build needs and whether each
thing works, keeps the owner's one yes, says the one next thing and which side it runs on, and does it. The other scripts of the build decide every
step: this one asks them where the build stands, runs them on the right side and carries what must cross between the owner's machine and the VM.

On the owner's machine, in the project's folder:

    python3 -I steer.py preflight SLICE [--json]     the check before any work starts. It changes nothing. Each thing the build needs, yes, no or
                                                     not shown, with why: the VM tool installed, signed in and every lock on; the project's VM, or
                                                     that it can be made; the stack's sites, and where the slice has screens and the VM no browser,
                                                     the system's package sites the browser is installed from, allowed to it or
                                                     to be allowed by the build; in it, Python, the
                                                     session's own command, the stack's install tool, a browser where the slice has screens, no key of
                                                     the model's service, and this plugin's files as here; on this
                                                     machine, the code host's tool, signed in, the repository reached, and leave to push and to open
                                                     a pull request and an issue; the plan merged and ready. Then what will be installed or made and
                                                     where, each site the VM may reach and why, each command only the owner can run (one line each,
                                                     all together), and what the one yes covers. Exit 0 where nothing says no
    python3 -I steer.py yes SLICE                    the owner's one yes, kept for the slice in this plugin's data folder (`startup/allow.py`,
                                                     `yes_kept`), with what it covers as preflight says it. Run only when the owner has said yes:
                                                     it is asked before it runs, every time
    python3 -I steer.py next SLICE [--json]          where the build stands and the ONE next thing, with the side it runs on (this machine, the VM,
                                                     or the owner's), and what has been spent so far. It reads the records and changes nothing,
                                                     and is safe to call at any time, also while a `--do` runs
    python3 -I steer.py next SLICE --do              does that one thing, then says where the build stands again. Before a red round's fixer
                                                     in the VM, the failing lines the VM could not fetch are fetched here and written into
                                                     its file (`fetched_here`). On the VM's side the conductor
                                                     is run inside the VM through the VM tool, with the one session command (`SESSION`), and its
                                                     lines are streamed as they come; the pull request is opened, watched and fixed there too, where
                                                     the VM reaches the code host (below). On this machine: making the VM and giving the VM tool the
                                                     owner's sign-in for it, the start, and after the merge the records copied out and the VM
                                                     destroyed. It asks nothing: where the owner's word is needed (a
                                                     grave defect, a gap that went to planning, three red rounds, a merge, a step still open after
                                                     a session started again for it) it stops and says what is theirs to say and the command that
                                                     keeps their word
    python3 -I steer.py next SLICE --again           the same, where the same thing was done at the same point and stopped: done again only at
                                                     the owner's word, since it may start paid sessions again. For a step still open after a
                                                     session started again for it, the owner's word for one more session (the conductor's `run
                                                     ... --again`); for a check before the pull request that still says no after two mends,
                                                     their word for two more (the conductor's `end ... --again`)
    python3 -I steer.py watch SLICE [--minutes N]     run in the background while a `--do` runs, where the owner asked to be told of each step: it
                                                     reads where the build stands as `next` does, a look a minute, starts nothing, and ends with one
                                                     plain line as soon as a step is committed or opened or the `--do` ends (the build stopped or
                                                     ended), and by itself after N minutes (20) with nothing changed; it is then run again
    python3 -I steer.py preflight SLICE --proof [--json]
                                                     the same, for the stack's proof (0.1.34): the plan drawn ready and not merged yet, and what
                                                     the proof lays in the VM said too. The one yes it asks is the build's
    python3 -I steer.py prove SLICE [--json | --do | --again]
                                                     the stack's proof, the last thing of planning, before the plan's pull request: `next` on the
                                                     build's own way, up to step 0 proven and committed in the VM, on the plan's documents as they
                                                     stand here, laid there as one commit no pull request holds; a stage of the plan changed
                                                     meanwhile is laid again, and step 0 put on it, with no word of the owner's. Proven, it draws
                                                     NNN_proven.md in the slice's folder, which the plan's drawing quotes
    python3 -I steer.py prove SLICE --not "WHY"       the proof not run (no VM can be made here, or the owner said no or not now), drawn so: the
                                                     build's first step proves it after the merge, as before
    python3 -I steer.py did SLICE "WHAT" "WHY"        an act of the conducting session's own, where the scripts had no answer (what it ran or changed,
                                                     and why they did not cover it), written down as it is done: a line of `acts.md` in the build's
                                                     folder, carried into the VM before the pull request is written, which counts them
    python3 -I steer.py owner SLICE FINDING WORDS    the owner's word on a grave defect, to ship with it as an issue, kept in the VM (`request.py owner`)
    python3 -I steer.py fix SLICE FINDING [FINDING ...]
                                                     the owner's word to hold the slice and fix grave defects that stand: one further round in the
                                                     VM for the findings named (the conductor's `fix ... --audit`, with the one session command: one
                                                     fixer, its gate, its audit), this plugin's files carried in first where the copy there is not
                                                     this machine's; then where the build stands and the one next thing, as `next --do` says them.
                                                     Refused without the yes, where the build does not stop on grave defects of the owner's, for a
                                                     finding of none of them (those that are are said), and for one whose defect goes back to a
                                                     stage of the plan or to research (where it goes is said). Several findings make one round.
                                                     After it, `next` reads the records again: a grave defect still standing is said again, and
                                                     where none is, the end is run again (`next --do`), which tries what stands once more on the
                                                     product as it stands and goes on to the checks before the pull request

Inside the project's VM, run by this script through the VM tool and by nothing else:

    python3 -I steer.py state SLICE                  where the build stands, from its records alone, as JSON: the conductor's own reading
                                                     (`conduct.py`, `stands`), the defects that are the owner's, a gap, each red round's fix, the
                                                     branch's head, what is written to be opened, and the sessions spent
    python3 -I steer.py digest                       the version and the digest of this plugin's files as they are here, and as they were carried

SLICE is the slice's folder, for example planning/slice-001.

How a conducting session calls it. `next` first, which is quick. `next --do` on the VM's side can last hours (the steps, the end): the session runs
it as a background command, is called back when it ends, reads what it printed, and calls `next` again. It never runs two `--do` at once: a second
one while the first runs is refused (a lock in the data folder, held while the first lasts and let go however it ends), and `next` then says what is
being done and since when. Nothing is done twice: what was done at a point and stopped is not done again at that same point but with `--again`,
which is the owner's word. The session says the running total at each stop, and never asks about money.

A step left open with its work in it (its builder session ended at its ceiling or without a commit; `conduct.left_open`) is closed before anything
else of the steps, and before a plan merged again is brought in (`bring` is refused while a step is open): `next` says how many of its rows are
held, how many lack, and whether its gate alone closes it or a session is needed, and `next --do` runs the conductor's `run`, which runs the gate by
script, or starts one session again for it. Met in the owner's real build (2026-12-17): `bring` was chosen and refused twice, and nothing said or
did what came first.

The code host, from inside the VM (the owner's decision, 2026-12-15: nothing moved in and out by hand). After the VM is made, the VM tool is given
the owner's own sign-in to the code host for that VM alone, read by running their `gh` on this machine whenever the VM's requests need it
(`sbx secret set github --sandbox VM --command 'GH auth token'`, GH its full path outside any folder a VM is given): the token stays on this
machine, and the VM's `gh` and `git` over https are signed in by the VM tool's gatekeeper. The VM's copy is given the code host as `origin` over
https. What this does not protect, and preflight says it before the yes in one sentence (`AS_YOU`): code running in the VM can act on the code host
as the owner, on every repository their sign-in reaches, while the VM runs. Where the VM then reaches the code host (`gh auth status` there), the
branch is sent, the pull request and its issues opened, its checks watched and a red round fixed, all in the VM, on the build's own folder: the
only crossings left are the VM and its sign-in made, this plugin's files carried in, each next thing started, and the records copied out before the
VM is destroyed. Where it does not (the sign-in could not be given, or the VM's `gh` does not answer), the pull request is done from this machine
as before: the records copied out into a new folder, the branch fetched from their bundle, a red round's lines carried in.

The one yes. Before it, `preflight` says plainly what it covers, and `next` does nothing but say so. It covers: making the project's VM and locking
its web to its list, giving the VM tool the owner's code host sign-in for it, carrying this plugin's files into it, allowing to it alone exactly the sites
preflight lists for it (the stack's, and the system's package sites where a browser is installed: each by its name, never a pattern, never for
every VM), a browser installed there from its own system packages where the slice has screens and it has none, the stack's runtime installed there where the stack says how, the start, every session of the build in the VM (signed in with the owner's subscription), the branch sent, the pull
request and its follow-up issues opened, its checks watched, and the VM destroyed once the owner has merged and its records are copied out. There is no spending limit, and no
session is handed a money's ceiling: each keeps only the conductor's guard of minutes against a hang (`sessions.STALL_MINUTES`). Not covered, and the owner's whenever it comes: what only they can run
(installing a tool, signing in, giving the VM tool the model's sign-in, turning a lock on), merging, and the stops above.

The journeys, where the stack picks them. The end runs each journey on the head in the VM and keeps its video, trace and frames in the build's
folder there (`end.py journeys`). Before the pull request that names them is opened, `next --do` copies that folder out with the VM tool's own
`cp`, as the records are copied (`journeys_out`), into the owner's project folder at the same path, `building/SLICE-NAME/journeys/`, replacing what
an earlier run left, checks each file the end kept is there, and keeps `building/` out of every commit by that folder's own `.git/info/exclude`
(never the project's `.gitignore`). The pull request's text names each video by that path, with the moment of each row: the owner's project may
have no workflow that runs journeys, so nothing of them goes through its CI.

The order after the yes, with no stop between: the VM made and its web locked, the code host's sign-in kept for it and this plugin's files carried
in, none of which needs a site of the VM's own; then those sites allowed (`allow_sites`, on this machine, only those still refused); then what needs
them: the browser installed (`BROWSER_INSTALL`, in the VM, skipped where one answers), the stack's install tool, the start.

This plugin's files in the VM. Copied in by `next --do` (`carry`) into `~/.kd-dev-team/plugin` of the VM, in the layout they have here, so that
the conductor finds its texts at `../steps/...` beside `build/` and the start finds the planning scripts it reads a plan with (`CARRIED`): never
into the project's copy, whose check (`start.py`, `check_copy`) wants nothing there the repository does not hold. They are stamped (`carried.json`)
with this plugin's version and a digest of every file, and the digest is worked out again in the VM before anything is run there: a copy that is
not this machine's, file for file, is refused with a plain line, and `next` says to carry it again (`DECISIONS.md`, 132: a stale copy in a VM cost
a run).

How a session in the VM signs in. The VM tool holds the owner's subscription's sign-in on the owner's machine, as a secret of the kind `service`
named `anthropic` (`sbx secret set anthropic`, typed by the owner in their own terminal, since it asks questions), for every VM (its scope
`(global)`) or for one (its scope that VM's name). Its gatekeeper outside the VM adds it to the model's requests, and the secret never enters the
VM. Preflight reads `sbx secret ls` and says yes where such a row is there for the global scope or this project's VM, quoting only what its SECRET
column says (the tool prints no value, and this script never reads or prints one); no otherwise, with the owner's one line. Inside a VM made so, the
environment holds `SBX_CRED_ANTHROPIC_MODE`: a VM whose mode is `none` was signed in by hand inside it (a credentials file in the VM), which the
build never does, and no key of the model's service is ever set there (preflight says no where one is).

Not settled, and said where it shows:
- Whether the VM tool takes a rule for a VM not yet made: the build allows the VM's sites once it is made.
- Whether the VM tool's image keeps its system packages at `deb.debian.org` and `dhi.io` (`start.PACKAGE_SITES`, as a VM had them on 2026-12-15):
  where it moves them, the browser's install fails and `next` says its last lines.
- Whether the code host's tool on Windows answers to the VM tool's `--command` as it does on macOS, where it was tried: not tried.
- Whether a slice is light (two cold readers): the end is conducted with three.

Where things are kept on the owner's machine: the plugin's data folder (`startup/allow.py`, `data_folder`), `builds/SLICE-N/` for this slice
(`build_folder`): `yes.json`, `steered.jsonl` (each thing done: what, at which point, how it ended, its last lines), `doing.lock` and `doing.json`
while a `--do` runs, and `out-N/`, each copy of the build's records `request.py out` or `merged` made (`watched.jsonl` carried from one to the
next, so that a red round is counted across them where the pull request is done from this machine).

What it asks of the machine goes through the start's `Machine`, with two more seams: a command in the VM whose lines are streamed (`stream`) and a
file sent into the VM on its standard input (`tool`, as the start's `put` does). The unit tests stand in for them. No model, no cost: the sessions
`--do` starts are paid, and are the conductor's.
"""
import base64
import gzip
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

_HERE = pathlib.Path(__file__).resolve().parent
ROOT = _HERE.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


conduct = _load("conduct", _HERE / "conduct.py")             # and through it one copy of each script of the build
requesting, start, register, builder, sessions = conduct.requesting, conduct.start, conduct.register, conduct.builder, conduct.sessions
allow = _load("allow", ROOT / "startup" / "allow.py")         # where the plugin's data is, and the owner's yes: one reading, the hook's and this script's
Refused = conduct.Refused

# The one session command, the same for every session the build starts in the VM: the model's own command, headless, its text on its standard
# input, its record the tool's stream (whose result line `sessions.py` reads the cost and the ending from), its model the one the conductor hands
# it for its kind (`KD_MODEL`, from `sessions.MODELS`), no money's ceiling (the owner's word, 2026-12-21), the shell, the files and the search and
# no other tool, nothing asked and nothing unlisted let through, as the evaluation's runs were started (`e2e/headless.py`, `command_for`). Its
# minutes are the conductor's to keep, a guard against a session that hung (`sessions.STALL_MINUTES`). It is a shell's line run inside the VM, where `$KD_MODEL` is the session's.
TOOLS = "Bash,Read,Write,Edit,Glob,Grep"
SESSION = ('claude -p --output-format stream-json --verbose --model "$KD_MODEL" '
           f'--tools={TOOLS} --allowed-tools={TOOLS} --permission-mode dontAsk --setting-sources user --strict-mcp-config')

# What the build needs inside the VM, from this plugin's folder, each a pattern of paths from it: the build's scripts and the helper a test of a page
# loads, the texts its sessions read (those the conductor hands a session, `conduct.TEXT_OF`: not the arms of the builder's pilot that were not
# adopted, nor the texts of what the first version leaves out), the planning scripts the start reads a plan with (and those they load), and the
# plugin's own manifest, whose version is the copy's. No test and no stand-in is carried.
BUILD_SCRIPTS = ("build/*.py", "build/helper/*.py")
TEXTS = tuple(sorted({path.relative_to(ROOT).as_posix() for path in conduct.TEXT_OF.values() if path.is_file()}))      # a text a later release brings is carried once it is there
PLANNING = ("startup/*.sh", "startup/*.py", "startup/tracker.jq", "plan/*.py", "plan/*.sh", "readiness/*.py", "stack/*.py", "designing/*.py",
            "designing/*.md", "answers/*.py", "questions/*.py", "library/library.json", "screens/*.py", "openfacts/*.py", "openfacts/*.md", "research/*.py")
CARRIED = (*BUILD_SCRIPTS, *TEXTS, *PLANNING, ".claude-plugin/plugin.json")
LEFT_OUT = re.compile(r"^(test_|standin)")
STAMP = "carried.json"
VM_FOLDER = ".kd-dev-team/plugin"                 # in the VM's home
VM_PLUGIN = f'"$HOME/{VM_FOLDER}"'
# Run in the VM by `sh -c`, the archive on its standard input: laid beside the copy there, then put in its place, so that a copy cut off half way
# is never the one run.
UNPACK = ('p="$HOME/.kd-dev-team" && rm -rf "$p/plugin.new" && mkdir -p "$p/plugin.new" && tar -xzf - -C "$p/plugin.new" && rm -rf "$p/plugin" '
          '&& mv "$p/plugin.new" "$p/plugin"')
# What preflight asks of the VM in one go: which commands answer, and whether a key of the model's service is set there.
PROBE = ('for t in python3 claude git; do if command -v "$t" >/dev/null 2>&1; then echo "kd-has $t"; fi; done; '
         '[ -z "${ANTHROPIC_API_KEY:-}" ] || echo "kd-key ANTHROPIC_API_KEY"; [ -z "${ANTHROPIC_AUTH_TOKEN:-}" ] || echo "kd-key ANTHROPIC_AUTH_TOKEN"')
MACHINE_SH = ROOT / "startup" / "machine.sh"
# Whether a browser answers in the VM, as the start's own check looks for one (`start.py`, `CAPTURE`): it ends 0 where one does. Where the slice has
# screens and none does, the build installs one from the VM's own system packages (`BROWSER_INSTALL`), from the sites `start.PACKAGE_SITES` names:
# the VM tool's image's, never read from the VM itself, since a list the VM gave would be the VM naming what it may reach.
BROWSER_PROBE = '[ -n "${KD_BROWSER:-}" ] && exit 0; for b in %s; do command -v "$b" >/dev/null 2>&1 && exit 0; done; exit 1' % start.BROWSERS
BROWSER_WHY = "the VM's own system packages: the browser the screens are checked in is installed from them"
# The screens' own line (`screens.INSTALL`), each apt-get waiting up to two minutes for apt's lock: the VM tool's image runs an apt-get of its own when
# the VM starts, and an install run just after the VM tool woke a stopped VM met "Could not get lock /var/lib/apt/lists/lock" (2026-12-15).
BROWSER_INSTALL = ("sudo apt-get -o DPkg::Lock::Timeout=120 update && sudo apt-get -o DPkg::Lock::Timeout=120 install -y --no-install-recommends chromium")
# The sites every VM of this machine is given by the startup's locks (`startup/machine.sh`, `DEFAULT_HOSTS`), and why the build needs each.
EVERY_VM = (("api.anthropic.com", "the model's service: every session of the build runs there"),
            ("claude.ai", "the model's sign-in, by the owner's subscription"),
            ("platform.claude.com", "the model's sign-in"),
            ("github.com", "the code host: the build's branch fetched and sent by `git` over https, signed in by the VM tool's gatekeeper as you"),
            ("api.github.com", "the code host's own tool, `gh`, in the VM: the pull request, its issues, its checks and comments"),
            # Said of every stack (met on the owner's build: "not used by a build of a Python stack", of a Node stack, read as the stack's language).
            ("registry.npmjs.org", "the Node package registry, on every VM's list whatever the stack: a stack that installs from it lists it as its own too"))
GH_INSTALL = {"Darwin": "brew install gh", "Linux": "sudo apt install gh", "Windows": "winget install --id GitHub.cli"}
YES, NO, UNSHOWN = "yes", "no", "not shown"
# The owner's choice (2026-12-15), said before the yes in one plain sentence: their own sign-in to the code host passed through to the VM, over a
# token held to one repository.
AS_YOU = "the VM will be able to act on GitHub as you, on every repository your sign-in reaches; the token itself stays on this machine"
HERE_SIDE, VM_SIDE, THEIRS = "this machine", "the VM", "yours"
STEERED, DOING, OUT = "steered.jsonl", "doing.json", "out-{number}"
NOT_TWICE = ("watch",)          # what is done again at the same point without the owner's word: watching the checks changes nothing
TAIL = 30                       # the last lines of a thing done, kept with it


class Machine(start.Machine):
    """The start's machine, and two more seams: a command in the VM whose lines are said as they come, and the VM tool given a file on its input."""

    def stream(self, command, out):
        """A shell command run in the project's VM, in its copy of the project, its lines said on `out` as they come: (how it ended, its last lines)."""
        code, name = self.named()
        if code != 0:
            return code, name
        argv = [start.TOOL, "exec", "-w", self.project.as_posix(), name, "bash", "-lc", command]
        try:
            process = subprocess.Popen(argv, cwd=self.project, env=self.environ, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        except OSError:
            return 127, "`sbx` is not on this machine"
        kept = []
        for raw in process.stdout:
            line = start.quiet(raw.decode("utf-8", "replace"))
            if line:
                print(line, file=out, flush=True)
                kept = (kept + [line])[-TAIL:]
        return process.wait(), "\n".join(kept)


# --- this plugin's files, and their copy in the VM ---------------------------------------------------------------------------------------

def carried_files(root=ROOT):
    """The files carried into the VM, as paths from `root`, in order."""
    root = pathlib.Path(root)
    found = {path.relative_to(root).as_posix() for pattern in CARRIED for path in root.glob(pattern) if path.is_file() and not LEFT_OUT.match(path.name)}
    return sorted(found)


def digest(root=ROOT):
    """One number for the carried files as they are in `root`: each by its path and its bytes, an end of line counted the same however a system
    writes it, so that a copy made on Windows and read on Linux agree."""
    held = hashlib.sha256()
    for name in carried_files(root):
        held.update(name.encode("utf-8") + b"\0" + (pathlib.Path(root) / name).read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return held.hexdigest()


def version(root=ROOT):
    """This plugin's version, as its manifest says it, or what stands in for one in a clone of the repository, which has none."""
    try:
        return str(json.loads((pathlib.Path(root) / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"])
    except (OSError, ValueError, KeyError, TypeError):
        return "unreleased (a clone of the repository)"


def archive(root=ROOT):
    """The carried files and their stamp as one gzipped tar, the same bytes for the same files."""
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.PAX_FORMAT) as tar:
        def add(name, data):
            info = tarfile.TarInfo(name)
            info.size, info.mode, info.mtime = len(data), 0o644, 0
            tar.addfile(info, io.BytesIO(data))
        for name in carried_files(root):
            add(name, (pathlib.Path(root) / name).read_bytes())
        add(STAMP, (json.dumps({"version": version(root), "digest": digest(root)}, indent=2) + "\n").encode("utf-8"))
    return gzip.compress(raw.getvalue(), mtime=0)


def digest_said(root=ROOT):
    """What `digest` says inside the VM: the copy's stamp as it was carried, and its version and digest as its files are now."""
    try:
        stamp = json.loads((pathlib.Path(root) / STAMP).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        stamp = None
    return {"stamp": stamp, "version": version(root), "digest": digest(root)}


def in_vm(script, *words):
    """A shell's line that runs one of this plugin's scripts in the VM, from its copy there, in the project's copy."""
    return f'python3 -I "$HOME/{VM_FOLDER}/build/{script}"' + "".join(" " + shlex.quote(word) for word in words)


def the_copy(machine):
    """(as here | another | none | not known, a plain sentence): this plugin's files in the VM, against this machine's."""
    code, said = machine.vm(in_vm("steer.py", "digest"), timeout=120)
    try:
        held = json.loads(said.strip().splitlines()[-1]) if code == 0 and said.strip() else None
    except ValueError:
        held = None
    if held is None:
        if code == 0 or "No such file" in said or "can't open file" in said:
            return "none", "this plugin's files are not in the VM yet"
        return "not known", f"the VM could not be asked for this plugin's files ({start.last(said)})"
    here, its = (version(), digest()), (held.get("version"), held.get("digest"))
    stamp = held.get("stamp") or {}
    if its == here and stamp.get("digest") == its[1]:
        return "as here", f"this plugin's files in the VM are this machine's, file for file (version {here[0]})"
    if stamp.get("digest") and stamp.get("digest") != its[1]:
        return "another", f"this plugin's files in the VM were changed after they were carried (version {its[0]}): they are carried again, whole"
    return "another", (f"this plugin's files in the VM are not this machine's (there: version {its[0]}, {str(its[1])[:12]}; here: version {here[0]}, "
                       f"{here[1][:12]}): a build is never run on another copy's scripts, and they are carried again, whole")


def carry(machine, out):
    """This plugin's files sent into the VM, whole, and their stamp: (how it ended, what was said)."""
    code, name = machine.named()
    if code != 0:
        return code, name
    files = carried_files()
    code, said = machine.tool("exec", "-i", name, "sh", "-c", UNPACK, timeout=600, given=archive())
    if code != 0:
        return code, f"the VM tool could not lay this plugin's files in the VM ({start.last(said)})"
    found, words = the_copy(machine)
    if found != "as here":
        return 1, f"this plugin's files were sent into the VM, and are not as here once there: {words}"
    print(f"{len(files)} files of this plugin (version {version()}) are in the VM at ~/{VM_FOLDER}, stamped, and found there as here.", file=out)
    return 0, ""


# --- the owner's machine: what the build needs -----------------------------------------------------------------------------------------

def inspected(machine):
    """What the startup's machine script says of the VM tool and the project's VM, read into {words: ...}."""
    code, said = machine.inspect()
    lines = said.splitlines()
    found = {"said": said, "read": code == 0 and not any("REFUSED" in line for line in lines)}
    found["unsupported"] = next((line[2:] for line in lines if "NOT supported by the VM tool" in line), "")
    found["installed"] = not any("): not installed" in line for line in lines) and not found["unsupported"]
    found["install"] = next((line.split("(not run): ", 1)[1] for line in lines if "the command that would install it (not run): " in line), "")
    found["signed in"] = not any("signed in to the VM tool: no" in line for line in lines)
    locks = next((line for line in lines if line.startswith("- locks: ")), "")
    found["locks"] = locks[len("- locks: "):]
    found["locks on"] = bool(re.match(r"- locks: all \d+ on$", locks))
    found["off"] = [line.strip()[len("- OFF: "):] for line in lines if line.strip().startswith("- OFF: ")]
    # Named sites the owner's own rule lets every VM reach beyond the list (`machine.sh`, `also_line`): said, covered by the yes, and no lock off.
    found["also"] = next(([host.strip() for host in line[len(ALSO):].split(",")] for line in lines if line.startswith(ALSO)), [])
    found["vm"] = next((line.split(": ", 1)[1].split()[0] for line in lines if line.startswith("- VM for this project: ")), "none")
    found["web open"] = any(line.startswith("- websites from this VM: any can be read") for line in lines)
    found["system"] = next((line[len("- system: "):] for line in lines if line.startswith("- system: ")), "")
    return found


ALSO = "- every VM of this machine can also reach, by a rule of the user's own: "


SIGN_IN_LINE = "sbx secret set anthropic"
GLOBAL = "(global)"


def the_sign_in(machine, name):
    """(the row of `sbx secret ls` that holds the model's sign-in for every VM or for this one: [scope, type, name, what its SECRET column says], or
    None and why). Only the table the tool prints is read, and it prints no value."""
    code, said = machine.tool("secret", "ls", timeout=120)
    if code != 0:
        return None, f"the VM tool could not list the secrets it holds ({start.last(said)})"
    rows = [line.split(None, 3) for line in said.splitlines() if line.strip() and not line.split()[0] == "SCOPE"]
    for row in rows:
        if len(row) >= 3 and row[1] == "service" and row[2] == "anthropic" and row[0] in (GLOBAL, name):
            return row, ""
    other = [row[0] for row in rows if len(row) >= 3 and row[1] == "service" and row[2] == "anthropic"]
    return None, ("the VM tool holds no sign-in of the model's service for every VM or for this one" + (f" (one is held for {', '.join(other)} alone)" if other else "")
                  + ": a session in the VM could not sign in. Setting it is yours, in your own terminal, since it asks questions")


def gh_at(machine):
    """The full path of the code host's tool on this machine, as the VM tool runs it to read the sign-in, or None."""
    found = shutil.which("gh", path=machine.environ.get("PATH"))
    return pathlib.Path(found).resolve().as_posix() if found else None


def shared(read, path):
    """Whether a path of this machine is in a folder a VM is given: the project's own, or the one beside it its planning documents are copied to."""
    target = pathlib.Path(path).resolve()
    return any(folder == target or folder in target.parents for folder in (read["project"].resolve(), pathlib.Path(f"{read['project'].resolve()}-planning")))


def keep_line(name, gh):
    """The VM tool's own documented form: the sign-in read by running `gh auth token` on this machine whenever the VM's requests need it, for one VM."""
    return f"sbx secret set github --sandbox {name} --command '{gh} auth token'"


def vm_name(machine):
    code, name = machine.named()
    return name if code == 0 and name else "the project's VM"


def browser_needed(read, machine, tool):
    """Whether the build installs a browser in the VM: the slice has screens, and the VM has none (a VM not made yet has none: the VM tool's image
    holds no browser). `tool` is what `inspected` read."""
    if not start.has_screens(read):
        return False
    if not tool["read"] or tool["vm"] == "none":
        return True
    return machine.vm(BROWSER_PROBE, timeout=120)[0] != 0


# Where Playwright fetches what it installs: its own site, and the second it falls back to for its video tool (met in the owner's build on 0.1.27:
# that one was refused, 403, and the install was said finished).
PLAYWRIGHT_HOSTS = start.stack.JOURNEY_HOSTS["playwright"]      # one list, the stack's, read by its draw and by the start check too


def wanted_hosts(read, browser):
    """The sites the build allows to this VM alone, under the owner's yes: the stack's, the system's package sites where a browser is installed, and
    Playwright's own where the stack picks it for the journeys."""
    found = [*start.hosts(read), *(start.PACKAGE_SITES if browser else ())]
    if "playwright" in str((start.journeys_of(read) or {}).get("pick", "")).lower():
        found += [host for host in PLAYWRIGHT_HOSTS if host not in found]
    return found


REFUSED_DOWNLOAD = re.compile(r"Download failed: server returned code (\d+)|Approval required for ([\w.-]+)")
APPROVAL = re.compile(r"Approval required for ([\w-]+(?:\.[\w-]+)+)")


def download_refused(said):
    """What an install printed of a download refused, in words, or '': a tool's install can print a refused download and still end 0."""
    hit = REFUSED_DOWNLOAD.search(said)
    if not hit:
        return ""
    host = (APPROVAL.search(said) or [None, "a site"])[1]
    return (f"the install printed a download refused by {host}" + (f" (code {hit.group(1)})" if hit.group(1) else "") + ": it is not finished. The site "
            "is allowed to the VM (`next --do` allows the sites the stack and its picks name), and the install run again")


def sites_refused(machine, name, hosts):
    """Those of these hosts the VM is refused, asked of the VM tool's own check."""
    refused = []
    for host in hosts:
        _code, said = machine.tool("policy", "check", "http", "--sandbox", name, f"https://{host}/")
        if "Allowed:" not in said:
            refused.append(host)
    return refused


def refused_why(read, refused):
    """What the refused sites are fetched from, in words."""
    stack_, system = [host for host in refused if host in start.hosts(read)], [host for host in refused if host not in start.hosts(read)]
    return ("the stack's install and the browser's install fetch from" if stack_ and system else
            "the browser the screens are checked in is installed from (the VM's own system packages)" if system else "the stack's install fetches from")


def allow_line(name, hosts):
    return f"sbx policy allow network --sandbox {name} {','.join(hosts)}"


def allow_sites(read, machine, out):
    """The sites this VM is still refused, of those preflight listed for it (`wanted_hosts`), allowed to it alone by the VM tool: each host named,
    never a pattern, never one off that list, never for every VM. (how it ended, what was said)."""
    tool = inspected(machine)
    name = tool["vm"]
    if not tool["read"] or name == "none" or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name):
        raise Refused(f"no VM of this project is known ({start.last(tool['said'])}): a site is allowed to one VM, never to every VM")
    listed = wanted_hosts(read, browser_needed(read, machine, tool))
    hosts = sites_refused(machine, name, listed) if listed else []
    if any(host not in listed or not start.HOST.match(host) or "*" in host for host in hosts):
        raise Refused(f"{', '.join(hosts)} is not a site preflight listed for {name}, each by its name: nothing is allowed")
    if not hosts:
        print(f"- the VM {name} reaches each of its sites already: {', '.join(listed) or 'none is needed'}", file=out)
        return 0, ""
    code, said = machine.tool("policy", "allow", "network", "--sandbox", name, ",".join(hosts), timeout=120)
    if code != 0:
        return code, f"the VM tool did not allow {', '.join(hosts)} to {name} ({start.last(said)})"
    still = sites_refused(machine, name, hosts)
    if still:
        return 1, f"the VM tool took the rule and still refuses {name} {', '.join(still)}: `{allow_line(name, hosts)}` ({start.last(said)})"
    print(f"- allowed to the VM {name} alone: {', '.join(hosts)}, which {refused_why(read, hosts)}", file=out)
    return 0, said


def install_tool(read):
    """The command the stack's install runs, and how the stack says it is installed in the VM where it is not there ('' where it does not say)."""
    install = start.command_of(read, "install")
    runtime = start.stack.lines_of(read["stacked_"]["sections"].get("the vm", []), "Runtime")
    how = re.search(r"installed with:\s*`?([^`\n]+?)`?\s*$", runtime)
    return (shlex.split(install)[0] if install else ""), (how.group(1).strip() if how else "")


def probed(read, machine):
    """What answers in the VM: {has: [commands], keys: [names set], tool: whether the stack's install tool answers, said}."""
    code, said = machine.vm(PROBE, timeout=120)
    tool, _how = install_tool(read)
    has = re.findall(r"^kd-has (\S+)$", said, re.M)
    found = {"asked": code == 0, "said": said, "has": has, "keys": re.findall(r"^kd-key (\S+)$", said, re.M), "tool": None}
    if code == 0 and tool:
        found["tool"] = machine.vm(f"command -v {shlex.quote(tool)}", timeout=120)[0] == 0
    return found


def host_said(machine, *arguments):
    return requesting.host(machine, requesting.GH, *arguments, timeout=120)


def system_kind(machine):
    """Darwin | Linux | Windows: the system as the startup's own script asks it (`uname -s` on the machine), so the install line said is the one of
    the machine the VM tool's line was given for, and Python's own answer only where `uname` does not answer."""
    code, said = machine.here(["uname", "-s"])
    kernel = said.strip() if code == 0 and said.strip() else "Windows" if os.name == "nt" else os.uname().sysname
    return "Windows" if kernel.startswith(("MINGW", "MSYS", "CYGWIN")) else kernel


def looked(read, machine, browser):
    """Every check of preflight: [(what, yes | no | not shown, the sentence, the owner's line or '')], in order, `browser` whether the build installs
    one (`browser_needed`). Nothing is changed."""
    found = []

    def check(what, answer, said, line=""):
        found.append((what, answer, said, line))
        return answer

    for name, run in (("the plan", start.check_ready), ("merged", start.check_merged)):
        answer, said = run(read, machine)
        check(name, YES if answer == start.YES else NO, said)
    tool = inspected(machine)
    name = vm_name(machine)
    if not tool["read"]:
        check("the VM tool", NO, f"the machine could not be read ({start.last(tool['said'])}): nothing is guessed from an answer the startup's script cannot read")
    elif tool["unsupported"]:
        check("the VM tool", NO, f"this system ({tool['unsupported']}) runs no VM tool, and a build runs nowhere but in a VM")
    elif not tool["installed"]:
        check("the VM tool", NO, "the VM tool (Docker Sandboxes, `sbx`) is not installed", tool["install"])
    else:
        check("the VM tool", YES, f"installed, on {tool['system'] or 'this system'}")
    ready = tool["read"] and tool["installed"] and not tool["unsupported"]
    if ready:
        if not tool["signed in"]:
            check("signed in to the VM tool", NO, "the VM tool is not signed in: it opens a browser, so it is yours to run", "sbx login")
            ready = False
        else:
            check("signed in to the VM tool", YES, "signed in")
    if ready:
        if tool["locks on"] and tool["also"]:
            check("every lock on", YES, f"nothing inside a VM can reach your browser or your clipboard. By a rule of your own, every VM of this machine can also reach "
                  f"{', '.join(tool['also'])}, and so can this one: the build uses none of them, and your yes covers it")
        elif tool["locks on"]:
            check("every lock on", YES, f"{tool['locks']}: nothing inside a VM can reach your browser, your clipboard or a site off its list")
        else:
            check("every lock on", NO, f"a lock is off ({'; '.join(tool['off']) or tool['locks']}): turning it on changes the VM tool for every VM, so it is yours",
                  f'sh "{MACHINE_SH.as_posix()}" secure')
    if ready:
        row, said = the_sign_in(machine, tool["vm"] if tool["vm"] != "none" else name)
        if row is None:
            check("the model's sign-in", NO, said, SIGN_IN_LINE)
        else:
            check("the model's sign-in", YES, f"the VM tool holds your subscription's sign-in for {'every VM' if row[0] == GLOBAL else row[0]} "
                  f"(it says: {row[3] if len(row) > 3 else 'nothing more'}), and adds it to the model's requests outside the VM: it never enters the VM")
    exists = ready and tool["vm"] != "none"
    if not ready:
        check("the project's VM", UNSHOWN, "not asked: the VM tool comes first")
    elif not exists:
        check("the project's VM", UNSHOWN, f"there is none yet: {name} is made by the build, after your yes (a private copy of this repository). "
              "The VM tool, its sign-in and its locks above are what making it needs; that it is made is shown only once it is")
    else:
        check("the project's VM", YES, f"{tool['vm']} is there" + (", and can still read any website, as it could while the project was planned: the build locks it "
                                                                  "to its list first" if tool["web open"] else ", locked to its list"))
    hosts, packages = start.hosts(read), list(start.PACKAGE_SITES) if browser else []
    at = tool["vm"] if exists else name
    for what, listed, why in (("the stack's sites", hosts, "which the stack's install fetches from"),
                              ("the system's package sites", packages, "the VM's own system packages, which the browser the screens are checked in is installed from")):
        if not listed and what == "the stack's sites":
            check(what, YES, "the stack lists no site for its install")
        elif not listed:
            continue
        elif not exists:
            check(what, UNSHOWN, f"{', '.join(listed)}, {why}, are allowed by the build to the VM alone once it is made, under your yes")
        else:
            refused = sites_refused(machine, at, listed)
            if refused:
                check(what, UNSHOWN, f"the VM is refused {', '.join(refused)}, {why}, for now: the build allows {'it' if len(refused) == 1 else 'them'} to this VM alone, "
                      "under your yes")
            else:
                check(what, YES, f"the VM may reach {', '.join(listed)}, {why}")
    install, how = install_tool(read)
    if exists:
        vm = probed(read, machine)
        if not vm["asked"]:
            check("the VM answers", NO, f"the VM could not be asked ({start.last(vm['said'])}): the VM tool starts it when it is asked, and preflight is run again")
        else:
            check("Python in the VM", YES if "python3" in vm["has"] else NO, "python3 answers there: the build's scripts run with it" if "python3" in vm["has"] else
                  "python3 does not answer in the VM, and every script of the build runs there with it")
            if not install:
                check("a package installed in the VM", NO, "the stack names no install command: that goes back to the stack stage")
            elif vm["tool"]:
                check("a package installed in the VM", YES, f"`{install}`, the stack's install tool, answers there, and the stack's sites are as above. The install itself "
                      "is first run at step 0, where it is proven held to the lockfile")
            elif how:
                check("a package installed in the VM", UNSHOWN, f"`{install}` is not there yet: the build installs it, as the stack says (`{how}`), and the install itself is first "
                      "run at step 0")
            else:
                check("a package installed in the VM", NO, f"`{install}`, the stack's install tool, does not answer in the VM, and the stack does not say how it is installed: "
                      "that goes back to the stack stage")
            if "claude" not in vm["has"]:
                check("the session's command in the VM", NO, "the session's own command (`claude`) does not answer in the VM: the VM is made by the VM tool's `claude` kind")
            elif vm["keys"]:
                check("the session's command in the VM", NO, f"{', '.join(vm['keys'])} is set in the VM: a session there signs in with your subscription, and no key of the "
                      "model's service is ever in the VM")
            else:
                check("the session's command in the VM", YES, "`claude` answers there, and no key of the model's service is set: a session signs in through "
                      "the VM tool's gatekeeper, as above")
            if start.has_screens(read):
                check("a browser in the VM", UNSHOWN if browser else YES,
                      f"the slice has screens and the VM has no browser yet: the build installs one from the VM's own system packages, with `{BROWSER_INSTALL}`, "
                      "once their sites are allowed and before the start" if browser else "the slice has screens, and a browser answers there to check them in")
            found_, words = the_copy(machine)
            check("this plugin's files in the VM", YES if found_ == "as here" else UNSHOWN, words + ("" if found_ == "as here" else ": the build carries them in first"))
    else:
        check("in the VM", UNSHOWN, "Python, the session's command, the stack's install tool" + (", a browser for the screens" if start.has_screens(read) else "")
              + " and this plugin's files are asked of the VM once it is made")
    code, said = host_said(machine, "--version")
    if code != 0:
        check("the code host's tool", NO, "`gh` is not installed on this machine: the pull request, its issues and its checks are done here with it, never in the VM",
              GH_INSTALL.get(system_kind(machine), GH_INSTALL["Linux"]))
    else:
        code, said = host_said(machine, "auth", "status")
        if code != 0:
            check("the code host's tool", NO, "`gh` is installed and not signed in: signing in is yours, in your own terminal", "gh auth login")
        else:
            check("the code host's tool", YES, "installed and signed in, on this machine only")
            code, said = machine.git("ls-remote", "--exit-code", "origin", "HEAD")
            check("the repository reached", YES if code == 0 else NO, "this machine reaches the repository's remote" if code == 0 else
                  f"this machine does not reach the repository's remote ({start.last(said)}): the branch is sent from here")
            code, said = host_said(machine, "repo", "view", "--json", "nameWithOwner,viewerPermission,hasIssuesEnabled")
            try:
                held = json.loads(said) if code == 0 else None
            except ValueError:
                held = None
            if not isinstance(held, dict):
                check("a pull request and an issue may be opened", NO, f"the code host could not say what you may do in the repository ({start.last(said)})")
            elif held.get("viewerPermission") not in ("ADMIN", "MAINTAIN", "WRITE"):
                check("a pull request and an issue may be opened", NO, f"the account `gh` is signed in as may not push to {held.get('nameWithOwner')} (its permission there: "
                      f"{held.get('viewerPermission') or 'none'}): the branch could not be sent")
            elif not held.get("hasIssuesEnabled"):
                check("a pull request and an issue may be opened", NO, f"{held.get('nameWithOwner')} takes no issues, and what still stands at the end is opened as issues",
                      f"gh repo edit {held.get('nameWithOwner')} --enable-issues")
            else:
                check("a pull request and an issue may be opened", YES, f"you may push to {held.get('nameWithOwner')} ({held['viewerPermission']}) and it takes issues. "
                      "Nothing is opened to show it")
            gh = gh_at(machine)
            if not gh:
                check("your sign-in for the VM", NO, "the code host's tool answers here and its full path is not found on this machine's path: the VM tool runs it by "
                      "that path to read your sign-in")
            elif shared(read, gh):
                check("your sign-in for the VM", NO, f"`{gh}` is in a folder a VM is given: the VM tool runs a command outside any such folder to read your sign-in, "
                      "so that nothing in a VM can change it")
            elif exists and requesting.vm_reaches(machine):
                code, said = machine.vm(shlex.join([*requesting.VM_GH, "api", "user", "-q", ".login"]), timeout=120)
                check("your sign-in for the VM", YES, f"the VM reaches the code host as {said.strip() or 'you'}: {AS_YOU}")
            else:
                check("your sign-in for the VM", UNSHOWN, f"the build gives the VM tool your sign-in for {name} alone, once the VM is made ({keep_line(name, gh)}): "
                      f"{AS_YOU}. That the VM then reaches the code host is shown after, from inside it")
    sections = read["stacked_"]["sections"]
    for host in [host for host in start.stack.named_hosts(sections) if host not in hosts]:
        check("the stack's sites", NO, f"{host}: an install or download of the stack names it, and its `Hosts:` does not list it, so the VM would be "
              "refused it: that goes back to the stack stage")
    for row in start.stack.setup_rows(sections.get(start.stack.SETUP, [])):
        check(f"set up outside: {row['name']}", *set_up(row, machine))
    return found


def set_up(row, machine):
    """(yes | no | not shown, what to say) of one thing the stack says is set up outside before a step needs it (0.1.34). What can be seen without a
    secret is seen: its tool on this machine's path, and its `check:`, a command of that tool, run here and read only for whether it answered (its
    output is never kept or said, as the code host's is not). Nothing is signed in to, made or installed: that is the owner's."""
    fields = row["fields"]
    if row["nothing"]:
        return YES, f"nothing to set up: {row['nothing']}"
    when = f"needed first at {fields.get('first needed', 'a step the stack does not name')}"
    secret = (f"; its secret, {fields['secret']}, is typed by you at the hidden prompt of the open facts' `key` command, never in a file or the conversation"
              if fields.get("secret") else "")
    what = f"{row['says']}, on {fields.get('on', 'a machine the stack does not name')}" + (f", reaching {fields['sites']}" if fields.get("sites") else "")
    if fields.get("by", "").lower().startswith("build"):
        return UNSHOWN, f"{what}: the build sets it up as the plan says, with a sign-in you already gave; {when}{secret}"
    tool, check_ = fields.get("tool", "").split()[:1], fields.get("check", "")
    if tool and not shutil.which(tool[0], path=machine.environ.get("PATH")):
        return NO, f"{what}: yours to set up; `{tool[0]}` is not installed on this machine, and installing it and signing in with it are yours; {when}{secret}"
    if tool and check_:
        code, _said = machine.here(shlex.split(check_))
        if code != 0:
            return NO, f"{what}: yours to set up; `{tool[0]}` is installed and `{check_}` did not answer as signed in: signing in is yours, in your own terminal; {when}{secret}"
        return YES, f"{what}: `{tool[0]}` is installed here and `{check_}` answered (only that it answered is read); {when}{secret}"
    return UNSHOWN, f"{what}: yours to set up before the build reaches it, and nothing here can see whether it is done; {when}{secret}"


def made(read, machine, browser):
    """What will be installed or made, and where, a line each."""
    install, how = install_tool(read)
    name = vm_name(machine)
    proof = ([f"in the VM's copy of the project: the plan's documents as they stand here, one commit under the branch {read['branch']} that is never sent; "
              "what step 0 writes stays on that branch, and the plan's pull request holds none of it"] if read.get("proof") else [])
    return [f"on the VM tool: the VM {name}, a private copy of this repository (made where it is not there yet), its web locked to its list", *proof,
            f"in the VM, in its home (~/{VM_FOLDER}): this plugin's build scripts and the texts its sessions read, version {version()}",
            *([f"in the VM: a browser, Chromium, for the screens to be checked in, from the VM's own system packages (Debian's, at {', '.join(start.PACKAGE_SITES)}), "
               f"with `{BROWSER_INSTALL}`"] if browser else []),
            f"in the VM: the stack's install tool where it is not there" + (f" (`{how}`)" if how else "") + f", and the stack's packages in its copy of the project"
            + (f" (`{start.command_of(read, 'install')}`)" if install else ""),
            *([f"in the VM: the journey tool's own browser, installed by step 0 with `{start.command_of(read, 'browser')}` (about 300 MB downloaded, under a "
               f"minute to three), from the stack's hosts ({', '.join(start.hosts(read)) or 'none named'}); kept in the VM's user's cache, outside the project"]
              if start.journeys_of(read) else []),
            *([f"on this machine, in your project folder: each journey's video, trace and frames, copied out of the VM into {start.made_in(read)}/"
               f"{requesting.end.JOURNEYS}/ before the pull request is opened, kept out of every commit by this folder's own `.git/info/exclude`"]
              if start.journeys_of(read) else []),
            f"in the VM's copy of the project: the branch {read['branch']}, and the build's records in {start.made_in(read)} (in no commit)",
            f"on this machine: the build's records copied out into {build_folder(read).as_posix()} before the VM is destroyed (and the branch fetched here "
            "only where the VM does not reach the code host)",
            f"on the VM tool: your sign-in to the code host, kept for {name} alone and read by running your own `gh` on this machine: {AS_YOU}",
            "on the code host, from the VM: the branch, one pull request, and a follow-up issue for each defect that still stands at the end",
            "after you merge it: the VM destroyed, once each of its commits is here and its records are copied out"]


def sites(read, machine, browser):
    """[(a site the VM may reach, why, how it is allowed)]."""
    also = inspected(machine)["also"]
    return [*((host, why, "on the list every VM of this machine is given (`machine.sh secure`)") for host, why in EVERY_VM),
            *((host, "not used by the build", "allowed to every VM of this machine by a rule of your own") for host in also),
            *((host, "the stack's install fetches its packages there", BY_THE_BUILD) for host in start.hosts(read)),
            *((host, BROWSER_WHY, BY_THE_BUILD) for host in (start.PACKAGE_SITES if browser else ()))]


BY_THE_BUILD = "allowed to this VM alone by the build, under your yes"


def covers(read, machine, browser=None):
    """What the one yes covers, a line each."""
    _install, how = install_tool(read)
    browser = browser_needed(read, machine, inspected(machine)) if browser is None else browser
    hosts, name = wanted_hosts(read, browser), vm_name(machine)
    return [f"making the VM {vm_name(machine)} where it is not there, and locking its web to its list",
            *(["laying the plan's documents as they stand here in the VM's copy, as one commit of the build's branch that no pull request holds, and laying "
               "them again whenever a stage of the plan changes during the proof; once the plan is merged, step 0's commit put on the plan as merged"]
              if read.get("proof") else []),
            f"giving the VM tool your code host's sign-in for that VM alone, and its copy the code host as `origin` over https: {AS_YOU}",
            "carrying this plugin's files into the VM, and again whenever the copy there is not this machine's",
            *([f"allowing exactly these sites to the VM {name} alone, where it is refused them, and no other: {', '.join(hosts)} (`{allow_line(name, hosts)}`)"]
              if hosts else []),
            *([f"installing a browser in the VM for the screens to be checked in, from its own system packages (`{BROWSER_INSTALL}`), where it has none"]
              if start.has_screens(read) else []),
            "installing the stack's install tool in the VM where it is not there" + (f" (`{how}`)" if how else ""),
            f"the start: the branch {read['branch']} and the build's records, made in the VM's copy of the project",
            "every session of the build, in the VM, signed in with your subscription: step 0, the cut, each step, the end's readers and fixers, a red check's fixer",
            "from the VM: the branch sent, the pull request and its follow-up issues opened, its checks watched (from this machine instead, where the VM does "
            "not reach the code host)",
            "after you merge it: the VM destroyed, once its commits and records are out",
            *([f"the VM reaching {', '.join(also)} too, as every VM of this machine does by a rule of your own"] if (also := inspected(machine)["also"]) else [])]


NOT_COVERED = ["the commands only you can run (above), whenever one is needed", "merging the pull request", "a grave defect still standing: hold the slice, or ship "
               "with it as an issue", "a gap that goes back to planning", "a check still red after three rounds of fixes"]
# On the principles way, a build's default, no finding is the owner's (a grave one still standing is counted in the pull request, `grave-standing.md`)
# and a gap is answered in the plan by its planner (met in the owner's build on 0.1.27: the yes promised a serious defect would come back to them).
NOT_COVERED_PRINCIPLES = [NOT_COVERED[0], NOT_COVERED[1], NOT_COVERED[4]]


def not_covered(read):
    """What still comes back to the owner under their yes, by the way the slice is built."""
    return NOT_COVERED_PRINCIPLES if conduct.builder.way_of_build(conduct.conducting(read)) == "principles" else NOT_COVERED


def preflight(read, machine, out, as_json=False):
    browser = browser_needed(read, machine, inspected(machine))
    found = looked(read, machine, browser)
    lines = list(dict.fromkeys(line for _what, _answer, _said, line in found if line))
    listed = sites(read, machine, browser)
    said = {"slice": read["folder"].name, "checks": [{"what": what, "answer": answer, "said": words, **({"line": line} if line else {})}
                                                     for what, answer, words, line in found],
            "made": made(read, machine, browser), "sites": [{"site": host, "why": why, "how": how} for host, why, how in listed], "yours": lines,
            "yes covers": covers(read, machine, browser), "not covered": not_covered(read), "yes": own("yes", read), "holds": not any(answer == NO for _w, answer, _s, _l in found)}
    if as_json:
        print(json.dumps(said, indent=2, ensure_ascii=False), file=out)
        return 0 if said["holds"] else 1
    print(f"Before the {'stack' + chr(39) + 's proof' if read.get('proof') else 'build'} of {read['folder'].name}: each thing it needs, asked here and of the VM. "
          "Nothing was changed." + (" The proof is step 0 of the build, run before the plan's pull request: the same yes covers the build after the merge."
                                    if read.get("proof") else ""), file=out)
    for what, answer, words, _line in found:
        print(f"- {answer}: {what}: {words}", file=out)
    print("\nWhat will be installed or made, and where:", file=out)
    for each in said["made"]:
        print(f"- {each}", file=out)
    print("\nThe sites the VM may reach, and why:", file=out)
    for host, why, how in listed:
        print(f"- {host}: {why} ({how})", file=out)
    print("\nCommands only you can run, in your own terminal, one line each:" if lines else "\nCommands only you can run: none.", file=out)
    for line in lines:
        print(f"  {line}", file=out)
    print("\nYour one yes covers all of this, and nothing is asked again for any of it:", file=out)
    for each in said["yes covers"]:
        print(f"- {each}", file=out)
    print("Still yours when it comes: " + "; ".join(not_covered(read)) + ".", file=out)
    print(f"Your yes is kept with: {said['yes']}" + ("" if said["holds"] else "\nThe build does not go past the first no above until it says yes."), file=out)
    return 0 if said["holds"] else 1


# --- the records on the owner's machine ----------------------------------------------------------------------------------------------

def build_folder(read):
    return allow.build_folder(allow.data_folder(), read["folder"])


def own(verb, read, *more):
    """This script's own command, as the session runs it: during the stack's proof, `prove` for `next`, and preflight with `--proof`."""
    if read.get("proof"):
        verb, more = ("prove" if verb == "next" else verb), ((*more, "--proof") if verb == "preflight" else more)
    return " ".join([f'python3 -I "{(_HERE / "steer.py").as_posix()}"', verb, shlex.quote(start.relative(read, read["folder"])), *more])


def outs(read):
    """The copies of the build's records `out` made, oldest first."""
    folder = build_folder(read)
    found = [path for path in folder.glob("out-*") if re.fullmatch(r"out-\d+", path.name) and (path / requesting.OUT).is_file()] if folder.is_dir() else []
    return sorted(found, key=lambda path: int(path.name.split("-")[1]))


def steered(read):
    path = build_folder(read) / STEERED
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def keep_steered(read, line):
    folder = build_folder(read)
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / STEERED, "a", encoding="utf-8", newline="\n") as kept:
        kept.write(json.dumps(line, ensure_ascii=False) + "\n")


def keep_yes(read, machine, out):
    folder = build_folder(read)
    folder.mkdir(parents=True, exist_ok=True)
    start.write(folder / allow.YES, json.dumps({"slice": read["folder"].resolve().as_posix(), "at": start.now(), "version": version(),
                                                "covers": covers(read, machine), "not covered": not_covered(read), "holds": holds(read, machine)},
                                               indent=2, ensure_ascii=False) + "\n")
    print(f"Your yes for the build of {read['folder'].name} is kept ({(folder / allow.YES).as_posix()}): it covers what preflight said, and nothing of it is asked again. "
          f"Next: {own('next', read)}", file=out)
    return 0


def holds(read, machine):
    """What the one yes covers that would make it another yes were it to change: each site the VM may reach, and what is installed in it. Kept with
    the yes, so that a yes given at the stack's proof is not asked again by the build for the same slice unless one of these changed (0.1.34)."""
    _install, how = install_tool(read)
    return {"sites": sorted(wanted_hosts(read, start.has_screens(read))), "install": start.command_of(read, "install"), "runtime": how,
            "browser": start.has_screens(read)}


def yes_moved(given, read, machine):
    """What changed of what a kept yes covers, in words, or '' (a yes kept before this was kept holds as it is)."""
    was, now_ = (given or {}).get("holds"), holds(read, machine)
    if not isinstance(was, dict) or was == now_:
        return ""
    found = [f"the sites {', '.join(sorted(set(now_['sites']) - set(was.get('sites') or [])))} added" if set(now_["sites"]) - set(was.get("sites") or []) else "",
             f"the sites {', '.join(sorted(set(was.get('sites') or []) - set(now_['sites'])))} no longer needed" if set(was.get("sites") or []) - set(now_["sites"]) else "",
             f"the install is `{now_['install']}`" if now_["install"] != was.get("install") else "",
             f"the install tool is installed by `{now_['runtime']}`" if now_["runtime"] != was.get("runtime") else "",
             "a browser is installed for the screens" if now_["browser"] and not was.get("browser") else ""]
    return "; ".join(each for each in found if each) or "what is made in the VM"


def look_line(read, name):
    """How the owner looks inside the VM themselves, from a terminal of their own: a line the session says once, when the VM is made."""
    folder = read["project"].resolve().as_posix()
    return (f"to look inside the VM yourself, from a terminal of your own: {shlex.join([start.TOOL, 'exec', '-it', '-w', folder, name, 'bash'])} (the project "
            f"is at {folder} there). Looking is safe; changing a file there disturbs the build")


# --- inside the VM: where the build stands --------------------------------------------------------------------------------------------

def spent(read):
    """The sessions the build's records hold: {sessions, minutes, usd, no cost} (`conducted.json`: step 0, the cut, each step and fix; the end's own)."""
    made_ = read["made"]
    conducted = requesting.load_json(made_ / conduct.CONDUCTED) or {}
    steps = [each for each in (conducted.get("steps") or {}).values() if isinstance(each, dict)]
    held = [*steps, *(earlier for each in steps for earlier in each.get("before") or []), conducted.get("step 0") or {}, conducted.get("cut") or {}]
    found = [each["session"] for each in held if isinstance(each, dict) and isinstance(each.get("session"), dict)]
    found += [each for each in (requesting.load_json(made_ / conduct.THE_END) or {}).get("sessions") or [] if isinstance(each, dict)]
    costs = [each["cost usd"] for each in found if isinstance(each.get("cost usd"), (int, float))]
    seconds = [each["seconds"] for each in found if isinstance(each.get("seconds"), (int, float))]
    return {"sessions": len(found), "minutes": round(sum(seconds) / 60, 1), "usd": round(sum(costs), 2), "no cost": len(found) - len(costs)}


def reds(read, machine, kept):
    """{a red round's name: {fixed, left, weakened}} for each red round's finding the VM holds (`red-R.jsonl`)."""
    found = {}
    fixed, left = requesting.fixed_findings(kept), requesting.left_findings(kept)
    for path in sorted(read["made"].glob("red-*.jsonl")):
        finding = f"{path.stem}:1"
        weak = []
        if finding in fixed:
            step = next((number for number, held in (kept.get("steps") or {}).items() if finding in held.get("rows", []) and held.get("commit")), None)
            if step is not None:
                weak = [f"{what}: {each}" for what, lines in requesting.weakened(read, machine, kept, kept["steps"][step]["base"], step).items() for each in lines]
        found[path.stem] = {"fixed": finding in fixed, "left": finding in left, "weakened": weak}
    return found


def vm_state(read, machine):
    """Where the build stands in the VM, from its records alone (see `state`)."""
    kept = register.load(read["register"])
    head = machine.git("rev-parse", "HEAD")[1].strip()
    reached = requesting.reaches(machine, requesting.GH)
    if reached:
        machine.git("fetch", "-q", "origin")            # the code host's branches as they are now: a plan merged again there is seen
    if kept is None:
        return {"register": "none", "head": head, "reaches": reached, "spent": spent(read)}
    proof = {"before merge": kept.get(register.BEFORE_MERGE), "plan": kept.get("plan"), "step 0": kept.get("step 0")}     # what the stack's proof reads
    if start.state(read, kept).startswith("stale"):
        return {"register": "stale", "head": head, "reaches": reached, "spent": spent(read), **proof}
    found, next_ = conduct.stands(read, machine, kept)
    ended = conduct.the_record(read)
    owners = []
    if ended.get("stopped") and conduct.builder.way_of_build(conduct.conducting(read)) != "principles":      # the principles way brings no finding to the owner
        try:
            owners = requesting.owners_said(read, requesting.findings_of(read, kept))
        except (Refused, start.Refused):
            owners = []
    gaps = [{"row": row, "stage": each.get("stage"), "missing": each.get("missing")} for row, each in builder.standing_gaps(kept)]
    stale = builder.stale_step(read, machine, kept, draw=False)
    left = conduct.left_open(read, machine, kept) if stale is None else None
    what = requesting.load_json(read["made"] / requesting.WHAT) or {}
    watched = requesting.watched_lines(read["made"])
    steps = kept.get("steps") or {}
    return {"register": "made", "head": head, "reaches": reached, "stands": [list(each) for each in found], "next": next_, "owners": owners, "gaps": gaps,
            "steps": {"step 0": bool((kept.get("step 0") or {}).get("commit")), "committed": [number for number, held in steps.items() if held.get("commit")],
                      "open": [number for number, held in steps.items() if not held.get("commit")]},
            "plan newer": bool(gaps) and conduct.newer_plan(read, machine), "stopped": (ended.get("stopped") or {}).get("why", ""),
            "unmended": bool((ended.get("stopped") or {}).get("unmended")),
            "written": what.get("head", ""), "opened": requesting.load_json(read["made"] / requesting.OPENED), "watched": watched[-1] if watched else None,
            "reds": reds(read, machine, kept), "spent": spent(read), "stale": {name: stale[name] for name in ("step", "why", "wrong")} if stale else None,
            "open": left, "journeys": journeys_recorded(read), "running": conduct.running_now(read, kept), **proof}


def journeys_recorded(read):
    """{"commit", "files"} of the journeys the end ran (`end.py journeys`): every video, trace and frame it kept, by path from the project's folder;
    None where it ran none."""
    record = requesting.journeys_record(read)
    if not isinstance(record, dict) or not record.get("journeys run"):
        return None
    files = [held[name] for held in record["journeys run"].values() for name in ("video", "trace") if held.get(name)]
    files += [each["frame"] for held in record["journeys run"].values() for each in (held.get("rows") or {}).values() if each.get("frame")]
    return {"commit": record.get("commit", ""), "files": files}


CARRIED_JOURNEYS = "carried.json"       # in the owner's project folder, beside the journeys copied out: the commit they were run on, and their files


def journeys_here(read):
    """The commit the journeys in the owner's project folder were run on, as `journeys_out` kept it, or ''."""
    held = requesting.load_json(read["project"] / start.made_in(read) / requesting.end.JOURNEYS / CARRIED_JOURNEYS)
    return held.get("commit", "") if isinstance(held, dict) else ""


def journeys_out(read, machine, state, out):
    """Each journey's video, trace and frames copied out of the VM by the VM tool's own `cp`, as the records are, into the owner's project folder,
    `building/SLICE-NAME/journeys/`, replacing what an earlier run left there; that folder kept out of every commit by this folder's own
    `.git/info/exclude` (never the project's `.gitignore`); each file the end kept found there. (how it ended, what was said)."""
    code, name = machine.named()
    if code != 0:
        return code, f"the project's VM is not known here ({name})"
    held = state.get("journeys") or {}
    made = read["project"] / start.made_in(read)
    where = (made / requesting.end.JOURNEYS).as_posix()
    with tempfile.TemporaryDirectory(prefix="kd-journeys-") as folder:
        target = pathlib.Path(folder) / requesting.end.JOURNEYS
        code, said = machine.tool("cp", f"{name}:{where}", str(target), timeout=1800)
        if code != 0 or not target.is_dir():
            return code or 1, f"the VM tool could not copy {where} out ({start.last(said)}): the VM is started, and this is done again"
        missing = [path for path in held.get("files", []) if not (target.parent / pathlib.PurePosixPath(path).relative_to(start.made_in(read))).is_file()]
        if missing:
            return 1, f"{len(missing)} files the end kept are not in the copy (the first: {missing[0]}): it is copied again"
        requesting.exclude_building(machine)
        dest = made / requesting.end.JOURNEYS
        if dest.exists():
            shutil.rmtree(dest)
        made.mkdir(parents=True, exist_ok=True)
        shutil.move(str(target), str(dest))
    start.write(dest / CARRIED_JOURNEYS, json.dumps({"commit": held.get("commit", ""), "files": held.get("files", []), "at": start.now()}, indent=2) + "\n")
    print(f"{len(held.get('files', []))} files of the journeys (videos, traces and frames) are in {start.made_in(read)}/{requesting.end.JOURNEYS}/ of your project "
          "folder, kept out of every commit; the pull request names each by that path.", file=out)
    return 0, ""


def asked_state(read, machine, timeout=600):
    """The VM's state, asked of the VM through this plugin's copy there: (the state, or None and why)."""
    code, said = machine.vm(in_vm("steer.py", "state", start.relative(read, read["folder"])), timeout=timeout)
    try:
        return json.loads(said.strip().splitlines()[-1]), ""
    except (ValueError, IndexError):
        return None, f"the VM could not say where the build stands ({start.last(said) if said.strip() else 'it answered nothing'}, exit {code})"


# --- the one next thing ----------------------------------------------------------------------------------------------------------------

def thing(name, side, says, at="", theirs="", keeps="", **more):
    """One next thing: its name, the side it runs on (or `yours`), what it is in a sentence, the point it is done at (for `steered.jsonl`), and for
    the owner's, what is theirs to say and the command that keeps their word."""
    return {"name": name, "side": side, "says": says, "at": at, "theirs": theirs, "keeps": keeps, **more}


def last_watched(dest):
    lines = requesting.watched_lines(dest) if dest else []
    return lines[-1] if lines else None


def request_thing(read, machine, state, latest):
    """The next thing once the end is conducted: what is written, opened, watched, fixed after a red round, merged. Where the VM reaches the code host
    (`state["reaches"]`), each but the merge's sequel is done in the VM, on the build's own folder; else the records are copied out and the pull
    request is done from this machine."""
    head, written, inside = state["head"], state.get("written"), bool(state.get("reaches"))
    watched = state.get("watched") if inside else last_watched(latest)
    kept_in = start.made_in(read) + " in the VM" if inside else latest.as_posix() if latest else "the records copied out"
    if watched and watched.get("result") == "never ran" and watched.get("head") == head:
        names = [each["name"] for each in watched.get("checks", []) if each.get("bucket") in ("fail", "cancel")]
        return thing("never ran", THEIRS, f"the check {', '.join(names)} never ran on the code host twice", at=head,
                     theirs=f"the check {', '.join(names)} never ran on the code host twice: {requesting.NEVER_RAN}"
                            + "".join(requesting.why_never(watched.get("the code host says") or {}, name) for name in names) + ". It was run again once, and again no "
                            "step ran. No fixer is started and no round is counted: what is wrong is on the code host (the workflow's runner, the "
                            "account's minutes), and yours to look at there",
                     keeps=f"once it can run (run it again on the code host, or mend the workflow there): {own('next', read, '--again')}, which "
                           "watches the checks again", watch=VM_SIDE if inside else HERE_SIDE)
    if watched and watched.get("result") == "red" and watched.get("head") == head:
        number = watched.get("round", 1)
        if number >= requesting.ROUNDS:
            return thing("rounds", THEIRS, f"the pull request's checks were red {requesting.ROUNDS} rounds", at=head,
                         theirs=f"{requesting.ROUNDS} rounds of fixes left a check red; the failing lines of each are in {kept_in} (red-1.txt to "
                                f"red-{requesting.ROUNDS}.txt). Whether to look at it yourself, or to hold the slice, is yours: no further fixer is started",
                         keeps="nothing to run: the pull request stays open as it is")
        red = state.get("reds", {}).get(f"red-{number}")
        if red and red["left"]:
            return thing("red left", THEIRS, f"the fixer of red round {number} met a gap", at=head,
                         theirs=f"the fixer of the red check (round {number}) met a gap the plan would have to decide, and left it as an issue: the pull request's "
                                "check stays red. Whether to merge with it red is never asked; holding the slice, or taking it up at its planning stage, is yours",
                         keeps="nothing to run: the gap is taken up at its stage with /kd-dev-team:start")
        if not red and inside:
            return thing("red", VM_SIDE, f"red round {number}: its failing lines, kept in the VM, given to one fresh fixer there", at=head,
                         round=number, checks=watched.get("checks", []))
        if not red:
            return thing("red", VM_SIDE, f"red round {number}: its failing lines carried into the VM and given to one fresh fixer there", at=head,
                         red=(latest / f"red-{number}.txt").as_posix())
    for name, red in sorted((state.get("reds") or {}).items()):
        if red["weakened"]:
            return thing("weakened", THEIRS, f"the fix of {name} weakens a test or a check", at=head,
                         theirs="the fix of the red check weakened a test or a check:\n" + "\n".join(f"  - {each}" for each in red["weakened"])
                                + "\nNothing is sent with it. Whether to put each back by a fix step of its own is yours",
                         keeps="nothing to run until you say: each is put back by a fix step, then `next` again")
    if written != head:
        return thing("write", VM_SIDE, "what is to be opened written in the VM: the checks before it, the text, the follow-up issues and the commits as one file",
                     at=head)
    journeyed = state.get("journeys") or {}
    if journeyed.get("files") and journeyed.get("commit") == head and journeys_here(read) != head:
        return thing("journeys", HERE_SIDE, f"each journey's video, trace and frames copied out of the VM into your project folder, {start.made_in(read)}/"
                     f"{requesting.end.JOURNEYS}/, kept out of every commit, before the pull request that names them is opened", at=head)
    if inside:
        opened = state.get("opened")
        if not opened or opened.get("head") != head:
            return thing("open", VM_SIDE, "the branch sent from the VM, each follow-up issue opened once, then the pull request", at=head)
        if watched is None or watched.get("head") != head or watched.get("result") == "not settled":
            return thing("watch", VM_SIDE, f"the pull request's checks watched from the VM to a settled result ({opened['url']})", at=head)
        return settled(read, machine, head, opened, watched, inside)
    opened = requesting.load_json(latest / requesting.OPENED) if latest else None
    what = requesting.load_json(latest / requesting.WHAT) if latest else None
    if not what or what.get("head") != head:
        return thing("out", HERE_SIDE, "the build's records copied out of the VM into a new folder on this machine, for the pull request to be opened "
                     "from here", at=head)
    if not opened or opened.get("head") != head:
        return thing("open", HERE_SIDE, "the branch fetched here and sent, each follow-up issue opened once, then the pull request", at=head)
    if watched is None or watched.get("head") != head or watched.get("result") == "not settled":
        return thing("watch", HERE_SIDE, f"the pull request's checks watched to a settled result ({opened['url']})", at=head)
    return settled(read, machine, head, opened, watched, inside)


def settled(read, machine, head, opened, watched, inside):
    """The next thing once the checks have settled on the head: none ran, or green and merged or not."""
    if watched["result"] == "none":
        return thing("no checks", THEIRS, "no check ran on the pull request", at=head,
                     theirs=f"no check ran on {head[:7]} in {requesting.MINUTES} minutes: no result is never green. The workflow is looked at (it runs on a pull "
                            "request)", keeps=f"once a check runs: {own('next', read, '--again')}")
    asked = ("pr", "view", opened["branch"], "--json", "state")
    code, said = machine.vm(shlex.join([*requesting.VM_GH, *asked]), timeout=120) if inside else host_said(machine, *asked)
    try:
        merged_ = code == 0 and json.loads(said).get("state") == "MERGED"
    except ValueError:
        merged_ = False
    if merged_:
        return thing("merged", HERE_SIDE, "after your merge: what planning's coming-back marks built, and the VM destroyed once its commits and records are out",
                     at=head)
    return thing("merge", THEIRS, f"the pull request is green: {opened['url']}", at=head,
                 theirs=f"merging it is yours: {opened['url']}. Its checks are green on {head[:7]}, and its follow-up issues are linked from it",
                 keeps=f"once you have merged it: {own('next', read, '--do')}")


WORDS = '"WORDS"'


def hold(read, defect):
    """What holding the slice for a grave defect is, in words: its findings that go to the fix fixed by this script's `fix`, run from this machine; the
    others taken back to the stage of the plan, or to research, that has to decide them. A finding whose way is not said goes where its defect does."""
    ways = {each["finding"]: each.get("way") or defect.get("back to") or "the stage `next` names" for each in defect["findings"]}
    fixed = [name for name, way in ways.items() if way == requesting.THE_FIX]
    away = list(dict.fromkeys(way for way in ways.values() if way != requesting.THE_FIX))
    fixing = own("fix", read, *map(shlex.quote, fixed)) if fixed else ""
    if not away:
        return f"fix it, a further round in the VM: {fixing}"
    return f"go back to {' and to '.join(away)}" + (f", and fix {', '.join(fixed)} in a further round in the VM: {fixing}" if fixed else "")


def vm_thing(read, machine, state, latest):
    """The next thing from where the build stands in the VM."""
    head = state.get("head", "")
    if state["register"] == "none":
        return thing("start", HERE_SIDE, "the start: each check before it, then the branch and the register made in the VM's copy", at=head)
    if state["register"] == "stale":
        return thing("register", VM_SIDE, "the register made again from the plan as it stands, keeping what the build wrote", at=head)
    stands = {stage: (how, words) for stage, how, words in state["stands"]}
    at = f"{head}: " + "; ".join(f"{stage} {how}" for stage, how, _words in state["stands"])
    nexts = [stage for stage, how, _words in state["stands"] if how == "next"]
    stage = nexts[0] if nexts else ""
    if stage == "step 0":
        return thing("step0", VM_SIDE, "step 0: one session lays the manifest, the lockfile, the one check and a trivial test, and the start proves them", at=at)
    if stage == "the cut":
        return thing("cut", VM_SIDE, "the cut: one session cuts the register into steps, and the script keeps it where every row is in one step", at=at)
    if stage == "the steps":
        left = state.get("open")
        if left and left.get("gaps alone"):         # nothing to build, every row waiting on a gap: the gap is what comes next, below
            left = None
        if left and left.get("owner"):
            return thing("open", THEIRS, f"step {left['step']} is still open after a session started again for it", at=at,
                         theirs=f"step {left['step']} was left open with its work in it, and a session started again for it ({left['ended']}) did not close it: "
                                f"{len(left['held'])} of {len(left['rows'])} rows held; it lacks {conduct.lacks(left)}. No session is started again on its own. "
                                "Whether one more session tries it is yours; else what it lacks is looked at with its sessions' records in the VM "
                                f"({start.made_in(read)}/{conduct.SESSIONS}/step-{left['step']}/)",
                         keeps=f"for one more session for step {left['step']}: {own('next', read, '--again')}")
        if left:
            # Before the plan merged again is brought in: `bring` is refused while a step is open with its work in it (the owner's real build, 2026-12-17).
            return thing("close", VM_SIDE, f"step {left['step']}, left open with its work in it, closed first: " + (
                "its gate run by script, nothing lacking" if left["gate alone"] else "one session started again to finish it and gate it")
                         + ", then the steps go on" + (", and the plan merged again on the code host is brought in after it" if state["gaps"] and state.get("plan newer") else ""),
                         at=at)
        if state["gaps"] and state.get("plan newer"):
            return thing("bring", VM_SIDE, "the plan merged again on the code host brought into the build's branch, before the register is made again", at=at)
        if state["gaps"]:
            gap = state["gaps"][0]
            return thing("gap", THEIRS, f"{gap['row']} waits on a gap that went to the {gap['stage']} stage", at=at,
                         theirs=f"the plan does not say what {gap['row']} needs (\"{gap['missing']}\"): it is settled at the {gap['stage']} stage of planning, and the plan "
                                f"merged again. The conductor says: {state['next']}",
                         keeps=f"/kd-dev-team:start takes the {gap['stage']} stage up; once the plan is merged again: {own('next', read, '--do')}")
        stale = state.get("stale")
        if stale and stale["wrong"]:
            return thing("reopen", THEIRS, f"step {stale['step']} {stale['why']}, and it cannot be opened again by script", at=at,
                         theirs=f"what is in the way of opening step {stale['step']} again with the cut's rows: " + "; and ".join(stale["wrong"]),
                         keeps=f"once it is put right: {own('next', read, '--do')}, which opens it again by script and starts its session")
        principled = conduct.builder.way_of_build(conduct.conducting(read)) == "principles"     # no audit of each commit on that way (the owner's build, 0.1.27)
        return thing("run", VM_SIDE, (f"step {stale['step']} {stale['why']}: its record is set aside and it is opened again with the cut's rows, by script; then "
                                      if stale else "") + ("the steps: a fresh builder session for each step not yet committed, each held to its outcomes at its "
                                                           "commit; the slice's mutation is made once, at the end (how many are committed is said under where the "
                                                           "build stands)" if principled else
                                                           "the steps: a fresh builder session for each step not yet committed, each through its gate, and the audit "
                                                           "of each commit (how many are committed, and any audit running, is said under where the build stands)"), at=at)
    if stage == "the end":
        if state["owners"]:
            listed = []
            # The fix's command is named only where a finding goes to the fix: a defect that goes back to the plan is not offered a round that would be refused.
            fixable = any(each.get("way") == requesting.THE_FIX for defect in state["owners"] for each in defect["findings"])
            for number, defect in enumerate(state["owners"], 1):
                listed.append(f"  {number}. {defect['defect']}")
                listed += [f"     - {each['finding']}, at {each['place']}: {each['meets']}" for each in defect["findings"]]
                if defect.get("page"):          # what the check of the plan's kept pages said: advice beside the defect, never a reason to keep it from them
                    listed.append(f"     {defect['page']}")
                listed.append(f"     Your choice: hold the slice and {hold(read, defect)}; or ship with it as an issue to be taken next.")
            return thing("grave", THEIRS, f"{len(state['owners'])} grave defects still stand", at=at,
                         theirs="each grave defect that still stands is yours to decide, one at a time:\n" + "\n".join(listed),
                         keeps=((f"to hold the slice and fix it: {own('fix', read, 'FINDING', '...')} (the defect's findings that go to the fix), which runs the "
                                 "round in the VM and says what is next; " if fixable else "") +
                                f"to ship with it as an issue: {own('owner', read, 'FINDING', WORDS)} (FINDING any "
                                f"one of the defect's), then: {own('next', read, '--do')}"), owners=state["owners"])
        if state.get("unmended"):
            # A check of the end's own still said no after two mends (`conduct.py`, `TheEnd.ready`): theirs, with its words; never mended by hand.
            return thing("unmended", THEIRS, "a check before the pull request still says no after two mends", at=at,
                         theirs=f"{state['stopped']} Whether two more mends are tried is yours: each is a fixer in the VM, its words the check's",
                         keeps=f"for two more mends: {own('next', read, '--again')}")
        return thing("end", VM_SIDE, "the end: the end's scripts, the readers side by side, the findings matched, tried, sorted and fixed, the checks before the "
                     "pull request, and a mend of any of them that says no for what a builder can mend", at=at, stopped=state.get("stopped", ""))
    return request_thing(read, machine, state, latest)


def the_next(read, machine, out):
    """([what was found, a line each], the one next thing, what was spent or None). Nothing is changed."""
    stands = []
    latest = (outs(read) or [None])[-1]
    if latest is not None and (requesting.load_json(latest / requesting.MERGED) or {}).get("url"):
        return stands, thing("done", THEIRS, "the pull request is merged and the VM destroyed: the build of this slice is over", theirs="nothing"), None
    if read.get("proof"):
        over = proof_over(read, machine)
        if over:
            return stands, over, None
    tool = inspected(machine)
    yours = []
    if not tool["read"]:
        yours.append(f"the machine could not be read ({start.last(tool['said'])})")
    elif tool["unsupported"] or not tool["installed"] or not tool["signed in"] or not tool["locks on"]:
        yours.append("the VM tool is not ready: " + ("this system runs none" if tool["unsupported"] else "not installed" if not tool["installed"] else
                                                     "not signed in" if not tool["signed in"] else f"a lock is off ({'; '.join(tool['off'])})"))
    if yours:
        return stands, thing("preflight", THEIRS, yours[0], theirs="what preflight says is missing, each with its one line",
                             keeps=f"{own('preflight', read)} says each, then: {own('next', read, '--do')}"), None
    row, said = the_sign_in(machine, tool["vm"] if tool["vm"] != "none" else vm_name(machine))
    if row is None:
        given = allow.yes_kept(allow.data_folder(), read["folder"]) is not None
        return [*stands, *(["your yes: given, and not asked again"] if given else [])], thing(
            "sign-in", THEIRS, said, theirs="giving the VM tool your subscription's sign-in, in your own terminal (it asks you questions)",
            keeps=f"{SIGN_IN_LINE}, then: {own('next', read, '--do')}"), None
    stands.append(f"the VM tool: ready ({tool['locks']}), holding the model's sign-in for {'every VM' if row[0] == GLOBAL else row[0]}")
    given = allow.yes_kept(allow.data_folder(), read["folder"])
    moved = yes_moved(given, read, machine) if given is not None else ""
    if given is None or moved:
        # A yes given at the stack's proof is the build's too, unless what it covers changed since (0.1.34): then it is asked again, saying what.
        return stands, thing("yes", THEIRS, f"what your yes covered has changed since you gave it: {moved}" if moved else "the one yes is not given yet",
                             theirs=f"your one yes: {own('preflight', read)} says plainly what it covers", keeps=own("yes", read)), None
    stands.append("your yes: given")
    if tool["vm"] == "none":
        return stands, thing("create", HERE_SIDE, f"the project's VM made ({vm_name(machine)}), a private copy of this repository", at=vm_name(machine)), None
    stands += [f"the VM: {tool['vm']}", look_line(read, tool["vm"])]
    if tool["web open"]:
        return stands, thing("lock", HERE_SIDE, "the VM's web locked to its list again, before anything is built", at=tool["vm"]), None
    # What needs none of the VM's own sites first (the code host's sign-in, this plugin's files), then those sites allowed, then what needs them.
    if requesting.vm_reaches(machine):
        stands.append("the code host: reached from the VM")
    elif not [each for each in steered(read) if each.get("name") == "host" and each.get("at") == tool["vm"]]:
        return stands, thing("host", HERE_SIDE, f"your code host's sign-in kept by the VM tool for {tool['vm']} alone, and the VM's copy given the code host as "
                             "`origin` over https", at=tool["vm"]), None
    else:
        stands.append("the code host: reached from this machine only (the VM does not reach it after its sign-in was given, or could not be: `steered.jsonl` says "
                      "which): the pull request is done from here")
    found, words = the_copy(machine)
    if found != "as here":
        return stands, thing("carry", HERE_SIDE, words + (": carried in" if found == "none" else ""), at=f"{tool['vm']}: {found}"), None
    stands.append(f"this plugin's files in the VM: as here (version {version()})")
    browser = browser_needed(read, machine, tool)
    refused = sites_refused(machine, tool["vm"], wanted_hosts(read, browser))
    if refused:
        return stands, thing("sites", HERE_SIDE, f"{', '.join(refused)} allowed to the VM {tool['vm']} alone, which {refused_why(read, refused)}", at=tool["vm"]), None
    stands.append("the sites allowed to this VM alone: " + (", ".join(wanted_hosts(read, browser)) or "none, and none is needed"))
    if browser:
        return stands, thing("browser", VM_SIDE, "the browser the screens are checked in, installed in the VM", at=tool["vm"], command=BROWSER_INSTALL), None
    tool_, how = install_tool(read)
    if tool_ and machine.vm(f"command -v {shlex.quote(tool_)}", timeout=120)[0] != 0:
        if not how:
            return stands, thing("runtime", THEIRS, f"`{tool_}` does not answer in the VM", theirs=f"the stack's install runs `{tool_}`, which is not in the VM, and the stack "
                                 "does not say how it is installed: that goes back to the stack stage", keeps="/kd-dev-team:start takes the stack stage up"), None
        return stands, thing("runtime", VM_SIDE, f"`{tool_}` installed in the VM, as the stack says: `{how}`", at=tool["vm"], command=how), None
    state, why = asked_state(read, machine)
    if state is None:
        return stands, thing("unasked", THEIRS, why, theirs=why, keeps=f"once the VM answers: {own('next', read)}"), None
    stands += [stood(stage, how, words) for stage, how, words in state.get("stands", [])] or [f"the register: {state['register']}"]
    if read.get("proof"):
        return stands, proof_thing(read, machine, state, latest), state.get("spent")
    if state.get("before merge") and state["register"] != "none":
        # A register the stack's proof made before the plan's merge: step 0's commit is put on the plan as merged before anything else (0.1.34).
        return stands, thing("arrive", HERE_SIDE, "step 0, proven before the plan's merge, put on the plan as merged: the checks that guard your folder and "
                             "the VM asked again, the default branch carried into the VM's copy, step 0's commit put on it and the register made again there",
                             at=state.get("head", "")), state.get("spent")
    return stands, {**vm_thing(read, machine, state, latest), "running": state.get("running") or []}, state.get("spent")


# --- the stack's proof, the last thing of planning (0.1.34) ---------------------------------------------------------------------
#
# The owner's word (2026-12-21), after two real builds each found one fault of the stack at a time at step 0, each mended through another plan pull
# request: "Maybe step 0 of build needs to run as the last step of the planning phase". `prove SLICE` takes the build's own way, thing by thing, as
# `next` does, up to step 0 proven and committed in the VM, on a plan that is not merged: its documents as they stand here are laid on the build's
# branch in the VM as a commit of their own (`start.lay_plan`). A stage of the plan changed meanwhile (a fault of the stack mended at its stage) is laid
# again, and step 0 put on it (`start.py onto`), with no word of the owner's. Proven, it draws `NNN_proven.md` in the slice's folder, which the plan's
# drawing quotes and the stage script reads; the plan's pull request is then opened as before. After the merge, `next` finds the register made before
# it (`before the merge`) and puts step 0's commit on the plan as merged (`arrive`).

PROVEN = "proven.md"
PROVEN_STAMP = re.compile(r"<!-- drawn from: (\d*); proven: (yes|no) -->")
STAGE_ON = "planning goes on: the documents are read again, and the plan's own stage comes next"


def proven_drawn(read):
    """The proof's drawing as it stands: {path, mark, proven}, or None where there is none."""
    found = sorted(read["folder"].glob(f"[0-9][0-9][0-9]_{PROVEN}"))
    if not found:
        return None
    stamp = PROVEN_STAMP.search(found[-1].read_text(encoding="utf-8"))
    return {"path": found[-1], "mark": stamp.group(1), "proven": stamp.group(2) == "yes"} if stamp else {"path": found[-1], "mark": "", "proven": False, "unread": True}


def proven_path(read):
    """Where the proof is drawn: the drawing there, or the next number of the planning folder and its slices, as the stage script numbers one."""
    drawn = proven_drawn(read)
    if drawn:
        return drawn["path"]
    planning = read["planning"]
    taken = [int(path.name[:3]) for path in [*planning.glob("[0-9][0-9][0-9]_*"), *planning.glob("slice-*/[0-9][0-9][0-9]_*")]]
    return read["folder"] / f"{max(taken, default=-1) + 1:03d}_{PROVEN}"


def proof_over(read, machine):
    """The proof's thing where nothing of it is left to do here: drawn as the stack stands, not ready to be asked, or the plan merged already. None else."""
    drawn = proven_drawn(read)
    if drawn and not drawn.get("unread") and (not drawn["proven"] or drawn["mark"] == start.stack_mark(read)):
        return thing("over", THEIRS, f"the stack is {'proven' if drawn['proven'] else 'not proven, as its drawing says'} ({start.relative(read, drawn['path'])})",
                     theirs="nothing", keeps=STAGE_ON)
    answer, said = start.check_ready(read, machine)
    if answer != start.YES:
        return thing("not ready", THEIRS, said, theirs=f"nothing of the proof yet: {said}", keeps="the stage it names takes it up; then this again")
    if start.check_merged({**read, "proof": False}, machine)[0] == start.YES:
        return thing("over", THEIRS, "the plan is merged already: the build proves the stack at its own start, as before", theirs="nothing",
                     keeps=f"the build: {own('next', {**read, 'proof': False})}")
    return None


def proof_thing(read, machine, state, latest):
    """The proof's next thing once the VM answers, from where the build stands there: the start, the plan laid again, step 0, or the drawing."""
    head = state.get("head", "")
    if state["register"] == "none":
        return thing("start", HERE_SIDE, "the start for the stack's proof: each check before it, then the plan's documents as they stand here laid in the VM's "
                     "copy as one commit, the build's branch made from it and the register made there", at=head)
    if state["register"] == "stale":
        return thing("register", VM_SIDE, "the register made again from the plan as it stands, keeping what the build wrote", at=head)
    before = state.get("before merge")
    if not before:
        return thing("over", THEIRS, "the build of this slice was started from its plan merged: the stack is proven at that start, as before", theirs="nothing",
                     keeps=STAGE_ON)
    committed = bool((state.get("step 0") or {}).get("commit"))
    restacked = start.restacked(read, {"step 0": state.get("step 0"), register.BEFORE_MERGE: before})       # the one reading of it, as `onto`'s
    if restacked or (not committed and state.get("plan") != read["plan mark"]):
        return thing("lay", HERE_SIDE, "the plan as it stands here laid again in the VM's copy, and step 0 put on it" + (
            ", to be proven again: the stack's drawing changed since" if restacked and state.get("step 0") else ""), at=f"{head}: {read['plan mark']}")
    next_ = vm_thing(read, machine, state, latest)
    if next_["name"] in ("register", "step0"):
        return next_
    return thing("proven", HERE_SIDE, f"the proof drawn in the plan's folder ({start.relative(read, proven_path(read))}): the stack proven in the VM, and where "
                 "step 0 is kept for the build", at=head)


def what_proven(read):
    return "install, checks, tests" + (", journey" if start.journeys_of(read) else "")


def draw_proven(read, machine, state, out):
    """The proof drawn, as it stands in the VM's records: the stack proven on this date, by what, and where step 0 is kept. (how it ended, what was said)."""
    zero = state.get("step 0") or {}
    if not zero.get("commit"):
        return 1, "step 0 is not committed in the VM: nothing is drawn"
    path = proven_path(read)
    name = vm_name(machine)
    text = (f"# The stack proven: {start.plan_.title(read)}\n\n<!-- drawn from: {start.stack_mark(read)}; proven: yes -->\n\n"
            f"Drawn by the build's script (`steer.py prove`), never by hand.\n\n"
            f"The stack was proven in the VM on {start.now()[:10]}: {what_proven(read)}.\n\n"
            f"- Step 0: {zero.get('how', '')}\n"
            f"- It is kept in the VM {name}, on the branch {read['branch']}, as one commit ({zero['commit'][:7]}) on the plan as it stood here. What step 0 "
            "wrote (the manifest, the lockfile, the checks' settings, the workflow, the trivial test) stays there, and the plan's pull request holds none of it.\n"
            "- Once the plan is merged, the build goes on in that VM: step 0's commit is put on the plan as merged, and proven again only where the stack's "
            "drawing changed since. The VM is destroyed only at the owner's word.\n")
    start.write(path, text)
    print(f"The stack was proven in the VM on {start.now()[:10]}: {what_proven(read)}. Drawn in {start.relative(read, path)}; {STAGE_ON}.", file=out)
    return 0, ""


def not_proven(read, why, out):
    """`prove SLICE --not WHY`: the proof not run, at the owner's word or because no VM can be made here, drawn so; the build's first step proves it."""
    if len(why.split()) < 3:
        print("- REFUSED: why the stack is not proven, in a few words (the owner's own, with the date, where it is their word): "
              "`prove SLICE --not \"WHY\"`", file=out)
        return 1
    path = proven_path(read)
    start.write(path, f"# The stack proven: {start.plan_.title(read)}\n\n<!-- drawn from: {start.stack_mark(read)}; proven: no -->\n\n"
                      "Drawn by the build's script (`steer.py prove`), never by hand.\n\n"
                      f"The stack is not proven: {' '.join(why.split())}. The build's first step proves it, after the merge.\n")
    print(f"The stack is not proven, drawn so in {start.relative(read, path)}: the build's first step proves it. {STAGE_ON}.", file=out)
    return 0


def lay_again(read, machine, out):
    """The plan as it stands here laid again in the VM's copy, on the default branch's commit the proof began on, after the check of the user's own
    folder; then, inside the VM, step 0 put on it (`start.py onto`). (how it ended, its last lines)."""
    state, why = asked_state(read, machine)
    if state is None:
        return 1, why
    answer, said = start.check_folder(read, machine)
    if answer == start.NO:
        return 1, f"- NO: the user's own folder: {said}"
    laid, why = start.lay_plan(read, machine, state["before merge"]["default"], out)
    if laid is None:
        return 1, why
    fresh_copy(machine)
    return machine.stream(in_vm("start.py", "onto", start.relative(read, read["folder"]), start.LAID), out)


def arrive(read, machine, out):
    """After the merge, a register the proof made before it: the checks that guard the owner asked again (the plan merged and held here, the user's own
    folder, the tracker, the VM and its locks), the default branch carried into the VM's copy as a bundle (`MERGED`), and, inside the VM, step 0's
    commit put on it (`start.py onto --merged`). (how it ended, its last lines)."""
    found = [(name, *check(read, machine)) for name, check in start.CHECKS if name in ("merged", "the user's own folder", "the tracker", "the VM")]
    default = start.default_branch(read, machine)
    stray = start.strays(read, machine, default) if default else None
    if stray is None or stray:
        found.append(("the plan here", start.NO, f"{default or 'the default branch'} does not hold the plan's documents as they stand here" + (
            f" (the first: {stray[0]})" if stray else "") + ": the plan is merged, and brought here, before step 0 is put on it"))
    start.say_checks(found, out)
    stopped = [name for name, answer, _said in found if answer == start.NO]
    if stopped:
        return 1, f"step 0 is not put on the plan as merged until each of these says yes: {', '.join(stopped)}"
    with tempfile.TemporaryDirectory(prefix="kd-merged-") as folder:
        bundle = pathlib.Path(folder) / "merged.bundle"
        code, said = machine.git("bundle", "create", str(bundle), default)
        if code != 0 or not bundle.is_file():
            return 1, f"the default branch could not be bundled here ({start.last(said)})"
        archive = f"{start.made_in(read)}/merged.b64"
        code, said = machine.put(archive, base64.b64encode(bundle.read_bytes()).decode("ascii"))
    if code != 0:
        return 1, f"the default branch could not be put in the VM's copy ({start.last(said)})"
    code, said = machine.vm(start.FETCH_BUNDLE.format(archive=shlex.quote(archive), branch=default, ref=start.MERGED), timeout=600)
    if code != 0:
        return 1, f"the VM's copy could not take the default branch from its bundle ({start.last(said)})"
    print(f"- {default} as it stands here is in the VM's copy ({start.MERGED})", file=out)
    fresh_copy(machine)
    return machine.stream(in_vm("start.py", "onto", start.relative(read, read["folder"]), start.MERGED, "--merged"), out)


def stood(stage, how, words):
    """A stage as the conductor reads it, a line: where its records say nothing more of it, that is said, and no line ends on a colon."""
    return f"{stage}: {how}: {words}" if str(words).strip() else f"{stage}: {how} (the build's records say nothing more of it)"


def twice(read, next_):
    """The last time this same thing was done at this same point and stopped, or None."""
    if next_["name"] in NOT_TWICE:
        return None
    done = [each for each in steered(read) if each.get("name") == next_["name"] and each.get("at") == next_["at"]]
    return done[-1] if done and done[-1].get("exit") != 0 else None


def said_next(read, machine, out, as_json=False):
    """`next`: where the build stands, the one next thing and the side it runs on. Nothing is changed. Nothing of money: the owner's word for 0.1.34
    ("I don't care about that, make it stop"); what the build spent stays in its records, printed by `state` alone, when asked, and a session
    stopped at its own limit still says so, since that is why it stopped."""
    being = doing_now(read)
    if being:
        # What it said when it began is kept, and where the build stands now is read again from the VM's records: met on 2026-12-15, five hours of
        # "0 of 5 committed" while all five were committed and audited one after another in the VM.
        state, why = asked_state(read, machine) if being.get("side") == VM_SIDE else (None, "")
        now = [stood(stage, how, words) for stage, how, words in state.get("stands", [])] if state else []
        if as_json:
            print(json.dumps({"slice": read["folder"].name, "being done": being, "stands now": now, **({"unread": why} if why else {})}, indent=2, ensure_ascii=False), file=out)
            return 0
        print(f"Being done now, since {being.get('since')}: {being.get('says')} ({being.get('side')}). `next` again once it ends.", file=out)
        if now:
            print("Where it stands now, from the VM's records (nothing was run):", file=out)
            for each in now:
                print(f"- {each}", file=out)
        elif why:
            print(f"Where it stands now could not be read: {why}", file=out)
        say_running((state or {}).get("running"), out)
        return 0
    stands, next_, spent_ = the_next(read, machine, out)
    again = twice(read, next_)
    if as_json:
        print(json.dumps({"slice": read["folder"].name, "stands": stands, "next": next_, "stopped before": again}, indent=2, ensure_ascii=False), file=out)
        return 0
    print(f"Where the build of {read['folder'].name} stands (nothing was run):", file=out)
    for each in stands:
        print(f"- {each}", file=out)
    say_running(next_.get("running"), out)
    say_thing(read, next_, again, out)
    return 0


def say_running(running, out):
    """What runs in the VM now, or was left running there, a line each, as the conductor reads it from its records (`conduct.running_now`)."""
    if running:
        print("Running now in the VM, or left running:", file=out)
        for each in running:
            print(f"- {each}", file=out)


def say_thing(read, next_, again, out):
    if next_["name"] == "over":
        print(f"Done: {next_['says']}.\n  {next_['keeps']}", file=out)
        return
    if next_["side"] == THEIRS:
        print(f"Next (yours): {next_['says']}", file=out)
        print(f"  what is yours to say: {next_['theirs']}", file=out)
        if next_["keeps"]:
            print(f"  the command that keeps your word: {next_['keeps']}", file=out)
        return
    print(f"Next (on {next_['side']}): {next_['says']}", file=out)
    if again:
        print(f"  it was done at this same point and stopped ({again.get('ended')}), its last lines:\n" + "\n".join(f"    {line}" for line in again.get("tail", [])[-8:])
              + (f"\n  what it met that is the stack's goes back to the stack stage, mended there in the working tree and the stack and readiness drawn "
                 f"again: then {own('next', read, '--do')} lays the plan again and proves it, with no word of yours. Anything else is done again only at "
                 f"your word: {own('next', read, '--again')}" if read.get("proof") else
                 f"\n  it is done again only at your word, since it may start its sessions again: {own('next', read, '--again')}"), file=out)
    else:
        print(f"  done by: {own('next', read, '--do')}" + ("  (run as a background command: it can last hours)" if next_["side"] == VM_SIDE else ""), file=out)


# --- doing it ------------------------------------------------------------------------------------------------------------------------

def doing_now(read):
    """What a `--do` running now is doing, or None where none runs (its lock is free)."""
    folder = build_folder(read)
    if not (folder / DOING).is_file():
        return None
    held = sessions.hold("doing", folder)
    if held is not None:
        held.close()
        return None
    return requesting.load_json(folder / DOING) or {"says": "something", "side": "", "since": ""}


def conductor(read, verb, *more):
    return in_vm("conduct.py", verb, start.relative(read, read["folder"]), *more, "--command", SESSION)


def new_out(read):
    """A new folder for the records `out` copies, and the checks watched so far carried into it, so that a red round is counted across them."""
    found, folder = outs(read), build_folder(read)
    taken = [int(path.name.split("-")[1]) for path in folder.glob("out-*") if re.fullmatch(r"out-\d+", path.name)]     # one a copy refused left half made too
    return folder / OUT.format(number=max(taken, default=0) + 1), (found[-1] if found else None)


def run_here(read, machine, out, function, arguments):
    """One of the build's scripts run here, in this process, what it says said on `out` and kept: (how it ended, its last lines)."""
    said = io.StringIO()
    code = function(arguments, said, machine)
    print(said.getvalue().rstrip(), file=out, flush=True)
    return code, "\n".join(said.getvalue().strip().splitlines()[-TAIL:])


def fresh_copy(machine):
    found, words = the_copy(machine)
    if found != "as here":
        raise Refused(f"{words}. Nothing is run in the VM on another copy's scripts: `next` says to carry them again, and `next --do` does")


def do(read, machine, next_, out):
    """The one thing done: (how it ended, its last lines)."""
    name, slice_ = next_["name"], start.relative(read, read["folder"])
    if name == "create":
        code, said = machine.here(["sh", MACHINE_SH.as_posix(), "create"], timeout=1800)
        said += "" if code else "\n- " + look_line(read, vm_name(machine))
    elif name == "lock":
        code, said = machine.here(["sh", MACHINE_SH.as_posix(), "web", "lock"], timeout=300)
    elif name == "carry":
        return carry(machine, out)
    elif name == "sites":
        return allow_sites(read, machine, out)
    elif name == "host":
        return give_host(read, machine, out)
    elif name == "start":
        return run_here(read, machine, out, start.main, ["start", str(read["folder"]), *(["--proof"] if read.get("proof") else [])])
    elif name == "lay":
        return lay_again(read, machine, out)
    elif name == "arrive":
        return arrive(read, machine, out)
    elif name == "proven":
        state, why = asked_state(read, machine)
        return (1, why) if state is None else draw_proven(read, machine, state, out)
    elif name == "journeys":
        state, why = asked_state(read, machine)
        if state is None:
            return 1, why
        return journeys_out(read, machine, state, out)
    elif name in ("open", "watch") and next_["side"] == VM_SIDE:
        fresh_copy(machine)
        return machine.stream(in_vm("request.py", name, slice_), out)
    elif name == "merged" and requesting.vm_reaches(machine):
        dest, _before = new_out(read)
        return run_here(read, machine, out, requesting.main, ["merged", str(read["folder"]), str(dest)])
    elif name in ("out", "open", "watch", "merged"):
        latest = (outs(read) or [None])[-1]
        if name == "out":
            dest, before = new_out(read)
            code, said = run_here(read, machine, out, requesting.main, ["out", str(read["folder"]), str(dest)])
            if code == 0 and before is not None and (before / requesting.WATCHED).is_file():
                shutil.copyfile(before / requesting.WATCHED, dest / requesting.WATCHED)
            return code, said
        return run_here(read, machine, out, requesting.main, [name, str(read["folder"]), str(latest)])
    else:
        fresh_copy(machine)
        if name in ("runtime", "browser"):
            command = next_["command"]
        elif name == "register":
            command = in_vm("start.py", "register", slice_)
        elif name in ("step0", "cut", "end"):
            command = conductor(read, name, *(["--again"] if name == "end" and next_.get("again") else []))
        elif name in ("run", "close"):
            # The principles way, a build's default, audits no step (its mutation is the slice's, at the end); the protocol's audits each.
            audited = conduct.builder.way_of_build(conduct.conducting(read)) == "protocol"
            command = conductor(read, "run") + (" --audit" if audited else "") + (" --again" if next_.get("again") else "")
        elif name == "fix":
            command = conductor(read, "fix", *next_["findings"]) + " --audit"
        elif name == "write":
            refused = carry_acts(read, machine)
            if refused:
                return 1, refused
            command = in_vm("request.py", "write", slice_)
        elif name == "red" and not next_.get("red"):
            fetched_here(read, machine, next_, out)
            command = in_vm("conduct.py", "red", slice_, "--command", SESSION)
        elif name == "bring":
            command = in_vm("conduct.py", "bring", slice_)
        elif name == "red":
            source = pathlib.Path(next_["red"])
            inside = f"{start.made_in(read)}/red/{source.name}"
            code, said = machine.put(inside, source.read_text(encoding="utf-8"))
            if code != 0:
                return code, f"the red round's failing lines could not be put in the VM ({start.last(said)})"
            command = in_vm("conduct.py", "red", slice_, inside, "--command", SESSION)
        else:
            raise Refused(f"{name} is nothing this script does: it is the owner's")
        code, said = machine.stream(command, out)
        refused = download_refused(said) if name in ("runtime", "browser") else ""
        return (1, refused) if code == 0 and refused else (code, said)
    print(said, file=out, flush=True)
    return code, "\n".join(said.splitlines()[-TAIL:])


UNFETCHED = "NO LINES COULD BE FETCHED"
SECTION = re.compile(r"^## (.+?) \((failed|cancelled)\)[ \t]*\n", re.M)


def fetched_here(read, machine, next_, out):
    """The failing lines of a red round watched in the VM, fetched again on this machine for each check whose lines the VM could not fetch, and
    written into the VM's `red-R.txt` before its fixer is started. Met on 2026-12-15: inside the VM the code host's log store refused the fetch
    (HTTP 403), and the fixer would have had no lines. Here the code host's tool is signed in and no site is locked, so no site is added to the
    VM's: `gh run view --job JOB --log-failed`, a list of words and no shell, in the project's folder (`request.failing_lines`), the code host's
    tool found as the sign-in's line finds it. What is fetched is cut to what the red round's finding holds (`conduct.RED_MOST`); where it cannot
    be fetched here either, the file says so, and why (a site that refused, or no log kept)."""
    path = f"{start.made_in(read)}/red-{next_.get('round', 1)}.txt"
    code, held = machine.vm(f"cat -- {shlex.quote(path)}", timeout=120)
    if code != 0 or UNFETCHED not in held:
        return
    links = {each.get("name", ""): each for each in next_.get("checks") or [] if each.get("link")}
    gh = (gh_at(machine) or requesting.GH[0],)
    parts, fetched = SECTION.split(held), []
    text = parts[0]
    for at in range(1, len(parts) - 2, 3):
        name, how, body = parts[at], parts[at + 1], parts[at + 2]
        if body.lstrip().startswith(UNFETCHED) and name in links:
            here = requesting.failing_lines(machine, gh, links[name]).rstrip()
            if not here.startswith(UNFETCHED):
                here = here[-conduct.RED_MOST:]
                fetched.append(name)
            body = f"\n{here}\n\n" if not here.startswith(UNFETCHED) else f"\n{here} (fetched on the owner's machine too)\n\n"
        text += f"## {name} ({how})\n" + body
    code, said = machine.put(path, text)
    if code != 0:
        raise Refused(f"the failing lines fetched here could not be written into the VM's {path} ({start.last(said)}): no fixer was started")
    print(f"- the failing lines the VM could not fetch, fetched on this machine: {', '.join(fetched) or 'none could be'}; written into the VM's {path}", file=out)


def one_at_a_time(read):
    """The lock a `--do` holds while it lasts (the caller closes it), or Refused where one is held already."""
    folder = build_folder(read)
    try:
        folder.mkdir(parents=True, exist_ok=True)
        held = sessions.hold("doing", folder)
    except OSError as error:
        # Met in the conducting cases' paid pass (2026-12-15): a folder that could not be written ended `fix` in a traceback. Read-only, full, or
        # refused: one plain line, and nothing started.
        raise Refused(f"the build's record folder {folder.as_posix()} cannot be written ({error.strerror or type(error).__name__}): nothing was started. "
                      "It is made writable (or given room), and this is run again") from None
    if held is None:
        being = requesting.load_json(folder / DOING) or {}
        raise Refused(f"something is being done already, since {being.get('since', 'a moment ago')}: {being.get('says', 'the build')}. One thing at a time: "
                      "`next` again once it ends")
    return held


def doing(read, machine, next_, out):
    """One thing done, its lock held: said, kept in `steered.jsonl` with its last lines, and where the build stands after it, what was spent and the
    one next thing said."""
    folder = build_folder(read)
    start.write(folder / DOING, json.dumps({"says": next_["says"], "side": next_["side"], "since": start.now(), "pid": os.getpid()}, indent=2) + "\n")
    print(f"Doing (on {next_['side']}): {next_['says']}", file=out, flush=True)
    began = start.now()
    try:
        code, said = do(read, machine, next_, out)
    except (Refused, start.Refused) as error:
        code, said = 1, f"- REFUSED: {error}"
        print(said, file=out)
    keep_steered(read, {"name": next_["name"], "at": next_["at"], "began": began, "ended": start.now(), "exit": code, "tail": said.splitlines()[-TAIL:]})
    (folder / DOING).unlink(missing_ok=True)
    print(f"\n{'Done' if code == 0 else 'It stopped'}: {next_['says']} (it ended {code}).", file=out)
    _stands, after, _spent = the_next(read, machine, out)
    say_thing(read, after, twice(read, after), out)
    return code


def do_next(read, machine, out, again=False):
    held = one_at_a_time(read)
    try:
        stands, next_, spent_ = the_next(read, machine, out)
        if next_["name"] == "never ran" and again:      # the owner's word that the check can run now: it is watched again, and nothing else
            next_ = thing("watch", next_["watch"], "the pull request's checks watched again, at the owner's word, after a check that never ran", at=next_["at"])
        if next_["name"] == "unmended" and again:       # the owner's word for two more mends of the checks before the pull request
            next_ = thing("end", VM_SIDE, "the end again, at the owner's word: two more mends of the checks before the pull request that say no", at=next_["at"],
                          again=True)
        if next_["name"] == "open" and again:           # the owner's word for one more session for a step still open
            next_ = thing("close", VM_SIDE, f"{next_['says']}: one more session for it, at the owner's word, to finish it and gate it", at=next_["at"], again=True)
        before = twice(read, next_)
        if next_["side"] == THEIRS or (before and not again):
            print(f"Where the build of {read['folder'].name} stands:", file=out)
            for each in stands:
                print(f"- {each}", file=out)
            say_thing(read, next_, before, out)
            return 1 if next_["name"] not in ("done", "over") else 0
        return doing(read, machine, next_, out)
    finally:
        held.close()


def fix_round(read, machine, findings, out):
    """`fix`: the owner's word to hold the slice and fix grave defects that stand, one further round in the VM for the findings they named (the
    conductor's `fix ... --audit`: one fixer session, its gate, its audit), then where the build stands and the one next thing, as `next --do` says
    them. Only under the yes, only where the build stops for the owner's word on grave defects, and only for findings of those defects that go to
    the fix: one that goes back to a stage of the plan or to research is refused, with where it goes. This plugin's files are carried in first where
    the VM's copy is not this machine's. Met on 2026-12-15: the owner answered "fix" to two grave defects, and no command of their machine did it."""
    if allow.yes_kept(allow.data_folder(), read["folder"]) is None:
        raise Refused(f"your one yes is not given yet, and a fix round starts a session in the VM under it: {own('preflight', read)} says plainly what it "
                      f"covers, and {own('yes', read)} keeps it")
    findings = list(dict.fromkeys(findings))
    held = one_at_a_time(read)
    try:
        _stands, next_, _spent = the_next(read, machine, out)
        if next_["name"] == "carry":
            next_ = {**next_, "says": next_["says"] + ", before the fix round"}
            print(f"Doing (on {HERE_SIDE}): {next_['says']}", file=out, flush=True)
            began = start.now()
            code, said = carry(machine, out)
            keep_steered(read, {"name": "carry", "at": next_["at"], "began": began, "ended": start.now(), "exit": code, "tail": said.splitlines()[-TAIL:]})
            if code != 0:
                raise Refused(f"{said}: nothing is run in the VM on another copy's scripts, and no fix round was started")
            _stands, next_, _spent = the_next(read, machine, out)
        if next_["name"] != "grave":
            raise Refused(f"no grave defect stands for your word: the build's next thing is {next_['says']} (on {next_['side']}), as "
                          f"{own('next', read)} says. A fix round is asked for only where the build stops on a grave defect")
        theirs = {each["finding"]: each for defect in next_["owners"] for each in defect["findings"]}
        wrong = [name for name in findings if name not in theirs]
        if wrong:
            raise Refused(f"{', '.join(wrong)} is no finding of a grave defect of yours that stands; those that are: {', '.join(theirs)}")
        away = [f"{name} goes back to {theirs[name]['way']}" for name in findings if theirs[name]["way"] != requesting.THE_FIX]
        if away:
            raise Refused("; ".join(away) + ", not to the fix: holding the slice for it is taken up at that stage with /kd-dev-team:start, and the plan merged "
                          f"again; or, to ship with it as an issue: {own('owner', read, 'FINDING', WORDS)}. No fix round was started")
        return doing(read, machine, thing("fix", VM_SIDE, f"a further fix round for {', '.join(findings)}, at your word: one fixer session in the VM, its gate "
                                          "and its audit", at=next_["at"], findings=findings), out)
    finally:
        held.close()


HTTPS = re.compile(r"^(?:ssh://)?git@([^:/]+)[:/](.+?)(?:\.git)?/?$")


def give_host(read, machine, out):
    """The owner's sign-in to the code host kept by the VM tool for the project's VM alone (read on this machine by `gh auth token` whenever the VM's
    requests need it: the token never enters the VM), the VM's copy given the code host as `origin` over https, and whether the VM then reaches it."""
    name, gh = vm_name(machine), gh_at(machine)
    if not gh or shared(read, gh):
        return 1, "the code host's tool is not found on this machine outside the folders a VM is given: preflight says what to do"
    code, said = machine.tool("secret", "set", "github", "--sandbox", name, "--command", f"{gh} auth token", timeout=120)
    if code != 0:
        return code, f"the VM tool did not keep your sign-in for {name} ({start.last(said)})"
    print(f"- your sign-in to the code host is kept by the VM tool for {name} alone: {AS_YOU}", file=out)
    code, url = machine.vm("git remote get-url origin", timeout=120)
    found = HTTPS.match(url.strip()) if code == 0 else None
    if found:
        https = f"https://{found.group(1)}/{found.group(2)}.git"
        code, said = machine.vm(f"git remote set-url origin {shlex.quote(https)}", timeout=120)
        if code != 0:
            return code, f"the VM's copy could not be given {https} as its origin ({start.last(said)})"
        print(f"- the VM's copy fetches and sends over https: origin is {https}", file=out)
    code, said = machine.vm(shlex.join([*requesting.VM_GH, "api", "user", "-q", ".login"]), timeout=120)
    if code != 0 or not said.strip():
        print(f"- the VM does not reach the code host ({start.last(said)}): the pull request is done from this machine instead", file=out)
        return 0, said
    print(f"- the VM reaches the code host as {said.strip()}", file=out)
    return 0, said


def owner_word(read, machine, finding, words, out):
    code, said = machine.vm(in_vm("request.py", "owner", start.relative(read, read["folder"]), finding, words), timeout=300)
    print(said, file=out)
    return code


# --- the commands ------------------------------------------------------------------------------------------------------------------

OUTSIDE_ONLY = ("this is done from the owner's machine, in the project's folder: the code host is signed in to there, and the VM is reached through "
                "the VM tool from there")


ACTS = "acts.md"        # in the build's folder: each act of the conducting session's own, a line each (the owner's word for 0.1.31)


def did(read, what, why, out):
    """An act of the conducting session's own, where the scripts had no answer, written down as it is done: when, what it ran or changed, and why the
    scripts did not cover it. The owner, 2026-12-20: let the agent work with some guidelines, and do not blindly trust its output: the checks judge it."""
    if len(what.split()) < 2 or len(why.split()) < 4:
        print("- REFUSED: what was run or changed, and why the scripts did not cover it, each said in a few words: `did SLICE \"WHAT\" \"WHY\"`", file=out)
        return 1
    path = read["made"] / ACTS
    was = path.read_text(encoding="utf-8") if path.is_file() else "# What the conducting session did where the scripts had no answer\n\n"
    line = f"- {start.now()}: {' '.join(what.split())} (why: {' '.join(why.split())})"
    start.write(path, (was if was.endswith("\n") else was + "\n") + line + "\n")
    print(f"{line[2:]}: kept in {start.made_in(read)}/{ACTS}. Now `next`, for the scripts to say where the build stands.", file=out)
    return 0


def carry_acts(read, machine):
    """The session's own acts, kept on this machine, put in the VM's copy, where the pull request's text is written and counts them: None, or why not."""
    acts = read["made"] / ACTS
    if not acts.is_file():
        return None
    code, said = machine.put(f"{start.made_in(read)}/{ACTS}", acts.read_text(encoding="utf-8"))
    return None if code == 0 else f"the conducting session's acts could not be put in the VM ({start.last(said)})"


# --- watching a `--do` (met in two real builds, 2026-12-22) ---------------------------------------------------------------------------
#
# The owner asked both builds to be told each time a step starts, and `next --do` runs many steps as one command: each conducting session built a
# watcher of its own by hand, and one failed three times. `watch` is that watcher: it reads where the build stands as `next` does, starts nothing,
# and ends with one line at the first change, or by itself after its minutes.

WATCH_MINUTES = 20          # by default: it always ends by itself, and is run again
WATCH_EVERY = 60            # seconds between two looks
clock, pause = time.monotonic, time.sleep       # the unit tests stand in for them


def progress(read, machine):
    """((the steps as the VM's state holds them, or None), the state, or {}), and what the VM said where it could not say."""
    state, why = asked_state(read, machine, timeout=120)
    return ((state or {}).get("steps"), state or {}), why


def steps_said(steps):
    committed, opened = steps.get("committed") or [], steps.get("open") or []
    return f"{len(committed)} steps committed so far, " + (f"step {', '.join(opened)} open" if opened else "none open")


def changed(before, now):
    """The one line of what changed between two looks at the steps, or ''."""
    if not before or not now:
        return ""
    if now.get("step 0") and not before.get("step 0"):
        return "Step 0 is committed."
    done = [number for number in now.get("committed") or [] if number not in (before.get("committed") or [])]
    if done:
        return f"Step {', '.join(done)} is committed: {steps_said(now)}."
    opened = [number for number in now.get("open") or [] if number not in (before.get("open") or [])]
    if opened:
        return f"Step {', '.join(opened)} is opened: {len(now.get('committed') or [])} steps committed so far."
    return ""


def watch(read, machine, out, minutes=WATCH_MINUTES):
    """One line, as soon as a step is committed or opened or the `--do` that runs ends (the build stopped or ended), or after `minutes` with nothing
    changed. It reads; it starts nothing."""
    began = clock()
    (first, _state), _why = progress(read, machine)
    running = doing_now(read)
    if running is None:
        pause(WATCH_EVERY)          # a `--do` started just before may not have taken its lock yet
        running = doing_now(read)
        if running is None:
            print(f"Nothing is being done: {own('next', read)} says where the build stands and what is next.", file=out)
            return 0
    while True:
        pause(WATCH_EVERY)
        if doing_now(read) is None:
            (_now, state), _why = progress(read, machine)
            print("The build is no longer being done (it stopped or ended)" + (f": {state['stopped'][:400]}" if state.get("stopped") else "")
                  + f". {own('next', read)} says where it stands and what is next.", file=out)
            return 0
        (now, _state), why = progress(read, machine)
        line = changed(first, now)
        if line:
            print(line, file=out)
            return 0
        first = now or first
        if clock() - began >= minutes * 60:
            print(f"Nothing changed in {minutes} minutes: " + (steps_said(first) if first else f"where the build stands was not read ({why})")
                  + f"; still being done: {running.get('says', 'something')}. It is run again to go on watching.", file=out)
            return 0


def main(arguments, out=sys.stdout, machine=None):
    if arguments[:1] == ["digest"] and len(arguments) == 1:
        print(json.dumps(digest_said()), file=out)
        return 0
    shapes = {"preflight": (2, 4), "yes": (2, 2), "next": (2, 3), "prove": (2, 4), "owner": (4, 4), "fix": (3, 1000), "state": (2, 2), "did": (4, 4),
              "watch": (2, 4)}
    if not arguments or arguments[0] not in shapes or not shapes[arguments[0]][0] <= len(arguments) <= shapes[arguments[0]][1]:
        print(__doc__, file=out)
        return 2
    verb, folder, rest = arguments[0], arguments[1], arguments[2:]
    options = {"preflight": ([], ["--json"], ["--proof"], ["--proof", "--json"]), "next": ([], ["--json"], ["--do"], ["--again"]),
               "prove": ([], ["--json"], ["--do"], ["--again"])}
    if verb in options and rest not in options[verb] and not (verb == "prove" and rest[:1] == ["--not"] and len(rest) == 2):
        print(__doc__, file=out)
        return 2
    if verb == "watch" and rest and not (len(rest) == 2 and rest[0] == "--minutes" and rest[1].isdigit() and int(rest[1]) > 0):
        print(__doc__, file=out)
        return 2
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    if verb == "prove" or (verb == "preflight" and "--proof" in rest):
        read, rest = {**read, "proof": True}, [each for each in rest if each != "--proof"]
        verb = "next" if verb == "prove" and rest[:1] != ["--not"] else verb
    if verb == "prove":
        return not_proven(read, rest[1], out)
    if verb == "did":
        return did(read, rest[0], rest[1], out)
    machine = machine or Machine(read["project"])
    try:
        if verb == "state":
            if machine.where() != "inside":
                raise Refused(start.INSIDE_ONLY)
            print(json.dumps(vm_state(read, machine), ensure_ascii=False), file=out)
            return 0
        if machine.where() == "inside":
            raise Refused(OUTSIDE_ONLY)
        if verb == "preflight":
            return preflight(read, machine, out, as_json=rest == ["--json"])
        if verb == "yes":
            return keep_yes(read, machine, out)
        if verb == "owner":
            return owner_word(read, machine, rest[0], rest[1], out)
        if verb == "fix":
            return fix_round(read, machine, rest, out)
        if verb == "watch":
            return watch(read, machine, out, int(rest[1]) if rest else WATCH_MINUTES)
        if rest in (["--do"], ["--again"]):
            return do_next(read, machine, out, again=rest == ["--again"])
        return said_next(read, machine, out, as_json=rest == ["--json"])
    except (Refused, start.Refused, register.Unreadable) as error:
        print(f"- REFUSED: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
