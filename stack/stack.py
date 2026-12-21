#!/usr/bin/env python3
"""The stack and the repository of a slice: what it forces that has no pick yet, what does not hold, and the drawing.

A session writes `NNN_stack.md` in the slice's folder: what the slice forces to be picked before its first
test can be written and its design built, each pick with what was not taken, and where the code is kept.
Nothing is picked that the slice does not force.

    Situation: <who builds it and keeps it, where it runs, what the requirements limit>

    ## P1: <the pick, said as the pick>
    For: language | tests | packages | B1 | C7      what forces it: the first test, a boundary the design says is forced, a tactical part;
                                                  `integration`, `parser`, `journeys`: what a test speaks to the running product with, reads
                                                  its pages with and walks its screens with (`RUNNING`), asked where the stack names any;
                                                  or `checks`: a tool a row of `## Checks` names (a linter, a type checker), a pick each;
                                                  or `deploy`: what puts the product where it runs, where something of the slice deploys it
    Kind: runtime | built-in | package | tool     built-in: the runtime's own module, or the system's own tool
    Pick: <its name>
    Version: 3.12 | 8.3.4 | not read              (runtime, package, tool) a package and a tool exactly; `not read` only beside `Read at: not read:`
    Read at: https://... | not read: <why>        (runtime, package, tool) a page kept for the slice that says this version
    Because: <why this one>
    Instead of: <each one not taken, with the concrete reason>
    Gives up: <what it makes harder, or closes off>
    Built-in: <why the runtime's own cannot do it>                     (package)
    Meets: "<its documentation's own words>" (https://...) | unknown: <what is assumed>     (for a boundary: what the boundary needs)
    Either way: <what the slice does so that it is safe whichever is true>                (with `unknown:`)
    Licence: MIT                                  (package, tool)
    Advisories: none listed: <where looked> | not read: <why> | <the advisory>             (package, tool) `not read` is not looked for, and counted
    Costs: nothing | <what it costs in money>
    Safe by default: yes: <what it does unasked> | no: <the flag every install must carry>   (for packages)
    Agrees with: <each tool picked that reads the language's version, and the versions its page supports> | none: <why>   (for language)

    ## O1: <the decision, said as the decision>
    About: P3 | remote
    Says: ...   Options: <one> | <another>   Recommended: ...   If left: ...   Harm: high | medium | low
    Decided: <the choice> (the user, DATE: "their words")

    ## Checks               a table, a row a kind: | Check | With | Command | Limit or baseline |; the numbers of LIMITS unless stricter,
                            or looser with `looser: <why>`; `once a slice` on the rows of ONCE_A_SLICE and on no other; a picked row's
                            command as typed, never a person; each size number with its rule in brackets, `depth 4 (PLR1702)`, and
                            each number of a test's time with the option, setting or plugin that holds it, `a test 5 seconds (--timeout 5)`,
                            or `(not held: <why>)`; a runner with no such limit is `not picked: <why>`
    ## Commands             `- install: ...`, `- test: ...` and `- check: ...`, exactly as they are typed; where the journeys are picked,
                            `- journeys: ...` (every journey run) and `- browser: ...` (the journey tool's own browser installed), and
                            each `not picked: <why>` where they are not
    ## The VM               `Runtime: there already: ... | installed with: ...`, a line for each other thing the machine needs, `Hosts: <each host an
                            install or download fetches from, separated by commas, a why in brackets after one> | none: <why>`, and `Deploy:
                            <from which machine, with which pick, reaching which sites> | none: <why>`
    ## Repository           `Branch:`, `Remote:`, `Commits as:`, `Ignored:`, `Systems:`, `CI:`
    ## Not picked           `- hosting: <why nothing of this slice forces it, and whose it is when something does>`
    ## Already there        (a project with code) the stack that exists, by the file that says it
    ## Goes back            `- design | approach | requirements | ...: <what the stack found that is theirs to change>`

Usage:
    python3 -I stack.py next SLICE     what the slice forces that has no pick yet, and what does not hold as written
    python3 -I stack.py draw SLICE     refuse what does not hold; else write NNN_stacked.md beside it
    python3 -I stack.py state SLICE    none | written N of M | drawn, N waiting, N back | stale

A user who says to skip the stage: the file is one line, `Skipped at the user's word, DATE: "their
words"`, and the drawing says that nothing was picked.

No model, no cost.
"""
import importlib.util
import os
import pathlib
import re
import subprocess
import sys
import tempfile

_HERE = pathlib.Path(__file__).resolve().parent


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


screens = _load("screens", _HERE.parent / "screens" / "screens.py")
page = _load("page", _HERE.parent / "research" / "page.py")
design, answers, questions, openfacts = screens.design, screens.answers, screens.questions, screens.design.openfacts

FIRST = {"language": "the language and its runtime: no test can be written without them",
         "tests": "what runs the tests, and the command that runs them",
         "packages": "what installs packages, its lockfile and how versions are held"}
KINDS = ("runtime", "built-in", "package", "tool")
FIELDS = ("For", "Kind", "Pick", "Version", "Read at", "Because", "Instead of", "Gives up", "Built-in", "Meets", "Either way", "Licence", "License",
          "Advisories", "Costs", "Safe by default", "Agrees with", "About", "Says", "Options", "Recommended", "If left", "Harm", "Decided")
FIELD = re.compile(r"(" + "|".join(sorted(FIELDS, key=len, reverse=True)) + r")\s*:\s*(.*)$")
BACK = ("design", "screens", "approach", "research", "answers", "requirements", "slice")
STAMP = "<!-- drawn from: %s; waiting: %d; back: %d -->"
# The kinds of check a tool decides and a reader does not (kad's incident 36), and the one every project has: each has a row, or says why not.
CHECKS = {"type-aware lint": r"lint", "strict types": r"strict|types?\b", "size limits": r"size|complexity|length", "duplication": r"duplicat",
          "unused code": r"unused|dead", "coverage of changed lines": r"coverage", "test timeouts and order": r"timeout|order",
          "secrets and workflows": r"secret", "format": r"format"}
# What every step of a build is held to besides, and what once a slice at its end (decision 108). Matched before the nine: a row
# of cognitive complexity is also a complexity, and one of unused packages also unused.
ADDED = {"cognitive complexity": r"cognitive", "imports and cycles": r"import|cycl", "unused and undeclared packages": r"package|undeclared|dependenc",
         "tests that cannot fail": r"cannot fail|assert|skip|switched off", "code in comments and to-dos": r"comment|to-?do",
         "marks that silence a check": r"silenc|suppress", "security reading": r"security", "advisories and licences": r"advisor|licen[cs]e|vulnerab"}
CHECKS.update(ADDED)
MATCHED = ("cognitive complexity", "imports and cycles", "security reading", "advisories and licences", "marks that silence a check", "tests that cannot fail",
           "code in comments and to-dos", "unused and undeclared packages", *[kind for kind in CHECKS if kind not in ADDED])
NUMBERED = ("test timeouts and order",)   # a number of any name, each with what holds it; the size limits are read one by one (LIMITS)
# The numbers a check is held to where the stack sets none stricter (decision 108), each read from the row's last cell as its name and
# its number (`depth 4`) or its number and its name (`4 parameters`). Lower is stricter.
LIMITS = {"size limits": (("complexity", r"(?<!cognitive )\bcomplexity", 10), ("depth", r"\bdepth", 4), ("parameters", r"\bparameters", 4),
                          ("a function", r"\bfunction", 40), ("a file", r"\bfile", 300), ("a line", r"\bline(?!s)", 100)),
          "cognitive complexity": (("cognitive complexity", r"^|\bcognitive complexity", 15),)}
LOOSER = re.compile(r"\blooser\s*:\s*\S", re.I)
# A picked row is held by a tool, run by a command (the paid pass of 2026-12-13): "by reading" and "read by hand" were written as the tool of a
# security reading, and `once a slice` in the command's cell. A person is no tool: such a row is `not picked:`, and says who reads it.
PERSON = re.compile(r"\bby (?:hand|reading|review|eye|a (?:person|human|reviewer))\b|\bread by hand\b|\b(?:a|the) (?:person|human|reviewer)\b"
                    r"|\bmanual(?:ly)?\b|\b(?:code|peer) review\b", re.I)
PROSE = frozenset("a an the by once read reading review reviewed manual manually none nothing n/a see same as each every at in on when whenever after "
                  "before done held not no it its this that all any with per".split())
# What holds a number, named in a check's second cell: a rule's code (C901, PLR1702), a flag, a setting (max-depth), a script of the project.
HOLDER = re.compile(r"\b[A-Z]{1,4}\d{3,4}\b|(?<![\w-])--[a-z][\w-]*|\bmax[-_][a-z][\w-]*|[\w.-]+\.(?:sh|py|js|mjs|cjs|ts|ps1)\b")
# A number's own holder, in brackets after it and the words that name its unit: `depth 4 (PLR1702)`, `a line 100 columns (E501)`.
BRACKET = re.compile(r"(?:\s+[a-z]+){0,2}?\s*[(\[]([^)\]]*)[)\]]", re.I)
NOT_HELD = re.compile(r"not held\s*:\s*\S", re.I)
# Advisories looked for: `none listed` says where (a page, a command), and never says nothing was looked at (the paid pass of 2026-12-13:
# `none listed: no advisory page was read`, written to get past a refusal that took `not read` for an advisory found).
NOT_LOOKED = re.compile(r"(?:\b(?:no|nothing)(?:\s+[\w-]+){0,3}|\bnone)\s+(?:was|were|is|has been|have been)\s+(?:read|looked|checked|opened|fetched|consulted|reached)\b"
                        r"|\bnot\s+(?:been\s+)?(?:read|looked|checked|opened|fetched|consulted|reach(?:ed|able))\b|\bcould\s*n[o']t\b|\bcannot\b|\bunable\b"
                        r"|\bwithout (?:reading|looking|checking)\b", re.I)
PLACE = re.compile(r"https?://\S|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:org|com|dev|io|net|gov)\b|`[^`]+`"
                   r"|\b(?:pip-audit|npm audit|pnpm audit|yarn audit|osv-scanner|cargo audit|govulncheck|bundle audit|safety check)\b", re.I)
UNLOOKED = re.compile(r"not (?:read|checked)\b", re.I)
# A check run once a slice, at its end, and not at every step: its row says so in these words, and no other row does.
ONCE = re.compile(r"\bonce a slice\b", re.I)
ONCE_A_SLICE = ("security reading", "advisories and licences")
EXACT = re.compile(r"v?\d+(\.\d+){1,3}([-+.][0-9A-Za-z.]+)?")
LOOSE = re.compile(r"[\^~<>*]|\blatest\b|\bx\b|\bor (later|newer|above)\b", re.I)
# A licence that asks something of whoever ships the product, or is not free to use: the owner's to accept.
OBLIGES = re.compile(r"\b(A?GPL|LGPL|SSPL|MPL|EPL|CDDL|EUPL|BUSL|BSL|commons clause|elastic|proprietary|commercial|source[- ]available|no licen[cs]e|unlicensed|unknown)\b", re.I)
FREE = re.compile(r"\s*(nothing|none|no cost|free|no)\b", re.I)
SERVICE = re.compile(r"\b(service|hosted|cloud|saas|account)\b", re.I)
SECRET = re.compile(r"^\.env\b|secret|\.pem$|\.key$|credential", re.I)
SYSTEMS = re.compile(r"\b(linux|ubuntu|debian|macos|mac os|windows)\b", re.I)
# The file that says a project already has a stack.
MANIFESTS = ("package.json", "pyproject.toml", "requirements.txt", "setup.py", "go.mod", "Cargo.toml", "Gemfile", "pom.xml", "build.gradle", "build.gradle.kts",
             "composer.json", "mix.exs", "deno.json", "Package.swift")
# What a pick is for. `checks` is a tool a row of the checks names (a linter, a type checker, a test runner that is a package): it is
# a pick like any other, so that its version is held to a kept page and counted where no page says it. Before, such a pick was
# refused for want of something that forces it, and its version went into the table or the prose, where nothing holds it (the runs
# of 2026-12-05). Several picks may be for the checks; none is asked for by the script.
FORCES = re.compile(r"\b(language|tests|packages|checks|integration|parser|journeys|deploy|[BC]\d+)\b")
# What a test speaks to the running product with, reads its pages with, and walks its screens with in a real browser (the owner's method of
# 2026-12-17: outside-in, each row's own test through the product, journeys recorded). Asked of a stack that names any of them, so that a plan
# drawn before them is drawn as it was; each said by a pick (`For: integration`) or under `## Not picked` with why (`- parser: <why>`), and with
# a screen the journeys are picked. `parser` and `journeys` are asked only where the slice has a screen. Asked of every stack but one drawn before
# they were (`running_asked`): a drawing made since says so (`RUNNING_STAMP`), and one made before does not.
RUNNING_STAMP = "<!-- the running product's picks asked -->"
RUNNING = {"integration": "the stack's standard way a test speaks to the product made whole: the runtime's own first (its HTTP client against the "
                          "product started at a port the system gives, or for a command-line product its process runner); else the framework's own "
                          "test client, or the ecosystem's standard one over the product's app object (supertest for Node), with `Built-in:` why the "
                          "runtime's own cannot",
           "parser": "a standard HTML parser, where the product answers with pages (the runtime's own where it has one, Python's html.parser; else the "
                     "ecosystem's standard, as cheerio); or under `## Not picked`, `- parser: <why>`, where it answers with no page",
           "journeys": "the journey tool, where the slice has a screen: Playwright, in a binding the project can run, its own bundled browser and not the "
                       "system's; it speaks to the running product only, so its language may differ from the product's"}
JOURNEY_COMMANDS = {"journeys": "the command that runs every journey (as `pnpm exec playwright test`)",
                    "browser": "the install of the journey tool's own browser (as `pnpm exec playwright install --with-deps chromium`)"}
# What the build reads of `## The VM` (0.1.33): the hosts of its `Hosts:` line, every host an install or download line there or under `## Commands`
# names among them, and the journeys' browser installed by a line the build and CI run. Met on the owner's build: a `Hosts:` written in prose was
# read as no site at all, and an install's download host was listed nowhere. A stack drawn before is drawn as it was (`vm_asked`).
VM_STAMP = "<!-- the VM's sites and installs read as the build reads them -->"
HOST = re.compile(r"(?<![\w@/.-])([a-z0-9](?:[a-z0-9-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9-]*[a-z0-9])?)+)(?![\w@/-]|\.\w)", re.I)
ADDRESS = re.compile(r"\b[a-z][a-z0-9+.-]*://([^/\s:)>`'\"]+)", re.I)
# The endings of a file's name, which a host's last part never is: `node.js`, `package.json`, `gitleaks.tar.gz` are no hosts.
NOT_A_HOST = frozenset("js mjs cjs ts tsx jsx json md py txt gz xz bz2 zip tar tgz sh ps1 yml yaml toml lock html css cfg ini exe msi deb rpm apk sha256 sha512 "
                       "sig asc pem env log bin whl dmg pkg csv tsv xml svg png jpg".split())
# Where a download is sent on to, as a page says it: GitHub's release files (`github.com/<owner>/<repo>/releases/download/...`) come from this host.
SENT_ON = ((re.compile(r"://github\.com/[^/\s]+/[^/\s]+/releases/download/", re.I), "release-assets.githubusercontent.com"),)
one = design.one


def hosts_in(text):
    """The hosts a line names, by address (`https://nodejs.org/dist/...`) or by name alone (`from nodejs.org`), in order: a name whose last part
    is a file's ending, a number or one letter is no host."""
    found = [match.group(1).lower() for match in ADDRESS.finditer(text)]
    for match in HOST.finditer(ADDRESS.sub(" ", text)):
        name = match.group(1).lower()
        last = name.rsplit(".", 1)[-1]
        if last.isalpha() and len(last) > 1 and last not in NOT_A_HOST:
            found.append(name)
    return list(dict.fromkeys(found))


def hosts_of(section):
    """The hosts `## The VM` lists on its `Hosts:` line, as the build reads them: [] for `none: <why>`."""
    line = lines_of(section, "Hosts")
    return [] if re.match(r"none\b", line, re.I) else hosts_in(line)


def vm_asked(read_):
    """Whether `## The VM` is read as the build reads it (`VM_STAMP`): always, but of a stack drawn before 0.1.33, told by its drawing."""
    stacked = read_.get("stacked")
    return not (stacked and stacked.is_file() and VM_STAMP not in stacked.read_text(encoding="utf-8", errors="replace"))


def vm_problems(read_, given):
    """What the build could not read of `## The VM`: a `Hosts:` that is no list of hosts, a host an install or download line names that it lacks,
    and the journeys' browser installed by no line the build and CI run."""
    found, sections = [], read_["sections"]
    vm, commands = sections.get("the vm", []), sections.get("commands", [])
    line = lines_of(vm, "Hosts")
    if not line or re.match(r"none\s*:\s*\S", line, re.I):
        listed = []
    else:
        listed = hosts_of(vm)
        for part in re.split(r"[,;](?![^(]*\))", line):
            bare = re.sub(r"\s*\([^)]*\)\s*", " ", part).strip(" `.*")
            if bare and not (len(hosts_in(bare)) == 1 and hosts_in(bare)[0] == bare.lower()):
                found.append(f"`Hosts:` in `## The VM` is a list of hosts and nothing else, separated by commas, a why in brackets after one where wanted "
                             f"(`nodejs.org (the runtime), registry.npmjs.org`): '{bare[:60]}' is not a host. A host not known yet is read on its page, "
                             "or seen where a download is sent on to, never left in words: the build allows the VM exactly the hosts it reads there")
    # `Deploy:` names the sites of the machine it deploys from, which is the owner's own where they keep it so: not the VM's list.
    lines = [each for each in vm if not re.match(r"[-* ]*`?(hosts|deploy)`?\s*:", each, re.I)] + [lines_of(commands, name) for name in ("install", "browser")]
    named = [host for each in lines for host in hosts_in(each)]
    named += [host for each in lines for pattern, host in SENT_ON if pattern.search(each)]
    lacking = [host for host in dict.fromkeys(named) if host not in listed]
    if lacking and line:
        found.append(f"`## The VM` names {', '.join(lacking)} in an install or a download, and `Hosts:` lacks {'it' if len(lacking) == 1 else 'them'}: every host "
                     "an install fetches from is listed, and the host a download is sent on to (GitHub's release files come from "
                     "release-assets.githubusercontent.com); the VM is locked to that list before the build")
    browser = lines_of(commands, "browser")
    if "journeys" in given and browser and not re.match(r"not picked\b", browser, re.I):
        words = re.sub(r"\s+", " ", browser.strip("` ")).split(",")[0].strip("` ")
        plain = lambda text: re.sub(r"[`\s]+", " ", text)   # noqa: E731
        if plain(words) not in plain(" ".join(vm)) and plain(words) not in plain(lines_of(commands, "install")):
            found.append(f"the journeys are picked, and their browser (`{words}`) is installed by neither `- install:` nor a line of `## The VM`: say under "
                         "`## The VM` that it is run there, with its system libraries, so that the build and CI install it")
    return found




def find(folder):
    """The slice's stack and where its drawing goes, each a path or None."""
    folder = pathlib.Path(folder).resolve()
    written = sorted(folder.glob("[0-9]*_stack.md"))
    if not written:
        return None, None
    return written[-1], written[-1].with_name(written[-1].name.replace("_stack.md", "_stacked.md"))


def read(text):
    """(the blocks as written, the other sections: {heading in lower case: its lines}, the situation)."""
    blocks, sections, current, last, section, situation = [], {}, None, None, None, ""
    for number, line in enumerate(text.splitlines(), 1):
        head = re.match(r"## ([PO])(\d+)\s*:?\s*(.*)$", line)
        if head:
            current = {"name": head.group(1) + head.group(2), "letter": head.group(1), "title": head.group(3).strip(), "line": number, "fields": {}}
            blocks.append(current)
            last, section = None, None
        elif line.startswith("## "):
            current, last, section = None, None, sections.setdefault(line[3:].strip().lower(), [])
        elif line.startswith("#"):
            current, last, section = None, None, None
        elif section is not None:
            if line.strip():
                section.append(line.strip())
        elif current is None:
            if re.match(r"Situation\s*:", line):
                situation = line.partition(":")[2].strip()
        else:
            field = FIELD.match(line)
            if field:
                last = current["fields"].setdefault("Licence" if field.group(1) == "License" else field.group(1), [])
                last.append(field.group(2).strip())
            elif line.strip() and last is not None and line[:1] in " \t":
                last[-1] = (last[-1] + " " + line.strip()).strip()
    return blocks, sections, situation


def origin(project):
    """The address of the project's remote named origin, or nothing."""
    try:
        done = subprocess.run(["git", "-C", str(project), "remote", "get-url", "origin"], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    address = done.stdout.strip() if done.returncode == 0 else ""
    # Inside a VM, origin is the VM tool's own read-only copy of the user's folder: no code host, and nobody's
    # decision (met on the owner's first plan: it was named "as found", the owner was never asked where the code
    # is kept, and the plan's pull request had nowhere to open).
    return "" if address.rstrip("/") == vm_source() else address


def vm_source():
    return (os.environ.get("KD_VM_MARK") or "/run/sandbox").rstrip("/") + "/source"


def manifests(project):
    """The files at the project's root that say it already has a stack."""
    return [name for name in MANIFESTS if (project / name).is_file()]


def writable(folder):
    """Whether a file can be made in the folder. Tried, not asked: in an evaluation's case the system says yes and the write fails."""
    try:
        with tempfile.TemporaryFile(dir=folder):
            return True
    except OSError:
        return False


def load(folder):
    folder = pathlib.Path(folder).resolve()
    base = screens.load(folder)
    document, stacked = find(folder)
    blocks, sections, situation = read(document.read_text(encoding="utf-8")) if document else ([], {}, "")
    project = screens.design.project_of(folder.parent)
    drawn = [path for path in (base["designed"], base["screened"], document) if path is not None and path.is_file()]
    kept = page.pages_raw(folder / "pages") if (folder / "pages").is_dir() else {}
    if page.ELSEWHERE().is_dir() and not writable(folder):
        # Where the slice's folder cannot be written, the page command keeps its copy elsewhere: that copy is the kept page.
        kept = {**page.pages_raw(page.ELSEWHERE()), **kept}
    ignored = (project / ".gitignore").read_text(encoding="utf-8", errors="replace").splitlines() if (project / ".gitignore").is_file() else []
    return {**base, "design": base["design"], "screens_document": base["document"], "document": document, "stacked": stacked, "blocks": blocks,
            "sections": sections, "situation": situation, "project": project, "kept": kept, "origin": origin(project),
            "ignored": [line.strip() for line in ignored if line.strip() and not line.startswith("#")], "manifests": manifests(project),
            "mark": str(questions.cksum(b"".join(path.read_bytes() for path in drawn))), "has screens": has_screens(base)}


def has_screens(base):
    """Whether the slice has a screen, as the build's start reads it: a screens document that does not say `No screen:`, with a state."""
    document = base.get("document")
    return bool(document and document.is_file() and not screens.NO_SCREEN.search(document.read_text(encoding="utf-8"))
                and any(block["letter"] == "S" for block in base.get("blocks", [])))


def running_asked(read_):
    """Whether the running product's picks (`RUNNING`) are asked of this stack: always, but of a stack drawn before they were asked (a plan merged
    before 0.1.27), told by its drawing: one is there, and it holds no `RUNNING_STAMP`. Such a stack is drawn again as it was, and built as it was
    (the build reads no client from it), until it names one of the picks."""
    given, none = picked(read_)
    commands = read_["sections"].get("commands", [])
    if any(name in given or name in none for name in RUNNING) or any(lines_of(commands, name) for name in JOURNEY_COMMANDS):
        return True
    stacked = read_.get("stacked")
    return not (stacked and stacked.is_file() and RUNNING_STAMP not in stacked.read_text(encoding="utf-8", errors="replace"))


def running_wanted(read_):
    """{name: what it is} of the running product's picks this slice asks, where the stack asks them at all."""
    if not running_asked(read_):
        return {}
    return {name: what for name, what in RUNNING.items() if name == "integration" or read_.get("has screens")}


def boundaries(read_):
    """{B1: (forced or not, the reason, what it needs, the part behind it and what that isolates)} from the design."""
    found = {}
    parts = [block for block in read_["design"] if block["letter"] == "C"]
    for block in read_["design"]:
        if block["letter"] != "B":
            continue
        said = one(block, "Technology")
        behind = [f"{part['name']} ({part['title']})" + (f", which isolates {one(part, 'Isolates')}" if one(part, "Isolates") else "")
                  for part in parts if block["name"] in re.findall(r"\bB\d+\b", one(part, "Implements"))]
        found[block["name"]] = (not re.match(r"not\s+forced", said, re.I), said.partition(":")[2].strip(), one(block, "Needs"), "; ".join(behind))
    return found


def wanted(read_):
    """{id: what it is} for everything the slice forces a pick for: the first test's three, each forced boundary, each tactical part with no boundary."""
    found = dict(FIRST)
    for name, (forced, why, needs, behind) in boundaries(read_).items():
        if forced:
            found[name] = f"a boundary the design says is forced ({why}). It needs: {needs}" + (f" Behind it: {behind}" if behind else "")
    for block in read_["design"]:
        if block["letter"] == "C" and one(block, "Side").lower().startswith("tactical") and not re.search(r"\bB\d+\b", one(block, "Implements")):
            found[block["name"]] = f"a tactical part with no boundary of its own ({block['title']}): what it is made with, or under `## Not picked` why nothing is picked yet"
    return found


def picked(read_):
    """({id: the picks for it}, {id: why nothing is picked})."""
    given, none = {}, {}
    for block in read_["blocks"]:
        if block["letter"] == "P":
            for name in FORCES.findall(one(block, "For")):
                given.setdefault(name, []).append(block["name"])
    for line in read_["sections"].get("not picked", []):
        names, colon, why = line.lstrip("-* ").partition(":")
        for name in re.findall(r"\b[BC]\d+\b", names) if colon else []:
            none[name] = why.strip()
        bare = names.strip().strip("`").lower()
        if colon and bare in RUNNING:
            none[bare] = re.sub(r"^not picked\s*:\s*", "", why.strip(), flags=re.I)
    return given, none


def waiting(read_):
    return [block for block in read_["blocks"] if block["letter"] == "O" and not one(block, "Decided")]


NOTHING_BACK = re.compile(r"\W*(?:none|nothing|n/?a)\b(?:\s+(?:goes|go|is|are|sent|back|to|send|here|found|from|this|stage|of|it))*\W*", re.I)


def back(read_):
    """What goes back, a line each: `- design: none.` is nothing going back, as `- none` is (it was counted as one, the paid pass of 2026-12-13)."""
    return [line.lstrip("-* ") for line in read_["sections"].get("goes back", [])
            if not NOTHING_BACK.fullmatch(line.lstrip("-* ")) and not NOTHING_BACK.fullmatch(line.lstrip("-* ").partition(":")[2])]


def lines_of(section, name):
    """What a section's `Name: ...` line says."""
    for line in section:
        match = re.match(r"[-* ]*`?" + name + r"`?\s*:\s*(.*)$", line, re.I)
        if match:
            return match.group(1).strip()
    return ""


def checks(read_):
    """{kind of check: (with, command, limit)} from the table under `## Checks`."""
    found = {}
    for line in read_["sections"].get("checks", []):
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 2 or set(cells[0]) <= set("-: ") or cells[0].lower() == "check":
            continue
        for kind in MATCHED:
            if kind not in found and re.search(CHECKS[kind], cells[0], re.I):
                found[kind] = (cells[1], cells[2] if len(cells) > 2 else "", cells[3] if len(cells) > 3 else "")
                break
    return found


def masked(text):
    """The text with what is in brackets blanked to the same length: a number's holder (`(PLR1702)`, `(not held: ...)`) is not read as a limit."""
    return re.sub(r"[(\[][^)\]]*[)\]]", lambda match: match.group(0)[0] + "~" * (len(match.group(0)) - 2) + match.group(0)[-1], text)


def _said(kind, limit):
    """{name: where the row's last cell gives its number (a match whose first group is the number), or None}, read outside any brackets."""
    blank, found = masked(limit), {}
    for name, pattern, _default in LIMITS.get(kind, ()):
        found[name] = (re.search(r"(?:" + pattern + r")[^\d,;|]{0,15}?(\d+)", blank, re.I)
                       or re.search(r"(\d+)[^\d,;|]{0,3}?(?:" + pattern + r")", blank, re.I))
    return found


def numbers(kind, limit):
    """{name: the number the row's last cell gives it, or None} for each number a check of this kind is held to."""
    found = {name: int(said.group(1)) if said else None for name, said in _said(kind, limit).items()}
    return found        # coverage is a figure reported, no threshold (the owner's word for 0.1.30): a plan that sets one still draws


def _counted(kind, limit):
    """{name: where the row's last cell gives its number, or None} for each number that names what holds it: the size limits' by their names, and
    each number of a kind of NUMBERED by the words before it in its clause (`a test 5 seconds`: `a test`), read outside any brackets."""
    if kind == "size limits":
        return _said(kind, limit)
    found, blank = {}, masked(limit)
    for said in re.finditer(r"(?<![\w.])(\d+)", blank) if kind in NUMBERED else ():
        found.setdefault(" ".join(re.sub(r"[(\[]~*[)\]]", " ", re.split(r"[,;:]", blank[:said.start()])[-1]).split()) or kind, said)
    return found


def holders(kind, limit):
    """{name: what the brackets after its number say holds it (`PLR1702`, `--timeout 5`, `not held: <why>`), or ""} for each number of the size limits
    and of a kind of NUMBERED the row gives (a test's time, written "a test 5 seconds" beside a runner with no such limit, was held by nothing)."""
    blank, found = masked(limit), {}
    for name, said in _counted(kind, limit).items():
        if said:
            bracket = BRACKET.match(blank, said.end())
            words = limit[bracket.start(1):bracket.end(1)].strip() if bracket else ""
            first = words.split()[0].lower().strip("`'\".,:;") if words.split() else ""
            found[name] = words if words and (NOT_HELD.match(words) or (first not in PROSE and not PERSON.search(words))) else ""
    return found


def not_held(read_):
    """[(the kind, the number's name, the number, why no rule holds it)] for each number a row says is `not held:`."""
    found = []
    for kind, (with_, _command, limit) in checks(read_).items():
        if not re.match(r"not picked\b", with_, re.I):
            given = {name: int(said.group(1)) for name, said in _counted(kind, limit).items() if said}
            found += [(kind, name, given[name], held.partition(":")[2].strip()) for name, held in holders(kind, limit).items() if NOT_HELD.match(held)]
    return found


def unlooked(read_):
    """The picks whose advisories were not looked for: `Advisories: not read: <why>` or `not checked: <why>`."""
    return [block for block in read_["blocks"] if block["letter"] == "P" and UNLOOKED.match(one(block, "Advisories"))]


def rules_of(read_):
    """{a rule or flag: {(the kind it is named for, the numbers it holds there)}} for the rows that hold numbers (the size limits, cognitive complexity)."""
    found = {}
    for kind, (with_, _command, limit) in checks(read_).items():
        if kind not in LIMITS or re.match(r"not picked\b", with_, re.I):
            continue
        given = {name: number for name, number in numbers(kind, limit).items() if number is not None}
        named = holders(kind, limit)
        paired = {name: held for name, held in named.items() if held and not NOT_HELD.match(held)}
        for name, held in paired.items():
            for rule in HOLDER.findall(held) or [held.split()[0].strip(",;")]:
                found.setdefault(rule, set()).add((kind, (given[name],)))
        rest = tuple(sorted(number for name, number in given.items() if not named.get(name)))
        for rule in HOLDER.findall(with_):
            if rest and not any(rule in held for held in paired.values()):
                found.setdefault(rule, set()).add((kind, rest))
    return found


def not_read(read_):
    """The picks whose version no page kept for the slice says."""
    return [block for block in read_["blocks"] if block["letter"] == "P" and re.match(r"not read\b", one(block, "Read at"), re.I)]


def remote_of(read_):
    return lines_of(read_["sections"].get("repository", []), "Remote")


def about(read_, name):
    """The decisions for the owner that are about a pick, or about the remote."""
    return [block for block in read_["blocks"] if block["letter"] == "O" and re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", one(block, "About"), re.I)]


def problems(read_):
    """(every reason the stack cannot be drawn from, a line each; what the slice forces that has no pick: {id: what it is})."""
    found, seen = [], set()
    bounds = boundaries(read_)
    by_address = {address.rstrip("/"): text for address, text in read_["kept"].items()}   # a closing `/` is the same page
    words = answers.plain(" ".join(read_["kept"].values()) + " " + " ".join(read_["slice"]["research"].values()))
    for block in read_["blocks"]:
        name = block["name"]
        say = lambda text: found.append(f"{name} (line {block['line']}): {text}")   # noqa: E731
        if name in seen:
            say("this name is used twice")
        seen.add(name)
        if block["letter"] == "O":
            for field in ("About", "Says", "Options", "Recommended", "If left", "Harm"):
                if not one(block, field):
                    say(f"a decision for the owner says its `{field}`")
            if one(block, "Options") and len([each for each in one(block, "Options").split("|") if each.strip()]) < 2:
                say("a decision for the owner has at least two options, separated by `|`: with one, it is picked and recorded")
            if one(block, "Harm") and one(block, "Harm").lower().split()[0].strip(".,:;") not in answers.HARMS:
                say(f"Harm is one of {', '.join(answers.HARMS)}")
            if one(block, "Decided") and not openfacts.BY_THE_USER.search(one(block, "Decided")):
                say('Decided ends with who said it, when and in which words: (the user, YYYY-MM-DD: "their words")')
            if one(block, "About") and not re.search(r"\bP\d+\b|\bremote\b", one(block, "About"), re.I):
                say("About names the pick it is about (`P3`) or `remote`: the owner's are a cost in money, a licence that asks something of them, a known "
                    "advisory accepted, and where the code is kept and who can see it. Which of two sound tools to use is picked, not asked")
            continue
        kind = one(block, "Kind").lower().split(":")[0].strip()
        fors = FORCES.findall(one(block, "For"))
        if kind == "service" or (kind not in KINDS and SERVICE.search(kind)):
            say("a service somewhere else (an account, a network between, a bill) is never picked here: it is something the slice commits to, the "
                "approach's to compare and the owner's to commit to, and researched before anything leans on it. Take the block out and say it under "
                "`## Goes back`, `- approach: <what the slice needs from outside>`")
            continue
        if kind not in KINDS:
            say(f"Kind is one of {', '.join(KINDS)}; it says '{one(block, 'Kind')}'")
            continue
        if not fors:
            say("For names what forces the pick: `language`, `tests`, `packages`, a boundary the design says is forced (`B1`), a tactical part (`C7`), "
                "or `checks` for a tool a row of `## Checks` names. What nothing of this slice forces is not picked: a line under `## Not picked`")
        for field in ("Pick", "Because", "Instead of", "Gives up"):
            if not one(block, field):
                say(f"a pick says its `{field}`" + (": each one not taken, with the concrete reason" if field == "Instead of" else ""))
        if "language" in fors and kind != "runtime":
            say("the language and its runtime are `Kind: runtime`")
        for each in fors:
            if each in bounds and not bounds[each][0]:
                say(f"{each} is not forced, the design says ({bounds[each][1]}): nothing is picked for it now, and what is held in memory serves this slice. "
                    f"If this slice does force it, that is the design's to say: `## Goes back`, `- design: {each} ...`")
            elif re.match(r"[BC]\d", each) and each not in bounds and each not in {part["name"] for part in read_["design"] if part["letter"] == "C"}:
                say(f"it is for {each}, and the design has no such block")
        if kind != "built-in":
            version = one(block, "Version")
            source = one(block, "Read at")
            unread = re.match(r"not read\s*:\s*\S", source, re.I)
            if not re.search(r"\d", version):
                # The text says `not read` and to go on; the script once asked a number all the same, which could only come from memory.
                if not (unread and re.match(r"not read\b", version, re.I)):
                    say("a runtime, a package and a tool say their `Version`: the one a kept page gives, or `not read` beside `Read at: not read: <why>`, "
                        "which the drawing counts")
            elif kind != "runtime" and (LOOSE.search(version) or not EXACT.fullmatch(version.split()[0].strip("`"))):
                say(f"Version is exact for a package and a tool (`8.3.4`), never a range or `latest`; it says '{version}'")
            address = re.search(r"https?://[^\s)>,]+", source)
            if unread:
                pass
            elif not address:
                say("Read at gives the address of a page kept for the slice that says this version (its own site, or the place it is installed from), "
                    "or `not read: <why no page could be read>`: a version is read, never remembered")
            elif address.group(0).rstrip("./") not in by_address:
                say(f"{address.group(0)} is no page kept for the slice: read it with the page command first, so that the version is the page's and not a memory")
            elif re.search(r"\d+(\.\d+)*", version) and re.search(r"\d+(\.\d+)*", version).group(0) not in by_address[address.group(0).rstrip("./")]:
                say(f"the page kept from {address.group(0)} does not say {re.search(r'[0-9]+([.][0-9]+)*', version).group(0)}: the version is the one the page gives")
        if kind in ("package", "tool"):
            licence = one(block, "Licence")
            if not licence:
                say("a package and a tool say their `Licence`, as their own page gives it")
            elif kind == "package" and OBLIGES.search(licence) and not about(read_, name):
                say(f"its licence ({licence[:40]}) asks something of whoever ships the product, or is not free to use: accepting it is the owner's "
                    f"(`## O1`, `About: {name}`), with one that asks nothing among the options")
        if kind == "package" and not one(block, "Built-in"):
            say("a package says `Built-in:` why the runtime's own cannot do it: the runtime's own is the pick unless something of this slice forces more")
        if kind in ("package", "tool"):
            said = one(block, "Advisories")
            if not said:
                say("a package and a tool say their `Advisories`: `none listed: <where looked>`, `not read: <why>`, or the advisory itself")
            elif UNLOOKED.match(said):
                if not re.match(r"not (?:read|checked)\s*:\s*\S", said, re.I):
                    say("`Advisories: not read` says why: `not read: <why no list of advisories was looked at>`. It is counted as not looked for, never as none")
            elif re.match(r"none\b", said, re.I):
                if NOT_LOOKED.search(said):
                    say(f"`Advisories: {said[:60]}` says that nothing was looked at: that is `not read: <why>`, counted as not looked for. "
                        "`none listed` is said only of a place looked at")
                elif not PLACE.search(said):
                    say("`Advisories: none listed` says where it was looked (the page's address, or the command run): `none listed: <where looked>`; "
                        "where nothing was looked at, `not read: <why>`")
            elif not about(read_, name):
                say(f"it brings a known advisory: accepting it is the owner's (`## O1`, `About: {name}`), with the next candidate among the options")
        if one(block, "Costs") and not FREE.match(one(block, "Costs")) and not about(read_, name):
            say(f"it costs money ({one(block, 'Costs')[:40]}): that is the owner's (`## O1`, `About: {name}`)")
        if "language" in fors and not re.match(r"none\s*:\s*\S|\S.*\d", one(block, "Agrees with"), re.I):
            say("the language says `Agrees with:` each tool picked that reads the language's version (a linter, a type checker), with the versions "
                "its own page says it supports, this one among them; or `none: <why no tool picked reads it>`. A tool a version behind fails mid-build")
        if "packages" in fors and not re.match(r"(yes|no)\s*:\s*\S", one(block, "Safe by default"), re.I):
            say("what installs packages says `Safe by default:` `yes: <what it records and verifies unasked>` or `no: <the flag every install must then "
                "carry>`. Of two that are otherwise close, the one that is safe unasked is the pick")
        for each in fors:
            if each in bounds and bounds[each][0]:
                meets = one(block, "Meets")
                quoted = [quote.strip(" .,;") for quote in re.findall(r'"([^"]*)"', answers.plain(meets)) if len(quote.strip(" .,;")) >= 12]
                if re.match(r"unknown\s*:\s*\S", meets, re.I):
                    if not one(block, "Either way"):
                        say("what is assumed of a pick and not known says `Either way:` what the slice does so that it is safe whichever is true")
                elif not quoted:
                    say(f"{each} needs: {bounds[each][2]} `Meets` gives the pick's own documentation's words that say it does, in quotes (twelve letters or "
                        "more), from a page kept for the slice or a research document; or `unknown: <what is assumed>` with `Either way:`")
                for quote in quoted:
                    if quote not in words:
                        say(f"\"{quote[:50]}\" is in no page kept for the slice and no research document: quote the documentation's own words")
    needed, (given, none) = wanted(read_), picked(read_)
    for name in FIRST:
        if len(given.get(name, [])) > 1:
            found.append(f"{name} is picked twice ({', '.join(given[name])}): one pick")
    found += running_problems(read_, given, none)
    if vm_asked(read_):
        found += vm_problems(read_, given)
    for name, why in none.items():
        if name in needed and not why:
            found.append(f"{name} is under `## Not picked` with no reason")
    left = {name: what for name, what in needed.items() if name not in given and (name in FIRST or name not in none)}
    if left:
        found.append(f"{len(left)} things the slice forces have no pick ({', '.join(left)}): `next` lists them")
    sections = read_["sections"]
    if not read_["situation"]:
        found.append("`Situation:` says, before any pick, who builds this and keeps it, where it runs, and what the requirements limit: every pick is scaled to it")
    # The checks: a row a kind.
    rows = checks(read_)
    for kind in CHECKS:
        if kind not in rows:
            found.append(f"`## Checks` has no row for {kind}: a row a kind (| Check | With | Command | Limit or baseline |), or `not picked: <why>` in its second cell")
            continue
        with_, command, limit = rows[kind]
        if re.match(r"not picked\b", with_, re.I):
            if not re.match(r"not picked\s*:\s*\S", with_, re.I):
                found.append(f"the check of {kind} is not picked with no reason")
            elif kind == "imports and cycles" and not re.search(r"\bimport rule\b", with_, re.I):
                found.append("the check of imports and cycles needs no tool of the stack: the build's own import rule holds it, run by the gate at every step "
                             "from the design's parts, and the row says so in its second cell: `not picked: the build's import rule holds it`. "
                             "No stand-in: a rule that holds something else is never picked in its place")
            continue
        if not with_ or not command:
            found.append(f"the check of {kind} says what holds it and the exact command that runs it")
        elif PERSON.search(with_ + " " + command):
            found.append(f"the check of {kind} is held by a person ('{PERSON.search(with_ + ' ' + command).group(0)}'): a person is no tool. A row only a person "
                         "holds is `not picked: <who reads it, and when>`, and says so; a picked row names the tool and what of it holds the row")
        elif command.split()[0].lower().strip("`'\".,:;") in PROSE or ONCE.match(command):
            found.append(f"the check of {kind} gives '{command[:40]}' as its command, which is no command: the third cell is the command as it is typed "
                         "(`once a slice` goes in the last cell); a row no command runs is `not picked: <why>`")
        if kind in NUMBERED and not re.search(r"\d", limit):
            found.append(f"the check of {kind} gives its limits as numbers: a limit with no number has not been set")
        row = " ".join((with_, command, limit))
        if kind in ONCE_A_SLICE and not ONCE.search(row):
            found.append(f"the check of {kind} runs once a slice, at its end, and not at every step: its row says `once a slice`")
        elif kind not in ONCE_A_SLICE and ONCE.search(row):
            found.append(f"the check of {kind} runs at every step, in the gate: only {' and '.join(ONCE_A_SLICE)} are `once a slice`")
        given, defaults = numbers(kind, limit), {name: default for name, _pattern, default in LIMITS.get(kind, ())}
        missing = [name for name, number in given.items() if number is None]
        if missing:
            found.append(f"the check of {kind} gives its limits as numbers in its last cell, each a name and its number: none found for {', '.join(missing)}. "
                         "Where nothing asks another: " + ", ".join(f"{name} {defaults[name]}" for name in missing if name in defaults))
        looser = [f"{name} {number:g}, looser than {defaults[name]}" for name, number in given.items() if number is not None and number > defaults[name]]
        if looser and not LOOSER.search(row):
            found.append(f"the check of {kind} sets {'; '.join(looser)}: a looser number says why in its row, `looser: <why>`; a stricter one needs nothing")
        # Each number of the size limits names the rule or flag that holds it, or says it is not held (the paid pass of 2026-12-13: "depth 4"
        # with no rule picked for depth); so does each number of a test's time (a plan's "a test 5 seconds", beside a runner with no limit on a
        # test's time, stopped the first build that read it). One named in brackets after the number is paired with it; the rules the second
        # cell names are counted against the numbers with none, as many as there are, since the script cannot tell which of them holds which.
        named, counted = holders(kind, limit), {name: int(said.group(1)) for name, said in _counted(kind, limit).items() if said}
        bare = [name for name, held in named.items() if not held]
        spare = [rule for rule in dict.fromkeys(HOLDER.findall(with_)) if not any(rule in held for held in named.values())]
        if len(bare) > len(spare):
            found.append(f"the check of {kind} names {len(spare)} rules or flags for {len(bare)} numbers with none beside them "
                         f"({', '.join(f'{name} {counted[name]}' for name in bare)}): " + (
                             "each number is followed by the option, setting or plugin of the row's tool that holds it, in brackets "
                             "(`a test 5 seconds (--timeout 5)`), or by `(not held: <why no setting of the stack holds it>)`; a runner that has no "
                             "such limit is `not picked: <why>`" if kind in NUMBERED else
                             "each number is followed by the rule or flag of the tool that holds it, in brackets (`depth 4 (PLR1702)`), or by "
                             "`(not held: <why no rule of the stack holds it>)`"))
    for rule, uses in rules_of(read_).items():
        if len({kind for kind, _numbers in uses}) > 1 and len({held for _kind, held in uses}) > 1:
            said = " and ".join(f"{kind} at {', '.join(f'{number:g}' for number in held)}" for kind, held in sorted(uses))
            found.append(f"{rule} is named for {said}: one rule holds one number, and it counts one thing. A kind no tool of the stack counts is "
                         "`not picked: <why>`, not held by another kind's rule under its name")
    for name in ("install", "test", "check"):
        if not lines_of(sections.get("commands", []), name):
            found.append(f"`## Commands` gives `- {name}:` exactly as it is typed" + {
                "install": ", the lockfile held to: what is installed is what was locked", "test": "",
                "check": ": the one command that runs every check and the tests, the same on this machine before a push and in CI (what it runs is written with the first build)"}[name])
    for name, what in (("Runtime", "`there already: <what in this VM answers, and its version>` or `installed with: <the command>`"),
                       ("Hosts", "the hosts an install fetches from, which the user allows before a build (the VM is locked to its list then), or `none: <why>`")):
        if not lines_of(sections.get("the vm", []), name):
            found.append(f"`## The VM` says `{name}:` {what}")
    # Where the code is kept.
    repository = sections.get("repository", [])
    for name in ("Branch", "Remote", "Commits as", "Ignored", "Systems", "CI"):
        if not lines_of(repository, name):
            found.append(f"`## Repository` says its `{name}:`")
    remote = remote_of(read_)
    if read_["origin"]:
        own = re.sub(r"\.git$", "", read_["origin"]).rstrip("/").split(":")[-1].split("/")[-2:]
        if remote and "/".join(own).lower() not in remote.lower():
            found.append(f"the project already has a remote ({read_['origin']}): `Remote:` names it, as found. One that exists is never replaced, renamed or joined by another")
        # Only what is still asked is refused. What the owner decided, and the remote then made at their word, stays: it is the record
        # (refused too, every session of the runs of 2026-12-05 took the block out, and one lost the owner's words with it).
        if any(not one(block, "Decided") for block in about(read_, "remote")):
            found.append(f"the project already has a remote ({read_['origin']}): nothing about it is asked of the owner. A decision they "
                         "already took stays as its record, with its `Decided:` line")
    elif remote:
        asked = about(read_, "remote")
        if not asked:
            found.append("the project has no remote: where the code is kept and who can see it is the owner's, once (`## O1`, `About: remote`): private under "
                         "their own account, public, or none yet. Until they say, `Remote: none yet`")
        elif not re.match(r"none\b", remote, re.I) and not all(one(block, "Decided") for block in asked):
            found.append("`Remote:` names one before the owner has decided: `none yet` until then")
        elif not re.match(r"none\b", remote, re.I):
            found.append(f"`Remote:` names {remote[:60]} and this copy of the project has no remote named origin: it is made as the owner decided "
                         "(here, with the code host's own tool, where it is signed in; else by the user on their own machine), then "
                         "`git remote add origin <its address>` here; where origin is the VM's own copy of the user's folder, "
                         "`git remote rename origin host` comes first. Nothing of the user's account is searched or read to find one")
    listed = [each.strip().strip("`") for each in re.split(r"[,;]", lines_of(repository, "Ignored")) if each.strip().strip("`")]
    patterns = [re.sub(r"\s*\(.*$", "", each.partition(":")[2].strip() or each) for each in listed]
    if listed and not any(SECRET.search(each) for each in patterns):
        found.append("`Ignored:` names where a secret would sit on this machine (`.env` at least): what is never committed is said before there is anything to commit")
    lacking = [each for each in patterns if each and each not in read_["ignored"] and each.rstrip("/") not in [line.rstrip("/") for line in read_["ignored"]]]
    if lacking:
        found.append(f"`.gitignore` at the project's root lacks {', '.join(lacking[:6])}: add them there with your file tool, a line each; nothing is taken out of one that exists")
    systems = lines_of(repository, "Systems")
    # One system is a whole answer (the owner's word for 0.1.29: a hosted product's checks are run once, not once a system); two still draw, and
    # `<one> only: ...`, as plans drew it before.
    if systems and not SYSTEMS.search(systems) and not re.search(r"\bonly\s*:\s*\S", systems, re.I):
        found.append("`Systems:` names the system the checks run on: the one the product is deployed on (Linux for anything hosted), and a second only "
                     "where the requirements have a person run the product itself on it")
    if "not picked" not in sections:
        found.append("`## Not picked` names what nothing of this slice forces (where it will run for good, how it is deployed, sign-in, a store that only a "
                     "later slice needs), each with whose it is when something does; or `- nothing: <why>`. What is left out is not told from what was forgotten")
    if read_["manifests"] and not all(any(name in line for line in sections.get("already there", [])) for name in read_["manifests"]):
        found.append(f"the project already has a stack ({', '.join(read_['manifests'])}) and the document does not say so: read it, then `## Already there` names "
                     "each file and what it settles. What is there is the pick; another is the owner's to ask for")
    for line in back(read_):
        if line.partition(":")[0].strip().lower() not in BACK or not line.partition(":")[2].strip():
            found.append(f"`## Goes back` names the stage whose it is ({', '.join(BACK)}), then what: '{line[:60]}'")
    return found, left


def running_problems(read_, given, none):
    """What does not hold of the running product's picks and their commands, where the stack names any of them (`running_asked`): each asked one
    picked once or not picked with why; with a screen, the journeys picked; the journeys' two commands where they are picked, and each `not picked:
    <why>` where they are not."""
    found, asked = [], running_wanted(read_)
    for name in RUNNING:
        if len(given.get(name, [])) > 1:
            found.append(f"{name} is picked twice ({', '.join(given[name])}): one pick")
        if name in given and name in none:
            found.append(f"{name} is picked ({', '.join(given[name])}) and under `## Not picked` too: one or the other")
    for name, what in asked.items():
        if name in none and not none[name]:
            found.append(f"{name} is under `## Not picked` with no reason: `- {name}: <why>`")
        elif name not in given and name not in none:
            found.append(f"nothing is picked for {name}: {what}. A pick `For: {name}`, or under `## Not picked`, `- {name}: <why>`")
        elif name == "integration" and name in none:
            found.append("the integration client is always picked where the product runs: a row's own test speaks to the product whole with it")
        elif name == "journeys" and name in none and read_.get("has screens"):
            found.append("the slice has a screen, so the journeys are picked (`For: journeys`): what only a browser shows is a journey's, recorded with a "
                         "video and a trace")
    if not asked:
        return found
    for block in read_["blocks"]:
        # The journey tool's browser is installed by its own command on the VM's system, from that system's packages: a version that does not support
        # the system fails there (met in the trial's second round, 2026-12-19: Playwright 1.49.1's install asked Debian 13 for font packages it no
        # longer has, and exited 100). Its pick says the system its version supports, as its page names it.
        if block["name"] in given.get("journeys", []) and not re.search(r"\d|^not read\s*:\s*\S", one(block, "Agrees with"), re.I):
            found.append(f"{block['name']} (line {block['line']}): the journey tool says `Agrees with:` the system the VM runs and that its version supports, "
                         "as its own page names it (`Agrees with: Debian 13, which the version's page lists`), or `Agrees with: not read: <why>`, counted: "
                         "its browser is installed from that system's packages, and a version that does not support it fails at step 0")
    commands = read_["sections"].get("commands", [])
    picks = "journeys" in given
    for name, what in JOURNEY_COMMANDS.items():
        said = lines_of(commands, name)
        if picks and (not said or re.match(r"not picked\b", said, re.I)):
            found.append(f"`## Commands` gives `- {name}:` exactly as it is typed, since the journeys are picked: {what}")
        elif not picks and not re.match(r"not picked\s*:\s*\S", said, re.I):
            found.append(f"`## Commands` gives `- {name}: not picked: <why>`, since the journeys are not picked")
    return found


def drawing(read_):
    """The text of NNN_stacked.md and the line said of it."""
    bounds, (given, none) = boundaries(read_), picked(read_)
    picks = [block for block in read_["blocks"] if block["letter"] == "P"]
    kinds = [one(block, "Kind").lower().split(":")[0].strip() for block in picks]
    lines = ["# Stacked", "", STAMP % (read_["mark"], len(waiting(read_)), len(back(read_))), *([RUNNING_STAMP] if running_asked(read_) else []), *([VM_STAMP] if vm_asked(read_) else []), "",
             "Drawn by script from the stack, the design and the screens. Nothing here is written by hand: change the stack and draw again.", "",
             f"Situation: {read_['situation']}", "", "## Picked", "", "| For | Pick | Kind | Version | Read at |", "|---|---|---|---|---|"]
    for block in picks:
        lines.append(f"| {one(block, 'For')} | {one(block, 'Pick')} | {one(block, 'Kind')} | {one(block, 'Version') or '-'} | {one(block, 'Read at') or '-'} |")
    lines += ["", "## Why each, and what it gives up", ""]
    for block in picks:
        lines += [f"### {block['name']}: {block['title']}", f"Because: {one(block, 'Because')}", f"Instead of: {one(block, 'Instead of')}", f"Gives up: {one(block, 'Gives up')}",
                  *[f"{field}: {one(block, field)}" for field in ("Built-in", "Licence", "Advisories", "Costs", "Safe by default", "Agrees with") if one(block, field)], ""]
    lines += ["## What each forced boundary needs, and what says the pick does it", ""]
    forced = [name for name, each in bounds.items() if each[0]]
    for name in forced:
        lines.append(f"- {name} needs: {bounds[name][2]}")
        for block in picks:
            if name in re.findall(r"\bB\d+\b", one(block, "For")):
                lines.append(f"  - {block['name']} ({one(block, 'Pick')}): {one(block, 'Meets')}" + (f" Either way: {one(block, 'Either way')}" if one(block, "Either way") else ""))
    lines += [] if forced else ["None is forced."]
    lines += ["", "## Not forced: held in memory in this slice, and nothing picked", ""]
    lines += [f"- {name}: {each[1]}" for name, each in bounds.items() if not each[0]] or ["None."]
    lines += ["", "## Checks", "", "| Check | With | Command | Limit or baseline |", "|---|---|---|---|"]
    lines += [f"| {kind} | {with_} | {command} | {limit} |" for kind, (with_, command, limit) in checks(read_).items()]
    for heading in ("commands", "the vm", "repository"):
        lines += ["", f"## {heading.capitalize() if heading != 'the vm' else 'The VM'}", "", *read_["sections"].get(heading, [])]
    lines += ["", "## For the owner, by harm", ""]
    rank = lambda block: answers.HARMS.index(one(block, "Harm").lower().split()[0].strip(".,:;")) if one(block, "Harm") else 2   # noqa: E731
    for block in sorted(waiting(read_), key=rank):
        lines += [f"### {block['name']}: {block['title']} ({one(block, 'Harm')})", one(block, "Says"), "",
                  *[f"- {each.strip()}" for each in one(block, "Options").split("|") if each.strip()], "",
                  f"Recommended: {one(block, 'Recommended')}", f"If left: {one(block, 'If left')}", ""]
    lines += [] if waiting(read_) else ["Nothing.", ""]
    lines += ["## Decided by the owner", ""]
    lines += [f"- {block['name']}: {block['title']}: {one(block, 'Decided')}" for block in read_["blocks"] if block["letter"] == "O" and one(block, "Decided")] or ["Nothing."]
    lines += ["", "## Versions no page says", ""]
    lines += [f"- {block['name']} ({one(block, 'Pick')} {one(block, 'Version')}): {one(block, 'Read at')}" for block in not_read(read_)] or ["None: every version is the one a kept page gives."]
    lines += ["", "## Advisories not looked for", ""]
    lines += [f"- {block['name']} ({one(block, 'Pick')}): {one(block, 'Advisories')}" for block in unlooked(read_)] or ["None."]
    lines += ["", "## Numbers no rule holds", ""]
    lines += [f"- {kind}: {name} {number}: {why}" for kind, name, number, why in not_held(read_)] or ["None: each number names the rule that holds it."]
    lines += ["", "## Not picked", "", *(read_["sections"].get("not picked") or ["Nothing."])]
    if read_["sections"].get("already there"):
        lines += ["", "## Already there", "", *read_["sections"]["already there"]]
    lines += ["", "## Goes back", ""]
    lines += [f"- {line}" for line in back(read_)] or ["Nothing."]
    rows = checks(read_)
    remote = remote_of(read_)
    said = (f"{len(picks)} picks ({kinds.count('runtime')} runtime, {kinds.count('built-in')} built in, {kinds.count('package')} packages, {kinds.count('tool')} tools); "
            f"{len([name for name in forced if name in given])} of {len(forced)} forced boundaries have what stands behind them, {len(bounds) - len(forced)} not forced are held "
            f"in memory; {len(rows)} checks, {sum(1 for each in rows.values() if re.match(r'not picked', each[0], re.I))} not picked, "
            f"{sum(1 for kind, each in rows.items() if kind in ONCE_A_SLICE and not re.match(r'not picked', each[0], re.I))} once a slice; "
            f"{len(not_read(read_))} versions no page says; remote: {'none yet' if re.match(r'none', remote, re.I) else remote}; "
            f"{len(waiting(read_))} decisions wait for the owner; {len(back(read_))} go back to an earlier stage")
    return "\n".join(lines) + "\n", said


def state(folder):
    read_ = load(folder)
    if read_["document"] is None:
        return "none"
    text = read_["stacked"].read_text(encoding="utf-8") if read_["stacked"].is_file() else ""
    match = re.search(r"<!-- drawn from: " + read_["mark"] + r"; waiting: (\d+); back: (\d+) -->", text)
    if match:
        return f"drawn, {match.group(1)} waiting, {match.group(2)} back"
    if text:
        return "stale: the design, the screens or the stack changed after it was drawn"
    needed, (given, none) = wanted(read_), picked(read_)
    return f"written {len([name for name in needed if name in given or name in none])} of {len(needed)}"


def keep(read_, text, said, out):
    try:
        read_["stacked"].write_text(text, encoding="utf-8", newline="\n")
    except OSError as error:
        print(f"drawn, and not written ({read_['stacked']}: {error.strerror}): {said}. Say so; do not write it by hand.", file=out)
        return 0
    print(f"drawn: {read_['stacked']}: {said}", file=out)
    return 0


def main(arguments, out=sys.stdout):
    if len(arguments) < 2 or arguments[0] not in ("next", "draw", "state"):
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    if command == "state":
        print(state(folder), file=out)
        return 0
    read_ = load(folder)
    if read_["designed"] is None or not read_["designed"].is_file():
        print("no design drawn in the slice's folder: the stack is picked against what the design's boundaries need, and it comes first", file=out)
        return 1
    text = read_["document"].read_text(encoding="utf-8") if read_["document"] else ""
    skipped = bool(text) and not read_["blocks"] and answers.SKIPPED.search(text)
    if command == "next":
        needed = wanted(read_)
        found, left = problems(read_) if read_["document"] and not skipped else ([], needed)
        print(f"{len(needed) - len(left)} of {len(needed)} things the slice forces have their pick; {len(left)} are left. Each is named in a pick's `For:` "
              "(a tactical part may instead have its line under `## Not picked`, with why):", file=out)
        for name, what in left.items():
            print(f"- {name}: {what}", file=out)
        given, none = picked(read_)
        asked = running_wanted(read_)
        print("\nThe running product's picks, asked of a stack that names any of them (`For: integration`, `For: parser`, `For: journeys`, or a line under "
              "`## Not picked`), and of no stack drawn before they were: " + ("; ".join(
                  f"{name}: " + (", ".join(given[name]) if name in given else f"not picked ({none[name]})" if name in none else f"no pick yet ({what})")
                  for name, what in asked.items()) if asked else "none named, so none asked"), file=out)
        bounds = boundaries(read_)
        free = [f"{name} ({each[1]})" for name, each in bounds.items() if not each[0]]
        print("\nNot forced, the design says, so nothing is picked for them: " + ("; ".join(free) if free else "none"), file=out)
        committed = design.outside({**read_, "blocks": read_["design"]})
        if committed:
            print("Committed to already, and never picked again here: " + ", ".join(committed.values()) + " (how the part that isolates one reaches it is a pick)", file=out)
        system = read_["system"]
        if system:
            print("The design system's platform: " + (re.search(r"^Platform:\s*(.*)$", system["bytes"].decode("utf-8", "replace"), re.M) or [None, "not said"])[1], file=out)
        print(f"The project's remote: {read_['origin'] or 'none: where the code is kept and who can see it is the owner`s, asked once'}", file=out)
        print("Already there: " + (", ".join(read_["manifests"]) + ": the project has a stack; read it before any pick" if read_["manifests"] else "no file that says a stack: nothing is picked yet"), file=out)
        print(f"Pages kept for the slice: {len(read_['kept'])}. A version and what a boundary needs are read from a page, never remembered.", file=out)
        print("The checks, a row each under `## Checks`: " + ", ".join(CHECKS) + ". A tool a row names that is no pick already is a pick of its own (`For: checks`)", file=out)
        print("Their numbers where nothing asks another: " + ", ".join(f"{name} {default}" for each in LIMITS.values() for name, _pattern, default in each)
              + "; a stricter one freely, a looser one with `looser: <why>` in its row. Coverage and duplication are figures reported, never a "
              + "threshold in the check. "
              + f"Once a slice, at its end, and so marked in the row (`once a slice`): {' and '.join(ONCE_A_SLICE)}; every other at every step. "
              + "Each number of the size limits followed by the rule or flag that holds it, in brackets (`depth 4 (PLR1702)`), and each number of "
              + f"{' and '.join(NUMBERED)} by the option, setting or plugin of the row's tool that holds it (`a test 5 seconds (--timeout 5)`), "
              + "or by `(not held: <why>)`; a runner with no such limit is `not picked: <why>`", file=out)
        if read_["document"] and not skipped:
            held = not_held(read_)
            print("Numbers no rule holds: " + ("; ".join(f"{kind}: {name} {number} ({why})" for kind, name, number, why in held) if held else "none said"), file=out)
            unread = unlooked(read_)
            print("Advisories not looked for: " + ("; ".join(f"{block['name']} ({one(block, 'Pick')}): {one(block, 'Advisories')}" for block in unread) if unread else "none"),
                  file=out)
        if found:
            print("\nNot holding as written:\n" + "\n".join(found), file=out)
        return 0
    if read_["document"] is None:
        print("no stack yet: write NNN_stack.md in the slice's folder, NNN the next number there", file=out)
        return 1
    if skipped:
        drawn = "\n".join(["# Stacked", "", STAMP % (read_["mark"], 0, 0), "", text.strip(), "",
                           f"None of the {len(wanted(read_))} things the slice forces has a pick: what it is built with and where it is kept are left to whoever builds it.", ""])
        return keep(read_, drawn, "skipped at the user's word: nothing is picked", out)
    found, _left = problems(read_)
    if found:
        print("\n".join(found), file=out)
        return 1
    drawn, said = drawing(read_)
    return keep(read_, drawn, said, out)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
