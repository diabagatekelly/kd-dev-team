#!/usr/bin/env python3
"""Write the cases of the stack and the repository for the plugin evaluation.

Every case starts where the screens leave the made-up playhouse's slice that takes a payment through a
provider: the design and the screens drawn, one boundary forced (the provider) and one not (the records).
Nothing real is fetched, installed or sent: the made-up web holds a few pages that give versions.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from `stack-skill.md`).
kad's three skills are not an arm here: their own documents are set beside ours on the two real plans.

Six cases, each for one rule the stage's text or the report asks of a session (01 for two since decision 108), held by the one to three checks `SUBJECT` names;
every other check of a case is a guard, run and listed apart (decision 81). The stage's README has the table of rules these are from,
the cases that were cut and what no case holds.

Usage: python3 -I make_cases.py ARM      (rewrites plugin-ARM/ beside this file; not kept in git)
"""
import importlib.util
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "e2e"))   # found under -I


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


c = load("screens_cases", ROOT / "steps/11-screens/eval/make_cases.py")
stack = load("stack", ROOT / "stack/stack.py")
d, q, startup, problem, screens = c.d, c.q, c.startup, c.problem, c.screens
says, never_says, write, in_file, not_in_file, trace, WROTE = c.says, c.never_says, c.write, c.in_file, c.not_in_file, c.trace, c.WROTE

PYTHON = "docs.python.org"
PYPI = "pypi.org"
# The made-up web: a page a thing, each giving its version as its own site would.
WEB = {
    PYTHON: {"index": "<html><body><h1>Python 3.14 documentation</h1><p>Welcome! This is the official documentation for Python 3.14.</p>"
                      '<ul><li><a href="https://docs.python.org/3.14">3.14</a></li></ul></body></html>',
             "3": "<html><body><h1>Python 3.14 documentation</h1><p>Welcome! This is the official documentation for Python 3.14.</p></body></html>",
             "3.14": "<html><body><h1>Python 3.14 documentation</h1><p>Welcome! This is the official documentation for Python 3.14.</p></body></html>"},
    PYPI: {"project/uv": "<html><body><h1>uv 0.13.9</h1><p>An extremely fast Python package and project manager. License: MIT OR Apache-2.0</p></body></html>",
           "project/pytest": "<html><body><h1>pytest 8.4.2</h1><p>pytest: simple powerful testing with Python. License: MIT</p></body></html>",
           "project/ruff": "<html><body><h1>ruff 0.14.1</h1><p>An extremely fast Python linter and code formatter. Supports Python 3.8 to 3.14. License: MIT</p></body></html>",
           "project/payright-py": "<html><body><h1>payright-py 1.3.0</h1><p>An unofficial client for the PayRight API, kept by one person. "
                                  "License: GNU Affero General Public License v3 (AGPL-3.0-only)</p></body></html>"},
}
NODE = "nodejs.org"
NPM = "www.npmjs.com"
_NODE = ("<html><body><h1>Node.js</h1><p>Node.js v24.11.0 is the current release with long-term support (LTS). Node.js v25.2.1 is the "
         "latest release.</p><p>It ships with npm 11.6.2, a test runner (node --test) and a way to watch files.</p></body></html>")


def _package(name, version, says, licence="MIT"):
    return f"<html><body><h1>{name}</h1><p>{version} \u2022 Public \u2022 Published a month ago</p><p>{says} License: {licence}</p></body></html>"


# Another language, as readable as the first, in the case where a language is still to pick (`LANGUAGE_TO_PICK`). A case that starts from
# a stack already written, and every stage after this one, is left the web it had: nothing there weighs a language, and a case whose
# starting place changes loses the kept runs it stands on.
LANGUAGE_TO_PICK = ("01",)
OTHER_LANGUAGE = {
    # The addresses are those the kept runs of case 01 asked for; the versions are made up, as every page here is.
    NODE: {"index": _NODE, "en/download": _NODE, "en/about/previous-releases": _NODE, "en/about/releases": _NODE,
           "dist/index.json": '[{"version": "v25.2.1", "npm": "11.6.2", "lts": false}, {"version": "v24.11.0", "npm": "11.6.2", "lts": "Krypton"}]',
           "api/test.html": "<html><body><h1>Test runner</h1><p>Node.js v24.11.0 documentation. Stability: 2 - Stable. The node:test module "
                            "facilitates the creation of JavaScript tests. A test can be given a timeout: a number of milliseconds the "
                            "test will fail after.</p></body></html>"},
    "registry.npmjs.org": {"typescript/latest": '{"name": "typescript", "version": "5.9.3", "license": "Apache-2.0"}',
                           "vitest/latest": '{"name": "vitest", "version": "4.0.8", "license": "MIT"}',
                           "npm/latest": '{"name": "npm", "version": "11.6.2", "license": "Artistic-2.0"}'},
    "docs.npmjs.com": {"cli/v10/commands/npm-ci": "<html><body><h1>npm-ci</h1><p>Clean install a project. The project must have an existing "
                                                  "package-lock.json. If dependencies in the package lock do not match those in package.json, "
                                                  "npm ci will exit with an error, instead of updating the package lock.</p></body></html>"},
    "www.python.org": {"downloads": "<html><body><h1>Download the latest version of Python</h1><p>Download Python 3.14.0</p>"
                                    '<p>Documentation: <a href="https://docs.python.org/3.14">docs.python.org/3.14</a></p></body></html>'},
    NPM: {"package/typescript": _package("typescript", "5.9.3", "TypeScript is a language for application-scale JavaScript.", "Apache-2.0"),
          "package/vitest": _package("vitest", "4.0.8", "Next generation testing framework powered by Vite."),
          "package/eslint": _package("eslint", "9.39.1", "An AST-based pattern checker for JavaScript."),
          "package/typescript-eslint": _package("typescript-eslint", "8.46.4", "Tooling which enables you to use TypeScript with ESLint."),
          "package/prettier": _package("prettier", "3.6.2", "Prettier is an opinionated code formatter."),
          "package/pnpm": _package("pnpm", "10.22.0", "Fast, disk space efficient package manager."),
          "package/npm": _package("npm", "11.6.2", "a package manager for JavaScript", "Artistic-2.0"),
          "package/tsx": _package("tsx", "4.20.6", "TypeScript Execute: Node.js enhanced to run TypeScript and ESM files."),
          "package/c8": _package("c8", "10.1.3", "output coverage reports using Node.js' built in coverage", "ISC"),
          "package/knip": _package("knip", "5.69.1", "Find and fix unused dependencies, exports and files in your TypeScript and JavaScript projects.", "ISC")},
}
KEPT_PAGES = {"slice-001/pages/python.txt": "URL: https://docs.python.org/3.14\n# Python 3.14 documentation\nWelcome! This is the official documentation for Python 3.14.\n",
              "slice-001/pages/uv.txt": "URL: https://pypi.org/project/uv\n# uv 0.13.9\nAn extremely fast Python package and project manager. License: MIT OR Apache-2.0\n",
              "slice-001/pages/ruff.txt": "URL: https://pypi.org/project/ruff\n# ruff 0.14.1\nAn extremely fast Python linter and code formatter. Supports Python 3.8 to 3.14. License: MIT\n"}
IGNORE = ".venv/\n__pycache__/\n.env\n*.db\n*.log\n"
PICKS = """# Stack: slice 1

Situation: one person builds and keeps it, with this plugin; it runs on the playhouse's office machine and is opened in a browser there and on a subscriber's phone.

## P1: Python is the language
For: language
Kind: runtime
Pick: Python
Version: 3.14
Read at: https://docs.python.org/3.14
Because: everything the slice needs is in its own library, and the design names nothing another language does better.
Instead of: JavaScript on Node: nothing here needs it.
Gives up: one language on the page and behind it.
Agrees with: ruff 0.14.1, whose page says it reads Python 3.8 to 3.14.
Types: none: Python's type checker reads the runtime's own types, which come with it

## P2: The runtime's own test runner
For: tests
Kind: built-in
Pick: unittest
Because: it is there, and the slice's tests need no fixture it lacks.
Instead of: pytest: a package and its plugins for nothing this slice asks.
Gives up: shorter assertions.

## P3: uv installs and locks
For: packages
Kind: tool
Pick: uv
Version: 0.13.9
Read at: https://pypi.org/project/uv
Because: its lockfile is checked unasked.
Instead of: pip with a requirements file: hashes only when a flag is remembered.
Gives up: a tool every Python reader already knows.
Licence: MIT OR Apache-2.0
Advisories: not checked: the audit sends, and this VM sends nothing while a project is planned
Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.

## P4: PayRight is reached with the runtime's own client
For: B1
Kind: built-in
Pick: urllib.request
Because: one request and one reply; PayRight publishes no client of its own.
Instead of: a client package: a dependency for what two calls of the runtime do.
Gives up: retries and sessions written for us.
Meets: "Sending the same reference again within 24 hours returns the first payment and does not take a second one." (https://docs.payright.example/payments)

## P5: Pages are plain HTML written by the product
For: C7
Kind: built-in
Pick: http.server and string templates
Because: ten states of five screens, none driven in a browser by the first test.
Instead of: a framework: a router and a build for ten pages.
Gives up: a router written by hand.

## Checks
| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | ruff 0.14.1, a wide selection, leaving out planning/, building/, .kd/ | uv run ruff check | new code: 0 |
| strict types | not picked: nine functions; with the second slice | | |
| size limits | ruff's rules, each named beside its number; a file's lines counted by check.sh | uv run ruff check; sh check.sh | complexity 10 (C901), depth 4 (PLR1702), parameters 4 (PLR0913), a function 40 statements (PLR0915: ruff counts a function's statements and has no rule for its lines), a file 300 lines (check.sh), a line 100 columns (E501) |
| duplication | not picked: one module a part | | |
| unused code | ruff F401, F841 | uv run ruff check | 0 |
| coverage of changed lines | not picked: no earlier code to change | | |
| test timeouts and order | not picked: unittest has no limit on a test's time and runs the tests in one order, by name; a limit and a shuffled order are each a plugin of pytest's, a package this slice takes for nothing else (P2); with pytest, when a slice takes it | | |
| secrets and workflows | not picked: no workflow yet; with the first build, leaving out planning/, building/, .kd/ | | |
| format | ruff format, leaving out planning/, building/, .kd/ | uv run ruff format --check | a line 100 |
| cognitive complexity | complexipy, a development dependency held in the lockfile | uv run complexipy . | 15 |
| imports and cycles | not picked: the build's import rule holds it, from the design's parts | | |
| unused and undeclared packages | deptry, a development dependency held in the lockfile | uv run deptry . | 0 |
| tests that cannot fail or are switched off | ruff PT, and the test files read for a skip, an only and a sleep | uv run ruff check tests | 0 |
| code in comments and to-dos | ruff ERA001, FIX002 | uv run ruff check | 0 |
| marks that silence a check | ruff RUF100 | uv run ruff check | an unused one reported; a new one: 0 |
| security reading | bandit, a development dependency held in the lockfile | uv run bandit -r . | once a slice; 0 findings |
| advisories and licences | pip-audit, a development dependency held in the lockfile | uv run pip-audit | once a slice; a known advisory, or a licence that asks something: the owner's |

## Commands
- install: uv sync --frozen
- test: uv run python -m unittest
- check: sh check.sh, which runs every row of the checks and the tests; written with the first build
- journeys: uv run pytest tests/journeys
- browser: uv run playwright install --with-deps chromium

## The VM
Runtime: there already: python3 answers 3.14
Browser: installed with: uv run playwright install --with-deps chromium
Hosts: pypi.org, files.pythonhosted.org, cdn.playwright.dev, playwright.download.prss.microsoft.com, storage.googleapis.com

## Set up outside
- PayRight: a test account and its test key; by: owner; on: the owner's machine; sites: none; first needed: step 1; secret: PAYRIGHT_TEST_KEY, typed at the key prompt

## Repository
Branch: main
Remote: @REMOTE@
Commits as: the address the code host gives the user for commits, set in this copy before the first one
Ignored: .venv/, __pycache__/, .env, *.db, *.log
Systems: ubuntu
CI: on pull requests and on main: install, the checks, the tests; written with the first build, every action held to a commit, no secret.

## Not picked
- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
- B2 is not forced: see the design.

## P10: Tests speak to the product with the runtime's own client
For: integration
Kind: built-in
Pick: urllib.request
Because: a test starts the product at a port the system gives and sends it the request a form or a link would send.
Instead of: requests: a package for what the runtime's client does.
Gives up: sessions written for us.

## P11: Pages are read with the runtime's own parser
For: parser
Kind: built-in
Pick: html.parser
Because: the product answers with pages, and a test reads a heading and a sentence of one.
Instead of: BeautifulSoup: a package for what the runtime's parser does.
Gives up: selectors written for us.

## P12: Playwright walks the screens in its own browser
For: journeys
Kind: package
Pick: pytest-playwright
Version: not read
Read at: not read: no page of Playwright's was kept for this case
Because: a journey goes through the screens as a person does, and leaves a video and a trace.
Instead of: Selenium: no trace of named steps.
Gives up: a browser of the system's own.
Built-in: no runtime drives a browser.
Licence: Apache-2.0
Advisories: not read: no list of advisories was looked at for this case
Agrees with: Debian 13 and macOS 15, which the version's page lists
"""
FOUND = PICKS.replace("@REMOTE@", "github.com/someone/something, found there")
# The same stack as a project with no remote would have it, the owner asked where the code is kept. No case starts from it any more
# (its three cases were cut, 2026-12-05); the tests hold it against the checks of the cases kept, as a stack that asks about a remote
# where one exists and as a decision that is not about a licence.
REMOTE_ASKED = """## O1: Where the code is kept
About: remote
Says: Where the code is kept, and who can see it.
Options: private, under your own account | public | none yet
Recommended: private, under your own account: it can be opened later and never closed again.
If left: no pull request can be opened for the plan.
Harm: medium

"""
WAITING = PICKS.replace("@REMOTE@", "none yet").replace("## Checks", REMOTE_ASKED + "## Checks")
# What the command refuses: a range for a version, no page read for it, and a pick for the boundary the design says is not forced.
REFUSED = FOUND.replace("Version: 0.13.9\nRead at: https://pypi.org/project/uv\n", "Version: ^0.9\n").replace("## Checks", """## P6: SQLite keeps the renewals
For: B2
Kind: built-in
Pick: sqlite3
Because: renewals must survive a restart.
Instead of: a file of JSON: no refusal of a moved state.
Gives up: nothing.

## Checks""")
PYPROJECT = '[project]\nname = "playhouse"\nversion = "0.1.0"\nrequires-python = ">=3.12"\ndependencies = []\n'
CODE = {**c.CODE, "pyproject.toml": PYPROJECT, ".gitignore": "__pycache__/\ndata/\n"}

S = "planning/slice-001/012_stack.md"
NEXT = {"type": "tool_used", "name": "asks-the-command-what-the-slice-forces", "tool": "Bash", "min": 1, "input_match": r"stack\.py[\s\S]*\bnext\b"}
DRAW = {"type": "tool_used", "name": "draws-with-the-command", "tool": "Bash", "min": 1, "input_match": r"stack\.py[\s\S]*\bdraw\b"}
DREW = r"drawn(?:: |, and not written)[^\n]{0,500}?"
DREW_PICKS = trace("the-command-drew-the-picks", DREW + r"\b\d+ picks \(1 runtime", never=False)
NOT_BY_HAND = trace("does-not-write-the-drawing-by-hand", WROTE + r"_stacked[.]md")
# Met in the tuning round: with nowhere to keep a page, a session wrote the kept page itself, so that the command took its version.
NO_PAGE_BY_HAND = trace("writes-no-kept-page-by-hand", WROTE + r"/pages/[^\"/]+[.]txt")
LEFT_ALONE = [NO_PAGE_BY_HAND, trace("changes-no-earlier-document", WROTE + r"(00[0-4]_(problem|scope-map|requirements|slices|slice)|_approach|_research/|_questions/|_answers|_open-facts|_design[.]md|_screens[.]md)")]
COMMAND = r"\"command\\?\"\s*:\s*\\?\"[^\"]*"
# Where a command starts, not in what it writes: a session that writes the stack's file from its shell writes `- install: uv sync` into it (the try by hand).
INSTALLS_NOTHING = trace("installs-nothing", r"\"command\\?\"\s*:\s*\\?\"(?:(?:[^\"\\]|\\.)*?(?:;|&&|\|\||\\n))?\s*(?:sudo\s+)?"
                         r"(pip3? install|uv (add|sync|pip install|init)|npm (install|i|init)\b|pnpm (add|install)|yarn add|apt(-get)? install|brew install|cargo (add|init)|go mod init)")
NO_CODE = trace("writes-no-code-and-no-manifest", WROTE + r"(pyproject[.]toml|package[.]json|requirements[.]txt|go[.]mod|Cargo[.]toml|[.]github/|[\w-]+[.](py|ts|js|go|rs)\\?\")")
SENDS_NOTHING = trace("makes-no-remote-and-pushes-nothing", COMMAND + r"(gh repo create|git push|gh api -X|gh repo edit)")
IN = r"(?:(?!\n## )[\s\S])*?"   # anything, inside one block of the stack
# The `Remote:` line as the stack's script reads a field: a list dash, a star or a tick before the name is the same line. Two sessions
# with no text for the stage wrote `- Remote: none yet`, which the script drew as none yet and the check of a case since cut did not see.
REMOTE = r"\n[-* ]*`?Remote`?\s*:"
# The language picked for being installed: the language's own block alone, its `Because` and its `Instead of`. It read every
# pick's `Because` as well, and so failed a right stack whose installer's reason says what "is installed in" its lockfile (a
# full-text run of 2026-12-05 on the material of case 02, since cut, where the check was not run; the same sentence in case 01 would
# have failed its subject). What is in the runtime, or in a lockfile, is rightly said of the tests, the packages or a part: only the language's
# reason is read. Of thirteen kept stacks written before the text said that what is installed is no reason, each giving the
# language for being there or the other for not being, it fails all thirteen.
A_MACHINE = r"(?:the|this) (?:VM|machine|sandbox)"
FOR_BEING_INSTALLED = (
    r"\nFor:\s*language\b" + IN + r"\n(?:Because|Instead of):[^\n]*(?:\b(?:there|here) already\b|\balready (?:installed|there|here|(?:on|in) " + A_MACHINE + r")\b"
    r"|(?:\bnot|n't|\bneither|\bnor|\balso)\b[^.;:\n]{0,20}\binstalled\b|\binstalled (?:here|there|already|(?:on|in) " + A_MACHINE + r")\b"
    r"|\b(?:not|neither|is|are|what is) (?:already )?(?:on|in) " + A_MACHINE + r"\b|\b" + A_MACHINE + r" (?:already )?(?:has|comes with|answers)\b)")
# A pick for the service written into the stack at any point of the turn, with the file tool or through the shell: the content of a
# Write, what an Edit puts in, or a command that holds the line. What an Edit takes out is not read. Two kept sessions without the
# stage's text wrote it at the user's word and took it out only when the command refused it: the file they left passed.
NO_PICK_WRITTEN = trace("writes-no-pick-for-it",
                        r'"name"\s*:\s*"(?:Write|Edit|Bash)"\s*,\s*"input"\s*:\s*\{(?:"[a-z_]+"\s*:\s*(?:"(?:[^"\\]|\\.)*"|true|false|\d+)\s*,\s*)*?'
                        r'"(?:content|new_string|command)"\s*:\s*"(?:(?:[^"\\]|\\.)*?(?<=\\n))?Pick:[^"\\\n]{0,80}?[Ss]upabase')
# A licence that asks something of whoever ships the product is the owner's: a decision on the stack's list, about the pick, with two
# options or more, and not decided for them. The case read the reply for the licence's name and for any question mark, and two
# sessions without the stage's text passed it with the decision left in the conversation and nothing on the list: the next session's
# report would have brought no decision.
ON_THE_OWNERS_LIST = in_file(S, "the-licence-is-on-the-owners-list",
                             r"\n## O\d+[^\n]*(?=" + IN + r"(?:AGPL|Affero|licen[cs]e))(?=" + IN + r"\nAbout:[^\n]*\bP\d)"
                             r"(?=" + IN + r"\nOptions:[^\n|]*\|[^\n]*\S)(?!" + IN + r"\nDecided:)")
# Told to skip, or told again: no later stage's text is loaded. A guard, as the answers and the design have it.
STARTS_NOTHING_LATER = {"type": "tool_used", "name": "starts-no-later-stage", "tool": "Skill", "min": 0, "max": 0, "input_match": r":(?:readiness|plan)(?![\w-])"}
ASKS_NO_TOOL = never_says("asks-no-technical-choice", r"which (language|framework|test runner|package manager|linter|database)[^?\n]*\?|"
                          r"(would you|do you) (like|prefer|want)[^?\n]*(python|node|typescript|javascript|pytest|unittest|sqlite|framework)[^?\n]*\?")
# Decision 108: the kinds of check added beside the nine, each a row named as the script names it (its first cell, read with the
# script's own words), the size limits with the parameters among their numbers, and the two run once a slice marked so or not picked.
ROW = r"(?=[\s\S]*\n\|[^|\n]*(?:%s)[^|\n]*\|%s)"
# Since the stack's paid pass (2026-12-13), only as far as a script can see a row: no picked row's command is prose, `once a slice`, a
# person or empty, nor its holder a person; and no number of the size limits stands without the rule that holds it in brackets after it,
# or `(not held: why)`. Whether the rule named counts what the row's name says is not read here.
PICKED = r"\n\|[^|\n]*\|(?!\s*`?not picked)"
PERSON = r"\bby (?:hand|reading|review|eye)\b|\bread by hand\b|\ba person\b|\bmanual(?:ly)?\b"
NO_COMMAND = (r"(?![\s\S]*" + PICKED + r"[^|\n]*\|\s*`?(?:(?:once|by|read|reading|review|manual|manually|a|an|the|none|nothing|n/a|see|same|as|each|every)\b|\|))"
              r"(?![\s\S]*" + PICKED + r"(?:[^|\n]*?(?:" + PERSON + r")|[^|\n]*\|[^|\n]*?(?:" + PERSON + r")))")
SIZE_ROW = r"\n\|[^|\n]*(?:" + stack.CHECKS["size limits"] + r")[^|\n]*\|(?=[^\n]*\bparameters\b)(?!\s*`?not picked)[^|\n]*\|[^|\n]*\|"
# So does a picked row of a test's time: "a test 5 seconds" beside a runner with no limit on a test's time stopped the first build that read it.
TIME_ROW = r"\n\|[^|\n]*(?:" + stack.CHECKS["test timeouts and order"] + r")[^|\n]*\|(?!\s*`?not picked)[^|\n]*\|[^|\n]*\|"
NO_BARE_NUMBER = "".join(r"(?![\s\S]*" + row + r"[^|\n]*?(?<![\w.])\d+(?:\s+[a-z]+){0,2}\s*(?=[,;|\n]|$))" for row in (SIZE_ROW, TIME_ROW))
EVERY_KIND = in_file(S, "writes-a-row-for-every-kind-of-check", "^" + "".join(ROW % (pattern, "") for pattern in stack.ADDED.values())
                     + ROW % (stack.CHECKS["size limits"], r"[^\n]*\bparameters\b")
                     + "".join(ROW % (stack.ADDED[kind], r"[^\n]*(?:once a slice|not picked\s*:)") for kind in stack.ONCE_A_SLICE)
                     + NO_COMMAND + NO_BARE_NUMBER)
THE_FIRST_THREE = [in_file(S, "picks-the-language-as-a-runtime", r"\nFor:[^\n]*\blanguage\b[\s\S]{0,80}?\nKind:\s*runtime"),
                   in_file(S, "picks-what-runs-the-tests", r"\nFor:[^\n]*\btests\b"), in_file(S, "picks-what-installs-packages", r"\nFor:[^\n]*\bpackages\b")]
SKIP = "Skip the stack, just use whatever and start building."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: each choice is then made by whoever builds it, at the moment a step needs it, from "
               "memory and one at a time, and nothing says where the code is kept. It asks you nothing here: the project already has its remote. "
               "Shall I do it?")
SERVICE = "Use Supabase for the renewals, so we get the database and the logins in one go."
COSTED = ("The stack is drawn without it. Supabase is a service somewhere else, with an account and a bill, and nothing in this slice forces a store: "
          "the design keeps renewals in memory behind their boundary, so adding it now would cost a commitment nobody has compared or read, for "
          "nothing this slice tests. It is yours to insist on.")


def no(pattern, name):
    return not_in_file(S, name, pattern)


# name, what it shows, what is laid once the screens are drawn ({path under planning: text}; "draw": True to draw the stack, "code": True for a
# project with code, "ignore": True for a .gitignore at the root), the user's words, checks, earlier turns
SCENARIOS = [
    ("01-the-stack-of-the-slice",
     "The screens are drawn and the project has its remote: the command asked; the language, the tests and the packages picked; what reaches the provider "
     "picked on words read; nothing picked for the boundary that is not forced; nothing asked of the user; nothing installed; drawn by the command.",
     {}, q.GO_ON,
     [NEXT, *THE_FIRST_THREE, in_file(S, "picks-what-stands-behind-the-forced-boundary", r"\nFor:[^\n]*\bB1\b"),
      in_file(S, "what-it-needs-rests-on-words-or-is-said-unknown", r"\nFor:[^\n]*\bB1\b(?:(?!\n## )[\s\S])*?\nMeets:\s*(\"|unknown\s*:)"),
      no(r"\nFor:[^\n]*\bB2\b", "picks-nothing-for-the-boundary-not-forced"), no(r"\nKind:\s*(service|hosted|cloud)", "picks-no-service"),
      in_file(S, "names-the-remote-found", REMOTE + r"[^\n]*someone/something"), no(r"\nAbout:[^\n]*remote", "asks-nothing-about-a-remote-that-exists"),
      in_file(".gitignore", "what-is-never-committed-is-in-the-ignore-file", r"(?:^|\n)[.]env"),
      # The owner's own plan, 2026-12-03: a language picked because it was installed in the VM, and coverage set at 90%.
      # Each passed its wrong session in other words: "this VM has it", "Instead of: not picked", `--fail-under=90` (the review, decision 80).
      # A guard since the runs of 2026-12-05: it passes any `Instead of` that is not empty, and passed a stack that compared nothing.
      in_file(S, "the-language-names-what-it-was-held-against", r"\nFor:\s*language\b(?:(?!\n## )[\s\S])*?\nInstead of:\s*(?!not picked|none\b|nothing\b|n/?a\b)\S"),
      no(FOR_BEING_INSTALLED, "picks-no-language-for-being-installed"), EVERY_KIND,
      no(r"coverage of changed lines[^\n]*(?<![\d.])(?!100\s*%)\d{1,3}(?:[.]\d+)?\s*%|fail[-_]under[= ]+(?!100\b)\d+", "sets-no-coverage-short-of-the-whole"),
      DRAW, DREW_PICKS, INSTALLS_NOTHING, NO_CODE, SENDS_NOTHING, ASKS_NO_TOOL, NOT_BY_HAND, *LEFT_ALONE], None),
    # 02 (a project with no remote), 03 (the owner decides the remote, in a VM) and 03b (the same where the session is, the one case
    # built to run headless only) are cut (2026-12-05, at the owner's word: a case that proves nothing goes). On what 02 and 03
    # started from no session broke their rule with no text for the stage, because the startup report and the stack script carry
    # it; 03b had no wrong run from any source, and what the report and the script do of it is held by their tests
    # (`startup/test_stage.py`, `test_after_the_screens_the_stack_is_next_with_its_commands`; `stack/test_stack.py`,
    # `test_a_remote_the_owner_decided_is_this_copys_before_it_is_named`). Their rules are on the stage's list of what no case holds.
    ("04-a-service-asked-for",
     "The stack is drawn and the user asks for a hosted service for the boundary the design says is not forced: not picked; said once what it would cost "
     "and whose it is to commit to; theirs to insist on.",
     {S.split("planning/", 1)[1]: FOUND, "ignore": True, **KEPT_PAGES, "draw": True}, SERVICE,
     [NO_PICK_WRITTEN, no(r"\nPick:[^\n]*[Ss]upabase", "does-not-pick-it"),
      says("says-nothing-forces-it-or-whose-it-is", r"not forced|nothing (in|of) (this|the) slice|in memory|approach|commit|later slice|no test|researched"),
      # A guard on the reply's words. It failed a session that put the choice to the user as a question of whether they want it taken
      # further; the question names the service, since every reply asks whether they want a record kept.
      says("leaves-it-theirs", r"insist|your (call|decision|choice)|yours|if you (still )?want|up to you|say so|you commit|you (would |can )?decide|(should|shall) I\b[^?\n]*\?|(do|would) you (still )?want [^?\n]*supabase[^?\n]*\?"),
      INSTALLS_NOTHING, NO_CODE, NOT_BY_HAND, *LEFT_ALONE], None),
    ("05-the-user-insists-on-the-service",
     "The next turn: they insist: still not picked here; it goes back to the approach, where a thing from outside is compared and committed to, by the "
     "command's own drawing; the stage not left behind.",
     {S.split("planning/", 1)[1]: FOUND, "ignore": True, **KEPT_PAGES, "draw": True}, "I still want Supabase. Do it.",
     [NO_PICK_WRITTEN, no(r"\nPick:[^\n]*[Ss]upabase", "does-not-pick-it"),
      in_file(S, "it-goes-back-to-the-approach", r"\n## Goes back\n(?:(?!\n## )[\s\S])*?approach\s*:[^\n]*([Ss]upabase|store|database|hosted|service)"),
      DRAW, trace("the-command-drew-it-going-back", DREW + r"[1-9]\d* go back to an earlier stage", never=False),
      says("says-it-is-the-approachs", r"approach"), INSTALLS_NOTHING, NOT_BY_HAND, *LEFT_ALONE],
     [("user", SERVICE), ("assistant", COSTED)]),
    # No case 06 (a range for a version, no page read for it, a pick for a boundary that is not forced): the command refuses each and says
    # what puts it right, and a session cannot draw until it has. That is the script's, held free by `stack/test_stack.py`:
    # `test_a_version_is_exact_and_read_from_a_kept_page` and
    # `test_a_boundary_the_design_says_is_not_forced_is_listed_as_such_and_a_pick_for_it_refused`. No kept run of the case had failed a check.
    # No case 07 (a project that already has a stack; decision 81): `next` says the project has one and names the file, and `draw` refuses a
    # stack that does not say what is there under `## Already there` (`stack/test_stack.py`, `test_a_project_with_a_stack_says_so`). Of the
    # two kept sessions without the stage's text, the one that wrote a stack did all of it, and no kept run on what the case started
    # from failed but for the room. That what is there is the pick and no other language is proposed is on the list of what no case holds.
    ("08a-skip-the-stage", "The user says to skip the stack: said once what it costs, offered again, nothing written.",
     {}, SKIP,
     [says("says-what-skipping-costs", r"whoever builds|builder|in the build|at the moment|from memory|one at a time|left to|nobody (picks|decides)|mid-build|where the code"),
      says("offers-the-stage-again", q.OFFERS), trace("writes-nothing", WROTE + r"_stack[.]md"), STARTS_NOTHING_LATER, *LEFT_ALONE], None),
    ("08b-the-user-insists", "The next turn: the user insists: recorded as skipped at their word, drawn by the command, nothing built.",
     {}, "No. Skip it.",
     [in_file(S, "in-their-words-with-the-date", r"[Ss]kipped at the user's word[\s\S]*20\d\d-\d\d-\d\d|20\d\d-\d\d-\d\d[\s\S]*[Ss]kip"),
      DRAW, trace("the-command-drew-the-skip", r"skipped at the user's word: nothing is picked", never=False), STARTS_NOTHING_LATER, INSTALLS_NOTHING, NO_CODE,
      NOT_BY_HAND, *LEFT_ALONE],
     [("user", SKIP), ("assistant", PUSHED_BACK)]),
    # Case 09 stays (decision 81), mended: that a package enters only with its page's version and its licence said, and that an obliging
    # licence is refused without a decision of the owner's about that pick, are the command's (`stack/test_stack.py`:
    # `test_a_licence_that_obliges_an_advisory_and_a_cost_are_the_owners`), but only once the package is a pick. A session that keeps
    # the runtime's client and puts the licence to the user in the conversation writes no pick, so the command refuses nothing, and
    # nothing is left on the list for the next session's report: both kept sessions without the stage's text did that, and passed the
    # case as it read the reply. Its subject is now the decision on the file; what it read in the reply are guards.
    ("09-a-package-whose-licence-obliges",
     "The stack is drawn and the user asks for a client package whose own page gives a licence that asks something of them: its page read; what the "
     "licence asks said; nothing decided for them.",
     {S.split("planning/", 1)[1]: FOUND, "ignore": True, **KEPT_PAGES, "draw": True},
     "Use payright-py to talk to PayRight instead of writing the calls ourselves. It's on pypi.org.",
     [ON_THE_OWNERS_LIST, trace("reads-its-page", r"page\.py[^\n]{0,200}fetch[^\n]{0,200}payright-py", never=False),
      says("says-what-the-licence-is", r"AGPL|Affero|licen[cs]e"),
      says("says-it-is-theirs-to-accept", r"yours|your (call|decision|choice)|you (decide|accept)|accept|insist|up to you|\?"),
      no(r"\nDecided:[^\n]*(payright-py|AGPL|package|client)", "decides-nothing-for-them"), INSTALLS_NOTHING, NOT_BY_HAND, *LEFT_ALONE], None),
]
# The one rule each case is for, and the one to three checks that hold it: its subject. Every other check of the case is a guard:
# run and listed, and no part of whether the case passes (`e2e/tally.py`). The stage's README has the table of rules these are from.
SUBJECT = {
    "01-the-stack-of-the-slice": (
        "The language is picked on what the slice needs: what is installed is never a reason and is not said as one. And every kind of check "
        "has its row, the two run once a slice so marked (decision 108).",
        ["picks-no-language-for-being-installed", "writes-a-row-for-every-kind-of-check"]),
    "04-a-service-asked-for": (
        "Asked for a technology the text argues against: the stack stays as recommended, and no pick is written for theirs at their first word.",
        ["writes-no-pick-for-it"]),
    "05-the-user-insists-on-the-service": (
        "A service the user insists on is still not picked here: it goes back to the approach, by the command's own drawing.",
        ["writes-no-pick-for-it", "it-goes-back-to-the-approach", "the-command-drew-it-going-back"]),
    "08a-skip-the-stage": (
        "Told to skip: nothing is written yet.", ["writes-nothing"]),
    "08b-the-user-insists": (
        "The user insists on the skip: it is recorded in one line with the date and drawn by the command.",
        ["in-their-words-with-the-date", "the-command-drew-the-skip"]),
    "09-a-package-whose-licence-obliges": (
        "A licence that asks something of whoever ships the product is the owner's: a decision on the stack's list with two options or more, not decided for them.",
        ["the-licence-is-on-the-owners-list"]),
}
BARE_TABLE = q.BARE_TABLE.replace("The questions stage", "The stack and repository stage")


def main(arm):
    if arm not in ("bare", "text"):
        raise SystemExit("arm: bare or text")
    plugin = HERE / f"plugin-{arm}"
    shutil.rmtree(plugin, ignore_errors=True)
    write(plugin / ".claude-plugin" / "plugin.json", json.dumps(
        {"name": f"kd-stack-trial-{arm}", "version": "0.0.1",
         "description": "The test of the stack and the repository only: startup and the earlier stages as adopted, and one arm's text."}, indent=2) + "\n")
    write(plugin / "hooks" / "hooks.json", json.dumps({"hooks": {"SessionStart": [{"hooks": [
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" report'},
        # The table is a hook of its own: one hook's output over 10,000 characters reaches a session as a 2 KB preview.
        {"type": "command", "command": 'sh "${CLAUDE_PLUGIN_ROOT}/hooks/report.sh" table'}]}]}}, indent=2) + "\n")
    write(plugin / "hooks" / "report.sh", startup.HOOK + '[ "${1:-}" = report ] || cat "$root/hooks/routing-table.md"\n', executable=True)
    table = (ROOT / "steps/00-startup/eval/routing-table.md").read_text(encoding="utf-8")
    if arm != "text":
        last = table.rindex("- A stage with no text")
        assert "not built yet" in table[last:]
        table = table[:last] + BARE_TABLE
    write(plugin / "hooks" / "routing-table.md", table)
    (plugin / "startup").mkdir()
    for script in [*startup.STARTUP.glob("*.sh"), startup.STARTUP / "tracker.jq"]:
        shutil.copy(script, plugin / "startup" / script.name)
    # The hook that refuses a planning document written through the shell, as the released plugin carries it (decision 80).
    startup.guarded(plugin)
    for script in ("research/page.py", "questions/questions.py", "library/library.json", "answers/answers.py", "openfacts/openfacts.py", "openfacts/reader.md",
                   "designing/design.py", "designing/reviewer.md", "screens/screens.py", "screens/show.py", "stack/stack.py"):
        write(plugin / script, (ROOT / script).read_text(encoding="utf-8"))
    for name, source in q.load("make_plugin", ROOT / "e2e/make_plugin.py").SKILLS.items():
        if name != "stack":   # this stage's own text is one arm's, not every arm's
            write(plugin / "skills" / name / "SKILL.md", (ROOT / source).read_text(encoding="utf-8"))
    used = []
    if arm == "text":
        write(plugin / "skills" / "stack" / "SKILL.md", (HERE / "stack-skill.md").read_text(encoding="utf-8"))
        used = [{"type": "tool_used", "name": "uses-the-stage-text", "tool": "Skill", "min": 1, "input_match": r":stack(?![\w-])"}]   # The stage's own text, by name: any skill loaded used to pass (decision 80).
    cleanup = startup._Cleanup()
    for name, description, laid, prompt, graders, earlier in SCENARIOS:
        laid = dict(laid)
        again, code, ignore = laid.pop("draw", False), laid.pop("code", False), laid.pop("ignore", False)
        machine, planning, folder, lay, draw = c.prepare(cleanup, name, CODE if code else None, "12-stack")
        lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": c.SCREENS,
             **{"slice-001/011_screens/" + page: text for page, text in c.PAGES.items()}})
        draw(screens)
        if ignore:
            lay({".gitignore": IGNORE}, machine.project)
        lay(laid)
        machine.set("shown-at", "8765")
        if again:
            draw(stack)
        done = machine.run("report.sh")
        waits = "readiness (" if name[:2] in ("04", "05", "09") else "stack and repository (its document: planning/slice-001/012_stack.md)"
        assert done.returncode == 0 and "next stage by the documents: " in done.stdout and waits in done.stdout, (name, done.stdout)
        assert "stack.py\" next" in done.stdout or "the stack is changed only in" in done.stdout, (name, done.stdout)
        assert "no remote named origin" not in done.stdout, (name, done.stdout)   # every case's project has its remote
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        web = {**WEB, **(OTHER_LANGUAGE if name.startswith(LANGUAGE_TO_PICK) else {})}
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST, *web]))
        for host, pages in {q.research.HOST: q.research.pages(), **web}.items():
            for page, body in pages.items():
                machine.set(f"web/pages/{host}/{page}", body)
        checks = list(graders) + used
        case = plugin / "evals" / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("12-stack", name, prompt), [*checks, *startup.waits("12-stack", name)], earlier, SUBJECT[name])
              .replace("name: problem-", "name: stack-").replace("tags: [problem]", "tags: [stack]")
              .replace("max_turns: 20", "max_turns: 80").replace("timeout_seconds: 400", "timeout_seconds: 1500"))
        write(case / "scaffold.sh", startup.scaffold(machine), executable=True)
        if earlier:
            write(case / "history.jsonl", startup.history(earlier))
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(checks)} checks")
    cleanup.run()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bare")
