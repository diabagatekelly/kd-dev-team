#!/usr/bin/env python3
"""What the builder of a slice runs: one script that records and checks, and never builds or decides.

The builder is the owner's own session, holding the whole plan, at work in a git worktree beside the project (the build's text: the `build` skill).
This script makes that worktree, keeps the builder's notes, and says what stands: the check on a clean copy, what holds each criterion and part,
what no test noticed, each screen beside its approved page. It starts one session only, the reader. SLICE is the slice's folder in the planning
folder, taken from the project's folder.

    python3 -I build.py begin SLICE [--yes] [--as NAME]
                                       checks this machine and the plan, changing nothing, and says what the owner's one yes covers. With the yes
                                       kept (`--yes`, on the owner's word, once), makes the build's worktree and branch and prints the folder to work
                                       in, the plan's documents in the order to read them, the shared pages, the facts to check and the stack's
                                       commands. `--as NAME` builds the slice a second time beside an earlier build (branch build/SLICE-NAME).
                                       A no here stops the build.
    python3 -I build.py note SLICE KIND "WHAT" ["WHY"]
                                       a note kept as it happens and drawn as notes.md: KIND is chose, disagreed, looked-up, set-aside, saved,
                                       missed, in-the-way or not-built (WHAT is then the plan's own name of what is not built, and WHY is needed).
    python3 -I build.py check SLICE    the stack's install and check on a clean copy of the head commit with a bare environment, as the code host
                                       runs them; beside it every change since the build's first commit to a tool's settings, a limit or an ignore
                                       list, and every mark in the build's lines that silences a check.
    python3 -I build.py holds SLICE    every criterion and every part of the design, with the test that names it and the code that builds it.
    python3 -I build.py mutation SLICE [--every]
                                       each small change to a line the build added, run against the fast tests: the changes no test noticed, and
                                       (where every test file is run on every change) the test files that notice nothing another does not.
    python3 -I build.py screens SLICE  each state of a screen the build saved, beside its approved page.
    python3 -I build.py ready SLICE    the four once more for the head commit: yes or no, kept with the commit.
    python3 -I build.py read SLICE     one reader, on the most capable model, in a clean copy without the plan: what they showed by running it.
    python3 -I build.py deliver SLICE [--minutes N]
                                       refused unless `ready` said yes of the head commit. The branch sent, the saved questions filed as issues,
                                       the pull request opened with the text the builder wrote, its checks watched.

Two commands refuse: `begin`, and `deliver` without a ready that said yes. Every other reports what it found and what to do next, and ends with 0
unless it could not run.
"""
import concurrent.futures
import copy as copying
import importlib.util
import json
import os
import pathlib
import re
import sys
import time

_HERE = pathlib.Path(__file__).resolve().parent
ROOT = _HERE.parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


steer = _load("steer", _HERE / "steer.py")          # and through it one copy of each script this one borrows from
conduct, start, requesting, sessions, allow, builder = steer.conduct, steer.start, steer.requesting, steer.sessions, steer.allow, steer.builder
end, reading = requesting.end, requesting.reading
YES, NO, UNSHOWN = steer.YES, steer.NO, steer.UNSHOWN

SHARED = ROOT / "shared"            # the pages every session that writes or changes code is given
PAGES = ("how-we-write-code.md", "how-we-write-tests.md", "how-a-question-is-handled.md")
GATES_UNDER = "## When a check says no"
BEGUN = "begun.json"                # beside the owner's yes, on their machine: the name this build goes by, where it has one
NOTES, NOTES_PAGE, PARTS, TEST_ONE, TEXT = "notes.jsonl", "notes.md", "parts.md", "test-one", "pull-request.md"
READY, MUTATED, SCREENED, DELIVERED = "ready.json", "mutation.json", "screens.json", "delivered.json"
SAVED_SCREENS = "screens"           # in the build's records: STATE.png (360 across, the window and not the whole page) or STATE.html, saved by the builder
KINDS = {"chose": "Chosen where the plan was silent", "disagreed": "Where two documents of the plan disagreed", "looked-up": "Facts looked up",
         "set-aside": "Questions set aside for the owner", "saved": "Saved for a later slice",
         "missed": "Core questions the plan should have answered", "in-the-way": "Where a script or a rule got in the way", "not-built": "Not built"}
NAME = re.compile(r"[a-z0-9][a-z0-9-]{0,30}$")
MARKER = "kd-saved:"                # the last line of an issue this script opened, so that none is opened twice
LABEL = "for a later slice"
MINUTES = 30                        # how long `deliver` watches the checks
BUDGET = 15 * 60                    # seconds: past this estimate, each change is run until one test file notices it, and not on every file
SLOW = 60                           # seconds: a test file slower than this alone is no fast test
CODE = builder.CODE_KINDS | {"vue", "svelte", "css", "scss", "html"}
# What a test file names where it starts or reaches something: such a file is no fast test, and no change is run against it.
STARTS = re.compile(end.STARTS.pattern + r"|\bchild_process\b|\bspawn\(|\bexec(?:File)?\(|\.listen\(|\bcreateServer\b|\bfetch\(|\bplaywright\b|\bpuppeteer\b"
                    r"|\bsupertest\b|\bhttp\.request\b|\bnet\.connect\b|\bselenium\b|\bWebDriver\b")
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


def named(read, name=""):
    """The reading of the plan for the build that goes by `name` ('' the slice's own build): its branch, and where its worktree is made."""
    name = name or begun(read).get("as", "")
    return {**read, "as": name, "branch": read["branch"] + (f"-{name}" if name else "")}


def place(read):
    """Where the build's worktree is made: beside the project, as the start makes it, and under its own name for a second build of a slice."""
    usual = start.worktree_place(read)
    return usual.with_name(f"{usual.name}-{read['as']}") if read.get("as") else usual


def records_in(read, tree):
    return pathlib.Path(tree) / start.BUILDING / read["folder"].name


def own(verb, read, *more):
    """This script's own command, as the session runs it."""
    return " ".join([f'python3 -I "{(_HERE / "build.py").as_posix()}"', verb, start.quoted(start.relative(read, read["folder"])), *more])


def inside(read, machine):
    """(the plan as read for this build, the worktree, the same machine in the worktree, the build's records there); Stopped where there is none."""
    read = named(read)
    tree = start.worktree_of(read, machine)
    if tree is None or not allow.yes_kept(allow.data_folder(), read["folder"]):
        raise Stopped(f"the build of {read['folder'].name} has not begun: there is no worktree on {read['branch']}. Next: {own('begin', read)}")
    records = records_in(read, tree)
    records.mkdir(parents=True, exist_ok=True)
    return read, tree, machine.within(tree), records


def head_of(build):
    code, said = build.git("rev-parse", "HEAD")
    if code != 0:
        raise Stopped(f"git could not say what the worktree's head is ({start.last(said)})")
    return said.strip()


def base_of(read, build):
    """The commit the build's branch left the default branch at, or '' where git cannot say."""
    default = start.default_branch(read, build)
    code, said = build.git("merge-base", default, "HEAD") if default else (1, "")
    return said.strip() if code == 0 else ""


def commits(build, base):
    code, said = build.git("rev-list", "--reverse", f"{base}..HEAD") if base else (1, "")
    return said.split() if code == 0 else []


def not_committed(build):
    """The files of the worktree that are in no commit yet, but the build's own records."""
    code, said = build.git("status", "--porcelain")
    return [line[3:] for line in said.splitlines() if line.strip() and not line[3:].startswith(start.BUILDING + "/")] if code == 0 else []


def bare(machine):
    """The same machine with a bare environment: what a system needs to run at all and to reach its packages, and no setting given by hand."""
    twin = copying.copy(machine)
    twin.environ = {**start.product_environ(machine.environ, {})[0], "GIT_TERMINAL_PROMPT": "0"}
    return twin


# --- begin ---------------------------------------------------------------------------------------------------------------------------

def check_place(read, machine):
    found = start.worktree_of(read, machine)
    where = place(read)
    if found is not None:
        return YES, f"the build's worktree is there already, at {found.as_posix()}, on {read['branch']}"
    if where.exists():
        return NO, f"{where.as_posix()} is there already and is no worktree of this build's: it is moved away by you, or the build given another name (`--as NAME`)"
    return YES, f"the build's worktree can be made at {where.as_posix()}, on the branch {read['branch']}, beside the project"


def looked(read, machine):
    """Every check of the machine and the plan, as the steering script makes them, in this build's own words."""
    found = []
    for what, answer, said, line in steer.looked(read, machine):
        if what == "the worktree" and read.get("as"):
            answer, said = check_place(read, machine)
        said = said.replace("first run at step 0, in the worktree, where it is proven held to the lockfile", "run by the builder in the worktree")
        said = said.replace("installed at step 0 by the stack's own command", "installed by the builder with the stack's own command")
        said = said.replace("each session of the build is started with it", "the build's one reader is started with it")
        found.append((what, answer, said, line))
    return found


def covers(read):
    install = start.command_of(read, "install")
    return [f"making the build's worktree at {place(read).as_posix()} and its branch {read['branch']}, on this machine",
            "everything this session does inside that worktree: writing, running, committing, and what the stack installs there"
            + (f" (`{install}`)" if install else ""),
            f"one reader's session, started by `read` in a clean copy: {steer.AS_YOU}",
            "the branch sent, the pull request opened, the saved questions filed as issues, and its checks watched, with your own `gh` and `git`"]


NOT_COVERED = "merging the pull request; anything deleted that the build did not make; anything outside the project; a question that is yours"


def documents(read, tree):
    """The plan's documents in the order to read them, as paths in the worktree: the project's, then the slice's as they were written."""
    planning, folder = read["planning"], read["folder"]
    at = lambda path: (pathlib.Path(tree) / start.relative(read, path)).as_posix()      # noqa: E731
    lines = ["Of the project:", *[f"- {at(path)}" for path in sorted(planning.iterdir()) if path.is_file()], "Of the slice, in the order they were written:"]
    for path in sorted(folder.iterdir()):
        if path.is_file():
            lines.append(f"- {at(path)}")
        elif path.is_dir():
            held = sum(1 for each in path.rglob("*") if each.is_file())
            lines.append(f"- {at(path)}/ ({held} files, read where a document names one)")
    return lines


def facts(read):
    """Each fact the plan gives about this machine or an outside service, with its check where the plan has one."""
    sections = read["stacked_"]["sections"]
    lines = [f"- {need['what']} {need['version']}: `{need['check']}`" for need in start.stack.machine_needs(sections)]
    for row in start.stack.setup_rows(sections.get(start.stack.SETUP, [])):
        if not row["nothing"]:
            check = row["fields"].get("check", "")
            lines.append(f"- {row['says']}: " + (f"`{check}`" if check else "the plan gives no check of it"))
    lines += [f"- the plan's open facts, each as it was read or tested: {start.relative(read, path)}"
              for path in sorted(read["folder"].glob("[0-9]*_open-facts.md"))]
    return lines or ["- the plan names none with a check"]


def make(read, machine):
    """The build's worktree made on its branch, from the default branch where the branch is not there yet: (its path, '') or (None, why)."""
    where = place(read)
    there = machine.git("rev-parse", "-q", "--verify", f"refs/heads/{read['branch']}")[0] == 0
    default = start.default_branch(read, machine)
    if not there and default is None:
        return None, "no default branch with a commit is known here: the plan is merged first"
    where.parent.mkdir(parents=True, exist_ok=True)
    code, said = machine.git("worktree", "add", *([str(where), read["branch"]] if there else ["-b", read["branch"], str(where), default]))
    return (where, "") if code == 0 else (None, f"git could not make the build's worktree at {where.as_posix()} ({start.last(said)})")


def earlier(read, tree):
    """Whether the worktree found on the build's branch holds a build the stepped scripts made (a step opened, or its end reached)."""
    records = records_in(read, tree)
    steps = (load_json(records / "register.json") or {}).get("steps")
    return bool(steps) or any((records / name).is_file() for name in ("conducted.json", "end.json"))


def adopt(read, machine, tree):
    """A branch the stack's proof left before the plan's merge, put on the plan as merged: its commits carried from the plan as it was laid
    (`refs/kd/plan`) onto the default branch. '' where the branch stands on the default branch (already, or now), else why it does not."""
    default, build = start.default_branch(read, machine), machine.within(tree)
    if default is None or build.git("merge-base", "--is-ancestor", default, "HEAD")[0] == 0:
        return ""
    code, laid = build.git("rev-parse", "-q", "--verify", start.LAID + "^{commit}")
    if code != 0 or build.git("merge-base", "--is-ancestor", laid.strip(), "HEAD")[0] != 0:
        return f"the branch {read['branch']} does not stand on {default}, and is not the one the stack's proof left"
    code, said = build.git("rebase", "-q", "--onto", default, laid.strip())
    if code != 0:
        build.git("rebase", "--abort")
        return f"what the stack's proof left on {read['branch']} does not go onto {default} on its own ({start.last(said)}): the branch is as it was"
    return ""


def begin(read, machine, out, yes=False, name=""):
    if name and not NAME.match(name):
        print(f"`{name}` is no name for a build: small letters, figures and dashes.", file=out)
        return 2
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
    if allow.yes_kept(allow.data_folder(), read["folder"]) is None:
        if not yes:
            print("\nThe owner's one yes covers all of this, and nothing of it is asked again:", file=out)
            for each in covers(read):
                print(f"- {each}", file=out)
            print(f"Still theirs when it comes: {NOT_COVERED}.", file=out)
            print(f"\nNo: nothing is made before the owner's yes. Next: ask them once, saying the above; on their yes, {own('begin', read, '--yes')}", file=out)
            return 1
        folder = data_of(read)
        folder.mkdir(parents=True, exist_ok=True)
        start.write(folder / allow.YES, json.dumps({"slice": read["folder"].resolve().as_posix(), "at": start.now(), "covers": covers(read),
                                                    "not covered": NOT_COVERED, "holds": steer.holds(read)}, indent=2, ensure_ascii=False) + "\n")
    tree = start.worktree_of(read, machine)
    if tree is None:
        tree, why = make(read, machine)
        if tree is None:
            print(f"\nNo: {why}. Next: put that right, then {own('begin', read)}", file=out)
            return 1
    if not begun(read):
        # A worktree this script did not begin: an earlier build's is never built over, and the stack's proof's is put on the plan as merged.
        why = (f"{pathlib.Path(tree).as_posix()} holds an earlier build of this slice, on {read['branch']}" if earlier(read, tree) else adopt(read, machine, tree))
        if why:
            print(f"\nNo: {why}. Next: build the slice beside it under a name of its own, {own('begin', read, '--as', 'NAME')}", file=out)
            return 1
    start.exclude_building(machine)
    data_of(read).mkdir(parents=True, exist_ok=True)
    start.write(data_of(read) / BEGUN, json.dumps({"as": read["as"], "branch": read["branch"], "at": begun(read).get("at") or start.now()}, indent=2) + "\n")
    records = records_in(read, tree)
    records.mkdir(parents=True, exist_ok=True)
    if not (records / PARTS).is_file():
        start.write(records / PARTS, "".join(f"- {part} ({title}): \n" for part, title in start.parts(read).items()))
    print(f"\nYes. Work in: {pathlib.Path(tree).as_posix()}  (branch {read['branch']})", file=out)
    print("\nThe shared pages, read first: they are rules for all of this work.", file=out)
    for page in PAGES:
        print(f"- {(SHARED / page).as_posix()}", file=out)
    print("\nThe plan, read whole, in this order:", file=out)
    for line in documents(read, tree):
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
    print(f"- {TEST_ONE}: one line, the command that runs one test file alone, with {{file}} where its path goes (`mutation` reads it)", file=out)
    print(f"- {SAVED_SCREENS}/STATE.png or STATE.html: each state of a screen as the product shows it, 360 across (`screens` reads them)", file=out)
    print(f"- {TEXT}: the pull request's text, its title the first line (`deliver` reads it)", file=out)
    print("\nThis script's commands, each run as written:", file=out)
    for verb, more in (("note", ('KIND "WHAT" "WHY"',)), ("check", ()), ("holds", ()), ("mutation", ()), ("screens", ()), ("ready", ()), ("read", ()), ("deliver", ())):
        print(f"  {own(verb, read, *more)}", file=out)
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
        kept.write(json.dumps({"kind": kind, "what": what.strip(), "why": why.strip(), "at": start.now()}, ensure_ascii=False) + "\n")
    notes = notes_of(records)
    start.write(records / NOTES_PAGE, notes_page(read, notes))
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


def settings_changed(build, first):
    """Every change since the build's first commit to a tool's settings, a limit or an ignore list, a line each."""
    code, said = build.git("diff", "--name-status", "--no-renames", first, "HEAD")
    found = []
    for line in said.splitlines() if code == 0 else []:
        how, _tab, path = line.partition("\t")
        was, now = (build.git("show", f"{first}:{path}")[1] if how != "A" else ""), (build.git("show", f"HEAD:{path}")[1] if how != "D" else "")
        word = {"A": "added", "D": "removed"}.get(how, "changed")
        if SETTINGS.search(path):
            found.append(f"{path}: {word}")
        elif path.rsplit("/", 1)[-1] == "package.json":
            scripts = [(load_text(each) or {}).get("scripts") or {} for each in (was, now)]
            moved = sorted(name for name in {*scripts[0], *scripts[1]} if scripts[0].get(name) != scripts[1].get(name))
            if moved:
                found.append(f"{path}: its scripts changed ({', '.join(moved)})")
        elif path.rsplit("/", 1)[-1] == "pyproject.toml" and tool_sections(was) != tool_sections(now):
            found.append(f"{path}: a tool's settings changed (`[tool...]`)")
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
    planning, found, path, at = start.relative(read, read["planning"]) + "/", [], "", 0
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


def checked(read, build, out):
    """The check on a clean copy of the head, said on `out`: {"commit", "passed", "settings", "silenced"}."""
    head, base = head_of(build), base_of(read, build)
    install, check = start.command_of(read, "install"), start.command_of(read, "check")
    if not check:
        raise Stopped("the stack names no check command under `## Commands`: that goes back to the stack stage")
    loose = not_committed(build)
    if loose:
        print(f"{len(loose)} files of the worktree are in no commit (the first: {loose[0]}): the check is of the commit {head[:7]}, as the code host will have it.", file=out)
    clean = bare(build)
    with end.clean_copy(build, head) as copy:
        code, said = clean.shell(install, timeout=1800, at=copy) if install else (0, "")
        if code != 0:
            print(f"The install (`{install}`) failed on a clean copy of {head[:7]} with nothing set: it ended with {code}.\n{start.last(said, 1500)}", file=out)
            passed, said = False, said
        else:
            code, said = clean.shell(check, timeout=3600, at=copy)
            passed = code == 0
            print(f"The check (`{check}`) on a clean copy of {head[:7]}, with a bare environment: " + ("passed." if passed else f"FAILED, ended with {code}."), file=out)
            if not passed:
                print(start.last(said, 3000), file=out)
    if not passed:
        lines = gate_lines(said)
        for gate, to_do in lines:
            print(f"- {gate}: {to_do}", file=out)
        if not lines:
            print(f"What to do when a check says no: {(SHARED / PAGES[0]).as_posix()} (\"{GATES_UNDER.lstrip('# ')}\")", file=out)
    made = commits(build, base)
    settings = settings_changed(build, made[0]) if len(made) > 1 else []
    marks = silenced(read, build, base) if base else []
    print(f"Changed since the build's first commit, of a tool's settings, a limit or an ignore list: {len(settings)}.", file=out)
    for each in settings:
        print(f"- {each}", file=out)
    print(f"Marks in the build's lines that silence a check or skip a test: {len(marks)}.", file=out)
    for each in marks:
        print(f"- {each}", file=out)
    if settings or marks:
        print("A gate is never passed by changing the gate: each of these is put back and the code mended, or said in the notes with its reason.", file=out)
    if not passed:
        print(f"Next: mend the code in the worktree, commit, and {own('check', read)}", file=out)
    return {"commit": head, "passed": passed, "settings": settings, "silenced": marks}


# --- holds ---------------------------------------------------------------------------------------------------------------------------

def naming(name):
    """How a test names a criterion: its name as the plan writes it, the space around a `/` as it comes."""
    return re.compile(r"(?<![\w.])" + r"\s*/\s*".join(re.escape(part.strip()) for part in name.split("/")) + r"(?![\w]|\.\d|\s*/\s*\w)")


def criteria(read):
    """Every criterion of the plan, one each: [{"name", "names": every name a test may give it, "homes"}]. The plan's rows are one an answer, and
    an answer may carry several criteria, drawn each under a name of its own (`GROUP / A7.8`): each of those is listed apart, so that a test
    naming the answer alone holds none of them. An answer's single criterion goes by its drawn name, its short form (`A7.8`) or the answer's own
    (`A7`); an answer the design gives a home, with no criterion of its own, goes by the answer's."""
    rows, _wrong = start.rows(read)
    drawn = {}
    for line in start.plan_.criteria(read)[1]:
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


def held(read, build, records, out):
    """What holds each criterion and each part, said on `out`: {"missing": [each thing with neither a test or code nor a note]}."""
    rows, notes = criteria(read), notes_of(records)
    tests = [path for path in builder.files(build) if start.TESTS.search(path) and path.rsplit(".", 1)[-1].lower() in CODE
             and not path.startswith(start.BUILDING + "/")]
    texts = {path: start.text_of({"project": build.project}, path) or "" for path in tests}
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
    parts = start.parts(read)
    print(f"\nThe parts of the design: {len(parts)}.", file=out)
    for part, title in parts.items():
        files = table.get(part) or []
        if said_in_notes(notes, part, ("not-built",)):
            apart.append(part)
        elif not files:
            missing.append(part)
        print(f"- {part} ({title}): " + (", ".join(files) if files else ("noted as not built" if part in apart else "NO CODE IS WRITTEN BESIDE IT")), file=out)
    print(f"\nHeld: {len(rows) + len(parts) - len(missing) - len(apart)}. Noted as not built: {len(apart)}. With neither: {len(missing)}"
          + (f" ({', '.join(missing)})." if missing else "."), file=out)
    if missing:
        print(f"Next: a criterion is named by its test as it is named above (in the test's name or a comment beside it; `A7.8` is enough for `GROUP / A7.8`); a part's files are written beside it in "
              f"{(records / PARTS).as_posix()}; and what is not built is said: {own('note', read, 'not-built', 'NAME', 'WHY')}", file=out)
    return {"missing": missing, "not built": apart}


# --- mutation ------------------------------------------------------------------------------------------------------------------------

def one_command(build, records):
    """The command that runs one test file alone, with {file} for its path: the builder's own line, else what the stack's proof left in the commits."""
    path = pathlib.Path(records) / TEST_ONE
    if path.is_file() and path.read_text(encoding="utf-8").strip():
        return path.read_text(encoding="utf-8").strip().splitlines()[0].strip()
    entries = load_json(build.project / start.ENTRIES) or {}
    entry = entries.get(start.TEST_ONE)
    return (entry.get("value", "") if isinstance(entry, dict) else entry if isinstance(entry, str) else "").strip()


def sizes(build, read):
    """(the lines of the tests, the lines of the product's code): lines that are not blank, of the files of code the worktree holds."""
    counted = [0, 0]
    for path in builder.files(build):
        if path.rsplit(".", 1)[-1].lower() in CODE and not builder.no_code(read, path):
            text = start.text_of({"project": build.project}, path) or ""
            counted[0 if start.TESTS.search(path) else 1] += sum(1 for line in text.splitlines() if line.strip())
    return counted[0], counted[1]


def run_files(machine, copy, command, files, limits, workers, until_one=False):
    """Each test file run alone in the copy, side by side: {file: (how it ended, its seconds)}. With `until_one`, a batch at a time, stopped at the
    first batch in which a file failed."""
    def run(test):
        began = time.monotonic()
        code, _said = machine.shell(builder.placed(command, test), timeout=limits.get(test, SLOW), at=copy)
        return test, (code, time.monotonic() - began)

    found = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for at in range(0, len(files), workers if until_one else len(files) or 1):
            found.update(pool.map(run, files[at:at + (workers if until_one else len(files))]))
            if until_one and any(code != 0 for code, _seconds in found.values()):
                break
    return found


def mutated(read, build, records, out, every=False):
    """The build's lines changed one at a time against the fast tests, said on `out` and kept: {"commit", "measured", "survivors", "repeats", ...}."""
    head, base = head_of(build), base_of(read, build)
    tests_, product = sizes(build, read)
    ratio = f"Test lines for each line of the product's code: {tests_ / product:.2f} ({tests_} to {product}). About the same is usual; half as much again is a sign to look for repeats." if product else ""
    command = one_command(build, records)

    def unmeasured(why, next_):
        print(f"Not measured: {why}. Next: {next_}", file=out)
        if ratio:
            print(ratio, file=out)
        return {"commit": head, "measured": False, "why": why}

    if not command or "{file}" not in command:
        return unmeasured("no command runs one test file alone", f"write it on one line in {(records / TEST_ONE).as_posix()}, with {{file}} where the "
                          f"test file's path goes, then {own('mutation', read)}")
    install = start.command_of(read, "install")
    workers = max(1, min(8, (os.cpu_count() or 2) - 2))
    clean = bare(build)
    with end.clean_copy(build, head) as copy:
        there = {"project": copy, "planning": copy / start.relative(read, read["planning"])}
        if install and clean.shell(install, timeout=1800, at=copy)[0] != 0:
            return unmeasured(f"the install (`{install}`) failed on a clean copy", own("check", read))
        named_ = [path for path in builder.among_tests_at(build, there, head) if builder.named_test(path)]
        slow = [path for path in named_ if STARTS.search(start.text_of(there, path) or "")]
        alone = run_files(clean, copy, command, [path for path in named_ if path not in slow], {}, workers)
        fast = sorted(path for path, (code, seconds) in alone.items() if code == 0 and seconds < SLOW)
        left = sorted(path for path in alone if path not in fast)
        if not fast:
            return unmeasured(f"no fast test file passes alone on a clean copy by `{command}` ({len(left)} failed or were slow, {len(slow)} start or reach something)",
                              f"run one by hand in the worktree to see why, then {own('mutation', read)}")
        typed = []
        changes, _left, _unknown = builder.changes(there, build, base, head, typed)
        limits = {path: max(20, 5 * alone[path][1]) for path in fast}
        estimate = len(changes) * sum(alone[path][1] for path in fast) / workers
        whole = every or estimate <= BUDGET
        print(f"{len(changes)} small changes to the lines the build added, against {len(fast)} fast test files run one at a time by `{command}`"
              + (f" ({len(slow)} test files start or reach something and {len(left)} failed or were slow alone: no change is run against them)" if slow or left else "")
              + (". Every file is run on every change." if whole else f". Each change is run until one file notices it: every file on every change would take about "
                 f"{estimate / 60:.0f} minutes (`--every` does it)."), file=out, flush=True)
        notices, survivors, late, order, began = {}, [], 0, list(fast), time.monotonic()
        for change in changes:
            path = copy / change["path"]
            was = path.read_bytes()
            try:
                with open(path, "w", encoding="utf-8", newline="") as changed_:
                    changed_.write(change["text"])
                ran = run_files(clean, copy, command, order, limits, workers, until_one=not whole)
            finally:
                path.write_bytes(was)
            noticed = sorted(test for test, (code, _seconds) in ran.items() if code != 0)
            late += any(code == 124 for code, _seconds in ran.values())
            notices[change["id"]] = noticed
            if not noticed:
                survivors.append({key: change[key] for key in ("id", "path", "line", "kind", "was", "becomes")})
            elif not whole:
                order.sort(key=lambda test: -sum(test in each for each in notices.values()))
    print(f"Noticed by a test: {len(changes) - len(survivors)} of {len(changes)}" + (f" ({late} of them only by a test that ran out of time)" if late else "")
          + f". No test noticed: {len(survivors)}. It took {(time.monotonic() - began) / 60:.1f} minutes.", file=out)
    for each in survivors:
        print(f"- {each['id']} {each['path']}:{each['line']} ({each['kind']}): `{each['was']}`" + (f" became `{each['becomes']}`" if each["becomes"] is not None else " was removed"), file=out)
    if survivors:
        print("Each is a question about the tests: a rule no test holds gets its one test; a change no person could observe is said: "
              + own("note", read, "chose", '"ID: no person could observe it"', '"WHY"'), file=out)
    repeats = None
    if whole:
        repeats = sorted(test for test in fast if all(any(other != test for other in noticed) for noticed in notices.values() if test in noticed))
        print(f"Test files that notice nothing another test file does not: {len(repeats)} of {len(fast)}.", file=out)
        for test in repeats:
            print(f"- {test}: " + ("noticed no change at all" if not any(test in noticed for noticed in notices.values()) else "every change it noticed, another file noticed too"), file=out)
        if repeats:
            print("Measured by file, not by test: look inside each for the tests that repeat another, and delete or fold them. A criterion's one test through "
                  "the product is never among these (it starts the product, and no change is run against it), and is kept.", file=out)
    else:
        print("Test files that notice nothing another does not: not measured (each change was run only until one file noticed it).", file=out)
    if ratio:
        print(ratio, file=out)
    record = {"commit": head, "measured": True, "changes": len(changes), "survivors": survivors, "repeats": repeats, "every file on every change": whole,
              "fast": fast, "not run against": sorted([*slow, *left]), "types left alone": len(typed), "test lines": tests_, "product lines": product, "at": start.now()}
    start.write(records / MUTATED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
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


def differing(one, other):
    """(the share of the pixels that differ, the first and last row that do) of two pictures of one size."""
    (width, height, first), (_width, _height, second) = one, other
    rows = [row for row in range(height) if first[row * width * 4:(row + 1) * width * 4] != second[row * width * 4:(row + 1) * width * 4]]
    moved = sum(1 for row in rows for at in range(row * width * 4, (row + 1) * width * 4, 4)
                if any(abs(first[at + each] - second[at + each]) > end.CHANNEL for each in range(4)))
    return moved / (width * height or 1), (rows[0], rows[-1]) if rows else (0, 0)


def screened(read, build, records, out):
    """Each state's saved screen beside its approved page, said on `out` and kept: {"commit", "measured", "states": {state: what stands}}."""
    head, pages, notes = head_of(build), approved(read), notes_of(records)
    if not start.has_screens(read) or not pages:
        print("The slice has no screen with an approved page: nothing to compare.", file=out)
        return {"commit": head, "measured": True, "states": {}}
    saved, drawn = records / SAVED_SCREENS, records / SAVED_SCREENS / "compared"
    drawn.mkdir(parents=True, exist_ok=True)
    states = {}
    for state, page in pages.items():
        ours = next((saved / f"{state}{ending}" for ending in (".png", ".html") if (saved / f"{state}{ending}").is_file()), None)
        if ours is None:
            states[state] = "noted" if said_in_notes(notes, state) else "not saved"
            continue
        theirs = drawn / f"{state}-approved.png"
        ok, said = end.capture(page, theirs)
        if ok and ours.suffix == ".html":
            ok, said = end.capture(ours, drawn / f"{state}-built.png")
            ours = drawn / f"{state}-built.png"
        if not ok:
            states[state] = f"not measured: {said}"
            continue
        try:
            one, other = end.pixels(theirs), end.pixels(ours)
        except (OSError, ValueError) as error:
            states[state] = f"not measured: a picture could not be read ({error})"
            continue
        if one[:2] != other[:2]:
            states[state] = f"sizes differ: the approved page is {one[0]}x{one[1]} and yours {other[0]}x{other[1]} (save the window 360 across, at scale 1, not the whole page)"
        elif end.no_difference(one, other):
            states[state] = "the same"
        else:
            share, (top, bottom) = differing(one, other)
            states[state] = f"differs on {share:.1%} of the picture, between rows {top} and {bottom}: {theirs.as_posix()} beside {ours.as_posix()}"
    print(f"The states of a screen with an approved page: {len(pages)}.", file=out)
    for state, stands in states.items():
        print(f"- {state} ({pages[state].name}): {stands}", file=out)
    unsaved = [state for state, stands in states.items() if stands == "not saved"]
    if any(stands.startswith("differs") for stands in states.values()):
        print("A picture that differs is looked at, the two side by side: an example's own words and figures differ rightly; a colour, a space, a size or "
              "a part missing is mended, or said with its reason: " + own("note", read, "chose", '"STATE: what differs"', '"WHY"'), file=out)
    if unsaved:
        print(f"Next: save each of {', '.join(unsaved)} as the product shows it, {(saved / 'STATE.png').as_posix()} (the window 360 across, at scale 1) or "
              f"STATE.html, then {own('screens', read)}; a state not built is said: {own('note', read, 'not-built', 'STATE', 'WHY')}", file=out)
    record = {"commit": head, "measured": not any(stands.startswith("not measured") for stands in states.values()), "states": states, "at": start.now()}
    start.write(records / SCREENED, json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


# --- ready ---------------------------------------------------------------------------------------------------------------------------

def ready(read, build, records, out):
    """The four once more for the head commit, yes or no, kept with the commit. The mutation and the screens are measured again only where the
    head moved since they were: a mutation takes minutes."""
    head, notes, why = head_of(build), None, []
    print("== check", file=out)
    check = checked(read, build, out)
    print("\n== holds", file=out)
    holds_ = held(read, build, records, out)
    print("\n== mutation", file=out)
    mutation = load_json(records / MUTATED)
    if not mutation or mutation.get("commit") != head:
        mutation = mutated(read, build, records, out)
    else:
        print(f"Measured on this commit already: {len(mutation['survivors'])} of {mutation['changes']} changes no test noticed.", file=out)
    print("\n== screens", file=out)
    screens = screened(read, build, records, out)
    notes = notes_of(records)
    loose = not_committed(build)
    if loose:
        why.append(f"{len(loose)} files are in no commit (the first: {loose[0]})")
    if not check["passed"]:
        why.append("the check fails on a clean copy")
    if holds_["missing"]:
        why.append(f"{len(holds_['missing'])} criteria or parts have neither a test or code nor a note")
    if not mutation.get("measured"):
        why.append(f"the mutation was not measured ({mutation.get('why', '')})")
    else:
        open_ = [each["id"] for each in mutation["survivors"] if not said_in_notes(notes, each["id"], ("chose",))]
        if open_:
            why.append(f"{len(open_)} changes no test noticed have neither a test nor a note ({', '.join(open_[:5])}{'...' if len(open_) > 5 else ''})")
    unsaved = [state for state, stands in screens["states"].items() if stands == "not saved"]
    if unsaved:
        why.append(f"{len(unsaved)} states of a screen were not saved ({', '.join(unsaved)})")
    start.write(records / READY, json.dumps({"commit": head, "yes": not why, "why": why, "at": start.now()}, indent=2, ensure_ascii=False) + "\n")
    print("\n== ready", file=out)
    if why:
        print(f"No, of {head[:7]}: " + "; ".join(why) + f". Next: mend each, commit, and {own('ready', read)}", file=out)
    else:
        print(f"Yes, of {head[:7]}. Next: {own('read', read)}, mend what the reader shows inside the slice, then {own('deliver', read)}", file=out)
    return 0


# --- the reader ----------------------------------------------------------------------------------------------------------------------

def read_slice(read, build, records, out):
    """One reader in a clean copy without the plan, on the most capable model: what they showed by running it, said on `out`."""
    head, folder = head_of(build), records / "read"
    number = 1 + max([int(path.name) for path in folder.glob("[0-9]*") if path.name.isdigit()], default=0)
    room = folder / str(number)
    cold, given = room / "copy", room / "out"
    (given / "work").mkdir(parents=True, exist_ok=True)
    reading.cold({**read, "project": build.project, "planning": build.project / start.relative(read, read["planning"])}, cold)
    start.write(given / "findings.jsonl", "")
    missing, text = sessions.fill(conduct.TEXT_OF["cold"].read_text(encoding="utf-8"), {
        "helper": "none is laid: the project's own tools, or a small script of your own", "out": given.as_posix(), "scripts": _HERE.as_posix(),
        "outside": "What the README says of it, and nothing else is known here: where the README does not say how the outside system is stood in for, that is a finding."})
    if missing:
        raise Stopped(f"the reader's text has places this script does not fill ({', '.join(missing)})")
    print(f"One reader, in a clean copy of {head[:7]} without the plan ({cold.as_posix()}). It can take a quarter of an hour.", file=out, flush=True)
    code, seconds = conduct.session(steer.session_command(room), cold, {**build.environ, "KD_MODEL": sessions.OPUS, "KD_READER_SESSION": "1"}, room / "session", text,
                                    sessions.STALL_MINUTES)
    try:
        findings = [finding for _at, finding in reading.read_findings(given / "findings.jsonl")]
    except reading.Refused as error:
        raise Stopped(f"the reader's findings could not be read ({error}). Next: {own('read', read)}") from None
    shown = [each for each in findings if each["ran"]]
    start.write(folder / "findings.jsonl", "".join(json.dumps(each, ensure_ascii=False) + "\n" for each in shown))
    print(f"The reader ended ({'at its minutes' if code is None else code}) after {seconds / 60:.0f} minutes: {len(shown)} findings shown by running it"
          + (f", and {len(findings) - len(shown)} it did not run, which are not kept" if len(findings) != len(shown) else "") + ".", file=out)
    for each in shown:
        print(f"- {'GRAVE: ' if each['grave'] else ''}{each['place']}: {each['meets']}\n    shown by: {each['command']}", file=out)
    if shown:
        print(f"Next: what is inside the slice is mended in one batch, each fix a test that fails on it first and nothing the finding does not name; what "
              f"belongs to a later slice is filed: {own('note', read, 'saved', 'WHAT', 'WHY')}. Then {own('ready', read)}", file=out)
    else:
        print(f"Next: {own('deliver', read)}", file=out)
    return 0


# --- delivery ------------------------------------------------------------------------------------------------------------------------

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
    code, said = requesting.host(machine, requesting.GH, "issue", "list", "--state", "open", "--limit", "200", "--json", "url,body")
    open_ = load_list(said) if code == 0 else []
    labelled = requesting.host(machine, requesting.GH, "label", "create", LABEL, "--force", "--description", "saved while an earlier slice was built")[0] == 0
    for each in todo:
        line = each["body"].strip().splitlines()[-1]
        there = next((one.get("url", "") for one in open_ if line in str(one.get("body", "")).splitlines()), "")
        if not there:
            path = records / f"issue-{each['key']}.md"
            start.write(path, each["body"])
            create = ["issue", "create", "--title", each["title"], "--body-file", str(path)]
            code, said = requesting.host(machine, requesting.GH, *create, "--label", LABEL) if labelled else (1, "")
            if code != 0:
                code, said = requesting.host(machine, requesting.GH, *create)
            if code != 0:
                print(f"- the code host did not take the issue \"{each['title']}\" ({start.last(said)}): it is kept in {path.as_posix()}, and `deliver` run again opens it", file=out)
                continue
            there = start.last(said)
        made[each["key"]] = there
        start.write(records / DELIVERED, json.dumps({**kept, "issues": made}, indent=2) + "\n")
    return made


def load_list(said):
    try:
        held_ = json.loads(said)
    except ValueError:
        return []
    return held_ if isinstance(held_, list) else []


def deliver(read, build, records, out, minutes=MINUTES):
    head = head_of(build)
    said_ready = load_json(records / READY) or {}
    if not said_ready.get("yes") or said_ready.get("commit") != head or not_committed(build):
        print(f"REFUSED: `ready` has not said yes of {head[:7]}, the worktree's head" + (" (files are in no commit)" if not_committed(build) else "")
              + f". Next: {own('ready', read)}", file=out)
        return 1
    text = (records / TEXT).read_text(encoding="utf-8").strip() if (records / TEXT).is_file() else ""
    if not text:
        print(f"REFUSED: the pull request has no text yet. Next: write it in {(records / TEXT).as_posix()}, its title the first line, for someone about to "
              f"try the slice (the build's text says what it holds), then {own('deliver', read)}", file=out)
        return 1
    first, _line, rest = text.partition("\n")
    title, body = (first.lstrip("# ").strip(), rest.strip()) if first.startswith("#") or len(first) <= 100 else (conduct.start.plan_.title(read), text)
    default = start.default_branch(read, build)
    code, said = build.git("push", "-q", "origin", f"refs/heads/{read['branch']}:refs/heads/{read['branch']}")
    if code != 0:
        print(f"The branch could not be sent ({start.last(said)}). Next: see that the remote is reached from here, then {own('deliver', read)}", file=out)
        return 1
    notes = notes_of(records)
    made = file_issues(build, records, issues_of(read, notes), out)
    filed = "".join(f"- {url}\n" for url in made.values() if url)
    whole = body + ("\n\n## Filed for a later slice\n\n" + filed if filed else "") + "\n\n" + notes_page(read, notes).replace("# Notes from", "## Notes from", 1).replace("\n## ", "\n### ")
    start.write(records / "body.md", whole)
    code, said = requesting.host(build, requesting.GH, "pr", "list", "--head", read["branch"], "--state", "open", "--json", "number,url")
    listed = load_list(said) if code == 0 else []
    if listed:
        code, said = requesting.host(build, requesting.GH, "pr", "edit", read["branch"], "--title", title, "--body-file", str(records / "body.md"))
        url = listed[0].get("url", "")
    else:
        code, said = requesting.host(build, requesting.GH, "pr", "create", "--base", default or "main", "--head", read["branch"], "--title", title,
                                     "--body-file", str(records / "body.md"))
        url = start.last(said)
    if code != 0:
        print(f"The code host did not take the pull request ({start.last(said)}): the branch is sent. Next: {own('deliver', read)}", file=out)
        return 1
    kept = load_json(records / DELIVERED) or {}
    held_ = {**kept, "url": url, "branch": read["branch"], "into": default or "main", "head": head, "at": start.now(), "again": bool(listed), "issues": made}
    start.write(records / DELIVERED, json.dumps(held_, indent=2) + "\n")
    start.write(records / requesting.OPENED, json.dumps(held_, indent=2) + "\n")
    print(f"The pull request is {'brought up to date' if listed else 'opened'}: {url}  ({len(made)} saved questions filed as issues)", file=out, flush=True)
    try:
        green, lines = requesting.watch({**read, "made": records}, build, requesting.GH, minutes)
    except requesting.Refused as error:
        print(f"Its checks could not be watched ({error}). Next: {own('deliver', read)}", file=out)
        return 0
    print(lines[0] if lines else "No check said anything.", file=out)
    if not green:
        red = sorted(records.glob("red-*.txt"))
        print("Not green. " + (f"The failing lines are kept in {red[-1].as_posix()}. " if red and "Red on" in (lines[0] if lines else "") else "")
              + f"A red check is yours to mend, without asking: mend the code, commit, {own('ready', read)}, then {own('deliver', read)}", file=out)
    return 0


# --- the command ---------------------------------------------------------------------------------------------------------------------

VERBS = ("begin", "note", "check", "holds", "mutation", "screens", "ready", "read", "deliver")


def main(arguments, out=sys.stdout, machine=None):
    if not arguments or arguments[0] not in VERBS or len(arguments) < 2:
        print(__doc__, file=out)
        return 0 if not arguments else 2
    verb, folder, rest = arguments[0], arguments[1], arguments[2:]
    if start.questions.absent(folder):
        print(start.questions.absent(folder), file=out)
        return 1
    read = start.load(folder)
    machine = machine or steer.Machine(read["project"])
    try:
        if verb == "begin":
            name = rest[rest.index("--as") + 1] if "--as" in rest and rest.index("--as") + 1 < len(rest) else ""
            if [each for each in rest if each not in ("--yes", "--as", name)] or ("--as" in rest and not name):
                print(__doc__, file=out)
                return 2
            return begin(read, machine, out, yes="--yes" in rest, name=name)
        read, _tree, build, records = inside(read, machine)
        if verb == "note":
            if not 2 <= len(rest) <= 3:
                print(__doc__, file=out)
                return 2
            return note(read, records, rest[0], rest[1], rest[2] if len(rest) == 3 else "", out)
        if verb == "deliver":
            minutes = int(rest[1]) if len(rest) == 2 and rest[0] == "--minutes" and rest[1].isdigit() and int(rest[1]) > 0 else MINUTES
            return deliver(read, build, records, out, minutes)
        if verb == "mutation":
            mutated(read, build, records, out, every=rest == ["--every"])
        elif verb == "check":
            checked(read, build, out)
        elif verb == "holds":
            held(read, build, records, out)
        elif verb == "screens":
            screened(read, build, records, out)
        elif verb == "ready":
            return ready(read, build, records, out)
        elif verb == "read":
            return read_slice(read, build, records, out)
        return 0
    except (Stopped, steer.Refused, start.Refused, end.Refused, reading.Refused) as error:
        print(f"Could not run: {error}", file=out)
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
