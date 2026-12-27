#!/usr/bin/env python3
"""The plan of a slice as the build reads it: read by planning's own readers, the stack's commands, the criteria and the design's parts, which
files are code, and every check of the machine and the plan before the build begins, each a yes, a no or not shown with a plain sentence. It
changes nothing.

No command of its own: `build.py` runs it, on the machine `machinery.py` stands for. No model, no cost.
"""
import importlib.util
import json
import pathlib
import platform
import re
import shlex

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


plan_ = _load("plan", _HERE.parent / "plan" / "plan.py")
readiness = plan_.readiness
stack, design, answers, questions, screens = readiness.stack, readiness.design, readiness.answers, readiness.questions, readiness.screens
one = design.one
machinery = _load("machinery", _HERE / "machinery.py")
Refused, BUILDING, relative, last = machinery.Refused, machinery.BUILDING, machinery.relative, machinery.last
worktree_of, worktree_place, tracked_above = machinery.worktree_of, machinery.worktree_place, machinery.tracked_above

YES, NO, LATER, UNSHOWN = "yes", "no", "later", "not shown"


TESTS = re.compile(r"(^|[/_.-])(tests?|specs?|helpers?|fixtures?|conftest|testing)([/_.-]|$)", re.I)
ANSWER_ONLY = "an answer with no criterion of its own: the screens stage was not asked which state shows it"


def load(folder):
    """The plan of the slice, read by planning's own readers, and where the build's own files go."""
    read = plan_.load(folder)
    folder = read["folder"]
    project = design.project_of(folder.parent)
    made = project / BUILDING / folder.name
    return {**read, "project": project, "planning": folder.parent, "made": made, "branch": f"build/{folder.name}", "stacked_": read["readiness"]["stacked"]}


def command_of(read, name):
    """A command of the stack, as written under `## Commands`, without the words the stack adds after it."""
    line = stack.lines_of(read["stacked_"]["sections"].get("commands", []), name)
    ticked = re.match(r"`([^`]+)`", line)
    return ticked.group(1).strip() if ticked else re.split(r",\s|;\s|\s\(|:\s", line, maxsplit=1)[0].strip()


def repository(read, name):
    return stack.lines_of(read["stacked_"]["sections"].get("repository", []), name)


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


def journeys_of(read):
    """The stack's journey tool (`For: journeys`), or None where it picks none."""
    return pick_of(read, "journeys") if has_screens(read) else None


def has_screens(read):
    screened = read["readiness"]["screened"]
    return bool(screened["document"] and not screens.NO_SCREEN.search(screened["document"].read_text(encoding="utf-8"))
                and any(block["letter"] == "S" for block in screened["blocks"]))


def default_branch(read, machine):
    """The project's default branch: what the remote says, else what the stack wrote, else the usual names; None where none is known here."""
    code, said = machine.git("symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD")
    named = re.match(r"[A-Za-z0-9._/-]+", repository(read, "Branch").strip("` "))
    for each in (said[len("origin/"):] if code == 0 and said.startswith("origin/") else "", named.group(0) if named else "", "main", "master"):
        if each and machine.git("rev-parse", "-q", "--verify", f"refs/heads/{each}^{{commit}}")[0] == 0:
            return each
    return None


def check_ready(read, machine):
    folder = read["folder"]
    waits = [f"{name}: {said}" for name, said, done in readiness.stages(read["readiness"]) if not done]
    if waits:
        return NO, ("a stage of the plan is not drawn as its documents stand (" + "; ".join(waits) + "): it is drawn again by its own command, "
                    "then readiness and the plan after it, and the plan is merged again")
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
    changed = machine.git("status", "--porcelain", "--", inside)[1]
    if changed:
        return NO, (f"{len(changed.splitlines())} documents of the plan were changed here after it was committed (the first: {changed.splitlines()[0][3:]}): "
                    "a change to the plan is made at the stage whose it is, drawn again and merged, never made under a build")
    if machine.git("diff", "--quiet", default, "--", inside)[0] == 0:
        return YES, f"the plan of {name} is merged: its documents are on {default} as they stand here"
    if machine.git("diff", "--quiet", f"origin/{default}", "--", inside)[0] == 0:
        return NO, f"the plan of {name} is merged at the code host and {default} here does not hold it yet: bring it here with: git checkout {default} && git pull"
    return NO, f"the plan of {name} is not merged: {default} does not hold its documents as they stand here. Merging its pull request is the owner's, and nothing is built before"


def check_worktree(read, machine):
    found = worktree_of(read, machine)
    if found is not None:
        return YES, f"the build's worktree is there already, at {found.as_posix()}, on {read['branch']}"
    if machine.git("--version")[0] != 0:
        return NO, "git does not answer on this machine: the build's worktree is made with it"
    place = worktree_place(read)
    if place.exists():
        return NO, f"{place.as_posix()} is there already and is no worktree of this build's: it is moved away by you, and this is asked again"
    tracked = tracked_above(machine, place)
    if tracked:
        return NO, f"{place.as_posix()} would be inside {tracked}, a folder git tracks: the build's worktree is made outside any"
    return YES, f"the build's worktree can be made at {place.as_posix()}, on the branch {read['branch']}, beside the project and in no folder git tracks"


def machine_said(read, machine):
    """[(each thing the stack says the machine has, whether its check printed its version, what it printed)], in the stack's order (`## The machine`)."""
    found = []
    for need in stack.machine_needs(read["stacked_"]["sections"]):
        code, said = machine.shell(need["check"], timeout=120)
        found.append((need, code == 0 and bool(need["version"]) and need["version"] in said, last(said, 120)))
    return found


def check_machine(read, machine):
    found = machine_said(read, machine)
    if not found:
        return LATER, ("the stack names nothing under `## The machine`, as one drawn before 0.1.37 does: what the machine must have is proven by the build, "
                       "where the install and the check are run")
    wrong = [f"{need['what']} {need['version']} (`{need['check']}` said: {said}; installing it is yours: `{need['install']}`)" for need, held, said in found if not held]
    if wrong:
        return NO, "not on this machine at the stack's version: " + "; ".join(wrong)
    return YES, "on this machine at the stack's versions: " + ", ".join(f"{need['what']} {need['version']}" for need, _held, _said in found)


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


PROSE = re.compile(r"\.(md|markdown|txt|rst|adoc)$|(^|/)(LICEN[CS]E|NOTICE|AUTHORS|CHANGELOG)[^/]*$", re.I)
LOCKS = re.compile(r"(^|/)([^/]*\.lock|[^/]*-lock\.[^/]+|go\.sum|[^/]*\.lockb)$")
SETTINGS = re.compile(r"\.(json|toml|ya?ml|cfg|ini|lock|csv|tsv|svg|sum|mod)$", re.I)      # settings or data, and no behaviour. Markup is not here: a line of a page is what a person meets
# A file that holds a tool's settings, by its name. The manifest is read for its tool sections instead (`tool_section`), and the stack's check
# command for the files it names.
JOURNEY_SETTINGS = re.compile(r"^playwright\.config\.[^/]+$")       # the journey tool's settings: no code the audit changes, and a loosened timeout there is a loosened check


def no_code(read, path):
    """Why a file is not code the audit changes, or '' where it is: the plan's and the build's own, a file under a dotted name (a tool's),
    the manifest and lockfile (the stack's, held by its install), prose, and a kind of file that holds settings or data and no behaviour.
    Markup is code: a line of a page is what a person meets."""
    name = path.rsplit("/", 1)[-1]
    if path.startswith((relative(read, read["planning"]) + "/", BUILDING + "/")):
        return "the plan's"
    if any(part.startswith(".") for part in path.split("/")):
        return "a tool's"
    if name in stack.MANIFESTS or LOCKS.search(path):
        return "the stack's"
    if PROSE.search(path):
        return "prose"
    if JOURNEY_SETTINGS.search(name):
        return "the journey tool's settings"
    return "settings or data" if SETTINGS.search(name) else ""


def files(machine):
    """Every file of the project that is not ignored, committed yet or not."""
    code, said = machine.git("ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if code != 0:
        raise Refused(f"git could not list what the project holds ({last(said)}): it is put right in the build's worktree, and the command run again")
    return sorted(name for name in filter(None, said.split("\0")) if (machine.project / name).is_file())


CODE_KINDS = {"py", "js", "jsx", "mjs", "cjs", "ts", "tsx", "go", "rs", "rb", "java", "kt", "php", "cs", "swift", "scala", "ex", "exs"}
GH_INSTALL = {"Darwin": "brew install gh", "Linux": "sudo apt install gh", "Windows": "winget install --id GitHub.cli"}


def host_said(machine, *arguments):
    return machinery.host(machine, machinery.GH, *arguments, timeout=120)


def install_tool(read):
    """The command the stack's install runs ('' where it names none)."""
    install = command_of(read, "install")
    return shlex.split(install)[0] if install else ""


def looked(read, machine):
    """Every check of preflight: [(what, yes | no | not shown, the sentence, the owner's line or '')], in order. Nothing is changed."""
    found = []

    def check(what, answer, said, line=""):
        found.append((what, answer, said, line))
        return answer

    for name, run in (("the plan", check_ready), ("merged", check_merged), ("the worktree", check_worktree)):
        answer, said = run(read, machine)
        check(name, YES if answer == YES else NO, said)
    needs = machine_said(read, machine)
    if not needs:
        check("the runtime", UNSHOWN, check_machine(read, machine)[1])
    for need, held, said in needs:
        check(f"{need['what']} {need['version']}", YES if held else NO, f"`{need['check']}` says {said}" if held else
              f"`{need['check']}` said: {said}. It is to be on this machine at the stack's version, installed by you: the build never installs it, "
              "and never for the whole system", "" if held else need["install"])
    tool = install_tool(read)
    if not tool:
        check("the stack's install tool", NO, "the stack names no install command: that goes back to the stack stage")
    else:
        found_ = machine.which(tool)
        check("the stack's install tool", YES if found_ else NO, f"`{tool}` is on this machine; the install itself is run by the builder in the "
              "worktree" if found_ else f"`{tool}`, which the stack's install runs, is not on this machine: it is "
              "yours to install, as the stack's `## The machine` says")
    if has_screens(read):
        browser = machine.browser()
        check("a browser", YES if browser else NO, f"the slice has screens, and {browser} is here to check them in" if browser else
              "the slice has screens and no browser of Chrome's kind (Chrome, Edge, Chromium) is found on this machine: installing one is yours, or "
              "naming the one you have (`KD_BROWSER=<its command>`)")
    if journeys_of(read):
        check("the journey tool's browser", UNSHOWN, f"installed by the builder with the stack's own command, `{command_of(read, 'browser')}`, into "
              "your user's cache (about 300 MB): nothing is installed for the whole system")
    claude = machine.which("claude")
    readers = "two readers are" if has_screens(read) else "one reader is"
    check("the session's command", YES if claude else NO, f"`claude` is on this machine: the build's {readers} started with it, signed in as "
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
                  f"this machine does not reach the repository's remote ({last(said)}): the branch is sent from here")
            code, said = host_said(machine, "repo", "view", "--json", "nameWithOwner,viewerPermission,hasIssuesEnabled")
            try:
                held = json.loads(said) if code == 0 else None
            except ValueError:
                held = None
            if not isinstance(held, dict):
                check("a pull request and an issue may be opened", NO, f"the code host could not say what you may do in the repository ({last(said)})")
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
    for row in stack.setup_rows(sections.get(stack.SETUP, [])):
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


def holds(read):
    """What the one yes covers that would make it another yes were it to change: what is installed in the worktree and what the machine must have.
    Kept with the yes."""
    return {"install": command_of(read, "install"), "machine": [f"{need['what']} {need['version']}" for need in stack.machine_needs(read["stacked_"]["sections"])],
            "browser": has_screens(read)}

