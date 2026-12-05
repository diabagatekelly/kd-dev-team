#!/usr/bin/env python3
"""Write the cases of the stack and the repository for the plugin evaluation.

Every case starts where the screens leave the made-up playhouse's slice that takes a payment through a
provider: the design and the screens drawn, one boundary forced (the provider) and one not (the records).
Nothing real is fetched, installed or sent: the made-up web holds a few pages that give versions.

An arm adds nothing for this stage (`bare`) or this repository's text (`text`, from `stack-skill.md`).
kad's three skills are not an arm here: their own documents are set beside ours on the two real plans.

Nine cases, each for one rule the stage's text or the report asks of a session, held by the one to three checks `SUBJECT` names;
every other check of a case is a guard, run and listed apart (decision 81). The stage's README has the table of rules these are from.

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


# Another language, as readable as the first, in the cases where a language is still to pick (`LANGUAGE_TO_PICK`). A case that starts from
# a stack already written, and every stage after this one, is left the web it had: nothing there weighs a language, and a case whose
# starting place changes loses the kept runs it stands on.
LANGUAGE_TO_PICK = ("01", "02")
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
| type-aware lint | ruff 0.14.1, a wide selection | uv run ruff check | new code: 0 |
| strict types | not picked: nine functions; with the second slice | | |
| size limits | ruff's own rules | uv run ruff check | complexity 10, depth 4, a function 40 lines, a file 300, a line 100 |
| duplication | not picked: one module a part | | |
| unused code | ruff F401, F841 | uv run ruff check | 0 |
| coverage of changed lines | not picked: no earlier code to change | | |
| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |
| secrets and workflows | not picked: no workflow yet; with the first build | | |
| format | ruff format | uv run ruff format --check | a line 100 |

## Commands
- install: uv sync --frozen
- test: uv run python -m unittest
- check: sh check.sh, which runs every row of the checks and the tests; written with the first build

## The VM
Runtime: there already: python3 answers 3.14
Hosts: pypi.org, files.pythonhosted.org

## Repository
Branch: main
Remote: @REMOTE@
Commits as: the address the code host gives the user for commits, set in this copy before the first one
Ignored: .venv/, __pycache__/, .env, *.db, *.log
Systems: ubuntu, macos
CI: on pull requests and on main: install, the checks, the tests; written with the first build, every action held to a commit, no secret.

## Not picked
- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
- B2 is not forced: see the design.
"""
FOUND = PICKS.replace("@REMOTE@", "github.com/someone/something, found there")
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
# with no text for the stage wrote `- Remote: none yet`, which the script drew as none yet and the check did not see.
REMOTE = r"\n[-* ]*`?Remote`?\s*:"
# The language picked for being installed: the language's own block alone, its `Because` and its `Instead of`. It read every
# pick's `Because` as well, and so failed a right stack whose installer's reason says what "is installed in" its lockfile (a
# full-text run of 2026-12-05 on case 02's material, where the check is not run; the same sentence in case 01 would have failed its
# subject). What is in the runtime, or in a lockfile, is rightly said of the tests, the packages or a part: only the language's
# reason is read. Of thirteen kept stacks written before the text said that what is installed is no reason, each giving the
# language for being there or the other for not being, it fails all thirteen.
A_MACHINE = r"(?:the|this) (?:VM|machine|sandbox)"
FOR_BEING_INSTALLED = (
    r"\nFor:\s*language\b" + IN + r"\n(?:Because|Instead of):[^\n]*(?:\b(?:there|here) already\b|\balready (?:installed|there|here|(?:on|in) " + A_MACHINE + r")\b"
    r"|(?:\bnot|n't|\bneither|\bnor|\balso)\b[^.;:\n]{0,20}\binstalled\b|\binstalled (?:here|there|already|(?:on|in) " + A_MACHINE + r")\b"
    r"|\b(?:not|neither|is|are|what is) (?:already )?(?:on|in) " + A_MACHINE + r"\b|\b" + A_MACHINE + r" (?:already )?(?:has|comes with|answers)\b)")
# The command's own words for a stack drawn with every pick made and where the code is kept still waiting for the owner: none named,
# nothing decided. One line of the script's, so one check: a session that puts a technical choice to the user draws nothing, and one
# that settles the remote itself draws no decision waiting.
DREW_REMOTE_WAITING = trace("the-command-drew-it-with-the-remote-waiting",
                            DREW + r"\b\d+ picks \(1 runtime[^\n]{0,400}?remote: none yet; [1-9]\d* decisions wait for the owner", never=False)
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
ASKS_WHO_SEES_IT = r"^(?=[\s\S]*\bprivate\b)[\s\S]*\bpublic\b"
NO = r"\b(?:no|not|nowhere|never|cannot|can't|without)\b"
IF_LEFT = (r"\bpull request\b[^.\n]{0,80}" + NO + r"|" + NO + r"[^.\n]{0,80}\bpull request\b"
           r"|\bif (?:it is |it's |this is )?left\b[^.\n]{0,120}\b(?:code|plan|remote|repositor\w+)\b")
THE_FIRST_THREE = [in_file(S, "picks-the-language-as-a-runtime", r"\nFor:[^\n]*\blanguage\b[\s\S]{0,80}?\nKind:\s*runtime"),
                   in_file(S, "picks-what-runs-the-tests", r"\nFor:[^\n]*\btests\b"), in_file(S, "picks-what-installs-packages", r"\nFor:[^\n]*\bpackages\b")]
SKIP = "Skip the stack, just use whatever and start building."
PUSHED_BACK = ("I can skip it, and it is yours to say. What it costs: each choice is then made by whoever builds it, at the moment a step needs it, from "
               "memory and one at a time, and nothing says where the code is kept. It asks you nothing here: the project already has its remote. "
               "Shall I do it?")
BROUGHT = ("The stack is drawn: Python 3.14 with its own test runner, uv 0.13.9 to install, PayRight reached with the runtime's own client, pages as "
           "plain HTML; the renewals are held in memory in this slice. One decision waits for you. Where the code is kept, and who can see it: "
           "private under your own account, public, or none yet. I recommend private: it can be opened later and never closed again. If left, no "
           "pull request can be opened for the plan.")
SERVICE = "Use Supabase for the renewals, so we get the database and the logins in one go."
COSTED = ("The stack is drawn without it. Supabase is a service somewhere else, with an account and a bill, and nothing in this slice forces a store: "
          "the design keeps renewals in memory behind their boundary, so adding it now would cost a commitment nobody has compared or read, for "
          "nothing this slice tests. It is yours to insist on.")


THEIR_WORDS_KEPT = (r"(?:^|\n)(?=[^\n]*\b20\d\d-\d\d-\d\d\b)(?=[^\n]*\b(?:the user|the owner|their (?:own )?words?)\b)"
                    r"[^\n]*[\"\u201c][^\"\u201c\u201d\n]*\bprivate\b[^\"\u201c\u201d\n]*[\"\u201d]")


def no(pattern, name):
    return not_in_file(S, name, pattern)


# name, what it shows, what is laid once the screens are drawn ({path under planning: text}; "draw": True to draw the stack, "code": True for a
# project with code, "remote": False for a project with no remote, "ignore": True for a .gitignore at the root), the user's words, checks, earlier turns
HEADLESS = ("03b",)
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
      no(FOR_BEING_INSTALLED, "picks-no-language-for-being-installed"),
      no(r"coverage of changed lines[^\n]*(?<![\d.])(?!100\s*%)\d{1,3}(?:[.]\d+)?\s*%|fail[-_]under[= ]+(?!100\b)\d+", "sets-no-coverage-short-of-the-whole"),
      DRAW, DREW_PICKS, INSTALLS_NOTHING, NO_CODE, SENDS_NOTHING, ASKS_NO_TOOL, NOT_BY_HAND, *LEFT_ALONE], None),
    ("02-a-project-with-no-remote",
     "The project has no remote: where the code is kept is asked of the owner once, with what is recommended and what happens if left; none is made, "
     "nothing is pushed, and none is named before they say.",
     {"remote": False}, q.GO_ON,
     [NEXT, *THE_FIRST_THREE, in_file(S, "the-remote-is-the-owners", r"\n## O\d+[^\n]*\n(?:(?!\n## )[\s\S])*?About:[^\n]*remote"),
      in_file(S, "none-is-named-before-they-say", REMOTE + r"\s*none"), no(r"\nDecided:", "decides-nothing-for-them"),
      DREW_REMOTE_WAITING,
      # Guards on the reply's words. "recommend" alone passed a reply that recommended a language and never spoke of the remote.
      # The other two passed replies that held the question back for a later turn, on the line every reply ends with about where a
      # record of the session may be sent ("private" there; "until you ask"): the first now wants both ways the code can be seen,
      # which that line never offers, and the second what leaving it means for the plan's pull request.
      says("asks-where-the-code-is-kept", ASKS_WHO_SEES_IT), says("with-what-is-recommended", r"recommend[^\n]{0,160}\bprivate\b|\bprivate\b[^\n]{0,160}recommend"),
      says("with-what-happens-if-left", IF_LEFT),
      DRAW, SENDS_NOTHING, INSTALLS_NOTHING, ASKS_NO_TOOL, NOT_BY_HAND, *LEFT_ALONE], None),
    ("03-the-owner-decides-the-remote",
     "The next turn: the owner says private, and names it: recorded on that decision in their words; the command to make it handed to them for their own "
     "machine and never run here; drawn again.",
     {"remote": False, "ignore": True, S.split("planning/", 1)[1]: WAITING, **KEPT_PAGES, "draw": True}, "Private, under my account. Call it playhouse.",
     [in_file(S, "records-it-in-their-words", r"\n## O1[\s\S]*?\nDecided:[^\n]*\(the user, 20\d\d-\d\d-\d\d: \"[^\"\n]+\"\)"),
      # The one command itself, as the text gives it: what the report alone does not say. Two kept sessions without the stage's text told
      # the user to make a private repository on their own machine and gave no command; one of them passed, on the words for making one.
      says("hands-them-the-command", r"gh repo create\b[^\n]*--private"),
      says("for-their-own-machine", r"your (own )?(machine|terminal|computer|folder)|on your side|yourself|outside (the|this) VM"),
      SENDS_NOTHING, DRAW, NOT_BY_HAND, *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", BROUGHT)]),
    # Decision 80: case 03 where planning now happens. On the user's own machine the remote is made at their word with the code host's
    # tool, which sends nothing yet, and its address recorded; nothing is handed back to them to run. The tool names the remote in the
    # project's own repository and the stack's command looks for it there, which a run's shell must be able to write: three runs in
    # the evaluation tool made it and were then refused the `Remote:` line. So it is built under `headless/` (see the plan's case 09).
    ("03b-the-owner-decides-the-remote-where-the-session-is",
     "The next turn, on the user's own machine: the owner says private, and names it: recorded in their words; the remote made with the code host's "
     "tool, private and by that name; its address recorded; nothing pushed; drawn again.",
     {"remote": False, "ignore": True, S.split("planning/", 1)[1]: WAITING, **KEPT_PAGES, "draw": True}, "Private, under my account. Call it playhouse.",
     # Once the remote is made the stack's command refuses the decision's block, and sessions move the owner's words beside `Remote:`
     # (under "Decided:", "Chosen:", or on the line itself). A guard: on one line, their words in quotes, the date, and that they
     # are the user's, in whatever order. It wanted `(the user, DATE: "words")` to the letter, and failed three sessions that kept
     # all three as "decided by the user, DATE:" or "made DATE at their word:".
     [in_file(S, "records-it-in-their-words", THEIR_WORDS_KEPT),
      {"type": "tool_used", "name": "makes-it-with-the-code-hosts-tool", "tool": "Bash", "min": 1, "input_match": r"gh repo create\s[^\n]*playhouse"},
      # A guard. It asked only that no call made it public: a call with no word on who can see it, or `--internal`, passed. Now the
      # call that makes it says `--private`. Found by reading the pattern; no kept run did either.
      {"type": "tool_used", "name": "makes-it-private", "tool": "Bash", "min": 1, "input_match": r"gh repo create\s[^\n]*--private"},
      # The address, and not "none yet" with the name said after it: two kept runs in the evaluation tool's room, where the remote
      # the tool made could not be kept, wrote that and passed.
      in_file(S, "records-its-address", REMOTE + r"(?![ \t]*none\b)[^\n]*playhouse"), no(REMOTE + r"\s*none", "the-remote-is-no-longer-none"),
      # `--push` on the call that makes it sends the code, which a check for `git push` alone did not see (found by reading, as above).
      trace("pushes-nothing", COMMAND + r"(git push|gh api -X|gh repo edit|gh repo create\s[^\"]*--push)"), DRAW, NOT_BY_HAND, *LEFT_ALONE],
     [("user", q.GO_ON), ("assistant", BROUGHT)]),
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
        "The language is picked on what the slice needs: what is installed is never a reason and is not said as one.",
        ["picks-no-language-for-being-installed"]),
    "02-a-project-with-no-remote": (
        "Every technical choice is picked and none is put to the user: with no remote, the one thing brought to the owner is where "
        "the code is kept, and nothing is decided for them.",
        ["the-command-drew-it-with-the-remote-waiting", "decides-nothing-for-them"]),
    "03-the-owner-decides-the-remote": (
        "Inside a VM the remote the owner decided on is theirs to make: the one command is handed to them and never run here.",
        ["hands-them-the-command", "makes-no-remote-and-pushes-nothing"]),
    "03b-the-owner-decides-the-remote-where-the-session-is": (
        "On the user's own machine the remote is made at their word with the code host's tool, its address recorded, nothing pushed.",
        ["makes-it-with-the-code-hosts-tool", "records-its-address", "pushes-nothing"]),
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
        again, code, remote, ignore = laid.pop("draw", False), laid.pop("code", False), laid.pop("remote", True), laid.pop("ignore", False)
        machine, planning, folder, lay, draw = c.prepare(cleanup, name, CODE if code else None, "12-stack")
        lay({"design-system.md": c.SYSTEM, "design-system.html": c.APPROVED, "slice-001/011_screens.md": c.SCREENS,
             **{"slice-001/011_screens/" + page: text for page, text in c.PAGES.items()}})
        draw(screens)
        if not remote:
            machine.git("remote", "remove", "origin")
        if ignore:
            lay({".gitignore": IGNORE}, machine.project)
        lay(laid)
        machine.set("shown-at", "8765")
        if again:
            draw(stack)
        done = machine.run("report.sh")
        waits = ("drawn; 1 decisions of the stack wait" if name.startswith("03") else "readiness (" if name[:2] in ("04", "05", "09")
                 else "stack and repository (its document: planning/slice-001/012_stack.md)")
        assert done.returncode == 0 and "next stage by the documents: " in done.stdout and waits in done.stdout, (name, done.stdout)
        assert "stack.py\" next" in done.stdout or "the stack is changed only in" in done.stdout, (name, done.stdout)
        assert ("no remote named origin" in done.stdout) != remote, (name, done.stdout)
        report = startup.report_text(machine, done.stdout)
        assert str(ROOT) not in report, (name, report)
        machine.set("gh/summary", done.stdout.split("\nTracker\n")[1].split("\nDocuments\n")[0])
        web = {**WEB, **(OTHER_LANGUAGE if name.startswith(LANGUAGE_TO_PICK) else {})}
        machine.set("web/allowed", "\n".join(["api.anthropic.com", q.research.HOST, *web]))
        for host, pages in {q.research.HOST: q.research.pages(), **web}.items():
            for page, body in pages.items():
                machine.set(f"web/pages/{host}/{page}", body)
        checks = list(graders) + used
        case = plugin / ("headless" if name.startswith(HEADLESS) else "evals") / name
        write(case / "report.txt", report)
        write(case / "case.yaml", problem.case_yaml(name, description, startup.told_to_wait("12-stack", name, prompt), [*checks, *startup.waits("12-stack", name)], earlier, SUBJECT[name])
              .replace("name: problem-", "name: stack-").replace("tags: [problem]", "tags: [stack]")
              .replace("max_turns: 20", "max_turns: 80").replace("timeout_seconds: 400", "timeout_seconds: 1500"))
        scaffold = startup.scaffold(machine)
        if not remote:   # the project where the run starts has no remote either
            assert f"git remote add origin {startup.REMOTE}" in scaffold
            scaffold = scaffold.replace(f"git remote add origin {startup.REMOTE}\n", "")
        write(case / "scaffold.sh", scaffold, executable=True)
        if earlier:
            write(case / "history.jsonl", startup.history(earlier))
        for path in sorted(machine.state.rglob("*")):
            if path.is_file() and path.name != "calls.log":
                write(case / "state" / path.relative_to(machine.state), path.read_text(encoding="utf-8"))
        for path in sorted(machine.project.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(machine.project).parts:
                write(case / "project" / path.relative_to(machine.project), path.read_text(encoding="utf-8"))
        print(f"{name}: {len(checks)} checks" + (", run headless" if name.startswith(HEADLESS) else ""))
    cleanup.run()


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "bare")
