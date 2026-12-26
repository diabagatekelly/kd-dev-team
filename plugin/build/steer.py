#!/usr/bin/env python3
"""The one script a session on the owner's machine calls to take a merged plan to a pull request: it says what the build needs and whether each
thing works, keeps the owner's one yes, says the one next thing, and does it. The other scripts of the build decide every step: this one asks them
where the build stands and runs them in the build's worktree.

In the owner's project folder:

    python3 -I steer.py preflight SLICE [--json]     the check before any work starts. It changes nothing. Each thing the build needs, yes, no or
                                                     not shown, with why: the plan merged and ready; git, and a clean way to make the build's
                                                     worktree; the stack's runtime and the other things `## The machine` names, at the stack's
                                                     versions; the stack's install tool; a browser where the slice has screens (the journey tool's own
                                                     browser is installed by its per-user command at step 0); the session's own command; the code
                                                     host's tool, signed in, the repository reached, and leave to push and to open a pull request and
                                                     an issue; each row of `## Set up outside`. Then what will be made and where, each command only
                                                     the owner can run (one line each, all together), and what the one yes covers. Exit 0 where
                                                     nothing says no
    python3 -I steer.py yes SLICE                    the owner's one yes, kept for the slice in this plugin's data folder (`startup/allow.py`,
                                                     `yes_kept`), with what it covers as preflight says it. Run only when the owner has said yes:
                                                     it is asked before it runs, every time
    python3 -I steer.py next SLICE [--json]          where the build stands and the ONE next thing. It reads the records and changes nothing of
                                                     the build (where a gap stands, it fetches the code host's branches), and is safe to call at
                                                     any time, also while a `--do` runs
    python3 -I steer.py next SLICE --do              does that one thing, then says where the build stands again: the start (from this folder), and
                                                     every other thing in the build's worktree, the conductor with the one session command
                                                     (`session_command`), its lines streamed as they come; the pull request opened, watched and
                                                     fixed with the owner's own `gh` and `git`; after the merge the records kept in this folder's
                                                     `building/SLICE-NAME/` and the worktree removed by git. It asks nothing: where the owner's word is
                                                     needed (a grave defect, a gap that went to planning, three red rounds, a merge, a step still open
                                                     after a session started again for it) it stops and says what is theirs to say and the command
                                                     that keeps their word
    python3 -I steer.py next SLICE --again           the same, where the same thing was done at the same point and stopped: done again only at
                                                     the owner's word, since it may start paid sessions again. For a step still open after a
                                                     session started again for it, the owner's word for one more session (the conductor's `run
                                                     ... --again`); for a check before the pull request that still says no after two mends,
                                                     their word for two more (the conductor's `end ... --again`)
    python3 -I steer.py watch SLICE [--minutes N]    run in the background while a `--do` runs, where the owner asked to be told of each step: it
                                                     reads where the build stands as `next` does, a look a minute, starts nothing, and ends with one
                                                     plain line as soon as a step is committed or opened or the `--do` ends (the build stopped or
                                                     ended), and by itself after N minutes (20) with nothing changed; it is then run again
    python3 -I steer.py preflight SLICE --proof [--json]
                                                     the same, for the stack's proof (0.1.34): the plan drawn ready and not merged yet. The one yes
                                                     it asks is the build's
    python3 -I steer.py prove SLICE [--json | --do | --again]
                                                     the stack's proof, the last thing of planning, before the plan's pull request: `next` on the
                                                     build's own way, up to step 0 proven and committed in the build's worktree, on the plan's
                                                     documents as they stand here, laid as one commit no pull request holds; a stage of the plan
                                                     changed meanwhile is laid again, and step 0 put on it, with no word of the owner's. Proven, it
                                                     draws NNN_proven.md in the slice's folder, which the plan's drawing quotes
    python3 -I steer.py prove SLICE --not "WHY"      the proof not run (the owner said no or not now), drawn so: the build's first step proves it
                                                     after the merge, as before
    python3 -I steer.py did SLICE "WHAT" "WHY"       an act of the conducting session's own, where the scripts had no answer (what it ran or changed,
                                                     and why they did not cover it), written down as it is done: a line of `acts.md` in the build's
                                                     records, which the pull request's text counts
    python3 -I steer.py owner SLICE FINDING WORDS    the owner's word on a grave defect, to ship with it as an issue (`request.py owner`)
    python3 -I steer.py fix SLICE FINDING [FINDING ...]
                                                     the owner's word to hold the slice and fix grave defects that stand: one further round for the
                                                     findings named (the conductor's `fix ... --audit`, with the one session command: one fixer, its
                                                     gate, its audit); then where the build stands and the one next thing, as `next --do` says them.
                                                     Refused without the yes, where the build does not stop on grave defects of the owner's, for a
                                                     finding of none of them (those that are are said), and for one whose defect goes back to a
                                                     stage of the plan or to research (where it goes is said). Several findings make one round.
                                                     After it, `next` reads the records again: a grave defect still standing is said again, and
                                                     where none is, the end is run again (`next --do`)
    python3 -I steer.py state SLICE                  where the build stands, from its records alone, as JSON: the conductor's own reading
                                                     (`conduct.py`, `stands`), the defects that are the owner's, a gap, each red round's fix, the
                                                     branch's head, what is written to be opened, and the sessions spent

SLICE is the slice's folder, for example planning/slice-001.

The build's worktree. One for a slice's build, on its branch (`build/SLICE-NAME`), beside the project: `<project>-builds/SLICE-NAME`, outside the
project's folder and any folder git tracks, made by the start with `git worktree add` and found again by git (`git worktree list`, by its branch),
never by a remembered path alone (`start.worktree_of`). Its records are in its own `building/SLICE-NAME/`, kept out of every commit by the
repository's `.git/info/exclude`, which its worktrees share. Each journey's video, trace and frames are copied into this folder's
`building/SLICE-NAME/journeys/` before the pull request that names them is opened, and after the merge every record is kept in this folder's
`building/SLICE-NAME/` and the worktree removed by git (`start.remove_worktree`: never where it holds what is in no commit).

How a conducting session calls it. `next` first, which is quick. `next --do` can last hours (the steps, the end): the session runs it as a background
command, is called back when it ends, reads what it printed, and calls `next` again. It never runs two `--do` at once: a second one while the first
runs is refused (a lock in the data folder, held while the first lasts and let go however it ends), and `next` then says what is being done and since
when. Nothing is done twice: what was done at a point and stopped is not done again at that same point but with `--again`, which is the owner's
word. The session says the running total at each stop, and never asks about money.

A step left open with its work in it (its builder session ended at its ceiling or without a commit; `conduct.left_open`) is closed before anything
else of the steps, and before a plan merged again is brought in (`bring` is refused while a step is open): `next` says how many of its rows are
held, how many lack, and whether its gate alone closes it or a session is needed, and `next --do` runs the conductor's `run`.

The one yes. Before it, `preflight` says plainly what it covers (`covers`), and `next` does nothing but say so. Every session of the build runs on
this machine as the owner: it can run any command they can, with their own sign-ins. What the scripts do about that is guards, not a lock: each
session is started in the worktree, with the code host's and the cloud accounts' sign-ins left out of its environment (`sessions.withheld`) and its
file tools allowed to write only under the worktree (`session_command`); each step's commit is refused where the owner's folder or another worktree
moved since the step opened (`builder.py`, `still`); and each session's record is read for what it named outside the worktree, kept in the build's
records, and said by `next` in one line only where a path it named was changed (`sessions.outside`). There is no spending limit, and no session is
handed a money's ceiling: each keeps only the conductor's guard of minutes against a hang (`sessions.STALL_MINUTES`). Not covered, and the owner's
whenever it comes: what only they can run (installing a tool, signing in), merging, and the stops above.

Where things are kept on the owner's machine: the plugin's data folder (`startup/allow.py`, `data_folder`), `builds/SLICE-N/` for this slice
(`build_folder`): `yes.json`, `steered.jsonl` (each thing done: what, at which point, how it ended, its last lines), `doing.lock` and `doing.json`
while a `--do` runs.

What it asks of the machine goes through the start's `Machine`, with two more seams: the same machine for the worktree (`within`), and a command
whose lines are streamed (`stream`). The unit tests stand in for them. No model, no cost: the sessions `--do` starts are paid, and are the conductor's.
"""
import importlib.util
import io
import json
import os
import pathlib
import platform
import re
import shlex
import shutil
import subprocess
import sys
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

# The one session command, the same for every session the build starts: the model's own command, headless, its text on its standard input, its
# record the tool's stream (whose result line `sessions.py` reads the cost and the ending from), its model the one the conductor hands it for its kind
# (`ANTHROPIC_MODEL`, set from `KD_MODEL` by `sessions.withheld`), no money's ceiling (the owner's word, 2026-12-21), the shell, the files and the
# search and no other tool, nothing asked and nothing unlisted let through, and the file tools that write allowed under the worktree alone (the
# build's records are in it). Its minutes are the conductor's to keep, a guard against a session that hung (`sessions.STALL_MINUTES`).
TOOLS = "Bash,Read,Write,Edit,Glob,Grep"


def edit_rule(worktree):
    """The permission rule that lets the file tools write under `worktree` and nowhere else: an absolute path is written with two slashes, and a
    Windows drive as its letter (`C:/work` as `//c/work`), as the model's command reads its rules."""
    posix = pathlib.Path(worktree).resolve().as_posix()
    drive = re.match(r"([A-Za-z]):/(.*)$", posix)
    return f"Edit(//{drive.group(1).lower()}/{drive.group(2)}/**)" if drive else f"Edit(/{posix}/**)"


def session_command(worktree):
    """The one session command for a build whose worktree is `worktree`, as a line of this system's own shell."""
    return ("claude -p --output-format stream-json --verbose " + start.quoted(f"--tools={TOOLS}") + " "
            + start.quoted(f"--allowed-tools=Bash,Read,Glob,Grep,{edit_rule(worktree)}") + " --permission-mode dontAsk --setting-sources user --strict-mcp-config")


GH_INSTALL = {"Darwin": "brew install gh", "Linux": "sudo apt install gh", "Windows": "winget install --id GitHub.cli"}
YES, NO, UNSHOWN = "yes", "no", "not shown"
# Said before the yes in one plain sentence, in place of a sandbox's promise: the owner's decision of 2026-12-22.
AS_YOU = ("every session of the build runs on this machine as you: it can run any command you can, with your own sign-ins. The scripts start each "
          "in the build's worktree, leave the code host's and cloud accounts' sign-ins out of its environment and let its file tools write only there; "
          "those are guards, not a lock")
HERE_SIDE, THEIRS = "this machine", "yours"
STEERED, DOING = "steered.jsonl", "doing.json"
LONG = ("step0", "cut", "run", "close", "end", "fix", "red", "watch")     # what is run as a background command: it can last hours
NOT_TWICE = ("watch",)          # what is done again at the same point without the owner's word: watching the checks changes nothing
TAIL = 30                       # the last lines of a thing done, kept with it


class Machine(start.Machine):
    """The start's machine, and two more seams: the same machine for another folder, and a command whose lines are said as they come."""

    def within(self, folder):
        """The same machine, for another folder: the build's worktree."""
        return type(self)(folder, self.environ)

    def stream(self, command, out):
        """A list of words run in this machine's folder, its lines said on `out` as they come: (how it ended, its last lines)."""
        try:
            process = subprocess.Popen(command, cwd=self.project, env=self.environ, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        except OSError:
            return 127, f"`{command[0]}` is not on this machine"
        kept = []
        for raw in process.stdout:
            line = start.quiet(raw.decode("utf-8", "replace"))
            if line:
                print(line, file=out, flush=True)
                kept = (kept + [line])[-TAIL:]
        return process.wait(), "\n".join(kept)


def script(name, *words):
    """One of this plugin's scripts as a list of words, run with this Python."""
    return [sys.executable, "-I", str(_HERE / name), *words]


# --- the owner's machine: what the build needs -----------------------------------------------------------------------------------------

def host_said(machine, *arguments):
    return requesting.host(machine, requesting.GH, *arguments, timeout=120)


def install_tool(read):
    """The command the stack's install runs ('' where it names none)."""
    install = start.command_of(read, "install")
    return shlex.split(install)[0] if install else ""


def looked(read, machine):
    """Every check of preflight: [(what, yes | no | not shown, the sentence, the owner's line or '')], in order. Nothing is changed."""
    found = []

    def check(what, answer, said, line=""):
        found.append((what, answer, said, line))
        return answer

    for name, run in (("the plan", start.check_ready), ("merged", start.check_merged), ("the worktree", start.check_worktree)):
        answer, said = run(read, machine)
        check(name, YES if answer == start.YES else NO, said)
    needs = start.machine_said(read, machine)
    if not needs:
        check("the runtime", UNSHOWN, start.check_machine(read, machine)[1])
    for need, held, said in needs:
        check(f"{need['what']} {need['version']}", YES if held else NO, f"`{need['check']}` says {said}" if held else
              f"`{need['check']}` said: {said}. It is to be on this machine at the stack's version, installed by you: the build never installs it, "
              "and never for the whole system", "" if held else need["install"])
    tool = install_tool(read)
    if not tool:
        check("the stack's install tool", NO, "the stack names no install command: that goes back to the stack stage")
    else:
        found_ = machine.which(tool)
        check("the stack's install tool", YES if found_ else NO, f"`{tool}` is on this machine; the install itself is first run at step 0, in the "
              "worktree, where it is proven held to the lockfile" if found_ else f"`{tool}`, which the stack's install runs, is not on this machine: it is "
              "yours to install, as the stack's `## The machine` says")
    if start.has_screens(read):
        browser = machine.browser()
        check("a browser", YES if browser else NO, f"the slice has screens, and {browser} is here to check them in" if browser else
              "the slice has screens and no browser of Chrome's kind (Chrome, Edge, Chromium) is found on this machine: installing one is yours, or "
              "naming the one you have (`KD_BROWSER=<its command>`)")
    if start.journeys_of(read):
        check("the journey tool's browser", UNSHOWN, f"installed at step 0 by the stack's own command, `{start.command_of(read, 'browser')}`, into "
              "your user's cache (about 300 MB): nothing is installed for the whole system")
    claude = machine.which("claude")
    check("the session's command", YES if claude else NO, "`claude` is on this machine: each session of the build is started with it, signed in as "
          "you are" if claude else "`claude`, the command every session of the build is started with, is not on this machine's path")
    code, said = host_said(machine, "--version")
    if code != 0:
        check("the code host's tool", NO, "`gh` is not installed on this machine: the pull request, its issues and its checks are done with it",
              GH_INSTALL.get(platform.system(), GH_INSTALL["Linux"]))
    else:
        code, said = host_said(machine, "auth", "status")
        if code != 0:
            check("the code host's tool", NO, "`gh` is installed and not signed in: signing in is yours, in your own terminal", "gh auth login")
        else:
            check("the code host's tool", YES, "installed and signed in; used by the build's scripts alone, never handed to a session")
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
    sections = read["stacked_"]["sections"]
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
    if tool and not machine.which(tool[0]):
        return NO, f"{what}: yours to set up; `{tool[0]}` is not installed on this machine, and installing it and signing in with it are yours; {when}{secret}"
    if tool and check_:
        code, _said = machine.here(shlex.split(check_))
        if code != 0:
            return NO, f"{what}: yours to set up; `{tool[0]}` is installed and `{check_}` did not answer as signed in: signing in is yours, in your own terminal; {when}{secret}"
        return YES, f"{what}: `{tool[0]}` is installed here and `{check_}` answered (only that it answered is read); {when}{secret}"
    return UNSHOWN, f"{what}: yours to set up before the build reaches it, and nothing here can see whether it is done; {when}{secret}"


def made(read):
    """What will be installed or made, and where, a line each."""
    place = start.worktree_place(read).as_posix()
    install = start.command_of(read, "install")
    proof = ([f"in this folder's repository: the plan's documents as they stand here, one commit ({start.LAID}) the build's branch is made from and that is "
              "never sent; what step 0 writes stays on that branch, and the plan's pull request holds none of it"] if read.get("proof") else [])
    return [*proof, f"on this machine: the build's worktree at {place}, on the branch {read['branch']}, and the build's records in its "
                    f"{start.made_in(read)}/ (in no commit)",
            "in the worktree: the stack's packages" + (f" (`{install}`)" if install else "") + ", where its own install puts them",
            *([f"in your user's cache: the journey tool's own browser, installed by step 0 with `{start.command_of(read, 'browser')}` (about 300 MB downloaded, "
               f"under a minute to three)"] if start.journeys_of(read) else []),
            *([f"in your project folder: each journey's video, trace and frames, copied into {start.made_in(read)}/{requesting.end.JOURNEYS}/ before the pull "
               "request is opened, kept out of every commit by this repository's own `.git/info/exclude`"] if start.journeys_of(read) else []),
            "on the code host, with your own `gh` and `git`: the branch, one pull request, and a follow-up issue for each defect that still stands at the end",
            f"after you merge it: the build's records kept in your project folder's {start.made_in(read)}/, and the worktree removed by git"]


def covers(read):
    """What the one yes covers, a line each."""
    place = start.worktree_place(read).as_posix()
    install = start.command_of(read, "install")
    return [*(["laying the plan's documents as they stand here as one commit the build's branch is made from, that no pull request holds, and laying "
               "them again whenever a stage of the plan changes during the proof; once the plan is merged, step 0's commit put on the plan as merged"]
              if read.get("proof") else []),
            f"making the build's worktree at {place} and its branch {read['branch']}, on this machine",
            f"every session of the build (step 0, the cut, each step, the end's readers and fixers, a red check's fixer) run in that worktree: {AS_YOU}",
            "what the stack installs inside the worktree" + (f" (`{install}`)" if install else "")
            + (f", and the journey tool's browser in your user's cache (`{start.command_of(read, 'browser')}`)" if start.journeys_of(read) else ""),
            "the branch sent, the pull request and its follow-up issues opened, its checks watched, with your own `gh` and `git`",
            "after you merge it: the build's records kept in your project folder, and the worktree removed by git (never where it holds what is in no commit)"]


NOT_COVERED = ["the commands only you can run (above), whenever one is needed", "merging the pull request", "a grave defect still standing: hold the slice, or ship "
               "with it as an issue", "a gap that goes back to planning", "a check still red after three rounds of fixes"]
# On the principles way, a build's default, no finding is the owner's (a grave one still standing is counted in the pull request, `grave-standing.md`)
# and a gap is answered in the plan by its planner (met in the owner's build on 0.1.27: the yes promised a serious defect would come back to them).
NOT_COVERED_PRINCIPLES = [NOT_COVERED[0], NOT_COVERED[1], NOT_COVERED[4]]


def not_covered(read):
    """What still comes back to the owner under their yes, by the way the slice is built."""
    return NOT_COVERED_PRINCIPLES if conduct.builder.way_of_build(conduct.conducting(read)) == "principles" else NOT_COVERED


def preflight(read, machine, out, as_json=False):
    found = looked(read, machine)
    lines = list(dict.fromkeys(line for _what, _answer, _said, line in found if line))
    said = {"slice": read["folder"].name, "checks": [{"what": what, "answer": answer, "said": words, **({"line": line} if line else {})}
                                                     for what, answer, words, line in found],
            "made": made(read), "yours": lines, "yes covers": covers(read), "not covered": not_covered(read), "yes": own("yes", read),
            "holds": not any(answer == NO for _w, answer, _s, _l in found)}
    if as_json:
        print(json.dumps(said, indent=2, ensure_ascii=False), file=out)
        return 0 if said["holds"] else 1
    print(f"Before the {'stack' + chr(39) + 's proof' if read.get('proof') else 'build'} of {read['folder'].name}: each thing it needs, asked on this machine. "
          "Nothing was changed." + (" The proof is step 0 of the build, run before the plan's pull request: the same yes covers the build after the merge."
                                    if read.get("proof") else ""), file=out)
    for what, answer, words, _line in found:
        print(f"- {answer}: {what}: {words}", file=out)
    print("\nWhat will be installed or made, and where:", file=out)
    for each in said["made"]:
        print(f"- {each}", file=out)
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


BUILDER = _HERE.parent / "skills" / "build" / "SKILL.md"      # the one builder's text, where this plugin carries it


def builders(read, machine):
    """Where this plugin carries the one builder, a merged plan is built by it and not in steps: the refusal that says so, or '' where
    there is no builder here, or a build in steps is already under way (its steps cut), which is gone on with as it was begun."""
    if not BUILDER.is_file():
        return ""
    inner, _build = within(read, machine)
    if inner is not None and ((register.load(inner["register"]) or {}).get("steps")):
        return ""
    begin = f'python3 -I "{(_HERE / "build.py").as_posix()}" begin {start.quoted(start.relative(read, read["folder"]))}'
    return ("this script proves the stack before the plan's merge and builds nothing after it: a merged plan is built by one builder who "
            f"holds the whole plan (the build skill is its text). Next: {begin} checks this machine and says what the owner's one yes covers, "
            "changing nothing; it takes up the branch the stack's proof left")


def own(verb, read, *more):
    """This script's own command, as the session runs it: during the stack's proof, `prove` for `next`, and preflight with `--proof`."""
    if read.get("proof"):
        verb, more = ("prove" if verb == "next" else verb), ((*more, "--proof") if verb == "preflight" else more)
    return " ".join([f'python3 -I "{(_HERE / "steer.py").as_posix()}"', verb, start.quoted(start.relative(read, read["folder"])), *more])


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
    start.write(folder / allow.YES, json.dumps({"slice": read["folder"].resolve().as_posix(), "at": start.now(), "covers": covers(read),
                                                "not covered": not_covered(read), "holds": holds(read)}, indent=2, ensure_ascii=False) + "\n")
    print(f"Your yes for the build of {read['folder'].name} is kept ({(folder / allow.YES).as_posix()}): it covers what preflight said, and nothing of it is asked again. "
          f"Next: {own('next', read)}", file=out)
    return 0


def holds(read):
    """What the one yes covers that would make it another yes were it to change: what is installed in the worktree and what the machine must have.
    Kept with the yes, so that a yes given at the stack's proof is not asked again by the build for the same slice unless one of these changed."""
    return {"install": start.command_of(read, "install"), "machine": [f"{need['what']} {need['version']}" for need in start.stack.machine_needs(read["stacked_"]["sections"])],
            "browser": start.has_screens(read)}


def yes_moved(given, read):
    """What changed of what a kept yes covers, in words, or '' (a yes kept before this was kept holds as it is)."""
    was, now_ = (given or {}).get("holds"), holds(read)
    if not isinstance(was, dict) or was == now_:
        return ""
    found = [f"the install is `{now_['install']}`" if now_["install"] != was.get("install") else "",
             f"the machine is to have {', '.join(now_['machine'])}" if now_["machine"] != was.get("machine") else "",
             "a browser is needed for the screens" if now_["browser"] and not was.get("browser") else ""]
    return "; ".join(each for each in found if each) or "what the build makes"


# --- where the build stands, from its records ------------------------------------------------------------------------------------------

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
    """{a red round's name: {fixed, left, weakened}} for each red round's finding the records hold (`red-R.jsonl`)."""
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


def build_state(read, machine):
    """Where the build stands in its worktree, from its records alone (see `state`). `read` and `machine` are the worktree's."""
    kept = register.load(read["register"])
    head = machine.git("rev-parse", "HEAD")[1].strip()
    if kept is None:
        return {"register": "none", "head": head, "spent": spent(read)}
    proof = {"before merge": kept.get(register.BEFORE_MERGE), "plan": kept.get("plan"), "step 0": kept.get("step 0")}     # what the stack's proof reads
    if start.state(read, kept).startswith("stale"):
        return {"register": "stale", "head": head, "spent": spent(read), **proof}
    found, next_ = conduct.stands(read, machine, kept)
    ended = conduct.the_record(read)
    owners = []
    if ended.get("stopped") and conduct.builder.way_of_build(conduct.conducting(read)) != "principles":      # the principles way brings no finding to the owner
        try:
            owners = requesting.owners_said(read, requesting.findings_of(read, kept))
        except (Refused, start.Refused):
            owners = []
    gaps = [{"row": row, "stage": each.get("stage"), "missing": each.get("missing")} for row, each in builder.standing_gaps(kept)]
    if gaps:
        machine.git("fetch", "-q", "origin")        # the code host's branches as they are now: a plan merged again there is seen
    stale = builder.stale_step(read, machine, kept, draw=False)
    left = conduct.left_open(read, machine, kept) if stale is None else None
    what = requesting.load_json(read["made"] / requesting.WHAT) or {}
    watched = requesting.watched_lines(read["made"])
    steps = kept.get("steps") or {}
    return {"register": "made", "head": head, "stands": [list(each) for each in found], "next": next_, "owners": owners, "gaps": gaps,
            "steps": {"step 0": bool((kept.get("step 0") or {}).get("commit")), "committed": [number for number, held in steps.items() if held.get("commit")],
                      "open": [number for number, held in steps.items() if not held.get("commit")]},
            "plan newer": bool(gaps) and conduct.newer_plan(read, machine), "stopped": (ended.get("stopped") or {}).get("why", ""),
            "unmended": bool((ended.get("stopped") or {}).get("unmended")),
            "written": what.get("head", ""), "opened": requesting.load_json(read["made"] / requesting.OPENED), "watched": watched[-1] if watched else None,
            "reds": reds(read, machine, kept), "spent": spent(read), "stale": {name: stale[name] for name in ("step", "why", "wrong")} if stale else None,
            "open": left, "journeys": journeys_recorded(read), "running": conduct.running_now(read, kept), "outside": sessions.changed_outside(read["made"]),
            **proof}


def within(read, machine):
    """(the worktree's read, its machine), or (None, None) where the build has no worktree yet."""
    place = start.worktree_of(read, machine)
    if place is None:
        return None, None
    if place.resolve() == read["project"].resolve():          # run from the worktree itself
        return read, machine
    inner = {**start.load(str(place / start.relative(read, read["folder"]))), "proof": read.get("proof", False)}
    return inner, machine.within(place)


def journeys_recorded(read):
    """{"commit", "files"} of the journeys the end ran (`end.py journeys`): every video, trace and frame it kept, by path from the project's folder;
    None where it ran none."""
    record = requesting.journeys_record(read)
    if not isinstance(record, dict) or not record.get("journeys run"):
        return None
    files = [held[name] for held in record["journeys run"].values() for name in ("video", "trace") if held.get(name)]
    files += [each["frame"] for held in record["journeys run"].values() for each in (held.get("rows") or {}).values() if each.get("frame")]
    return {"commit": record.get("commit", ""), "files": files}


CARRIED_JOURNEYS = "carried.json"       # in the owner's project folder, beside the journeys copied there: the commit they were run on, and their files


def journeys_here(read):
    """The commit the journeys in the owner's project folder were run on, as `journeys_out` kept it, or ''."""
    held = requesting.load_json(read["made"] / requesting.end.JOURNEYS / CARRIED_JOURNEYS)
    return held.get("commit", "") if isinstance(held, dict) else ""


def journeys_out(read, inner, machine, state, out):
    """Each journey's video, trace and frames copied from the worktree's records into the owner's project folder, `building/SLICE-NAME/journeys/`,
    replacing what an earlier run left there, that folder kept out of every commit by the repository's own `.git/info/exclude`, and each file the end
    kept found there. (how it ended, what was said)."""
    held = state.get("journeys") or {}
    source, dest = inner["made"] / requesting.end.JOURNEYS, read["made"] / requesting.end.JOURNEYS
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(source, dest)
    start.exclude_building(machine)
    missing = [path for path in held.get("files", []) if not (read["project"] / path).is_file()]
    if missing:
        return 1, f"{len(missing)} files the end kept are not in the copy (the first: {missing[0]}): it is copied again"
    start.write(dest / CARRIED_JOURNEYS, json.dumps({"commit": held.get("commit", ""), "files": held.get("files", []), "at": start.now()}, indent=2) + "\n")
    print(f"{len(held.get('files', []))} files of the journeys (videos, traces and frames) are in {start.made_in(read)}/{requesting.end.JOURNEYS}/ of your project "
          "folder, kept out of every commit; the pull request names each by that path.", file=out)
    return 0, ""


# --- the one next thing ----------------------------------------------------------------------------------------------------------------

def thing(name, side, says, at="", theirs="", keeps="", **more):
    """One next thing: its name, whose it is (this machine's or the owner's), what it is in a sentence, the point it is done at (for `steered.jsonl`),
    and for the owner's, what is theirs to say and the command that keeps their word."""
    return {"name": name, "side": side, "says": says, "at": at, "theirs": theirs, "keeps": keeps, **more}


def request_thing(read, inner, machine, state):
    """The next thing once the end is conducted: what is written, opened, watched, fixed after a red round, merged."""
    head, written, watched = state["head"], state.get("written"), state.get("watched")
    if watched and watched.get("result") == "never ran" and watched.get("head") == head:
        names = [each["name"] for each in watched.get("checks", []) if each.get("bucket") in ("fail", "cancel")]
        return thing("never ran", THEIRS, f"the check {', '.join(names)} never ran on the code host twice", at=head,
                     theirs=f"the check {', '.join(names)} never ran on the code host twice: {requesting.NEVER_RAN}"
                            + "".join(requesting.why_never(watched.get("the code host says") or {}, name) for name in names) + ". It was run again once, and again no "
                            "step ran. No fixer is started and no round is counted: what is wrong is on the code host (the workflow's runner, the "
                            "account's minutes), and yours to look at there",
                     keeps=f"once it can run (run it again on the code host, or mend the workflow there): {own('next', read, '--again')}, which "
                           "watches the checks again")
    if watched and watched.get("result") == "red" and watched.get("head") == head:
        number = watched.get("round", 1)
        if number >= requesting.ROUNDS:
            return thing("rounds", THEIRS, f"the pull request's checks were red {requesting.ROUNDS} rounds", at=head,
                         theirs=f"{requesting.ROUNDS} rounds of fixes left a check red; the failing lines of each are in {start.made_in(read)} of the build's "
                                f"worktree (red-1.txt to red-{requesting.ROUNDS}.txt). Whether to look at it yourself, or to hold the slice, is yours: no further "
                                "fixer is started", keeps="nothing to run: the pull request stays open as it is")
        red = state.get("reds", {}).get(f"red-{number}")
        if red and red["left"]:
            return thing("red left", THEIRS, f"the fixer of red round {number} met a gap", at=head,
                         theirs=f"the fixer of the red check (round {number}) met a gap the plan would have to decide, and left it as an issue: the pull request's "
                                "check stays red. Whether to merge with it red is never asked; holding the slice, or taking it up at its planning stage, is yours",
                         keeps="nothing to run: the gap is taken up at its stage with /kd-dev-team:start")
        if not red:
            return thing("red", HERE_SIDE, f"red round {number}: its failing lines given to one fresh fixer", at=head, round=number)
    for name, red in sorted((state.get("reds") or {}).items()):
        if red["weakened"]:
            return thing("weakened", THEIRS, f"the fix of {name} weakens a test or a check", at=head,
                         theirs="the fix of the red check weakened a test or a check:\n" + "\n".join(f"  - {each}" for each in red["weakened"])
                                + "\nNothing is sent with it. Whether to put each back by a fix step of its own is yours",
                         keeps="nothing to run until you say: each is put back by a fix step, then `next` again")
    if written != head:
        return thing("write", HERE_SIDE, "what is to be opened written: the checks before it, the text, the follow-up issues and the commits as one file", at=head)
    journeyed = state.get("journeys") or {}
    if journeyed.get("files") and journeyed.get("commit") == head and journeys_here(read) != head:
        return thing("journeys", HERE_SIDE, f"each journey's video, trace and frames copied into your project folder, {start.made_in(read)}/"
                     f"{requesting.end.JOURNEYS}/, kept out of every commit, before the pull request that names them is opened", at=head)
    opened = state.get("opened")
    if not opened or opened.get("head") != head:
        return thing("open", HERE_SIDE, "the branch sent, each follow-up issue opened once, then the pull request", at=head)
    if watched is None or watched.get("head") != head or watched.get("result") == "not settled":
        return thing("watch", HERE_SIDE, f"the pull request's checks watched to a settled result ({opened['url']})", at=head)
    return settled(read, machine, head, opened, watched)


def settled(read, machine, head, opened, watched):
    """The next thing once the checks have settled on the head: none ran, or green and merged or not."""
    if watched["result"] == "none":
        return thing("no checks", THEIRS, "no check ran on the pull request", at=head,
                     theirs=f"no check ran on {head[:7]} in {requesting.MINUTES} minutes: no result is never green. The workflow is looked at (it runs on a pull "
                            "request)", keeps=f"once a check runs: {own('next', read, '--again')}")
    code, said = host_said(machine, "pr", "view", opened["branch"], "--json", "state")
    try:
        merged_ = code == 0 and json.loads(said).get("state") == "MERGED"
    except ValueError:
        merged_ = False
    if merged_:
        return thing("merged", HERE_SIDE, "after your merge: what planning's coming-back marks built, the records kept in your project folder, and the "
                     "build's worktree removed by git", at=head)
    return thing("merge", THEIRS, f"the pull request is green: {opened['url']}", at=head,
                 theirs=f"merging it is yours: {opened['url']}. Its checks are green on {head[:7]}, and its follow-up issues are linked from it",
                 keeps=f"once you have merged it: {own('next', read, '--do')}")


WORDS = '"WORDS"'


def hold(read, defect):
    """What holding the slice for a grave defect is, in words: its findings that go to the fix fixed by this script's `fix`; the others taken back to
    the stage of the plan, or to research, that has to decide them. A finding whose way is not said goes where its defect does."""
    ways = {each["finding"]: each.get("way") or defect.get("back to") or "the stage `next` names" for each in defect["findings"]}
    fixed = [name for name, way in ways.items() if way == requesting.THE_FIX]
    away = list(dict.fromkeys(way for way in ways.values() if way != requesting.THE_FIX))
    fixing = own("fix", read, *map(start.quoted, fixed)) if fixed else ""
    if not away:
        return f"fix it, a further round: {fixing}"
    return f"go back to {' and to '.join(away)}" + (f", and fix {', '.join(fixed)} in a further round: {fixing}" if fixed else "")


def build_thing(read, inner, machine, state):
    """The next thing from where the build stands in its worktree."""
    head = state.get("head", "")
    if state["register"] == "none":
        return thing("start", HERE_SIDE, "the start: each check before it, then the build's worktree and its register made", at=head)
    if state["register"] == "stale":
        return thing("register", HERE_SIDE, "the register made again from the plan as it stands, keeping what the build wrote", at=head)
    at = f"{head}: " + "; ".join(f"{stage} {how}" for stage, how, _words in state["stands"])
    nexts = [stage for stage, how, _words in state["stands"] if how == "next"]
    stage = nexts[0] if nexts else ""
    if stage == "step 0":
        return thing("step0", HERE_SIDE, "step 0: one session lays the manifest, the lockfile, the one check and a trivial test, and the start proves them", at=at)
    if stage == "the cut":
        return thing("cut", HERE_SIDE, "the cut: one session cuts the register into steps, and the script keeps it where every row is in one step", at=at)
    if stage == "the steps":
        left = state.get("open")
        if left and left.get("gaps alone"):         # nothing to build, every row waiting on a gap: the gap is what comes next, below
            left = None
        if left and left.get("owner"):
            return thing("open", THEIRS, f"step {left['step']} is still open after a session started again for it", at=at,
                         theirs=f"step {left['step']} was left open with its work in it, and a session started again for it ({left['ended']}) did not close it: "
                                f"{len(left['held'])} of {len(left['rows'])} rows held; it lacks {conduct.lacks(left)}. No session is started again on its own. "
                                "Whether one more session tries it is yours; else what it lacks is looked at with its sessions' records in the build's worktree "
                                f"({start.made_in(read)}/{conduct.SESSIONS}/step-{left['step']}/)",
                         keeps=f"for one more session for step {left['step']}: {own('next', read, '--again')}")
        if left:
            # Before the plan merged again is brought in: `bring` is refused while a step is open with its work in it (the owner's real build, 2026-12-17).
            return thing("close", HERE_SIDE, f"step {left['step']}, left open with its work in it, closed first: " + (
                "its gate run by script, nothing lacking" if left["gate alone"] else "one session started again to finish it and gate it")
                         + ", then the steps go on" + (", and the plan merged again on the code host is brought in after it" if state["gaps"] and state.get("plan newer") else ""),
                         at=at)
        if state["gaps"] and state.get("plan newer"):
            return thing("bring", HERE_SIDE, "the plan merged again on the code host brought into the build's branch, before the register is made again", at=at)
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
        principled = conduct.builder.way_of_build(conduct.conducting(inner)) == "principles"     # no audit of each commit on that way (the owner's build, 0.1.27)
        return thing("run", HERE_SIDE, (f"step {stale['step']} {stale['why']}: its record is set aside and it is opened again with the cut's rows, by script; then "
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
                                 "round and says what is next; " if fixable else "") +
                                f"to ship with it as an issue: {own('owner', read, 'FINDING', WORDS)} (FINDING any "
                                f"one of the defect's), then: {own('next', read, '--do')}"), owners=state["owners"])
        if state.get("unmended"):
            # A check of the end's own still said no after two mends (`conduct.py`, `TheEnd.ready`): theirs, with its words; never mended by hand.
            return thing("unmended", THEIRS, "a check before the pull request still says no after two mends", at=at,
                         theirs=f"{state['stopped']} Whether two more mends are tried is yours: each is a fixer, its words the check's",
                         keeps=f"for two more mends: {own('next', read, '--again')}")
        return thing("end", HERE_SIDE, "the end: the end's scripts, the readers side by side, the findings matched, tried, sorted and fixed, the checks before the "
                     "pull request, and a mend of any of them that says no for what a builder can mend", at=at, stopped=state.get("stopped", ""))
    return request_thing(read, inner, machine, state)


def outside_line(state):
    """One sentence where a session changed something outside the build's worktree (`sessions.changed_outside`), else ''."""
    changed_ = state.get("outside") or []
    if not changed_:
        return ""
    first = changed_[0]
    return (f"a session of the build ({first['session']}) changed {first['path']}, outside the build's worktree"
            + (f", and {len(changed_) - 1} more paths" if len(changed_) > 1 else "") + ": each is kept in its session's record (outside.json)")


def the_next(read, machine, out):
    """([what was found, a line each], the one next thing, what was spent or None). Nothing is changed."""
    stands = []
    if (requesting.load_json(read["made"] / requesting.MERGED) or {}).get("url"):
        return stands, thing("done", THEIRS, "the pull request is merged and the build's worktree removed: the build of this slice is over", theirs="nothing"), None
    if read.get("proof"):
        over = proof_over(read, machine)
        if over:
            return stands, over, None
    given = allow.yes_kept(allow.data_folder(), read["folder"])
    moved = yes_moved(given, read) if given is not None else ""
    if given is None or moved:
        # A yes given at the stack's proof is the build's too, unless what it covers changed since (0.1.34): then it is asked again, saying what.
        return stands, thing("yes", THEIRS, f"what your yes covered has changed since you gave it: {moved}" if moved else "the one yes is not given yet",
                             theirs=f"your one yes: {own('preflight', read)} says plainly what it covers", keeps=own("yes", read)), None
    stands.append("your yes: given")
    inner, build = within(read, machine)
    if inner is None:
        return stands, (proof_thing if read.get("proof") else build_thing)(read, None, machine, {"register": "none", "head": ""}), None
    stands.append(f"the build's worktree: {build.project.as_posix()}, on {read['branch']}")
    state = build_state(inner, build)
    stands += [stood(stage, how, words) for stage, how, words in state.get("stands", [])] or [f"the register: {state['register']}"]
    if outside_line(state):
        stands.append(outside_line(state))
    if read.get("proof"):
        return stands, proof_thing(read, inner, build, state), state.get("spent")
    if state.get("before merge") and state["register"] != "none":
        # A register the stack's proof made before the plan's merge: step 0's commit is put on the plan as merged before anything else (0.1.34).
        return stands, thing("arrive", HERE_SIDE, "step 0, proven before the plan's merge, put on the plan as merged: the plan's checks asked again, step 0's "
                             "commit put on the default branch and the register made again", at=state.get("head", "")), state.get("spent")
    return stands, {**build_thing(read, inner, build, state), "running": state.get("running") or []}, state.get("spent")


# --- the stack's proof, the last thing of planning (0.1.34) ---------------------------------------------------------------------
#
# The owner's word (2026-12-21), after two real builds each found one fault of the stack at a time at step 0, each mended through another plan pull
# request: "Maybe step 0 of build needs to run as the last step of the planning phase". `prove SLICE` takes the build's own way, thing by thing, as
# `next` does, up to step 0 proven and committed in the build's worktree, on a plan that is not merged: its documents as they stand here are laid as
# a commit of their own (`start.lay_plan`) the worktree's branch is made from. A stage of the plan changed meanwhile (a fault of the stack mended at its
# stage) is laid again, and step 0 put on it (`start.py onto`), with no word of the owner's. Proven, it draws `NNN_proven.md` in the slice's folder,
# which the plan's drawing quotes and the stage script reads; the plan's pull request is then opened as before. After the merge, `next` finds the
# register made before it (`before the merge`) and puts step 0's commit on the plan as merged (`arrive`).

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


def proof_thing(read, inner, machine, state):
    """The proof's next thing, from where the build stands in its worktree: the start, the plan laid again, step 0, or the drawing."""
    head = state.get("head", "")
    if state["register"] == "none":
        return thing("start", HERE_SIDE, "the start for the stack's proof: each check before it, then the plan's documents as they stand here laid as one "
                     "commit, the build's worktree made on a branch from it and the register made there", at=head)
    if state["register"] == "stale":
        return thing("register", HERE_SIDE, "the register made again from the plan as it stands, keeping what the build wrote", at=head)
    before = state.get("before merge")
    if not before:
        return thing("over", THEIRS, "the build of this slice was started from its plan merged: the stack is proven at that start, as before", theirs="nothing",
                     keeps=STAGE_ON)
    committed = bool((state.get("step 0") or {}).get("commit"))
    restacked = start.restacked(read, {"step 0": state.get("step 0"), register.BEFORE_MERGE: before})       # the one reading of it, as `onto`'s
    if restacked or (not committed and state.get("plan") != read["plan mark"]):
        return thing("lay", HERE_SIDE, "the plan as it stands here laid again, and step 0 put on it" + (
            ", to be proven again: the stack's drawing changed since" if restacked and state.get("step 0") else ""), at=f"{head}: {read['plan mark']}")
    next_ = build_thing(read, inner, machine, state)
    if next_["name"] in ("register", "step0"):
        return next_
    return thing("proven", HERE_SIDE, f"the proof drawn in the plan's folder ({start.relative(read, proven_path(read))}): the stack proven in the build's "
                 "worktree, and where step 0 is kept for the build", at=head)


def what_proven(read):
    return "install, checks, tests" + (", journey" if start.journeys_of(read) else "")


def draw_proven(read, inner, state, out):
    """The proof drawn, as it stands in the build's records: the stack proven on this date, by what, and where step 0 is kept. (how it ended, what was said)."""
    zero = state.get("step 0") or {}
    if not zero.get("commit"):
        return 1, "step 0 is not committed in the build's worktree: nothing is drawn"
    path = proven_path(read)
    text = (f"# The stack proven: {start.plan_.title(read)}\n\n<!-- drawn from: {start.stack_mark(read)}; proven: yes -->\n\n"
            f"Drawn by the build's script (`steer.py prove`), never by hand.\n\n"
            f"The stack was proven in the build's worktree on {start.now()[:10]}: {what_proven(read)}.\n\n"
            f"- Step 0: {zero.get('how', '')}\n"
            f"- It is kept on the branch {read['branch']}, as one commit ({zero['commit'][:7]}) on the plan as it stood here, in the build's worktree "
            f"({inner['project'].as_posix()}). What step 0 wrote (the manifest, the lockfile, the checks' settings, the workflow, the trivial test) stays "
            "there, and the plan's pull request holds none of it.\n"
            "- Once the plan is merged, the build goes on in that worktree: step 0's commit is put on the plan as merged, and proven again only where the "
            "stack's drawing changed since.\n")
    start.write(path, text)
    print(f"The stack was proven in the build's worktree on {start.now()[:10]}: {what_proven(read)}. Drawn in {start.relative(read, path)}; {STAGE_ON}.", file=out)
    return 0, ""


def not_proven(read, why, out):
    """`prove SLICE --not WHY`: the proof not run, at the owner's word, drawn so; the build's first step proves it."""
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


def lay_again(read, inner, machine, build, state, out):
    """The plan as it stands here laid again, on the default branch's commit the proof began on; then, in the worktree, step 0 put on it (`start.py
    onto`). (how it ended, its last lines)."""
    laid, why = start.lay_plan(read, machine, state["before merge"]["default"], out)
    if laid is None:
        return 1, why
    return build.stream(script("start.py", "onto", start.relative(inner, inner["folder"]), start.LAID), out)


def arrive(read, inner, machine, build, out):
    """After the merge, a register the proof made before it: the plan merged and held here and the tracker asked again, and, in the worktree, step 0's
    commit put on the default branch (`start.py onto --merged`). (how it ended, its last lines)."""
    found = [(name, *check(read, machine)) for name, check in start.CHECKS if name in ("merged", "the tracker")]
    default = start.default_branch(read, machine)
    stray = start.strays(read, machine, default) if default else None
    if stray is None or stray:
        found.append(("the plan here", start.NO, f"{default or 'the default branch'} does not hold the plan's documents as they stand here" + (
            f" (the first: {stray[0]})" if stray else "") + ": the plan is merged, and brought here, before step 0 is put on it"))
    start.say_checks(found, out)
    stopped = [name for name, answer, _said in found if answer == start.NO]
    if stopped:
        return 1, f"step 0 is not put on the plan as merged until each of these says yes: {', '.join(stopped)}"
    return build.stream(script("start.py", "onto", start.relative(inner, inner["folder"]), f"refs/heads/{default}", "--merged"), out)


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
    """`next`: where the build stands and the one next thing. Nothing is changed. Nothing of money: the owner's word for 0.1.34 ("I don't care about
    that, make it stop"); what the build spent stays in its records, printed by `state` alone, when asked, and a session stopped at its own limit
    still says so, since that is why it stopped."""
    being = doing_now(read)
    if being:
        # What it said when it began is kept, and where the build stands now is read again from the records: met on 2026-12-15, five hours of
        # "0 of 5 committed" while all five were committed and audited one after another.
        inner, build = within(read, machine)
        state = build_state(inner, build) if inner is not None else None
        now = [stood(stage, how, words) for stage, how, words in state.get("stands", [])] if state else []
        if as_json:
            print(json.dumps({"slice": read["folder"].name, "being done": being, "stands now": now}, indent=2, ensure_ascii=False), file=out)
            return 0
        print(f"Being done now, since {being.get('since')}: {being.get('says')}. `next` again once it ends.", file=out)
        if now:
            print("Where it stands now, from the build's records (nothing was run):", file=out)
            for each in now:
                print(f"- {each}", file=out)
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
    """What runs now, or was left running, a line each, as the conductor reads it from its records (`conduct.running_now`)."""
    if running:
        print("Running now, or left running:", file=out)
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
    print(f"Next: {next_['says']}", file=out)
    if again:
        print(f"  it was done at this same point and stopped ({again.get('ended')}), its last lines:\n" + "\n".join(f"    {line}" for line in again.get("tail", [])[-8:])
              + (f"\n  what it met that is the stack's goes back to the stack stage, mended there in the working tree and the stack and readiness drawn "
                 f"again: then {own('next', read, '--do')} lays the plan again and proves it, with no word of yours. Anything else is done again only at "
                 f"your word: {own('next', read, '--again')}" if read.get("proof") else
                 f"\n  it is done again only at your word, since it may start its sessions again: {own('next', read, '--again')}"), file=out)
    else:
        print(f"  done by: {own('next', read, '--do')}" + ("  (run as a background command: it can last hours)" if next_["name"] in LONG else ""), file=out)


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
    return requesting.load_json(folder / DOING) or {"says": "something", "since": ""}


def conductor(inner, build, verb, *more):
    return script("conduct.py", verb, start.relative(inner, inner["folder"]), *more, "--command", session_command(build.project))


def run_here(read, machine, out, function, arguments, **named):
    """One of the build's scripts run here, in this process, what it says said on `out` and kept: (how it ended, its last lines)."""
    said = io.StringIO()
    code = function(arguments, said, machine, **named)
    print(said.getvalue().rstrip(), file=out, flush=True)
    return code, "\n".join(said.getvalue().strip().splitlines()[-TAIL:])


def do(read, machine, next_, out):
    """The one thing done: (how it ended, its last lines)."""
    name = next_["name"]
    if name == "start":
        return run_here(read, machine, out, start.main, ["start", str(read["folder"]), *(["--proof"] if read.get("proof") else [])])
    inner, build = within(read, machine)
    if inner is None:
        raise Refused("the build's worktree is not found among git's worktrees: the start makes it (`next --do`)")
    slice_ = start.relative(inner, inner["folder"])
    if name in ("lay", "arrive", "proven", "journeys"):
        state = build_state(inner, build)
        if name == "lay":
            return lay_again(read, inner, machine, build, state, out)
        if name == "arrive":
            return arrive(read, inner, machine, build, out)
        if name == "proven":
            return draw_proven(read, inner, state, out)
        return journeys_out(read, inner, machine, state, out)
    if name == "merged":
        return run_here(inner, build, out, requesting.main, ["merged", str(inner["folder"]), str(read["made"])],
                        removing=lambda: start.remove_worktree(read, machine))
    if name == "register":
        command = script("start.py", "register", slice_)
    elif name in ("open", "watch", "write"):
        command = script("request.py", name, slice_)
    elif name in ("step0", "cut", "end"):
        command = conductor(inner, build, name, *(["--again"] if name == "end" and next_.get("again") else []))
    elif name in ("run", "close"):
        # The principles way, a build's default, audits no step (its mutation is the slice's, at the end); the protocol's audits each.
        audited = conduct.builder.way_of_build(conduct.conducting(inner)) == "protocol"
        command = conductor(inner, build, "run", *(["--audit"] if audited else []), *(["--again"] if next_.get("again") else []))
    elif name == "fix":
        command = conductor(inner, build, "fix", *next_["findings"], "--audit")
    elif name == "red":
        command = conductor(inner, build, "red")
    elif name == "bring":
        command = script("conduct.py", "bring", slice_)
    else:
        raise Refused(f"{name} is nothing this script does: it is the owner's")
    return build.stream(command, out)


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
    """One thing done, its lock held: said, kept in `steered.jsonl` with its last lines, and where the build stands after it and the one next thing said."""
    folder = build_folder(read)
    start.write(folder / DOING, json.dumps({"says": next_["says"], "since": start.now(), "pid": os.getpid()}, indent=2) + "\n")
    print(f"Doing: {next_['says']}", file=out, flush=True)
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
            next_ = thing("watch", HERE_SIDE, "the pull request's checks watched again, at the owner's word, after a check that never ran", at=next_["at"])
        if next_["name"] == "unmended" and again:       # the owner's word for two more mends of the checks before the pull request
            next_ = thing("end", HERE_SIDE, "the end again, at the owner's word: two more mends of the checks before the pull request that say no", at=next_["at"],
                          again=True)
        if next_["name"] == "open" and next_["side"] == THEIRS and again:           # the owner's word for one more session for a step still open
            next_ = thing("close", HERE_SIDE, f"{next_['says']}: one more session for it, at the owner's word, to finish it and gate it", at=next_["at"], again=True)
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
    """`fix`: the owner's word to hold the slice and fix grave defects that stand, one further round for the findings they named (the conductor's
    `fix ... --audit`: one fixer session, its gate, its audit), then where the build stands and the one next thing, as `next --do` says them. Only
    under the yes, only where the build stops for the owner's word on grave defects, and only for findings of those defects that go to the fix: one
    that goes back to a stage of the plan or to research is refused, with where it goes. Met on 2026-12-15: the owner answered "fix" to two grave
    defects, and no command of their machine did it."""
    if allow.yes_kept(allow.data_folder(), read["folder"]) is None:
        raise Refused(f"your one yes is not given yet, and a fix round starts a session under it: {own('preflight', read)} says plainly what it "
                      f"covers, and {own('yes', read)} keeps it")
    findings = list(dict.fromkeys(findings))
    held = one_at_a_time(read)
    try:
        _stands, next_, _spent = the_next(read, machine, out)
        if next_["name"] != "grave":
            raise Refused(f"no grave defect stands for your word: the build's next thing is {next_['says']}, as {own('next', read)} says. A fix round is "
                          "asked for only where the build stops on a grave defect")
        theirs = {each["finding"]: each for defect in next_["owners"] for each in defect["findings"]}
        wrong = [name for name in findings if name not in theirs]
        if wrong:
            raise Refused(f"{', '.join(wrong)} is no finding of a grave defect of yours that stands; those that are: {', '.join(theirs)}")
        away = [f"{name} goes back to {theirs[name]['way']}" for name in findings if theirs[name]["way"] != requesting.THE_FIX]
        if away:
            raise Refused("; ".join(away) + ", not to the fix: holding the slice for it is taken up at that stage with /kd-dev-team:start, and the plan merged "
                          f"again; or, to ship with it as an issue: {own('owner', read, 'FINDING', WORDS)}. No fix round was started")
        return doing(read, machine, thing("fix", HERE_SIDE, f"a further fix round for {', '.join(findings)}, at your word: one fixer session, its gate "
                                          "and its audit", at=next_["at"], findings=findings), out)
    finally:
        held.close()


def owner_word(read, machine, finding, words, out):
    inner, build = within(read, machine)
    if inner is None:
        raise Refused("the build's worktree is not found among git's worktrees: there is no build to give a word on")
    code, _said = build.stream(script("request.py", "owner", start.relative(inner, inner["folder"]), finding, words), out)
    return code


# --- the commands ------------------------------------------------------------------------------------------------------------------

ACTS = "acts.md"        # in the build's records: each act of the conducting session's own, a line each (the owner's word for 0.1.31)


def did(read, machine, what, why, out):
    """An act of the conducting session's own, where the scripts had no answer, written down as it is done: when, what it ran or changed, and why the
    scripts did not cover it. The owner, 2026-12-20: let the agent work with some guidelines, and do not blindly trust its output: the checks judge it.
    Kept in the build's records in its worktree, or in this folder's before the worktree is made."""
    if len(what.split()) < 2 or len(why.split()) < 4:
        print("- REFUSED: what was run or changed, and why the scripts did not cover it, each said in a few words: `did SLICE \"WHAT\" \"WHY\"`", file=out)
        return 1
    inner, _build = within(read, machine)
    path = (inner or read)["made"] / ACTS
    was = path.read_text(encoding="utf-8") if path.is_file() else "# What the conducting session did where the scripts had no answer\n\n"
    line = f"- {start.now()}: {' '.join(what.split())} (why: {' '.join(why.split())})"
    start.write(path, (was if was.endswith("\n") else was + "\n") + line + "\n")
    print(f"{line[2:]}: kept in {path.as_posix()}. Now `next`, for the scripts to say where the build stands.", file=out)
    return 0


# --- watching a `--do` (met in two real builds, 2026-12-22) ---------------------------------------------------------------------------
#
# The owner asked both builds to be told each time a step starts, and `next --do` runs many steps as one command: each conducting session built a
# watcher of its own by hand, and one failed three times. `watch` is that watcher: it reads where the build stands as `next` does, starts nothing,
# and ends with one line at the first change, or by itself after its minutes.

WATCH_MINUTES = 20          # by default: it always ends by itself, and is run again
WATCH_EVERY = 60            # seconds between two looks
clock, pause = time.monotonic, time.sleep       # the unit tests stand in for them


def progress(read, machine):
    """((the steps as the build's records hold them, or None), the state, or {}), and why where they could not be read."""
    inner, build = within(read, machine)
    if inner is None:
        return (None, {}), "the build's worktree is not made yet"
    try:
        state = build_state(inner, build)
    except (Refused, start.Refused, register.Unreadable) as error:
        return (None, {}), str(error)
    return (state.get("steps"), state), ""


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
    machine = machine or Machine(read["project"])
    try:
        if verb == "did":
            return did(read, machine, rest[0], rest[1], out)
        if verb == "state":
            inner, build = within(read, machine)
            print(json.dumps(build_state(inner, build) if inner is not None else {"register": "none", "spent": spent(read)}, ensure_ascii=False), file=out)
            return 0
        if not read.get("proof") and verb in ("preflight", "yes", "next") and builders(read, machine):
            print(f"- REFUSED: {builders(read, machine)}", file=out)
            return 1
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
