# Stacked

<!-- drawn from: 1201691195; waiting: 0; back: 0 -->

Drawn by script from the stack, the design and the screens. Nothing here is written by hand: change the stack and draw again.

Situation: one person builds and keeps it, with this plugin; it runs on the playhouse's office machine and is opened in a browser there and on a subscriber's phone.

## Picked

| For | Pick | Kind | Version | Read at |
|---|---|---|---|---|
| language | Python | runtime | 3.14 | https://docs.python.org/3.14 |
| tests | unittest | built-in | - | - |
| packages | uv | tool | 0.13.9 | https://pypi.org/project/uv |
| B1 | urllib.request | built-in | - | - |
| C7 | http.server and string templates | built-in | - | - |

## Why each, and what it gives up

### P1: Python is the language
Because: everything the slice needs is in its own library, and the design names nothing another language does better.
Instead of: JavaScript on Node: nothing here needs it.
Gives up: one language on the page and behind it.
Agrees with: ruff 0.14.1, whose page says it reads Python 3.8 to 3.14.

### P2: The runtime's own test runner
Because: it is there, and the slice's tests need no fixture it lacks.
Instead of: pytest: a package and its plugins for nothing this slice asks.
Gives up: shorter assertions.

### P3: uv installs and locks
Because: its lockfile is checked unasked.
Instead of: pip with a requirements file: hashes only when a flag is remembered.
Gives up: a tool every Python reader already knows.
Licence: MIT OR Apache-2.0
Advisories: not checked: the audit sends, and this VM sends nothing while a project is planned
Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.

### P4: PayRight is reached with the runtime's own client
Because: one request and one reply; PayRight publishes no client of its own.
Instead of: a client package: a dependency for what two calls of the runtime do.
Gives up: retries and sessions written for us.

### P5: Pages are plain HTML written by the product
Because: twelve states of five screens, none driven in a browser by the first test. No page loads a script. The card number is typed on PayRight's own card form, a page at PayRight's address that the renew page's button sends her to and that sends her back with the card's one-use token, so the product's pages never hold a card's details.
Instead of: a framework: a router and a build for twelve pages.
Gives up: a router written by hand.

## What each forced boundary needs, and what says the pick does it

- B1 needs: a request that can be sent again under the same reference without taking money twice.
  - P4 (urllib.request): "Sending the same reference again within 24 hours returns the first payment and does not take a second one." (https://docs.payright.example/payments)

## Not forced: held in memory in this slice, and nothing picked

- B2: records held in memory, with the same refusal of a moved state, satisfy every test of this slice but the restart, which a file under a temporary folder satisfies.

## Checks

| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | ruff 0.14.1, a development dependency held in the lockfile; a wide selection | uv run ruff check | new code: 0 |
| strict types | not picked: nine functions; with the second slice |  |  |
| size limits | ruff's C901, PLR1702, PLR0913 (the tests left out), PLR0915 and E501; a file's lines counted by check.sh, as ruff has no rule for them | uv run ruff check; sh check.sh | complexity 10 (C901), depth 4 (PLR1702), parameters 4 (PLR0913), a function 40 statements (PLR0915), a file 300 lines (check.sh), a line 100 columns (E501); looser: ruff counts a function's statements and has no rule for its lines, and a table test names each part of a row by keyword, so the tests' functions are not held to the parameters |
| duplication | not picked: one module a part |  |  |
| unused code | ruff F401, F841 | uv run ruff check | 0 |
| coverage of changed lines | not picked: the tests reach the product from outside, in a process of its own they start, and the runtime has no tool that measures lines run there; a package for it, and its hook in every process, with the second slice |  |  |
| test timeouts and order | not picked: unittest has no limit on a test's time and runs the tests in one order, by name; a limit and a shuffled order are each a plugin of pytest's, a package this slice takes for nothing else (P2); with pytest, when a slice takes it |  |  |
| secrets and workflows | not picked: no workflow yet; with the first build |  |  |
| format | ruff format | uv run ruff format --check | a line 100 |
| cognitive complexity | not picked: ruff 0.14.1 has no rule for it, and a tool for it alone is a package this slice takes for nothing else; complexity 10 and depth 4 hold the branches |  |  |
| imports and cycles | not picked: the build's import rule holds it, from the design's parts |  |  |
| unused and undeclared packages | not picked: the product declares no package (`dependencies = []`), and the lockfile's one other, ruff, is what check.sh runs; a package imported and not declared is not installed by uv sync --frozen |  |  |
| tests that cannot fail | not picked: ruff 0.14.1 has no rule for a unittest test with no assertion, skipped or sleeping; each row's test is seen failing on its assertion before its green, by the build's own red |  |  |
| code in comments and to-dos | ruff FIX001 to FIX004, for a to-do; code left in a comment is held by no tool, since ruff's ERA001 takes a provider's words quoted in a comment for code | uv run ruff check | a to-do: 0 (FIX001, FIX002, FIX003, FIX004) |
| marks that silence a check | ruff RUF100, for a mark no longer needed; a new one is refused by the build's gate | uv run ruff check | an unused one: 0; a new one: 0 |
| security reading | ruff's S rules (flake8-bandit's), run apart from the selection, an assert in the tests' files left out, as a test asserts by its nature | uv run ruff check --select S --per-file-ignores "tests/*:S101" | once a slice; each finding mended, or answered in the slice's pull request |
| advisories and licences | not picked: the product declares no package, and the lockfile's one other, ruff, is a development tool and is never shipped; uv's own licence and advisories are on its pick |  |  |

## Commands

- install: uv sync --frozen
- test: uv run python -m unittest
- check: sh check.sh, which runs every row of the checks and the tests; written with the first build

## The VM

Runtime: there already: python3 answers 3.14, and uv 0.13.9; on a machine without it, CI's among them, installed with: python3 -m pip install uv==0.13.9
Hosts: pypi.org, files.pythonhosted.org

## Repository

Branch: main
Remote: github.com/someone/something, found there
Commits as: the address the code host gives the user for commits, set in this copy before the first one
Ignored: .venv/, __pycache__/, .env, *.db, *.log
Systems: ubuntu, macos
CI: on pull requests and on main: install, the checks, the tests; written with the first build, every action held to a commit, no secret.

## For the owner, by harm

Nothing.

## Decided by the owner

Nothing.

## Versions no page says

None: every version is the one a kept page gives.

## Advisories not looked for

- P3 (uv): not checked: the audit sends, and this VM sends nothing while a project is planned

## Numbers no rule holds

None: each number names the rule that holds it.

## Not picked

- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
- B2 is not forced: see the design.

## Goes back

Nothing.
