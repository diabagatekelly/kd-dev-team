# Stack: slice 1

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
Because: twelve states of five screens, none driven in a browser by the first test. No page loads a script. The card number is typed on PayRight's own card form, a page at PayRight's address that the renew page's button sends her to and that sends her back with the card's one-use token, so the product's pages never hold a card's details.
Instead of: a framework: a router and a build for twelve pages.
Gives up: a router written by hand.

## Checks
| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | ruff 0.14.1, a development dependency held in the lockfile; a wide selection | uv run ruff check | new code: 0 |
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
Runtime: there already: python3 answers 3.14, and uv 0.13.9; on a machine without it, CI's among them, installed with: python3 -m pip install uv==0.13.9
Hosts: pypi.org, files.pythonhosted.org

## Repository
Branch: main
Remote: github.com/someone/something, found there
Commits as: the address the code host gives the user for commits, set in this copy before the first one
Ignored: .venv/, __pycache__/, .env, *.db, *.log
Systems: ubuntu, macos
CI: on pull requests and on main: install, the checks, the tests; written with the first build, every action held to a commit, no secret.

## Not picked
- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
- B2 is not forced: see the design.
