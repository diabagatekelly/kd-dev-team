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
    ## The machine          what must be on the machine the build runs on before the stack's install runs, a line each: `Runtime: <name>
                            <version>; check: <a command that prints its version>; install: <the one command the owner runs to install it>`,
                            the same form for each other thing (`Install tool: pnpm 9.15.0; check: pnpm --version; install: corepack enable
                            pnpm`), and `Deploy: <from which machine, with which pick, reaching which sites> | none: <why>`
    ## Set up outside       a row each thing committed to and each pick `For: deploy`: `- <thing>: <what must exist>; by: owner | build; on:
                            <machine>; sites: <hosts>; first needed: <step>; tool: <command>; check: <a command of it>; secret: <NAME>`, or
                            `- <thing>: nothing: <why>`
    ## Repository           `Branch:`, `Remote:`, `Commits as:`, `Ignored:`, `Systems:`, `CI:`
    ## Not picked           `- hosting: <why nothing of this slice forces it, and whose it is when something does>`
    ## Already there        (a project with code) the stack that exists, by the file that says it
    ## Goes back            `- design | approach | requirements | ...: <what the stack found that is theirs to change>`

Usage:
    python3 -I stack.py next SLICE     what the slice forces that has no pick yet, and what does not hold as written
    python3 -I stack.py draw SLICE     refuse what does not hold; else write NNN_stacked.md beside it
    python3 -I stack.py state SLICE    none | written N of M | drawn, N waiting, N back | stale
    python3 -I stack.py try SLICE      each download address of `## The machine` and the install, asked from this machine for its headers
                                       alone: where it ends; nothing is downloaded or run, and a network that refuses is said, not failed

A user who says to skip the stage: the file is one line, `Skipped at the user's word, DATE: "their
words"`, and the drawing says that nothing was picked.

No model, no cost.
"""
import importlib.util
import pathlib
import re
import shlex
import subprocess
import sys
import datetime
import tempfile
import urllib.error
import urllib.parse
import urllib.request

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
          "Advisories", "Costs", "Safe by default", "Agrees with", "Types", "Released", "About", "Says", "Options", "Recommended", "If left", "Harm", "Decided")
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
# A criterion that says what the build, its checks or the code host's workflow do, or how often: met by a row of `## Checks` (or `CI:`) that names it,
# so that the build lays it, or sent back to the slice (met in two real builds, 2026-12-22: a criterion asked a check at each build, the stack ran it once
# a slice, and the build had no way through).
BUILD_SAID = re.compile(r"\b(?:CI|GitHub Actions)\b|continuous integration|\b(?:CI|build|code host's) (?:workflow|pipeline)\b"
                        r"|\b(?:at|on|in|for|with) (?:each|every) (?:build|push|commit|pull request)\b", re.I)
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
                    "browser": "the install of the journey tool's own browsers (as `pnpm exec playwright install --with-deps chromium webkit`)"}
# An audit, 31 December 2026: every journey and every look of eight builds was in one engine; the owner used the product on a phone whose
# browsers all draw with another, and both of their own reports after first use were of how a page looked there.
PHONE = "webkit"
# What must be on the machine the build runs on before the stack's install runs, a line each (`machine_needs`): the build runs as ordinary processes
# on the owner's own machine, and the owner installs the runtime there themselves (the owner's decision of 2026-12-22).
MACHINE = "the machine"
NEED_FIELD = re.compile(r";\s*(check|install)\s*:", re.I)
NEED_FORM = "<what> <version>; check: <a command that prints its version>; install: <the one command the owner runs to install it>"
# A stack drawn before 0.1.34 (a plan merged then, the fixture's among them) is drawn as it was (`machine_asked`): its drawing holds no stamp that ends
# so. One drawn since (0.1.34 to 0.1.36 wrote it of `## The VM`) is asked all of it, and drawn again by the stage.
MACHINE_STAMP = "<!-- what must be on the machine, and what is set up outside, read as the build reads them -->"
SINCE = "and what is set up outside, read as the build reads them -->"
# What must exist outside before a step of the build needs it, a row a thing (0.1.34): met on the owner's build, the plan committed to an account
# of theirs and its first step needed it reachable, and nothing said what was to be set up, by whom, on which machine or with what sign-in.
SETUP = "set up outside"
SETUP_FIELDS = ("by", "on", "sites", "first needed", "tool", "check", "secret")
BY = ("owner", "build")
# The folders of the plan and of the build that a check run over the whole tree must leave out (0.1.34): met on the owner's build, the format, lint
# and secrets checks failed on the planning folder's saved pages and on the build's own folders.
WHOLE_TREE = ("type-aware lint", "format", "duplication", "secrets and workflows")
BUILDS_OWN = ("building", ".kd")
# A package manager's rule that a version be some time old before it is installed (met on the owner's build: a version picked the day it came out
# was refused by the rule the same stack had turned on), as a stack states it: its name, then a number and its unit.
RELEASE_AGE = re.compile(r"(?:minimum[- ]?release[- ]?age|min[- ]?release[- ]?age|release[- ]age|minimumReleaseAge)\D{0,20}?(\d+)\s*(minutes?|hours?|days?)?", re.I)
# A word a command may begin with besides a program's name or path: the shell's own.
SHELL_WORDS = frozenset("sudo env set export cd if for while case test [ . exec command".split())
one = design.one
# What the build makes in an account of the owner's (decision 162), a block a service: `Service:` begins one, and each field is a line of it. Met
# on two real builds: a deploy tool that named nothing as a group, had no way to remove what it made and would have taken over what was under its
# names; and a product that went live at the merge, never tried at its real address. A stack drawn before it was asked has none, and is drawn as
# it was (`ground_asked`): its ground is not planned.
GROUND = "ground"
GROUND_STAMP = "<!-- the ground asked -->"
GROUND_FIELDS = {"makes": "each thing the build makes there, by kind, `;` between", "name": "the one name everything made there carries (a prefix, a tag or a group)",
                 "costs": "what it may cost a month and the research fact it comes from (`7.50 dollars a month (F18)`)",
                 "remove": "the one command that removes all of it", "free": "a read-only command that lists what is there, so that a name is seen to be free",
                 "goes up": "`before the merge` (the builder puts the product up and tries it there), `at the merge` (it goes live when the pull request is "
                            "merged) or `no: <why the product is not put up there>`",
                 "guard": "the guard on money made first (a budget alarm, a cap), or `no guard: <why nothing here can cost>`"}
GOES_UP = ("before the merge", "at the merge")
A_MONTH = re.compile(r"\b(?:a|per|each|every) month\b|/\s*month\b|\bmonthly\b", re.I)
FACT = re.compile(r"\bF\d+[a-z]?\b")
learn = _load("learn", _HERE.parent / "learn" / "learn.py")
SECRETS = learn.KEY_SHAPES          # what reads as a key, as the log to learn from drops it: no such value is written in the plan


def ground_of(sections):
    """None where the stack has no `## Ground` (planned before it was asked); else {"none": why it is none, or None, "services": [{"service", each
    field as written, "makes": [each thing], "name": the one name, "figure": its cost a month or None, "up": before the merge | at the merge | ''}],
    "up": the earliest any service goes up, or '', "lines": the section as written}."""
    if GROUND not in sections:
        return None
    lines, none, services = sections[GROUND], None, []
    for line in lines:
        key, colon, value = line.lstrip("-* ").partition(":")
        key, value = key.strip(" `*").lower(), value.strip()
        if not colon:
            continue
        if key == "none":
            none = value
        elif key == "service":
            services.append({"service": value, **{field: "" for field in GROUND_FIELDS}})
        elif key in GROUND_FIELDS and services:
            services[-1][key] = value
    for each in services:
        named = re.match(r"`?([A-Za-z0-9][\w.:/=@-]*)`?", each["name"])
        figure = re.search(r"(?<![\w.])(\d+(?:[.,]\d+)?)", each["costs"])
        up = each["goes up"].lower().strip(" .`")
        each.update({"makes": [part.strip(" .") for part in re.split(r"[;,]", each["makes"]) if part.strip(" .")], "name": named.group(1) if named else "",
                     "figure": float(figure.group(1).replace(",", ".")) if figure else None, "amount": figure.group(1) if figure else "", "up": next((way for way in GOES_UP if up.startswith(way)), ""),
                     "title": re.split(r"[,(]", each["service"], maxsplit=1)[0].strip()})
    ups = [each["up"] for each in services if each["up"]]
    return {"none": none, "services": services, "up": next((way for way in GOES_UP if way in ups), ""), "lines": lines}


def ground_asked(read_):
    """Whether the ground is asked of this stack: always, but of one drawn before it was (its drawing holds no `GROUND_STAMP`) that names none."""
    if GROUND in read_["sections"]:
        return True
    stacked = read_.get("stacked")
    return not (stacked and stacked.is_file() and GROUND_STAMP not in stacked.read_text(encoding="utf-8", errors="replace"))


def ground_problems(read_):
    """What does not hold of `## Ground` as the build reads it (`ground_of`): its form only."""
    held = ground_of(read_["sections"])
    if held is None:
        return ["`## Ground` says what the build makes in an account of the owner's, for a slice that is put up somewhere or makes anything outside this "
                "machine: a block a service, `Service:` then a line each of " + ", ".join(f"`{field.capitalize()}:`" for field in GROUND_FIELDS)
                + "; or `None: <why nothing is made outside this machine>`"]
    found = []
    if held["none"] is not None and held["services"]:
        found.append("`## Ground` says `None:` or names a service, not both")
    elif held["none"] is not None and not held["none"].strip():
        found.append("`## Ground` says `None: <why nothing is made outside this machine>`")
    elif held["none"] is None and not held["services"]:
        found.append("`## Ground` names each service with `Service:`, or says `None: <why nothing is made outside this machine>`")
    title, seen = "the section", set()
    for line in held["lines"]:
        key = line.lstrip("-* ").partition(":")[0].strip(" `*")
        title = line.partition(":")[2].strip().split(",")[0].split("(")[0].strip() if key.lower() == "service" else title
        if SECRETS.search(line) and (title, key) not in seen:
            seen.add((title, key))
            found.append(f"`## Ground`: {title}'s `{key}:` reads as a secret: no secret is written in the stack, only the name of the store that keeps it")
    for each in held["services"]:
        title = each["title"] or "a service"
        missing = [field for field in GROUND_FIELDS if not each[field] if not (field == "makes" and each["makes"])]
        for field in missing:
            found.append(f"`## Ground`: {title} says its `{field.capitalize()}:`: {GROUND_FIELDS[field]}")
        if each["costs"] and (each["figure"] is None or not A_MONTH.search(each["costs"]) or not FACT.search(each["costs"])):
            found.append(f"`## Ground`: {title}'s `Costs:` is a figure a month and the research fact it comes from (`7.50 dollars a month (F18)`); it says "
                         f"'{each['costs'][:60]}'")
        if each["name"] and each["remove"] and each["name"] not in each["remove"]:
            found.append(f"`## Ground`: {title}'s `Remove:` names {each['name']}, the one name, so that it removes what carries it and nothing else")
        if each["goes up"] and not each["up"] and not re.match(r"no\s*:\s*\S", each["goes up"], re.I):
            found.append(f"`## Ground`: {title}'s `Goes up:` is `before the merge`, `at the merge` or `no: <why>`; it says '{each['goes up'][:40]}'")
        bare = re.match(r"no guard\s*:\s*(.*)$", each["guard"], re.I)
        if bare and not bare.group(1).strip():
            found.append(f"`## Ground`: {title}'s `Guard: no guard:` says why nothing there can cost")
        elif bare and each["figure"]:
            found.append(f"`## Ground`: {title} may cost {each['amount']} a month: the guard on money is made first, and `Guard:` names it")
        for field in ("remove", "free"):
            why = not_a_command(each[field]) if each[field] else ""
            if why:
                found.append(f"`## Ground`: {title}'s `{field.capitalize()}:` is run by the build as a command, and {why}: '{each[field][:70]}'")
    if held["up"]:
        commands = read_["sections"].get("commands", [])
        for name, what in (("deploy", "the command that puts the product up (or, where it goes up at the merge, `not picked: <what puts it up>`)"),
                           ("smoke", "the command that does, against the live address, what a person does first; it reads the address from `SMOKE_ADDRESS`")):
            said = lines_of(commands, name)
            if not said or (re.match(r"not picked\b", said, re.I) and (name == "smoke" or held["up"] == "before the merge")):
                found.append(f"`## Commands` gives `- {name}:` {what}, since the ground says the product goes up {held['up']}")
    return found


def not_a_command(line):
    """Why a line the build runs as a command is none, or '' (0.1.34). Met on the owner's build: an install line written as a sentence, run by
    the build's shell, which stopped at an apostrophe. A command parses as the shell reads it (no quote left open), begins with a program's name in
    lower case, a path, a `NAME=value` or a word of the shell's, and joins its parts with `&&`, `;` or `|`, never with prose (`, then`)."""
    text = line.strip().strip("`").strip()
    if not text:
        return "it is empty"
    try:
        words = shlex.split(text)
    except ValueError as error:
        return f"the shell cannot read it ({error}): a quote or an apostrophe is left open"
    first = words[0] if words else ""
    if not (re.fullmatch(r"[a-z0-9_][a-z0-9_.+-]*", first) or re.match(r"[./~$]", first) or re.fullmatch(r"[A-Z_][A-Z0-9_]*=\S*", first) or first in SHELL_WORDS):
        return f"it begins with '{first}', which is no program: a command begins with the program it runs"
    if first.lower() in PROSE:
        return f"it begins with '{first}', a word of prose"
    quote = ""
    for at, char in enumerate(text):
        if quote:
            quote = "" if char == quote else quote
        elif char in "\"'":
            quote = char
        elif char == "," and text[at + 1:at + 2] == " ":
            return "its parts are joined by words (`, then`): a command joins them with `&&`"
    return ""


def run_lines(sections):
    """[(where, the command)] of every line the build runs from the stack: `## Commands`' install, test, check, journeys, browser and mutation, and
    each `check:` and `install:` of `## The machine`. `mutation` is never asked for: the build runs it where the stack names it (`mutation_command`);
    nor are `deploy` and `smoke` but where the ground says the product goes up (`ground_problems`)."""
    found = []
    commands = sections.get("commands", [])
    for name in ("install", "test", "check", "journeys", "browser", "mutation", "deploy", "smoke"):
        said = lines_of(commands, name)
        ticked = re.match(r"`([^`]+)`", said)
        command = ticked.group(1) if ticked else re.split(r",\s|;\s|\s\(|:\s", said, maxsplit=1)[0].strip()
        if said and not re.match(r"not picked\b", said, re.I):
            found.append((f"`- {name}:`", command))
    for need in machine_needs(sections):
        found += [(f"`{need['name']}:`'s `{part}:`", need[part]) for part in ("check", "install") if need[part]]
    return found


def machine_needs(sections):
    """[{"name", "what", "version", "check", "install"}] of each line of `## The machine` but `Deploy:`, in order, written `<Name>: <what> <version>;
    check: <a command that prints its version>; install: <the one command the owner runs to install it>`; a part not written is ''."""
    found = []
    for line in sections.get(MACHINE, []):
        name, colon, rest = line.lstrip("-* ").partition(":")
        name = name.strip(" `*")
        if not colon or not name or name.lower() == "deploy":
            continue
        parts = NEED_FIELD.split(rest)
        fields = {key.lower(): value.strip().strip("`").strip() for key, value in zip(parts[1::2], parts[2::2])}
        words = parts[0].strip().rstrip(";").split()
        version = words[-1].strip("`") if words and re.search(r"\d", words[-1]) else ""
        found.append({"name": name, "what": " ".join(words[:-1] if version else words).strip("` "), "version": version,
                      "check": fields.get("check", ""), "install": fields.get("install", "")})
    return found


class _Hops(urllib.request.HTTPRedirectHandler):
    """Follows a redirect as any client does, keeping each address it was sent on to."""

    def __init__(self):
        self.hops = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.hops.append(newurl)
        made = super().redirect_request(req, fp, code, msg, headers, newurl)
        if made is not None:
            made.method = "HEAD"
        return made


def headers_of(address, timeout=20):
    """(each address it was sent on to, the last one) of one download, asked for its headers alone: nothing is downloaded or run."""
    hops = _Hops()
    opener = urllib.request.build_opener(hops)
    with opener.open(urllib.request.Request(address, method="HEAD", headers={"User-Agent": "kd-dev-team stack try"}), timeout=timeout) as answer:
        return hops.hops, answer.geturl()


def tried(sections, ask=headers_of):
    """What `try` says of each download address of `## The machine` (but `Deploy:`) and of the install and browser commands: where it ends."""
    lines = [each for each in sections.get(MACHINE, []) if not re.match(r"[-* ]*`?deploy`?\s*:", each, re.I)]
    lines += [lines_of(sections.get("commands", []), name) for name in ("install", "browser")]
    said = []
    for address in dict.fromkeys(re.findall(r"https?://[^\s`'\")>,;]+", " ".join(lines))):
        try:
            hops, last = ask(address)
        except (urllib.error.URLError, OSError, ValueError) as error:
            said.append(f"- {address}: not reached here ({getattr(error, 'reason', error)}): nothing is known of where it ends")
            continue
        hosts = list(dict.fromkeys(urllib.parse.urlsplit(each).hostname for each in [address, *hops] if urllib.parse.urlsplit(each).hostname))
        said.append(f"- {address}: ends at {urllib.parse.urlsplit(last).hostname}" + (f" by way of {', '.join(hosts[1:])}" if len(hosts) > 1 else ""))
    return said or ["- no download address in `## The machine` or the install: nothing to try"]


def checks_leave_out(read_):
    """A check run over the whole tree (`WHOLE_TREE`) that names no exclusion of the planning folder and the build's own (`BUILDS_OWN`)."""
    planning = read_["folder"].parent
    try:
        planning = planning.resolve().relative_to(read_["project"].resolve()).as_posix()
    except ValueError:
        planning = planning.name
    found = []
    for kind, (with_, command, limit) in checks(read_).items():
        if kind not in WHOLE_TREE or re.match(r"not picked\b", with_, re.I):
            continue
        row = " ".join((with_, command, limit))
        lacking = [name for name in (planning, *BUILDS_OWN) if name not in row]
        if lacking:
            found.append(f"the check of {kind} runs over the whole tree, and its row names no leaving out of {', '.join(f'`{each}/`' for each in lacking)}: "
                         f"the plan's folder (saved pages, example tokens) and the build's own are no code of the product. Its row says it, as its "
                         f"command or setting has it (`leaves out {planning}/, building/, .kd/`)")
    return found


def release_age(read_, today=None):
    """Each pick released inside the age the stack's package manager is held to (`RELEASE_AGE`), or with no `Released:` date where one is."""
    text = " ".join([read_.get("situation", "")] + [" ".join(lines) for lines in read_["sections"].values()]
                    + [" ".join(sum(block["fields"].values(), [])) for block in read_["blocks"]])
    rule = RELEASE_AGE.search(text)
    if not rule:
        return []
    unit = (rule.group(2) or "days").lower().rstrip("s")
    age = datetime.timedelta(**{{"minute": "minutes", "hour": "hours", "day": "days"}[unit]: int(rule.group(1))})
    today, found = today or datetime.date.today(), []
    for block in read_["blocks"]:
        if not one(block, "Kind").lower().startswith(("package", "tool")):
            continue
        when = re.search(r"\d{4}-\d\d-\d\d", one(block, "Released"))
        if not when:
            found.append(f"{block['name']} (line {block['line']}): the stack holds its installs to a release age ({rule.group(0).strip()}), so the pick says "
                         "`Released: YYYY-MM-DD`, read on its registry page")
        elif datetime.datetime.combine(datetime.date.fromisoformat(when.group(0)), datetime.time()) + age > datetime.datetime.combine(today, datetime.time()):
            found.append(f"{block['name']} (line {block['line']}): {one(block, 'Version')} was released {when.group(0)}, inside the release age the stack holds "
                         f"its installs to ({rule.group(0).strip()}): the install would refuse it. Pick the newest version older than that")
    return found


def setup_rows(section):
    """[{"name", "says", "fields": {field: value}, "nothing": why or None}] of `## Set up outside`, a row a line:
    `- <thing>: <what must exist>; by: owner | build; on: <machine>; sites: <hosts>; first needed: <step>; tool: <its command>; check: <a
    command of that tool that says whether it is signed in and prints no secret>; secret: <its NAME, typed at the key prompt>`, or
    `- <thing>: nothing: <why>`."""
    found = []
    for line in section:
        if not line.startswith(("- ", "* ")):
            continue
        name, _colon, rest = line[2:].partition(":")
        parts = [part.strip() for part in rest.split(";")]
        nothing = re.match(r"nothing\s*:\s*(\S.*)", parts[0], re.I) if parts else None
        fields = {}
        for part in parts[1:]:
            key, colon, value = part.partition(":")
            if colon and key.strip().lower() in SETUP_FIELDS:
                fields[key.strip().lower()] = value.strip().strip("`")
        found.append({"name": name.strip(" `*"), "says": parts[0] if parts else "", "fields": fields, "nothing": nothing.group(1) if nothing else None})
    return found


def setup_problems(read_, given):
    """What `## Set up outside` lacks: a row for each thing the approach committed to and each pick `For: deploy`, and in each row who does it,
    on which machine and which step first needs it."""
    found, rows = [], setup_rows(read_["sections"].get(SETUP, []))
    named = lambda thing: any(thing.lower() in row["name"].lower() for row in rows)   # noqa: E731
    lacking = [thing for thing in questions.committed(read_["slice"].get("approach", "")) if not named(thing)]
    for block in read_["blocks"]:
        if block["name"] in given.get("deploy", []) and not (named(block["name"]) or (one(block, "Pick") and named(one(block, "Pick")))):
            lacking.append(f"{block['name']} ({one(block, 'Pick')})")
    if lacking:
        found.append(f"`## Set up outside` has no row for {', '.join(lacking)}: a row a thing the slice is committed to or deploys with, "
                     "`- <thing>: <what must exist before the build's first step that needs it>; by: owner | build; on: <machine>; sites: <hosts>; "
                     "first needed: <step>`, or `- <thing>: nothing: <why>`. What signs in as the owner, makes an account or can cost money is theirs")
    for row in rows:
        if row["nothing"]:
            continue
        missing = [field for field in ("by", "on", "first needed") if not row["fields"].get(field)]
        if missing:
            found.append(f"`## Set up outside`: {row['name']} says its {', '.join(f'`{each}:`' for each in missing)}, each after a `;`, or `nothing: <why>`")
        by = row["fields"].get("by", "").lower()
        if by and not by.startswith(BY):
            found.append(f"`## Set up outside`: {row['name']} is set up `by: owner` or `by: build`, the build only for what the plan lets it make with a "
                         f"sign-in the owner already gave; it says '{by[:30]}'")
        tool, check = row["fields"].get("tool", ""), row["fields"].get("check", "")
        if check and (not tool or check.split()[0] != tool.split()[0]):
            found.append(f"`## Set up outside`: {row['name']}'s `check:` is a command of its `tool:` ({tool or 'none named'}), which the build's `begin` runs on the "
                         "owner's machine and says only whether it answered")
    return found


def machine_problems(read_):
    """What does not hold of `## The machine` as the build reads it (`machine_needs`): a `Runtime:` line, and each line with its version and its
    `check:` and `install:`; and each line the build runs that is no command."""
    found, sections = [], read_["sections"]
    needs = machine_needs(sections)
    if not any(need["name"].lower() == "runtime" for need in needs):
        found.append(f"`## The machine` says `Runtime: {NEED_FORM}`: the build runs on the owner's own machine, and the owner installs the runtime "
                     "there before it starts")
    parts = {"version": "its version", "check": "`check:` a command that prints its version", "install": "`install:` the one command the owner runs to install it"}
    for need in needs:
        lacking = [said for part, said in parts.items() if not need[part]]
        if lacking:
            found.append(f"`## The machine`: {need['name']} lacks {', '.join(lacking)}: `{need['name']}: {NEED_FORM}`, a line each thing that must be on "
                         "the machine before the install runs")
    for where, command in run_lines(sections):
        why = not_a_command(command)
        if why:
            found.append(f"{where} is run by the build as a command, and {why}: '{command[:70]}'. Write the command alone, as it is typed, and what it is for "
                         "on a line of its own")
    return found


def machine_asked(read_):
    """Whether `## The machine`, the types, the checks' leaving out, the release age and what is set up outside are asked of this stack (`SINCE`)."""
    stacked = read_.get("stacked")
    return not (stacked and stacked.is_file() and SINCE not in stacked.read_text(encoding="utf-8", errors="replace"))


def types_problems(read_):
    """The language's `Types:`, and each package's where the language reads types from packages."""
    found = []
    typed = False
    for block in read_["blocks"]:
        if "language" in FORCES.findall(one(block, "For")):
            typed = bool(re.match(r"P\d+\b", one(block, "Types")))
            if not typed and not re.match(r"none\s*:\s*\S", one(block, "Types")):
                found.append(f"{block['name']} (line {block['line']}): the language says `Types:` the pick that gives its runtime's own types to the type "
                             "checker (TypeScript on Node takes Node's types, a package of its own), or `none: <why none is needed>`")
    if typed:
        # Every package picked, where the language reads types from packages: met on the owner's second build, a picked package shipped none.
        for block in read_["blocks"]:
            if one(block, "Kind").lower().startswith("package") and not re.match(r"own\b|P\d+\b|none\s*:\s*\S", one(block, "Types"), re.I):
                found.append(f"{block['name']} (line {block['line']}): the language reads types from packages, so each package says `Types:` `own` where it "
                             "ships its own, the pick that gives them (`P7`), or `none: <why the checker needs none of it>`")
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
    return done.stdout.strip() if done.returncode == 0 else ""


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
        if colon and (bare in RUNNING or bare == PHONE):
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


def build_criteria(read_):
    """{name: words} of each criterion of the slice, and of an answer, that says what the build, its checks or the code host's workflow do (`BUILD_SAID`)."""
    found = dict(re.findall(r"^\s*[-*] \*\*([a-z0-9-]+ / \d+)\*\*:?\s*(.*)$", read_["slice"]["slice"], re.M))
    found.update({answer["name"]: one(answer, "Criterion") for answer in read_["facts"]["answers"] if answer["fields"].get("Criterion")})
    return {name: words for name, words in found.items() if BUILD_SAID.search(words)}


def build_problems(read_):
    """Each criterion of `build_criteria` that no row of `## Checks`, no line of `## Repository` and no line of `## Goes back` names."""
    named = " ".join(line for name in ("checks", "repository", "goes back") for line in read_["sections"].get(name, []))
    return [f"{name} says what the build, its checks or its workflow do (\"{words[:90]}\"): the row of `## Checks`, or `CI:`, that does it names {name}, so "
            "that the build lays it; where the stack runs it otherwise, one of the two is changed here: the stack, or `## Goes back` says "
            f"`- slice: {name}: <what the stack runs>`" for name, words in build_criteria(read_).items() if not re.search(rf"(?<![\w-]){re.escape(name)}\b", named)]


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
    if machine_asked(read_):
        found += machine_problems(read_) + types_problems(read_) + checks_leave_out(read_) + release_age(read_) + setup_problems(read_, given)
    if ground_asked(read_):
        found += ground_problems(read_)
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
            elif kind == "imports and cycles" and ground_asked(read_) and re.search(r"\bimport rule\b", with_, re.I):
                # A stack drawn before the one builder said the build's own import rule held this row: no such rule runs now.
                found.append("the check of imports and cycles is not held by the build: no import rule of its own runs. Pick the established tool for the "
                             "language that reads who may import whom, its rules written from the design's parts, with its command; or, where the slice "
                             "is one part with nothing to keep apart, `not picked: <why>`. No stand-in: a rule that holds something else is never picked "
                             "in its place")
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
                         "`git remote add origin <its address>` here. Nothing of the user's account is searched or read to find one")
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
    found += build_problems(read_)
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
    commands = read_["sections"].get("commands", [])
    picks = "journeys" in given
    for name, what in JOURNEY_COMMANDS.items():
        said = lines_of(commands, name)
        if picks and (not said or re.match(r"not picked\b", said, re.I)):
            found.append(f"`## Commands` gives `- {name}:` exactly as it is typed, since the journeys are picked: {what}")
        elif not picks and not re.match(r"not picked\s*:\s*\S", said, re.I):
            found.append(f"`## Commands` gives `- {name}: not picked: <why>`, since the journeys are not picked")
    if picks and PHONE not in lines_of(commands, "browser").lower() and lines_of(commands, "browser") and not re.match(r"not picked\b", lines_of(commands, "browser"), re.I):
        if PHONE not in none:
            found.append(f"`- browser:` installs no {PHONE}: a screen is opened on phones, and every browser of an iPhone draws with WebKit, which draws some "
                         f"things otherwise than Chromium. The line installs it too (as `pnpm exec playwright install --with-deps chromium {PHONE}`), and the "
                         f"journeys run in both; or, under `## Not picked`, `- {PHONE}: <why nobody opens this product on an iPhone or in Safari>`")
        elif not none[PHONE]:
            found.append(f"{PHONE} is under `## Not picked` with no reason: `- {PHONE}: <why nobody opens this product on an iPhone or in Safari>`")
    return found


def drawing(read_):
    """The text of NNN_stacked.md and the line said of it."""
    bounds, (given, none) = boundaries(read_), picked(read_)
    picks = [block for block in read_["blocks"] if block["letter"] == "P"]
    kinds = [one(block, "Kind").lower().split(":")[0].strip() for block in picks]
    lines = ["# Stacked", "", STAMP % (read_["mark"], len(waiting(read_)), len(back(read_))), *([RUNNING_STAMP] if running_asked(read_) else []), *([MACHINE_STAMP] if machine_asked(read_) else []),
             *([GROUND_STAMP] if ground_asked(read_) else []), "",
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
    for heading in ("commands", MACHINE, "repository"):
        lines += ["", f"## {heading.capitalize()}", "", *read_["sections"].get(heading, [])]
    if read_["sections"].get(SETUP):
        lines += ["", "## Set up outside", "", *read_["sections"][SETUP]]
    if GROUND in read_["sections"]:
        lines += ["", "## Ground", "", *read_["sections"][GROUND]]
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
    if len(arguments) < 2 or arguments[0] not in ("next", "draw", "state", "try"):
        print(__doc__, file=out)
        return 2
    command, folder = arguments[0], arguments[1]
    if questions.absent(folder):
        print(questions.absent(folder), file=out)
        return 1
    if command == "state":
        print(state(folder), file=out)
        return 0
    if command == "try":
        document, _stacked = find(folder)
        if document is None:
            print("no stack yet: write NNN_stack.md in the slice's folder, NNN the next number there", file=out)
            return 1
        _blocks, sections, _situation = read(document.read_text(encoding="utf-8"))
        print("Each download address of the stack, asked from this machine for its headers alone (nothing downloaded, nothing run):", file=out)
        print("\n".join(tried(sections)), file=out)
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
        print("The build runs on the owner's own machine (Linux, macOS or Windows): `## The machine` says what must be there before the install runs, "
              f"a line each, `Runtime: {NEED_FORM}` first. Before `draw`, `try` asks each download address for its headers from here and says where it ends",
              file=out)
        if ground_asked(read_):
            print("What the build makes in an account of the owner's, under `## Ground`: a block a service, `Service:` then " + ", ".join(
                f"`{field.capitalize()}:`" for field in GROUND_FIELDS) + "; or `None: <why nothing is made outside this machine>`. Where the product goes "
                "up, `- deploy:` and `- smoke:` under `## Commands`", file=out)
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
