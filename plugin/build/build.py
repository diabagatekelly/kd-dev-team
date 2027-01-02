#!/usr/bin/env python3
"""What the builder of a slice runs: one script that records and checks, and never builds or decides.

The builder is the owner's own session, holding the whole plan, at work in a git worktree beside the project (the build's text: the `build` skill).
SLICE is the slice's folder in the planning folder, taken from the project's folder or from the build's worktree: run inside a worktree, a
command is of that worktree's build. From the project's folder it is of the build begun last, and `--as NAME` after any command names another.
Each command, in the order it is used: what it does, what it changes, how long it may take, and what makes it say no. Nothing here needs this
file read.

    python3 -I build.py begin SLICE [--yes] [--as NAME]
        Does: checks this machine and the plan, and says what the owner's one yes covers. With `--yes` (on the owner's word, once) makes the
        build's worktree `PROJECT-builds/SLICE` beside the project on the branch `build/SLICE`, from the default branch, and prints the folder
        to work in, what to read (each document once, with its size and the total: of a document and the drawing made of it, the one that
        holds what the build relies on, with what the other adds; the research's sources apart, not to read whole), the facts to check and
        the stack's commands. `--as NAME` builds the slice again beside an earlier build
        (`PROJECT-builds/SLICE-NAME`, branch `build/SLICE-NAME`). Run again later, it prints the same and makes nothing.
        The yes given with `--yes` stands for every later build of the project: for a slice never begun, `begin` without `--yes` then makes
        the worktree and goes on, unless the build installs with another command or starts readers the yes did not name.
        Otherwise, without `--yes`, a yes on record is used only where this build's worktree is there and this script began it: the build is
        picked up. Where the worktree is gone, it says the yes on record is not used, and makes nothing.
        Changes: no worktree, branch or record without `--yes` or a standing yes; with one, the worktree, the branch, and the build's records (`building/SLICE/` in
        the worktree, in no commit).
        Takes: seconds. Says no when: the machine or the plan lacks something (each is named), the yes is not given, or the worktree holds an
        earlier build or what an earlier proof of the stack left. A no here stops the build.
    python3 -I build.py note SLICE KIND "WHAT" ["WHY"]
        Does: keeps one note as it happens and draws them all as notes.md. KIND is chose, disagreed, looked-up, set-aside, saved, missed,
        in-the-way or not-built (WHAT is then the plan's own name of what is not built, and WHY is needed).
        Changes: the build's records. Takes: no time. Never says no to a note of a known kind.
    python3 -I build.py check SLICE
        Does: the stack's install and check on a clean copy of the head commit (a worktree of its own, in a temporary folder, removed after
        however the command ends, short of a kill no process can catch, and what an earlier check cut off left taken away first) with a bare
        environment, as the code host runs them. A failing check prints the end of what it said, where the whole is kept, and what usually
        makes a check pass in the worktree and fail there. Names what may have changed a gate since the build's first commit
        (a tool's settings, an ignore list grown, a command the check no longer runs) and every mark in the build's lines that silences a check.
        Changes: nothing of the worktree. Takes: an install and the check. Reports only; a failing check prints what to do.
    python3 -I build.py gates SLICE
        Does: plants one small fault of each kind in a clean copy of the head commit (a type error, a lint error, an unused name, a block
        written twice, a failing test, and code no test runs where coverage has a limit), in TypeScript, JavaScript or Python, loaded by a
        planted test where the project's tests show how, and sees the check fail on each: by each script of the check run by itself where it
        runs a package.json's scripts, else by the whole check once a fault. A fault is caught only where the command also ran with the same
        code planted and the fault taken out, and did not fail so: else it is "not proved", with what failed. Run once the foundation's check
        passes, before anything is built on it.
        Changes: the build's records. Takes: about three checks, or one a fault and one more. Reports only: a gate that cannot fail is named
        with what to do.
    python3 -I build.py holds SLICE
        Does: lists every criterion with the test files that name it, and every part of the design with the files written beside it in
        parts.md. Changes: nothing. Takes: seconds. Reports only.
    python3 -I build.py mutation SLICE
        Does: runs the project's own mutation command (the stack's established tool, set up in the foundation; its line and its report's
        path are written in the records' `mutation` file) on a clean copy of the head commit, and reads the tool's report: the breaks made,
        those a test noticed, those none did by file, the tests that notice nothing another does not, and the files the build added that
        the run did not break with their lines, the share caught outright apart from the share that only ran out of time, and which test
        files noticed the breaks. With no command it says "not measured", and nothing stands in for the tool. A tool that can take an
        earlier run's results (StrykerJS) is handed this project's newest ones and runs again only the breaks whose code or tests changed
        since: the report is of the whole project, and the time follows what the build changed.
        Changes: the build's records. Takes: as long as the tool, from minutes to an hour or more. Reports only.
    python3 -I build.py screens SLICE
        Does: makes one picture for each state, the approved page on the left and the state the builder saved in the records' `screens`
        folder on the right, at the plan's width, and a second with both at twice the size, drawn by the project's own Playwright where it
        has one (else this machine's browser, and no second picture). It counts nothing: the builder looks at each picture.
        Where the stack's `- browser:` command installs more than one engine, the same state is asked and drawn in each, and each picture
        says its engine.
        Changes: the build's records. Takes: a few seconds a state. Reports only; nothing seen in a picture stops anything.
    python3 -I build.py ground SLICE [yes "THE OWNER'S WORDS" | free "NAME" "COMMAND" | made "WHAT" "NAME" "CHECK"]
        Does: with no more words, says for the owner, in one message, what the plan's ground makes in their accounts (each thing, its one name,
        the cost a month, the guard made first, the command that removes it all, where the product goes up), what is already granted and made,
        and the two lines for a command this session's own permissions refuse. `yes` keeps the owner's dated words as the grant, once for the
        project: a later slice is asked only what it adds (a thing of another kind, another name, a figure a month above the one granted, the
        product put up where it was not), told from the grants in the ground file. `free` and `made` run the read-only command the builder gives
        (never one that makes) and keep its end and a line of what it printed, which is evidence and not proof.
        Changes: the project's ground file (`ground.md` in the planning folder of the worktree, committed with the build). Takes: seconds.
        Says no when: the plan names no ground; a value reads as a secret; the owner's words name nothing of it; a name does not carry the one
        name; a command holds a word that makes; `made` has no yes on record that covers the ground, or its check does not show the thing.
    python3 -I build.py smoke SLICE [ADDRESS [NAME=ADDRESS ...]]
        Does: the stack's `- smoke:` command on a clean copy of the head commit, with a bare environment and the live address the ground file
        records given as `SMOKE_ADDRESS`, and keeps the result with the commit, and whether the build was merged then, in the slice's build
        folder on this machine. An ADDRESS given with the command is used in its place and kept on this machine for the project (in no file
        of it), for a host that names what it makes itself or an address the owner wants out of the repository; each NAME=ADDRESS more is
        given to the test under its own name. Changes: that record. Takes: the install and the test. Reports only; it cannot run without an
        address.
    python3 -I build.py ready SLICE
        Does: the five above once more for the head commit, and says yes or no, kept with the commit. The mutation is run again only where
        the head moved since it was measured, and the gates proved again only where a file that may hold one changed.
        Changes: the build's records. Takes: all of them together.
        Says no when: a file is in no commit; the check fails; a gate of the check cannot fail and no `chose` note (`gate KIND: ...`) says
        why; a criterion or a part has neither a test or code nor a `not-built` note; a mutation command exists and gave no report of this
        commit; a state of a screen is neither saved nor noted; the ground says the product goes up before the merge and no smoke test passed
        of this commit (or of one from which only the ground file changed), and no `not-built` note says `put up: ...` with why.
    python3 -I build.py read SLICE
        Does: starts one reader, on the most capable model, in a clean copy without the plan; where the slice has screens, a second at the
        same time, in a clean copy of its own, who only looks at them. Prints what each showed, marked with its reader, and how each ended:
        one that fails or runs out of its minutes loses none of the other's findings. The slice is read once each has ended.
        Changes: the build's records. Takes: about a quarter of an hour. Reports only.
    python3 -I build.py deliver SLICE [--minutes N]
        Does: sends the branch, files the `saved` notes as issues (none twice), opens or brings up to date the pull request with the text
        in pull-request.md and the notes after it (cut to what the code host takes), and watches its checks for N minutes (30).
        Changes: the remote branch, the issues and the pull request. Says no when: `ready` has not said yes of the head commit, or the
        pull request has no text. Where the ground says the product goes live at the merge, it says the smoke test is run after the merge.
        Where no criterion is noted as not built, it first marks the slice built in the set of slices and checks the box of each requirement
        the slice finishes, in a commit of its own on the build's branch: merging the pull request is then what marks them.
    python3 -I build.py links SLICE
        Does: prints the addresses the owner opens, each a link as it stands: the pull request, the product where it is put up, and the
        product running from the worktree on this machine, as `localhost` and as the address a phone or another machine on the same
        network opens. A server that answers this machine only is said so. `deliver` ends with the same once its checks are green.
        Changes: nothing. Takes: seconds. Reports only.
    python3 -I build.py close SLICE
        Does: once the owner has merged the pull request, keeps the build's records in the plugin's data folder (`records` in the slice's
        build folder there, with closed.json: when it was merged, when closed, what was removed and left; a reader's clean copy of the
        project is not kept, and of what a reader made while working only the files its findings name), then removes the worktree, the
        local branch, and the processes left running inside the worktree that have no terminal.
        Changes: this machine only, and nothing in the owner's accounts. Says no, and removes nothing, when: no pull request was opened,
        the code host does not say it is merged, the product goes live at the merge and no smoke test has passed since, or the records
        could not all be kept. A worktree that holds a file in no commit, or a head that is not the commit merged, is left and named.

Three commands refuse: `begin`, `ground` as said above, and `deliver` without a ready that said yes. Every other reports what it found and what to do next, and ends with 0
unless it could not run.
"""
import collections
import concurrent.futures
import contextlib
import copy as copying
import importlib.util
import json
import os
import pathlib
import re
import shlex
import shutil
import signal
import socket
import subprocess
import struct
import sys
import time
import zlib

_HERE = pathlib.Path(__file__).resolve().parent
ROOT = _HERE.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


planned = _load("planned", _HERE / "planned.py")         # the plan as the build reads it, and through it the machine (`machinery.py`)
machinery = planned.machinery
reader = _load("read", _HERE / "read.py")                 # the readers: each one's cold copy, its session and its findings
allow = _load("allow", ROOT / "startup" / "allow.py")     # where the plugin's data is, and the owner's yes: one reading, the hook's and this script's
ground_file = _load("ground", _HERE / "ground.py")        # the project's ground file: what the owner granted and what was made in their accounts
YES, NO, UNSHOWN = planned.YES, planned.NO, planned.UNSHOWN
# Said before the yes in one plain sentence, in place of a sandbox's promise: the owner's decision of 2026-12-22.
AS_YOU = ("every session of the build runs on this machine as you: it can run any command you can, with your own sign-ins. The scripts start each "
          "in the build's worktree, leave the code host's and cloud accounts' sign-ins out of its environment and let its file tools write only there; "
          "those are guards, not a lock")

SHARED = ROOT / "shared"            # the pages every session that writes or changes code is given
PAGES = ("how-we-write-code.md", "how-we-write-tests.md", "how-a-question-is-handled.md", "how-we-treat-what-is-the-owners.md", "how-we-build-a-screen.md",
         "how-we-report.md")
SCREEN_PAGE = PAGES[4]              # given only where the slice has screens
OWNERS = "How we treat what is the owner's"
GATES_UNDER = "## When a check says no"
BEGUN = "begun.json"                # beside the owner's yes, on their machine: the name this build goes by, where it has one
NOTES, NOTES_PAGE, PARTS, MUTATION, TEXT = "notes.jsonl", "notes.md", "parts.md", "mutation", "pull-request.md"
READY, MUTATED, SCREENED, DELIVERED, GATED = "ready.json", "mutation.json", "screens.json", "delivered.json", "gates.json"
BUDGET = 20 * 60                    # seconds `gates` gives its planted faults before it says which it did not try
# What a test tool says of the planted test once it has run it, and no tool that only reads its file does (a formatter or a linter shows the
# file's own lines, `assert.equal(1, 2)` among them, and is no proof that a failing test turns the check red).
RAN_AND_FAILED = r"1 !==? 2|expected 1 to be 2|Received:\s*1|AssertionError|ERR_ASSERTION|\bnot ok\b|\b1 failed\b|failures=1\b|[ℹ#] fail 1\b|^\s*FAIL\b"
PLANT_NAMES = re.compile(r"kd[-_]?gate[-_]?\w*", re.I)       # the names its planted faults go by, taken out of what a tool said before its kind is looked for
REPORT, REPORT_KEPT = "reports/mutation/mutation.json", "mutation-report.json"      # where the tool writes its report unless told, and its copy in the records
INCREMENTAL = "mutation-incremental.json"    # in the records: each break's result as the tool keeps it, from which the next run takes what did not change
REMEMBERED = "reports/kd-mutation-incremental.json"     # where that record lies in the clean copy while the tool runs
STRYKER = re.compile(r"(?<![\w./-])stryker(\.cmd)?\s+run\b")      # StrykerJS's own command, however it is started (pnpm exec, npx, yarn)
WIDTH, HEIGHT = 360, 800           # the window a screen is drawn in: as wide as planning measures a page, the whole page long
CLOSE = "-close"                    # one window of a page at twice the pixel density or more, where its small things are: STATE-close.png, STATE-close-NAME.png
TWICE = "-twice"                    # a page at twice its size is the page drawn half as wide, as a browser shows it at 200%: STATE-twice.png
ROWS, GAP = 2400, 24                # the rows of a page a picture of two side by side holds (three screens), and the band between the two
SAVED_SCREENS = "screens"           # in the build's records: STATE.png (the whole page, WIDTH across, at scale 1) or STATE.html, saved by the builder
KINDS = {"chose": "Chosen where the plan was silent", "disagreed": "Where two documents of the plan disagreed", "looked-up": "Facts looked up",
         "set-aside": "Questions set aside for the owner", "saved": "Saved for a later slice",
         "missed": "Core questions the plan should have answered", "in-the-way": "Where a script or a rule got in the way", "not-built": "Not built"}
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,30}$")
OWN = "the one under the slice's own name"
MARKER = "kd-saved:"                # the last line of an issue this script opened, so that none is opened twice
LABEL = "for a later slice"
MINUTES = 30                        # how long `deliver` watches the checks
HOURS = 3 * 3600                    # seconds a mutation tool is given
MOST = 60000                        # characters of a pull request's text: the code host takes 65,536, and is never asked for more
SHOWN = 12                          # how many of one file's breaks, or of one file's tests, a list names before it counts the rest
# The order notes are kept in where a pull request's text has no room for all of them: what the owner must see first.
WEIGHT = ("set-aside", "not-built", "missed", "disagreed", "saved", "in-the-way", "chose", "looked-up")
CODE = planned.CODE_KINDS | {"vue", "svelte", "css", "scss", "html"}
# A file that holds a tool's settings, a limit or an ignore list, by its own name.
SETTINGS = re.compile(
    r"(^|/)(\.eslintrc[\w.]*|eslint\.config\.\w+|\.eslintignore|tsconfig[\w.-]*\.json|\.prettierrc[\w.]*|\.prettierignore|prettier\.config\.\w+"
    r"|knip\.(jsonc?|ts|js)|\.jscpd\.json|\.dependency-cruiser\.\w+|biome\.jsonc?|\.?ruff\.toml|\.?mypy\.ini|setup\.cfg|tox\.ini|\.flake8|\.pylintrc"
    r"|pytest\.ini|\.coveragerc|\.nycrc[\w.]*|\.c8rc[\w.]*|(vitest|jest|playwright|stryker|karma|mocha)[\w.-]*\.(config|conf)\.\w+|\.mocharc[\w.]*"
    r"|\.gitleaks\.toml|\.gitleaksignore|\.semgrepignore|\.golangci\.ya?ml|\.rubocop\.yml|clippy\.toml|rustfmt\.toml|\.importlinter"
    r"|importlinter\.ini|\.?zizmor\.ya?ml|actionlint\.ya?ml|check\.sh)$|^\.github/workflows/")
SILENCES = re.compile(
    r"eslint-disable|@ts-ignore|@ts-expect-error|@ts-nocheck|biome-ignore|prettier-ignore|istanbul ignore|\bc8 ignore|\bv8 ignore|#\s*noqa\b"
    r"|#\s*type:\s*ignore|pylint:\s*disable|pragma:\s*no cover|#\s*nosec\b|//\s*nolint\b|\bNOSONAR\b|rubocop:disable|#\[allow\(|gitleaks:allow"
    r"|\b(?:it|test|describe)\.(?:skip|todo|only|fixme)\b|\bx(?:it|describe)\(|@unittest\.skip|pytest\.mark\.(?:skip|xfail)|@Disabled\b|@Ignore\b|\bt\.Skip\(")
# Which line of the shared page's table a failing check's words call for: (words of the gate's name, words of what the tool said).
IGNORES = re.compile(r"(^|/)(\.eslintignore|\.prettierignore|\.gitleaksignore|\.semgrepignore)$")       # a list of what a check passes over, a line each
LOOSER = re.compile(r"\boff\b|\bwarn\b|ignore|exclude|disable|skip|allow|threshold|\bmax|\bmin", re.I)    # a new line of a tool's settings that may loosen it
RUNNERS = ("npm", "pnpm", "yarn", "bun")
LAID = "refs/kd/plan"               # where an older plugin laid the plan for the stack's proof, before the plan's pull request
FAILED, TAIL, TAIL_MOST = "check-failed.txt", 60, 5000      # the whole of what a failing check said, in the records; how much of its end is printed
GATES = ((r"complex", r"complex|max-depth|max-lines|max-params|max-statements|too many (branches|statements|arguments|returns)|\bC901\b|\bPLR09|cognitive"),
         (r"duplicat", r"duplicat|jscpd|clones? found"),
         (r"dependency", r"dependency-cruiser|depcruise|import-linter|no-restricted-(imports|paths)|not allowed to (import|depend)|forbidden (import|dependency)|import cycle|circular"),
         (r"unused", r"\bunused\b|\bknip\b|is never (used|read)|dead code|vulture|\bF401\b|\bF841\b"),
         (r"types|lint", r"error TS\d+|eslint|\btsc\b|mypy|\bruff\b|pyright|\bbiome\b|\blint"),
         (r"no test", r"coverage|threshold|uncovered"))


class Stopped(Exception):
    """The command could not run: what is in the way, and what to do next."""


# --- where things are ----------------------------------------------------------------------------------------------------------------

def data_of(read):
    return allow.build_folder(allow.data_folder(), read["folder"])


def load_json(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None


def begun(read):
    held = load_json(data_of(read) / BEGUN)
    return held if isinstance(held, dict) else {}


def named(read, name=None):
    """The reading of the plan for the build that goes by `name` ('' the slice's own build, None the one begun last): its branch, and where its
    worktree is made."""
    name = begun(read).get("as", "") if name is None else name
    return {**read, "as": name, "branch": branch_of(read) + (f"-{name}" if name else "")}


def place(read):
    """Where the build's worktree is made: beside the project, as the start makes it, and under its own name for a second build of a slice."""
    usual = machinery.worktree_place(read)
    return usual.with_name(f"{usual.name}-{read['as']}") if read.get("as") else usual


def records_in(read, tree):
    return pathlib.Path(tree) / machinery.BUILDING / read["folder"].name


def own(verb, read, *more):
    """This script's own command, as the session runs it."""
    more = [*more, *(("--as", read["as"]) if read.get("as") and "--as" not in more else ())]
    return " ".join([f'python3 -I "{(_HERE / "build.py").as_posix()}"', verb, machinery.quoted(machinery.relative(read, read["folder"])), *more])


def branch_of(read):
    """The branch of the slice's own build, whatever name this reading goes by."""
    return f"build/{read['folder'].name}"


def builds_of(read, machine):
    """{the name a build of this slice goes by ('' its own): its worktree}, of every build that has a worktree."""
    usual = "refs/heads/" + branch_of(read)
    return {each["branch"][len(usual) + 1:]: each["path"] for each in machinery.worktrees(machine) or []
            if each["branch"] == usual or (each["branch"].startswith(usual + "-") and NAME.match(each["branch"][len(usual) + 1:]))}


def home_of(read, machine):
    """A command run inside a build's worktree is of that build: (the plan as the project's own folder holds it, the machine in the project's
    folder, the name that build goes by). (the same reading, the same machine, None) from the project's own folder, or anywhere else."""
    trees, here = machinery.worktrees(machine) or [], read["project"].resolve()
    mine = next((each for each in trees[1:] if pathlib.Path(each["path"]).resolve() == here), None)
    name = next((name for name, path in builds_of(read, machine).items() if mine and path == mine["path"]), None)
    folder = pathlib.Path(trees[0]["path"]) / machinery.relative(read, read["folder"]) if name is not None else None
    if folder is None or not folder.is_dir():
        return read, machine, None
    return planned.load(str(folder)), machine.within(trees[0]["path"]), name


def inside(read, machine):
    """(the plan as read for this build, the worktree, the same machine in the worktree, the build's records there); Stopped where there is none."""
    read = named(read, read.get("as"))
    tree = machinery.worktree_of(read, machine)
    if tree is None or not allow.yes_kept(allow.data_folder(), read["folder"]) or not (records_in(read, tree) / PARTS).is_file():
        others = sorted(name or OWN for name in builds_of(read, machine) if name != read["as"])
        raise Stopped(f"the build of {read['folder'].name} has not begun: there is no worktree on {read['branch']}"
                      + (f" (a build of it is there, {', '.join(others)}: `--as NAME` after the command reaches a named one, and a command run "
                         "inside a build's worktree is of that build)" if others else "")
                      + f". Next: {own('begin', read)}")
    records = records_in(read, tree)
    records.mkdir(parents=True, exist_ok=True)
    return read, tree, machine.within(tree), records


def head_of(build):
    code, said = build.git("rev-parse", "HEAD")
    if code != 0:
        raise Stopped(f"git could not say what the worktree's head is ({machinery.last(said)})")
    return said.strip()


def base_of(read, build):
    """The commit the build's branch left the default branch at, or '' where git cannot say."""
    default = planned.default_branch(read, build)
    code, said = build.git("merge-base", default, "HEAD") if default else (1, "")
    return said.strip() if code == 0 else ""


def commits(build, base):
    code, said = build.git("rev-list", "--reverse", f"{base}..HEAD") if base else (1, "")
    return said.split() if code == 0 else []


def not_committed(build):
    """The files of the worktree that are in no commit yet, but the build's own records."""
    code, said = build.git("status", "--porcelain")
    return [line[3:] for line in said.splitlines() if line.strip() and not line[3:].startswith(machinery.BUILDING + "/")] if code == 0 else []


def bare(machine):
    """The same machine with a bare environment: what a system needs to run at all and to reach its packages, and no setting given by hand."""
    twin = copying.copy(machine)
    twin.environ = {**machinery.product_environ(machine.environ, {})[0], "GIT_TERMINAL_PROMPT": "0"}
    return twin


# --- begin ---------------------------------------------------------------------------------------------------------------------------

def check_place(read, machine):
    found = machinery.worktree_of(read, machine)
    where = place(read)
    if found is not None:
        return YES, f"the build's worktree is there already, at {found.as_posix()}, on {read['branch']}"
    if where.exists():
        return NO, f"{where.as_posix()} is there already and is no worktree of this build's: it is moved away by you, or the build given another name (`--as NAME`)"
    return YES, f"the build's worktree can be made at {where.as_posix()}, on the branch {read['branch']}, beside the project"


def looked(read, machine):
    """Every check of the machine and the plan, as the steering script makes them, in this build's own words."""
    found = []
    for what, answer, said, line in planned.looked(read, machine):
        if what == "the worktree" and read.get("as"):
            answer, said = check_place(read, machine)
        if what.startswith("set up outside:") and answer == NO:
            # A real build, 2026-12-25: on stand-ins, it was refused for a sign-in its own line said no step of it needs, and the owner signed
            # in to an account the build never called. What is set up outside is said, and stops the build only where the build reaches it.
            answer, said = UNSHOWN, said + (". This does not keep the build from beginning: it stops, and says so, only where it reaches a step that needs it")
        found.append((what, answer, said, line))
    return found


def covers(read):
    install = planned.command_of(read, "install")
    return [f"making the build's worktree at {place(read).as_posix()} and its branch {read['branch']}, on this machine",
            "everything this session does inside that worktree: writing, running, committing, and what the stack installs there"
            + (f" (`{install}`)" if install else ""),
            (f"two readers' sessions, started at once by `read`, each in a clean copy of its own: {AS_YOU}" if planned.has_screens(read) else
             f"one reader's session, started by `read` in a clean copy: {AS_YOU}"),
            "the branch sent, the pull request opened, the saved questions filed as issues, and its checks watched, with your own `gh` and `git`",
            "once you have merged the pull request: the build's records kept in this plugin's data folder, then that worktree, its local branch and "
            "what the build left running in it removed (`close`)"]


STANDING = "standing-yes.json"      # in the project's own folder of the plugin's data: the owner's yes for every build of the project, and what it named


def asks(read):
    """What a build asks of the owner that another build of the project may not: what it installs, and how many readers' sessions it starts."""
    install = planned.command_of(read, "install")
    return [f"installing with `{install}`" if install else "installing nothing", "two readers' sessions" if planned.has_screens(read) else "one reader's session"]


def standing(read):
    """The owner's yes for every build of this project, as `begin --yes` kept it: {"at", "agreed"}, or None."""
    held = load_json(allow.build_folder(allow.data_folder(), read["project"]) / STANDING)
    return held if isinstance(held, dict) and held.get("project") == read["project"].resolve().as_posix() and isinstance(held.get("agreed"), list) else None


# What `begin` says of each later command: what it does, how long it may take, and what makes it say no.
COMMANDS = (
    ("note", ('KIND "WHAT" "WHY"',), "one note kept as it happens (chose, disagreed, looked-up, set-aside, saved, missed, in-the-way, not-built). No time."),
    ("check", (), "the stack's install and check on a clean copy of the head commit, in a temporary folder, with nothing set; names what may have changed a gate "
                  "and checks silenced. As long as the check; a failure prints the end of what it said, where the whole is kept, and what to do."),
    ("gates", (), "one small fault of each kind (a type, a lint error, an unused name, a copied block, a failing test, code no test runs where "
                  "coverage has a limit) planted in a clean copy, and the check seen to fail on each: run once the foundation's check passes. About two "
                  "checks' time. A gate that cannot fail is mended, or noted `chose` as `gate KIND: ...` with its reason."),
    ("holds", (), "each criterion with the test files that name it (`A7.8` in a test's name or a comment is enough), each part with the files written beside it in parts.md. Seconds."),
    ("mutation", (), "the project's own mutation command on a clean copy, and its report read: breaks not noticed by file, tests that repeat another, files not broken. "
                     "Also the share caught outright and by running out of time, and which test files noticed the breaks. As long as the tool, minutes to an hour; "
                     "not measured where the project has no command."),
    ("screens", (), "one picture a state, its approved page on the left and yours on the right, and a second at twice the size: yours to look at, nothing is "
                    "counted. In each engine the stack's browser line names. A few seconds a state."),
    ("ground", (), "what the plan's ground asks of the owner's accounts, said for them in one message, and what is recorded; then `yes \"THEIR WORDS\"` keeps "
                   "their grant, and `free \"NAME\" \"COMMAND\"` and `made \"WHAT\" \"NAME\" \"CHECK\"` run your read-only command and keep what it showed in "
                   "the project's ground file. Seconds."),
    ("smoke", (), "the stack's smoke test at the live address the ground file records, on a clean copy with nothing set but that address; `ready` asks it of "
                  "this commit where the product goes up before the merge. As long as the test."),
    ("ready", (), "all of these again for the head commit, yes or no. No when: a file is in no commit, the check fails, a gate cannot fail and no note says why, a "
                  "criterion or part has neither test or code nor a `not-built` note, a mutation command gave no report, a state is neither saved nor noted. "
                  "Runs the mutation only where this build has no measure of it yet (after a mend to a rule, measure again yourself), and the gates only where a file that may hold one changed."),
    ("read", (), "one reader in a clean copy without the plan; prints what they showed by running it. About a quarter of an hour."),
    ("deliver", (), "refused unless `ready` said yes of the head commit and pull-request.md has text: the branch sent, `saved` notes filed as issues, the pull request "
                    "opened with its notes, its checks watched. Where every criterion is built, the slice is marked built and its requirement's box checked in a "
                    "commit of its own, so that the merge is what marks them."),
    ("links", (), "the addresses the owner opens, as links: the pull request, the product put up, and the product running from this worktree, as "
                  "localhost and as a phone on the same network opens it. `deliver` ends with them. Seconds."),
    ("close", (), "once the owner has merged the pull request, run from the project's folder: the build's records kept in the plugin's data folder, then this "
                  "worktree, its local branch and what was left running in it removed. Seconds. Removes nothing while the pull request is not merged, and "
                  "leaves and names what it cannot tell to be the build's."))
# What `begin` says of `read` where the slice has screens, in place of the line above.
TWO_READ = ("two readers at once, each in a clean copy without the plan: one runs it as a stranger would, the other only looks at its screens; prints "
            "what each showed and how each ended. About a quarter of an hour.")
NOT_COVERED = "merging the pull request; anything deleted that the build did not make; anything outside the project; a question that is yours"


# Most stages keep the document a session wrote and the drawing a script made of it, and a real builder read both of each pair, ran `diff` between
# them, and read the research's saved pages, through the shell, whose output was cut: its context was cut to a summary a quarter of an hour in
# (2026-12-26). Of each pair one is read, the one that holds what the build relies on, and the other is named beside it with what it adds:
# (the document's ending, the drawing's, the one read, what the other adds and when to open it; None: it adds nothing the build relies on).
PAIRS = (("answers", "answered", "answered", "answers"),      # computed: the answers the drawing leaves out, by name
         ("core", "cored", "cored", None),                   # the drawing carries each rule with its parts, the tie-breakers and the prototype
         ("open-facts", "tested", "tested", "how each test was settled, the pages read and the script run: open it when a settled fact needs checking"),
         ("design", "designed", "design", "each part's criteria written out beneath it (the answers' drawing names them all): open it to see one part's "
                                          "criteria in one place"),
         ("screens", "screened", "screened", "the part that draws the screens, why a figure on a page is the page's own, and why a list is never "
                                             "empty: open it when a figure or an empty list is in doubt"),
         ("stack", "stacked", "stacked", "the words of a pick's documentation that it does what it is for, where no forced boundary needs it: open it "
                                         "when a pick is in doubt"),
         ("readiness", "ready", "ready", None),                # the drawing carries every block of it in its tables
         ("owner-list", "plan", "plan", "what happens if each thing left open of low harm stays so: open it when you meet one"))
# What a slice's folder holds that is a source of the plan and not the plan: opened for one fact, never read whole.
SOURCES = (("pages", "the pages saved for the research, which the facts quote"), ("_research", "the research: each fact with the words of its page"),
           ("_questions", "the questions the answers settle, drawn from the library"), ("_tests", "the scripts the open facts ran"),
           ("_read.md", "a second reader's verdicts on the answers' claims"))
FOLDERS = (("_core", "the prototype the owner clicked through"), ("_screens", "the approved pages, one a state"))
HOW_TO_READ = ("Read each with the file tool, whole, a part at a time where it is long, never through the shell (`cat` and the like), whose output "
               "is cut without a word.")


def words(path):
    """How many words a file holds, or a folder's files together."""
    path = pathlib.Path(path)
    files = [each for each in path.rglob("*") if each.is_file()] if path.is_dir() else [path]
    return sum(len(each.read_text(encoding="utf-8", errors="replace").split()) for each in files)


def left_out(document, drawing):
    """The blocks of a document (`## A7: ...`) whose own words (`Says:`) its drawing does not carry, by their kind: ["2 of kind fact (A3, A18)", ...].
    A block with no such line is left out where the drawing names it nowhere: a fact's name stands in a criterion's (`item / A3.4`) without its words."""
    flat = lambda text: re.sub(r"\s+", " ", text).strip()     # noqa: E731
    drawn = flat(drawing.read_text(encoding="utf-8"))
    kinds = {}
    for block in re.split(r"(?m)^(?=## )", document.read_text(encoding="utf-8")):
        name, says = re.match(r"## (\w+\d+)\b", block), re.search(r"(?m)^Says:\s*(.+?)\s*$", block)
        if name and not (flat(says.group(1)) in drawn if says else re.search(rf"(?<![\w.]){name.group(1)}(?![\w])", drawn)):
            kind = re.search(r"(?m)^Kind:\s*(.+?)\s*$", block)
            kinds.setdefault(kind.group(1).lower() if kind else "no kind", []).append(name.group(1))
    # Those that do not arise in the slice are counted: a plan drawn before the core had two hundred of them (the playhouse's).
    return [f"{len(names)} that do not arise in this slice, each with why" if kind == "not here" else f"{len(names)} of kind {kind} ({', '.join(names)})"
            for kind, names in kinds.items()]


def documents(read, tree):
    """The plan's documents in the order to read them, as paths in the worktree, each once and with its size: the project's, then the slice's as
    they were written, one of each pair of a document and its drawing with what the other adds; then the sources, apart, not to read whole."""
    planning, folder = read["planning"], read["folder"]
    at = lambda path: (pathlib.Path(tree) / machinery.relative(read, path)).as_posix()      # noqa: E731
    size = lambda path: f"{words(path):,} words"     # noqa: E731
    read_, sources, lines_of_sources, covered = [], [], [], []
    lines = ["Of the project:"]
    for path in sorted(planning.iterdir()):
        if path.is_file() and not (path.suffix == ".html" and path.with_suffix(".md").is_file()):
            read_.append(path)
            page = path.with_suffix(".html")
            lines.append(f"- {at(path)} ({size(path)})" + (f"; beside it, {at(page)} draws it as a page: open it to see how a pattern looks" if page.is_file() else "")
                         + (": what earlier builds made in the owner's accounts and what the owner granted: read before anything is made outside this "
                            "machine" if path.name == ground_file.FILE else ""))
    lines.append("Of the slice, in the order they were written:")
    ending = lambda path: re.sub(r"\.md$", "", path.name.partition("_")[2]) if re.match(r"\d+_", path.name) else None   # noqa: E731
    for path in sorted(folder.iterdir()):
        if re.match(r"\d+_proven\.md$", path.name):
            continue                                  # what an older plugin's proof of the stack drew: no document of the plan
        source = next((why for end, why in SOURCES if path.name == end or (path.name.endswith(end) and re.match(r"\d+_", path.name))), None)
        if source:
            sources.append(path)
            lines_of_sources.append(f"- {at(path)}{'/' if path.is_dir() else ''} ({size(path)}): {source}")
            continue
        if path.is_dir():
            held = sum(1 for each in path.rglob("*") if each.is_file())
            what = next((why for end, why in FOLDERS if path.name.endswith(end)), "files of the plan")
            lines.append(f"- {at(path)}/ ({held} files, {size(path)}): {what}, each opened where a document names it")
            continue
        pair = next((each for each in PAIRS if ending(path) in each[:2]), None)
        if pair is None:
            read_.append(path)
            lines.append(f"- {at(path)} ({size(path)})")
            continue
        other = path.with_name(path.name.replace(f"_{ending(path)}.md", f"_{pair[1] if ending(path) == pair[0] else pair[0]}.md"))
        if ending(path) != pair[2] and other.is_file():
            if pair[3] is None:
                covered.append(at(path))
            continue                                  # named beside the one read
        read_.append(path)
        line = f"- {at(path)} ({size(path)})"
        if other.is_file() and pair[3] is not None:
            adds = pair[3]
            if adds == "answers":
                found = left_out(other, path)
                adds = (f"the answers its drawing leaves out, {'; '.join(found)}, each with what it rests on: open it for one of those" if found else
                        "nothing of an answer the drawing leaves out, only each answer's fields as written: open it for an answer's own words")
            line += f"; beside it, {at(other)} ({size(other)}) adds {adds}"
        lines.append(line)
    if covered:
        lines.append(f"Not read, as the one beside each holds all of it: {', '.join(covered)}")
    lines.insert(0, f"{sum(words(path) for path in read_):,} words in all. {HOW_TO_READ}")
    if sources:
        lines += ["", f"Not to read whole: open one when a fact needs checking ({sum(words(path) for path in sources):,} words):", *lines_of_sources]
    return lines


def core(read):
    """The rules and the tie-breakers of the slice's drawn core, as the plan names them: a line each, or none where the plan has no core."""
    drawn = sorted(read["folder"].glob("[0-9]*_cored.md"))
    if not drawn:
        return []
    sections = planned.questions.sections(drawn[-1].read_text(encoding="utf-8"))
    held = [line for name in ("Rules", "Tie-breakers") for line in sections.get(name, []) if line.startswith("- ")]
    return ["", "The core, as the plan names it: each rule is confirmed in what you build, and an edge the plan does not answer is answered from the "
            f"tie-breakers, never invented ({machinery.relative(read, drawn[-1])}):", *held] if held else []


def facts(read):
    """Each fact the plan gives about this machine or an outside service, with its check where the plan has one."""
    sections = read["stacked_"]["sections"]
    lines = [f"- {need['what']} {need['version']}: `{need['check']}`" for need in planned.stack.machine_needs(sections)]
    for row in planned.stack.setup_rows(sections.get(planned.stack.SETUP, [])):
        if not row["nothing"]:
            check = row["fields"].get("check", "")
            lines.append(f"- {row['says']}: " + (f"`{check}`" if check else "the plan gives no check of it"))
    lines += [f"- the plan's open facts, each as it was read or tested: {machinery.relative(read, path)}"
              for path in sorted(read["folder"].glob("[0-9]*_open-facts.md"))]
    return lines or ["- the plan names none with a check"]


def make(read, machine):
    """The build's worktree made on its branch, from the default branch where the branch is not there yet: (its path, '') or (None, why)."""
    where = place(read)
    there = machine.git("rev-parse", "-q", "--verify", f"refs/heads/{read['branch']}")[0] == 0
    default = planned.default_branch(read, machine)
    if not there and default is None:
        return None, "no default branch with a commit is known here: the plan is merged first"
    where.parent.mkdir(parents=True, exist_ok=True)
    code, said = machine.git("worktree", "add", *([str(where), read["branch"]] if there else ["-b", read["branch"], str(where), default]))
    return (where, "") if code == 0 else (None, f"git could not make the build's worktree at {where.as_posix()} ({machinery.last(said)})")


def earlier(read, tree):
    """Whether the worktree found on the build's branch holds a build the stepped scripts made (a step opened, or its end reached)."""
    records = records_in(read, tree)
    steps = (load_json(records / "register.json") or {}).get("steps")
    return bool(steps) or any((records / name).is_file() for name in ("conducted.json", "end.json"))


def proof_left(read, machine, tree):
    """Whether the worktree found on the build's branch holds what an earlier proof of the stack left: an older plugin ran the first step of the
    build before the plan's pull request, on the plan as it was laid then (`LAID`), and kept that in its register (`before the merge`)."""
    if (load_json(records_in(read, tree) / "register.json") or {}).get("before the merge"):
        return True
    build = machine.within(tree)
    code, laid = build.git("rev-parse", "-q", "--verify", LAID + "^{commit}")
    return code == 0 and build.git("merge-base", "--is-ancestor", laid.strip(), "HEAD")[0] == 0


def left_there(read, machine, tree):
    """Why a worktree on the build's branch that this script did not begin is not built in, or '' where it is taken up: what an earlier proof of
    the stack left, or an earlier build, is never built over; one that holds nothing beyond the default branch is taken up."""
    where = pathlib.Path(tree).as_posix()
    if proof_left(read, machine, tree):
        return f"{where} holds what an earlier proof of the stack left, on {read['branch']}"
    if earlier(read, tree):
        return f"{where} holds an earlier build of this slice, on {read['branch']}"
    default = planned.default_branch(read, machine)
    if default is None or machine.within(tree).git("merge-base", "--is-ancestor", default, "HEAD")[0] == 0:
        return ""
    return f"the branch {read['branch']} does not stand on {default}, and this script did not begin it"


def begin(read, machine, out, yes=False, name=None):
    read = named(read, name)
    found = looked(read, machine)
    print(f"Before the build of {read['folder'].name}: each thing it needs, asked on this machine. Nothing was changed by asking.", file=out)
    for what, answer, said, _line in found:
        print(f"- {answer}: {what}: {said}", file=out)
    yours = list(dict.fromkeys(line for _what, _answer, _said, line in found if line))
    print("\nTo install or change on this machine, by you, in your own terminal: " + ("none." if not yours else ""), file=out)
    for line in yours:
        print(f"  {line}", file=out)
    if any(answer == NO for _what, answer, _said, _line in found):
        print(f"\nNo: the build does not begin until each line above says yes. Next: put right the first no, then {own('begin', read)}", file=out)
        return 1
    kept, tree = allow.yes_kept(allow.data_folder(), read["folder"]), machinery.worktree_of(read, machine)
    picked_up = tree is not None and (records_in(read, tree) / PARTS).is_file()
    why = left_there(read, machine, tree) if tree is not None and not picked_up else ""
    if why:
        # A worktree this script did not begin: what an earlier proof of the stack left (an older plugin's), or an earlier build, is never built over.
        print(f"\nNo: {why}. Next: build the slice beside it under a name of its own, {own('begin', read, '--as', 'NAME', '--yes')}", file=out)
        return 1
    # The owner's yes stands for every build of the project (0.2.4, their word after eleven builds each begun with the same sentence): a later
    # build begins without asking, unless it asks what no earlier yes named. Only a slice never begun: one with a yes of its own on record was
    # built before, and is begun again only on a yes given now (the build of 2026-12-26 below).
    stood = standing(read)
    new = [each for each in asks(read) if each not in (stood or {}).get("agreed", [])]
    stands = stood is not None and not new and not yes and kept is None
    if stands:
        print(f"\nThe owner's yes for every build of this project stands (given {stood.get('at') or 'at a time not kept'}), and this build asks nothing it did not "
              "name: it begins without asking. It covers:", file=out)
        for each in covers(read):
            print(f"- {each}", file=out)
        print(f"Still theirs when it comes: {NOT_COVERED}.", file=out)
        data_of(read).mkdir(parents=True, exist_ok=True)
        machinery.write(data_of(read) / allow.YES, json.dumps({"slice": read["folder"].resolve().as_posix(), "at": machinery.now(), "covers": covers(read),
                                                               "not covered": NOT_COVERED, "holds": planned.holds(read), "standing": stood.get("at", "")},
                                                              indent=2, ensure_ascii=False) + "\n")
    if not yes and not stands and (kept is None or not picked_up):
        # A yes on record is used only to pick up a build whose worktree is there: one given to a build since removed begins nothing (a real
        # build, 2026-12-26: a yes left by an older build made a worktree and a branch though `begin` was run without `--yes`).
        print("\nThe owner's one yes covers all of this, and nothing of it is asked again:", file=out)
        for each in covers(read):
            print(f"- {each}", file=out)
        print(f"Still theirs when it comes: {NOT_COVERED}.", file=out)
        print("Their yes stands for every later build of this project too: one begins without asking, unless it installs with another command or starts "
              "readers this one does not.", file=out)
        if stood is not None:
            print(f"\nA yes for this project's builds is on record (given {stood.get('at') or 'at a time not kept'}), and this build asks what it did not name: "
                  f"{'; '.join(new)}.", file=out)
        if kept is not None:
            print(f"\nA yes for this slice is on record (given {kept.get('at') or 'at a time not kept'}, {(data_of(read) / allow.YES).as_posix()}), and no worktree of "
                  f"this build is there ({place(read).as_posix()}, branch {read['branch']}" + ("" if tree is None else ", made by none of this script's commands")
                  + "): that yes is not used.", file=out)
        print(f"\nNo: nothing is made before the owner's yes. Next: ask them once, saying the above; on their yes, {own('begin', read, '--yes')}", file=out)
        return 1
    if yes:
        folder = data_of(read)
        folder.mkdir(parents=True, exist_ok=True)
        machinery.write(folder / allow.YES, json.dumps({"slice": read["folder"].resolve().as_posix(), "at": machinery.now(), "covers": covers(read),
                                                    "not covered": NOT_COVERED, "holds": planned.holds(read)}, indent=2, ensure_ascii=False) + "\n")
        project = allow.build_folder(allow.data_folder(), read["project"])
        project.mkdir(parents=True, exist_ok=True)
        machinery.write(project / STANDING, json.dumps({"project": read["project"].resolve().as_posix(), "at": machinery.now(),
                                                        "agreed": sorted({*(stood or {}).get("agreed", []), *asks(read)})}, indent=2, ensure_ascii=False) + "\n")
    if tree is None:
        tree, why = make(read, machine)
        if tree is None:
            print(f"\nNo: {why}. Next: put that right, then {own('begin', read)}", file=out)
            return 1
    if yes or stands or not picked_up:
        machinery.exclude_building(machine)
        data_of(read).mkdir(parents=True, exist_ok=True)
        machinery.write(data_of(read) / BEGUN, json.dumps({"as": read["as"], "branch": read["branch"], "at": begun(read).get("at") or machinery.now()}, indent=2) + "\n")
    records = records_in(read, tree)
    records.mkdir(parents=True, exist_ok=True)
    if not (records / PARTS).is_file():
        machinery.write(records / PARTS, "".join(f"- {part} ({title}): \n" for part, title in planned.parts(read).items()))
    print(f"\nYes. Work in: {pathlib.Path(tree).as_posix()}  (branch {read['branch']})", file=out)
    print("\nThe shared pages, read first: they are rules for all of this work.", file=out)
    for page in PAGES:
        if page != SCREEN_PAGE or planned.has_screens(read):
            print(f"- {(SHARED / page).as_posix()}", file=out)
    print("\nThe plan, read whole, in this order:", file=out)
    for line in documents(read, tree):
        print(line, file=out)
    for line in core(read):
        print(line, file=out)
    print("\nThe facts the plan gives, each with its check where it has one:", file=out)
    for line in facts(read):
        print(line, file=out)
    print("\nThe stack's commands, as the plan writes them:", file=out)
    for line in read["stacked_"]["sections"].get("commands", []):
        if line.strip():
            print(f"- {line.lstrip('-* ')}", file=out)
    print(f"\nThe build's records (in no commit): {records.as_posix()}", file=out)
    print(f"- {PARTS}: beside each part of the design, the files that build it, as you build them (`holds` reads it)", file=out)
    print(f"- {MUTATION}: two lines, written once the foundation has the mutation tool set up on the files that hold rules (the stack's, or where it names none the "
          "established one for the language, yours to add and note as `chose`): its command, then the path of the "
          f"report it writes, JSON in the form the mutation testing tools share (`{REPORT}` where left out). `mutation` runs and reads them; with no such "
          "file it says not measured, and nothing stands in for the tool", file=out)
    tool = playwright_of(machine.within(tree))
    print(f"- {SAVED_SCREENS}/STATE.png and STATE{TWICE}.png, or STATE.html alone: each state of a screen as the product shows it, the whole page {WIDTH} across at scale 1, "
          f"and at twice the size, which is the whole page {WIDTH // 2} across; and STATE{CLOSE}.png, one window at twice the pixel density where a state has small "
          f"type or marks (`screens` sets each beside its approved page, "
          + ("drawn with the project's Playwright" if tool else "drawn with the project's Playwright once it is installed, else "
             f"with this machine's browser, which may not go as narrow as {WIDTH} and draws nothing at twice the size") + ")", file=out)
    print(f"- {TEXT}: the pull request's text, its title the first line (`deliver` reads it)", file=out)
    print("\nThis script's commands, each run as written, from the project's folder or from the worktree. All but `deliver` only report and change nothing but the "
          "build's records; none needs this script read:", file=out)
    for verb, more, says in COMMANDS:
        if verb == "read" and planned.has_screens(read):
            says = TWO_READ
        print(f"  {own(verb, read, *more)}\n      {says}", file=out)
    return 0


# --- notes ---------------------------------------------------------------------------------------------------------------------------

def notes_of(records):
    path = pathlib.Path(records) / NOTES
    if not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def notes_page(read, notes):
    lines = [f"# Notes from the build of {read['folder'].name}", "", "Kept by the builder as each thing happened, and drawn by script. A record to learn from."]
    for kind, heading in KINDS.items():
        held = [each for each in notes if each["kind"] == kind]
        lines += ["", f"## {heading}", ""] + ([f"- {each['what']}" + (f": {each['why']}" if each.get("why") else "") for each in held] or ["None."])
    return "\n".join(lines) + "\n"


def note(read, records, kind, what, why, out):
    if kind not in KINDS:
        print(f"`{kind}` is no kind of note: " + ", ".join(KINDS) + ".", file=out)
        return 2
    if not what.strip() or (kind == "not-built" and not why.strip()):
        print("A note says what; one of `not-built` names what the plan calls it, and says why.", file=out)
        return 2
    with open(records / NOTES, "a", encoding="utf-8", newline="\n") as kept:
        kept.write(json.dumps({"kind": kind, "what": what.strip(), "why": why.strip(), "at": machinery.now()}, ensure_ascii=False) + "\n")
    notes = notes_of(records)
    machinery.write(records / NOTES_PAGE, notes_page(read, notes))
    print(f"Noted under \"{KINDS[kind]}\" ({sum(1 for each in notes if each['kind'] == kind)} there now): {(records / NOTES_PAGE).as_posix()}", file=out)
    return 0


def said_in_notes(notes, name, kinds=("chose", "not-built")):
    """Whether a note of these kinds names this thing (a change's id, a state, a criterion or a part) at the start of what it says."""
    return any(each["kind"] in kinds and re.match(rf"\s*{re.escape(name)}(?![\w.])", each["what"]) for each in notes)


# --- check ---------------------------------------------------------------------------------------------------------------------------

def gate_lines(said, page=None):
    """The lines of the shared page's table that a failing check's words call for: [(the gate, what to do)], read from the page as it stands."""
    page = SHARED / PAGES[0] if page is None else page
    try:
        text = page.read_text(encoding="utf-8")
    except OSError:
        return []
    table = text.split(GATES_UNDER, 1)[1] if GATES_UNDER in text else ""
    rows = [hit.groups() for hit in re.finditer(r"^\|\s*([^|\n]+?)\s*\|\s*([^|\n]+?)\s*\|\s*$", table, re.M) if not set(hit.group(1)) <= set("-: ")][1:]
    return [(gate, to_do) for gate, to_do in rows for of_gate, of_tool in GATES if re.search(of_gate, gate, re.I) and re.search(of_tool, said, re.I)]


def tool_sections(text):
    """The parts of a pyproject.toml that are a tool's own (`[tool...]`), as text."""
    kept, taking = [], False
    for line in (text or "").splitlines():
        if line.startswith("["):
            taking = line.startswith("[tool")
        if taking:
            kept.append(line.rstrip())
    return "\n".join(kept)


def added_lines(build, first, path):
    """The lines a file gained since a commit, as they stand now."""
    code, said = build.git("diff", "-U0", "--no-renames", first, "HEAD", "--", path)
    return [line[1:].strip() for line in said.splitlines() if line.startswith("+") and not line.startswith("+++") and line[1:].strip()] if code == 0 else []


def check_commands(scripts, check):
    """The commands the stack's check ends up running through a package.json's scripts: each script it names (by `run NAME`, by a pattern, by
    `run-s`), followed to the lines that run a tool, each with its own words. Every script's lines where the check names none of them."""
    def pieces(line):
        return [" ".join(piece.split()) for piece in re.split(r"&&|\|\||;", str(line)) if piece.strip()]

    def named_by(piece):
        words = piece.replace('"', " ").replace("'", " ").split()
        if words and words[0] in RUNNERS:
            rest = [word for word in words[1:] if not word.startswith("-")]
            rest = rest[1:] if rest[:1] in (["run"], ["run-script"]) else rest
            names = rest[:1]
        elif words and words[0] in ("npm-run-all", "npm-run-all2", "run-s", "run-p"):
            names = [word for word in words[1:] if not word.startswith("-")]
        else:
            return []
        found = []
        for name in names:
            if len(name) > 2 and name.startswith("/") and name.endswith("/"):
                try:
                    found += [each for each in scripts if re.search(name[1:-1], each)]
                except re.error:
                    pass
            elif "*" in name:
                found += [each for each in scripts if re.fullmatch(re.escape(name).replace(r"\*", ".*"), each)]
            elif name in scripts:
                found.append(name)
        return found

    roots = [name for piece in pieces(check) for name in named_by(piece)] or list(scripts)
    seen, tools, waiting = set(), set(), list(roots)
    while waiting:
        name = waiting.pop()
        if name in seen:
            continue
        seen.add(name)
        for piece in pieces(scripts.get(name, "")):
            waiting += named_by(piece) or []
            if not named_by(piece):
                tools.add(piece)
    return tools


def settings_changed(read, build, first):
    """What may have changed a gate since the build's first commit, a line each: a tool's settings changed (said to be read, with the new lines
    that name an ignore, an off or a limit counted), an ignore list grown, a command the check ran that it runs no more. A script added or
    given another name, with the check running what it ran, is no change of a gate and is not said."""
    code, said = build.git("diff", "--name-status", "--no-renames", first, "HEAD")
    found = []
    for line in said.splitlines() if code == 0 else []:
        how, _tab, path = line.partition("\t")
        was, now = (build.git("show", f"{first}:{path}")[1] if how != "A" else ""), (build.git("show", f"HEAD:{path}")[1] if how != "D" else "")
        last_name = path.rsplit("/", 1)[-1]
        if IGNORES.search(path):
            grown = added_lines(build, first, path) if how != "D" else []
            if grown:
                found.append(f"{path}: the list of what a check passes over grew by {len(grown)} (the first: `{grown[0][:80]}`)")
        elif SETTINGS.search(path):
            looser = [each for each in added_lines(build, first, path) if LOOSER.search(each)] if how == "M" else []
            found.append(f"{path}: " + {"A": "added after the first commit, read it", "D": "removed"}.get(how, "changed, read it")
                         + (f" ({len(looser)} of its new lines name an ignore, an off, a skip or a limit; the first: `{looser[0][:80]}`)" if looser else ""))
        elif last_name == "package.json":
            scripts = [(load_text(each) or {}).get("scripts") or {} for each in (was, now)]
            check = planned.command_of(read, "check") or ""
            gone = sorted(check_commands(scripts[0], check) - check_commands(scripts[1], check))
            if gone:
                found.append(f"{path}: {len(gone)} of the commands the check ran are gone or run with other words (the first: `{gone[0][:120]}`), read it")
        elif last_name == "pyproject.toml" and tool_sections(was) != tool_sections(now):
            found.append(f"{path}: a tool's settings changed (`[tool...]`), read it")
    return found


def load_text(text):
    try:
        held = json.loads(text)
    except ValueError:
        return None
    return held if isinstance(held, dict) else None


def silenced(read, build, base):
    """Every line the build added that silences a check or skips a test: [path:line: the line]."""
    code, said = build.git("diff", "-U0", "--no-renames", base, "HEAD")
    planning, found, path, at = machinery.relative(read, read["planning"]) + "/", [], "", 0
    for line in said.splitlines() if code == 0 else []:
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else ""
        elif line.startswith("@@"):
            hunk = re.match(r"@@ -\S+ \+(\d+)", line)
            at = int(hunk.group(1)) if hunk else 0
        elif line.startswith("+") and path:
            if SILENCES.search(line[1:]) and not path.startswith(planning):
                found.append(f"{path}:{at}: {line[1:].strip()[:160]}")
            at += 1
    return found


def tail(said):
    """The end of what a command said: its last TAIL lines, and never more than TAIL_MOST characters."""
    lines = [machinery.COLOURS.sub("", line).rstrip() for line in str(said).splitlines() if line.strip()]
    kept = "\n".join(lines[-TAIL:])[-TAIL_MOST:]
    return (f"(the last {min(TAIL, len(lines))} of {len(lines)} lines)\n" if len(lines) > TAIL else "") + kept


def checked(read, build, out, records=None):
    """The check on a clean copy of the head, said on `out`: {"commit", "passed", "settings", "silenced"}. The whole of what a failing install
    or check said is kept in the build's records, where they are given."""
    head, base = head_of(build), base_of(read, build)
    install, check = planned.command_of(read, "install"), planned.command_of(read, "check")
    if not check:
        raise Stopped("the stack names no check command under `## Commands`: that goes back to the stack stage")
    loose = not_committed(build)
    if loose:
        print(f"{len(loose)} files of the worktree are in no commit (the first: {loose[0]}): the check is of the commit {head[:7]}, as the code host will have it.", file=out)
    clean = bare(build)
    with machinery.clean_copy(build, head, out) as copy:
        code, said = clean.shell(install, timeout=1800, at=copy) if install else (0, "")
        failed = install
        if code != 0:
            print(f"The install (`{install}`) FAILED on a clean copy of {head[:7]}, with a bare environment: it ended with {code}.", file=out)
            passed = False
        else:
            code, said = clean.shell(check, timeout=3600, at=copy)
            passed, failed = code == 0, check
            print(f"The check (`{check}`) on a clean copy of {head[:7]}, with a bare environment: " + ("passed." if passed else f"FAILED, ended with {code}."), file=out)
    if not passed:
        print(tail(said), file=out)
        if records is not None:
            machinery.write(pathlib.Path(records) / FAILED, f"`{failed}` on a clean copy of {head}, ended with {code}\n\n{said}\n")
            print(f"All it said: {(pathlib.Path(records) / FAILED).as_posix()}", file=out)
        print(f"The clean copy holds what the commit {head[:7]} holds and nothing else, in a temporary folder (`git worktree add --detach`)"
              + (f"; `{install}` is run in it, then the check" if install else "; the check is run in it")
              + ", with what a system needs to run and no setting given by hand. Where the check passes in the worktree and fails there, it is "
              "most often one of: a file the check needs that is in no commit or that git passes over (`git status --short --ignored`); a step "
              "that relies on what an earlier step or an earlier run left (a build's output, a browser downloaded, a server still up); a "
              "setting only this machine has.", file=out)
        lines = gate_lines(said)
        for gate, to_do in lines:
            print(f"- {gate}: {to_do}", file=out)
        if not lines:
            print(f"What to do when a check says no: {(SHARED / PAGES[0]).as_posix()} (\"{GATES_UNDER.lstrip('# ')}\")", file=out)
    made = commits(build, base)
    settings = settings_changed(read, build, made[0]) if len(made) > 1 else []
    marks = silenced(read, build, base) if base else []
    print(f"Changed since the build's first commit, of what may be a gate (a tool's settings, an ignore list, a command the check runs): {len(settings)}.", file=out)
    for each in settings:
        print(f"- {each}", file=out)
    print(f"Marks in the build's lines that silence a check or skip a test: {len(marks)}.", file=out)
    for each in marks:
        print(f"- {each}", file=out)
    if settings or marks:
        print("A gate is never passed by changing the gate: where one of these loosens a check it is put back and the code mended, or said in the "
              "notes with its reason. A change that loosens nothing needs no note.", file=out)
    if not passed:
        print(f"Next: mend the code in the worktree, commit, and {own('check', read)}", file=out)
    return {"commit": head, "passed": passed, "settings": settings, "silenced": marks}


# --- gates ---------------------------------------------------------------------------------------------------------------------------

def check_scripts(scripts, check):
    """The scripts of a package.json the stack's check ends up running that run a tool themselves, in the order the check reaches them: each
    can be run by itself, so that one planted fault is not hidden behind another's failure. A script that runs a tool and other scripts is one
    of them, whole. [] where the check names no script."""
    def pieces(line):
        return [" ".join(piece.split()) for piece in re.split(r"&&|\|\||;", str(line)) if piece.strip()]

    def named_by(piece):
        words = piece.replace('"', " ").replace("'", " ").split()
        if words and words[0] in RUNNERS:
            rest = [word for word in words[1:] if not word.startswith("-")]
            names = (rest[1:] if rest[:1] in (["run"], ["run-script"]) else rest)[:1]
        elif words and words[0] in ("npm-run-all", "npm-run-all2", "run-s", "run-p"):
            names = [word for word in words[1:] if not word.startswith("-")]
        else:
            return []
        found = []
        for name in names:
            if len(name) > 2 and name.startswith("/") and name.endswith("/"):
                try:
                    found += [each for each in scripts if re.search(name[1:-1], each)]
                except re.error:
                    pass
            elif "*" in name:
                found += [each for each in scripts if re.fullmatch(re.escape(name).replace(r"\*", ".*"), each)]
            elif name in scripts:
                found.append(name)
        return found

    found, seen = [], set()

    def follow(name):
        if name in seen:
            return
        seen.add(name)
        below = [named_by(piece) for piece in pieces(scripts.get(name, ""))]
        if not all(below):
            found.append(name)      # it runs a tool itself: run whole, with whatever scripts it runs beside it, in its own order
            return
        for names in below:
            for each in names:
                follow(each)

    for piece in pieces(check):
        for name in named_by(piece):
            follow(name)
    return found


def product_files(read, build, kinds):
    return [path for path in planned.files(build) if path.rsplit(".", 1)[-1].lower() in kinds and not planned.TESTS.search(path) and not SETTINGS.search(path)
            and not planned.no_code(read, path) and not path.startswith(machinery.BUILDING + "/")]


ASSERTS, A_FILE = 10, 20            # the most a planted test asserts, and the most functions a planted file holds: under any usual limit on length


def test_template(text, tongue):
    """A test that fails, written for the tool an existing test file is written for; '' where that tool is not one this script knows (a
    journey in a browser is none: it is slow, and a failing one proves nothing of the fast tests)."""
    return written_test(text, tongue, "fails", "a failing test turns the check red", [("1", "2")])


def written_test(text, tongue, name, title, pairs, imports=()):
    """A test file for the tool an existing test file (`text`) is written for, holding one test named kd-gate-NAME that asserts each (what,
    what it equals) of `pairs`, after `imports` ([(a module, [its names])]); '' where that tool is not one this script knows."""
    if tongue == "py":
        heads = "".join(f"from {module} import {', '.join(names)}\n" if len(names) < 4 else f"from {module} import (\n" + "".join(f"    {name},\n" for name in names) + ")\n"
                        for module, names in imports)
        camel = "KdGate" + "".join(part.title() for part in name.split("_"))
        cuts = [pairs[start:start + ASSERTS] for start in range(0, len(pairs), ASSERTS)] or [pairs]
        numbered = lambda number: f"_{number}" if number > 1 else ""      # noqa: E731
        if re.search(r"\bunittest\b", text):
            tests_ = "\n".join(f"    def test_kd_gate_{name}{numbered(number)}(self):\n" + "".join(f"        self.assertEqual({what}, {equals})\n" for what, equals in cut)
                               for number, cut in enumerate(cuts, 1))
            return f"import unittest\n{heads}\n\nclass {camel}(unittest.TestCase):\n{tests_}"
        tests_ = "\n\n".join(f"def test_kd_gate_{name}{numbered(number)}():\n" + "".join(f"    assert {what} == {equals}\n" for what, equals in cut) for number, cut in enumerate(cuts, 1))
        return f"{heads}{chr(10) * 2 if heads else ''}{tests_}" if re.search(r"^def test_|\bpytest\b", text, re.M) else ""
    if "@playwright/test" in text or "cypress" in text:
        return ""
    heads = "".join(f"import {{ {', '.join(names)} }} from '{module}'\n" if len(names) < 4 else "import {\n" + "".join(f"  {name},\n" for name in names) + f"}} from '{module}'\n"
                    for module, names in imports)
    calls = collections.Counter(re.findall(r"^(await |void |)(?:test|it)\(", text, re.M))
    called = calls.most_common(1)[0][0] if calls else ""      # as the project's own tests are called: a linter may ask that a test's promise be awaited
    # A test of a few asserts each: a linter's limit on a function's length is then never what fails (three real projects, December 2026).
    cuts = [pairs[start:start + ASSERTS] for start in range(0, len(pairs), ASSERTS)] or [pairs]
    says = lambda form: "\n".join(f"{called}test('kd-gate-{name}: {title}{f' ({number})' if number > 1 else ''}', () => {{\n"      # noqa: E731
                                  + "".join(f"  {form % (what, equals)}\n" for what, equals in cut) + "})\n" for number, cut in enumerate(cuts, 1))
    for tool, head in (("vitest", "import { expect, test } from 'vitest'\n"), ("@jest/globals", "import { expect, test } from '@jest/globals'\n"),
                       ("bun:test", "import { expect, test } from 'bun:test'\n")):
        if re.search(rf"""from\s+['"]{re.escape(tool)}['"]""", text):
            return head + heads + "\n" + says("expect(%s).toBe(%s)")
    if "node:test" in text:
        return "import assert from 'node:assert/strict'\nimport test from 'node:test'\n" + heads + "\n" + says("assert.equal(%s, %s)")
    return heads + ("\n" if heads else "") + says("expect(%s).toBe(%s)") if re.search(r"\b(test|it)\(", text) and "expect(" in text else ""


def loader(read, build, tests, files, tongue):
    """Where a test of the project loads a file of its product, so that a planted test can load the planted code the same way: (the test's path,
    the product file's path, how the test names it: "" for no extension, "own" for the file's own, "js" for `.js` naming a TypeScript file, or
    "module" for a Python module path), or None where no test loads one by a path this script follows (an alias is not followed)."""
    known = set(files)
    # A file the test tool runs comes first (a helper beside the tests loads the product too, and a test planted under its name is never
    # run), and of those, one that loads a file from the folder most of the product is in (not a script beside it). Three real projects,
    # December 2026: the planted test was named as a helper in one and the faults planted among the scripts in another.
    top = collections.Counter(path.split("/", 1)[0] for path in files if "/" in path).most_common(1)
    main = top[0][0] + "/" if top else ""
    found = []
    for path, text in sorted(tests.items(), key=lambda one: (not RUN_AS_TEST.search(one[0]), one[0])):
        for each in loaded_by(path, text, known, tongue):
            if RUN_AS_TEST.search(path) and each[1].startswith(main):
                return each
            found.append(each)
    return min(found, key=lambda each: (not RUN_AS_TEST.search(each[0]), not each[1].startswith(main)), default=None)


RUN_AS_TEST = re.compile(r"(^|/)(test_[^/]*\.py|[^/]*_test\.py|[^/]*\.(test|spec)\.[cm]?[jt]sx?)$")


def loaded_by(path, text, known, tongue):
    """What `loader` gives for one test file, once for each file of the product it loads."""
    if not written_test(text, tongue, "uses", "", [("1", "1")]):
        return
    if tongue == "py":
        for module in re.findall(r"^\s*(?:from\s+([\w.]+)\s+import\s|import\s+([\w.]+)\s*$)", text, re.M):
            module = module[0] or module[1]
            there = next((each for each in sorted(known) if ("/" + each[:-3]).endswith("/" + module.replace(".", "/"))), None)
            if there:
                yield path, there, "module:" + module.rpartition(".")[0]
        return
    for spec in re.findall(r"""^\s*import\s[^'"]*?from\s+['"](\.{1,2}/[^'"]+)['"]""", text, re.M):
        aimed = os.path.normpath(os.path.join(path.rpartition("/")[0] or ".", spec)).replace(os.sep, "/")
        stem, _, ext = aimed.rpartition(".") if re.search(r"\.[cm]?[jt]sx?$", aimed) else (aimed, "", "")
        for each in sorted(known):
            if each.rsplit(".", 1)[0] == stem and (not ext or ext == each.rsplit(".", 1)[-1] or (ext == "js" and each.endswith((".ts", ".tsx")))):
                yield path, each, "" if not ext else "own" if ext == each.rsplit(".", 1)[-1] else "js"


def numbered(path, number):
    """A planted test's path with a number in its name, before what marks it as a test: kd-gate-uses-2.test.ts, test_kd_gate_uses_2.py."""
    folder, _, name = path.rpartition("/")
    stem, dot, rest = name.partition(".")
    if stem.endswith("_test"):
        stem = f"{stem[:-len('_test')]}_{number}_test"
    else:
        stem += ("_" if "_" in stem else "-") + str(number)
    return (folder + "/" if folder else "") + stem + dot + rest


def import_name(test, target, style):
    """How the planted test at `test` names the planted file `target`, in the style `loader` found."""
    if style.startswith("module:"):
        prefix = style.split(":", 1)[1]
        return (prefix + "." if prefix else "") + pathlib.PurePosixPath(target).stem
    stem, ext = target.rsplit(".", 1)
    spec = os.path.relpath(stem, test.rpartition("/")[0] or ".").replace(os.sep, "/")
    spec = spec if spec.startswith(".") else "./" + spec
    return spec + {"": "", "own": "." + ext, "js": ".js"}[style]


def plants(read, build):
    """One small fault for each kind of gate, written in the project's own language: (the language or '', [{"kind", "what", "files": {a new
    file: its text}, "onto": (a file there already, the text put at its end) or None, "names": how what a tool says names the fault, "says":
    how it names its kind, "skip": why it is not planted, "control": the same "files" and "onto" with the fault taken out, "uses": what the
    planted test that loads the planted code asks of it, or None}]). TypeScript, JavaScript and Python; none for another language.

    A fault is caught only where its own gate is what fails, so every fault has a control that differs from it by the fault alone, and the
    planted code is loaded by a planted test, each name used and each line run, where a test of the project loads a product file by a path:
    a copy that nothing loads fails a gate of unused code, and is not caught by the duplication gate for it (a real build, 2026-12-26)."""
    held = {tongue: product_files(read, build, kinds) for tongue, kinds in (("ts", {"ts", "tsx"}), ("js", {"js", "mjs", "jsx", "cjs"}), ("py", {"py"}))}
    tongue = max(held, key=lambda each: len(held[each]))
    if not held[tongue]:
        return "", []
    files = held[tongue]
    tests = {path: machinery.text_of({"project": build.project}, path) or "" for path in planned.files(build)
             if planned.TESTS.search(path) and path.rsplit(".", 1)[-1].lower() in ({"py"} if tongue == "py" else {"ts", "tsx", "js", "mjs", "jsx", "cjs"})
             and not planned.no_code(read, path) and not path.startswith(machinery.BUILDING + "/")}
    loads = loader(read, build, tests, files, tongue)
    folder = loads[1].rpartition("/")[0] if loads else collections.Counter(path.rpartition("/")[0] for path in files).most_common(1)[0][0]
    plain = collections.Counter(path.rsplit(".", 1)[-1] for path in files if path.rsplit(".", 1)[-1] in ("ts", "js", "mjs"))
    kind_ = "py" if tongue == "py" else plain.most_common(1)[0][0] if plain else tongue
    at = lambda name: f"{folder}/{name}.{kind_}" if folder else f"{name}.{kind_}"      # noqa: E731
    slow = re.compile(r"integration|e2e|journey|browser|acceptance", re.I)       # a fast test's file is taken first: the failing test is one of the fast ones
    sample = next(((path, test_template(text, tongue)) for path, text in sorted(tests.items(), key=lambda one: (bool(slow.search(one[0])), one[0])) if test_template(text, tongue)), None)
    loaded = loads[1] if loads else next((path for path in sorted(files, key=lambda each: (each.rpartition("/")[0] != folder, each.count("/"), each))
                                         if any(re.search(rf"[/'\".\s]{re.escape(pathlib.PurePosixPath(path).stem)}['\".\s]", text) for text in tests.values())), None)
    limits = "\n".join(machinery.text_of({"project": build.project}, path) or "" for path in planned.files(build)
                       if SETTINGS.search(path) or path.rsplit("/", 1)[-1] in ("package.json", "pyproject.toml", "Makefile", "justfile"))
    limited = bool(re.search(r"threshold|fail[_-]under|check-coverage|min-coverage|--100\b|--test-coverage-(lines|branches|functions)", limits, re.I))
    # A limit on the whole of the code is not reached by a few lines: as many lines no test runs as the product has, in functions too small to trip another gate.
    many = max(1, sum(1 for path in files for line in (machinery.text_of({"project": build.project}, path) or "").splitlines() if line.strip()) // 3)
    # What the planted test asks: a name is used (`count`).
    count = (lambda name: f"len([{name}])") if tongue == "py" else (lambda name: f"[{name}].length")      # noqa: E731
    if tongue == "py":
        # A table, with no branch and no function: a copy that a limit on complexity or on a function's length fails on proves nothing of copies.
        body = "".join(f'    "seat{number}": {number + 3},\n' for number in range(1, 37))
        other = "".join(f'    "row{number}": {-number},\n' for number in range(1, 37))     # as long, and like the first in nothing
        twin = lambda name, lines=body: f"{name} = {{\n{lines}}}\n"      # noqa: E731
        found = [{"kind": "types", "what": "a text given where a number is declared", "files": {at("kd_gate_types"): 'KD_GATE_TYPES: int = "kd-gate"\n'},
                  "control": {at("kd_gate_types"): "KD_GATE_TYPES: int = 1\n"}, "used": (["KD_GATE_TYPES"], [(count("KD_GATE_TYPES"), "1")]),
                  "says": r"incompatible type|\[assignment\]|reportAssignmentType|is not assignable|type.{0,20}mismatch"},
                 {"kind": "lint", "what": "an import nothing uses", "files": {at("kd_gate_lint"): "import os\n\n\ndef kd_gate_lint():\n    return 1\n"},
                  "control": {at("kd_gate_lint"): "def kd_gate_lint():\n    return 1\n"}, "used": (["kd_gate_lint"], [("kd_gate_lint()", "1")]),
                  "says": r"\bF401\b|unused-import|\bW0611\b|imported but unused"},
                 {"kind": "duplicate", "what": "one block of some 40 lines written twice", "files": {at("kd_gate_duplicate_a"): twin("kd_gate_duplicate_a"), at("kd_gate_duplicate_b"): twin("kd_gate_duplicate_b")},
                  "control": {at("kd_gate_duplicate_a"): twin("kd_gate_duplicate_a"), at("kd_gate_duplicate_b"): twin("kd_gate_duplicate_b", other)},
                  "used": (["kd_gate_duplicate_a", "kd_gate_duplicate_b"], [(count("kd_gate_duplicate_a"), "1"), (count("kd_gate_duplicate_b"), "1")]),
                  "says": r"duplicat|jscpd|clones? found|copy.?paste|similar lines|\bR0801\b"}]
        new_test = sample and (sample[0].rpartition("/")[0], "kd_gate_fails_test.py" if sample[0].endswith("_test.py") else "test_kd_gate_fails.py")
        no_test = "".join(f"\n\ndef kd_gate_no_test_{number}(seats):\n    if seats > {number}:\n        return seats * {number + 9}\n    return seats * {number + 10}\n" for number in range(many))
        no_test_names = [f"kd_gate_no_test_{number}" for number in range(many)]
        uses_name = loads and ("kd_gate_uses_test.py" if loads[0].endswith("_test.py") else "test_kd_gate_uses.py")
    else:
        typed = tongue == "ts"
        body = "".join(f"  seat{number}: {number + 3},\n" for number in range(1, 37))
        other = "".join(f"  row{number}: {-number},\n" for number in range(1, 37))
        twin = lambda name, lines=body: f"export const {name} = {{\n{lines}}}\n"      # noqa: E731
        found = ([{"kind": "types", "what": "a text given where a number is declared", "files": {at("kd-gate-types"): "export const kdGateTypes: number = 'kd-gate'\n"},
                   "control": {at("kd-gate-types"): "export const kdGateTypes: number = 1\n"}, "used": (["kdGateTypes"], [(count("kdGateTypes"), "1")]),
                   "says": r"error TS\d+|\bTS2322\b|is not assignable"}] if typed else [])
        lint = lambda debugger: f"export function kdGateLint(){': number' if typed else ''} {{\n{'  debugger' + chr(10) if debugger else ''}  return 1\n}}\n"      # noqa: E731
        found += [{"kind": "lint", "what": "a `debugger` left in the code", "files": {at("kd-gate-lint"): lint(True)}, "control": {at("kd-gate-lint"): lint(False)},
                   "used": (["kdGateLint"], [("kdGateLint()", "1")]), "says": r"debugger"},
                  {"kind": "unused", "what": "a file and a name nothing uses", "files": {at("kd-gate-unused"): "export const kdGateUnused = 1\n"}, "control": {}, "used": None,
                   "says": r"unused|never (used|read)|\bknip\b|dead code|unimported|ts-prune"},
                  {"kind": "duplicate", "what": "one block of some 40 lines written twice", "files": {at("kd-gate-duplicate-a"): twin("kdGateDuplicateA"), at("kd-gate-duplicate-b"): twin("kdGateDuplicateB")},
                   "control": {at("kd-gate-duplicate-a"): twin("kdGateDuplicateA"), at("kd-gate-duplicate-b"): twin("kdGateDuplicateB", other)},
                   "used": (["kdGateDuplicateA", "kdGateDuplicateB"], [(count("kdGateDuplicateA"), "1"), (count("kdGateDuplicateB"), "1")]),
                   "says": r"duplicat|jscpd|clones? found|copy.?paste"}]
        new_test = sample and (sample[0].rpartition("/")[0], "kd-gate-fails." + sample[0].rsplit("/", 1)[-1].split(".", 1)[-1])
        no_test = "".join(f"\nexport function kdGateNoTest{number}(seats{': number' if typed else ''}){': number' if typed else ''} {{\n  if (seats > {number}) {{\n    return seats * {number + 9}\n  }}\n"
                          f"  return seats * {number + 10}\n}}\n" for number in range(many))
        no_test_names = [f"kdGateNoTest{number}" for number in range(many)]
        uses_name = loads and "kd-gate-uses." + loads[0].rsplit("/", 1)[-1].split(".", 1)[-1]
    uses_at = loads and ((loads[0].rpartition("/")[0] + "/") if "/" in loads[0] else "") + uses_name
    functions = [each for each in re.split(r"(?m)^(?=\n(?:export function|def) )", no_test) if each.strip()]
    for each in found:
        each["names"] = r"kd[-_]?gate[-_]?" + each["kind"]
        each["control"] = {"files": each["control"], "onto": None}
        used = each.pop("used")
        each["uses"] = used and loads and {"imports": [(import_name(uses_at, path, loads[2]), used[0][index:index + 1] if len(each["files"]) > 1 else used[0])
                                                       for index, path in enumerate(each["files"])], "fault": used[1], "control": used[1]}
    # Code no test runs is named by the planted test and never run; with its fault taken out, the test runs each branch of it.
    ran = [(f"{name}(0) + {name}(1000000)", str(1000000 * (number + 9))) for number, name in enumerate(no_test_names)]
    # Where a test loads the product, the code no test runs is laid in files of its own, a few functions each, and each file is loaded by a
    # planted test of its own: put whole at the end of one file, it ran to thousands of lines there and in one test, and a linter's limit
    # on the length of a file or a function failed with the fault taken out too (three real projects, December 2026).
    sep = "_" if tongue == "py" else "-"
    cuts = [(at(f"kd{sep}gate{sep}no{sep}test{sep}{number}"), functions[start:start + A_FILE], no_test_names[start:start + A_FILE], ran[start:start + A_FILE])
            for number, start in enumerate(range(0, len(functions), A_FILE), 1)] if loads else []
    apart = {path: "".join(texts).strip("\n") + "\n" for path, texts, _names, _ran in cuts}
    found.append({"kind": "no-test", "what": "code no test runs, as much again as the product has, in files the tests load", "files": apart,
                  "onto": None if loads else (loaded, no_test) if loaded else None, "names": None, "control": {"files": apart, "onto": None},
                  "uses": loads and {"parts": [{"at": numbered(uses_at, number), "imports": [(import_name(uses_at, path, loads[2]), names)],
                                                "fault": [(count(name), "1") for name in names], "control": ran_}
                                               for number, (path, _texts, names, ran_) in enumerate(cuts, 2)]},
                  "says": r"threshold|does not meet|fail[_-]under|coverage.{0,40}(below|less than|required|minimum|not met)|required.{0,20}coverage",
                  "skip": "" if limited and loaded else ("the project sets no limit on coverage that this script can see: coverage is then a figure and no gate, which is "
                                                         "the project's to choose" if not limited else "no file of the product's code is named by a test")})
    failing = (f"{new_test[0]}/" if new_test and new_test[0] else "") + (new_test[1] if new_test else "")
    found.append({"kind": "test", "what": "a test that fails", "files": {failing: sample[1]} if sample else {}, "names": r"kd[-_]?gate[-_]?fails", "says": RAN_AND_FAILED,
                  "control": {"files": {failing: written_test(tests[sample[0]], tongue, "fails", "a failing test turns the check red", [("1", "1")])} if sample else {}, "onto": None},
                  "uses": None, "skip": "" if sample else "no test file is written for a tool this script knows how to write a failing test for"})
    for each in found:
        each.setdefault("onto", None)
        each.setdefault("skip", "")
        if each["uses"]:
            each["uses"].update(sample=tests[loads[0]], tongue=tongue)
            each["uses"].setdefault("at", uses_at)
    return {"ts": "TypeScript", "js": "JavaScript", "py": "Python"}[tongue], found


def laid(chosen):
    """What one run plants, from [(a fault, True for the fault itself or False for its control)]: each one's files and the text put at the end of
    a file, and the one planted test that loads the planted code where the project's tests show how."""
    parts, imports, asked, uses = [], {}, [], None
    for fault, itself in chosen:
        part = fault if itself else fault["control"]
        parts.append({"files": part["files"], "onto": part["onto"]})
        if fault["uses"] and "parts" in fault["uses"]:
            # Code laid in files of its own: a planted test for each file, with what it asks of that file alone.
            held = fault["uses"]
            parts.append({"files": {each["at"]: written_test(held["sample"], held["tongue"], "uses", "the planted code is loaded", each["fault" if itself else "control"], each["imports"])
                                    for each in held["parts"]}, "onto": None})
        elif fault["uses"]:
            uses = fault["uses"]
            for module, names in uses["imports"]:
                imports.setdefault(module, []).extend(name for name in names if name not in imports.get(module, []))
            asked += uses["fault" if itself else "control"]
    if asked:
        parts.append({"files": {uses["at"]: written_test(uses["sample"], uses["tongue"], "uses", "the planted code is loaded", asked, sorted(imports.items()))}, "onto": None})
    return parts


SCRIPT = re.compile(r"\.[cm]?[jt]sx?$")


def style_of(texts):
    """How a product's TypeScript or JavaScript is written, from its files' texts: {"semicolons", "quote", "indent"}. What is planted is
    written the same way, so that a check of format passes on it (four real builds, 2026-12-28 and 29: it failed on the planted files with
    every fault taken out, and no gate was proved)."""
    lines = [line for text in texts for line in text.splitlines()]
    ends = [line.rstrip()[-1] for line in lines if re.match(r"\s*(import|export const|const|let|return)\b", line) and line.rstrip()[-1] not in "{,(["]
    quotes = collections.Counter(found for line in lines for found in re.findall(r"""\bfrom\s+(['"])""", line)) or collections.Counter(found for line in lines for found in re.findall(r"""['"]""", line))
    indents = collections.Counter(re.match(r"\s+", after).group() for before, after in zip(lines, lines[1:])
                                  if before.rstrip().endswith("{") and not before[:1].isspace() and after[:1].isspace() and after.strip())
    return {"semicolons": ends.count(";") * 2 > len(ends), "quote": '"' if quotes['"'] > quotes["'"] else "'", "indent": indents.most_common(1)[0][0] if indents else "  "}


def styled(text, style):
    """A planted text (written with no semicolons, single quotes and two spaces) written as the product's own code is."""
    lines, table = [], False
    for line in text.splitlines():
        body = line.lstrip(" ").replace("'", style["quote"])
        ends_table = table and body == "}"      # a value's closing brace ends a statement; a function's or a branch's does not
        table = body.endswith("= {") or (table and not ends_table)
        if style["semicolons"] and body and not body.endswith(("{", ",", ";")) and (body != "}" or ends_table):
            body += ";"
        lines.append(style["indent"] * ((len(line) - len(line.lstrip(" "))) // 2) + body)
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


class planted:
    """Faults put into a clean copy, and taken out again on the way out. TypeScript and JavaScript are written as the copy's own code is."""

    def __init__(self, copy, faults, style=None):
        self.copy, self.faults, self.was, self.style = pathlib.Path(copy), faults, {}, style

    def written(self, path, text):
        return styled(text, self.style) if self.style and SCRIPT.search(str(path)) else text

    def __enter__(self):
        for fault in self.faults:
            for path, text in fault["files"].items():
                machinery.write(self.copy / path, self.written(path, text))
            if fault["onto"]:
                path = self.copy / fault["onto"][0]
                self.was[path] = path.read_bytes()
                with open(path, "a", encoding="utf-8", newline="\n") as kept:
                    kept.write(self.written(path, fault["onto"][1]))
        return self

    def __exit__(self, *_error):
        for fault in self.faults:
            for path in fault["files"]:
                (self.copy / path).unlink(missing_ok=True)
        for path, held_ in self.was.items():
            path.write_bytes(held_)


def shown_by(fault, code, said):
    """Whether what a command said, having failed, is of this fault: it names the fault (its file or its name) and names its kind in other words."""
    if code == 0:
        return False
    rest = PLANT_NAMES.sub(" ", machinery.COLOURS.sub("", str(said)))
    return (fault["names"] is None or bool(re.search(fault["names"], str(said), re.I))) and (fault["says"] is None or bool(re.search(fault["says"], rest, re.I | re.M)))


TO_DO = {"types": "the types are checked by a command of the check, over the folder the product's code is in",
         "lint": "the linter is run by the check over the folder the product's code is in, with its recommended rules as errors",
         "unused": "a tool that finds unused files and names is run by the check, and fails on one",
         "duplicate": "the duplication tool is run by the check over the product's code and fails on a copy (a tool told to end with 0 whatever it finds proves nothing)",
         "no-test": "the limit on coverage is one the test command fails under, and counts the files of the product the tests load",
         "test": "the check runs the fast tests, and fails when one fails"}


def same_failure(base, said):
    """Whether a command that failed with a fault failed as it does with every fault taken out (`base`, what it said then): a line of that
    failure naming the planted code is in what it says now, or that failure names none of it. A fault is not caught by such a failure."""
    lines = lambda text: {line.strip() for line in machinery.COLOURS.sub("", str(text)).splitlines() if line.strip()}      # noqa: E731
    marks = {line for line in lines(base) if PLANT_NAMES.search(line)}
    return not marks or bool(marks & lines(said))


def ended(said):
    """The first line of what a command said that names the planted code, else its end."""
    return next((line.strip() for line in machinery.COLOURS.sub("", str(said)).splitlines() if PLANT_NAMES.search(line)), None) or machinery.last(said, 160)


def credit(fault, code, said, base):
    """Whether one run proves the fault's gate: the command failed in words that name the fault and its kind, and either passed with every
    fault taken out or failed then otherwise. `base` is (the code, what it said) of that run."""
    return shown_by(fault, code, said) and (base[0] == 0 or not same_failure(base[1], said))


def gated(read, build, records, out):
    """Each gate of the check seen to fail once on a planted fault, on a clean copy of the head, said on `out` and kept: {"commit", "found":
    {a kind of fault: {"caught": yes, no, or None where it was not tried, "by", "why"}}}. Every command is run first with each fault taken out
    (the controls, `plants`): a fault is caught only where its command fails with it in words that name it, and did not fail so without it.
    Where the check runs a package.json's scripts, each script is run by itself with the controls, then with every fault but the failing test
    at once, then with the failing test alone: about three checks' time, and a script that names two faults then is run once more with each
    alone. Else the whole check is run with the controls, then once a fault with the others' controls. Nothing of the worktree is touched,
    and the copy is thrown away."""
    head = head_of(build)
    install, check = planned.command_of(read, "install"), planned.command_of(read, "check")
    if not check:
        raise Stopped("the stack names no check command under `## Commands`: that goes back to the stack stage")
    tongue, faults = plants(read, build)
    style = style_of([machinery.text_of({"project": build.project}, path) or "" for path in product_files(read, build, {"ts", "tsx", "js", "mjs", "jsx", "cjs"})])
    record = {"commit": head, "language": tongue, "found": {}, "at": machinery.now()}
    if not tongue:
        print("Not proved for this language: the faults this script plants are written in TypeScript, JavaScript and Python. Each gate of the check is then "
              "seen to fail by hand, once: a small fault of its kind put in, the check run, the fault taken out.", file=out)
        machinery.write(records / GATED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
        return record
    clean, began = bare(build), time.monotonic()
    late = lambda: time.monotonic() - began > BUDGET      # noqa: E731
    found = {fault["kind"]: {"caught": None, "by": "", "why": fault["skip"] or ""} for fault in faults}
    todo = [fault for fault in faults if not fault["skip"]]
    doubt = {}      # a kind: why a command that failed with it does not prove it
    with machinery.clean_copy(build, head, out) as copy:
        if install and clean.shell(install, timeout=1800, at=copy)[0] != 0:
            raise Stopped(f"the install (`{install}`) failed on a clean copy: {own('check', read)}")
        scripts = (load_json(copy / "package.json") or {}).get("scripts") or {}
        runner = check.split()[0] if check.split() and check.split()[0] in RUNNERS else ""
        leaves = check_scripts(scripts, check) if runner and isinstance(scripts, dict) else []
        leaves = leaves if len(leaves) > 1 else []      # one script that runs everything is the whole check: a fault at a time
        commands = [f"{runner} run {name}" for name in leaves] or [check]
        print(f"{len(todo)} faults planted in a clean copy of {head[:7]} ({tongue}), "
              + (f"and each of the check's {len(leaves)} scripts run by itself (`{runner} run NAME`)" if leaves else f"one at a time, and the check (`{check}`) run on each")
              + ", and first with each fault taken out. It takes about " + ("three checks" if leaves else f"{len(todo) + 1} checks") + ".", file=out, flush=True)

        def run(command, chosen):
            with planted(copy, laid(chosen), style):
                return clean.shell(command, timeout=1800 if leaves else 3600, at=copy)

        def weigh(fault, command, code, said, base):
            if credit(fault, code, said, base):
                found[fault["kind"]] = {"caught": True, "by": command, "why": ""}
            elif shown_by(fault, code, said):
                doubt[fault["kind"]] = (f"`{command}` fails as much with the fault taken out (the same code planted without it; it said: {ended(base[1])}): "
                                        "another gate is what fails, and this one is seen by hand, once")
            elif code != 0 and not leaves:
                doubt.setdefault(fault["kind"], f"the check failed with it, in words that name no fault of this kind (it ended: {machinery.last(said, 160)}): seen by hand, once")

        controls = [(fault, False) for fault in todo]
        with planted(copy, laid(controls), style):
            bases = {command: clean.shell(command, timeout=1800 if leaves else 3600, at=copy) for command in commands}
        never = set(leaves)
        if leaves:
            for kinds in ([fault["kind"] for fault in todo if fault["kind"] != "test"], ["test"]):
                round_ = [fault for fault in todo if fault["kind"] in kinds]
                if not round_:
                    continue
                twice = []      # a script that names two faults may fail on one and only print the other (a tool told to end with 0): each is run alone
                with planted(copy, laid([(fault, fault in round_) for fault in todo]), style):
                    for name, command in zip(leaves, commands):
                        if late():
                            break
                        code, said = clean.shell(command, timeout=1800, at=copy)
                        never -= {name} if code != 0 else set()
                        named = [fault for fault in round_ if found[fault["kind"]]["caught"] is None and shown_by(fault, code, said)]
                        for fault in named if len(named) == 1 else ():
                            weigh(fault, command, code, said, bases[command])
                        twice += [(fault, command) for fault in named] if len(named) > 1 else []
                        if all(found[fault["kind"]]["caught"] for fault in round_):
                            break
                for fault, command in twice:
                    if not found[fault["kind"]]["caught"]:
                        weigh(fault, command, *run(command, [(each, each is fault) for each in todo]), bases[command])
        else:
            for fault in todo:
                if late():
                    found[fault["kind"]]["why"] = "out of time"
                    continue
                code, said = run(check, [(each, each is fault) for each in todo])
                weigh(fault, check, code, said, bases[check])
        for fault in todo:
            each = found[fault["kind"]]
            if each["caught"] is None and fault["kind"] in doubt:
                each["why"] = doubt[fault["kind"]]
            elif each["caught"] is None and not each["why"]:
                found[fault["kind"]] = {"caught": None, "by": "", "why": "out of time"} if late() else {"caught": False, "by": "", "why": ""}
    record["found"] = found
    for fault in faults:
        each = found[fault["kind"]]
        print(f"- {fault['kind']} ({fault['what']}): " + (f"caught by `{each['by']}`" if each["caught"] else
              ("NOT CAUGHT: " + ("no script of the check fails on it in words that name it" if leaves else "the check passes with it in the code")
               + f". A gate that cannot fail holds nothing: {TO_DO[fault['kind']]}") if each["caught"] is False else
              f"not proved: {each['why']}"), file=out)
    if leaves and never:
        print(f"Scripts of the check no planted fault made fail: {', '.join(sorted(never))}. Faults of their kind (a secret, a workflow's, a format's, a journey's) are "
              "not planted here: each is seen to fail once by hand where it matters.", file=out)
    open_ = [kind for kind, each in found.items() if each["caught"] is False]
    if open_:
        print(f"Next: mend the check's settings so that each fails ({', '.join(open_)}), commit, and {own('gates', read)}; or, where the project means to have no "
              "such gate, say so with its reason: " + own("note", read, "chose", f'"gate {open_[0]}: WHAT"', '"WHY"'), file=out)
    machinery.write(records / GATED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


def gates_stale(build, kept, head):
    """Whether the gates must be proved again: never proved, or a file that may hold a gate changed since they were."""
    if not isinstance(kept, dict) or not kept.get("commit") or "found" not in kept:
        return True
    if kept["commit"] == head:
        return False
    code, said = build.git("diff", "--name-only", "--no-renames", kept["commit"], head)
    return code != 0 or any(SETTINGS.search(path) or path.rsplit("/", 1)[-1] in ("package.json", "pyproject.toml", "Makefile", "justfile") for path in said.splitlines())


GATE_WORDS = {"types": r"typ\w+", "lint": r"lint\w*", "unused": r"unused\w*", "duplicate": r"duplicat\w+", "no-test": r"no[- ]tests?|coverage", "test": r"(failing )?tests?"}


def gates_open(kept, notes):
    """The kinds of fault the check did not catch that no note gives a reason for. A note names a gate by its kind here or by the word a person
    would use for it (a real build, 2026-12-26: "gate duplication:" was written, refused for "gate duplicate:", and written again)."""
    said = lambda kind: any(each["kind"] == "chose" and re.match(rf"\s*gate\s+({GATE_WORDS.get(kind, re.escape(kind))})(?![\w.])", each["what"], re.I) for each in notes)      # noqa: E731
    return [kind for kind, each in ((kept or {}).get("found") or {}).items() if each.get("caught") is False and not said(kind)]


# --- holds ---------------------------------------------------------------------------------------------------------------------------

def naming(name):
    """How a test names a criterion: its name as the plan writes it, the space around a `/` as it comes."""
    return re.compile(r"(?<![\w.])" + r"\s*/\s*".join(re.escape(part.strip()) for part in name.split("/")) + r"(?![\w]|\.\d|\s*/\s*\w)")


def criteria(read):
    """Every criterion of the plan, one each: [{"name", "names": every name a test may give it, "homes"}]. The plan's rows are one an answer, and
    an answer may carry several criteria, drawn each under a name of its own (`GROUP / A7.8`): each of those is listed apart, so that a test
    naming the answer alone holds none of them. An answer's single criterion goes by its drawn name, its short form (`A7.8`) or the answer's own
    (`A7`); an answer the design gives a home, with no criterion of its own, goes by the answer's."""
    rows, _wrong = planned.rows(read)
    drawn = {}
    for line in planned.plan_.criteria(read)[1]:
        hit = re.search(r"\*\*(.+?)\*\*", line)
        answer = re.search(r"(?:^|/\s*)(\w+)\.\d+$", hit.group(1).strip()) if hit else None
        if answer:
            drawn.setdefault(answer.group(1), []).append(hit.group(1).strip())
    found = []
    for row in rows:
        own_ = drawn.get(row["name"], []) if row["from"] != "the slice" else []
        if len(own_) > 1:
            found += [{"name": name, "names": [name, name.split("/")[-1].strip()], "homes": row["homes"]} for name in own_]
        else:
            found.append({"name": own_[0] if own_ else row["name"], "homes": row["homes"],
                          "names": list(dict.fromkeys([*own_, *(each.split("/")[-1].strip() for each in own_), row["name"]]))})
    return found


def parts_table(records, build):
    """{a part of the design: the files written beside it that the worktree holds}, from the builder's own table."""
    found = {}
    path = pathlib.Path(records) / PARTS
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        hit = re.match(r"\s*[-*]\s*(\w+)\b[^:]*:\s*(.*)$", line)
        if hit:
            found[hit.group(1)] = [each for each in (word.strip().strip("`") for word in hit.group(2).split(",")) if each and (build.project / each).exists()]
    return found


PIECE = 14      # letters of a sentence's fixed words looked for in the tests: fewer stand in too many places to tell anything


def state_words(read):
    """{a state of this slice's screens: [the fixed words of each sentence it says]}, without the examples that stand in them; {} with no screens."""
    try:
        states = planned.screens.templates(planned.screens.load(read["folder"]))
    except Exception:   # noqa: BLE001 - a slice with no screens
        return {}
    found = {}
    for state, said in states.items():
        pieces = [max((piece.strip() for piece in re.split(r"\{[^{}]*\}", shape)), key=len) for _sentence, shape, _places in said]
        pieces = [piece for piece in dict.fromkeys(pieces) if len(piece) >= PIECE]
        if pieces:
            found[state] = pieces
    return found


def held(read, build, records, out):
    """What holds each criterion and each part, said on `out`: {"missing": [each thing with neither a test or code nor a note]}."""
    rows, notes = criteria(read), notes_of(records)
    tests = [path for path in planned.files(build) if planned.TESTS.search(path) and path.rsplit(".", 1)[-1].lower() in CODE
             and not path.startswith(machinery.BUILDING + "/")]
    texts = {path: machinery.text_of({"project": build.project}, path) or "" for path in tests}
    table, missing, apart = parts_table(records, build), [], []
    print(f"The criteria of the plan: {len(rows)}. Each with the test files that name it, and the parts that are its home.", file=out)
    for row in rows:
        by = [path for path, text in texts.items() if any(naming(name).search(text) for name in row["names"])]
        homes = ", ".join(f"{home} ({', '.join(table.get(home) or []) or 'no file written beside it yet'})" for home in row["homes"]) or "no home in the design"
        if any(said_in_notes(notes, name, ("not-built",)) for name in row["names"]):
            apart.append(row["name"])
        elif not by:
            missing.append(row["name"])
        print(f"- {row['name']}: " + (", ".join(by) if by else ("noted as not built" if row["name"] in apart else "NO TEST NAMES IT")) + f"; built in {homes}", file=out)
    parts = planned.parts(read)
    print(f"\nThe parts of the design: {len(parts)}.", file=out)
    for part, title in parts.items():
        files = table.get(part) or []
        if said_in_notes(notes, part, ("not-built",)):
            apart.append(part)
        elif not files:
            missing.append(part)
        print(f"- {part} ({title}): " + (", ".join(files) if files else ("noted as not built" if part in apart else "NO CODE IS WRITTEN BESIDE IT")), file=out)
    # An audit, 2026-12-31: a later slice rewrote a page and a message an earlier slice's state showed was no longer reached; the words were
    # still in the code, no test read them on the screen, and every check passed. In that product 105 of 190 sentences were read by no test.
    words, unread = state_words(read), []
    if words:
        print(f"\nThe states of the slice's screens: {len(words)}. Each with the test files that read what it says.", file=out)
    for state, pieces in words.items():
        by = [path for path, text in texts.items() if any(piece in text for piece in pieces)]
        noted = said_in_notes(notes, state, ("not-built", "chose"))
        if not by and not noted:
            unread.append(state)
        print(f"- {state}: " + (", ".join(by) if by else "noted" if noted else f"NO TEST READS ITS WORDS (\"{pieces[0][:80]}\")"), file=out)
    if unread:
        print("A state is held by a test that makes its own cause happen (its `Enters by:`) and reads its words on the page, written in the test as the "
              "screen says them and not taken from the product's code: a later change that stops the page reaching the state then fails a test. One "
              "not built, or shown in another way, is said: " + own("note", read, "chose", '"STATE: what holds it"', '"WHY"'), file=out)
    print(f"\nHeld: {len(rows) + len(parts) - len(missing) - len(apart)}. Noted as not built: {len(apart)}. With neither: {len(missing)}"
          + (f" ({', '.join(missing)})." if missing else "."), file=out)
    print("This lists what names what, and cannot see whether a test would fail: a criterion is held only by a test that fails when its behaviour is wrong. "
          "Settings written as data that nothing applies hold none: such a criterion is noted `not-built`, with what would apply it.", file=out)
    if missing:
        print(f"Next: a criterion is named by its test as it is named above (in the test's name or a comment beside it; `A7.8` is enough for `GROUP / A7.8`); a part's files are written beside it in "
              f"{(records / PARTS).as_posix()}; and what is not built is said: {own('note', read, 'not-built', 'NAME', 'WHY')}", file=out)
    return {"missing": missing, "not built": apart, "unread": unread}


# --- mutation ------------------------------------------------------------------------------------------------------------------------

def mutation_command(read, records):
    """(the project's own mutation command, where its report is written from the project's folder): the two lines the builder wrote in the
    records, else the stack's `mutation` command where it names one. ('', ...) where there is none."""
    path = pathlib.Path(records) / MUTATION
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()] if path.is_file() else []
    return (lines[0] if lines else planned.command_of(read, "mutation")), (lines[1] if len(lines) > 1 else REPORT)


def remembers(command):
    """Whether this is a mutation tool that can take the results of an earlier run and run again only the breaks whose code or tests changed
    since (StrykerJS, by its `--incremental`), and the command does not already say how."""
    return bool(STRYKER.search(command)) and not re.search(r"\bdotnet\b|--(incremental|force|mutate)\b", command)


def measured_earlier(read, records):
    """The newest record of each break's result that this project's builds hold: this build's own, else one kept when an earlier slice's build
    was closed. The tool's own record first (`INCREMENTAL`), else its whole report, which has the same form. None where there is none."""
    slices = pathlib.Path(read["folder"]).resolve().parent
    kept = [pathlib.Path(records), *(allow.build_folder(allow.data_folder(), each) / KEPT for each in (sorted(slices.iterdir()) if slices.is_dir() else []) if each.is_dir())]
    found = [path for folder in kept for path in (folder / INCREMENTAL, folder / REPORT_KEPT) if path.is_file()]
    own_ = [path for path in found if path.parent == pathlib.Path(records)]
    return (own_ or sorted(found, key=lambda path: (path.stat().st_mtime, path.name == INCREMENTAL), reverse=True) or [None])[0]


def sizes(build, read):
    """(the lines of the tests, the lines of the product's code): lines that are not blank, of the files of code the worktree holds."""
    counted = [0, 0]
    for path in planned.files(build):
        if path.rsplit(".", 1)[-1].lower() in CODE and not planned.no_code(read, path):
            text = machinery.text_of({"project": build.project}, path) or ""
            counted[0 if planned.TESTS.search(path) else 1] += sum(1 for line in text.splitlines() if line.strip())
    return counted[0], counted[1]


def placed_in(path, roots):
    """A file's path as the tool's report names it, from the project's folder: its report may name it from the folder it ran in."""
    path = str(path).replace("\\", "/")
    for root in roots:
        root = str(root).replace("\\", "/").rstrip("/")
        if root and path.lower().startswith(root.lower() + "/"):
            return path[len(root) + 1:]
    return path[2:] if path.startswith("./") else path


def report_read(held, roots=()):
    """What a mutation tool's report says, in the form the mutation testing tools share (StrykerJS, Stryker.NET, Stryker4s, Infection): the
    count of each way a break ended, the breaks no test noticed by file, and the tests that notice nothing another test does not, where the
    report tells tests apart and was run with every test on every break. None where it is no such report."""
    files = held.get("files") if isinstance(held, dict) else None
    if not isinstance(files, dict):
        return None
    roots = [held.get("projectRoot") or "", *roots]
    counted, open_, mutants = collections.Counter(), {}, []
    for path, file in files.items():
        for mutant in (file or {}).get("mutants") or []:
            ended = str(mutant.get("status", ""))
            counted[ended] += 1
            mutants.append(mutant)
            if ended in ("Survived", "NoCoverage"):
                line = ((mutant.get("location") or {}).get("start") or {}).get("line", 0)
                open_.setdefault(placed_in(path, roots), []).append({"line": line, "mutator": str(mutant.get("mutatorName", "")), "ran": ended == "Survived"})
    noticed = counted["Killed"] + counted["Timeout"]
    valid = noticed + counted["Survived"] + counted["NoCoverage"]
    found = {"mutants": valid, "killed": counted["Killed"], "timed out": counted["Timeout"], "survived": counted["Survived"], "no coverage": counted["NoCoverage"],
             "left out": sum(counted.values()) - valid, "score": noticed / valid if valid else None, "files": sorted(placed_in(path, roots) for path in files),
             "survivors": {path: sorted(each, key=lambda one: one["line"]) for path, each in sorted(open_.items())}}
    tests = {str(test.get("id")): (placed_in(path, roots), str(test.get("name", ""))) for path, file in (held.get("testFiles") or {}).items()
             for test in (file or {}).get("tests") or []}
    kills = [[str(each) for each in mutant.get("killedBy") or []] for mutant in mutants]
    every = bool((held.get("config") or {}).get("disableBail")) or any(len(each) > 1 for each in kills)
    if len(tests) < 2 or not any(kills):
        found["repeats"], found["why not"] = None, "the report does not say which test noticed which break: the tool ran the tests as one, or does not tell them apart"
    elif not every:
        found["repeats"], found["why not"] = None, ("each break names only the first test that noticed it: the tool stopped there. Run with every test on every "
                                                    "break, it names them all (StrykerJS: `disableBail`)")
    else:
        ran = {str(each) for mutant in mutants for each in [*(mutant.get("coveredBy") or []), *(mutant.get("killedBy") or [])]}
        alone = {each[0] for each in kills if len(each) == 1}
        found["repeats"] = sorted([*tests[test]] for test in tests if test in ran and test not in alone)
        found["not judged"] = sum(1 for test in tests if test not in ran)
    # Which test file noticed each break: every one that did where every test ran on every break, else the first, where the tool stopped.
    by_file = collections.Counter(path for each in kills for path in {tests[test][0] for test in each if test in tests} if path)
    found["noticed by"], found["first only"] = dict(sorted(by_file.items(), key=lambda one: (-one[1], one[0]))), not every
    return found


def not_broken(read, build, base, broken):
    """{a file of the product's code the build added or changed that the tool's run broke nothing in: its lines that are not blank}."""
    code, said = build.git("diff", "--name-only", "--no-renames", "--diff-filter=AM", base, "HEAD") if base else (1, "")
    left = sorted(path for path in (said.splitlines() if code == 0 else [])
                  if path.rsplit(".", 1)[-1].lower() in planned.CODE_KINDS and not planned.TESTS.search(path) and not SETTINGS.search(path)
                  and not planned.no_code(read, path) and not path.startswith(machinery.BUILDING + "/") and path not in broken)
    return {path: sum(1 for line in (machinery.text_of({"project": build.project}, path) or "").splitlines() if line.strip()) for path in left}


TURNS = pathlib.Path(os.environ.get("KD_TURNS_HOME") or pathlib.Path.home() / ".kd-dev-team") / "mutation-turns"
AT_ONCE, TURN_PAUSE = 1, 15         # mutation runs going at once on this machine; seconds between two looks at the line


@contextlib.contextmanager
def turn(read, out, folder=None):
    """This run's turn among the mutation runs of every project on this machine (the owner, 2027-01-02: several projects measured at once, each
    tool taking every processor, and all of them stalled). A run takes a ticket, waits while `AT_ONCE` runs older than it are going, and gives
    the ticket back when it ends; the ticket of a run that is no longer going is thrown away by whoever looks next."""
    folder = pathlib.Path(folder or TURNS)
    folder.mkdir(parents=True, exist_ok=True)
    mine = folder / f"{time.time_ns():020d}-{os.getpid()}.json"
    machinery.write(mine, json.dumps({"pid": os.getpid(), "project": pathlib.Path(read["project"]).name, "slice": read["folder"].name,
                                      "since": time.strftime("%H:%M")}) + "\n")
    began, told = time.monotonic(), False
    try:
        while True:
            ahead = []
            for ticket in sorted(folder.glob("*.json")):
                if ticket == mine:
                    break
                held_ = load_json(ticket) or {}
                if isinstance(held_.get("pid"), int) and machinery.alive(held_["pid"]):
                    ahead.append(held_)
                else:
                    ticket.unlink(missing_ok=True)
            if len(ahead) < AT_ONCE:
                break
            if not told:
                first = ahead[0]
                print(f"A mutation run is going on this machine already ({first.get('project')}, {first.get('slice')}, since {first.get('since')})"
                      + (f", and {len(ahead) - 1} more wait before this one" if len(ahead) > 1 else "") + ": this one waits its turn, since two at once "
                      "take longer than one after the other. Nothing is to be done: it starts by itself.", file=out, flush=True)
                told = True
            time.sleep(TURN_PAUSE)
        if told:
            print(f"Its turn came after {(time.monotonic() - began) / 60:.0f} minutes of waiting, which are not counted in the run's own time.", file=out, flush=True)
        yield
    finally:
        mine.unlink(missing_ok=True)


def mutated(read, build, records, out):
    """The project's own mutation command run on a clean copy of the head, and its report read, said on `out` and kept: {"commit", "measured", ...}."""
    head, base = head_of(build), base_of(read, build)
    tests_, product = sizes(build, read)
    ratio = f"Test lines for each line of the product's code: {tests_ / product:.2f} ({tests_} to {product}). About the same is usual; half as much again is a sign to look for repeats." if product else ""
    command, report = mutation_command(read, records)

    def unmeasured(why, next_):
        print(f"Not measured: {why}. Next: {next_}", file=out)
        if ratio:
            print(ratio, file=out)
        return {"commit": head, "measured": False, "why": why}

    if not command:
        return unmeasured("the project has no mutation command", "set up the mutation tool on the files that hold rules: the one the plan's stack names, and where "
                          "it names none, the established one for the language, which is the builder's to add (it only checks the code and never ships in the "
                          f"product) and to note as `chose`. Then write in {(records / MUTATION).as_posix()} its command on the first line and on the second the "
                          f"path of the report it writes (JSON, in the form the mutation testing tools share; `{REPORT}` where the line is left out), and "
                          f"{own('mutation', read)}. Where the language has no established tool, this stays not measured: nothing stands in for one")
    if pathlib.PurePosixPath(report.replace("\\", "/")).is_absolute() or ".." in pathlib.PurePosixPath(report.replace("\\", "/")).parts or re.match(r"[A-Za-z]:", report):
        return unmeasured(f"the report's path (`{report}`) is not one inside the project", f"write it from the project's folder, on the second line of {(records / MUTATION).as_posix()}")
    install = planned.command_of(read, "install")
    clean = bare(build)
    with machinery.clean_copy(build, head, out) as copy:
        if install and clean.shell(install, timeout=1800, at=copy)[0] != 0:
            return unmeasured(f"the install (`{install}`) failed on a clean copy", own("check", read))
        written = copy / report
        if written.is_file():
            written.unlink()        # a report the commit holds is no report of this run
        earlier, asked = (measured_earlier(read, records) if remembers(command) else None), command
        if remembers(command):
            # The time of a run follows what the build changed, not the size of the project: the tool is handed its results of the last
            # run and runs again only the breaks whose code or tests changed since; its report is still of the whole project.
            asked = f"{command} --incremental --incrementalFile {REMEMBERED}"
            (copy / REMEMBERED).parent.mkdir(parents=True, exist_ok=True)
            if earlier:
                shutil.copyfile(earlier, copy / REMEMBERED)
        print(f"`{asked}` on a clean copy of {head[:7]}, with a bare environment. "
              + ("Only the breaks whose code or tests changed since the last measure are run again, the rest are taken from it: the report is of the whole project all the same."
                 if earlier else "No earlier measure of this project is kept on this machine, so every break is run this once: later runs take from this one what did not change."
                 if asked != command else "It takes as long as the tool does."), file=out, flush=True)
        with turn(read, out):
            began = time.monotonic()
            code, said = clean.shell(asked, timeout=HOURS, at=copy)
            minutes = (time.monotonic() - began) / 60
        held_ = load_json(written)
        if (copy / REMEMBERED).is_file() and held_:
            shutil.copyfile(copy / REMEMBERED, records / INCREMENTAL)
        taken = [line.strip() for line in said.splitlines() if re.search(r"\breused\b", line)]
        found = report_read(held_, [copy.as_posix(), str(copy)])
        if found is None or not found["mutants"]:
            return unmeasured(f"`{asked}` ended with {code} after {minutes:.1f} minutes and " + ("its report holds no break that ran" if found else f"left no report this script reads at `{report}`")
                              + f" ({machinery.last(said, 300)})", f"run it in the worktree to see why; its report is JSON in the form the mutation testing tools share. Then {own('mutation', read)}")
        machinery.write(records / REPORT_KEPT, json.dumps(held_, ensure_ascii=False) + "\n")
    print(f"Breaks made: {found['mutants']}. Noticed by a test: {found['killed'] + found['timed out']}" + (f" ({found['timed out']} of them by a test that ran out of time)" if found["timed out"] else "")
          + f". Run by a test and not noticed: {found['survived']}. On a line no test runs: {found['no coverage']}. Score: {found['score']:.1%}. It took {minutes:.1f} minutes."
          + (f" ({found['left out']} more could not be built or run, or are left out by the tool's own settings.)" if found["left out"] else ""), file=out)
    if taken:
        print(f"The tool on what it took from the earlier measure: {taken[-1][:300]}", file=out)
    if found["mutants"]:
        print(f"Caught outright, by a test that failed: {found['killed']} ({found['killed'] / found['mutants']:.1%})."
              + (f" Only by running out of time: {found['timed out']} ({found['timed out'] / found['mutants']:.1%}). A break that only runs out of time was "
                 "caught by a slow test or a hang, not by a test that says what is wrong: a rule is proved by a test that calls it directly."
                 if found["timed out"] else ""), file=out)
    if found["noticed by"]:
        print("Breaks noticed, by the test file that noticed them" + (" first (the tool stopped at the first test that failed)" if found["first only"] else "") + ": "
              + "; ".join(f"{path} {count}" for path, count in found["noticed by"].items())
              + ". A rule noticed only through the running product is one no direct test holds.", file=out)
    else:
        print("Breaks noticed, by the test file that noticed them: not in this report (it does not tell the tests apart). Where the tool has a runner for the project's test tool, it tells "
              "them apart and runs on each break only the tests that reach it: a run is then many times shorter than with its runner of any command.", file=out)
    for path, each in found["survivors"].items():
        shown = "; ".join(f"{one['line']} {one['mutator']}" + ("" if one["ran"] else " (no test runs it)") for one in each[:SHOWN])
        print(f"- {path} ({len(each)}): {shown}" + (f"; and {len(each) - SHOWN} more" if len(each) > SHOWN else ""), file=out)
    if found["survivors"]:
        print(f"Each is a question about the tests, taken a file at a time: a rule no test holds gets its one test; what no person could observe is left, and "
              f"said in a sentence for its file. The tool's whole report: {(records / REPORT_KEPT).as_posix()}", file=out)
    repeats = found["repeats"]
    if repeats is None:
        print(f"Tests that notice nothing another test does not: not in this report ({found['why not']}).", file=out)
    else:
        print(f"Tests that notice nothing another test does not: {len(repeats)}" + (f" ({found['not judged']} more ran no line that was broken, and are not judged)" if found.get("not judged") else "") + ".", file=out)
        by_file = {}
        for path, name in repeats:
            by_file.setdefault(path, []).append(name)
        for path, names in by_file.items():
            print(f"- {path} ({len(names)}): " + "; ".join(f'"{name}"' for name in names[:SHOWN]) + (f"; and {len(names) - SHOWN} more" if len(names) > SHOWN else ""), file=out)
        if repeats:
            print("Each is deleted or folded into the test it repeats, unless it is a criterion's one test through the product.", file=out)
    left = not_broken(read, build, base, set(found["files"]))
    if left:
        print(f"Files of the product's code the build added or changed that this run broke nothing in: {len(left)}, {sum(left.values())} lines "
              f"({', '.join(f'{path} {lines}' for path, lines in left.items())}). A file that holds a rule belongs in the run: it is added to the tool's own "
              "list. A page, a style or wiring is rightly left out, held by the journeys and the screens.", file=out)
    if ratio:
        print(ratio, file=out)
    record = {"commit": head, "measured": True, "command": command, "report": report, **{key: found[key] for key in ("mutants", "killed", "timed out", "survived", "no coverage", "left out", "score", "survivors")},
              "noticed by": found["noticed by"], "repeats": repeats, "not broken": sorted(left), "not broken lines": sum(left.values()), "test lines": tests_, "product lines": product, "minutes": round(minutes, 1), "at": machinery.now()}
    machinery.write(records / MUTATED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


# --- screens -------------------------------------------------------------------------------------------------------------------------

def approved(read):
    """{a state of a screen: its approved page}, as the plan's screens name them."""
    screened = read["readiness"]["screened"]
    found = {}
    for block in screened["blocks"]:
        page = (block.get("fields", {}).get("Mockup") or [""])[0].strip("` ")
        if block.get("letter") == "S" and page and (pathlib.Path(screened["pages"]) / page).is_file():
            found[block["name"]] = pathlib.Path(screened["pages"]) / page
    return found


def playwright_of(build):
    """The project's own Playwright, as its package manager laid it in the worktree, or None."""
    for name in (("playwright.cmd", "playwright") if os.name == "nt" else ("playwright",)):
        tool = build.project / "node_modules" / ".bin" / name
        if tool.is_file():
            return tool
    return None


ENGINES = ("chromium", "firefox", "webkit")      # the browser engines Playwright brings, as its install command and its `--browser` name them


def engines_of(read):
    """The engines the plan names, in its order: those the stack's `- browser:` command installs; chromium alone where it names none."""
    found = []
    for word in re.findall(r"[a-z]+", (planned.command_of(read, "browser") or "").lower()):
        if word in ENGINES and word not in found:
            found.append(word)
    return found or [ENGINES[0]]


def shot_by(tool, page, into, across=WIDTH, engine=None):
    """The words that have Playwright draw a page `across` wide, the whole page long (`playwright screenshot`, 1.66: it has a size for the
    window and none for the text, so twice the size is half the width, which is what a browser at 200% gives a page), in `engine` where that
    is not the one it draws in unasked."""
    return [str(tool), "screenshot", *(["--browser", engine] if engine and engine != ENGINES[0] else []), "--viewport-size",
            f"{across},{HEIGHT * across // WIDTH}", "--full-page", page, str(into)]


def drawn_page(build, page, into, across=WIDTH, engine=None):
    """One saved page drawn `across` wide and its picture written to `into`: (whether it was, the last words, what drew it). The project's own
    Playwright where it has one, in `engine`; else this machine's browser, which draws WIDTH across or as near as its window goes, no other
    width, and in its own engine alone."""
    tool = playwright_of(build)
    if tool is None:
        if engine and engine != ENGINES[0]:
            return False, "this needs the project's own Playwright", "this machine's browser"
        return (*(machinery.capture(page, into) if across == WIDTH else (False, "this needs the project's own Playwright")), "this machine's browser")
    code, said = build.here(shot_by(tool, pathlib.Path(page).resolve().as_uri(), into, across, engine), timeout=180)
    return code == 0 and pathlib.Path(into).is_file(), machinery.last(said), "the project's Playwright"


def pixels(path, most=None):
    """(width, height, the pixels as bytes, four a pixel) of a PNG of eight bits a channel, not interlaced, as a browser writes one. With
    `most`, only its first `most` rows are read, and the height given is theirs: a whole page may be twenty screens long."""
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
    step, out, before = width * channels, bytearray(), bytearray(width * channels)
    if most is not None and most < height:
        height = max(0, most)
        raw = zlib.decompressobj().decompress(packed, height * (step + 1))
    else:
        raw = zlib.decompress(packed)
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


def picture(width, height, rows):
    """A PNG of these pixels (four bytes a pixel, row after row)."""
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    lines = b"".join(b"\0" + rows[row * width * 4:(row + 1) * width * 4] for row in range(height))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(lines, 6))
            + chunk(b"IEND", b""))


def beside(left, right, into):
    """One picture of two: the first ROWS rows of `left` and of `right` side by side, a grey band between them, white under the shorter.
    (how wide each is, how long each is in all)."""
    (one_wide, one_long, one), (other_wide, other_long, other) = pixels(left, ROWS), pixels(right, ROWS)
    long = max(one_long, other_long)
    band, rows = b"\x80\x80\x80\xff" * GAP, bytearray()
    for row in range(long):
        rows += one[row * one_wide * 4:(row + 1) * one_wide * 4] if row < one_long else b"\xff" * (one_wide * 4)
        rows += band
        rows += other[row * other_wide * 4:(row + 1) * other_wide * 4] if row < other_long else b"\xff" * (other_wide * 4)
    pathlib.Path(into).write_bytes(picture(one_wide + GAP + other_wide, long, bytes(rows)))
    return (one_wide, other_wide), (length_of(left), length_of(right))


def width_of(path):
    """How many pixels across a PNG is, by its header."""
    head = pathlib.Path(path).read_bytes()[:24]
    return struct.unpack(">I", head[16:20])[0] if head[:8] == b"\x89PNG\r\n\x1a\n" else 0


def length_of(path):
    """How many rows a PNG has, by its header."""
    head = pathlib.Path(path).read_bytes()[:24]
    return struct.unpack(">I", head[20:24])[0] if head[:8] == b"\x89PNG\r\n\x1a\n" else 0


NOT_IN = "not saved"        # after `in ENGINE: `, of a state with no picture taken in that engine


def engines_lacking(states):
    """{an engine: the states with no picture taken in it}, read from what `screened` keeps of each state."""
    found = {}
    for state, stands in states.items():
        for engine in re.findall(rf"; in ([a-z]+): {NOT_IN}", stands):
            found.setdefault(engine, []).append(state)
    return found


def screened(read, build, records, out):
    """Each state's saved screen set beside its approved page in one picture, and a second with both at twice the size, said on `out` and kept:
    {"commit", "measured", "states": {state: what stands}}. Nothing is counted: a page of an example's words and the product's page of real
    ones never match by their pixels (a real build, 2026-12-24: ten of ten "differed", by 10 to 32%), and the builder looks at each picture."""
    head, pages, notes = head_of(build), approved(read), notes_of(records)
    if not planned.has_screens(read) or not pages:
        print("The slice has no screen with an approved page: nothing to look at.", file=out)
        return {"commit": head, "measured": True, "states": {}}
    saved, drawn, half = records / SAVED_SCREENS, records / SAVED_SCREENS / "compared", WIDTH // 2
    drawn.mkdir(parents=True, exist_ok=True)
    states, by, tool = {}, "", playwright_of(build)
    first, *others = engines_of(read)

    def pair(state, page, ours, across, mark, engine=None):
        """The approved page and ours drawn `across` wide where they are not pictures yet, and the two set side by side: what stands."""
        nonlocal by
        theirs = drawn / f"{state}-approved{mark}.png"
        ok, said, by_ = drawn_page(build, page, theirs, across, engine)
        by = by or by_
        if ok and ours.suffix == ".html":
            ok, said, _by = drawn_page(build, ours, drawn / f"{state}-built{mark}.png", across, engine)
            ours = drawn / f"{state}-built{mark}.png"
        if not ok:
            return f"not measured: {said}"
        try:
            (one_wide, other_wide), (one_long, other_long) = beside(theirs, ours, drawn / f"{state}{mark}.png")
        except (OSError, ValueError, zlib.error, struct.error) as error:
            return f"not measured: a picture could not be read ({error})"
        more = []
        if one_wide != across:
            more.append(f"{by_} drew the approved page {one_wide} across and not {across}")
        if other_wide != across:
            more.append(f"yours is {other_wide} across and not {across} (save the whole page {across} across, at scale 1)")
        if max(one_long, other_long) > ROWS:
            more.append(f"the first {ROWS} rows of each; the approved page is {one_long} long and yours {other_long}, whole at {theirs.as_posix()} and {ours.as_posix()}")
        return (drawn / f"{state}{mark}.png").as_posix() + (f" ({'; '.join(more)})" if more else "")

    for state, page in pages.items():
        ours = next((saved / f"{state}{ending}" for ending in (".png", ".html") if (saved / f"{state}{ending}").is_file()), None)
        if ours is None:
            states[state] = "noted" if said_in_notes(notes, state) else "not saved"
            continue
        states[state] = pair(state, page, ours, WIDTH, "")
        if states[state].startswith("not measured"):
            continue
        twice = ours if ours.suffix == ".html" else saved / f"{state}{TWICE}.png"
        if tool is None:
            states[state] += "; at twice the size: not drawn, which needs the project's own Playwright"
        elif not twice.is_file():
            states[state] += f"; at twice the size: not saved ({twice.name}, the whole page {half} across)"
        else:
            states[state] += "; at twice the size: " + pair(state, page, twice, half, TWICE)
        near = sorted(path for path in saved.glob(f"{state}{CLOSE}*.png") if path.stem == state + CLOSE or path.stem.startswith(state + CLOSE + "-"))
        far = [f"{path.name} is {width_of(path)} across, no closer than the page: a close picture is {WIDTH * 2} across or more" for path in near if width_of(path) < WIDTH * 2]
        states[state] += "; close: " + ("; ".join(far) if far else ", ".join(path.as_posix() for path in near) if near else "none saved")
        for engine in others:       # one fault was drawn in one engine alone, six slices long (an audit, 2026-12-29): each engine the stack names is looked at
            theirs = ours if ours.suffix == ".html" else saved / f"{state}-{engine}.png"
            states[state] += f"; in {engine}: " + (f"{NOT_IN} ({theirs.name}, the whole page {WIDTH} across, taken in {engine})" if not theirs.is_file()
                                                   else pair(state, page, theirs, WIDTH, f"-{engine}", engine))
    print(f"The states of a screen with an approved page: {len(pages)}. In each picture the approved page is on the left and yours on the right, {WIDTH} across"
          + (f", drawn by {by}" if by else "") + (f", in {first}" if tool else "") + ". Nothing is counted: an example's words and the real ones never match.", file=out)
    if others:
        print(f"The stack's browser line names {', '.join([first, *others])}: after `in ENGINE:` is the same state in that engine, the approved page drawn in "
              f"it too. A state's picture with no engine in its name is taken in {first}; a close picture taken in another carries the engine in its "
              f"name (STATE{CLOSE}-{others[0]}.png).", file=out)
    for state, stands in states.items():
        print(f"- {state} ({pages[state].name}): {stands}", file=out)
    if any(stands not in ("noted", "not saved") and not stands.startswith("not measured") for stands in states.values()):
        print(f"Look at each picture, and at the one at twice the size ({half} across, as a browser at 200% shows the page). What to look for: a part missing or "
              "one too many, a colour, a size, a space, a word broken across two lines, a mark hidden or run through. An example's own words and figures "
              "differ rightly. What differs is mended, or said with its reason: " + own("note", read, "chose", '"STATE: what differs"', '"WHY"'), file=out)
        print(f"In a picture of the whole page a letter is a few pixels, and the one at twice the size shows it no larger: small type, a mark above or beside a "
              "letter, and whatever is laid over or under text (a shade, a line, a badge) cannot be judged there. For each state that has any of these, save "
              f"one window of the page where they are at twice the pixel density or more, {WIDTH * 2} across, as {(saved / f'STATE{CLOSE}.png').as_posix()} "
              f"(more of one state: STATE{CLOSE}-NAME.png; with Playwright, a page opened with `deviceScaleFactor: 2` and `viewport: {{width: {WIDTH}, height: {HEIGHT}}}`, "
              "scrolled to the place), and look at each: a mark that looks cut, covered or touched in it is a fault, and is looked for in every place of its kind.", file=out)
    if pages:
        # Two audits, 29 and 31 December 2026: "twice the text size" was proved by a window half as wide, or by a style that raised a title from
        # 30 px to 44; with the browser's own text really doubled, 15 of 43 pages of one product and the main list of the other ran sideways.
        print(f"The picture at twice the size is the page at 200% zoom. The browser's own text set twice as large is another thing, which no picture here "
              "shows: the page stays as wide and every letter doubles. A journey holds it in a browser started with its default text size doubled "
              "(Chromium: the argument `--blink-settings=defaultFontSize=32,defaultFixedFontSize=26`, given where the journeys start the browser), on each "
              "screen of the slice: nothing runs past the window's edge, no field cuts its value, and each piece of text is larger than without it.", file=out)
    if tool is None:
        print(f"With Playwright among the project's own tools the pages are drawn at {WIDTH} whatever the machine's browser allows, and at twice the size; "
              "until then each screen is also looked at in a browser at 200%, and that is said in the pull request's text.", file=out)
    for engine in others:
        lacking = [state for state, stands in states.items() if f"; in {engine}: {NOT_IN}" in stands]
        if lacking:
            how = (f" (`{' '.join(shot_by(tool.relative_to(build.project).as_posix(), 'ADDRESS', f'STATE-{engine}.png', WIDTH, engine))}`)" if tool else "")
            print(f"Next: save each of {', '.join(lacking)} as the product shows it in {engine}, {(saved / f'STATE-{engine}.png').as_posix()}{how}, then "
                  f"{own('screens', read)}", file=out)
    unsaved = [state for state, stands in states.items() if stands == "not saved"]
    if unsaved:
        how = (f"`{' '.join(shot_by(tool.relative_to(build.project).as_posix(), 'ADDRESS', 'STATE.png'))}`, and at twice the size "
               f"`{' '.join(shot_by(tool.relative_to(build.project).as_posix(), 'ADDRESS', f'STATE{TWICE}.png', half))}`" if tool
               else f"the whole page {WIDTH} across, at scale 1")
        print(f"Next: save each of {', '.join(unsaved)} as the product shows it, {(saved / 'STATE.png').as_posix()} ({how}) or "
              f"STATE.html, then {own('screens', read)}; a state not built is said: {own('note', read, 'not-built', 'STATE', 'WHY')}", file=out)
    record = {"commit": head, "measured": not any(stands.startswith("not measured") for stands in states.values()), "states": states, "by": by, "at": machinery.now()}
    machinery.write(records / SCREENED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


# --- ready ---------------------------------------------------------------------------------------------------------------------------

def measured_before(build, mutation, head):
    """The files changed since the commit this build's mutation was measured on ([] on the head itself), or None where there is no measure
    of a commit this head stands on."""
    if not mutation or not mutation.get("measured") or "mutants" not in mutation or not mutation.get("commit"):
        return None
    if mutation["commit"] == head:
        return []
    if build.git("merge-base", "--is-ancestor", mutation["commit"], head)[0] != 0:
        return None
    code, said = build.git("diff", "--name-only", mutation["commit"], head)
    return [line for line in said.splitlines() if line.strip()] if code == 0 else None


def ready(read, build, records, out):
    """The checks once more for the head commit, yes or no, kept with the commit. The mutation is measured here only where this build has no
    measure of it yet: one taken on an earlier commit of the build is said with its commit and what changed since, and measured again by the
    builder where that matters (a real build, 2026-12-25: two runs of 28 minutes inside `ready`, after mends of a few lines). The gates are
    proved again only where a file that may hold one changed."""
    head, why = head_of(build), []
    print("== check", file=out)
    check = checked(read, build, out, records)
    print("\n== gates", file=out)
    gates = load_json(records / GATED)
    if not check["passed"]:
        print("Not proved now: the check fails, and a gate is seen to fail on a planted fault only where the check passes without one.", file=out)
    elif gates_stale(build, gates, head):
        gates = gated(read, build, records, out)
    else:
        print(f"Proved on {gates['commit'][:7]}, and no file that may hold a gate changed since: "
              + ("; ".join(f"{kind} {'caught' if each['caught'] else 'NOT CAUGHT' if each['caught'] is False else 'not proved'}" for kind, each in gates["found"].items())
                 or "not proved for this language") + ".", file=out)
    print("\n== holds", file=out)
    holds_ = held(read, build, records, out)
    print("\n== mutation", file=out)
    mutation = load_json(records / MUTATED)
    since = measured_before(build, mutation, head)
    if since is None:
        mutation = mutated(read, build, records, out)
    else:
        print((f"Measured on {mutation['commit'][:7]}, {len(since)} files changed since ({sum(1 for path in since if planned.TESTS.search(path))} of them tests)" if since
               else "Measured on this commit already") + f": {mutation['survived'] + mutation['no coverage']} of {mutation['mutants']} breaks no test noticed, score "
              f"{mutation['score']:.1%}." + (f" It is not measured again here, and the pull request's text says its figures are of {mutation['commit'][:7]}. Where a file "
                                             f"that holds a rule changed since, measure again: {own('mutation', read)}" if since else ""), file=out)
    print("\n== screens", file=out)
    screens = screened(read, build, records, out)
    up, why_up = (plan_ground(read) or {}).get("up"), ""
    if up == "before the merge":
        # The product put up and tried at its address before the merge (decision 162): a real product was never put up, its deploy asked whole at the end.
        print("\n== put up", file=out)
        where = machinery.relative(read, read["planning"]) + "/" + ground_file.FILE
        runs = [run for run in ground_file.smoked(allow.data_folder(), read["folder"]) if smoke_holds(build, run, head, where)]
        noted = said_in_notes(notes_of(records), PUT_UP, ("not-built",))
        print(f"The smoke test passed at {runs[-1]['address']} of {runs[-1]['commit'][:7]}." if runs else
              "A `not-built` note says why it is not put up." if noted else
              f"Not tried at its address of this commit: {own('smoke', read)}", file=out)
        if not runs and not noted:
            why_up = (f"the product is not put up and tried at its address: no smoke test passed of this commit ({own('smoke', read)}), and no `not-built` "
                      f"note says `{PUT_UP}: ...` with why")
    loose = not_committed(build)
    if loose:
        why.append(f"{len(loose)} files are in no commit (the first: {loose[0]})")
    if not check["passed"]:
        why.append("the check fails on a clean copy")
    if holds_["missing"]:
        why.append(f"{len(holds_['missing'])} criteria or parts have neither a test or code nor a note")
    if holds_.get("unread"):
        why.append(f"{len(holds_['unread'])} states of the screens have no test that reads their words, and no note ({', '.join(holds_['unread'][:8])})")
    # A break no test noticed never holds it: each is the builder's to weigh in the one round of mending. Only a claim not backed does: a
    # mutation command the project has, and no report of this build from it.
    if not mutation.get("measured") and mutation_command(read, records)[0]:
        why.append(f"the project's mutation command gave no report of this build ({mutation.get('why', '')})")
    unproved = gates_open(gates, notes_of(records)) if check["passed"] else []
    if unproved:
        why.append(f"{len(unproved)} gates of the check cannot fail and no note says why ({', '.join(unproved)})")
    unsaved = [state for state, stands in screens["states"].items() if stands == "not saved"]
    if unsaved:
        why.append(f"{len(unsaved)} states of a screen were not saved ({', '.join(unsaved)})")
    for engine, lacking in engines_lacking(screens["states"]).items():
        why.append(f"{len(lacking)} states of a screen have no picture taken in {engine}, which the stack's browser line names ({', '.join(lacking)})")
    if why_up:
        why.append(why_up)
    machinery.write(records / READY, json.dumps({"commit": head, "yes": not why, "why": why, "at": machinery.now()}, indent=2, ensure_ascii=False) + "\n")
    print("\n== ready", file=out)
    if why:
        print(f"No, of {head[:7]}: " + "; ".join(why) + f". Next: mend each, commit, and {own('ready', read)}", file=out)
    else:
        print(f"Yes, of {head[:7]}. Next: {own('read', read)}, mend what {'the readers show' if len(readers_of(read)) == 2 else 'the reader shows'} inside the slice, then {own('deliver', read)}", file=out)
    return 0


# --- the ground ----------------------------------------------------------------------------------------------------------------------

# A word of a command that makes, changes or removes something: a command given as read-only that holds one is refused, since this script runs it
# (decision 162: the script never makes anything itself).
MAKING = frozenset("create deploy delete destroy remove rm rmdir apply launch provision put post patch up set update scale start stop restart import new "
                   "add attach detach purge drop init install push publish release write upload mv cp".split())
SMOKE_RUNS = "smoke.jsonl"          # in the build's records: each smoke test run, as the slice's build folder on this machine keeps it
PUT_UP = "put up"                   # the name a `not-built` note gives the putting up, where the product could not be put up before the merge
# Said once by `ground`, for a command of the ground this session's own permissions refuse: the scripts cannot know it.
REFUSED_LINES = ("Where this session's own permissions refuse a command of the ground (a deploy among them): it is not got done another way; say what was "
                 "refused.", "Then the owner either says in their own words, naming it, that they want it done, or runs the one line themselves.")


def plan_ground(read):
    """The slice's ground as its stack names it (`stack.ground_of`): None where the stack was drawn before the ground was asked."""
    return planned.stack.ground_of(read["stacked_"]["sections"])


def ground_path(read, tree):
    """The project's ground file, in the build's worktree: committed with the build's branch."""
    return pathlib.Path(tree) / machinery.relative(read, read["planning"]) / ground_file.FILE


def not_planned(read):
    """What `ground` says where the slice's plan makes nothing outside this machine, or '' where it has a ground to make."""
    held, name = plan_ground(read), read["folder"].name
    if held is not None and held["services"]:
        return ""
    first = (f"The ground of {name} is not planned: its stack was drawn before the ground was asked." if held is None else
             f"The plan of {name} makes nothing outside this machine: {(held['none'] or 'it says none').rstrip('.')}.")
    return (first + f" Anything outside this machine is then asked of the owner first, by name, as \"{OWNERS}\" says ({(SHARED / PAGES[3]).as_posix()}), "
            "and said in the pull request's text. Nothing of it is recorded here.")


def service_of(services, name):
    """The service whose one name the name carries (the longest such one name), or None."""
    held = [each for each in services if each["name"] and each["name"] in name]
    return max(held, key=lambda each: len(each["name"])) if held else None


def making(command):
    """The first word of a command that makes, changes or removes something, or ''."""
    try:
        words = shlex.split(command)
    except ValueError:
        words = command.split()
    return next((word for word in words if word.lower().lstrip("-") in MAKING), "")


def kept_planned(read, path):
    """The ground file's records, with what the plan names for this slice written once (again where the plan changed)."""
    kept = ground_file.records(path)
    now = ground_file.planned(read["folder"].name, plan_ground(read)["services"])
    was = next((each for each in reversed(kept) if each["kind"] == "planned" and each["slice"] == now["slice"]), None)
    if was is None or {**was, "at": ""} != {**now, "at": ""}:
        kept = [each for each in kept if not (each["kind"] == "planned" and each["slice"] == now["slice"])] + [now]
        ground_file.keep(path, kept)
    return kept


def ground_said(read, tree, out):
    """What `ground` prints with no more words: the ground for the owner, in one message, and what is recorded."""
    none = not_planned(read)
    if none:
        print(none, file=out)
        return 0
    services, path = plan_ground(read)["services"], ground_path(read, tree)
    kept = kept_planned(read, path)
    stack_doc = read["stacked_"].get("document")
    print(f"The ground of {read['folder'].name}, as the plan names it" + (f" ({machinery.relative(read, stack_doc)})" if stack_doc else "")
          + ": said to the owner in one message, all of it at once.", file=out)
    for each in services:
        makes = each["makes"]
        listed = " and ".join([", ".join(makes[:-1]), makes[-1]]) if len(makes) > 1 else ", ".join(makes)
        up = {"before the merge": "; the product goes up there before the merge, and you try it at its address",
              "at the merge": "; the product goes live there when the pull request is merged, and is tried at its address after"}.get(each["up"], "")
        print(f"- at {each['title']}: {listed}, each named {each['name']}; up to {each['costs'].rstrip('.')}; made first, the guard: "
              f"{each['guard'].rstrip('.')}; all of it removed with `{each['remove']}`{up}", file=out)
    figures = [each["figure"] for each in services if each["figure"] is not None]
    print(f"In all: up to {ground_file.money(sum(figures))} a month." if figures else "In all: no figure a month is given.", file=out)
    grants = [each for each in kept if each["kind"] == "yes"]
    if grants:
        print("Granted already for the project: " + "; ".join(f"{each['at']}, for {each['slice']}: \"{each['words']}\"" for each in grants), file=out)
    added = ground_file.adds(kept, services)
    if not added:
        print("Nothing of it goes beyond what is granted: it is not asked again.", file=out)
    else:
        print(("This slice adds, and only this is asked: " if grants else "Asked once, whole, for their yes in their own words naming it (a yes to "
               "\"build it\" is not that yes): ") + "; ".join(added), file=out)
        print(f"On their yes, their words are kept with the date: {own('ground', read, 'yes', chr(34) + 'THEIR WORDS' + chr(34))}", file=out)
    print(f"Then, the guard first, for each thing: its name seen free, {own('ground', read, 'free', chr(34) + 'NAME' + chr(34), chr(34) + 'COMMAND' + chr(34))}; "
          f"made by you; and recorded as it is made, {own('ground', read, 'made', chr(34) + 'WHAT' + chr(34), chr(34) + 'NAME' + chr(34), chr(34) + 'CHECK' + chr(34))} "
          "(the guard's WHAT begins `guard:`, and the product's address is recorded the same way, its NAME the address). This script runs only "
          "the read-only command you give it, and makes nothing.", file=out)
    looked = [each for each in kept if each["kind"] == "free"]
    made = [each for each in kept if each["kind"] == "made"]
    runs = ground_file.smoked(allow.data_folder(), read["folder"])
    where = machinery.relative(read, read["planning"]) + "/" + ground_file.FILE
    if not grants and not looked and not made:
        print(f"Recorded so far ({where}): no yes, no name looked at, nothing made.", file=out)
    else:
        print(f"Recorded so far ({where}):", file=out)
        for each in [*grants, *looked, *made]:
            print(f"- {ground_file.said(each)}", file=out)
    for run in runs[-3:]:
        print(f"- smoke test of {run['commit'][:7]} at {run['address']}: {'passed' if run['passed'] else 'FAILED'} ({run['at']})", file=out)
    for line in REFUSED_LINES:
        print(line, file=out)
    return 0


def no_secret(*values):
    """A refusal where a value reads as a secret, else ''."""
    return ("REFUSED: a value reads as a secret (a key, a token, a password): nothing is recorded, and none is ever written in the ground file, a log or "
            "the pull request. A secret is named by the store that keeps it, never shown.") if ground_file.secret_in(*values) else ""


def ground_yes(read, tree, words, out):
    services = (plan_ground(read) or {}).get("services")
    if not services:
        print(f"REFUSED: the plan of {read['folder'].name} names no ground: there is nothing to grant here. " + not_planned(read), file=out)
        return 1
    refused = no_secret(words) or ("" if words.strip() else "REFUSED: the owner's words are given, as they said them.")
    if refused:
        print(refused, file=out)
        return 1
    path = ground_path(read, tree)
    kept = kept_planned(read, path)
    added = ground_file.adds(kept, services)
    if not added:
        print("Nothing to grant: the yes on record covers all of this slice's ground. Nothing is recorded.", file=out)
        return 0
    named = [each["title"] for each in services] + [each["name"] for each in services]
    if not any(name and name.lower() in words.lower() for name in named):
        print(f"REFUSED: their words name none of it ({', '.join(dict.fromkeys(named))}): a yes to \"build it\" is not that yes. Ask them again, saying "
              f"what {own('ground', read)} prints, for their yes in words that name what is made, where and under what name.", file=out)
        return 1
    ground_file.keep(path, [*kept, {"kind": "yes", "slice": read["folder"].name, "at": ground_file.today(), "words": words.strip(), "covers": added}])
    print(f"Kept, with today's date, as the owner's grant for the project ({machinery.relative(read, read['planning'])}/{ground_file.FILE}, committed with "
          f"the build): {'; '.join(added)}. It is not asked again; anything beyond it is.", file=out)
    return 0


def checked_name(read, name, command, out):
    """(the service the name is of, or None) after the refusals a name and a read-only command share; what is refused is said on `out`."""
    services = (plan_ground(read) or {}).get("services")
    if not services:
        print(f"REFUSED: the plan of {read['folder'].name} names no ground. " + not_planned(read), file=out)
        return None
    refused = no_secret(name, command)
    if refused:
        print(refused, file=out)
        return None
    service = service_of(services, name)
    if service is None:
        print(f"REFUSED: {name} does not carry the ground's one name ({', '.join(each['name'] for each in services)}): what is made under it could not be "
              "found, nor removed with the rest.", file=out)
        return None
    word = making(command)
    if word:
        print(f"REFUSED: `{command}` is no read-only command (`{word}`): this script runs only a command that looks, and makes nothing.", file=out)
        return None
    return service


def ground_free(read, tree, build, name, command, out):
    if checked_name(read, name, command, out) is None:
        return 1
    path = ground_path(read, tree)
    kept = kept_planned(read, path)
    code, said = build.shell(command, timeout=300)
    seen = name in said
    if code != 0 and not seen:
        print(f"Not shown free: `{command}` ended {code} ({machinery.last(said)}): a command that ends in an error shows nothing of what is there. Nothing "
              "is recorded.", file=out)
        return 1
    ground_file.keep(path, [*kept, {"kind": "free", "slice": read["folder"].name, "at": ground_file.today(), "name": name, "command": command, "code": code,
                                    "seen": seen}])
    if seen:
        print(f"Taken: `{command}` printed {name}. A name already taken is the owner's: stop, and say so to them; nothing is made under it, and what is "
              "there is left alone. Kept in the ground file as looked at.", file=out)
        return 1
    print(f"Not among what `{command}` listed ({len(said.splitlines())} lines): kept in the ground file as looked at, which is evidence that the name was "
          "free then, not proof.", file=out)
    return 0


def ground_made(read, tree, build, what, name, command, out):
    services = (plan_ground(read) or {}).get("services")
    refused = no_secret(what, name, command) or ("" if what.strip() else "REFUSED: WHAT says what was made, by its kind.")
    if services and refused:
        print(refused, file=out)
        return 1
    added = ground_file.adds(ground_file.records(ground_path(read, tree)), services) if services else []
    if added:
        print(f"REFUSED: no yes of the owner's on record covers {'; '.join(added)}: nothing is recorded as made. Ask them first, saying what "
              f"{own('ground', read)} prints. If it is made already, say so to the owner now: it is theirs to keep or to remove.", file=out)
        return 1
    service = checked_name(read, name, command, out)
    if service is None:
        return 1
    path = ground_path(read, tree)
    kept = kept_planned(read, path)
    code, said = build.shell(command, timeout=300)
    if code != 0 or name not in said:
        print(f"REFUSED: `{command}` " + (f"ended {code} ({machinery.last(said)})" if code != 0 else f"did not print {name}")
              + ": nothing is recorded as made. A thing is recorded once a read-only command shows it.", file=out)
        return 1
    line = next((each.strip()[:160] for each in said.splitlines() if name in each), "")
    line = "" if ground_file.secret_in(line) else line
    looked = any(each["kind"] == "free" and each["name"] == name and not each["seen"] for each in kept)
    guarded = any(each["kind"] == "made" and each.get("service") == service["title"] and each["what"].lower().startswith("guard") for each in kept)
    ground_file.keep(path, [*kept, {"kind": "made", "slice": read["folder"].name, "at": ground_file.today(), "service": service["title"], "what": what.strip(),
                                    "name": name, "command": command, "code": code, "line": line}])
    print(f"Recorded as made: {what.strip()}, {name}, at {service['title']}: `{command}` ended 0 and printed it, which is evidence that it was there "
          "when looked at, not proof.", file=out)
    if not looked and not what.lower().startswith("guard"):
        print(f"No look at whether {name} was free is recorded before it was made: say so in the hand-over.", file=out)
    if not guarded and not what.lower().startswith("guard") and not re.match(r"no guard\b", service["guard"], re.I):
        print(f"The ground says the guard on money is made first at {service['title']}, and none is recorded ({service['guard']}): make it now, and record "
              f"it with WHAT beginning `guard:`.", file=out)
    return 0


def merged_build(read, build):
    """Whether the build is merged: the default branch, here or at the code host, holds the ground file with a record of this slice."""
    default = planned.default_branch(read, build)
    where = machinery.relative(read, read["planning"]) + "/" + ground_file.FILE
    for ref in ([default, f"origin/{default}"] if default else []):
        code, text = build.git("show", f"{ref}:{where}")
        if code == 0 and any(each.get("slice") == read["folder"].name for each in ground_file.records_in(text)):
            return True
    return False


GIVEN = "smoke-addresses.json"      # in the project's own folder of the plugin's data: the addresses last given to `smoke`, written in no file of the project
ADDRESS = re.compile(r"(?:([A-Z][A-Z0-9_]*)=)?(https?://\S+)$")


def pull_request_merged(machine, records):
    """Whether the code host says the build's own pull request is merged."""
    url = (load_json(records / DELIVERED) or {}).get("url", "")
    code, said = machinery.host(machine, machinery.GH, "pr", "view", url, "--json", "state") if url else (1, "")
    return code == 0 and (load_json_text(said) or {}).get("state") == "MERGED"


def smoked(read, build, records, out, given=(), machine=None):
    """The stack's smoke test at the live address, on a clean copy of the head commit with a bare environment and the address alone given
    (`SMOKE_ADDRESS`, and each `NAME=ADDRESS` more as its own name): kept in the slice's build folder on this machine with its commit. The
    address is the one given with the command (kept on this machine for the project, and written in no file of it: a host that names what
    it makes itself gives an address the ground file cannot record), else the one last given, else the one the ground file records."""
    command = planned.command_of(read, "smoke")
    if not command or re.match(r"not picked\b", command, re.I):
        raise Stopped("the stack names no `- smoke:` command under `## Commands`: that goes back to the stack stage")
    tree = build.project
    kept_at = allow.build_folder(allow.data_folder(), read["project"]) / GIVEN
    if given:
        if no_secret(*given):
            raise Stopped(no_secret(*given)[len("REFUSED: "):])
        machinery.write(kept_at, json.dumps(list(given), indent=2) + "\n")
        whence = "given with the command, and kept on this machine for the project's next smoke test (in no file of the project)"
    else:
        given, whence = load_json(kept_at) or [], "as last given with the command, kept on this machine"
    pairs = [ADDRESS.match(each).groups() for each in given]
    more = {name: address for name, address in pairs if name}
    addresses = [address for name, address in pairs if not name]
    if not addresses:
        addresses, whence = [each["name"] for each in ground_file.records(ground_path(read, tree)) if each["kind"] == "made" and re.match(r"https?://", each["name"])][-1:], "as the ground file records it"
    if not addresses:
        raise Stopped(f"no address of the product is recorded in {machinery.relative(read, read['planning'])}/{ground_file.FILE}: record it as it is made, "
                      f"{own('ground', read, 'made', chr(34) + 'the address' + chr(34), chr(34) + 'https://...' + chr(34), chr(34) + 'CHECK' + chr(34))}. Where the "
                      "host gives the address itself, or the owner wants it in no file of the project, or the test needs more than one, give them with "
                      f"the command: {own('smoke', read, 'https://...', '[NAME=https://...]')}")
    address, head, install = addresses[0], head_of(build), planned.command_of(read, "install")
    clean = bare(build)
    clean.environ = {**clean.environ, "SMOKE_ADDRESS": address, **more}
    with machinery.clean_copy(build, head, out) as copy:
        code, said = clean.shell(install, timeout=1800, at=copy) if install else (0, "")
        if code == 0:
            code, said = clean.shell(command, timeout=1800, at=copy)
    passed = code == 0
    run = {"commit": head, "branch": read["branch"], "address": address, "passed": passed, "code": code, "at": machinery.now(),
           "merged": merged_build(read, build) or (machine is not None and pull_request_merged(machine, records)), "also given": sorted(more), "line": "" if ground_file.secret_in(machinery.last(said)) else machinery.last(said)}
    folder = data_of(read)
    folder.mkdir(parents=True, exist_ok=True)
    machinery.write(folder / ground_file.SMOKED, json.dumps([*ground_file.smoked(allow.data_folder(), read["folder"]), run], indent=2, ensure_ascii=False) + "\n")
    with open(records / SMOKE_RUNS, "a", encoding="utf-8", newline="\n") as kept:      # beside the notes, where the digest of the run reads it
        kept.write(json.dumps(run, ensure_ascii=False) + "\n")
    print(f"The smoke test (`{command}`) at {address} ({whence}), on a clean copy of {head[:7]} with nothing set but that address"
          + (f" and {', '.join(sorted(more))}" if more else "") + ": "
          + ("passed." if passed else f"FAILED, ended with {code}."), file=out)
    if not passed:
        print(tail(said), file=out)
        print("What a person does first did not work at the live address: it is mended as any failing test is, put up again, and tried again.", file=out)
    return 0


def smoke_holds(build, run, head, where):
    """Whether a smoke test that passed is of this commit: run on it, or on one it stands on from which only the ground file changed."""
    if not run.get("passed"):
        return False
    if run.get("commit") == head:
        return True
    if build.git("merge-base", "--is-ancestor", run.get("commit", ""), head)[0] != 0:
        return False
    code, said = build.git("diff", "--name-only", run["commit"], head)
    return code == 0 and all(line.strip() == where for line in said.splitlines() if line.strip())


# --- the reader ----------------------------------------------------------------------------------------------------------------------

READERS = {"cold": "the cold reader runs it as a stranger would", "looking": "the looking reader only looks at its screens"}
READ = "read.json"                  # in the build's records' `read`: of which commit the readers ran, how each ended, and whether the slice is read


def readers_of(read):
    """The readers a slice is given: the cold one, and the looking one where it has screens."""
    return ["cold", "looking"] if planned.has_screens(read) else ["cold"]


def the_readers(read):
    return "both readers have" if len(readers_of(read)) == 2 else "the reader has"


def read_slice(read, build, records, out):
    """The readers, each in a clean copy and a room of its own without the plan, on the most capable model, at once where there are two: what
    they showed, said on `out`, each marked with its reader, and how each ended. One that fails, or runs out of its minutes, loses none of the
    other's findings."""
    head, folder, who = head_of(build), records / "read", readers_of(read)
    number = 1 + max([int(path.name) for path in folder.glob("[0-9]*") if path.name.isdigit()], default=0)
    rooms = {name: folder / str(number) / name for name in who}
    browser, engines = build.browser(), engines_of(read)
    places = {"cold": {"helper": "none is laid: the project's own tools, or a small script of your own",
                       "outside": "What the README says of it, and nothing else is known here: where the README does not say how the outside system is "
                                  "stood in for, that is a finding. Then make it answer a second time with something other than the first: a thing "
                                  "it gave before now moved, changed, gone, or given again under another name; and whatever the product joins to it, "
                                  "join again after it was ended. What a person then sees twice, at an old value, or not at all, with nothing said, "
                                  "is a finding."},
              "looking": {"browser": (f"`{browser}`, of Chrome's kind, which a script of yours drives headless" if browser else "none was found on this "
                                      "machine of Chrome's kind") + "; and where the project has Playwright among its tools, its install brings it, "
                                      "with each engine this machine holds for it." + (
                                          f" Take every picture in each of {' and '.join(engines)}, the engine in the picture's name: what one "
                                          "engine draws well another may not, and a finding says which engine showed it." if len(engines) > 1 else "")}}
    texts = {}
    for name, room in rooms.items():
        (room / "out" / "work").mkdir(parents=True, exist_ok=True)
        reader.cold({**read, "project": build.project, "planning": build.project / machinery.relative(read, read["planning"])}, room / "copy")
        machinery.write(room / "out" / "findings.jsonl", "")
        missing, texts[name] = reader.fill(reader.TEXTS[name].read_text(encoding="utf-8"),
                                           {"out": (room / "out").as_posix(), "scripts": _HERE.as_posix(), **places[name]})
        if missing:
            raise Stopped(f"the {name} reader's text has places this script does not fill ({', '.join(missing)})")
    if len(who) == 2:
        print(f"Two readers, at once, each in a clean copy of {head[:7]} without the plan: {READERS['cold']} ({(rooms['cold'] / 'copy').as_posix()}), "
              f"{READERS['looking']} ({(rooms['looking'] / 'copy').as_posix()}). It can take a quarter of an hour.", file=out, flush=True)
    else:
        print(f"One reader, in a clean copy of {head[:7]} without the plan ({(rooms['cold'] / 'copy').as_posix()}). The slice has no screen: no second "
              "reader looks at it. It can take a quarter of an hour.", file=out, flush=True)

    def run(name):
        # Each reader held alike: the environment withheld by the seam, its file tools let write in its own room alone, the model, the minutes.
        try:
            return reader.session(reader.session_command(rooms[name]), rooms[name] / "copy", {**build.environ, "KD_MODEL": reader.OPUS, "KD_READER_SESSION": "1"},
                                  rooms[name] / "session", texts[name], reader.STALL_MINUTES)
        except Exception as error:      # noqa: BLE001 - one reader that cannot be run loses none of the other's findings
            return error, 0.0

    with concurrent.futures.ThreadPoolExecutor(max_workers=len(who)) as pool:
        ended = dict(zip(who, pool.map(run, who)))
    shown, ends, failed = [], {}, False
    for name in who:
        code, seconds = ended[name]
        label = f"The {name} reader"
        if isinstance(code, Exception):
            failed = True
            ends[name] = {"ended": f"not run: {type(code).__name__}: {code}", "read": False}
            print(f"{label} could not be run ({type(code).__name__}: {code}): none of its findings is kept.", file=out)
            continue
        how = "at its minutes" if code is None else f"({code})"
        try:
            findings = [finding for _at, finding in reader.read_findings(rooms[name] / "out" / "findings.jsonl")]
        except reader.Refused as error:
            failed = True
            ends[name] = {"ended": "at its minutes" if code is None else code, "read": False, "why": str(error)}
            print(f"{label} ended {how} after {seconds / 60:.0f} minutes. {label}'s findings could not be read ({error}): none of its findings is kept.", file=out)
            continue
        ran = [{**each, "reader": name} for each in findings if each["ran"]]
        shown += ran
        ends[name] = {"ended": "at its minutes" if code is None else code, "read": code is not None, "findings": len(ran)}
        print(f"{label} ended {how} after {seconds / 60:.0f} minutes: {len(ran)} findings shown by running it"
              + (f", and {len(findings) - len(ran)} it did not run, which are not kept" if len(findings) != len(ran) else "") + "."
              + (f" The pictures it names are in {(rooms[name] / 'out' / 'work').as_posix()}." if name == "looking" else ""), file=out)
    done = all(each["read"] for each in ends.values())
    machinery.write(folder / "findings.jsonl", "".join(json.dumps(each, ensure_ascii=False) + "\n" for each in shown))
    machinery.write(folder / READ, json.dumps({"commit": head, "at": machinery.now(), "readers": ends, "read": done}, indent=2, ensure_ascii=False) + "\n")
    for each in shown:
        print(f"- [{each['reader']}] {'GRAVE: ' if each['grave'] else ''}{each['place']}: {each['meets']}\n    shown by: {each['command']}", file=out)
    if shown:
        print(f"Next: what is inside the slice is mended in one batch, each fix a test that fails on it first and nothing the finding does not name; what "
              f"belongs to a later slice is filed: {own('note', read, 'saved', 'WHAT', 'WHY')}. Then {own('ready', read)}", file=out)
    if any(each["reader"] == "looking" for each in shown):
        print("A finding about how something is drawn (a mark covered, cut, touched or run through, text out of its box) is mended with a test that "
              "measures the drawing: the boxes or the pixels, as the browser lays them, of the two things that must not meet. A test that reads the "
              f"markup or measures the typeface's own figures does not hold it. That test is run in each engine the stack's browser line names "
              f"({', '.join(engines)}), over every page of the kind and not the page reported alone.", file=out)
    if not done:
        print(f"Not read yet: the slice is read once {the_readers(read)} ended, each with its findings read (not: "
              + ", ".join(f"the {name} reader" for name in who if not ends[name]["read"]) + f"). Next: {own('read', read)} again", file=out)
    elif not shown:
        print(f"Next: {own('deliver', read)}", file=out)
    return 1 if failed else 0


# --- delivery ------------------------------------------------------------------------------------------------------------------------

def notes_within(read, notes, room):
    """The notes as a part of a pull request's text, in at most `room` characters: whole notes, the kinds in the order of WEIGHT, and where some
    do not fit, a line that says how many were left out and where every one is kept."""
    def page(kept, left):
        lines = [f"## Notes from the build of {read['folder'].name}", "", "Kept by the builder as each thing happened, and drawn by script. A record to learn from."]
        for kind in WEIGHT:
            held = [each for each in kept if each["kind"] == kind]
            lines += ["", f"### {KINDS[kind]}", ""] + ([f"- {each['what']}" + (f": {each['why']}" if each.get("why") else "") for each in held] or ["None."])
        if left:
            kinds = collections.Counter(each["kind"] for each in left)
            lines += ["", f"{len(left)} notes are left out of this text for its length (" + ", ".join(f"{kinds[kind]} under \"{KINDS[kind]}\"" for kind in WEIGHT if kinds[kind])
                      + f"): every note is kept on the builder's machine, in the build's records ({machinery.BUILDING}/{read['folder'].name}/{NOTES_PAGE}, in no commit)."]
        return "\n".join(lines) + "\n"

    ordered = [each for kind in WEIGHT for each in notes if each["kind"] == kind]
    kept = len(ordered)
    while kept and len(page(ordered[:kept], ordered[kept:])) > room:
        over = len(page(ordered[:kept], ordered[kept:])) - room
        # As many notes off the end as the overrun is long, at the least one: few drawings, however many the notes.
        while kept and over > 0:
            kept -= 1
            over -= len(ordered[kept]["what"]) + len(ordered[kept].get("why") or "") + 5
    return page(ordered[:kept], ordered[kept:])


def issues_of(read, notes):
    name = read["folder"].name + (f"-{read['as']}" if read.get("as") else "")
    return [{"key": str(number), "title": each["what"].splitlines()[0][:100],
             "body": f"{each['what']}\n\n" + (f"Why it was saved: {each['why']}\n\n" if each.get("why") else "")
                     + f"Saved while {read['folder'].name} was built, for the slice that is about it.\n\n{MARKER} {name}/{number}\n"}
            for number, each in enumerate((each for each in notes if each["kind"] == "saved"), 1)]


def file_issues(machine, records, issues, out):
    """{an issue's key: its link}: each saved question opened as an issue, none twice. A label the code host refuses never stops one: it is opened
    without. One the code host does not take at all is said, and the rest go on."""
    kept = load_json(records / DELIVERED) or {}
    made = dict(kept.get("issues") or {})
    todo = [each for each in issues if each["key"] not in made]
    if not todo:
        return made
    code, said = machinery.host(machine, machinery.GH, "issue", "list", "--state", "open", "--limit", "200", "--json", "url,body")
    open_ = load_list(said) if code == 0 else []
    labelled = machinery.host(machine, machinery.GH, "label", "create", LABEL, "--force", "--description", "saved while an earlier slice was built")[0] == 0
    for each in todo:
        line = each["body"].strip().splitlines()[-1]
        there = next((one.get("url", "") for one in open_ if line in str(one.get("body", "")).splitlines()), "")
        if not there:
            path = records / f"issue-{each['key']}.md"
            machinery.write(path, each["body"])
            create = ["issue", "create", "--title", each["title"], "--body-file", str(path)]
            code, said = machinery.host(machine, machinery.GH, *create, "--label", LABEL) if labelled else (1, "")
            if code != 0:
                code, said = machinery.host(machine, machinery.GH, *create)
            if code != 0:
                print(f"- the code host did not take the issue \"{each['title']}\" ({machinery.last(said)}): it is kept in {path.as_posix()}, and `deliver` run again opens it", file=out)
                continue
            there = machinery.last(said)
        made[each["key"]] = there
        machinery.write(records / DELIVERED, json.dumps({**kept, "issues": made}, indent=2) + "\n")
    return made


# --- the marks, and the closing -------------------------------------------------------------------------------------------------------

CLOSED = "closed.json"              # beside the records kept: the pull request, when it was merged, when the build was closed, what was removed and left
KEPT = "records"                    # in the slice's build folder on this machine: the build's records, kept when the build is closed


def number_of(read):
    return int(re.sub(r"\D", "", read["folder"].name) or 0)


def marked_texts(set_text, list_text, number):
    """(the set of slices with slice `number` said built, the list of requirements with the box checked of each of its items whose every slice is
    built, those items): the two marks the startup report otherwise leaves due after a merge, made as it reads them."""
    lines, columns, covers, mine = set_text.split("\n"), None, {}, []
    for at, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        cells = line.split("|")
        plain = [re.sub(r"[`*]", "", cell).strip() for cell in cells]
        if columns is None:
            low = [cell.lower() for cell in plain]
            items = next((place for place, cell in enumerate(low) if re.fullmatch(r"items?", cell)), None)
            if "#" in low and "state" in low and items is not None:
                columns = (low.index("#"), items, low.index("state"))
            continue
        if len(cells) <= max(columns) or not plain[columns[0]].isdigit():
            continue
        names = [hit.group(0) for hit in (re.match(r"[a-z0-9]+(-[a-z0-9]+)*", each.strip()) for each in plain[columns[1]].split(",")) if hit]
        if int(plain[columns[0]]) == number:
            mine = names
            if not plain[columns[2]].lower().startswith("built"):
                cells[columns[2]] = " built "
                lines[at] = "|".join(cells)
        for name in names:
            covers.setdefault(name, []).append(int(plain[columns[0]]) == number or plain[columns[2]].lower().startswith("built"))
    whole = [name for name in mine if all(covers[name])]
    for name in whole:
        list_text = re.sub(rf"(?m)^([ \t]*[-*] \[) (\][ \t]+[`*]*{re.escape(name)}(?![a-z0-9-]))", r"\1x\2", list_text)
    return "\n".join(lines), list_text, whole


def mark_files(read, tree):
    """(the latest set of slices, the latest list of requirements) in a tree, as the startup report picks them; None for one that is not there."""
    planning = pathlib.Path(tree) / machinery.relative(read, read["planning"])
    sets, lists = sorted(planning.glob("[0-9][0-9][0-9]_slices*.md")), sorted(planning.glob("[0-9][0-9][0-9]_requirements.md"))
    return (sets[-1] if sets else None), (lists[-1] if lists else None)


def only_marks(read, build, since, head):
    """Whether `head` stands on `since` with nothing changed between them but the set of slices and the list of requirements."""
    if not since or build.git("merge-base", "--is-ancestor", since, head)[0] != 0:
        return False
    names = {path.relative_to(build.project).as_posix() for path in mark_files(read, build.project) if path}
    code, said = build.git("diff", "--name-only", since, head)
    return code == 0 and all(line.strip() in names for line in said.splitlines() if line.strip())


def marked(read, build, notes, out):
    """The slice said built in the set, and the box checked of each requirement it finishes, in a commit of their own on the build's branch, so
    that merging the pull request is what marks them. Nothing where a criterion is noted as not built, or where the set is not read."""
    number, (set_, list_) = number_of(read), mark_files(read, build.project)
    if set_ is None:
        return
    left = [row["name"] for row in criteria(read) if any(said_in_notes(notes, name, ("not-built",)) for name in row["names"])]
    if left:
        print(f"Slice {number} is not marked built: {len(left)} of its criteria are noted as not built ({', '.join(left[:SHOWN])}).", file=out, flush=True)
        return
    was, list_was = set_.read_text(encoding="utf-8"), list_.read_text(encoding="utf-8") if list_ else ""
    now, list_now, whole = marked_texts(was, list_was, number)
    changed = [path for path, old, new in ((set_, was, now), (list_, list_was, list_now)) if path and old != new]
    if not changed:
        return
    for path, new in ((set_, now), (list_, list_now)):
        if path in changed:
            machinery.write(path, new)
    names = [path.relative_to(build.project).as_posix() for path in changed]
    code, said = build.git("add", "--", *names)
    code, said = build.git("commit", "-q", "-m", f"Mark slice {number} built", "--", *names) if code == 0 else (code, said)
    if code != 0:
        build.git("checkout", "--", *names)
        print(f"Slice {number} could not be marked built ({machinery.last(said)}): the startup report says what is due after the merge.", file=out, flush=True)
        return
    print(f"Slice {number} is marked built in {names[0]}" + (f", and the box checked of {', '.join(whole)}" if list_ in changed else "")
          + ", in a commit of its own: merging the pull request is what marks it.", file=out, flush=True)


def running_in(tree):
    """[(the number of a process whose working folder is inside `tree`, whether it has a terminal, its command)], or None where this system
    cannot say. This process and those it came from are left out."""
    tree = pathlib.Path(tree).resolve()
    if os.name == "nt":
        return None
    def run(*command):
        try:
            return subprocess.run(command, capture_output=True, text=True, timeout=60, check=False).stdout
        except (OSError, subprocess.SubprocessError):
            return None
    said = run("ps", "-axo", "pid=,ppid=,tty=,command=")
    if said is None:
        return None
    known = {}
    for line in said.splitlines():
        parts = line.split(None, 3)
        if len(parts) == 4 and parts[0].isdigit():
            known[int(parts[0])] = (int(parts[1]) if parts[1].isdigit() else 0, parts[2] not in ("?", "??", "-"), parts[3])
    folders = {}
    if pathlib.Path("/proc/self/cwd").exists():
        for pid in known:
            try:
                folders[pid] = os.readlink(f"/proc/{pid}/cwd")
            except OSError:
                pass
    else:
        listed, pid = run("lsof", "-a", "-d", "cwd", "-Fpn"), None
        if listed is None:
            return None
        for line in listed.splitlines():
            if line.startswith("p") and line[1:].isdigit():
                pid = int(line[1:])
            elif line.startswith("n") and pid is not None:
                folders[pid] = line[1:]
    mine, pid = set(), os.getpid()
    while pid and pid not in mine:
        mine.add(pid)
        pid = known.get(pid, (0,))[0]
    found = []
    for pid, folder in sorted(folders.items()):
        try:
            inside_ = pathlib.Path(folder).resolve() == tree or tree in pathlib.Path(folder).resolve().parents
        except OSError:
            inside_ = False
        if inside_ and pid in known and pid not in mine:
            found.append((pid, known[pid][1], known[pid][2]))
    return found


def worth_keeping(source):
    """The files of a build's records an audit reads, as paths under `source`: every one but a reader's clean copy of the project (it is the
    commit, which git holds) and what a reader made while working, of which only the files its findings name are kept."""
    source, found = pathlib.Path(source), []
    for folder, folders, files in os.walk(source):
        at = pathlib.Path(folder).relative_to(source).parts
        # A round's readers each have a folder of their own (read/1/cold); a build begun before there were two has the round's alone (read/1).
        if at[:1] == ("read",) and len(at) in (2, 3):
            folders[:] = [name for name in folders if name != "copy"]
        named, out = None, next((place for place in (2, 3) if at[:1] == ("read",) and at[place:place + 2] == ("out", "work")), None)
        if out is not None:
            findings = source.joinpath(*at[:out + 1], "findings.jsonl")
            named = findings.read_text(encoding="utf-8", errors="replace") if findings.is_file() else ""
        for name in files:
            path = pathlib.Path(folder) / name
            if named is None or pathlib.PurePosixPath(*at[out + 1:], name).as_posix() in named:
                found.append(path.relative_to(source))
    return found


def copied_whole(source, into):
    """What is worth keeping of `source` copied under `into`, and whether each file is there with its size."""
    source, into = pathlib.Path(source), pathlib.Path(into)
    for path in worth_keeping(source):
        (into / path).parent.mkdir(parents=True, exist_ok=True)
        there = (into / path).is_file() and (into / path).stat().st_size == (source / path).stat().st_size
        if not (source / path).is_symlink() and not there:      # a second close goes on from the first: what is kept already is left as it is
            shutil.copy2(source / path, into / path)
    return all((into / path).is_file() and (into / path).stat().st_size == (source / path).stat().st_size
               for path in worth_keeping(source) if not (source / path).is_symlink())


def next_plan(read, machine, kept_at, url, out):
    """The line the owner pastes in a session of its own to plan the next slice (asked for by the owner, 2026-12-31): what this build left,
    and what is open on the tracker, so that planning places each (in the next slice, in a later one, mended apart) before it chooses."""
    name = read["folder"].name
    own_ = [each.rsplit("/", 1)[-1] for each in ((load_json(kept_at / machinery.OPENED) or {}).get("issues") or {}).values()]
    code, said = machinery.host(machine, machinery.GH, "issue", "list", "--state", "open", "--limit", "40", "--json", "number,title")
    listed = load_json_text(said) if code == 0 else None
    open_ = [each for each in listed if isinstance(each, dict)] if isinstance(listed, list) else None
    mine = [each for each in open_ or [] if str(each.get("number")) in own_]
    rest = [each for each in open_ or [] if str(each.get("number")) not in own_]
    short = lambda text, most=70: text if len(text) <= most else text[:most - 1].rstrip() + "…"      # noqa: E731
    named = lambda issues, most: "; ".join(f"#{each['number']} {short(str(each.get('title', '')))}" for each in issues[:most]) + (f"; and {len(issues) - most} more" if len(issues) > most else "")      # noqa: E731
    left = [short(each["what"], 100) for each in notes_of(kept_at) if each.get("kind") == "not-built"]
    parts = [f"/kd-dev-team:start plan the next slice. The build of {name} is merged and closed ({url})."]
    if open_ is None:
        parts.append("First go through what is open on the tracker with me")
    elif open_:
        parts.append("First go through what is open on the tracker" + (f": this build's own follow-ups ({named(mine, 8)})" if mine else "")
                     + (f"{'; and' if mine else ':'} {'the rest' if mine else 'the issues'} ({named(rest, 8)})" if rest else ""))
    if open_ is None or open_:
        parts[-1] += ", and say of each whether the next slice takes it along, a later slice does, or it is mended apart."
    if left:
        parts.append("What this build did not build, to place the same way: " + "; ".join(left[:6]) + (f"; and {len(left) - 6} more" if len(left) > 6 else "") + ".")
    parts.append("Then go on with the plan from stage to stage without stopping, and ask me only what is mine.")
    print("The next slice is planned in a session of its own, not in this one. The last thing said to the owner is this line, for them to paste there, as "
          "it is written:", file=out)
    print(" ".join(parts), file=out)


def close(read, machine, out):
    """After the owner has merged the build's pull request: the build's records kept in the plugin's data folder, then the worktree, the local
    branch and what was left running in the worktree removed. Nothing is removed before the code host says merged and the records are kept;
    what cannot be told to be the build's is left, and named."""
    name = read["folder"].name + (f" ({read['as']})" if read.get("as") else "")
    kept_at = data_of(read) / (KEPT + (f"-{read['as']}" if read.get("as") else ""))
    tree = machinery.worktree_of(read, machine)
    if tree is None:
        was = load_json(kept_at / CLOSED)
        print((f"The build of {name} was closed on {was.get('closed at', '')}: its records are in {kept_at.as_posix()}." if isinstance(was, dict) else
               f"The build of {name} has no worktree on this machine: there is nothing to close."), file=out)
        return 0
    records, build = records_in(read, tree), machine.within(tree)
    url = (load_json(records / DELIVERED) or {}).get("url", "")
    if not url:
        print(f"No pull request was opened from the build of {name}: nothing is closed, and nothing was removed.", file=out)
        return 1
    code, said = machinery.host(machine, machinery.GH, "pr", "view", url, "--json", "state,mergedAt,headRefOid")
    host = load_json_text(said) if code == 0 else None
    if not isinstance(host, dict):
        print(f"The code host did not say whether {url} is merged ({machinery.last(said)}): nothing was removed. Next: {own('close', read)}", file=out)
        return 1
    if host.get("state") != "MERGED":
        print(f"{url} is not merged ({str(host.get('state', '')).lower() or 'no state said'}): merging is the owner's, and nothing was removed.", file=out)
        return 1
    if (plan_ground(read) or {}).get("up") == "at the merge" and not any(run.get("passed") and (run.get("merged") or run.get("at", "") >= (host.get("mergedAt") or "~"))
                                                                         for run in ground_file.smoked(allow.data_folder(), read["folder"])):
        print(f"{url} is merged, and the smoke test has not passed at the live address since: it is run first, from the worktree, and nothing was removed. "
              f"Next: {own('smoke', read)}", file=out)
        return 1
    kept_at.mkdir(parents=True, exist_ok=True)
    whole = copied_whole(records, kept_at)
    apart = read["made"]
    if whole and apart.is_dir() and apart.resolve() != records.resolve():
        whole = copied_whole(apart, kept_at / "in-the-project")
    if not whole:
        print(f"The build's records could not all be kept in {kept_at.as_posix()}: nothing was removed. Next: {own('close', read)}", file=out)
        return 1
    removed, left = [], []
    loose, tip = not_committed(build), head_of(build)
    if loose:
        left.append(f"the worktree {pathlib.Path(tree).as_posix()}: {len(loose)} files in it are in no commit (the first: {loose[0]})")
    elif tip != host.get("headRefOid"):
        left.append(f"the worktree {pathlib.Path(tree).as_posix()}: its head {tip[:7]} is not the commit that was merged ({str(host.get('headRefOid', ''))[:7]})")
    else:
        running = running_in(tree)
        for pid, terminal, command in running or []:
            if terminal:
                left.append(f"process {pid}, in a terminal of yours inside the worktree ({machinery.short(command, 80)})")
                continue
            try:
                os.kill(pid, signal.SIGTERM)
                removed.append(f"process {pid}, left running in the worktree ({machinery.short(command, 80)})")
            except OSError:
                pass
        if running is None:
            left.append("whatever the build left running: this system does not say which processes work inside a folder")
        code, said = machine.git("worktree", "remove", pathlib.Path(tree).as_posix())
        if code != 0:
            left.append(f"the worktree {pathlib.Path(tree).as_posix()}: git would not remove it ({machinery.last(said)})")
        else:
            removed.append(f"the worktree {pathlib.Path(tree).as_posix()}")
            try:
                pathlib.Path(tree).parent.rmdir()        # the folder of the builds, where this was the last
            except OSError:
                pass
            code, said = machine.git("branch", "-D", read["branch"])
            (removed if code == 0 else left).append(f"the local branch {read['branch']}" + ("" if code == 0 else f": git would not remove it ({machinery.last(said)})"))
            if apart.is_dir() and (kept_at / "in-the-project").is_dir():
                shutil.rmtree(apart, ignore_errors=True)
                removed.append(f"{machinery.relative(read, apart)} in the project's folder, kept with the records")
    record = {"pull request": url, "merged at": host.get("mergedAt", ""), "closed at": machinery.now(), "removed": removed, "left": left}
    machinery.write(kept_at / CLOSED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    print(f"The build of {name} is closed: {url} was merged on {host.get('mergedAt', '')}.", file=out)
    print(f"Kept: the build's records, in {kept_at.as_posix()}: all but the readers' clean copies of the project and what they made while working "
          "that no finding names.", file=out)
    print("Removed: " + ("; ".join(removed) if removed else "nothing") + ".", file=out)
    print("Left: " + ("; ".join(left) + f". Next: what is left is looked at, then {own('close', read)}" if left else
                      "nothing of the build's on this machine. Nothing in your accounts was touched: what the ground made has its own removal command."),
          file=out)
    next_plan(read, machine, kept_at, url, out)
    return 0


def own_address():
    """This machine's address on its network, as another device there reaches it; '' where it has none. Nothing is sent."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as asked:
            asked.connect(("192.0.2.1", 9))
            found = asked.getsockname()[0]
    except OSError:
        return ""
    return "" if found.startswith("127.") or found == "0.0.0.0" else found


def heard(text):
    """{the number of a process: [(the host it listens on, the port)]} from what `lsof -nP -iTCP -sTCP:LISTEN -Fpn` printed."""
    found, pid = {}, None
    for line in text.splitlines():
        if line.startswith("p") and line[1:].isdigit():
            pid = int(line[1:])
        elif line.startswith("n") and pid is not None:
            host, _colon, port = line[1:].rpartition(":")
            if port.isdigit() and (host, int(port)) not in found.setdefault(pid, []):
                found[pid].append((host, int(port)))
    return found


def listening():
    """What `heard` reads, of every process of this machine, or None where this system cannot say."""
    if os.name == "nt":
        return None
    try:
        return heard(subprocess.run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN", "-Fpn"], capture_output=True, text=True, timeout=60, check=False).stdout)
    except (OSError, subprocess.SubprocessError):
        return None


OPEN_TO_ALL = ("*", "0.0.0.0", "[::]", "::")


def served(tree):
    """[(a port a process of the worktree listens on, whether another device can reach it)], or None where this system cannot say."""
    running, ports, mine = running_in(tree), listening(), own_address()
    if running is None or ports is None:
        return None
    found = {}
    for pid, _terminal, _command in running:
        for host, port in ports.get(pid, []):
            found[port] = found.get(port, False) or host in OPEN_TO_ALL or (bool(mine) and host == mine)
    return sorted(found.items())


def links(read, tree, records, out):
    """The addresses the owner opens, each a link as it stands: the pull request, the product put up, the product running from the worktree."""
    print("\nThe addresses, for the owner: given in the last message as they stand, unasked, each a link of its own, and where the slice's first "
          "page is not the root, with that page after it.", file=out)
    url = (load_json(records / DELIVERED) or {}).get("url")
    print(f"- the pull request: {url}" if url else f"- the pull request: none opened yet ({own('deliver', read)})", file=out)
    live = [each["name"] for each in ground_file.records(ground_path(read, tree)) if each["kind"] == "made" and re.match(r"https?://", each["name"])]
    if live:
        print(f"- the product as put up: {live[-1]}" + ("  (live once the pull request is merged)" if (plan_ground(read) or {}).get("up") == "at the merge" else ""),
              file=out)
    found, mine = served(tree), own_address()
    if found is None:
        print("- the product on this machine: this system does not say what is running; give the address it is started at.", file=out)
    elif not found:
        print(f"- the product on this machine: nothing started from the worktree is serving now. Where the slice has something to open, start it, "
              f"then {own('links', read)} prints its addresses.", file=out)
    for port, open_ in found or []:
        print(f"- the product on this machine: http://localhost:{port}", file=out)
        if open_ and mine:
            print(f"- from a phone or another machine on the same network: http://{mine}:{port}", file=out)
        elif open_:
            print("- from a phone: this machine has no address on a network now.", file=out)
        else:
            print(f"- from a phone: not yet, the server on {port} answers this machine only. Start it again with its own switch that serves the "
                  f"network, then {own('links', read)}" + (f": the address will be http://{mine}:{port}" if mine else ""), file=out)
    print("What is left for the owner to do in a browser (a console of an account, a setting of the code host, trying the product as put up): "
          "where this session has a browser tool, offer in one line to do it, naming the account and what would be done, and do it on their "
          "yes. It is handed over only where there is no such tool.", file=out)
    return 0


def load_json_text(said):
    try:
        return json.loads(said)
    except ValueError:
        return None


def load_list(said):
    try:
        held_ = json.loads(said)
    except ValueError:
        return []
    return held_ if isinstance(held_, list) else []


def deliver(read, build, records, out, minutes=MINUTES):
    head = head_of(build)
    said_ready = load_json(records / READY) or {}
    stands = said_ready.get("commit") == head or only_marks(read, build, said_ready.get("commit"), head)
    if not said_ready.get("yes") or not stands or not_committed(build):
        print(f"REFUSED: `ready` has not said yes of {head[:7]}, the worktree's head" + (" (files are in no commit)" if not_committed(build) else "")
              + f". Next: {own('ready', read)}", file=out)
        return 1
    text = (records / TEXT).read_text(encoding="utf-8").strip() if (records / TEXT).is_file() else ""
    if not text:
        print(f"REFUSED: the pull request has no text yet. Next: write it in {(records / TEXT).as_posix()}, its title the first line, for someone about to "
              f"try the slice (the build's text says what it holds), then {own('deliver', read)}", file=out)
        return 1
    first, _line, rest = text.partition("\n")
    title, body = (first.lstrip("# ").strip(), rest.strip()) if first.startswith("#") or len(first) <= 100 else (planned.plan_.title(read), text)
    default = planned.default_branch(read, build)
    marked(read, build, notes_of(records), out)
    head = head_of(build)
    code, said = build.git("push", "-q", "origin", f"refs/heads/{read['branch']}:refs/heads/{read['branch']}")
    if code != 0:
        print(f"The branch could not be sent ({machinery.last(said)}). Next: see that the remote is reached from here, then {own('deliver', read)}", file=out)
        return 1
    notes = notes_of(records)
    made = file_issues(build, records, issues_of(read, notes), out)
    filed = "".join(f"- {url}\n" for url in made.values() if url)
    said_filed = "\n\n## Filed for a later slice\n\n" + filed if filed else ""
    if len(body) + len(said_filed) > MOST - 4000:       # the builder's own text past what the code host takes: cut, and said, never refused
        body = body[:MOST - 4000 - len(said_filed)].rsplit("\n", 1)[0] + f"\n\n(The text is cut here for its length: the whole of it is {TEXT} in the build's records.)"
    whole = body + said_filed + "\n\n" + notes_within(read, notes, MOST - len(body) - len(said_filed) - 2)
    machinery.write(records / "body.md", whole)
    code, said = machinery.host(build, machinery.GH, "pr", "list", "--head", read["branch"], "--state", "open", "--json", "number,url")
    listed = load_list(said) if code == 0 else []
    if listed:
        code, said = machinery.host(build, machinery.GH, "pr", "edit", read["branch"], "--title", title, "--body-file", str(records / "body.md"))
        url = listed[0].get("url", "")
    else:
        code, said = machinery.host(build, machinery.GH, "pr", "create", "--base", default or "main", "--head", read["branch"], "--title", title,
                                     "--body-file", str(records / "body.md"))
        url = machinery.last(said)
    if code != 0:
        print(f"The code host did not take the pull request ({machinery.last(said)}): the branch is sent. Next: {own('deliver', read)}", file=out)
        return 1
    kept = load_json(records / DELIVERED) or {}
    held_ = {**kept, "url": url, "branch": read["branch"], "into": default or "main", "head": head, "at": machinery.now(), "again": bool(listed), "issues": made}
    machinery.write(records / DELIVERED, json.dumps(held_, indent=2) + "\n")
    machinery.write(records / machinery.OPENED, json.dumps(held_, indent=2) + "\n")
    print(f"The pull request is {'brought up to date' if listed else 'opened'}: {url}  ({len(made)} saved questions filed as issues)", file=out, flush=True)
    if (plan_ground(read) or {}).get("up") == "at the merge":
        print(f"The product goes live when this pull request is merged: its smoke test is run after the merge, at the live address: {own('smoke', read)}",
              file=out, flush=True)
    try:
        green, lines = machinery.watch({**read, "made": records}, build, machinery.GH, minutes)
    except machinery.Refused as error:
        print(f"Its checks could not be watched ({error}). Next: {own('deliver', read)}", file=out)
        return 0
    print(lines[0] if lines else "No check said anything.", file=out)
    if not green:
        red = sorted(records.glob("red-*.txt"))
        print("Not green. " + (f"The failing lines are kept in {red[-1].as_posix()}. " if red and "Red on" in (lines[0] if lines else "") else "")
              + f"A red check is yours to mend, without asking: mend the code, commit, {own('ready', read)}, then {own('deliver', read)}", file=out)
        return 0
    links(read, build.project, records, out)
    return 0


def learned(read):
    """The digest of the build's run, kept in the plugin's data folder for whoever improves the plugin, where the plugin has the log to learn from
    (`learn/learn.py`): it never stops the delivery and says nothing."""
    try:
        if (ROOT / "learn" / "learn.py").is_file():
            _load("learn", ROOT / "learn" / "learn.py").quietly(read["project"], read["folder"].name)
    except Exception:   # noqa: BLE001
        pass


# --- the command ---------------------------------------------------------------------------------------------------------------------

VERBS = ("begin", "note", "check", "gates", "holds", "mutation", "screens", "ground", "smoke", "ready", "read", "deliver", "links", "close")


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in VERBS or len(arguments) < 2:
        print(__doc__, file=out)
        return 0 if not arguments else 2
    verb, folder, rest = arguments[0], arguments[1], arguments[2:]
    if planned.questions.absent(folder):
        print(planned.questions.absent(folder), file=out)
        return 1
    name = None
    if "--as" in rest:
        at = rest.index("--as")
        if at + 1 >= len(rest):
            print(__doc__, file=out)
            return 2
        name, rest = rest[at + 1], rest[:at] + rest[at + 2:]
        if not NAME.match(name):
            print(f"`{name}` is no name for a build: small letters, figures and dashes.", file=out)
            return 2
    read = planned.load(folder)
    machine = machine or machinery.Machine(read["project"])
    try:
        read, machine, of_tree = home_of(read, machine)
        said = name if name is not None else of_tree
        read = named(read, said)
        others = sorted(each or OWN for each in builds_of(read, machine) if each != read["as"])
        if said is None and others:
            # From the project's folder with no name said, where the slice has several builds: which one this is, and how another is reached.
            this = f"`{read['as']}`" if read["as"] else OWN
            print(f"This is of the build begun last, {this} (branch {read['branch']}). The slice has others ({', '.join(others)}): `--as NAME` after the "
                  "command names one, and a command run inside a build's worktree is of that build.\n", file=out)
        if verb == "begin":
            if [each for each in rest if each != "--yes"]:
                print(__doc__, file=out)
                return 2
            return begin(read, machine, out, yes="--yes" in rest, name=said)
        if verb == "close":
            return close(read, machine, out)
        read, _tree, build, records = inside(read, machine)
        if verb == "note":
            if not 2 <= len(rest) <= 3:
                print(__doc__, file=out)
                return 2
            return note(read, records, rest[0], rest[1], rest[2] if len(rest) == 3 else "", out)
        if verb == "ground":
            forms = {(): 0, ("yes",): 1, ("free",): 2, ("made",): 3}
            if rest[:1] not in ([], ["yes"], ["free"], ["made"]) or len(rest) != (forms[tuple(rest[:1])] + bool(rest)):
                print(__doc__, file=out)
                return 2
            if not rest:
                return ground_said(read, _tree, out)
            if rest[0] == "yes":
                return ground_yes(read, _tree, rest[1], out)
            if rest[0] == "free":
                return ground_free(read, _tree, build, rest[1], rest[2], out)
            return ground_made(read, _tree, build, rest[1], rest[2], rest[3], out)
        if verb == "deliver":
            minutes = int(rest[1]) if len(rest) == 2 and rest[0] == "--minutes" and rest[1].isdigit() and int(rest[1]) > 0 else MINUTES
            code = deliver(read, build, records, out, minutes)
            if (load_json(records / DELIVERED) or {}).get("head") == head_of(build):
                learned(read)
            return code
        if verb == "links":
            return links(read, _tree, records, out)
        if verb == "mutation":
            mutated(read, build, records, out)
        elif verb == "check":
            checked(read, build, out, records)
        elif verb == "gates":
            gated(read, build, records, out)
        elif verb == "holds":
            held(read, build, records, out)
        elif verb == "screens":
            screened(read, build, records, out)
        elif verb == "smoke":
            if not all(ADDRESS.match(each) for each in rest):
                print(__doc__, file=out)
                return 2
            smoked(read, build, records, out, rest, machine)
        elif verb == "ready":
            return ready(read, build, records, out)
        elif verb == "read":
            return read_slice(read, build, records, out)
        return 0
    except (Stopped, machinery.Refused, reader.Refused) as error:
        print(f"Could not run: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
