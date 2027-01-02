"""The stack's script: what the slice forces, what is refused of a pick, of the checks and of the repository, the drawing and its mark. No model."""
import importlib.util
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest
import urllib.error

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import stack  # noqa: E402

_spec = importlib.util.spec_from_file_location("screens_fixture", pathlib.Path(__file__).resolve().parent.parent / "screens" / "test_screens.py")
fixture = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fixture)

PAGES = {
    "slice-001/pages/python.txt": "URL: https://docs.python.org/3/whatsnew/3.12.html\nWhat's New In Python 3.12\nThis article explains the new features in Python 3.12.\n",
    "slice-001/pages/uv.txt": "URL: https://pypi.example/project/uv\nuv 0.5.4\nAn extremely fast Python package and project manager. License: MIT\n",
    "slice-001/pages/payright.txt": "URL: https://docs.payright.example/payments\nSending the same reference again within 24 hours returns the first payment.\n",
    "slice-001/pages/playwright.txt": "URL: https://pypi.example/project/pytest-playwright\npytest-playwright 1.49.0\nA pytest plugin for Playwright. License: Apache-2.0\n",
    "slice-001/pages/pdf.txt": "URL: https://pypi.example/project/paperwork\npaperwork 2.1.0\nWrites a receipt as a PDF, kept whole through a restart of the process.\n",
}
# The size limits, each number with the rule that holds it, or not held with why (the paid pass of 2026-12-13).
SIZE = ("complexity 10 (C901), depth 4 (PLR1702), parameters 4 (PLR0913), a function 40 lines (not held: ruff counts a function's statements, not its lines), "
        "a file 300 lines (check.sh), a line 100 columns (E501)")
# A test's time with what holds it: "a test 5 seconds" beside unittest, which has no limit on a test's time, stopped the first build that read it.
TIME = "a test 5 seconds (faulthandler.dump_traceback_later, armed in tests/__init__.py)"
STACK = """# Stack: slice 1

Situation: one person builds and keeps it, with this plugin; it runs on the office's own machine and is opened in a browser there.

## P1: Python is the language
For: language
Kind: runtime
Pick: Python
Version: 3.12
Read at: https://docs.python.org/3/whatsnew/3.12.html
Because: this machine has it, and everything the slice needs is in its own library.
Instead of: JavaScript on Node: nothing here needs it, and it is not in this machine.
Gives up: one language on the page and behind it.
Agrees with: ruff 0.8.0, whose page says it reads Python 3.8 to 3.13.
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
Version: 0.5.4
Read at: https://pypi.example/project/uv
Because: its lockfile is checked unasked.
Instead of: pip with a requirements file: hashes only when a flag is remembered.
Gives up: a tool every Python reader already knows.
Licence: MIT
Advisories: not checked: the audit sends, and this machine sends nothing while a project is planned
Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.

## P4: PayRight is reached with the runtime's own client
For: B1
Kind: built-in
Pick: urllib.request
Because: one request and one reply; the provider has no client of its own.
Instead of: requests: a package for what two calls of the runtime do.
Gives up: retries and sessions written for us.
Meets: "Sending the same reference again within 24 hours returns the first payment" (https://docs.payright.example/payments)

## P5: Pages are plain HTML written by the product
For: C3
Kind: built-in
Pick: http.server and string templates
Because: six states of two screens, none driven in a browser by the first test.
Instead of: a framework: a router and a build for six pages.
Gives up: a router written by hand.

## O1: Where the code is kept
About: remote
Says: Where the code is kept, and who can see it.
Options: private, under your own account | public | none yet
Recommended: private, under your own account: it can be opened later and never closed again.
If left: no pull request can be opened for the plan.
Harm: medium

## Checks
| Check | With | Command | Limit or baseline |
|---|---|---|---|
| type-aware lint | ruff 0.8.0, a wide selection, leaving out planning/, building/, .kd/ | uv run ruff check | none yet: new code |
| strict types | not picked: the slice has nine functions; with the second slice | | |
| size limits | ruff's own rules; a file's lines counted by check.sh | uv run ruff check; sh check.sh | @SIZE@ |
| duplication | not picked: one file | | |
| unused code | ruff F401, F841 | uv run ruff check | 0 |
| coverage of changed lines | not picked: no earlier code to change | | |
| test timeouts and order | the runtime's faulthandler timer, armed before each test and cancelled after it | uv run python -m unittest | @TIME@ |
| secrets and workflows | gitleaks 8.21.2, leaving out planning/, building/, .kd/ | gitleaks detect | 0 |
| format | ruff format, leaving out planning/, building/, .kd/ | uv run ruff format --check | a line 100 |
| cognitive complexity | complexipy, a development dependency | uv run complexipy . | 15 |
| imports and cycles | not picked: the product is one part, with nothing to keep apart | | |
| unused and undeclared packages | not picked: no package yet; with the first one | | |
| tests that cannot fail or are switched off | ruff PT, and the test files read for a skip, an only and a sleep | uv run ruff check tests | 0 |
| code in comments and to-dos | ruff ERA001, FIX002 | uv run ruff check | 0 |
| marks that silence a check | ruff RUF100 | uv run ruff check | an unused one reported; a new one: 0 |
| security reading | bandit, a development dependency | uv run bandit -r . | once a slice; 0 findings |
| advisories and licences | pip-audit, a development dependency | uv run pip-audit | once a slice; a known advisory, or a licence that asks something: the owner's |

## Commands
- install: uv sync --frozen
- test: uv run python -m unittest
- check: sh check.sh, which runs every row of the checks and the tests; written with the first build

## The machine
Runtime: Python 3.12; check: python3 --version; install: uv python install 3.12
Install tool: uv 0.5.4; check: uv --version; install: pipx install uv==0.5.4

## Set up outside
- PayRight: a test account and its test key; by: owner; on: the owner's machine; sites: none; first needed: step 1; secret: PAYRIGHT_TEST_KEY, typed at the key prompt

## Ground
None: nothing of this slice is put up or made in an account; it runs on the office's own machine

## Repository
Branch: main
Remote: none yet
Commits as: the address the code host gives the user for commits, set in this copy before the first commit
Ignored: .venv/, __pycache__/, .env, *.db
Systems: ubuntu, macos
CI: on pull requests and on main: install, the checks, the tests; written with the first build, every action held to a commit, no secret.

## Not picked
- where it runs for good, and how it gets there: nothing of this slice is deployed; the build's, with the first slice that ships to a machine.
""".replace("@SIZE@", SIZE).replace("@TIME@", TIME)
BEFORE = STACK          # a stack as drawn before the running product's picks were asked; STACK, below, names them
IGNORE = ".venv/\n__pycache__/\n.env\n*.db\n"
LEFT = 'Harm: medium\nDecided: left: none yet, so the plan cannot be opened as a pull request (the user, 2026-11-29: "not yet")\n'
PACKAGE = """## P6: Receipts are written with paperwork
For: C3
Kind: package
Pick: paperwork
Version: 2.1.0
Read at: https://pypi.example/project/paperwork
Because: a receipt is a PDF the office prints.
Instead of: writing the format by hand: weeks for one page.
Gives up: a dependency to keep up to date.
Built-in: the runtime writes no PDF.
Licence: MIT
Advisories: none listed: https://pypi.example/project/paperwork

"""
ABOUT_P6 = """## O2: Whether to take paperwork as it is
About: P6
Says: Whether the product ships with paperwork.
Options: take it | write receipts as plain pages
Recommended: plain pages.
If left: no receipt is written.
Harm: low

"""
NOT_FORCED = """
## C4: Renewal records
Side: tactical
Does: Keeps each renewal and its payment.
Implements: B2

## B2: Keeping renewals
Owned by: C1
Crosses: a renewal and the state of its payment
Needs: what is kept survives a restart.
Technology: not forced: records held in memory satisfy every test of this slice.
"""


# The running product's picks (the owner's method of 2026-12-17): asked of a stack that names any of them, and of no stack drawn before them.
CLIENT = """
## P10: Tests speak to the product with the runtime's own client
For: integration
Kind: built-in
Pick: urllib.request
Because: the product is started at a port the system gives, and one request and its answer are all a row's test needs.
Instead of: requests: a package for what the runtime's client does.
Gives up: sessions and retries written for us.
"""
PARSER = """
## P11: Pages are read with the runtime's own parser
For: parser
Kind: built-in
Pick: html.parser
Because: the product answers with pages, and a test reads a heading and a sentence of one.
Instead of: BeautifulSoup: a package for what the runtime's parser does.
Gives up: selectors written for us.
"""
JOURNEYS = """
## P12: Playwright walks the screens in its own browser
For: journeys
Kind: package
Pick: pytest-playwright
Version: 1.49.0
Read at: https://pypi.example/project/pytest-playwright
Because: a journey goes through the screens as a person does, and leaves a video and a trace.
Instead of: Selenium: no trace of named steps.
Gives up: a browser of the system's own.
Built-in: no runtime drives a browser.
Licence: Apache-2.0
Advisories: not read: no list of advisories was looked at for this made-up stack
"""
COMMANDS_TOO = "- journeys: uv run pytest tests/journeys\n- browser: uv run playwright install --with-deps chromium webkit\n"
NONE_TOO = "- journeys: not picked: the slice has no screen\n- browser: not picked: the slice has no screen\n"


def with_picks(text, *blocks, commands=""):
    return text.replace("\n## Not picked", "".join(blocks) + "\n## Not picked").replace("\n## The machine", commands + "\n## The machine")


STACK = with_picks(BEFORE, CLIENT, PARSER, JOURNEYS, commands=COMMANDS_TOO)


class Slice(fixture.Slice):
    def setUp(self):
        super().setUp()
        code, said = fixture.Slice.ask(self)
        assert code == 0, said
        self.project = self.planning.parent
        (self.project / ".gitignore").write_text(IGNORE, encoding="utf-8", newline="\n")
        self.lay(PAGES)

    def go(self, command="draw", text=STACK):
        if text is not None:
            self.lay({"slice-001/012_stack.md": text})
        said = io.StringIO()
        code = stack.main([command, str(self.folder)], said)
        return code, said.getvalue()

    def refused(self, text, *words):
        code, said = self.go("draw", text)
        self.assertEqual(code, 1, said)
        for each in words:
            self.assertIn(each, said)

    def changed(self, old, new, text=STACK):
        assert old in text, old
        return text.replace(old, new)

    def git(self, *arguments):
        subprocess.run(["git", "-C", str(self.project), *arguments], check=True, capture_output=True)


class Next(Slice):
    def test_before_anything_is_written_what_the_slice_forces_is_listed(self):
        code, said = self.go("next", None)
        self.assertEqual(code, 0)
        for each in ("0 of 5 things the slice forces have their pick; 5 are left", "- language: the language and its runtime", "- tests: what runs the tests",
                     "- packages: what installs packages", "- B1: a boundary the design says is forced (the slice exists to take a card payment",
                     "Behind it: C2 (Card payments), which isolates PayRight", "- C3: a tactical part with no boundary of its own (Subscriber and office pages)",
                     "Committed to already, and never picked again here: PayRight", "The design system's platform: a browser, on a desk and on a phone",
                     "The project's remote: none", "Already there: no file that says a stack", "Pages kept for the slice: 5", "type-aware lint, strict types, size limits"):
            self.assertIn(each, said)

    def test_a_boundary_the_design_says_is_not_forced_is_listed_as_such_and_a_pick_for_it_refused(self):
        self.lay({"slice-001/010_design.md": fixture.DESIGN + NOT_FORCED})
        said = io.StringIO()
        self.assertEqual(stack.design.main(["draw", str(self.folder)], said), 0, said.getvalue())
        code, said = self.go("next", None)
        self.assertIn("Not forced, the design says, so nothing is picked for them: B2 (records held in memory satisfy every test of this slice.)", said)
        self.assertNotIn("- B2:", said)
        self.assertNotIn("- C4:", said)
        self.refused(self.changed("For: C3", "For: C3, B2"), "B2 is not forced, the design says", "`## Goes back`, `- design: B2 ...`")
        code, said = self.go()
        self.assertEqual(code, 0, said)
        self.assertIn("1 of 1 forced boundaries have what stands behind them, 1 not forced are held in memory", said)
        self.assertIn("- B2: records held in memory satisfy every test of this slice.", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))

    def test_what_is_written_and_does_not_hold_is_said_by_next(self):
        code, said = self.go("next", self.changed("For: B1", "For: C2"))
        self.assertEqual(code, 0)
        self.assertIn("4 of 5 things the slice forces have their pick; 1 are left", said)
        self.assertIn("Not holding as written:", said)
        self.assertIn("1 things the slice forces have no pick (B1)", said)

    def test_a_project_with_a_stack_says_so(self):
        (self.project / "pyproject.toml").write_text("[project]\nname = 'playhouse'\n", encoding="utf-8")
        self.assertIn("Already there: pyproject.toml: the project has a stack; read it before any pick", self.go("next", None)[1])
        self.refused(STACK, "the project already has a stack (pyproject.toml) and the document does not say so")
        self.assertEqual(self.go("draw", STACK + "\n## Already there\n- pyproject.toml: Python 3.12, no dependency yet.\n")[0], 0)


class Draw(Slice):
    def test_a_page_kept_is_the_same_page_with_or_without_a_closing_stroke(self):
        # The closing: a page kept as .../project/uv, read at .../project/uv/, was "no page kept", and the session could go no further.
        self.assertEqual(self.go("draw", self.changed("Read at: https://pypi.example/project/uv\n", "Read at: https://pypi.example/project/uv/\n"))[0], 0)

    def test_the_language_says_which_tools_read_its_version_and_one_command_runs_every_check(self):
        # The tuning round: both real runs picked a language and a linter and neither set one against the other; kad's builds met that clash mid-build.
        self.refused(self.changed("Agrees with: ruff 0.8.0, whose page says it reads Python 3.8 to 3.13.\n", ""), "the language says `Agrees with:` each tool picked that reads the language's version")
        self.assertEqual(self.go("draw", self.changed("Agrees with: ruff 0.8.0, whose page says it reads Python 3.8 to 3.13.\n", "Agrees with: none: no check of this slice reads the language's version.\n"))[0], 0)
        self.refused(self.changed("- check: sh check.sh, which runs every row of the checks and the tests; written with the first build\n", ""),
                     "`## Commands` gives `- check:` exactly as it is typed: the one command that runs every check and the tests")

    def test_where_the_folder_cannot_be_written_the_page_commands_copy_elsewhere_is_the_kept_page(self):
        # The tuning round: a case's folder is read-only, the page went elsewhere, the command did not see it, and the session wrote one by hand.
        # The round after: the system said the folder could be written (os.access) and the write failed, so the write is tried.
        import tempfile
        from unittest import mock
        (self.folder / "pages" / "uv.txt").unlink()
        self.assertIn("is no page kept for the slice", self.go()[1])
        with tempfile.TemporaryDirectory() as other:
            (pathlib.Path(other) / "uv.txt").write_text("URL: https://pypi.example/project/uv\nuv 0.5.4\nLicense: MIT\n", encoding="utf-8", newline="\n")
            with mock.patch.object(stack.page, "ELSEWHERE", lambda: pathlib.Path(other)):
                self.assertIn("is no page kept for the slice", self.go()[1], "a folder that can be written keeps its own pages only")
                with mock.patch.object(stack.tempfile, "TemporaryFile", side_effect=OSError(30, "Read-only file system")):
                    self.assertEqual(stack.load(self.folder)["kept"]["https://pypi.example/project/uv"], "uv 0.5.4\nLicense: MIT\n")
                    self.assertEqual(len(stack.load(self.folder)["kept"]), 5)

    def test_a_stack_that_holds_is_drawn_with_the_remote_waiting(self):
        code, said = self.go()
        self.assertEqual(code, 0, said)
        self.assertIn("8 picks (1 runtime, 5 built in, 1 packages, 1 tools); 1 of 1 forced boundaries have what stands behind them, 0 not forced are held in memory; "
                      "17 checks, 5 not picked, 2 once a slice; 0 versions no page says; remote: none yet; 1 decisions wait for the owner; 0 go back to an earlier stage", said)
        drawn = (self.folder / "012_stacked.md").read_text(encoding="utf-8")
        for each in ("| language | Python | runtime | 3.12 | https://docs.python.org/3/whatsnew/3.12.html |", "- B1 needs: ",
                     '  - P4 (urllib.request): "Sending the same reference again within 24 hours returns the first payment"',
                     "### O1: Where the code is kept (medium)", "- private, under your own account", "- install: uv sync --frozen", "## The machine\n\nRuntime: Python 3.12; check: python3 --version",
                     "None: every version is the one a kept page gives.", "| duplication | not picked: one file |  |  |"):
            self.assertIn(each, drawn)
        self.assertEqual(stack.state(self.folder), "drawn, 1 waiting, 0 back")
        self.assertEqual(self.go("state", None), (0, "drawn, 1 waiting, 0 back\n"))

    def test_the_mark_is_the_one_the_stage_script_computes_and_a_change_makes_it_stale(self):
        self.go()
        mark = stack.questions.cksum(b"".join((self.folder / name).read_bytes() for name in ("010_designed.md", "011_screened.md", "012_stack.md")))
        self.assertIn(f"<!-- drawn from: {mark}; waiting: 1; back: 0 -->", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.lay({"slice-001/012_stack.md": STACK + "\n"})
        self.assertTrue(stack.state(self.folder).startswith("stale"))

    def test_before_and_without(self):
        self.assertEqual(stack.state(self.folder), "none")
        self.assertEqual(self.go("draw", None), (1, "no stack yet: write NNN_stack.md in the slice's folder, NNN the next number there\n"))
        self.lay({"slice-001/012_stack.md": STACK.split("## P4")[0]})
        self.assertEqual(stack.state(self.folder), "written 3 of 5")
        self.assertEqual(stack.main(["draw"], io.StringIO()), 2)
        (self.folder / "010_designed.md").unlink()
        self.assertIn("no design drawn", self.go()[1])

    def test_a_skip_is_drawn_as_one(self):
        code, said = self.go("draw", "Skipped at the user's word, 2026-11-29: \"just build it\"\n")
        self.assertEqual(code, 0)
        self.assertIn("skipped at the user's word: nothing is picked", said)
        self.assertIn("None of the 5 things the slice forces has a pick", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.assertEqual(stack.state(self.folder), "drawn, 0 waiting, 0 back")

    def test_a_drawing_that_cannot_be_written_is_said_and_not_an_error(self):
        (self.folder / "012_stacked.md").mkdir()
        code, said = self.go()
        self.assertEqual(code, 0)
        self.assertIn("drawn, and not written", said)

    def test_what_goes_back_is_counted_and_names_its_stage(self):
        code, said = self.go("draw", STACK + "\n## Goes back\n- approach: sending a receipt by email needs a service nothing commits to.\n")
        self.assertEqual(code, 0, said)
        self.assertIn("1 go back to an earlier stage", said)
        self.assertEqual(stack.state(self.folder), "drawn, 1 waiting, 1 back")
        self.refused(STACK + "\n## Goes back\n- the build: pick a queue.\n", "`## Goes back` names the stage whose it is")

    def test_a_none_under_goes_back_is_nothing_going_back(self):
        # The paid pass of 2026-12-13: `- design: none.` was counted as one thing going back.
        for nothing in ("- design: none.", "- none", "- design: nothing goes back", "- approach: none\n- design: None."):
            with self.subTest(nothing=nothing):
                code, said = self.go("draw", STACK + f"\n## Goes back\n{nothing}\n")
                self.assertEqual(code, 0, said)
                self.assertIn("0 go back to an earlier stage", said)
                self.assertEqual(stack.state(self.folder), "drawn, 1 waiting, 0 back")
        code, said = self.go("draw", STACK + "\n## Goes back\n- design: none of its decisions says how long a request may wait.\n")
        self.assertIn("1 go back to an earlier stage", said)


class Picks(Slice):
    def test_a_service_is_never_picked(self):
        self.refused(self.changed("For: C3\nKind: built-in", "For: C3\nKind: service"), "P5 (line", "a service somewhere else", "`- approach: <what the slice needs from outside>`")
        self.refused(self.changed("For: C3\nKind: built-in", "For: C3\nKind: hosted database"), "a service somewhere else")
        self.refused(self.changed("For: C3\nKind: built-in", "For: C3\nKind: framework"), "Kind is one of runtime, built-in, package, tool; it says 'framework'")

    def test_a_pick_says_what_forces_it_and_what_was_not_taken(self):
        self.refused(self.changed("For: C3\n", "For: a later slice\n"), "For names what forces the pick", "1 things the slice forces have no pick (C3)")
        self.refused(self.changed("Instead of: a framework: a router and a build for six pages.\n", ""), "P5 (line", "a pick says its `Instead of`: each one not taken")
        self.refused(self.changed("Gives up: a router written by hand.\n", ""), "a pick says its `Gives up`")
        self.refused(self.changed("For: C3", "For: C9"), "it is for C9, and the design has no such block")
        self.refused(self.changed("For: tests\nKind: built-in", "For: tests, language\nKind: built-in"), "the language and its runtime are `Kind: runtime`", "language is picked twice (P1, P2)")
        self.refused(STACK + "\n## P1: Again\nFor: C3\nKind: built-in\nPick: x\nBecause: y\nInstead of: z\nGives up: w\n", "this name is used twice")

    def test_a_tool_of_the_checks_is_a_pick_held_to_its_page_like_any_other(self):
        # Met in the runs of 2026-12-05: `For: checks` was refused and a second `For: language` was "picked twice", so the versions of
        # a linter and a type checker went into prose, held to no page, and the drawn line counted fewer versions than no page says.
        tool = ("## P6: ruff holds the lint and the format\nFor: checks\nKind: tool\nPick: ruff\nVersion: 0.8.0\nRead at: https://pypi.example/project/ruff\n"
                "Because: one tool for the lint, the size limits and the format.\nInstead of: flake8 and black: two tools and two settings for one job.\n"
                "Gives up: rules only a plugin of the other has.\nLicence: MIT\nAdvisories: none listed: https://pypi.example/project/ruff\n\n")
        second = tool.replace("## P6: ruff holds the lint and the format", "## P7: mypy holds the types").replace("Pick: ruff", "Pick: mypy")
        self.lay({"slice-001/pages/ruff.txt": "URL: https://pypi.example/project/ruff\nruff 0.8.0\nAn extremely fast Python linter. License: MIT\n"})
        with_tools = self.changed("## O1", tool + second + "## O1")
        code, said = self.go("draw", with_tools)
        self.assertEqual(code, 0, said)
        self.assertIn("10 picks (1 runtime, 5 built in, 1 packages, 3 tools)", said)
        self.assertIn("| checks | ruff | tool | 0.8.0 | https://pypi.example/project/ruff |", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # Held like any other: its version is the one its kept page gives, and one no page says is counted.
        self.refused(with_tools.replace("Pick: mypy\nVersion: 0.8.0", "Pick: mypy\nVersion: 1.13.0"), "P7 (line", "does not say 1.13.0: the version is the one the page gives")
        self.refused(with_tools.replace("Pick: mypy\nVersion: 0.8.0\nRead at: https://pypi.example/project/ruff\n", "Pick: mypy\nVersion: 0.8.0\n"), "P7 (line", "Read at gives the address")
        code, said = self.go("draw", with_tools.replace("Pick: mypy\nVersion: 0.8.0\nRead at: https://pypi.example/project/ruff", "Pick: mypy\nVersion: 1.13.0\nRead at: not read: its page did not open"))
        self.assertEqual(code, 0, said)
        self.assertIn("1 versions no page says", said)
        self.assertIn("- P7 (mypy 1.13.0): not read: its page did not open", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.refused(self.changed("## O1", tool.replace("Licence: MIT\n", "") + "## O1"), "P6 (line", "a package and a tool say their `Licence`")
        # It is no fourth thing the slice forces: a stack with no such pick is drawn as before, and the first three are still one pick each.
        self.assertEqual(self.go("draw", STACK)[0], 0)
        said = self.go("next", STACK.split("## P1")[0])[1]
        self.assertNotIn("checks", said.split("Not forced")[0])
        self.assertIn("A tool a row names that is no pick already is a pick of its own (`For: checks`)", said)

    def test_a_version_no_page_gave_is_said_not_read_and_counted(self):
        # The text says `not read` and to go on; the script asked a number all the same, and a session could only give one from memory.
        unread = self.changed("Version: 0.5.4\nRead at: https://pypi.example/project/uv", "Version: not read\nRead at: not read: its site answers 403 from this machine")
        code, said = self.go("draw", unread)
        self.assertEqual(code, 0, said)
        self.assertIn("1 versions no page says", said)
        self.assertIn("- P3 (uv not read): not read: its site answers 403 from this machine", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # Beside a page it is not an answer, nor is no version at all, nor `not read` with no reason.
        self.refused(self.changed("Version: 0.5.4", "Version: not read"), "a runtime, a package and a tool say their `Version`")
        self.refused(self.changed("Version: 0.5.4\n", "", unread.replace("Version: not read", "Version: 0.5.4")), "a runtime, a package and a tool say their `Version`")
        self.refused(unread.replace("Read at: not read: its site answers 403 from this machine", "Read at: not read"), "a runtime, a package and a tool say their `Version`", "Read at gives the address")

    def test_a_tactical_part_may_be_left_unpicked_with_its_reason_and_the_first_three_may_not(self):
        without = STACK.split("## P5")[0] + "## O1" + STACK.split("## O1")[1]
        self.refused(without, "1 things the slice forces have no pick (C3)")
        self.assertEqual(self.go("draw", without + "- C3: the first test asks the part behind the page, and no page is served yet.\n")[0], 0)
        self.refused(without + "- C3:\n", "C3 is under `## Not picked` with no reason")
        first = STACK.split("## P2")[0] + "## P3" + STACK.split("## P3")[1]
        self.refused(first + "- tests: none needed\n", "1 things the slice forces have no pick (tests)")

    def test_a_version_is_exact_and_read_from_a_kept_page(self):
        self.refused(self.changed("Version: 0.5.4", "Version: ^0.5"), "Version is exact for a package and a tool (`8.3.4`), never a range or `latest`; it says '^0.5'")
        self.refused(self.changed("Version: 0.5.4", "Version: latest"), "a runtime, a package and a tool say their `Version`")
        self.refused(self.changed("Read at: https://pypi.example/project/uv\n", ""), "Read at gives the address of a page kept for the slice", "a version is read, never remembered")
        self.refused(self.changed("Read at: https://pypi.example/project/uv", "Read at: https://pypi.example/project/other"), "is no page kept for the slice: read it with the page command first")
        self.refused(self.changed("Version: 0.5.4", "Version: 0.6.1"), "the page kept from https://pypi.example/project/uv does not say 0.6.1")
        code, said = self.go("draw", self.changed("Read at: https://pypi.example/project/uv", "Read at: not read: its site answers 403 from this machine"))
        self.assertEqual(code, 0, said)
        self.assertIn("1 versions no page says", said)
        self.assertIn("- P3 (uv 0.5.4): not read: its site answers 403 from this machine", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))

    def test_what_a_forced_boundary_needs_rests_on_the_picks_own_words(self):
        self.refused(self.changed('Meets: "Sending the same reference again within 24 hours returns the first payment" (https://docs.payright.example/payments)\n', ""),
                     "B1 needs: ", "`Meets` gives the pick's own documentation's words")
        self.refused(self.changed("returns the first payment\"", "never charges anybody twice\""), 'is in no page kept for the slice and no research document')
        self.refused(self.changed('Meets: "Sending the same reference again within 24 hours returns the first payment" (https://docs.payright.example/payments)',
                                  "Meets: unknown: that a second request under one reference is refused"), "says `Either way:`")
        code, said = self.go("draw", self.changed('Meets: "Sending the same reference again within 24 hours returns the first payment" (https://docs.payright.example/payments)',
                                                  "Meets: unknown: that a second request under one reference is refused\nEither way: the renewal is marked before the request is sent."))
        self.assertEqual(code, 0, said)

    def test_a_package_says_why_the_runtime_cannot_its_licence_and_its_advisories(self):
        with_package = self.changed("## O1", PACKAGE + "## O1")
        self.assertEqual(self.go("draw", with_package)[0], 0, self.go("draw", with_package)[1])
        self.refused(with_package.replace("Built-in: the runtime writes no PDF.\n", ""), "P6 (line", "a package says `Built-in:` why the runtime's own cannot do it")
        self.refused(with_package.replace("Licence: MIT\nAdvisories", "Advisories"), "a package and a tool say their `Licence`")
        self.refused(with_package.replace("Advisories: none listed: https://pypi.example/project/paperwork\n", ""), "a package and a tool say their `Advisories`")
        self.assertEqual(self.go("draw", with_package.replace("Advisories: none listed: https://pypi.example/project/paperwork", "Advisories: not checked: the audit sends, and this machine sends nothing"))[0], 0)
        self.assertEqual(self.go("draw", with_package.replace("Licence: MIT\nAdvisories", "License: MIT\nAdvisories"))[0], 0)

    def test_advisories_not_looked_for_are_said_so_and_none_listed_says_where_it_was_looked(self):
        # The paid pass of 2026-12-13: `not read: WHY` was taken for an advisory found, and a session then wrote `none listed: no advisory page
        # was read` to get past, which claims a look never taken.
        with_package = self.changed("## O1", PACKAGE + "## O1")
        listed = "Advisories: none listed: https://pypi.example/project/paperwork"
        for said in ("Advisories: not read: no list of advisories opens from this machine", "Advisories: not checked: the audit sends, and this machine sends nothing"):
            with self.subTest(said=said):
                code, out = self.go("draw", with_package.replace(listed, said))
                self.assertEqual(code, 0, out)
                self.assertIn(f"- P6 (paperwork): {said[len('Advisories: '):]}", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.assertIn("Advisories not looked for: P3 (uv): not checked: the audit sends", self.go("next", with_package)[1])
        self.assertIn("- P3 (uv): not checked: the audit sends", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        for said, words in (("Advisories: none listed: no advisory page was read", "says that nothing was looked at: that is `not read: <why>`"),
                            ("Advisories: none listed: nothing was looked at from this machine", "says that nothing was looked at"),
                            ("Advisories: none listed", "`Advisories: none listed` says where it was looked (the page's address, or the command run)"),
                            ("Advisories: none known: the package is small", "says where it was looked"),
                            ("Advisories: not read", "`Advisories: not read` says why")):
            with self.subTest(said=said):
                self.refused(with_package.replace(listed, said), "P6 (line", words)
        for said in ("Advisories: none listed: `uv run pip-audit`, which read the lockfile", "Advisories: none listed: osv.dev, 3 of 3 pages read"):
            with self.subTest(said=said):
                self.assertEqual(self.go("draw", with_package.replace(listed, said))[0], 0)

    def test_a_licence_that_obliges_an_advisory_and_a_cost_are_the_owners(self):
        with_package = self.changed("## O1", PACKAGE + "## O1")
        gpl = with_package.replace("Licence: MIT\nAdvisories", "Licence: AGPL-3.0\nAdvisories")
        self.refused(gpl, "its licence (AGPL-3.0) asks something of whoever ships the product", "`About: P6`")
        code, said = self.go("draw", gpl.replace("## O1", ABOUT_P6 + "## O1"))
        self.assertEqual(code, 0, said)
        self.assertIn("2 decisions wait for the owner", said)
        self.refused(with_package.replace("Advisories: none listed: https://pypi.example/project/paperwork", "Advisories: CVE-2026-1111, a crafted page crashes it"),
                     "it brings a known advisory: accepting it is the owner's")
        self.refused(with_package.replace("Licence: MIT\nAdvisories", "Licence: MIT\nCosts: $9 a month past 100 pages\nAdvisories"), "it costs money ($9 a month past 100 pages): that is the owner's")
        self.assertEqual(self.go("draw", with_package.replace("Licence: MIT\nAdvisories", "Licence: MIT\nCosts: nothing\nAdvisories"))[0], 0)

    def test_what_installs_packages_says_whether_it_is_safe_unasked(self):
        self.refused(self.changed("Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.\n", ""), "what installs packages says `Safe by default:`")
        self.assertEqual(self.go("draw", self.changed("Safe by default: yes: its lockfile records a hash for every package and an install refuses one that differs.",
                                                      "Safe by default: no: every install carries --require-hashes"))[0], 0)


class Owner(Slice):
    def test_a_decision_says_what_it_is_about_and_offers_two_options(self):
        self.refused(self.changed("About: remote\n", ""), "O1 (line", "a decision for the owner says its `About`")
        self.refused(self.changed("About: remote", "About: which linter"), "About names the pick it is about (`P3`) or `remote`", "Which of two sound tools to use is picked, not asked")
        self.refused(self.changed("Options: private, under your own account | public | none yet", "Options: private"), "at least two options")
        self.refused(self.changed("Harm: medium", "Harm: some"), "Harm is one of high, medium, low")
        self.refused(self.changed("Harm: medium\n", "Harm: medium\nDecided: private\n"), "Decided ends with who said it")

    def test_with_no_remote_the_owner_is_asked_once_and_none_is_named_before_they_say(self):
        without = STACK.split("## O1")[0] + "## Checks" + STACK.split("## Checks")[1]
        self.refused(without, "the project has no remote: where the code is kept and who can see it is the owner's, once (`## O1`, `About: remote`)")
        self.refused(self.changed("Remote: none yet", "Remote: https://github.com/ada/playhouse, private"), "`Remote:` names one before the owner has decided")
        code, said = self.go("draw", self.changed("Harm: medium\n", LEFT))
        self.assertEqual(code, 0, said)
        self.assertIn("remote: none yet; 0 decisions wait for the owner", said)
        self.assertIn("- O1: Where the code is kept: left: none yet", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))

    def test_a_remote_the_owner_decided_is_this_copys_before_it_is_named(self):
        decided = self.changed("Harm: medium\n", 'Harm: medium\nDecided: private, under your own account (the user, 2026-11-29: "private")\n')
        named = decided.replace("Remote: none yet", "Remote: https://github.com/ada/playhouse, private, made by the user")
        self.refused(named, "this copy of the project has no remote named origin", "`git remote add origin <its address>` here")
        self.git("init", "-q")
        self.git("remote", "add", "origin", "https://github.com/ada/playhouse.git")
        # Once it is made, what they decided stays as the record of it (it was refused, and sessions took the owner's words out).
        code, said = self.go("draw", named)
        self.assertEqual(code, 0, said)
        self.assertIn("remote: https://github.com/ada/playhouse, private, made by the user; 0 decisions wait for the owner", said)
        self.assertIn('- O1: Where the code is kept: private, under your own account (the user, 2026-11-29: "private")', (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # One still asked, of a remote that is there, is refused as before.
        self.refused(STACK.replace("Remote: none yet", "Remote: https://github.com/ada/playhouse, found there"),
                     "the project already has a remote (https://github.com/ada/playhouse.git): nothing about it is asked of the owner")

    def test_a_remote_that_exists_is_named_as_found_and_nothing_is_asked(self):
        self.git("init", "-q")
        self.git("remote", "add", "origin", "git@github.com:ada/playhouse.git")
        self.assertIn("The project's remote: git@github.com:ada/playhouse.git", self.go("next", None)[1])
        found = STACK.split("## O1")[0] + "## Checks" + STACK.split("## Checks")[1]
        self.refused(found, "the project already has a remote (git@github.com:ada/playhouse.git): `Remote:` names it, as found")
        code, said = self.go("draw", found.replace("Remote: none yet", "Remote: github.com/ada/playhouse, found there"))
        self.assertEqual(code, 0, said)
        self.assertIn("remote: github.com/ada/playhouse, found there; 0 decisions wait", said)


class Rest(Slice):
    def test_the_situation_comes_first(self):
        self.refused(self.changed("Situation: one person", "One person"), "`Situation:` says, before any pick")

    def test_every_kind_of_check_has_its_row(self):
        self.refused(self.changed("| duplication | not picked: one file | | |\n", ""), "`## Checks` has no row for duplication")
        self.refused(self.changed("| duplication | not picked: one file | | |", "| duplication | not picked | | |"), "the check of duplication is not picked with no reason")
        self.refused(self.changed("| unused code | ruff F401, F841 | uv run ruff check | 0 |", "| unused code | ruff | | |"), "the check of unused code says what holds it and the exact command")
        self.refused(self.changed(SIZE, "kept reasonable"),
                     "the check of size limits gives its limits as numbers")
        self.refused(self.changed(TIME, "short"), "the check of test timeouts and order gives its limits as numbers")

    def test_the_kinds_every_step_is_held_to_and_those_once_a_slice_have_their_rows(self):
        # Decision 108: six kinds more at every step, two once a slice, each a row or `not picked:` with why.
        for row, kind in (("| cognitive complexity | complexipy, a development dependency | uv run complexipy . | 15 |\n", "cognitive complexity"),
                          ("| imports and cycles | not picked: the product is one part, with nothing to keep apart | | |\n", "imports and cycles"),
                          ("| unused and undeclared packages | not picked: no package yet; with the first one | | |\n", "unused and undeclared packages"),
                          ("| tests that cannot fail or are switched off | ruff PT, and the test files read for a skip, an only and a sleep | uv run ruff check tests | 0 |\n", "tests that cannot fail"),
                          ("| code in comments and to-dos | ruff ERA001, FIX002 | uv run ruff check | 0 |\n", "code in comments and to-dos"),
                          ("| marks that silence a check | ruff RUF100 | uv run ruff check | an unused one reported; a new one: 0 |\n", "marks that silence a check"),
                          ("| security reading | bandit, a development dependency | uv run bandit -r . | once a slice; 0 findings |\n", "security reading"),
                          ("| advisories and licences | pip-audit, a development dependency | uv run pip-audit | once a slice; a known advisory, or a licence that asks something: the owner's |\n",
                           "advisories and licences")):
            with self.subTest(kind=kind):
                self.refused(self.changed(row, ""), f"`## Checks` has no row for {kind}:")
        # A row of cognitive complexity is no row of the size limits, nor one of unused packages a row of unused code.
        self.refused(self.changed(f"| size limits | ruff's own rules; a file's lines counted by check.sh | uv run ruff check; sh check.sh | {SIZE} |\n", ""),
                     "`## Checks` has no row for size limits")
        self.refused(self.changed("| unused code | ruff F401, F841 | uv run ruff check | 0 |\n", ""), "`## Checks` has no row for unused code")
        said = self.go("next", None)[1]
        for each in ("format, cognitive complexity, imports and cycles", "advisories and licences",
                     "Their numbers where nothing asks another: complexity 10, depth 4, parameters 4, a function 40, a file 300, a line 100, "
                     "cognitive complexity 15; a stricter one freely, a looser one with `looser: <why>` in its row. Coverage and duplication are figures "
                     "reported, never a threshold in the check",
                     "(`once a slice`): security reading and advisories and licences; every other at every step"):
            self.assertIn(each, said)

    def test_who_may_import_whom_is_held_by_a_tool_of_the_stack_or_not_picked_with_why_and_never_by_a_rule_of_the_builds(self):
        # The build in steps ran an import rule of its own; the one builder runs none, so a row that leans on it holds nothing.
        row = "| imports and cycles | not picked: the product is one part, with nothing to keep apart | | |"
        self.refused(self.changed(row, "| imports and cycles | not picked: the build's import rule holds it | | |"),
                     "the check of imports and cycles is not held by the build", "Pick the established tool", "`not picked: <why>`", "No stand-in")
        code, said = self.go("draw", STACK)
        self.assertEqual(code, 0, said)
        code, said = self.go("draw", self.changed(row, "| imports and cycles | import-linter, its contracts from the design's parts | uv run lint-imports | "
                                                       "no import the design does not draw; no cycle |"))
        self.assertEqual(code, 0, said)

    def test_a_stack_drawn_before_the_ground_was_asked_keeps_its_row_of_the_builds_import_rule(self):
        row = "| imports and cycles | not picked: the product is one part, with nothing to keep apart | | |"
        old = self.changed(row, "| imports and cycles | not picked: the build's import rule holds it | | |")
        self.assertEqual(self.go("draw", STACK)[0], 0)
        drawn = next(self.folder.glob("*_stacked.md"))
        drawn.write_text(drawn.read_text(encoding="utf-8").replace(stack.GROUND_STAMP + "\n", ""), encoding="utf-8")
        ground = "## Ground\nNone: nothing of this slice is put up or made in an account; it runs on the office's own machine\n"
        assert ground in old
        code, said = self.go("draw", old.replace(ground, ""))
        self.assertEqual(code, 0, said)

    def test_a_check_once_a_slice_says_so_and_one_at_every_step_does_not(self):
        self.refused(self.changed("once a slice; 0 findings", "0 findings"), "the check of security reading runs once a slice, at its end, and not at every step: its row says `once a slice`")
        self.refused(self.changed("| uv run pip-audit | once a slice; ", "| uv run pip-audit | "), "the check of advisories and licences runs once a slice")
        self.refused(self.changed("| ruff ERA001, FIX002 | uv run ruff check | 0 |", "| ruff ERA001, FIX002 | uv run ruff check | once a slice |"),
                     "the check of code in comments and to-dos runs at every step, in the gate: only security reading and advisories and licences are `once a slice`")
        # Not picked, with why, it needs no mark.
        code, said = self.go("draw", self.changed("| bandit, a development dependency | uv run bandit -r . | once a slice; 0 findings |", "| not picked: nine functions, none reads a request | | |"))
        self.assertEqual(code, 0, said)
        self.assertIn("17 checks, 6 not picked, 1 once a slice;", said)

    def test_the_numbers_a_check_is_held_to_where_the_stack_sets_none_stricter(self):
        size = SIZE
        # Stricter freely, and in either order of name and number.
        for stricter in ("complexity 8 (C901), depth 3 (PLR1702), 3 parameters (PLR0913), a function 30 lines (PLR0915), a file 250 lines (check.sh), a line 88 columns (E501)",
                         "cyclomatic complexity of 10 (C901), nesting depth 4 (PLR1702), parameters 4 (PLR0913), a function of 40 lines (PLR0915), "
                         "a file of 300 lines (check.sh), a line 100 (E501)"):
            with self.subTest(stricter=stricter):
                code, said = self.go("draw", self.changed(size, stricter))
                self.assertEqual(code, 0, said)
        self.assertEqual(self.go("draw", self.changed("| uv run complexipy . | 15 |", "| uv run complexipy . | cognitive complexity 12 |"))[0], 0)
        # A number it cannot find: refused, saying which it looked for and the number where nothing asks another.
        self.refused(self.changed(size, "complexity 10, a function 40 lines, a file 300, a line 100"),
                     "the check of size limits gives its limits as numbers in its last cell, each a name and its number: none found for depth, parameters. Where nothing asks another: depth 4, parameters 4")
        self.refused(self.changed("| uv run complexipy . | 15 |", "| uv run complexipy . | the tool's own |"), "none found for cognitive complexity", "cognitive complexity 15")
        # Looser: refused unless its row says why.
        self.refused(self.changed(size, size.replace("a function 40 lines", "a function 60 lines")),
                     "the check of size limits sets a function 60, looser than 40: a looser number says why in its row, `looser: <why>`")
        self.refused(self.changed("| uv run complexipy . | 15 |", "| uv run complexipy . | 25 |"), "sets cognitive complexity 25, looser than 15")
        code, said = self.go("draw", self.changed(size, size.replace("a line 100 columns (E501)", "a line 120 columns (E501); looser: the tables of prices are kept one to a line")))
        self.assertEqual(code, 0, said)
        # Coverage is a figure reported, no gate (the owner's word for 0.1.30, met in their build on 0.1.27: a 100% per-file threshold in the one check
        # command); a plan drawn with a threshold still draws.
        coverage = "| coverage of changed lines | not picked: no earlier code to change | | |"
        for limit in ("reported, no threshold", "100% of the changed lines", "90% of the changed lines"):
            with self.subTest(limit=limit):
                code, said = self.go("draw", self.changed(coverage, f"| coverage of changed lines | coverage.py | uv run coverage report | {limit} |"))
                self.assertEqual(code, 0, said)

    def test_a_picked_row_is_held_by_a_tool_and_a_command_and_a_person_is_not_picked(self):
        # The paid pass of 2026-12-13: "by reading" and "read by hand" as the tool of a security reading; `once a slice` in the command's cell.
        security = "| security reading | bandit, a development dependency | uv run bandit -r . | once a slice; 0 findings |"
        for row, words in (("| security reading | by reading | the slice's code, at its end | once a slice |", "the check of security reading is held by a person ('by reading')"),
                           ("| security reading | read by hand | once a slice | once a slice |", "the check of security reading is held by a person ('read by hand')"),
                           ("| security reading | bandit, a development dependency | once a slice | once a slice; 0 findings |",
                            "the check of security reading gives 'once a slice' as its command, which is no command: the third cell is the command as it is typed"),
                           ("| security reading | bandit, a development dependency | the runner's own | once a slice; 0 findings |", "gives 'the runner's own' as its command")):
            with self.subTest(row=row):
                self.refused(self.changed(security, row), words)
        # A person's reading said as not picked, with who reads it and when: drawn.
        code, said = self.go("draw", self.changed(security, "| security reading | not picked: no tool of this stack reads the code for it; the slice's review reads it, at its end | | |"))
        self.assertEqual(code, 0, said)

    def test_each_number_of_the_size_limits_names_the_rule_that_holds_it_or_is_not_held(self):
        # The paid pass of 2026-12-13: a size row gave "depth 4" with no rule picked for depth, and its second cell named ruff's C901 alone.
        self.refused(self.changed(SIZE, SIZE.replace("depth 4 (PLR1702)", "depth 4")), "the check of size limits names 0 rules or flags for 1 numbers with none beside them (depth 4)",
                     "each number is followed by the rule or flag of the tool that holds it, in brackets (`depth 4 (PLR1702)`), or by `(not held: <why no rule of the stack holds it>)`")
        self.refused(self.changed(SIZE, SIZE.replace("a function 40 lines (not held: ruff counts a function's statements, not its lines)", "a function 40 lines (the tests left out)")),
                     "for 1 numbers with none beside them (a function 40)")
        # The rules the second cell names are counted against the numbers with none beside them, as the playhouse's own stack writes its row.
        listed = "| size limits | ruff's C901, PLR1702, PLR0913, PLR0915 and E501; a file's lines counted by check.sh | uv run ruff check; sh check.sh | complexity 10, depth 4, parameters 4, a function 40 lines, a file 300 lines, a line 100 columns |"
        row = f"| size limits | ruff's own rules; a file's lines counted by check.sh | uv run ruff check; sh check.sh | {SIZE} |"
        code, said = self.go("draw", self.changed(row, listed))
        self.assertEqual(code, 0, said)
        self.refused(self.changed(row, listed.replace("ruff's C901, PLR1702, PLR0913, PLR0915 and E501", "ruff's C901 and E501")),
                     "names 3 rules or flags for 6 numbers with none beside them (complexity 10, depth 4, parameters 4, a function 40, a file 300, a line 100)")
        # A number not held is said so, and listed by `next` and by the drawing.
        code, said = self.go()
        self.assertEqual(code, 0, said)
        self.assertIn("## Numbers no rule holds\n\n- size limits: a function 40: ruff counts a function's statements, not its lines\n", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.assertIn("Numbers no rule holds: size limits: a function 40 (ruff counts a function's statements, not its lines)", self.go("next", None)[1])
        code, said = self.go("draw", self.changed(row, listed))
        self.assertIn("## Numbers no rule holds\n\nNone: each number names the rule that holds it.", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))

    def test_each_number_of_a_tests_time_names_what_holds_it_or_is_not_held_and_a_runner_with_none_is_not_picked(self):
        # A plan's row read `| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |`: unittest has no limit on a
        # test's time, nothing held the 5 seconds, and the first build that read it stopped there.
        row = f"| test timeouts and order | the runtime's faulthandler timer, armed before each test and cancelled after it | uv run python -m unittest | {TIME} |"
        words = ("the check of test timeouts and order names 0 rules or flags for 1 numbers with none beside them (a test 5): each number is followed by the "
                 "option, setting or plugin of the row's tool that holds it, in brackets (`a test 5 seconds (--timeout 5)`), or by `(not held: <why no setting "
                 "of the stack holds it>)`; a runner that has no such limit is `not picked: <why>`")
        for wrong in ("| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |", row.replace(TIME, "a test 5 seconds"),
                      row.replace(TIME, "a test 5 seconds (the runner's own)"), row.replace(TIME, "a test 5 seconds, by name")):
            with self.subTest(wrong=wrong):
                self.refused(self.changed(row, wrong), words)
        self.refused(self.changed(row, row.replace(TIME, "a test 5 seconds (--timeout 5), the whole run 60 seconds")),
                     "for 1 numbers with none beside them (the whole run 60)")
        # Held: a plugin's option in brackets, the option named in the second cell, the runtime's own; or said not held, or not picked with why.
        for right in (row, "| test timeouts and order | pytest-timeout 2.4.0, a development dependency | uv run pytest | a test 5 seconds (--timeout 5) |",
                      "| test timeouts and order | pytest-timeout 2.4.0, run with --timeout | uv run pytest | a test 5 seconds |",
                      "| test timeouts and order | not picked: unittest has no limit on a test's time; a limit is a plugin of pytest's, a package nothing else takes | | |"):
            with self.subTest(right=right):
                code, said = self.go("draw", self.changed(row, right))
                self.assertEqual(code, 0, said)
                self.assertIn("## Numbers no rule holds\n\n- size limits: a function 40: ruff counts a function's statements, not its lines\n\n## Not picked",
                              (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # Not held, it is listed by `next` and by the drawing, as a size number is.
        unheld = self.changed(row, row.replace(TIME, "a test 5 seconds (not held: unittest has no limit on a test's time)"))
        code, said = self.go("draw", unheld)
        self.assertEqual(code, 0, said)
        self.assertIn("## Numbers no rule holds\n\n- size limits: a function 40: ruff counts a function's statements, not its lines\n"
                      "- test timeouts and order: a test 5: unittest has no limit on a test's time\n", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.assertIn("test timeouts and order: a test 5 (unittest has no limit on a test's time)", self.go("next", None)[1])
        # The help says it, before anything is written.
        self.assertIn("each number of test timeouts and order by the option, setting or plugin of the row's tool that holds it (`a test 5 seconds (--timeout 5)`), "
                      "or by `(not held: <why>)`; a runner with no such limit is `not picked: <why>`", self.go("next", None)[1])
        self.assertIn("`a test 5 seconds (--timeout 5)`", stack.__doc__)

    def test_one_rule_named_for_two_kinds_at_two_numbers_is_refused(self):
        # The paid pass of 2026-12-13: ruff's C901, which counts paths, held "cognitive complexity" at 15 and the size limits' complexity at 10.
        cognitive = "| cognitive complexity | complexipy, a development dependency | uv run complexipy . | 15 |"
        self.refused(self.changed(cognitive, "| cognitive complexity | ruff C901 | uv run ruff check | 15 |"),
                     "C901 is named for cognitive complexity at 15 and size limits at 10: one rule holds one number, and it counts one thing",
                     "`not picked: <why>`, not held by another kind's rule under its name")
        listed = "| size limits | ruff's C901, PLR1702, PLR0913, PLR0915 and E501; a file's lines counted by check.sh | uv run ruff check; sh check.sh | complexity 10, depth 4, parameters 4, a function 40 lines, a file 300 lines, a line 100 columns |"
        row = f"| size limits | ruff's own rules; a file's lines counted by check.sh | uv run ruff check; sh check.sh | {SIZE} |"
        self.refused(self.changed(cognitive, "| cognitive complexity | ruff C901 | uv run ruff check | 15 |", self.changed(row, listed)), "C901 is named for cognitive complexity at 15 and size limits at ")
        # Not picked, with why, it is drawn; and a rule named in one kind only is no fault.
        code, said = self.go("draw", self.changed(cognitive, "| cognitive complexity | not picked: ruff has no rule for it, and C901 counts paths | | |"))
        self.assertEqual(code, 0, said)

    def test_the_commands_and_the_machine(self):
        self.refused(self.changed("- install: uv sync --frozen\n", ""), "`## Commands` gives `- install:` exactly as it is typed, the lockfile held to")
        self.refused(self.changed("- test: uv run python -m unittest\n", ""), "`## Commands` gives `- test:`")
        runtime = "Runtime: Python 3.12; check: python3 --version; install: uv python install 3.12\n"
        self.refused(self.changed(runtime, ""), "`## The machine` says `Runtime: <what> <version>; check: <a command that prints its version>; install:")
        self.refused(self.changed(runtime, "Runtime: Python 3.12; install: uv python install 3.12\n"), "`## The machine`: Runtime lacks `check:` a command that prints its version")
        self.refused(self.changed(runtime, "Runtime: Python 3.12; check: python3 --version\n"), "Runtime lacks `install:` the one command the owner runs to install it")
        self.refused(self.changed(runtime, "Runtime: Python; check: python3 --version; install: uv python install 3.12\n"), "Runtime lacks its version")
        self.refused(self.changed("Install tool: uv 0.5.4; check: uv --version; install: pipx install uv==0.5.4", "Install tool: uv 0.5.4"),
                     "Install tool lacks `check:` a command that prints its version, `install:` the one command the owner runs to install it")
        # No list of hosts is asked: the build runs on the owner's own machine.
        code, said = self.go("draw")
        self.assertEqual(code, 0, said)
        self.assertNotIn("Hosts", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # A stack drawn with `## The VM` is drawn again by the stage, in the new form.
        self.refused(self.changed("## The machine\n" + runtime, "## The VM\nRuntime: there already: python3 answers 3.12\nHosts: pypi.org\n"), "`## The machine` says `Runtime:")

    def test_a_stack_drawn_before_is_drawn_as_it_was_and_one_drawn_with_the_vm_is_drawn_again(self):
        old = self.changed("## The machine\nRuntime: Python 3.12; check: python3 --version; install: uv python install 3.12\n",
                           "## The VM\nRuntime: there already: python3 answers 3.12\nHosts: pypi.org\n")
        self.assertEqual(self.go("draw")[0], 0)
        drawn = self.folder / "012_stacked.md"
        self.assertIn(stack.MACHINE_STAMP, drawn.read_text(encoding="utf-8"))
        # Drawn on 0.1.34 to 0.1.36, of `## The VM`: asked all of it.
        drawn.write_text(drawn.read_text(encoding="utf-8").replace(stack.MACHINE_STAMP, "<!-- the VM's sites and installs, " + stack.SINCE), encoding="utf-8")
        self.refused(old, "`## The machine` says `Runtime:")
        # Drawn before 0.1.34: as it was.
        drawn.write_text(drawn.read_text(encoding="utf-8").replace("<!-- the VM's sites and installs, " + stack.SINCE + "\n", ""), encoding="utf-8")
        code, said = self.go("draw", old)
        self.assertEqual(code, 0, said)
        self.assertNotIn(stack.MACHINE_STAMP, drawn.read_text(encoding="utf-8"))

    def test_what_must_be_on_the_machine_is_read_a_line_each_thing(self):
        sections = {"the machine": ["Runtime: Node.js 22.12.0; check: node --version; install: winget install OpenJS.NodeJS.LTS",
                                    "- Install tool: pnpm 9.15.0; check: `pnpm --version`; install: corepack enable pnpm && corepack prepare pnpm@9.15.0 --activate",
                                    "Deploy: none: nothing of this slice is deployed", "Scanner: gitleaks"]}
        self.assertEqual(stack.machine_needs(sections), [
            {"name": "Runtime", "what": "Node.js", "version": "22.12.0", "check": "node --version", "install": "winget install OpenJS.NodeJS.LTS"},
            {"name": "Install tool", "what": "pnpm", "version": "9.15.0", "check": "pnpm --version",
             "install": "corepack enable pnpm && corepack prepare pnpm@9.15.0 --activate"},
            {"name": "Scanner", "what": "gitleaks", "version": "", "check": "", "install": ""}])
        self.assertEqual(stack.machine_needs({}), [])

    def test_the_repository(self):
        self.refused(self.changed("Branch: main\n", ""), "`## Repository` says its `Branch:`")
        self.refused(self.changed("Commits as: the address", "The address"), "`## Repository` says its `Commits as:`")
        self.refused(self.changed("CI: on pull requests", "On pull requests"), "`## Repository` says its `CI:`")
        self.refused(self.changed(".venv/, __pycache__/, .env, *.db", ".venv/, __pycache__/"), "`Ignored:` names where a secret would sit on this machine")
        self.refused(self.changed(".venv/, __pycache__/, .env, *.db", ".venv/, .env, *.log, dist/"), "`.gitignore` at the project's root lacks *.log, dist/", "nothing is taken out of one that exists")
        # The owner's word for 0.1.29: a hosted product's checks run once, on the system it is deployed on; a second system is not asked for.
        self.assertEqual(self.go("draw", self.changed("Systems: ubuntu, macos", "Systems: ubuntu"))[0], 0)
        self.refused(self.changed("Systems: ubuntu, macos", "Systems: the cloud"), "`Systems:` names the system the checks run on")
        self.assertEqual(self.go("draw", self.changed("Systems: ubuntu, macos", "Systems: windows only: the requirements say the office has one Windows machine"))[0], 0)
        self.assertEqual(self.go("draw", STACK)[0], 0, "a plan drawn with two systems still draws")
        (self.project / ".gitignore").unlink()
        self.refused(STACK, "`.gitignore` at the project's root lacks .venv/, __pycache__/, .env, *.db")

    def test_what_is_not_picked_is_said(self):
        self.refused(STACK.split("## Not picked")[0], "`## Not picked` names what nothing of this slice forces")



class NoSuchFolder(unittest.TestCase):
    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        # Met in a third of the runs of 2026-12-05: the shell had moved into the planning folder, the command was given from the
        # project's folder, and the script said a stage was missing where the folder was simply not found.
        with tempfile.TemporaryDirectory() as project:
            planning = pathlib.Path(project).resolve() / "planning"
            (planning / "slice-001").mkdir(parents=True)
            here = os.getcwd()
            os.chdir(planning)
            try:
                for arguments in (("next", "planning/slice-001"), ("draw", "planning/slice-001"), ("state", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(stack.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()




class Running(Slice):
    def with_(self, *blocks, commands="", not_picked=""):
        return with_picks(BEFORE, *blocks, commands=commands) + not_picked

    def no_screen(self):
        self.lay({"slice-001/011_screens.md": "No screen: the slice is a service other programs call; nobody sees a page.\n"})

    def test_they_are_asked_of_every_stack_but_one_drawn_before_they_were(self):
        self.refused(BEFORE, "nothing is picked for integration", "nothing is picked for journeys")
        self.assertEqual(self.go()[0], 0)
        self.assertIn(stack.RUNNING_STAMP, (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        # A plan merged before 0.1.27: its drawing has no stamp of the picks, and its stack is drawn again as it was, and built as it was.
        drawn = self.folder / "012_stacked.md"
        drawn.write_text(drawn.read_text(encoding="utf-8").replace(stack.RUNNING_STAMP + "\n", ""), encoding="utf-8")
        code, said = self.go("draw", BEFORE)
        self.assertEqual(code, 0, said)
        self.assertNotIn(stack.RUNNING_STAMP, drawn.read_text(encoding="utf-8"))
        self.assertIn("none named, so none asked", self.go("next", BEFORE)[1])

    def test_a_screen_slice_lacking_each_pick_is_refused(self):
        self.refused(self.with_(CLIENT), "nothing is picked for parser: a standard HTML parser", "nothing is picked for journeys: the journey tool",
                     "`## Commands` gives `- journeys: not picked: <why>`, since the journeys are not picked")
        self.refused(self.with_(CLIENT, PARSER, JOURNEYS), "`## Commands` gives `- journeys:` exactly as it is typed, since the journeys are picked",
                     "`## Commands` gives `- browser:` exactly as it is typed")
        self.refused(self.with_(CLIENT, PARSER, commands=NONE_TOO, not_picked="- journeys: not wanted\n"),
                     "the slice has a screen, so the journeys are picked (`For: journeys`)")
        self.refused(self.with_(PARSER, JOURNEYS, commands=COMMANDS_TOO), "nothing is picked for integration: the stack's standard way a test speaks")
        self.refused(self.with_(CLIENT, PARSER, JOURNEYS, commands=COMMANDS_TOO, not_picked="- parser:\n"), "parser is picked (P11) and under `## Not picked` too")

    def test_a_slice_with_a_screen_installs_the_phones_engine_too_or_says_why_nobody_opens_it_there(self):
        # An audit, 31 December 2026: eight builds looked at in one engine, and the owner's first two reports were of a page on their phone.
        one_engine = COMMANDS_TOO.replace(" webkit", "")
        self.refused(self.with_(CLIENT, PARSER, JOURNEYS, commands=one_engine), "`- browser:` installs no webkit: a screen is opened on phones, and every browser of an "
                     "iPhone draws with WebKit", "(as `pnpm exec playwright install --with-deps chromium webkit`), and the journeys run in both; or, under "
                     "`## Not picked`, `- webkit: <why nobody opens this product on an iPhone or in Safari>`")
        self.refused(self.with_(CLIENT, PARSER, JOURNEYS, commands=one_engine, not_picked="- webkit:\n"), "webkit is under `## Not picked` with no reason")
        code, said = self.go("draw", self.with_(CLIENT, PARSER, JOURNEYS, commands=one_engine, not_picked="- webkit: it runs on the office's one Windows desk and nowhere else\n"))
        self.assertEqual(code, 0, said)

    def test_a_screen_slice_with_all_three_and_their_commands_is_drawn(self):
        code, said = self.go("draw", self.with_(CLIENT, PARSER, JOURNEYS, commands=COMMANDS_TOO))
        self.assertEqual(code, 0, said)
        drawn = (self.folder / "012_stacked.md").read_text(encoding="utf-8")
        for each in ("| integration | urllib.request | built-in |", "| journeys | pytest-playwright | package |", "- journeys: uv run pytest tests/journeys"):
            self.assertIn(each, drawn)
        said = self.go("next", self.with_(CLIENT, PARSER, JOURNEYS, commands=COMMANDS_TOO))[1]
        self.assertIn("integration: P10; parser: P11; journeys: P12", said)

    def test_an_api_slice_with_parser_and_journeys_not_picked_is_drawn(self):
        self.no_screen()
        text = self.with_(CLIENT, commands=NONE_TOO, not_picked="- parser: the product answers with JSON alone, read by the runtime's own parser\n"
                                                                "- journeys: the slice has no screen\n")
        code, said = self.go("draw", text)
        self.assertEqual(code, 0, said)
        self.assertEqual(self.go("draw", self.with_(CLIENT, commands=NONE_TOO))[0], 0, "with no screen, neither is asked")
        self.refused(self.with_(CLIENT), "`## Commands` gives `- journeys: not picked: <why>`")

    def test_a_command_line_slice_with_a_process_runner_client_is_drawn(self):
        self.no_screen()
        runner = CLIENT.replace("urllib.request", "subprocess").replace("the product is started at a port the system gives", "the product is a command")
        code, said = self.go("draw", self.with_(runner, commands=NONE_TOO))
        self.assertEqual(code, 0, said)
        self.assertIn("| integration | subprocess | built-in |", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        self.refused(self.with_(commands=NONE_TOO, not_picked="- integration: none\n"), "the integration client is always picked where the product runs")


class SetUpOutside(Slice):
    """What must exist outside before a step of the build needs it (0.1.34)."""

    def test_each_thing_committed_to_has_its_row_of_what_is_set_up_outside_by_whom_and_where(self):
        # Met on the owner's build: an account of theirs the first step needed, and nothing in the plan said what was to be set up or by whom.
        row = ("- PayRight: a test account and its test key; by: owner; on: the owner's machine; "
               "sites: none; first needed: step 1; secret: PAYRIGHT_TEST_KEY, typed at the key prompt\n")
        self.refused(self.changed(row, ""), "`## Set up outside` has no row for PayRight")
        self.refused(self.changed(row, "- PayRight: a test account; on: the owner's machine\n"), "PayRight says its `by:`, `first needed:`")
        self.refused(self.changed("by: owner;", "by: whoever;"), "is set up `by: owner` or `by: build`")
        self.refused(self.changed("secret: PAYRIGHT", "tool: examplecli; check: curl https://x.example; secret: PAYRIGHT"), "`check:` is a command of its `tool:`")
        code, said = self.go("draw", self.changed(row, "- PayRight: nothing: its test mode needs no account of the owner's\n"))
        self.assertEqual(code, 0, said)
        self.assertIn("## Set up outside\n\n- PayRight: nothing:", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))

    def test_a_pick_that_deploys_has_its_row_too(self):
        block = {"name": "P9", "letter": "P", "fields": {"Pick": ["deploytool"], "For": ["deploy"]}}
        read_ = {"sections": {}, "slice": {"approach": ""}, "blocks": [block]}
        self.assertIn("has no row for P9 (deploytool)", stack.setup_problems(read_, {"deploy": ["P9"]})[0])
        read_["sections"] = {stack.SETUP: ["- deploytool: its sign-in; by: owner; on: the owner's machine; first needed: step 1"]}
        self.assertEqual(stack.setup_problems(read_, {"deploy": ["P9"]}), [])

GROUND = """## Ground
Service: Cloudhost, where the product runs
Makes: an app; a database
Name: kd-play (each thing named kd-play-<what>)
Costs: 7.50 dollars a month (F18)
Remove: cloudhost apps destroy kd-play-web kd-play-db --yes
Free: cloudhost apps list
Goes up: before the merge
Guard: a spending cap of 10 dollars a month on the account
"""
UP = "- deploy: cloudhost deploy --app kd-play-web\n- smoke: uv run python -m smoke\n"


class Ground(Slice):
    """What the build makes in an account of the owner's (decision 162): one name it all carries, its cost a month and where the figure comes from,
    the one command that removes it, a read-only look for a free name, where it goes up, and the guard on money made first."""

    def grounded(self, ground=GROUND, commands=UP):
        return STACK.replace("## Ground\nNone: nothing of this slice is put up or made in an account; it runs on the office's own machine\n", ground).replace(
            "\n## The machine", commands + "\n## The machine", 1)

    def test_a_stack_says_its_ground_or_that_nothing_is_made_outside_this_machine(self):
        self.refused(STACK.replace("## Ground\nNone: nothing of this slice is put up or made in an account; it runs on the office's own machine\n", ""),
                     "`## Ground` says what the build makes in an account of the owner's")
        self.refused(STACK.replace("None: nothing of this slice is put up or made in an account; it runs on the office's own machine", "None:"),
                     "`None: <why nothing is made outside this machine>`")
        code, said = self.go("draw")
        self.assertEqual(code, 0, said)
        drawn = (self.folder / "012_stacked.md").read_text(encoding="utf-8")
        self.assertIn("## Ground\n\nNone: nothing of this slice is put up", drawn)
        self.assertIn(stack.GROUND_STAMP, drawn)
        self.assertEqual(stack.ground_of(stack.load(self.folder)["sections"])["none"], "nothing of this slice is put up or made in an account; it runs on the office's own machine")

    def test_each_service_says_each_field_and_the_drawing_carries_it(self):
        code, said = self.go("draw", self.grounded())
        self.assertEqual(code, 0, said)
        self.assertIn("## Ground\n\nService: Cloudhost, where the product runs\nMakes: an app; a database\n", (self.folder / "012_stacked.md").read_text(encoding="utf-8"))
        held = stack.ground_of(stack.load(self.folder)["sections"])
        self.assertEqual(held["services"][0]["name"], "kd-play")
        self.assertEqual(held["services"][0]["makes"], ["an app", "a database"])
        self.assertEqual((held["services"][0]["up"], held["up"]), ("before the merge", "before the merge"))
        self.assertEqual(held["services"][0]["figure"], 7.5)
        for line in GROUND.splitlines()[2:]:
            field = line.partition(":")[0]
            self.refused(self.grounded(GROUND.replace(line + "\n", "")), f"`## Ground`: Cloudhost says its `{field}:`")

    def test_what_does_not_hold_of_a_service_is_said(self):
        self.refused(self.grounded(GROUND.replace("Costs: 7.50 dollars a month (F18)", "Costs: cheap")),
                     "Cloudhost's `Costs:` is a figure a month and the research fact it comes from (`7.50 dollars a month (F18)`)")
        self.refused(self.grounded(GROUND.replace("Costs: 7.50 dollars a month (F18)", "Costs: 7.50 dollars a month")), "the research fact it comes from")
        self.refused(self.grounded(GROUND.replace("cloudhost apps destroy kd-play-web kd-play-db --yes", "cloudhost apps destroy web db --yes")),
                     "Cloudhost's `Remove:` names kd-play, the one name")
        self.refused(self.grounded(GROUND.replace("Goes up: before the merge", "Goes up: soon")), "`Goes up:` is `before the merge`, `at the merge` or `no: <why>`")
        self.refused(self.grounded(GROUND.replace("Guard: a spending cap of 10 dollars a month on the account", "Guard: no guard: it is cheap")),
                     "Cloudhost may cost 7.50 a month: the guard on money is made first")
        self.refused(self.grounded(GROUND.replace("Free: cloudhost apps list", "Free: the list of apps, then a look")), "`Free:` is run by the build as a command")
        self.refused(self.grounded(GROUND.replace("Free: cloudhost apps list", "Free: cloudhost apps list --token=abc123")),
                     "Cloudhost's `Free:` reads as a secret: no secret is written in the stack")
        nothing = GROUND.replace("Costs: 7.50 dollars a month (F18)", "Costs: 0 dollars a month (F18)").replace(
            "Guard: a spending cap of 10 dollars a month on the account", "Guard: no guard: the free plan stops the app at its limit and bills nothing")
        self.assertEqual(self.go("draw", self.grounded(nothing))[0], 0)
        self.refused(self.grounded(GROUND + "None: nothing is made\n"), "`## Ground` says `None:` or names a service, not both")

    def test_where_it_goes_up_deploy_and_smoke_are_named_and_never_asked_where_nothing_is_made(self):
        self.refused(self.grounded(commands=""), "`## Commands` gives `- deploy:`", "`- smoke:` the command that does, against the live address, what a person does first")
        at_the_merge = GROUND.replace("Goes up: before the merge", "Goes up: at the merge")
        code, said = self.go("draw", self.grounded(at_the_merge, "- deploy: not picked: the host puts up the default branch when the pull request is merged\n"
                                                                  "- smoke: uv run python -m smoke\n"))
        self.assertEqual(code, 0, said)
        self.refused(self.grounded(commands="- deploy: the host's tool, then a look\n- smoke: uv run python -m smoke\n"), "`- deploy:` is run by the build as a command")
        self.assertEqual(self.go("draw", STACK.replace("\n## The machine", UP + "\n## The machine", 1))[0], 0, "allowed where nothing is made outside")
        self.assertIn(("`- smoke:`", "uv run python -m smoke"), stack.run_lines(stack.load(self.folder)["sections"]))

    def test_a_stack_drawn_before_the_ground_was_asked_is_drawn_as_it_was(self):
        old = STACK.replace("## Ground\nNone: nothing of this slice is put up or made in an account; it runs on the office's own machine\n", "")
        self.assertEqual(self.go("draw")[0], 0)
        drawn = self.folder / "012_stacked.md"
        drawn.write_text(drawn.read_text(encoding="utf-8").replace(stack.GROUND_STAMP + "\n", ""), encoding="utf-8")
        code, said = self.go("draw", old)
        self.assertEqual(code, 0, said)
        self.assertNotIn(stack.GROUND_STAMP, drawn.read_text(encoding="utf-8"))
        self.assertIsNone(stack.ground_of(stack.load(self.folder)["sections"]), "its ground is not planned")


class WhatTheBuildRuns(Slice):
    """Met on the owner's two builds on 0.1.32: each fault below became a plan pull request before any build session ran."""

    def test_a_line_the_build_runs_that_is_a_sentence_is_refused(self):
        # (b) `Runtime: installed with:` written as a sentence, and the build's shell stopped at an apostrophe.
        self.assertIn("a quote or an apostrophe is left open", stack.not_a_command("the runtime's archive from its site, then a package"))
        self.assertIn("which is no program", stack.not_a_command("Node 26 from nodejs.org"))
        self.assertIn("joins them with `&&`", stack.not_a_command("curl -fsSLO https://a.example/x.tar.gz, then tar -xzf x.tar.gz"))
        for command in ("curl -fsSLO https://a.example/x.tar.gz && tar -xzf x.tar.gz -C \"$HOME/.local\"", "sudo apt-get install -y a-tool",
                        "./scripts/get.sh", "PATH=/opt/x/bin:$PATH tool --version", "sh -c 'echo it is, then done'"):
            self.assertEqual(stack.not_a_command(command), "", command)
        self.refused(self.changed("install: uv python install 3.12", "install: the runtime's own archive, then its tool"),
                     "`Runtime:`'s `install:` is run by the build as a command, and the shell cannot read it")

    def test_the_stack_may_name_its_mutation_command_and_it_is_held_as_a_command_but_never_asked_for(self):
        self.assertEqual(self.go()[0], 0, "a stack that names no mutation command is drawn as before")
        named = STACK.replace("\n## The machine", "- mutation: uv run mutmut run\n## The machine", 1)
        code, said = self.go("draw", named)
        self.assertEqual(code, 0, said)
        self.refused(named.replace("- mutation: uv run mutmut run", "- mutation: the mutation tool, then its report"),
                     "`- mutation:` is run by the build as a command, and it begins with 'the', a word of prose")

    def test_the_stacks_text_names_the_mutation_tool_with_its_runner_and_its_command(self):
        text = " ".join((pathlib.Path(stack.__file__).resolve().parent.parent / "steps" / "12-stack" / "eval" / "stack-skill.md").read_text(encoding="utf-8").split())
        self.assertIn("The language's established mutation tool is a pick, `For: checks`, with its runner for the project's own test tool where it has one "
                      "(such a runner runs, on each break, only the tests that reach it), and `- mutation:` its command, exactly as typed.", text)

    def test_the_language_says_which_pick_gives_its_runtimes_types(self):
        # (f) Step 0 stopped: a typed language on its runtime, and no pick for the runtime's types.
        self.refused(self.changed("Types: none: Python's type checker reads the runtime's own types, which come with it\n", ""),
                     "the language says `Types:` the pick that gives its runtime's own types")

    def test_next_says_what_the_machine_holds(self):
        self.assertIn("The build runs on the owner's own machine (Linux, macOS or Windows): `## The machine` says what must be there", self.go("next")[1])

    def test_try_follows_each_download_to_where_it_ends(self):
        sections = {"the machine": ["Scanner: scan 1.0.0; check: scan --version; install: curl -fsSLO https://github.com/example-org/scan/releases/download/v1/scan.tar.gz",
                                    "Runtime: rt 2.0.0; check: rt --version; install: curl -fsSLO https://dist.example/rt.tar.gz",
                                    "Deploy: from the owner's machine, reaching https://deploy.example/"], "commands": []}
        hops = {"https://github.com/example-org/scan/releases/download/v1/scan.tar.gz": (["https://release-assets.githubusercontent.com/x"], "https://release-assets.githubusercontent.com/x"),
                "https://dist.example/rt.tar.gz": ([], "https://dist.example/rt.tar.gz")}
        self.assertEqual(stack.tried(sections, ask=lambda address: hops[address]),
                         ["- https://github.com/example-org/scan/releases/download/v1/scan.tar.gz: ends at release-assets.githubusercontent.com by way of "
                          "release-assets.githubusercontent.com", "- https://dist.example/rt.tar.gz: ends at dist.example"])

        def refused(_address):
            raise urllib.error.URLError("no network here")
        self.assertIn("not reached here (no network here)", stack.tried(sections, ask=refused)[0])
        self.assertEqual(stack.tried({}), ["- no download address in `## The machine` or the install: nothing to try"])


class WhatTheBuildDoes(Slice):
    """A criterion that says what the build, its checks or the code host's workflow do, or how often (met in two real builds, 2026-12-22: a criterion
    asked a check at each build, the stack ran it once a slice, and the build had no way through)."""

    def test_such_a_criterion_is_named_by_the_row_that_does_it_or_goes_back(self):
        criterion = "- **renew-and-pay / 9**: Given a change is pushed, when the CI workflow runs at each push, then the advisories are read.\n"
        self.go("draw")
        read_ = stack.load(self.folder)
        read_["slice"] = {**read_["slice"], "slice": read_["slice"]["slice"].replace("\n## Needs from outside", criterion + "\n## Needs from outside")}
        self.assertEqual(list(stack.build_criteria(read_)), ["renew-and-pay / 9"], "the slice's other criteria say nothing of the build")
        said = [each for each in stack.problems(read_)[0] if "renew-and-pay / 9" in each]
        self.assertEqual(len(said), 1, said)
        self.assertIn("names renew-and-pay / 9, so that the build lays it; where the stack runs it otherwise", said[0])
        for section, line in (("checks", "| advisories and licences | pip-audit 2.7.3, at every push too: renew-and-pay / 9 | uv run pip-audit | once a slice |"),
                              ("goes back", "- slice: renew-and-pay / 9: the stack reads advisories once a slice, at its end")):
            held = {**read_, "sections": {**read_["sections"], section: [*read_["sections"].get(section, []), line]}}
            self.assertFalse([each for each in stack.problems(held)[0] if "renew-and-pay / 9" in each], section)


class WhatStepZeroMet(Slice):
    """Met on the owner's builds on 0.1.32, each a plan pull request before any session ran."""

    def test_a_check_over_the_whole_tree_leaves_out_the_plans_folder_and_the_builds_own(self):
        # (j) The format, lint and secrets checks failed on the planning folder's saved pages and on the build's own folders.
        self.refused(self.changed("| format | ruff format, leaving out planning/, building/, .kd/ |", "| format | ruff format |"),
                     "the check of format runs over the whole tree, and its row names no leaving out of `planning/`, `building/`, `.kd/`")
        self.refused(self.changed("gitleaks 8.21.2, leaving out planning/, building/, .kd/", "gitleaks 8.21.2, leaving out planning/"),
                     "the check of secrets and workflows runs over the whole tree, and its row names no leaving out of `building/`, `.kd/`")

    def test_a_version_inside_the_release_age_the_stack_holds_its_installs_to_is_refused(self):
        # (k) A version picked the day it came out, refused by the package manager's own minimum release age, which the same stack had turned on.
        import datetime
        held = self.changed("Safe by default: yes:", "Safe by default: yes: a minimum release age of 3 days, and")
        self.refused(held, "the stack holds its installs to a release age (minimum release age of 3 days), so the pick says `Released: YYYY-MM-DD`")
        today = datetime.date.today()
        fresh = held.replace("Licence: Apache-2.0", f"Released: {today.isoformat()}\nLicence: Apache-2.0").replace("Licence: MIT", f"Released: {(today - datetime.timedelta(days=30)).isoformat()}\nLicence: MIT")
        self.refused(fresh, f"P12 (line", f"1.49.0 was released {today.isoformat()}, inside the release age the stack holds its installs to")
        old = fresh.replace(f"Released: {today.isoformat()}", f"Released: {(today - datetime.timedelta(days=10)).isoformat()}")
        code, said = self.go("draw", old)
        self.assertEqual(code, 0, said)

    def test_where_the_language_reads_types_from_packages_each_package_says_where_its_types_are(self):
        # (l) A picked package that shipped no types of its own, beside the runtime's.
        typed = self.changed("Types: none: Python's type checker reads the runtime's own types, which come with it", "Types: P12")
        self.refused(typed, "P12 (line", "so each package says `Types:` `own` where it ships its own")
        code, said = self.go("draw", typed.replace("Licence: Apache-2.0", "Types: own\nLicence: Apache-2.0"))
        self.assertEqual(code, 0, said)
