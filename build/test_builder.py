"""The builder's script: a red shown by the runner's sign and by words turned round, and a green, recorded from real runs of a real small test,
each thing the gate refuses, then its commit; the audit of a committed step, its changes made to a copy of a real small product, its findings
kept and the project untouched, and a finding resolved both ways; the fake list, and what a step still lacks. Real git, the playhouse's plan as the
project's plan, real runs of Python's own test runner; only the machine is stood in for, at the start's one seam: it says this session is in the
build's worktree and what each of the stack's commands is on this machine. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import re
import shlex
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ts = _load("test_start")           # the project laid out from the playhouse's plan, and the machine stood in for, as the start's tests have them
builder = _load("builder")
start = ts.start
builder.start, builder.register, builder.stack, builder.last = start, start.register, start.stack, start.last      # one copy of the start, so that what is kept of a plan's mark is kept once

PY = ts.PY
RUN = f"{PY} -E -s"                 # what `uv run python` is on this machine
STANDS = {ts.INSTALL: f"{PY} -I -c pass", ts.CHECK: f"{RUN} -m unittest", ts.TEST: f"{RUN} -m unittest"}
ONE, SIGN, OTHER = "uv run python -m unittest {file}", "^FAIL: ", "^ERROR: "
ROW1, ROW2 = "renew-and-pay / 1", "renew-and-pay / 2"
OLD, NEW = "assertEqual(1, 1)", "assertEqual(1, 2)"
TURN = ("assertIn", "assertNotIn")
CLEAN = " (in the clean copy)"
TRIVIAL = "tests/test_trivial.py"
RENEW, AMOUNT = "tests/test_renew.py", "tests/test_amount.py"
A_TEST = '''# kd-holds: renew-and-pay / 1
import subprocess
import sys
import unittest


class Renew(unittest.TestCase):
    def test_she_is_shown_that_her_renewal_is_recorded(self):
        said = subprocess.run([sys.executable, "box.py", "renew"], capture_output=True, text=True).stdout
        self.assertIn("Your renewal is recorded.", said)
'''
A_BRANCH = A_TEST.replace("kd-holds: renew-and-pay / 1", "kd-branch: renew-and-pay / 1: the amount she paid is shown").replace("class Renew", "class Amount").replace(
    '"Your renewal is recorded."', '"You paid 180."')
FOLDED = A_TEST.replace('self.assertIn("Your renewal is recorded.", said)', 'self.assertIn(\n            "Your renewal is recorded.",\n            said)').replace(
    "import sys\nimport unittest\n", "import sys\n\nimport unittest\n").replace("\n", "\r\n")
BOX = "import sys\n\nimport till\n\nprint(till.answer(sys.argv[1]))\n"
TILL = '''PRICE = 180
SEASON = 2026          # used by nothing: written ahead of any test


def answer(what):
    if what == "renew":
        return f"Your renewal is recorded. You paid {PRICE}."
'''


def setUpModule():
    ts.setUpModule()
    builder._APART[:] = [None, "no test keeps a command apart but where it says so"]     # the audit one change at a time, on every machine the tests run on
    # The conductor's tests were written for the protocol's way, which a build now names (`--way protocol`); those of the principles way name it.
    WAY_WAS[:] = [os.environ.get("KD_WAY_DEFAULT")]
    os.environ["KD_WAY_DEFAULT"] = "protocol"


def tearDownModule():
    ts.tearDownModule()
    if WAY_WAS and WAY_WAS[0] is None:
        os.environ.pop("KD_WAY_DEFAULT", None)
    elif WAY_WAS:
        os.environ["KD_WAY_DEFAULT"] = WAY_WAS[0]


WAY_WAS = []


class Room(ts.Fake):
    """In the build's worktree, with what a builder made run for real: `uv run python` is this machine's Python, the install does nothing, and the check is
    the tests. A command is run in the folder `at` where one is given. `told` answers in a command's place, as in the start's tests; `handed` keeps where
    each command was run and the register's path it was handed."""

    def shell(self, command, timeout=1800, at=None):
        if self.project != self.copy:
            return super().shell(command, timeout, at)
        self.asked.append(command + (CLEAN if at else ""))
        self.__dict__.setdefault("handed", []).append((command, at, self.environ.get("KD_REGISTER")))
        for words, answer in self.told:
            if words in command:
                return answer(command) if callable(answer) else answer
        where = at or self.project
        if command.startswith(ts.COVERED.split("{")[0]):
            return ts.covered(command, where)
        if command in ts.TOOLS:
            return ts.TOOLS[command](where)
        real = STANDS.get(command) or (RUN + command[len("uv run python"):] if command.startswith("uv run python ") else None)
        if real is None:
            return 0, ""
        try:
            done = subprocess.run(real, cwd=where, shell=True, capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout, env=self.environ)
        except subprocess.TimeoutExpired:
            return 124, f"no answer after {timeout} seconds"
        return done.returncode, start.quiet((done.stdout + done.stderr).decode("utf-8", "replace"))


class Building(ts.Project):
    """In the build's worktree, step 0 made, proven and committed by the gate (`step 0 made`: proven, and in no commit yet), and the entries a red leans on written
    and proven (`words`: only `test-one`, as for a runner that prints the same for a failed assertion and a mistake). `cycled` goes on to a step that is ready for its gate: one criterion red, a test of a branch
    of it red, the code, both green, and a gap on the second row."""
    at = "building"
    machine_ = Room

    def setUp(self):
        super().setUp()
        self.machine.enter()
        self.made = self.copy / "building" / "slice-001"
        if (self.made / start.STILL).is_file():         # the owner's folder as a step found it, kept by full path: taken again where it was copied to
            start.keep_still(start.load(self.copy / "planning" / "slice-001"), self.machine)

    def lay_out(self):
        at, self.at = self.at, "step 0"
        try:
            super().lay_out()
        finally:
            self.at = at
        self.lay({"tests/__init__.py": ""})           # in no commit yet, like all of step 0: its commit is the gate's
        for said in (self.go("step0", TRIVIAL, OLD, NEW), *([] if at == "step 0 made" else [self.build("gate", "Step 0: a product that starts")]),
                     self.go("set", "test-one", ONE), *([] if at == "words" else [self.go("set", "asserted", SIGN), self.go("set", "errored", OTHER)]),
                     self.build("prove", TRIVIAL, OLD, NEW),
                     # As a build whose step 0 was committed before `test-one-covered` was asked: its audit makes no map, unless a test sets it.
                     *([] if at == "step 0 made" else [self.go("unset", "test-one-covered")])):
            assert said[0] == 0, said[1]
        if at != "cycled":
            return
        self.made = self.copy / "building" / "slice-001"
        self.ok("step", "1", ROW1, ROW2)
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.lay({AMOUNT: A_BRANCH})
        self.ok("red", AMOUNT)
        self.lay({"box.py": BOX, "till.py": TILL.replace(TILL.splitlines(keepends=True)[1], "")})
        self.ok("green", RENEW), self.ok("green", AMOUNT)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")

    def build(self, *arguments):
        said = io.StringIO()
        code = builder.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def ok(self, *arguments):
        code, said = self.build(*arguments)
        self.assertEqual(code, 0, said)
        return said

    def refused(self, arguments, *words):
        code, said = self.build(*arguments)
        self.assertEqual(code, 1, said)
        for each in words:
            self.assertIn(each, said)
        self.assertEqual(len([line for line in said.splitlines() if line.startswith("- REFUSED: ")]), 1, "a refusal is one line, and says what to do next")
        return said

    def cycle(self):
        """One criterion, test first: red, the least code, green."""
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)

    def stamps(self, row=ROW1):
        return start.register.row(self.register(), row)["stamps"]

    def audit(self, number="1"):
        return json.loads((self.made / f"audit-{number}.json").read_text(encoding="utf-8"))

    def change(self, words):
        return next(name for name, each in self.audit()["changes"].items() if words in each["was"])

    def runs(self):
        return [each for each in self.machine.asked if each.startswith(("uv ", "sh "))]

    def plan_drawn_again(self):
        """As when a planning stage settled a gap and the register was made again: the plan's mark is another."""
        kept = self.register()
        kept["plan"] = "the plan as it was drawn again"
        self.keep(kept)
        self.addCleanup(setattr, start, "plan_mark", start.plan_mark)
        start.plan_mark = lambda planning, name: "the plan as it was drawn again"


class Where(Building):
    def test_nothing_is_built_before_step_0_is_proven_or_on_a_register_made_from_another_plan(self):
        kept = self.register()
        kept["step 0"] = None
        self.keep(kept)
        self.refused(("step", "1", ROW1), "step 0 is not proven", "`step0` command")
        self.changed("008_answers.md", "A931", "A931 ")
        self.refused(("red", RENEW), "the plan changed after the register was made", "`register` command")

    def test_a_command_with_too_few_words_says_how_each_is_called(self):
        code, said = self.build("resolve", "c1234")
        self.assertEqual(code, 2)
        self.assertIn("builder.py resolve SLICE CHANGE deleted", said)

    def test_the_usage_says_where_a_gap_is_spoken_of_that_a_settings_name_is_no_gap(self):
        """Met in the pilot's second part: a session read the usage through `grep -i gap`, and never met what `made-up-settings` says."""
        said = io.StringIO()
        code, said = builder.main([], said, self.machine), said.getvalue()
        self.assertEqual(code, 2)
        lines = [line for line in said.splitlines() if "gap" in line.lower()]
        self.assertIn("A setting's name is no gap: it is the build's own (`made-up-settings`)", "\n".join(lines))
        self.assertIn("A setting's name is the build's own to choose and record here, and no gap.", "\n".join(lines))

    def test_a_red_before_any_step_is_opened_says_to_open_one(self):
        self.refused(("red", RENEW), "no step is open", "`step` command")

    def test_a_step_names_rows_of_the_register_starts_from_a_commit_and_is_one_at_a_time(self):
        self.refused(("step", "1", "renew / 9"), "renew / 9 is no row of the register", ROW1)
        self.lay({"stray.py": "x = 1\n"})
        self.refused(("step", "1", ROW1), "1 files are changed and in no commit (the first: stray.py)",
                     "committed with the step they belong to (before any step, what changed of step 0 is committed by `gate SLICE MESSAGE`), or removed")
        (self.project / "stray.py").unlink()
        said = self.ok("step", "1", ROW1, ROW2)
        self.assertIn(f"step 1 is open, from {self.git('rev-parse', 'HEAD')[:7]}: it holds {ROW1}, {ROW2}", said)
        self.assertIn("its own test, one file marked `kd-holds: ROW`, and its `red`; beneath it, a test that imports the code for each piece of logic and each edge "
                      "(`kd-branch: ROW: what it checks`), each `red`, its code, `green`; then `green` for the row's own test.", said)
        self.assertNotIn("the least code", said)
        self.assertEqual(self.register()["steps"]["1"]["rows"], [ROW1, ROW2])
        self.assertIn(f"## Step 1\n\nHolds: {ROW1}, {ROW2}.\n\nOpen since ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.refused(("step", "2", "A931"), "step 1 is open and not committed", "`gate` command")
        self.refused(("step", "1", "A931"), "'1' is not the number of a new step")

    def test_what_the_scripts_draw_and_what_the_product_stored_are_no_ones_uncommitted_work(self):
        # Met in the builder's paid runs: `start.py set SLICE made-up-settings ...` before `step` drew the entries, `step` refused, and a session got past
        # the refusal with `git stash -u`. The load's proof leaves what it loaded in the product's store as well.
        for name, value in (("made-up-settings", "PAYRIGHT_SECRET_KEY=madeup0123456789"), ("data", "data/")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        (self.project / ".kd" / "shown-words.json").unlink()
        self.lay({"data/tickets.json": "[]\n"})
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), " M .kd/entries.json\n D .kd/shown-words.json\n?? data/tickets.json".lstrip())
        self.ok("step", "1", ROW1)
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), "M .kd/entries.json\n?? data/tickets.json", "drawn again")

    def test_the_steps_are_kept_when_the_register_is_made_again(self):
        self.ok("step", "1", ROW1)
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["steps"]["1"]["rows"], [ROW1])


class Proving(Building):
    def test_the_two_entries_are_proven_on_the_trivial_test_broken_three_ways_and_it_is_put_back(self):
        said = self.ok("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(said.count("- yes: "), 6)
        self.assertIn("- yes: the sign ('^FAIL: ') is printed when what it asserts is turned round, and at no other of these runs", said)
        self.assertIn("- yes: the sign of a test that failed otherwise ('^ERROR: ') is printed when it is unreadable or not there, and not when it passes or fails on what it asserts", said)
        self.assertIn("`test-one`, `asserted` and `errored` are proven, and the register says so.", said)
        self.assertEqual(self.runs(), [f"uv run python -m unittest {TRIVIAL}"] * 3 + ["uv run python -m unittest tests/not-there-test_trivial.py"])
        self.assertEqual((self.project / TRIVIAL).read_text(encoding="utf-8"), ts.TRIVIAL)
        self.assertFalse((self.made / "test-as-it-was").exists())
        for name in ("test-one", "asserted", "errored"):
            self.assertIsNotNone(self.register()["entries"][name]["proven"])
            self.assertEqual(self.register()["entries"][name]["by"], "the builder, before the first red")

    def test_a_sign_that_a_mistake_in_a_test_also_prints_is_refused_and_the_way_by_words_is_said(self):
        self.assertEqual(self.go("set", "asserted", "^(FAIL|ERROR): ")[0], 0)
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: asked for a file that is not there (tests/not-there-test_trivial.py), the command prints the sign of a failed assertion ('^(FAIL|ERROR): '). "
                      "`test-one` is proven, and the register says so; `asserted` is not", said)
        self.assertIn("each red is shown by words: red SLICE TEST OLD NEW", said)
        self.assertEqual(said.count("- NO: "), 1)
        self.assertIsNone(self.register()["entries"]["asserted"]["proven"])
        self.assertIsNotNone(self.register()["entries"]["test-one"]["proven"])
        self.assertEqual((self.project / TRIVIAL).read_text(encoding="utf-8"), ts.TRIVIAL)

    def test_a_command_that_does_not_run_the_file_is_refused(self):
        self.assertEqual(self.go("set", "test-one", "uv run python -c pass {file}")[0], 0)
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(code, 1, said)
        self.assertIn("still passes: it does not run that file", said)
        self.assertIn("`test-one` is not proven, nor `asserted`, nor `errored`.", said)
        self.assertIsNone(self.register()["entries"]["test-one"]["proven"])

    def test_an_entry_changed_is_proven_again_before_a_red_leans_on_it_and_is_the_stacks_own_command(self):
        self.ok("step", "1", ROW1)
        self.lay({RENEW: A_TEST})
        self.go("set", "asserted", "^FAIL")
        self.refused(("red", RENEW), "`asserted` is not proven as it stands", "`prove` command", "or the red is shown by words: red SLICE TEST OLD NEW")
        for value in ("pytest {file}", "uv run python -m unittest"):
            self.go("set", "test-one", value)
            self.refused(("red", RENEW), "does not say how one test file is run alone", "the stack's own test command (`uv run python -m unittest`) with {file}")
        self.assertEqual(self.runs(), [])


class Red(Building):
    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)

    def test_a_test_that_fails_on_what_it_asserts_is_recorded_with_its_content_and_what_it_names(self):
        self.lay({RENEW: A_TEST})
        said = self.ok("red", RENEW)
        self.assertIn(f"red: {RENEW} failed on what it asserts (FAILED (failures=1)). It holds the criterion {ROW1}. Next, beneath it: a test that imports the code for each "
                      f"piece of logic and each edge (`kd-branch: {ROW1}: what it checks`), each `red`, its code, then `green`; then `green {RENEW}`.", said)
        seen = self.stamps()[-1]
        self.assertEqual({name: seen[name] for name in ("what", "test", "kind", "step", "command", "said", "shown")},
                         {"what": "red", "test": RENEW, "kind": "holds", "step": "1", "command": f"uv run python -m unittest {RENEW}", "said": "FAILED (failures=1)", "shown": "sign"})
        self.assertNotIn("pairs", seen)
        self.assertEqual(len(self.runs()), 1, "one run of the one file")
        self.assertEqual(seen["hash"], builder.content({"project": self.project}, self.register(), RENEW))
        self.assertRegex(seen["tree"], r"^[0-9a-f]{40}$")
        self.assertIn("red ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertEqual(self.git("status", "--porcelain"), f"M .kd/entries.json\n?? {RENEW}", "the index and the commits are as they were: the entries written since step 0 go with the step")

    def test_a_red_called_again_on_a_test_whose_content_is_unchanged_stands_and_nothing_is_run_or_recorded(self):
        # Met in the builder's paid runs: after a helper or only a mark's words changed, `red` again ran the test on the code written since; it passed,
        # its real red was overwritten by `held already`, and it was counted as written after its code.
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        before, runs = self.register(), len(self.runs())
        self.lay({RENEW: A_TEST.replace("import sys\n", "import sys  # the runner\n"), "tests/helpers.py": "WHO = 'Ada'\n", "box.py": BOX, "till.py": TILL})
        said = self.ok("red", RENEW)
        self.assertIn(f"{RENEW} was seen red in this step already (on what it asserts, {before['rows'][0]['stamps'][-1]['at']}), and its content is as it was then: "
                      "the red recorded stands, and nothing was run or recorded.", said)
        self.assertIn(f"Next: the code that passes it, then `green {RENEW}`.", said)
        self.assertEqual((len(self.runs()), self.register()), (runs, before))
        self.ok("green", RENEW)
        self.assertIn("Next: nothing more for it.", self.ok("red", RENEW))
        self.assertEqual(builder.written_after(self.register(), "1"), 0)

    def test_a_test_that_fails_on_a_missing_file_or_a_mistake_is_a_red_by_an_error(self):
        self.lay({RENEW: A_TEST.replace("import sys\n", "import sys\nimport nothing_of_that_name\n")})
        self.assertIn(f"{RENEW} failed by an error, not on what it asserts (ModuleNotFoundError: No module named 'nothing_of_that_name')", self.ok("red", RENEW))
        self.lay({RENEW: A_TEST.replace("def test", "def test(:")})
        self.assertIn("failed by an error", self.ok("red", RENEW))
        self.assertEqual([each["shown"] for each in self.stamps()], ["error", "error"], "a red of any kind is recorded, and says its kind")

    def test_a_run_that_gives_no_answer_is_no_red_either_way(self):
        self.lay({RENEW: A_TEST})
        self.machine.told = [("unittest", (124, "no answer after 600 seconds"))]
        for words in ((), TURN):
            self.refused(("red", RENEW, *words), f"{RENEW} could not be run or gave no answer (no answer after 600 seconds)")
        self.assertEqual((self.stamps(), len(self.runs())), ([], 2))

    def test_a_test_names_one_row_of_this_step_in_a_file_among_the_tests(self):
        for files, name, words in (({"renew_check.py": A_TEST}, "renew_check.py", ["is not among the tests", "the file is put there"]),
                                   ({RENEW: A_TEST.replace("# kd-holds: renew-and-pay / 1\n", "")}, RENEW, ["it carries 0 marks", "kd-holds: ROW"]),
                                   ({RENEW: A_TEST + "# kd-holds: A931\n"}, RENEW, ["it carries 2 marks"]),
                                   ({RENEW: A_TEST.replace("/ 1", "/ 7")}, RENEW, ["its mark says 'renew-and-pay / 7', which is no row of the register", "A913"]),
                                   ({RENEW: A_TEST.replace("kd-holds: renew-and-pay / 1", "kd-branch: renew-and-pay / 1")}, RENEW, ["followed by a colon and what the branch is"]),
                                   ({RENEW: A_TEST.replace("renew-and-pay / 1", "A931")}, RENEW, ["names A931, which step 1 does not hold"]),
                                   ({}, "tests/test_gone.py", ["there is no file 'tests/test_gone.py' in the project"])):
            self.lay(files)
            self.refused(("red", name), *words)
            for each in files:
                (self.project / each).unlink()
        self.assertEqual(self.runs(), [], "none of them is run")

    def test_what_comes_next_is_said_for_a_criterion_and_for_a_branch_beneath_it(self):
        self.lay({RENEW: A_TEST, AMOUNT: A_BRANCH})
        self.ok("red", RENEW)
        said = self.ok("red", AMOUNT)
        self.assertIn(f"It holds a branch of {ROW1}: the amount she paid is shown. Next: the least code that passes it, then `green`.", said)
        self.assertEqual([(each["what"], each["kind"], each["branch"]) for each in self.stamps()], [("red", "holds", ""), ("red", "branch", "the amount she paid is shown")])
        self.lay({"box.py": BOX, "till.py": TILL})
        self.assertIn(f"Next: the next test beneath {RENEW}, or `green {RENEW}` for the row's own test.", self.ok("green", AMOUNT))
        self.assertIn("Next: tidy, with the stack's own checks; then the next criterion", self.ok("green", RENEW), "the row's own test green, the next row")

    def test_a_red_shown_by_words_fails_as_written_and_passes_with_them_turned_and_the_stamp_says_which_way(self):
        self.lay({RENEW: A_TEST})
        said = self.ok("red", RENEW, *TURN)
        self.assertIn(f"red: {RENEW} failed on what it asserts (FAILED (failures=1)): it passes with \"assertIn\" turned to \"assertNotIn\", and is put back as written. "
                      f"It holds the criterion {ROW1}.", said)
        seen = self.stamps()[-1]
        self.assertEqual((seen["what"], seen["shown"], seen["pairs"], seen["hash"]), ("red", "turned", [["assertIn", "assertNotIn"]], builder.content({"project": self.project}, self.register(), RENEW)))
        self.assertEqual((self.project / RENEW).read_text(encoding="utf-8"), A_TEST, "the test is as the builder wrote it")
        self.assertEqual(self.runs(), [f"uv run python -m unittest {RENEW}"] * 2, "the one file, as written and with its words turned round")
        self.assertFalse((self.made / "test-as-it-was").exists())
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)

    def test_by_words_a_test_that_still_fails_with_them_turned_is_a_red_by_an_error(self):
        self.lay({RENEW: A_TEST.replace("import sys\n", "import sys\nimport nothing_of_that_name\n")})
        self.assertIn("failed by an error", self.ok("red", RENEW, *TURN), "turned round, it still fails: a red by an error")
        two = A_TEST + "        self.assertEqual(said, 'paid')\n"
        self.lay({RENEW: two})
        self.assertIn("failed by an error", self.ok("red", RENEW, *TURN))
        self.assertEqual((self.project / RENEW).read_text(encoding="utf-8"), two)
        self.ok("red", RENEW, *TURN, "assertEqual", "assertNotEqual")
        self.assertEqual(self.stamps()[-1]["pairs"], [["assertIn", "assertNotIn"], ["assertEqual", "assertNotEqual"]])

    def test_by_words_a_test_that_passes_is_refused_and_the_words_name_one_place_each(self):
        self.lay({RENEW: A_TEST})
        self.refused(("red", RENEW, "import", "export"), f"the words to turn round (\"import\") are in {RENEW} 3 times", "they name one place in the test")
        self.refused(("red", RENEW, "assertIn", "assertIn"), "are in tests/test_renew.py 1 times and become \"assertIn\"", "become something else there")
        self.refused(("red", RENEW, "assertIn"), "the words to turn round come in pairs after the test's file: red SLICE TEST OLD NEW")
        self.assertEqual(self.runs(), [], "nothing was run")
        self.lay({"box.py": BOX, "till.py": TILL})
        self.assertIn("held already", self.ok("red", RENEW, *TURN))
        self.assertEqual(self.runs(), [f"uv run python -m unittest {RENEW}", "uv sync --frozen" + CLEAN, f"uv run python -m unittest {RENEW}" + CLEAN],
                         "a test that passes is run once more, on the project as the step found it, and not with its words turned")

    def test_every_run_is_handed_where_the_register_is(self):
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW, *TURN)
        self.assertEqual({handed for _command, _at, handed in self.machine.handed}, {str(self.made / "register.json")})


class NoSign(Building):
    """A runner that prints the same for a failed assertion and a mistake: the register has no `asserted`."""
    at = "words"

    def test_test_one_is_proven_alone_and_a_red_is_shown_by_words_and_in_no_other_way(self):
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertEqual((code, said.count("- yes: ")), (0, 4), said)
        self.assertIn("`test-one` is proven, and the register says so. The register has no `asserted`, so each red is shown by words: red SLICE TEST OLD NEW", said)
        self.assertIsNotNone(self.register()["entries"]["test-one"]["proven"])
        self.assertNotIn("asserted", self.register()["entries"])
        self.ok("step", "1", ROW1)
        self.lay({RENEW: A_TEST})
        self.machine.asked.clear()
        self.refused(("red", RENEW), "the register has no `asserted`", "the red is shown by words: red SLICE TEST OLD NEW, OLD the words in the test to turn round")
        self.assertEqual(self.runs(), [], "nothing was run")
        self.ok("red", RENEW, *TURN)
        self.assertEqual(self.stamps()[-1]["shown"], "turned")
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        self.assertEqual(builder.standing({"project": self.project}, self.register(), RENEW), "green")


class Green(Building):
    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1)
        self.lay({RENEW: A_TEST})

    def test_the_test_seen_red_passes_and_what_changed_since_is_recorded(self):
        self.ok("red", RENEW)
        self.lay({"box.py": BOX, "till.py": TILL})
        said = self.ok("green", RENEW)
        self.assertIn(f"green: {RENEW} passes, and is the test seen red. Changed since its red: box.py, till.py.", said)
        seen = self.stamps()[-1]
        self.assertEqual((seen["what"], seen["test"], seen["changed"], seen["hash"]), ("green", RENEW, ["box.py", "till.py"], self.stamps()[0]["hash"]))
        self.assertIn(builder.key("till.py", "PRICE = 180\n"), seen["lines"])
        self.assertEqual(builder.standing_red(self.register(), "1"), [])

    def test_a_test_whose_content_changed_since_its_red_is_refused(self):
        self.ok("red", RENEW)
        self.lay({"box.py": BOX, "till.py": TILL, RENEW: A_TEST.replace("assertIn", "assertNotIn")})
        self.refused(("green", RENEW), f"{RENEW} is no longer the test that was seen red: its content changed", f"seen red again as it stands (`red {RENEW}`)")
        self.assertEqual([each["what"] for each in self.stamps()], ["red"])

    def test_a_test_whose_lines_were_folded_another_way_since_its_red_is_the_same_test(self):
        self.ok("red", RENEW)
        self.lay({"box.py": BOX, "till.py": TILL, RENEW: FOLDED})
        self.ok("green", RENEW)
        self.assertEqual(self.stamps()[-1]["hash"], builder.content({"project": self.project}, self.register(), RENEW))

    def test_a_test_never_seen_red_or_still_failing_or_passing_with_nothing_changed_is_refused(self):
        self.refused(("green", RENEW), f"{RENEW} was never seen red in this step", f"`red {RENEW}` comes first")
        self.ok("red", RENEW)
        self.refused(("green", RENEW), f"nothing changed since {RENEW} was seen red")
        self.lay({"box.py": BOX, "till.py": TILL.replace("recorded", "noted")})
        self.refused(("green", RENEW), f"{RENEW} does not pass yet", "FAILED (failures=1)", "the least code that passes it is written")
        self.assertEqual([each["what"] for each in self.stamps()], ["red"])


class Next(Building):
    def test_with_no_step_open_it_says_how_one_is_opened(self):
        self.assertEqual(self.ok("next"), "No step is open. The next is opened with the `step` command, the rows it holds named.\n")

    def test_each_test_of_the_step_is_said_with_where_it_stands_and_nothing_is_run_or_recorded(self):
        self.ok("step", "1", ROW1)
        self.lay({RENEW: A_TEST, AMOUNT: A_BRANCH.replace("renew-and-pay / 1: the amount", "renew-and-pay / 1 the amount")})
        said = self.ok("next")
        self.assertIn(f"Step 1 ({ROW1}), open since ", said)
        self.assertIn(f"- {RENEW}: holds {ROW1}: new\n", said)
        self.assertIn(f"- {AMOUNT}: no mark that holds: new\n", said)
        self.assertIn(f"- NO: {RENEW} has no recorded red: it is seen failing first (`red {RENEW}`)\n", said, "and no code is taken out for it")
        (self.project / AMOUNT).unlink()
        self.ok("red", RENEW)
        self.assertIn(f"- {RENEW}: holds {ROW1}: red\n- NO: {RENEW} was seen red and never green: `green {RENEW}`", self.ok("next"))
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        before = (self.made / "register.json").read_bytes()
        self.machine.asked.clear()
        said = self.ok("next")
        self.assertTrue(said.endswith(f"- {RENEW}: holds {ROW1}: green\n- nothing is lacking that can be seen without a run: the `gate` runs the tests, and the stack's check from a clean state\n"), said)
        self.assertNotIn("audit", said, "the audit is no builder's")
        self.lay({RENEW: A_TEST.replace("recorded.", "recorded and kept."), AMOUNT: A_BRANCH})
        said = self.ok("next")
        self.assertIn(f"- {AMOUNT}: a branch of {ROW1}: the amount she paid is shown: new\n- {RENEW}: holds {ROW1}: changed\n", said)
        self.assertIn(f"- NO: {RENEW} is not the test that was seen red", said)
        self.assertEqual(self.runs(), [], "nothing is run")
        self.assertEqual((self.made / "register.json").read_bytes(), before, "nothing is recorded")
        self.assertFalse((self.made / "audit-1.json").exists())


    def test_a_row_with_no_test_of_its_own_red_and_green_is_said_lacking_and_the_closing_reads_the_same(self):
        # What the script that conducts reads to close a step a session left open (the owner's real build, 2026-12-17).
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()
        said = self.ok("next")
        self.assertIn(f"- no test of its own seen red and then green in this step, and no gap recorded: {ROW2}\n", said)
        self.assertNotIn("nothing is lacking", said)
        found = builder.closing(self.read(), self.machine, self.register(), "1")
        self.assertEqual((found["held"], found["lacking"], found["waits"], found["files"]), ([ROW1], [ROW2], [], sorted(["box.py", RENEW, "till.py"])))
        self.assertEqual(found["stamped"], 2, "its red and its green")
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown")
        found = builder.closing(self.read(), self.machine, self.register(), "1")
        self.assertEqual((found["held"], found["lacking"], found["waits"], found["wrong"]), ([ROW1, ROW2], [], [ROW2], []))
        self.assertTrue(self.ok("next").rstrip().endswith(f"waiting on a gap, and left out of this step's commit: {ROW2}"))
        self.assertIn("- nothing is lacking that can be seen without a run", self.ok("next"))


class Gap(Building):
    def test_a_gap_records_the_criterion_the_stage_and_what_is_missing_and_says_what_follows(self):
        self.ok("step", "1", ROW1, ROW2)
        said = self.ok("gap", ROW2, "open-facts", "the plan does not say what she is shown when her card has run out")
        self.assertIn(f"gap: {ROW2} waits on the open facts stage", said)
        self.assertIn("What the gap does not touch is built, then the `gate`", said)
        seen = self.stamps(ROW2)[-1]
        self.assertEqual((seen["what"], seen["stage"], seen["missing"], seen["plan"]), ("gap", "open facts", "the plan does not say what she is shown when her card has run out", self.register()["plan"]))
        self.assertEqual(builder.waiting(self.register(), "1"), [ROW2])

    def test_a_gap_met_after_a_rows_red_holds_up_no_other_row_and_the_step_is_committed_without_it(self):
        self.ok("step", "1", ROW1, ROW2)
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.ok("gap", ROW1, "answers", "the plan does not say what she is shown once renewed")
        self.assertEqual(builder.standing_red(self.register(), "1"), [], "a row that waits on a gap holds up no other row's red")
        (self.project / RENEW).unlink()                 # its tests taken out, with what was written for them
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        self.lay({"box.py": BOX, "till.py": TILL_THANKS})
        self.ok("green", THANKS)
        said = self.ok("next")
        self.assertNotIn("green", said.split(f"- {THANKS}: holds {ROW2}: green\n", 1)[1], "nothing asks for the green of a test taken out")
        self.assertIn(f"- waiting on a gap, and left out of this step's commit: {ROW1}", said)
        said = self.ok("gate", "Thanks: she is thanked")
        self.assertIn(f"The build stops here: {ROW1} waits on a gap", said)
        self.assertEqual(self.register()["steps"]["1"]["waits"], [ROW1])

    def test_a_test_of_a_row_that_waits_on_a_gap_left_in_and_not_green_is_refused_by_the_gate(self):
        self.ok("step", "1", ROW1, ROW2)
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.ok("gap", ROW1, "answers", "the plan does not say what she is shown once renewed")
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        self.lay({"box.py": BOX, "till.py": TILL_THANKS.replace("Your renewal is recorded.", "Renewed.")})
        self.ok("green", THANKS)
        line = (f"- NO: {RENEW} is a test of {ROW1}, which waits on a gap, and it is not green: it is taken out, with what was written for it, "
                "since a test that fails cannot be committed")
        self.assertIn(line, self.ok("next"))
        self.assertNotIn("never green", self.ok("next"))
        head = self.git("rev-parse", "HEAD")
        code, said = self.build("gate", "Thanks: she is thanked")
        self.assertEqual(code, 1, said)
        self.assertIn(line + "\n", said)
        self.assertEqual(said.count(RENEW), 1, "one line says it")
        self.assertIn("The gate refuses step 1: nothing is committed.", said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)

    def test_a_gap_for_research_is_first_shown_the_plans_kept_pages(self):
        # Met in the trial's second round (2026-12-19): a gap for what the provider answers of a payment it does not know, which a kept page said.
        self.ok("step", "1", ROW1)
        said = self.refused(("gap", ROW1, "research", "the plan does not say how PayRight answers a payment it does not know"),
                            "what an outside system sends or reads is looked for first in the plan's kept pages and research",
                            "planning/slice-001/pages/", "where none does, the same `gap` again records it")
        self.assertIn("planning/slice-001/006_research/payright.md", said)
        self.assertEqual([each for each in self.stamps() if each["what"] == "gap"], [])
        self.ok("gap", ROW1, "research", "the plan does not say how PayRight answers a payment it does not know")
        self.assertEqual([each["stage"] for each in self.stamps() if each["what"] == "gap"], ["research"])

    def test_a_gap_names_a_row_of_the_step_a_stage_of_planning_and_says_what_is_missing(self):
        self.ok("step", "1", ROW1)
        self.refused(("gap", ROW2, "design", "what is missing here"), f"{ROW2} is not held by step 1")
        self.refused(("gap", "A999", "design", "what is missing here"), "'A999' is no row of the register")
        self.refused(("gap", ROW1, "the build", "what is missing here"), "'the build' is no stage of planning", "open facts, design, screens, stack")
        self.refused(("gap", ROW1, "design", "unclear"), "what is missing is said in a sentence")
        self.assertEqual(self.stamps(), [])


class Cycled(Building):
    at = "cycled"


class TheAudit(Cycled):
    """The audit of a committed step, as the script that conducts runs it after the step's gate: the step committed with a line no test needs."""

    def setUp(self):
        super().setUp()
        self.lay({"till.py": TILL})
        self.ok("gate", "Renewing: her ticket renewed")
        self.head, self.machine.asked[:] = self.git("rev-parse", "HEAD"), []
        self.said = self.ok("audit", "1")

    def test_each_line_the_step_added_is_changed_in_a_copy_of_its_commit_and_what_no_test_noticed_is_a_finding_kept_in_the_builds_folder(self):
        record = self.audit()
        changes = record["changes"]
        self.assertEqual(sorted((each["path"], each["kind"], each["noticed"]) for each in changes.values()),
                         [("box.py", "number", True), ("box.py", "removed", True), ("box.py", "removed", True),
                          ("till.py", "number", False), ("till.py", "number", True), ("till.py", "removed", True), ("till.py", "string", True), ("till.py", "string", True),
                          ("till.py", "turned", True)])
        self.assertEqual({each["row"] for each in changes.values() if each["path"] == "box.py" or "SEASON" not in each["was"]}, {ROW1})
        season = self.change("SEASON")
        self.assertEqual(record["findings"], [{"id": season, "file": "till.py", "line": 2, "row": "",
                                               "change": "`SEASON = 2026          # used by nothing: written ahead of any test` becomes `SEASON = 2027          # used by nothing: written ahead of any test`"}])
        self.assertEqual((record["step"], record["commit"]), ("1", self.head))
        self.assertIn(f"- under no criterion (lines added outside any red to green): nothing fails when its code is broken (1 changes, none noticed)\n"
                      f"  - NOT NOTICED: {season} till.py:2 `SEASON = 2026", self.said)
        self.assertIn("1 changes no test noticed, each a finding, kept in building/slice-001/audit-1.json: judged with fresh eyes", self.said)

    def test_the_tests_of_a_lines_row_are_run_alone_first_and_all_the_tests_only_where_none_of_them_fails_on_it(self):
        price = self.audit()["changes"][self.change("PRICE")]
        self.assertEqual((price["noticed"], price["by"]), (True, AMOUNT), "the criterion's test passes on it, and its branch's test fails")
        alone = [each for each in self.runs() if each.endswith(CLEAN) and ("test_renew" in each or "test_amount" in each)]
        whole = [each for each in self.runs() if each == "uv run python -m unittest" + CLEAN]
        self.assertEqual((len(whole), self.audit()["runs"], len(alone), self.audit()["tie runs"]), (2, 1, 9, 9), "all the tests with nothing changed, then on the one change none of its row's tests notices")

    def test_nothing_of_the_project_is_changed_and_no_copy_is_left_behind(self):
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual((self.project / "till.py").read_text(encoding="utf-8"), TILL)
        self.assertEqual(self.git("worktree", "list").count("\n"), 1)
        self.assertFalse((self.made / "test-as-it-was").exists())
        self.assertTrue(all(each.endswith(CLEAN) for each in self.runs()), "every run is made in the copy")

    def test_run_again_it_makes_only_the_changes_not_yet_made(self):
        record = self.audit()
        said = self.ok("audit", "1")
        self.assertIn("9 small changes to the lines it added, 0 not yet made", said)
        self.assertIn(f"- {ROW1}: 8 changes, 8 noticed", said)
        self.assertIn(f"- {ROW2}: 0 changes, 0 noticed: it waits on a gap", said)
        self.assertEqual((self.audit()["runs"], self.audit()["tie runs"]), (record["runs"], record["tie runs"]))

    def test_an_id_stays_when_lines_above_are_added_or_deleted(self):
        before = set(self.audit()["changes"]) - {self.change("SEASON")}
        self.lay({"till.py": "import os\n\n\n" + TILL.replace(TILL.splitlines(keepends=True)[1], "")})
        read = start.load(self.folder)
        found, _left, _unknown = builder.changes(read, self.machine, self.register()["steps"]["1"]["base"], builder.tree(read, self.machine))
        self.assertEqual({each["id"] for each in found if each["was"] != "import os"}, before)
        self.assertEqual(next(each["line"] for each in found if each["was"] == "PRICE = 180"), 4)

    def test_a_step_not_committed_or_not_there_and_tests_that_fail_on_the_commit_are_refused(self):
        self.refused(("audit", "2"), "'2' is no step of this build: the audit is run on a committed step, by its number (1)")
        self.plan_drawn_again()
        self.ok("step", "2", ROW2)
        self.refused(("audit", "2"), "step 2 is not committed: the audit runs on a step's commit, once its gate has made it")
        self.machine.told = [("uv run python -m unittest", (1, "FAILED (failures=1)"))]
        (self.made / "audit-1.json").unlink()        # an audit with nothing left to make runs nothing
        self.refused(("audit", "1"), "the tests fail on the step's commit with nothing changed", "the step is not as its gate found it")
        self.assertEqual(self.git("worktree", "list").count("\n"), 1)

    def test_a_criterion_whose_changes_none_noticed_reads_as_held_by_nothing(self):
        said = io.StringIO()
        change = {"path": "a.py", "line": 1, "was": "x = 1", "becomes": "x = 2", "kind": "number", "row": ROW1, "noticed": False, "there": True, "resolved": None}
        record = {"step": "1", "runs": 2, "seconds": 1.0, "tie runs": 0, "tie seconds": 0.0, "changes": {"c1": change, "c2": {**change, "line": 2, "was": "y()", "becomes": None, "kind": "removed"}}}
        record["findings"] = builder.findings(record)
        code = builder.say_audit(start.load(self.folder), {}, {"rows": [ROW1]}, record, {"uv.lock": "the stack's"}, ["tmpl"], said)
        self.assertEqual(code, 0, "findings are no refusal")
        self.assertIn(f"- {ROW1}: nothing fails when its code is broken (2 changes, none noticed)", said.getvalue())
        self.assertIn("  - NOT NOTICED: c2 a.py:2 `y()` removed", said.getvalue())
        self.assertIn("- left alone, as no code: uv.lock (the stack's)", said.getvalue())
        self.assertIn("knows no comment mark for files ending tmpl", said.getvalue())


STORE_TS = """import type { Clock, Store } from './store.ts';
import { type Door, type Code as Key } from './door.ts';
import { makeDoor } from './door.ts';
export type { Clock } from './store.ts';

export interface Settings {
  clock: Clock;
  store: Store;
  limit?: number;
}

interface Wide
  extends Settings {
  wide: boolean;
}

export type Reply =
  | { kind: "open"; door: Door }
  | { kind: "shut" };

type Pair = [Key, number];
type Maker = (settings: Settings) => Door

export const LIMIT = 3;

export function open(settings: Settings): Reply {
  if (settings.limit === LIMIT) {
    return { kind: "shut" };
  }
  return { kind: "open", door: makeDoor(settings) };
}
"""


class TypesAlone(Cycled):
    """Lines of types alone, which no run can notice, are made no change of. Met on 2026-12-16: many of the owner's 143 findings were TypeScript's
    `import type` lines with their path emptied and an interface's members removed, which the compiler erases before anything runs."""

    def test_typescripts_type_imports_interfaces_and_aliases_are_types_alone_and_nothing_else_is(self):
        lines = builder.lines_in(STORE_TS)
        erased = {at + 1 for at in builder.types_only("src/store.ts", lines)}
        self.assertEqual(sorted(erased), [1, 2, 4, 6, 7, 8, 9, 10, 12, 13, 14, 15, 17, 18, 19, 21, 22], sorted(erased))
        self.assertEqual(builder.types_only("src/store.py", lines), set(), "another language: none")
        self.assertEqual(builder.types_only("src/store.d.ts", ["export declare const a: number;", "x"]), {0, 1}, "a file of declarations only")
        self.assertEqual(builder.types_only("src/a.ts", ["const type = 3;", "let kind: Type = make();", "type"]), set())

    def test_the_audit_leaves_them_alone_and_says_how_many(self):
        self.lay({"till.py": TILL, "src/store.ts": STORE_TS})
        self.ok("gate", "Renewing: her ticket renewed")
        said = self.ok("audit", "1")
        made = {each["line"] for each in self.audit()["changes"].values() if each["path"] == "src/store.ts"}
        self.assertEqual(made, {3, 24, 26, 27, 28, 30}, "the import of code, the constant and the function's lines; no line of types")
        self.assertEqual(self.audit()["types left alone"], 17)
        self.assertIn("- 17 lines left alone as types (TypeScript's type-only imports and exports, and its interface and type declarations)", said)
        self.assertIn("- 17 lines left alone as types, which no run can notice: the stack's type check holds them", said)


class TheAuditOfAPage(Cycled):
    def test_a_line_of_a_page_is_changed_like_any_code_and_a_file_of_settings_or_data_is_not(self):
        self.lay({"pages/renew.html": "<h1>Your renewal is recorded</h1>\n", "prices.json": "{\"a year\": 180}\n", "rates.yaml": "year: 180\n"})
        self.ok("gate", "Renewing: her ticket renewed")
        said = self.ok("audit", "1")
        h1 = self.change("<h1>")
        self.assertIn(f"NOT NOTICED: {h1} pages/renew.html:1 `<h1>Your renewal is recorded</h1>` removed", said)
        self.assertIn("- left alone, as no code: .kd/entries.json (a tool's), prices.json (settings or data), rates.yaml (settings or data)", said)
        self.assertEqual({each["path"] for each in self.audit()["changes"].values()}, {"box.py", "till.py", "pages/renew.html"})


class SideBySide(Cycled):
    """The audit with several workers, each change tried in a copy of its own, against the audit one change at a time: the same record. Met on
    2026-12-15, in the first build through the plugin on a real machine: the audit, one change at a time, took four and a half of a slice's five
    and a half hours. Here every command is the machine's own (no namespace on the machine the tests run on), handed to the audit as if kept apart:
    the made-up product starts nothing that listens, so its copies cannot meet."""

    def setUp(self):
        super().setUp()
        self.till = TILL + "\n\ndef thanks():\n    return \"Thank you.\" if PRICE > 100 else \"Thanks.\"\n"
        self.lay({"till.py": self.till})
        self.ok("gate", "Renewing: her ticket renewed")
        self.at_once = self.most_at_once = 0
        self.late = set()          # a change whose first whole run, beside others, is said to run past its time
        self.ran, self.counting, self.on_changes = [], threading.Lock(), 0
        self.meet = threading.Barrier(2, timeout=60)        # the first two runs on a change wait for each other: side by side whatever the machine's load

    def kept_apart(self, command, timeout, at, more=None):
        changed = (pathlib.Path(at) / "till.py").read_text(encoding="utf-8")
        with self.counting:
            self.ran.append((command, at))
            self.at_once += 1
            self.most_at_once = max(self.most_at_once, self.at_once)
            self.on_changes += changed != self.till
            first = changed != self.till and self.on_changes <= 2
        try:
            if first:
                self.meet.wait()
            for words in self.late:
                if words in changed and command.startswith("uv run python -m unittest") and words not in self.ran_late:
                    self.ran_late.add(words)
                    return 124, f"no answer after {timeout} seconds"
            return self.machine.shell(command, timeout=timeout, at=at)
        finally:
            with self.counting:
                self.at_once -= 1

    def both_ways(self, workers, late=()):
        """(the record one change at a time, the record with `workers`, what the second said), each from nothing."""
        self.late, self.ran_late = set(late), set()
        with mock.patch.dict(os.environ, {builder.WORKERS: "1"}):
            self.ok("audit", "1")
        alone = self.audit()
        (self.made / "audit-1.json").unlink()
        with mock.patch.dict(os.environ, {builder.WORKERS: str(workers)}), mock.patch.object(builder, "isolation", return_value=(self.kept_apart, "")):
            said = self.ok("audit", "1")
        return alone, self.audit(), said

    @staticmethod
    def timeless(record):
        """What a record says of each change and its findings. Kept apart, all the tests are each test file alone, side by side (`by` names the one
        that failed first, where the stack's command whole names none); and how many runs were begun side by side before the first failure ended
        depends on the machine's load: so not the counts, nor the seconds."""
        return {"changes": {name: {key: value for key, value in each.items() if key not in ("by", "files run", "worker seconds", "clock seconds")} for name, each in record["changes"].items()},
                "findings": record["findings"]}

    def test_the_record_is_the_same_whatever_the_number_of_workers_and_the_order_they_finish_in(self):
        alone, together, said = self.both_ways(4)
        self.assertIn("- 4 changes tried at a time, each copy of the commit in a network namespace of its own", said)
        self.assertIn("- where all the tests are run on a change, they are run as the 3 test files alone, side by side, each kept apart", said)
        self.assertGreater(self.most_at_once, 1, "the changes were tried side by side")
        self.assertEqual(len({at for _command, at in self.ran}), 4, "each worker in a copy of its own")
        self.assertEqual(json.dumps(self.timeless(together), indent=1), json.dumps(self.timeless(alone), indent=1))
        self.assertTrue(alone["findings"], "the made-up step has a line no test needs")
        self.assertEqual(self.git("worktree", "list").count("\n"), 1, "no copy is left behind")
        self.assertEqual(together["runs"], 0, "kept apart, the stack's command is never run whole on a change")
        first = {name: each["by"] for name, each in together["changes"].items()}
        (self.made / "audit-1.json").unlink()
        with mock.patch.dict(os.environ, {builder.WORKERS: "2"}), mock.patch.object(builder, "isolation", return_value=(self.kept_apart, "")):
            self.ok("audit", "1")
        self.assertEqual({name: each["by"] for name, each in self.audit()["changes"].items()}, first,
                         "the file that noticed a change is the first in order that fails on it, whatever ended first")

    def test_a_run_past_its_time_beside_others_is_run_again_alone_and_never_counted_as_noticed(self):
        alone, together, said = self.both_ways(3, late=["SEASON = 2027", "PRICE > 101"])
        self.assertEqual(json.dumps(self.timeless(together), indent=1), json.dumps(self.timeless(alone), indent=1))
        season = next(each for each in together["changes"].values() if each["was"].startswith("SEASON"))
        self.assertFalse(season["noticed"], "a time ran out under load: the change was run again alone, and no test notices it")
        self.assertEqual(len(self.ran_late), 2, "both changes ran past their time once, beside others")

    def test_a_stopped_audit_keeps_what_it_made_and_run_again_picks_up_where_it_was(self):
        with mock.patch.dict(os.environ, {builder.WORKERS: "1"}):
            self.ok("audit", "1")
        alone = self.audit()
        (self.made / "audit-1.json").unlink()
        slots, read = builder.Slots(3), start.load(self.folder)
        calls = []

        def stopping(command, timeout, at, more=None):
            calls.append(command)
            if len(calls) == 12:
                slots.stop.set()
            return self.kept_apart(command, timeout, at)
        said = io.StringIO()
        with mock.patch.object(builder, "isolation", return_value=(stopping, "")):
            self.assertEqual(builder.audit(read, self.machine, self.register(), "1", said, slots), 1)
        self.assertIn("The audit of step 1 was stopped:", said.getvalue())
        made = len(self.audit()["changes"])
        self.assertTrue(0 < made < len(alone["changes"]), made)
        with mock.patch.object(builder, "isolation", return_value=(self.kept_apart, "")), mock.patch.dict(os.environ, {builder.WORKERS: "3"}):
            said = self.ok("audit", "1")
        self.assertIn(f"{len(alone['changes'])} small changes to the lines it added, {len(alone['changes']) - made} not yet made", said)
        self.assertEqual(json.dumps(self.timeless(self.audit()), indent=1), json.dumps(self.timeless(alone), indent=1))

    def test_all_the_tests_with_nothing_changed_are_run_once_alone_however_many_workers(self):
        # Met in a real build (2026-12-17): the clean run made in every copy at once overloaded the machine (four suites, a browser each), a test ran past
        # its time, and every audit went one change at a time: about 73 minutes of runs where 10 were due.
        whole = []

        def counting(command, timeout, at, more=None):
            if command == "uv run python -m unittest":
                with self.counting:
                    whole.append(self.at_once)
            return self.kept_apart(command, timeout, at, more)
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(counting, "")):
            said = self.ok("audit", "1")
        self.assertEqual(whole, [0], "one run of all the tests, with nothing else running")
        self.assertIn("- 4 changes tried at a time", said)
        self.assertNotIn("ONE CHANGE AT A TIME", said)

    def test_a_clean_run_that_fails_once_is_run_again_and_two_that_fail_send_the_audit_one_change_at_a_time_with_the_reason(self):
        fails = [1]

        def flaky(command, timeout, at, more=None):
            if command == "uv run python -m unittest" and fails[0] > 0:
                fails[0] -= 1
                return 1, "FAIL: test_it (tests.test_renew.Renew)\nTimeoutError: test ran past its 5000 ms"
            return self.kept_apart(command, timeout, at, more)
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(flaky, "")):
            said = self.ok("audit", "1")
        self.assertNotIn("ONE CHANGE AT A TIME", said, "a first clean run that fails and a second that passes keeps the audit side by side")
        self.assertIn("- 4 changes tried at a time", said)
        (self.made / "audit-1.json").unlink()
        fails[0] = 2
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(flaky, "")):
            said = self.ok("audit", "1")
        self.assertTrue(said.startswith("ONE CHANGE AT A TIME, NOT 4 SIDE BY SIDE: commands cannot be kept apart here (the tests fail kept apart on the step's "
                                        "commit (TimeoutError: test ran past its 5000 ms))"), said[:300])

    def test_a_copy_whose_fastest_test_fails_alone_twice_is_left_out_loudly_and_the_findings_are_the_same(self):
        with mock.patch.dict(os.environ, {builder.WORKERS: "1"}):
            self.ok("audit", "1")
        alone = self.audit()
        (self.made / "audit-1.json").unlink()
        broken = []

        def one_copy_broken(command, timeout, at, more=None):
            first = self.ran[0][1] if self.ran else at          # the first run is all the tests, in the first copy
            if not broken and at != first:
                broken.append(at)                               # the first other copy run in is the broken one
            if broken and at == broken[0]:
                with self.counting:
                    self.ran.append((command, at))
                return 1, "ModuleNotFoundError: No module named 'till'"
            return self.kept_apart(command, timeout, at, more)
        with mock.patch.dict(os.environ, {builder.WORKERS: "3"}), mock.patch.object(builder, "isolation", return_value=(one_copy_broken, "")):
            said = self.ok("audit", "1")
        self.assertIn("- A COPY OF THE COMMIT IS LEFT OUT: ", said)
        self.assertIn("fails in it alone, twice (ModuleNotFoundError: No module named 'till'), where it passes in the first copy", said)
        self.assertIn("- 2 changes tried at a time, in the copies that pass", said)
        self.assertEqual(self.timeless(self.audit()), self.timeless(alone), "no change was made in the broken copy")
        self.assertEqual(len([command for command, at in self.ran if at == broken[0]]), 2, "its one file, twice, and nothing more")

    def test_where_commands_cannot_be_kept_apart_it_is_one_change_at_a_time_and_said_in_a_line(self):
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(None, "only Linux makes a network namespace")):
            said = self.ok("audit", "1")
        self.assertTrue(said.startswith("ONE CHANGE AT A TIME, NOT 4 SIDE BY SIDE: commands cannot be kept apart here (only Linux makes a network namespace), "
                                        "and two copies of the product at one address would meet"), said[:300])
        self.assertIn("- ONE CHANGE AT A TIME: commands could not be kept apart (only Linux makes a network namespace)", said, "and again at its end")
        self.assertEqual(self.audit()["one at a time"], "only Linux makes a network namespace")

    def test_where_the_tests_fail_kept_apart_on_the_commit_it_is_one_change_at_a_time_not_kept_apart(self):
        failing = lambda command, timeout, at, more=None: (1, "FAILED (errors=1): no way out of the namespace")   # noqa: E731
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(failing, "")):
            said = self.ok("audit", "1")
        self.assertTrue(said.startswith("ONE CHANGE AT A TIME, NOT 4 SIDE BY SIDE: commands cannot be kept apart here (the tests fail kept apart on the step's "
                                        "commit (FAILED (errors=1): no way out of the namespace))"), said[:300])
        self.assertTrue(self.audit()["findings"])

    def test_the_probe_says_why_a_machine_keeps_nothing_apart(self):
        apart = start._load("apart", HERE / "apart.py")
        if not sys.platform.startswith("linux"):
            self.assertEqual(apart.probe(), (False, f"only Linux makes a network namespace of its own for a command (this is {sys.platform})"))
        with mock.patch.object(apart.sys, "platform", "linux"), mock.patch.object(apart.shutil, "which", return_value=None):
            self.assertEqual(apart.probe(), (False, "`sudo` is not on this machine"))
        with mock.patch.object(apart.sys, "platform", "linux"), mock.patch.object(apart.shutil, "which", return_value="/usr/bin/x"), \
                mock.patch.object(apart, "run", return_value=(1, "sudo: a password is required\n")):
            can, why = apart.probe()
        self.assertEqual((can, why), (False, "a command could not be kept apart in a network namespace of its own (`sudo -n unshare -n`: sudo: a password is "
                                             "required, exit 1)"))

    def test_a_test_run_alone_on_a_change_is_given_the_time_all_the_tests_are_given_not_the_wait(self):
        # Met in a real build: a changed line that looped for ever cost `WAIT` (600 seconds) for each test tied to it in turn.
        measured, given, original_timed, original_vm = 100.0, [], builder.timed, self.machine.shell
        self.assertEqual(builder.on_a_change(measured), 410)

        def recording(command, timeout=1800, at=None):
            given.append((command, timeout))
            return original_vm(command, timeout=timeout, at=at)
        with mock.patch.dict(os.environ, {builder.WORKERS: "1"}), mock.patch.object(self.machine, "shell", side_effect=recording), \
                mock.patch.object(builder, "timed", lambda run, command, at, more=None: (*original_timed(run, command, at, more)[:2], measured)):
            self.ok("audit", "1")
        tied = [timeout for command, timeout in given if "test_renew" in command or "test_amount" in command]
        whole = [timeout for command, timeout in given if command == "uv run python -m unittest"]
        self.assertTrue(tied and len(whole) > 1, given)
        self.assertEqual(set(tied), {410}, "each tied test alone, on a change")
        self.assertEqual(set(whole[1:]), {410}, "all the tests together, on a change")
        self.assertNotEqual(builder.WAIT, 410)

    def test_the_number_of_workers_is_the_machines_processors_less_two_at_most_eight_or_as_its_name_says(self):
        for count, given, wanted in ((16, "", 8), (10, "", 8), (6, "", 4), (2, "", 1), (1, "", 1), (None, "", 1), (16, "3", 3), (16, "1", 1), (16, "0", 8), (16, "x", 8)):
            with mock.patch.object(builder.os, "cpu_count", return_value=count):
                self.assertEqual(builder.workers_wanted({builder.WORKERS: given} if given else {}), wanted, (count, given))
        slots = builder.Slots(8)
        slots.lend(True)
        self.assertEqual(slots.limit, 6, "three quarters while a builder session runs beside it")
        slots.lend(False)
        self.assertEqual(slots.limit, 8)
        self.assertEqual((builder.Slots(1).lend(True), builder.Slots(1).limit), (None, 1))


# A runner with line coverage, of the standard library alone, standing in for a stack's own (`vitest run FILE --coverage ...`): it runs one test file
# in its own process, traced, and writes an lcov report of every file of the project it ran (the lines Python can stop at, with how often each ran).
COVER = r"""import dis, os, sys, threading, types, unittest
test, out = sys.argv[1], sys.argv[2]
root = os.getcwd()
sys.path.insert(0, root)
ran = {}
def tracer(frame, event, arg):
    name = frame.f_code.co_filename
    if not name.startswith(root) or os.sep + "tests" + os.sep in name:
        return None
    ran.setdefault(name, set()).add(frame.f_lineno)
    return tracer
sys.settrace(tracer)
threading.settrace(tracer)
result = unittest.main(module=None, argv=["unittest", test], exit=False).result
sys.settrace(None)
def lines(code):
    found = {line for _start, line in dis.findlinestarts(code) if line}
    for each in code.co_consts:
        if isinstance(each, types.CodeType):
            found |= lines(each)
    return found
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "lcov.info"), "w") as handle:
    for name in sorted(ran):
        with open(name) as source:
            code = compile(source.read(), name, "exec")
        handle.write("TN:\nSF:" + name + "\n" + "".join("DA:%d,%d\n" % (line, line in ran[name]) for line in sorted(lines(code))) + "end_of_record\n")
sys.exit(0 if result.wasSuccessful() else 1)
"""
IN_PROCESS = "tests/test_recorded.py"
PAID = "tests/test_paid.py"
RECORDED = """# kd-holds: renew-and-pay / 1
import unittest

import till


class Recorded(unittest.TestCase):
    def test_her_renewal_is_recorded(self):
        self.assertIn("Your renewal is recorded.", till.answer("renew"))
"""
PAID_TEST = RECORDED.replace("kd-holds: renew-and-pay / 1", "kd-branch: renew-and-pay / 1: the amount she paid is said").replace("Recorded(", "Paid(").replace(
    '"Your renewal is recorded."', '"You paid 180."')
TILL_IN = """PRICE = 180


def answer(what):
    if what == "renew":
        return f"Your renewal is recorded. You paid {PRICE}."
    return "Nothing to say."


def thanks():
    return "Thank you." if PRICE > 100 else "Thanks."
"""
LOOSE = "LIMIT = 3\n"


class TheMap(Building):
    """The audit with a map of which test file runs which line (`test-one-covered`), made once on the step's commit: a change runs only the test files
    that ran its line, the fastest first, until one fails; a line no test ran is a finding with nothing run; a line the map does not hold is tried as
    before. Met in a real build (2026-12-16): every change ran the whole suite, 12 to 17 seconds a round, 663 rounds to go. Here the tests import the
    product's code, so the coverage of the test's own process sees it."""

    def setUp(self):
        super().setUp()
        self.cover = self.top / "cover.py"
        self.cover.write_text(COVER, encoding="utf-8")
        self.covered = f"uv run python {self.cover.as_posix()} {{file}} {{out}}"
        self.ok("step", "1", ROW1)
        self.lay({IN_PROCESS: RECORDED, PAID: PAID_TEST})
        self.ok("red", IN_PROCESS), self.ok("red", PAID)
        self.lay({"till.py": TILL_IN, "loose.py": LOOSE})
        self.ok("green", IN_PROCESS), self.ok("green", PAID)
        self.ok("gate", "Renewing: her renewal recorded")

    def audited(self, covered=None):
        if covered is not False:
            self.assertEqual(self.go("set", "test-one-covered", covered or self.covered)[0], 0)
        self.machine.asked[:] = []
        return self.ok("audit", "1")

    def tried(self, words):
        return self.audit()["changes"][self.change(words)]

    def test_a_change_runs_only_the_test_files_that_ran_its_line_and_one_no_test_ran_is_counted_apart_with_nothing_run(self):
        said = self.audited()
        self.assertIn("- a map of which test file runs which line, made on the commit in ", said)
        self.assertIn(" seconds: 3 test files run alone by `test-one-covered`, one after another; 1 files of the project run by them", said)
        price = self.tried("PRICE = 180")
        self.assertEqual((price["tried"], price["noticed"]), ("covered by 2", True), "a line both tests ran: the first of them that fails noticed it")
        self.assertIn(price["by"], (IN_PROCESS, PAID))
        self.assertEqual(price["row"], ROW1)
        # A line no test runs is no longer tried, nor a finding: no unit test runs it, and it is counted apart (the owner, 2026-12-17). It was a finding
        # with nothing run, and a file no test loads was tried by all the tests.
        apart = self.audit()[builder.NO_UNIT]
        places = {(each["path"], each["line"]) for each in apart.values()}
        self.assertEqual(places, {("till.py", 7), ("till.py", 11), ("loose.py", 1)}, "`Nothing to say` and `thanks`'s body, run by no test; a file no test loads")
        self.assertFalse(set(apart) & set(self.audit()["changes"]), "nothing counted apart is tried")
        self.assertFalse(set(apart) & {each["id"] for each in self.audit()["findings"]}, "nor a finding")
        whole = [each for each in self.runs() if each == "uv run python -m unittest" + CLEAN]
        self.assertEqual(len(whole), 1, "all the tests with nothing changed, and none on a change")
        self.assertEqual(self.tried("def thanks():")["tried"], "covered by the file, 2", "a line taken out may stop the module loading: every test of the file")
        self.assertIn("- how each change was tried: 4 by the test files that ran its line, 0 by those that ran the statement before it and then the rest of its "
                      "file's, 2 by every test file that ran its file, and 0 with no map", said)
        self.assertIn(f"- no unit test runs 3 lines of the step ({len(apart)} changes): not tried, and no finding; by file, loose.py (1), till.py (2)", said)
        self.assertEqual(self.git("status", "--porcelain"), "M .kd/entries.json", "nothing of the project changed but the entry the scripts draw")

    def test_the_test_files_are_run_the_fastest_first_and_a_line_no_report_names_is_tried_by_the_statement_before_it_then_its_file(self):
        # The shapes of a real report (vitest's v8 provider, 2026-12-16): `src/door.ts` names lines 10, 12, 15, 27, 28 and 31, and not its imports (2 to 8)
        # nor the lines 16 to 19 of the statement at 15 (an object literal under `return new Response(body, {`); `src/codes.ts` names 4, 8, 9, 14 and 18,
        # and not 7, 13 and 17, its functions' declaration lines. 23 of 41 changes measured there were not in the map, and ran all the tests.
        def report(door, codes):
            return (f"SF:{project}/src/door.ts\n" + "".join(f"DA:{line},{hits}\n" for line, hits in zip((10, 12, 15, 27, 28, 31), door)) + "end_of_record\n"
                    f"SF:{project}/src/codes.ts\n" + "".join(f"DA:{line},{hits}\n" for line, hits in zip((4, 8, 9, 14, 18), codes)) + "end_of_record\n")
        project = "/work/copy"
        reported = {"tests/door.test.ts": builder.lcov(report((1, 1, 1, 1, 0, 0), (1, 0, 0, 0, 0)), project),
                    "tests/codes.test.ts": builder.lcov(report((1, 0, 0, 0, 0, 0), (1, 1, 1, 1, 0)), project),
                    "tests/settings.test.ts": builder.lcov(report((0,) * 6, (0,) * 5), project)}
        found = builder.map_of(reported, {"tests/door.test.ts": 2.5, "tests/codes.test.ts": 0.4, "tests/settings.test.ts": 0.1},
                               {test: f"run {test}" for test in reported}, {})
        tried = lambda path, line, was="x = 1;", kind="number": (lambda how, tests: (how, [test for test, _line in tests or []]))(   # noqa: E731
            *builder.covered_by(found, {"path": path, "line": line, "was": was, "kind": kind}))
        door, codes = "tests/door.test.ts", "tests/codes.test.ts"
        self.assertEqual(tried("src/door.ts", 10), ("covered by 2", [codes, door]), "a line named: the tests that ran it, the fastest first")
        self.assertEqual(tried("src/door.ts", 15), ("covered by 1", [door]))
        self.assertEqual(tried("src/door.ts", 28), ("run by none", []), "a line named and run by no test: nothing is run")
        self.assertEqual(tried("src/door.ts", 17, "status: 200,"), ("covered by 1, by the statement before", [door, codes]),
                         "a line of the statement at 15: that statement's tests first, then every other test that ran the file")
        self.assertEqual(tried("src/door.ts", 3, 'import { codes } from "./codes";', "string"), ("covered by the file, 2", [codes, door]),
                         "an import: every test that ran any line of the file")
        self.assertEqual(tried("src/door.ts", 2, "const x = 1;"), ("covered by the file, 2", [codes, door]), "no line named before it: the file")
        self.assertEqual(tried("src/codes.ts", 13, "export function check(code: string, limit = 3) {"), ("covered by 1, by the statement before", [codes, door]),
                         "a function's declaration line: the tests of the statement before it (line 9), then the rest of the file's")
        self.assertEqual(tried("src/codes.ts", 17, "export function last(code: string, n = 1) {"), ("covered by 1, by the statement before", [codes, door]))
        self.assertEqual(tried("src/door.ts", 30, "headers: {},"), ("covered by 0, by the statement before", [codes, door]),
                         "the statement before it (28) ran in no test: every test that ran the file")
        self.assertEqual(tried("src/door.ts", 31, "return codes.at(-1);", "removed"), ("covered by the file, 2", [codes, door]),
                         "a line taken out may stop the module loading: every test that ran the file, even where no test ran the line")
        self.assertEqual(tried("src/view.ts", 1), ("not in the map", []), "a file in no report")
        found["by file"].pop("src/codes.ts"), found["loaded"].discard("src/codes.ts")
        self.assertEqual(tried("src/codes.ts", 4), ("not in the map", []), "a file no test ran any line of, as code served to a browser")
        for line in ('import x from "y";', "from till import answer", "export * from './codes';", "export { a, b } from './c';", "const fs = require('fs');",
                     "  import os"):
            self.assertTrue(builder.IMPORT.match(line), line)
        for line in ("const imported = 1;", "exports.a = 1;", "return fromage;"):
            self.assertFalse(builder.IMPORT.match(line), line)

    def test_the_files_that_noticed_earlier_changes_of_a_source_file_are_tried_first_one_at_a_time(self):
        # Measured on the owner's step 1 (2026-12-16): most lines are run by 8 to 18 test files, and the fastest first were small tests that run a line
        # and rarely notice a change to it: about 70 seconds of worker time a change.
        slots, ran = builder.Slots(4), []
        slots.take()

        def run(line, timeout, at, more=None):
            ran.append(line)
            return (1 if line == "slow" else 0), line
        trial = builder.Trial(run=run, slots=slots, clean=0.0, noticers={"src/door.ts": {"SLOW": 3, "MID": 1}, "src/codes.ts": {"X": 9}})
        tests = [("FAST", "fast"), ("MID", "mid"), ("SLOW", "slow"), ("OTHER", "other")]
        self.assertEqual(builder.likely_first(trial, "src/door.ts", tests), ([("SLOW", "slow"), ("MID", "mid"), ("FAST", "fast"), ("OTHER", "other")], 2))
        self.assertEqual(builder.likely_first(trial, "src/view.ts", tests), (tests, 0), "a file no change of which was noticed yet: the fastest first")
        counts = {"tie runs": 0, "tie seconds": 0.0}
        with tempfile.TemporaryDirectory() as folder:
            there = {"project": pathlib.Path(folder), "made": pathlib.Path(folder)}
            self.assertEqual(builder.first_failing(trial, there, *builder.likely_first(trial, "src/door.ts", tests), counts, True), ("SLOW", False))
        self.assertEqual((ran, counts["tie runs"]), (["slow"], 1), "a change the usual file notices costs one run")
        builder.noticed_by(trial, {"path": "src/view.ts", "noticed": True, "by": "OTHER"})
        builder.noticed_by(trial, {"path": "src/view.ts", "noticed": False, "by": ""})
        self.assertEqual(trial.noticers["src/view.ts"], {"OTHER": 1})

    def test_each_change_says_how_many_files_it_ran_and_its_worker_seconds_and_a_resumed_audit_keeps_who_noticed(self):
        said = self.audited()
        price = self.tried("PRICE = 180")
        self.assertGreaterEqual(price["files run"], 1)
        self.assertIsInstance(price["worker seconds"], float)
        self.assertIn(("till.py", 7), [(each["path"], each["line"]) for each in self.audit()[builder.NO_UNIT].values()], "run by none: counted apart, and nothing run")
        self.assertIn("- files run a change, on average: ", said)
        record = self.audit()
        noticed = {each["by"] for each in record["changes"].values() if each["path"] == "till.py" and each["noticed"] and each["by"]}
        record["changes"] = {name: each for name, each in record["changes"].items() if each["noticed"]}
        (self.made / "audit-1.json").write_text(json.dumps(record), encoding="utf-8")
        seen = []
        original = builder.likely_first
        with mock.patch.object(builder, "likely_first", lambda trial, path, tests: (seen.append(dict(trial.noticers.get(path) or {})), original(trial, path, tests))[1]):
            self.audited()
        self.assertTrue(any(seen) and all(set(each) >= noticed for each in seen if each), "who noticed is read back from the record kept")

    def test_where_a_files_run_with_coverage_fails_or_writes_no_lcov_or_the_entry_is_not_set_every_change_is_tried_as_before_said_in_a_line(self):
        said = self.audited(False)
        self.assertIn("- no map of which test runs which line: the register has no `test-one-covered`", said)
        self.assertEqual({each["tried"] for each in self.audit()["changes"].values()}, {"no map"})
        (self.made / "audit-1.json").unlink()
        self.machine.told = [(self.cover.as_posix(), (1, "FAILED (failures=1)"))]
        said = self.audited()
        self.assertIn("- no map of which test runs which line: tests/test_paid.py, run alone with `test-one-covered`, failed (FAILED (failures=1)). Each change is "
                      "tried as before", said)
        (self.made / "audit-1.json").unlink()
        self.machine.told = [(self.cover.as_posix(), (0, "OK"))]
        said = self.audited()
        self.assertIn("- no map of which test runs which line: tests/test_paid.py, run alone with `test-one-covered`, wrote no lcov in its folder", said)
        self.assertEqual({each["tried"] for each in self.audit()["changes"].values()}, {"no map"})
        (self.made / "audit-1.json").unlink()
        self.machine.told = []
        said = self.audited("uv run python -m unittest {file}")
        self.assertIn("is not the stack's own test command (`uv run python -m unittest`) with {file} where the file goes and {out} where the lcov is written", said)

    def test_an_audit_part_done_before_the_map_is_picked_up_where_it_was(self):
        self.audited(False)
        record = self.audit()
        record["changes"] = dict(list(record["changes"].items())[:4])
        (self.made / "audit-1.json").write_text(json.dumps(record), encoding="utf-8")
        said = self.audited()
        whole = len(self.audit()["changes"]) + len(self.audit()[builder.NO_UNIT])
        self.assertIn(f"{whole} small changes to the lines it added, {whole - 4} not yet made", said)
        self.assertEqual([each["tried"] for each in list(self.audit()["changes"].values())[:4]], ["no map"] * 4, "a change kept is not tried again")
        self.assertNotIn("no map", [each["tried"] for each in list(self.audit()["changes"].values())[4:]])

    def test_side_by_side_the_map_and_the_changes_give_the_same_record_and_each_run_has_a_temporary_folder_of_its_own(self):
        self.audited()
        alone = self.audit()
        (self.made / "audit-1.json").unlink()
        handed = []

        def kept_apart(command, timeout, at, more=None):
            handed.append((command, (more or {}).get("TMPDIR")))
            return self.machine.shell(command, timeout=timeout, at=at)
        with mock.patch.dict(os.environ, {builder.WORKERS: "3"}), mock.patch.object(builder, "isolation", return_value=(kept_apart, "")):
            said = self.ok("audit", "1")
        self.assertIn("3 test files run alone by `test-one-covered`, side by side, each kept apart", said)
        self.assertEqual(SideBySide.timeless(self.audit()), SideBySide.timeless(alone))
        mapped = [folder for command, folder in handed if self.cover.as_posix() in command]
        self.assertEqual(len(mapped), 3)
        self.assertEqual(len(set(mapped)), 3, "each run of the map has a temporary folder of its own")
        self.assertTrue(all(folder and self.project.as_posix() not in folder for folder in mapped), "outside the project")


class TheAuditsClock(Building):
    """The audit's changes cost what their runs cost, shared among its workers: the clock of N changes with W workers near the runs added up over W.
    Measured on the owner's step 1 (2026-12-16): 79 changes took about 11 seconds each by the clock with four workers, against 7 seconds of runs each.
    Here every test file sleeps a fixed time and runs every line of the product, so each change not noticed runs every file."""

    def test_the_changes_take_their_runs_over_the_workers_and_the_minutes_are_said(self):
        cover = self.top / "cover.py"
        cover.write_text(COVER, encoding="utf-8")
        self.ok("step", "1", ROW1)
        extras = "".join(f"\n\ndef extra_{n}(x):\n    if x > {n}:\n        return x + {n}\n    return \"nothing {n}\"\n" for n in range(4))
        calls = "".join(f"        till.extra_{n}(10)\n        till.extra_{n}(0)\n" for n in range(4))
        tests = {f"tests/test_slow_{index}.py": (f"# {'kd-holds: ' + ROW1 if index == 0 else 'kd-branch: ' + ROW1 + ': case ' + str(index)}\nimport time\nimport unittest\n\n"
                                                f"import till\n\n\nclass Slow{index}(unittest.TestCase):\n    def test_it(self):\n        time.sleep(0.3)\n"
                                                f"        self.assertIn(\"You paid 180\", till.answer(\"renew\"))\n{calls}") for index in range(3)}
        self.lay(tests)
        for path in tests:
            self.ok("red", path)
        self.lay({"till.py": TILL_IN + extras})
        for path in tests:
            self.ok("green", path)
        self.ok("gate", "Renewing: slow tests")
        self.assertEqual(self.go("set", "test-one-covered", f"uv run python {cover.as_posix()} {{file}} {{out}}")[0], 0)
        at_once, most, counting = [0], [0], threading.Lock()

        def kept_apart(command, timeout, at, more=None):
            with counting:
                at_once[0] += 1
                most[0] = max(most[0], at_once[0])
            try:
                return self.machine.shell(command, timeout=timeout, at=at)
            finally:
                with counting:
                    at_once[0] -= 1
        with mock.patch.dict(os.environ, {builder.WORKERS: "4"}), mock.patch.object(builder, "isolation", return_value=(kept_apart, "")):
            said = self.ok("audit", "1")
        clock, runs = (float(each) for each in re.search(r"changes made now ([\d.]+) s by the clock, ([\d.]+) s of runs added up \(4 at a time\)", said).groups())
        self.assertGreater(runs, 8, said)
        self.assertLess(clock, runs / 4 * 1.5 + 2, f"the changes took {clock} s by the clock for {runs} s of runs on four workers")
        self.assertEqual(most[0], 4, "four runs at once, and never more than the workers")
        self.assertIn("- where the minutes went: the copies laid and installed ", said)


class TheMapOfAChildProcess(Cycled):
    def test_a_file_no_test_runs_in_its_own_process_is_not_in_the_map_and_is_counted_apart(self):
        # The made-up tests run the product in a process of their own (`box.py`): coverage of the test's process never sees it run, as code served to a
        # browser. Its lines are not in the map: no unit test runs them, as far as the map sees, and they are counted apart, not tried (the owner,
        # 2026-12-17). Until then they were tried as before the map.
        cover = self.top / "cover.py"
        cover.write_text(COVER, encoding="utf-8")
        self.assertEqual(self.go("set", "test-one-covered", f"uv run python {cover.as_posix()} {{file}} {{out}}")[0], 0)
        self.lay({"till.py": TILL})
        self.ok("gate", "Renewing: her ticket renewed")
        said = self.ok("audit", "1")
        self.assertEqual((self.audit()["changes"], self.audit()["findings"], len(self.audit()[builder.NO_UNIT])), ({}, [], 9), said)
        self.assertIn("; 0 files of the project run by them", said)
        self.assertIn("- no unit test runs 8 lines of the step (9 changes): not tried, and no finding; by file, box.py (3), till.py (5)", said)


PAGE_TEST, DRIVING = "tests/test_page.py", "tests/driving.py"
DRIVING_HELPER = '''"""What a test through the running product needs: where the build's register says the product answers."""
import json
import pathlib


def address():
    return json.loads(pathlib.Path(".kd/entries.json").read_text(encoding="utf-8"))["entries"]["address"]["value"]
'''
PAGE = '''# kd-holds: renew-and-pay / 1
import unittest

import till
from tests import driving


class Page(unittest.TestCase):
    def test_she_is_thanked(self):
        self.assertTrue(callable(driving.address))
        self.assertEqual(till.thanks(), "Thank you.")
'''


class UnitTestsOnly(Building):
    """The audit runs unit tests only (the owner, 2026-12-17: "mutation test inside the slice should be unit tests only"). Met in the owner's real
    build: the browser test files were among those the map ran on a change, in every copy at once; the machine's load reached 22 on 10 processors and a
    builder's gate waited behind an audit. Here a test that loads a helper of the tests reading the register's `address` from the entries is an
    integration test, and the one line it alone runs, `thanks`'s body, is counted apart and never tried."""
    audited, tried = TheMap.audited, TheMap.tried

    def setUp(self):
        Building.setUp(self)
        self.cover = self.top / "cover.py"
        self.cover.write_text(COVER, encoding="utf-8")
        self.covered = f"uv run python {self.cover.as_posix()} {{file}} {{out}}"
        self.ok("step", "1", ROW1)
        self.lay({IN_PROCESS: RECORDED, PAID: PAID_TEST, PAGE_TEST: PAGE, DRIVING: DRIVING_HELPER})
        self.ok("red", IN_PROCESS), self.ok("red", PAID), self.ok("red", PAGE_TEST)
        self.lay({"till.py": TILL_IN, "loose.py": LOOSE})
        self.ok("green", IN_PROCESS), self.ok("green", PAID), self.ok("green", PAGE_TEST)
        self.ok("gate", "Renewing: her renewal recorded")

    def test_a_step_with_integration_and_unit_tests_is_audited_with_its_unit_tests_alone(self):
        said = self.audited()
        record, ran = self.audit(), self.runs()
        self.assertEqual(record["integration tests"], {PAGE_TEST: f"it uses {DRIVING}, which drives the running product"})
        self.assertFalse([each for each in ran if "test_page" in each], "no run of the audit's is an integration test's: " + "\n".join(ran))
        self.assertNotIn("uv run python -m unittest" + CLEAN, ran, "the clean run is the unit test files, each alone, and never the stack's command whole")
        self.assertIn(f"uv run python -m unittest {IN_PROCESS}" + CLEAN, ran)
        self.assertIn("- 1 test files drive the running product and are run by no change (integration tests, run by each step's gate and, once the slice is "
                      "done, on a clean copy before it is delivered); 3 unit test files", said)
        self.assertIn(" seconds: 3 unit test files run alone by `test-one-covered`, one after another", said)
        self.assertIn("- where all the tests are run on a change, they are the 3 unit test files alone, the fastest first, one after another", said)
        self.assertIn(f"- 1 integration tests, run by no change: {PAGE_TEST} (it uses {DRIVING}, which drives the running product)", said)

    def test_a_line_only_an_integration_test_runs_is_counted_apart_and_never_tried(self):
        said = self.audited()
        record = self.audit()
        thanks = {name for name, each in record[builder.NO_UNIT].items() if each["path"] == "till.py" and each["line"] == 11}
        self.assertTrue(thanks, record[builder.NO_UNIT])
        self.assertFalse(thanks & set(record["changes"]), "a change counted apart is not tried")
        self.assertFalse([each for each in record["findings"] if each["line"] == 11 or each["file"] == "loose.py"], "and is no finding")
        loose = [each for each in record[builder.NO_UNIT].values() if each["path"] == "loose.py"]
        self.assertEqual(len(loose), 1, "a file no unit test loads: no unit test runs it")
        places = {(each["path"], each["line"]) for each in record[builder.NO_UNIT].values()}
        self.assertIn(f"- no unit test runs {len(places)} lines of the step ({len(record[builder.NO_UNIT])} changes): not tried, and no finding; by file, "
                      f"loose.py (1), till.py ({len(places) - 1})", said)
        self.assertIn(f"more not tried, as no unit test runs their lines", said)
        price = self.tried("PRICE = 180")
        self.assertEqual((price["tried"], price["noticed"]), ("covered by 2", True), "a line a unit test runs is tried as before")
        self.assertEqual(self.ok("audit", "1").count("0 not yet made"), 1, "run again, nothing is made again and nothing is run")

    def test_where_every_test_but_the_trivial_one_drives_the_product_nothing_of_the_step_is_tried(self):
        for path in (IN_PROCESS, PAID):
            self.lay({path: (self.project / path).read_text(encoding="utf-8").replace("import till\n", "import till\nfrom tests import driving\n")})
        self.git("add", "-A"), self.git("commit", "-q", "-m", "Every test through the product")
        kept = self.register()
        kept["steps"]["1"]["commit"] = self.git("rev-parse", "HEAD")
        self.keep(kept)
        said = self.audited()
        record = self.audit()
        self.assertEqual(sorted(record["integration tests"]), sorted([PAID, PAGE_TEST, IN_PROCESS]))
        self.assertEqual((record["changes"], record["findings"]), ({}, []))
        self.assertTrue(record[builder.NO_UNIT])
        self.assertEqual([each for each in self.runs() if "tests/" in each and TRIVIAL not in each], [], "only step 0's trivial test, a unit test, is run")
        self.assertIn("Every change tried is noticed or resolved.", said)

    def test_the_gate_refuses_a_branchs_test_the_step_adds_that_goes_through_the_product_and_never_one_committed_before(self):
        # The build's method (the owner, 2026-12-17): the row's own test goes through the product, the outer loop; beneath it, a branch's tests import
        # the code, the inner loop, and only they are mutated.
        branch = "tests/test_thanks_page.py"
        self.lay({branch: PAGE.replace("# kd-holds: renew-and-pay / 1", "# kd-branch: renew-and-pay / 1: she is thanked on the page")})
        read = start.load(self.folder)
        now = builder.tree(read, self.machine)
        wrong, _said = builder.gate_inner(read, self.machine, self.register(), "2", {}, {branch: "A"}, now)
        self.assertEqual(wrong, [f"{branch} is a test of a branch of {ROW1}, and it goes through the running product (it uses {DRIVING}, which drives the "
                                 "running product): a branch's test imports the code it checks and calls it directly, with what it needs made in the test (a "
                                 "fake of an outside system where one is faked), and the product as a whole is left to the row's own test, marked "
                                 f"`kd-holds: {ROW1}`"])
        self.assertEqual(builder.gate_inner(read, self.machine, self.register(), "2", {}, {branch: "M"}, now)[0], [], "a test an earlier step committed is left alone")
        self.lay({branch: PAGE.replace("# kd-holds: renew-and-pay / 1", "# kd-branch: renew-and-pay / 1: she is thanked").replace("from tests import driving\n", "")
                  .replace("        self.assertTrue(callable(driving.address))\n", "")})
        self.assertEqual(builder.gate_inner(read, self.machine, self.register(), "2", {}, {branch: "A"}, builder.tree(read, self.machine))[0], [],
                         "a branch's test that imports the code")
        self.assertIn(builder.gate_inner, builder.CHECKS)

    def test_which_test_drives_the_running_product_is_read_as_text_in_any_language(self):
        # The shape of the owner's real build (2026-12-17), made up here: no browser library, and the tests start the product through helpers. One
        # serves the product it makes with the server the start file uses; one spawns the start file; one builds on the first. Many unit tests load
        # the same helpers for a constant or a list. The first rule, by the driver's name and the entries alone, found none of 72 such tests.
        files = {
            "local/serve.ts": "import { listen } from './listen.ts';\nimport { makeShop } from '../src/make.ts';\nimport { said } from '../src/words.ts';\n"
                              "listen(() => makeShop(), 8600);\n",
            "local/listen.ts": "import { createServer } from 'node:http';\nexport function listen(answer, port) {\n  return createServer(answer).listen(port);\n}\n",
            "src/make.ts": "import { door } from './door.ts';\nimport { said } from './words.ts';\nexport function makeShop() {\n  return door;\n}\n",
            "src/door.ts": "import { said } from './words.ts';\nexport const door = () => said;\n",
            "src/words.ts": "export const said = 'Open';\n",
            "src/pay.ts": "export function pay() {\n  return 1;\n}\n",
            "tests/serve-it.ts": "import { listen } from '../local/listen.ts';\nimport { makeShop } from '../src/make.ts';\nexport const HOUR = 3600;\n"
                                "export async function startShop() {\n  return listen(() => makeShop(), 0);\n}\nexport function shown(page) {\n  return page;\n}\n",
            "tests/spawned.ts": "import { spawn } from 'node:child_process';\nexport const madeUp = { PORT: '0' };\nexport function startChild() {\n"
                                "  return spawn(process.execPath, ['local/serve.ts']);\n}\n",
            "tests/bank.ts": "import { startShop, type Shop } from './serve-it.ts';\nexport const NAMES = ['a'];\nexport async function startBank() {\n"
                             "  return await startShop();\n}\n",
            "tests/agents.ts": "import { shown } from './serve-it.ts';\nexport const AGENTS = { phone: 'x' };\nexport function headings(page) {\n  return shown(page);\n}\n",
            "tests/r1.test.ts": "// kd-holds: R1\nimport { startBank } from './bank.ts';\ntest('it', async () => {\n  await startBank();\n});\n",
            "tests/r2.test.ts": "// kd-holds: R2\nimport { startChild, madeUp } from './spawned.ts';\ntest('it', () => {\n  startChild();\n});\n",
            "tests/r3.test.ts": "// kd-holds: R3\nimport { createServer } from 'node:http';\nimport { makeShop } from '../src/make.ts';\n"
                                "test('it', () => {\n  createServer(makeShop()).listen(0);\n});\n",
            "tests/whole.test.ts": "// kd-holds: R4\nimport * as bank from './bank.ts';\ntest('it', () => bank.startBank());\n",
            "tests/e2e/pay.spec.ts": "import { chromium } from 'playwright';\n",
            "tests/settings.test.ts": "// kd-branch: R1: a setting\nimport { madeUp } from './spawned.ts';\nimport { said } from '../src/words.ts';\n",
            "tests/agent-name.test.ts": "// kd-branch: R1: a name\nimport { AGENTS } from './agents.ts';\nimport { HOUR } from './serve-it.ts';\n",
            # the product made whole in the test's own process and answering a request, no port: through the whole product, the outer loop's
            "tests/made.test.ts": "// kd-branch: R1: made of its parts\nimport { makeShop } from '../src/make.ts';\ntest('it', () => makeShop()('x'));\n",
            "tests/fake.test.ts": "// kd-branch: R1: the provider\nimport { createServer } from 'node:http';\nimport { pay } from '../src/pay.ts';\n"
                                  "test('it', () => {\n  createServer(() => {}).listen(0);\n  pay();\n});\n",
            "tests/typed.test.ts": "// kd-branch: R1: types\nimport type { startShop } from './serve-it.ts';\nimport {\n  door,\n} from '../src/door.ts';\n",
            "tests/address.test.ts": "// kd-branch: R1: an address\nexpect(own('http://127.0.0.1:8600/')).toBe(true);\n",
            # Python: the register's helper, a helper that reads the entries, loaded by name and relatively, and a test with a fake of its own
            "tests/drive.py": "import urllib.request\n",
            "tests/support.py": "import json\nfrom tests import drive\nENTRIES = '.kd/entries.json'\ndef said():\n    return json.load(open(ENTRIES))['entries']['address']\n",
            "tests/test_her_link.py": "import unittest\n\nfrom tests import support\n",
            "tests/test_relative.py": "from .support import said\n\nADDRESS = said()\n",
            "tests/test_page.py": "from tests.drive import Person\n\nPerson().opens('/')\n",
            "tests/test_fake.py": "import http.server\nimport unittest\n\nimport till\nfrom tests.fake_pay import FakePay\n",
            "tests/fake_pay.py": "import http.server\nclass FakePay:\n    pass\n",
        }
        with tempfile.TemporaryDirectory() as folder:
            project = pathlib.Path(folder)
            for path, text in files.items():
                (project / path).parent.mkdir(parents=True, exist_ok=True)
                (project / path).write_text(text, encoding="utf-8")

            class Listing:
                def git(self, *words):
                    return 0, "\0".join(files)
            there = {"project": project, "planning": project / "planning"}
            kept = {"helper": {"laid": ["tests/drive.py"]}, "entries": {"start": {"value": "node local/serve.ts"}, "address": {"value": "http://127.0.0.1:8600"}}}
            self.assertEqual(builder.wiring(there, kept, [path for path in files if not builder.among_tests(path)]),
                             ("local/serve.ts", {"local/listen.ts": True, "src/make.ts": False}), "the start file's own wiring, not its words")
            found = builder.integration_tests(there, Listing(), kept, there, "HEAD", [path for path in files if builder.named_test(path)])
        self.assertEqual(found, {
            "tests/r1.test.ts": "it uses tests/bank.ts's `startBank`, which starts the product",
            "tests/r2.test.ts": "it uses tests/spawned.ts's `startChild`, which starts the product",
            "tests/r3.test.ts": "it uses src/make.ts, which local/serve.ts makes the product whole with",
            "tests/made.test.ts": "it uses src/make.ts, which local/serve.ts makes the product whole with",
            "tests/whole.test.ts": "it uses tests/bank.ts's `startBank`, which starts the product",
            "tests/e2e/pay.spec.ts": "it names playwright, which drives a browser",
            "tests/test_her_link.py": "it uses tests/support.py, which drives the running product",
            "tests/test_relative.py": "it uses tests/support.py, which drives the running product",
            "tests/test_page.py": "it uses tests/drive.py, which drives the running product"})
        self.assertEqual(builder.start_file(there, {"entries": {"start": {"value": "uv run python -m playhouse"}}}, {"playhouse/__main__.py"}), "playhouse/__main__.py")

    def test_a_part_the_serving_module_alone_loads_is_no_making_of_the_whole_and_its_direct_test_a_unit_test(self):
        # Met in the four arms' first pass (2026-12-19), made up here: the server loads its pages, routes and news, each loaded by it alone, and none of
        # them makes the product whole; their direct tests were read as integration tests.
        files = {"src/server.js": "import http from 'node:http';\nimport { firstPage } from './pages.js';\nimport { respond } from './routes.js';\n"
                                  "import { news } from './news.js';\nimport { open } from './records.js';\nhttp.createServer(respond).listen(8600);\n",
                 "src/pages.js": "import { open } from './records.js';\nexport function firstPage() {\n  return open();\n}\n",
                 "src/routes.js": "import { firstPage } from './pages.js';\nexport function respond() {\n  return firstPage();\n}\n",
                 "src/news.js": "export function news() {\n  return 1;\n}\n",
                 "src/records.js": "export function open() {\n  return [];\n}\n",
                 "tests/pages.test.js": "import { firstPage } from '../src/pages.js';\ntest('a page', () => firstPage());\n",
                 "tests/news.test.js": "import { news } from '../src/news.js';\ntest('news', () => news());\n",
                 "tests/whole.test.js": "import { spawn } from 'node:child_process';\ntest('it answers', () => spawn('node', ['src/server.js']));\n"}
        with tempfile.TemporaryDirectory() as folder:
            project = pathlib.Path(folder)
            for path, text in files.items():
                (project / path).parent.mkdir(parents=True, exist_ok=True)
                (project / path).write_text(text, encoding="utf-8")

            class Listing:
                def git(self, *words):
                    return 0, "\0".join(files)
            there = {"project": project, "planning": project / "planning"}
            kept = {"entries": {"start": {"value": "node src/server.js"}}}
            self.assertEqual(builder.wiring(there, kept, [path for path in files if not builder.among_tests(path)]), ("src/server.js", {}),
                             "the pages, the routes and the news are parts, though the server alone loads them")
            found = builder.integration_tests(there, Listing(), kept, there, "HEAD", [path for path in files if builder.named_test(path)])
        self.assertEqual(found, {"tests/whole.test.js": "it starts src/server.js, the file the register's `start` runs"})

    def test_a_test_that_opens_a_port_on_the_products_server_and_talks_to_it_is_an_integration_test_whatever_starts_it(self):
        # Met in the four arms' pass 1b, made up here: a build with no `start` written made its app in the test's process and fetched from it, or
        # spawned its server and fetched from it; every test was read as a unit test. A fake of the provider at a port of its own is no product.
        files = {"src/app.js": "import { createServer } from 'node:http';\nexport function makeApp(parts) {\n  return createServer(() => {});\n}\n",
                 "src/server.js": "import { makeApp } from './app.js';\nmakeApp({}).listen(process.env.PORT);\n",
                 "src/client.js": "export function pay(url) {\n  return fetch(url);\n}\n",
                 "tests/support/up.js": "import { makeApp } from '../../src/app.js';\nexport const NAMES = ['a'];\nexport async function up() {\n"
                                        "  const app = makeApp({});\n  await new Promise((done) => app.listen(0, done));\n"
                                        "  return (path) => fetch(`http://127.0.0.1:${app.address().port}${path}`);\n}\n",
                 "tests/support/fake.js": "import { createServer } from 'node:http';\nexport function fake() {\n  return createServer(() => {}).listen(0);\n}\n",
                 "tests/pages.test.js": "import { up } from './support/up.js';\ntest('a page', async () => (await up())('/'));\n",
                 "tests/spawned.test.js": "import { spawn } from 'node:child_process';\nfunction begin() {\n  return spawn('node', ['src/server.js']);\n}\n"
                                          "test('it answers', async () => {\n  begin();\n  await fetch('http://127.0.0.1:1/');\n});\n",
                 "tests/names.test.js": "import { NAMES } from './support/up.js';\ntest('names', () => NAMES);\n",
                 "tests/made.test.js": "import { makeApp } from '../src/app.js';\ntest('made', () => makeApp({}));\n",
                 "tests/client.test.js": "import { fake } from './support/fake.js';\nimport { pay } from '../src/client.js';\n"
                                         "test('pays', async () => {\n  fake();\n  await pay('http://127.0.0.1:1/');\n});\n"}
        with tempfile.TemporaryDirectory() as folder:
            project = pathlib.Path(folder)
            for path, text in files.items():
                (project / path).parent.mkdir(parents=True, exist_ok=True)
                (project / path).write_text(text, encoding="utf-8")

            class Listing:
                def git(self, *words):
                    return 0, "\0".join(files)
            there = {"project": project, "planning": project / "planning"}
            found = builder.integration_tests(there, Listing(), {"entries": {"start": {"value": ""}}}, there, "HEAD",
                                              [path for path in files if builder.named_test(path)])
        self.assertEqual(found, {
            "tests/pages.test.js": "it uses tests/support/up.js's `up`, which starts the product",
            "tests/spawned.test.js": "it opens a port on src/server.js, a server of the product's, and talks to it over HTTP"})

    def test_the_playhouses_reference_build_has_two_unit_tests_and_twelve_integration_tests(self):
        project = HERE.parent / "fixtures" / "playhouse" / "reference" / "step-2"
        files = sorted(path.relative_to(project).as_posix() for path in project.rglob("*") if path.is_file())

        class Listing:
            def git(self, *words):
                return 0, "\0".join(files)
        there = {"project": project, "planning": project / "planning"}
        kept = json.loads((project / ".kd" / "entries.json").read_text(encoding="utf-8"))
        tests = [path for path in files if builder.among_tests(path) and builder.named_test(path)]
        found = builder.integration_tests(there, Listing(), kept, there, "HEAD", tests)
        self.assertEqual(sorted(set(tests) - set(found)), ["tests/test_season_last_day.py", "tests/test_trivial.py"])
        self.assertEqual(len(found), 12)


class TheLcov(unittest.TestCase):
    def test_paths_are_taken_from_the_projects_folder_whatever_form_they_are_written_in(self):
        with tempfile.TemporaryDirectory() as folder:
            project = pathlib.Path(folder) / "copy"
            project.mkdir()
            real = os.path.realpath(project)
            text = (f"TN:\nSF:{project.as_posix()}/src/a.ts\nFN:1,f\nDA:1,1\nDA:2,0\nDA:2,3\nend_of_record\nSF:src/b.ts\nDA:4,0\nend_of_record\n"
                    f"SF:{real}/src/c.ts\nDA:1,2\nend_of_record\nSF:/elsewhere/d.ts\nDA:1,1\nend_of_record\nSF:../outside.ts\nDA:1,1\nend_of_record\n"
                    "DA:9,9\nSF:./src/e.ts\nDA:x,1\nDA:3\nDA:5,1,abc\nend_of_record\n")
            self.assertEqual(builder.lcov(text, project), {"src/a.ts": {1: 1, 2: 3}, "src/b.ts": {4: 0}, "src/c.ts": {1: 2}, "src/e.ts": {5: 1}})
            self.assertEqual(builder.of_project(f"file://{project.as_posix()}/src/f.ts", project), "src/f.ts")
        self.assertEqual(builder.of_project("C:\\Users\\me\\copy\\src\\g.ts", "C:\\Users\\me\\copy"), "src/g.ts")
        self.assertEqual(builder.of_project("c:/users/me/copy/src/g.ts", "C:/Users/me/copy"), "src/g.ts", "a drive's paths are read whatever their case")
        self.assertEqual(builder.of_project("file:///C:/Users/me/copy/src/h.ts", "C:/Users/me/copy"), "src/h.ts")
        self.assertIsNone(builder.of_project("C:/Users/me/copyist/x.ts", "C:/Users/me/copy"))


class InTurn(unittest.TestCase):
    """Runs side by side for one change: the first that fails in their order, whatever ends first; none begun after one failed; a run past its time
    is no failure; a slot borrowed only where one is free."""

    def test_the_first_that_fails_in_order_is_the_one_named_whatever_ends_first(self):
        slots = builder.Slots(4)
        slots.take()                    # the worker's own

        def run(line, timeout, at, more=None):
            time.sleep({"a": 0.05, "b": 0.4, "c": 0.0, "d": 0.0}[line])
            return {"a": 0, "b": 1, "c": 1, "d": 0}[line], line
        trial = builder.Trial(run=run, slots=slots, clean=0.0)
        counts = {"tie runs": 0, "tie seconds": 0.0}
        with tempfile.TemporaryDirectory() as folder:
            there = {"project": pathlib.Path(folder), "made": pathlib.Path(folder)}
            by, late = builder.first_failing(trial, there, [("A", "a"), ("B", "b"), ("C", "c"), ("D", "d")], 0, counts, True)
        self.assertEqual((by, late), ("B", False), "c ended first, failing; b fails too, and comes before it")
        self.assertEqual(slots.busy, 1, "every slot borrowed is given back")
        self.assertLessEqual(counts["tie runs"], 4)

    def test_where_slots_are_free_a_changes_files_run_as_many_at_once_as_there_are_free(self):
        slots, at_once, most, counting = builder.Slots(4), [0], [0], threading.Lock()
        slots.take()                    # the worker's own

        def run(line, timeout, at, more=None):
            with counting:
                at_once[0] += 1
                most[0] = max(most[0], at_once[0])
            time.sleep(0.2)
            with counting:
                at_once[0] -= 1
            return 0, line
        results = builder.in_turn(run, list("abcdef"), ".", slots, 30, lambda code: code != 0, True, True)
        self.assertEqual((most[0], len(results), slots.busy), (4, 6, 1), "its own slot and the three free, and nothing kept")
        for _ in range(3):
            slots.take()                # every other worker busy: the change's files run one at a time, on its own slot
        most[0] = 0
        builder.in_turn(run, list("abc"), ".", slots, 30, lambda code: code != 0, True, True)
        self.assertEqual(most[0], 1)

    def test_a_run_past_its_time_before_the_first_failure_sends_the_change_to_be_run_again_alone(self):
        slots = builder.Slots(1)
        slots.take()
        run = lambda line, timeout, at, more=None: ({"a": 124, "b": 1}[line], "")      # noqa: E731
        trial = builder.Trial(run=run, slots=slots, clean=0.0)
        with tempfile.TemporaryDirectory() as folder:
            there = {"project": pathlib.Path(folder), "made": pathlib.Path(folder)}
            counts = {"tie runs": 0, "tie seconds": 0.0}
            self.assertEqual(builder.first_failing(trial, there, [("A", "a"), ("B", "b")], 0, counts, True), ("B", True))
            self.assertEqual(builder.first_failing(trial, there, [("A", "a"), ("B", "b")], 0, counts, False), ("A", False), "alone, a run past its time is a failure")
        self.assertEqual(slots.try_take(), False, "with one slot, the worker's own, nothing is borrowed")


class TheTieByRows(unittest.TestCase):
    """A line ties to a row only where it is that row's alone. Met in a real build (2026-12-16): one row's test was red at the step's beginning and
    green after the step's whole code, so every line sat under it; its test covered only the settings, and noticed none of 107 changes."""

    @staticmethod
    def stamp(what, n, test, **more):
        return {"what": what, "step": "1", "n": n, "test": test, **more}

    def test_a_line_written_while_two_rows_tests_were_red_ties_to_no_row(self):
        kept = {"rows": [{"name": ROW1, "stamps": [self.stamp("red", 1, "settings"), self.stamp("green", 3, "settings", lines=[1, 2, 3])]},
                         {"name": ROW2, "stamps": [self.stamp("red", 2, "renew"), self.stamp("green", 4, "renew", lines=[1, 2, 3, 4])]}]}
        self.assertEqual(builder.rows_of(kept, "1"), {4: ROW2}, "every line the first green holds was written while the second row's test was red too")

    def test_a_line_before_a_test_of_another_row_written_after_its_code_ties_to_no_row(self):
        held = {"shown": builder.HELD, "without": "on what it asserts"}
        kept = {"rows": [{"name": ROW1, "stamps": [self.stamp("red", 1, "settings"), self.stamp("green", 2, "settings", lines=[1, 2])]},
                         {"name": ROW2, "stamps": [self.stamp("red", 3, "renew", **held), self.stamp("green", 4, "renew", lines=[], held=True)]}]}
        self.assertEqual(builder.rows_of(kept, "1"), {}, "the second row's code may be among the first green's lines")
        kept["rows"][1]["stamps"][0]["without"] = "passes"
        self.assertEqual(builder.rows_of(kept, "1"), {1: ROW1, 2: ROW1}, "its code was there before the step: none of it was written in the step")

    def test_a_row_built_test_first_one_after_another_keeps_its_lines(self):
        kept = {"rows": [{"name": ROW1, "stamps": [self.stamp("red", 1, "a"), self.stamp("red", 2, "a-branch"), self.stamp("green", 3, "a-branch", lines=[1]),
                                                   self.stamp("green", 4, "a", lines=[1, 2])]},
                         {"name": ROW2, "stamps": [self.stamp("red", 5, "b"), self.stamp("green", 6, "b", lines=[3])]}]}
        self.assertEqual(builder.rows_of(kept, "1"), {1: ROW1, 2: ROW1, 3: ROW2})


class Reopen(Building):
    """An open step opened again after the plan changed (`reopen`). Met in a real build (2026-12-16): step 2 was opened with two rows; the plan was merged
    again, the register made again and the steps cut again (step 2 now four rows); the open step kept its old rows and base, its gate refused whatever
    was built, and the owner's session thought of editing the register by hand."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1)
        self.cycle()
        self.ok("gate", "Renewing: her ticket renewed")
        self.ok("step", "2", ROW2)
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        (self.project / THANKS).unlink()        # what the step's session wrote is not committed: it is kept elsewhere, or gone
        self.third = next(row["name"] for row in self.register()["rows"] if row["name"] not in (ROW1, ROW2))

    def cut(self, rows, plan=None):
        steps = [{"step": "1", "rows": [ROW1], "ends with": "she renews"}, {"step": "2", "rows": rows, "ends with": "the rest"}]
        (self.made / builder.CUT).write_text(json.dumps({"cut": 1, "plan": plan or self.register()["plan"], "steps": steps}), encoding="utf-8")

    def test_a_step_opened_from_the_plan_as_it_stands_with_the_cuts_rows_a_committed_step_and_no_step_are_not_opened_again(self):
        self.cut([ROW2])
        self.refused(("reopen", "2"), "step 2 was opened from the plan as it stands, with the rows the cut gives it: there is nothing to open again")
        self.refused(("reopen", "1"), "step 1 is committed at", "what is committed stands")
        self.refused(("reopen", "9"), "'9' is no step of this build: the steps opened are 1, 2")
        self.assertEqual(self.register()["steps"]["2"]["rows"], [ROW2])

    def test_a_step_whose_rows_are_not_the_cuts_is_set_aside_and_opened_again_from_the_head_with_the_cuts_rows(self):
        before, head = self.register(), self.git("rev-parse", "HEAD")
        self.plan_drawn_again()
        self.cut([ROW2, self.third])
        said = self.ok("reopen", "2")
        self.assertIn(f"step 2 was opened from {before['steps']['2']['base'][:7]} with {ROW2}; the plan was drawn again since, and the register made again; "
                      f"the cut gives it {ROW2}, {self.third}: its record is set aside (kept in the register under `steps set aside`, with when and why), "
                      "with the 1 stamps of its reds, greens and gaps, which no gate counts", said)
        self.assertIn(f"step 2 is open, from {head[:7]}: it holds {ROW2}, {self.third}", said)
        kept = self.register()
        self.assertEqual((kept["steps"]["2"]["rows"], kept["steps"]["2"]["base"], kept["steps"]["2"]["plan"]), ([ROW2, self.third], head, "the plan as it was drawn again"))
        aside = kept["steps set aside"]
        self.assertEqual((len(aside), aside[0]["step"], aside[0]["stamps"], aside[0]["record"]["rows"]), (1, "2", 1, [ROW2]))
        red = next(each for each in start.register.row(kept, ROW2)["stamps"] if each["what"] == "red")
        self.assertEqual((red["step"], red["set aside"]["step"]), (None, "2"))
        self.assertIsNone(builder.seen(kept, THANKS, "red"), "no gate counts a red of the step set aside")
        self.assertEqual(builder.standing_red(kept, "2"), [])
        self.assertIn("## Step 2, set aside ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.lay({THANKS: A_SECOND})
        self.assertIn("red: tests/test_thanks.py failed", self.ok("red", THANKS), "its test is seen red again in the step opened again")
        kept["plan"] = "drawn once more"
        self.assertEqual(start.register.new("slice-001", "t", "p", [], kept)[0]["steps set aside"], aside, "kept when the register is made again")

    def test_a_step_opened_before_the_plan_was_kept_is_stale_where_the_planning_folder_changed_since_its_base(self):
        kept = self.register()
        del kept["steps"]["2"]["plan"]
        self.keep(kept)
        self.cut([ROW2])
        self.refused(("reopen", "2"), "there is nothing to open again")
        self.plan_drawn_again()
        self.cut([ROW2])
        self.changed("008_answers.md", "A931", "A931 ")
        self.commit("The plan merged again", "planning")
        said = self.ok("reopen", "2")
        self.assertIn(f"with {ROW2}; the plan was drawn again since, and the register made again: its record is set aside", said)

    def test_each_thing_in_the_way_is_said_and_nothing_is_set_aside(self):
        self.plan_drawn_again()
        self.cut([ROW2, self.third], plan="the plan as it was before")
        self.refused(("reopen", "2"), "the cut was made before the plan was drawn again: it is made again first")
        self.cut([ROW2, self.third])
        self.lay({THANKS: A_SECOND, "till.py": TILL + "LIMIT = 3\n"})
        said = self.refused(("reopen", "2"), "and is not opened again: the tree holds changes of the product's code or tests that no commit does (till.py, tests/test_thanks.py)",
                            "they are kept first, committed or moved out of the project, as the owner decides")
        self.assertNotIn(".kd/", said, "what the scripts draw is no one's work")
        (self.project / THANKS).unlink()
        self.git("checkout", "--", "till.py")
        kept = self.register()
        kept["steps"]["3"] = {"rows": [], "way": "one", "base": "a" * 40, "commit": "b" * 40}
        self.keep(kept)
        self.refused(("reopen", "2"), "step 2 is not the last step opened (step 3 is): only the last is opened again")
        del kept["steps"]["3"]
        start.register.stamp(kept, ROW2, "gap", "2026-12-16T00:00:00Z", step="2", stage="answers", missing="what she is thanked with", plan=kept["plan"])
        self.keep(kept)
        self.refused(("reopen", "2"), f"{ROW2} waits on a gap that went to the answers stage")
        kept["steps"]["2"]["way"] = "fix"
        self.keep(kept)
        self.refused(("reopen", "2"), "step 2 is a fix, which holds findings and is no step of the cut")
        self.assertNotIn("steps set aside", self.register())


class Resolve(Cycled):
    """A finding handled later, in the project as it then stands."""

    def setUp(self):
        super().setUp()
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n"})
        self.ok("gate", "Renewing: her ticket renewed")
        self.ok("audit", "1")
        self.limit = self.change("LIMIT")

    def test_a_line_still_there_and_called_deleted_is_refused_and_one_deleted_is_resolved(self):
        self.refused(("resolve", self.limit, "deleted"), "the line is still there (till.py:7 `LIMIT = 3`)", f"resolve {self.limit} test TEST")
        self.assertIsNone(self.audit()["changes"][self.limit]["resolved"])
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8").replace("LIMIT = 3\n", "")})
        said = self.ok("resolve", self.limit, "deleted")
        self.assertIn(f"resolved: {self.limit}: the line `LIMIT = 3` is no longer in till.py", said)
        self.assertEqual((self.audit()["changes"][self.limit]["resolved"]["how"], self.audit()["findings"]), ("deleted", []))
        self.refused(("resolve", self.limit, "test", AMOUNT), "is no longer in till.py, so no test can fail on a change to it")

    def test_a_test_named_that_does_not_fail_on_the_change_is_refused(self):
        self.refused(("resolve", self.limit, "test", AMOUNT), f"{AMOUNT} does not fail on that change", "it still passes", "it is deleted")
        self.assertIsNone(self.audit()["changes"][self.limit]["resolved"])
        self.assertEqual((self.project / "till.py").read_text(encoding="utf-8").count("LIMIT = 3\n"), 1, "the line is put back as it was")

    def test_a_test_that_fails_on_the_change_and_passes_without_it_resolves_it_and_that_is_its_red_and_green(self):
        limit = "tests/test_limit.py"
        self.lay({limit: "# kd-branch: renew-and-pay / 1: no more than three\nimport unittest\n\nimport till\n\n\nclass Limit(unittest.TestCase):\n"
                         "    def test_three(self):\n        self.assertEqual(till.LIMIT, 3)\n"})
        self.ok("resolve", self.limit, "test", limit)
        self.assertEqual((self.audit()["changes"][self.limit]["resolved"]["test"], self.audit()["findings"]), (limit, []))
        red, green = [each for each in self.stamps() if each["test"] == limit]
        self.assertEqual((red["what"], red["on"], red["kind"], red["step"], green["what"], green["hash"]), ("red", self.limit, "branch", "1", "green", red["hash"]))

    def test_what_is_resolved_is_a_change_of_an_audit_that_no_test_noticed(self):
        noticed = next(name for name, each in self.audit()["changes"].items() if each["noticed"])
        self.refused(("resolve", "c0000000", "deleted"), "'c0000000' is no change of any step's audit")
        self.refused(("resolve", noticed, "deleted"), "is a change a test noticed: there is nothing to resolve", f"The changes no test noticed: {self.limit}")
        self.refused(("resolve", self.limit, "gone"), f"resolve {self.limit} deleted, or resolve {self.limit} test TEST")


FAKE_AT_THE_WIRE = '''"""PayRight, stood in for at an address.  kd-fake: PayRight"""
import http.server


class StandIn(http.server.BaseHTTPRequestHandler):
    pass
'''


class TheFakeList(Building):
    def test_what_may_be_faked_is_the_designs_faked_line_and_nothing_else(self):
        self.assertEqual(builder.may_be_faked(start.load(self.folder)), ["payright at its wire", "clock"])

    def test_a_fake_at_the_wire_that_says_what_it_stands_for_is_listed_and_not_refused(self):
        self.lay({"tests/payright.py": FAKE_AT_THE_WIRE, "tests/test_time.py": "# kd-fake: the clock\nfrom unittest import mock\nwith mock.patch('time.time', return_value=0):\n    pass\n"})
        said = self.ok("fakes")
        self.assertIn("The design's `Faked:` line names: payright at its wire, clock. 3 lines of the tests fake, stub or replace something:", said)
        self.assertIn("- at the wire: tests/payright.py:5 `class StandIn(http.server.BaseHTTPRequestHandler):`: stands for PayRight", said)
        self.assertIn("- at the wire: tests/test_time.py:3 `with mock.patch('time.time', return_value=0):`: stands for the clock", said)
        self.assertTrue(said.endswith("Not found here: a fake written with none of those words, which the audit shows as a criterion held by nothing, and the readers find.\n"), said)

    def test_a_fake_that_names_a_part_of_the_project_is_refused_whatever_it_says_it_stands_for(self):
        self.lay({"till.py": TILL, "shop/renewal.py": "def record():\n    pass\n",
                  "tests/test_a.py": "# kd-fake: PayRight\nfrom unittest import mock\nmock.patch.object(till, 'PRICE', 1)\nmock.patch('shop.renewal.record')\njest.mock('../shop/renewal')\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: tests/test_a.py:3 `mock.patch.object(till, 'PRICE', 1)`: it replaces `till`, a part of this project: nothing of the slice is faked", said)
        self.assertIn("tests/test_a.py:4 `mock.patch('shop.renewal.record')`: it replaces `shop.renewal`", said)
        self.assertIn("tests/test_a.py:5 `jest.mock('../shop/renewal')`: it replaces `shop/renewal`", said)
        self.assertEqual(said.count("- REFUSED: "), 3, "the line that loads the faking tool names no part and is not refused")

    def test_a_fake_that_does_not_say_what_it_stands_for_is_refused_and_one_that_says_it_is_not(self):
        self.lay({"tests/helpers.py": "class FakeStore:\n    pass\n", "tests/test_b.py": "# kd-fake: the database\nstub = object()\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        self.assertIn("tests/helpers.py:1 `class FakeStore:`: the file does not say what it stands for: a line `kd-fake: WHAT` says it (the design's `Faked:` line names payright at its wire, clock)", said)
        self.assertIn("- at the wire: tests/test_b.py:2 `stub = object()`: stands for the database", said, "what a mark says, but a part of the project, is the build's own word")

    def test_a_stand_in_kept_among_the_tests_under_the_name_of_one_of_the_projects_files_is_not_taken_for_that_file(self):
        self.lay({"payright.py": "def pay():\n    return 1\n", "tests/test_a.py": "# kd-fake: PayRight\nfrom tests.fakes.payright import FakePayRight\nfake_payright = FakePayRight()\n"
                                                                              "const standIn = require('./helpers/payright')\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- at the wire: ")), (0, 3), said)
        self.lay({"tests/test_a.py": "# kd-fake: PayRight\nmock.patch('payright.pay')\njest.mock('../payright')\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("it replaces `payright`, a part of this project")), (1, 2), said)

    def test_nothing_of_the_plans_is_read_as_a_test(self):
        self.assertEqual(self.ok("fakes").count("\n- "), 0)


class TheGate(Cycled):
    def no(self, *words):
        head = self.git("rev-parse", "HEAD")
        code, said = self.build("gate", "Renewing: she is shown her renewal is recorded")
        self.assertEqual(code, 1, said)
        for each in ("The gate refuses step 1: nothing is committed.", *words):
            self.assertIn(each, said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        self.assertEqual(self.register()["steps"]["1"]["commit"], "")
        self.assertEqual(self.git("worktree", "list").count("\n"), 1, "no clean copy is left behind")
        self.assertFalse((self.made / "test-as-it-was").exists(), "nothing is left changed or taken away")
        return said

    def unchecked(self, *words):
        said = self.no(*words, "The tests and the stack's check were not run")
        self.assertEqual(self.runs(), [])
        return said

    def renew_is(self, text):
        """The criterion's test written another way, and seen red and green as it now stands."""
        self.lay({RENEW: text})
        kept = self.register()
        for each in start.register.row(kept, ROW1)["stamps"]:
            if each.get("test") == RENEW:
                each["hash"] = builder.content({"project": self.project}, self.register(), RENEW)
        self.keep(kept)

    def test_the_step_that_builds_the_last_row_is_refused_without_a_readme_and_assumed_md(self):
        """Met on 2026-12-14: no text a session is handed names `assumed.md`, and the first word of it was the check before the pull request, after the end."""
        read, kept = start.load(self.folder), self.register()
        held = kept["steps"]["1"]
        self.assertIn(builder.gate_handover, builder.CHECKS)
        wrong, said = builder.gate_handover(read, self.machine, kept, "1", held, {}, builder.tree(read, self.machine))
        self.assertEqual(wrong, [])
        self.assertRegex(said, r"^the step does not build the last of the register's rows \(\d+ are left\)")
        kept["rows"] = [row for row in kept["rows"] if row["name"] == ROW1]          # every row of the register is the step's
        wrong, _said = builder.gate_handover(read, self.machine, kept, "1", held, {}, builder.tree(read, self.machine))
        self.assertEqual(len(wrong), 1)
        self.assertIn("with this step every row of the register is built, and the project holds at its top no a README", wrong[0])
        self.assertIn("and no `assumed.md` (each reply of a fake that no research holds", wrong[0])
        self.lay({"README.md": "# The till\n", "assumed.md": "# Assumed\n\nNothing.\n"})
        wrong, said = builder.gate_handover(read, self.machine, kept, "1", held, {}, builder.tree(read, self.machine))
        self.assertEqual((wrong, said), ([], "every row of the register is built, and the project holds its README and `assumed.md`"))

    def test_a_step_that_holds_is_committed_by_the_script_after_its_check_passed_on_the_commit_in_a_folder_of_its_own(self):
        base = self.git("rev-parse", "HEAD")
        (self.project / ".env").write_text("PAYRIGHT_ADDRESS=http://127.0.0.1:9\n", encoding="utf-8")       # ignored: it is in no commit and no clean copy
        said = self.ok("gate", "Renewing: she is shown her renewal is recorded")
        self.assertEqual(said.count("- yes: "), 16, said)
        self.assertIn("- yes: no line the step added to the product's code holds one of the 24 examples the plan's pages mark", said)
        self.assertNotIn("- NO", said)
        self.assertIn("- yes: each of the 2 tests the step added or changed has its recorded red, on the content it has now, and its green", said)
        self.assertIn(f"- yes: each of the step's 2 rows is named by one test, but {ROW2}, which waits on a gap", said)
        self.assertIn("- yes: the plan's documents are byte for byte as they were", said)
        self.assertIn("- yes: the tests pass as the step stands (`uv run python -m unittest`), and no file the step added among the tests is one they pass without", said)
        self.assertIn("- yes: `sh check.sh` passes on the commit itself, in a new folder that held what the commit holds and nothing else, after `uv sync --frozen`", said)
        self.assertIn(f"The build stops here: {ROW2} waits on a gap", said)
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"Step 1 is committed: {head[:7]} Renewing: she is shown her renewal is recorded", said)
        self.assertEqual(self.git("rev-parse", "HEAD^"), base)
        self.assertEqual(self.git("show", "--name-only", "--format=%s", "HEAD").splitlines(), ["Renewing: she is shown her renewal is recorded", "", ".kd/entries.json", "box.py", AMOUNT, RENEW, "till.py"])
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD"), "build/slice-001")
        step = self.register()["steps"]["1"]
        self.assertEqual((step["commit"], step["waits"], step["fakes"]), (head, [ROW2], []))
        self.assertEqual(step["said"], "said, never gated: built a criterion at a time; one test a criterion; 1 tests of a branch; 16 lines of test to 7 of code "
                                       "(2.3 to one: over two to one, which is said in the pull request), and 0 lines of helpers and stand-ins among the tests, counted apart. "
                                       "Assertions a test are not counted: no script finds an assertion in every language")
        self.assertNotIn("lines of test", said, "what is said of the tests in proportion is recorded, and not said to a builder")
        self.assertIn(f": {head}.\nWaiting on a gap: {ROW2}.\nsaid, never gated: ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertEqual(self.runs(), ["uv run python -m unittest", "uv sync --frozen" + CLEAN, "sh check.sh" + CLEAN], "no audit: nothing came after the step's own")
        clean = {at for _command, at, _handed in self.machine.handed if at}
        self.assertEqual(len(clean), 1)
        self.assertNotEqual(pathlib.Path(clean.pop()).resolve(), self.project.resolve())
        self.assertEqual({handed for _command, _at, handed in self.machine.handed}, {str(self.made / "register.json")}, "every run is handed where the register is, the clean copy's too")
        self.assertEqual(self.git("worktree", "list").count("\n"), 1)
        self.refused(("gate", "Again, a second time"), "no step is open")

    def test_no_step_is_opened_while_a_gap_stands_and_the_row_that_waited_is_held_by_a_later_step_once_the_plan_is_drawn_again(self):
        self.ok("gate", "Renewing: her ticket renewed")
        self.refused(("step", "2", "A931"), f"the build stopped at a gap ({ROW2}: the plan does not say what she is shown when her card has run out), which went to the answers stage",
                     "no step is opened until it is settled and drawn again there", "the start's `register` command")
        self.assertEqual(self.ok("next"), f"No step is open. The build stopped at a gap ({ROW2}), which went to the answers stage: no step is opened until it is settled there "
                                          "and the register made again.\n")
        self.plan_drawn_again()
        self.assertEqual(builder.standing_gaps(self.register()), [])
        self.refused(("step", "2", ROW1), f"{ROW1} is held by step 1 already")
        self.ok("step", "2", ROW2)

    def test_the_real_register_is_what_a_run_in_the_clean_copy_is_handed(self):
        seen = []
        self.machine.told = [("sh check.sh", lambda command: (seen.append(os.path.isfile(self.machine.environ["KD_REGISTER"])), (0, ""))[1])]
        self.ok("gate", "Renewing: her ticket renewed")
        self.assertEqual(seen, [True])
        self.assertNotIn("KD_REGISTER", os.environ)

    def test_a_check_that_fails_from_a_clean_state_quotes_the_first_error_with_its_test(self):
        # Met in the builder's paid runs: the refusal said only `FAILED (errors=N)`, and sessions spent two to four calls finding a missing file.
        self.machine.told = [("sh check.sh", (1, ERRED_AND_FAILED))]
        self.no("- NO: the stack's check is not green from a clean state: `sh check.sh` fails there: FAILED (failures=1, errors=1); "
                "the first: ERROR: setUpClass (tests.test_pay.Paying): KeyError: 'PAYRIGHT_ADDRESS'")
        self.assertEqual(start.first_failure(ERRED_AND_FAILED.split("\n\n", 1)[1]), "FAIL: test_shown (tests.test_pay.Shown.test_shown): AssertionError: 1 != 2")
        self.assertEqual(start.first_failure(PYTEST_ERRED), "ERROR at setup of test_paid: KeyError: 'PAYRIGHT_ADDRESS'")
        self.assertEqual(start.first_failure("FAILED tests/test_pay.py::test_shown - FileNotFoundError: .kd/shown-words.json\n= 1 failed ="),
                         "tests/test_pay.py::test_shown: FileNotFoundError: .kd/shown-words.json")
        self.assertEqual(start.first_failure("ruff: 2 errors\nFound 2 errors."), "")

    def test_the_clean_copy_holds_each_states_sentences_as_the_script_draws_them_and_the_builds_folder_none(self):
        # Met in the builder's paid runs: `building/` is in no commit, so the clean copy's check failed for want of the file in every run.
        seen = []

        def check(_command):
            copy = self.machine.handed[-1][1]
            seen.append((copy / ".kd" / "shown-words.json").read_text(encoding="utf-8"))
            return 0, ""
        self.machine.told = [("sh check.sh", check)]
        (self.project / ".kd" / "shown-words.json").write_text("{}\n", encoding="utf-8")         # written over by hand: drawn again before the commit
        self.ok("gate", "Renewing: she is shown her renewal is recorded")
        self.assertEqual(seen, [start.shown_words(start.load(self.folder))])
        self.assertEqual(self.git("show", "HEAD:.kd/shown-words.json") + "\n", seen[0])
        self.assertFalse((self.made / "shown-words.json").exists())

    def test_a_providers_test_key_is_a_fakes_own_among_the_tests_whatever_its_name_and_refused_in_the_product(self):
        # Met in the builder's paid runs: `SECRET_KEY = "sk_test_kd5f3a91c7e"` in a test's fake was refused, `KEY = "sk_test_madeupkey0123456789"` in another passed.
        one, other = "sk_test_" + "kd5f3a91c7e", "sk_test_" + "madeupkey0123456789"
        self.assertEqual(self.go("set", "made-up-settings", f"PAYRIGHT_SECRET_KEY={other}")[0], 0)
        self.lay({"tests/fake_one.py": f'SECRET_KEY = "{one}"\n', "tests/fake_two.py": f'KEY = "{other}"\n', "pay.py": f'SECRET_KEY = "{one}"\nKEY = "{other}"\n'})
        said = self.unchecked("- NO: pay.py:1 holds a provider's test key (sk_test_...) outside the tests: the product reads its key from its settings, "
                              "and a made-up one is written once in the register's `made-up-settings`", "- NO: pay.py:2 holds a provider's test key")
        self.assertNotIn("- NO: tests/fake_", said)
        self.assertNotIn(".kd/entries.json", said)
        self.assertEqual(said.count("- NO: "), 3, "the two lines of the product, and the gate stopped before the tests")

    def test_a_check_that_fails_from_a_clean_state_refuses_and_nothing_is_committed(self):
        self.machine.told = [("sh check.sh", (1, "FAILED (failures=1)"))]
        said = self.no("- NO: the stack's check is not green from a clean state: `sh check.sh` fails there: FAILED (failures=1)")
        self.assertEqual(said.count("- yes: "), 15)
        self.assertEqual(self.git("status", "--porcelain").count("\n"), 4, "the step's files are as they were, in no commit")

    def test_a_project_that_changed_while_the_gate_checked_it_is_refused(self):
        self.machine.told = [("sh check.sh", lambda command: ((self.project / "late.py").write_text("x = 1\n", encoding="utf-8"), (0, ""))[1])]
        self.no("- NO: the project changed while the gate checked it: the `gate` is run again, on the project as it stands now")

    def test_tests_that_do_not_pass_as_the_step_stands_are_refused_before_any_commit_is_made(self):
        (self.project / "box.py").unlink()
        said = self.no("- NO: the tests do not pass as the step stands (`uv run python -m unittest`: FAILED (failures=2)): they are made to pass first")
        self.assertEqual((said.count("- yes: "), self.runs()), (13, ["uv run python -m unittest"]))

    def test_a_test_changed_after_its_red_and_a_test_with_no_red_are_refused(self):
        self.lay({RENEW: A_TEST.replace("recorded.", "recorded and kept."), "tests/test_more.py": A_BRANCH.replace("the amount", "more of the amount"), "tests/test_bare.py": "import unittest\n"})
        self.unchecked(f"- NO: {RENEW} is not the test that was seen red: its content changed since",
                       "- NO: tests/test_more.py has no recorded red: it is seen failing first (`red tests/test_more.py`)",
                       "- NO: tests/test_bare.py: it carries 0 marks, and a test names one thing")

    def test_a_test_only_folded_another_way_after_its_green_passes_the_gate(self):
        self.lay({RENEW: FOLDED})
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("- yes: each of the 2 tests the step added or changed has its recorded red, on the content it has now, and its green", said)
        self.assertEqual(self.git("show", f"HEAD:{RENEW}"), FOLDED.replace("\r\n", "\n").strip())

    def test_a_branchs_words_shortened_after_its_green_pass_the_gate_and_next_and_the_test_needs_no_red_again(self):
        self.lay({AMOUNT: A_BRANCH.replace(": the amount she paid is shown", ": amount shown")})
        self.assertIn(f"- {AMOUNT}: a branch of {ROW1}: amount shown: green", self.ok("next"))
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("- yes: each of the 2 tests the step added or changed has its recorded red, on the content it has now, and its green", said)

    def test_a_row_named_by_no_test_and_a_test_naming_another_steps_row_are_refused(self):
        kept = self.register()
        row = start.register.row(kept, ROW2)
        row["stamps"] = [each for each in row["stamps"] if each["what"] != "gap"]
        self.keep(kept)
        self.lay({"tests/test_again.py": A_TEST, "tests/test_other.py": A_TEST.replace("renew-and-pay / 1", "A931")})
        self.unchecked(f"- NO: {ROW2} is named by no test: its test is written and seen red (`kd-holds: {ROW2}`), or what the plan lacks for it is recorded with the `gap` command",
                       "- NO: tests/test_other.py names A931, which step 1 does not hold")
        self.assertNotIn("named by 2 tests", self.build("gate", "Renewing: her ticket renewed")[1], "two tests may name one row")

    def test_a_line_no_test_needs_is_no_refusal_and_the_gate_runs_no_audit(self):
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n"})
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertNotIn("audit", said)
        self.assertEqual(self.runs(), ["uv run python -m unittest", "uv sync --frozen" + CLEAN, "sh check.sh" + CLEAN])
        self.assertFalse((self.made / "audit-1.json").exists())

    def test_a_file_the_step_added_among_the_tests_that_carries_no_mark_and_that_nothing_needs_is_refused_and_a_helper_is_not(self):
        hidden = A_TEST.replace("# kd-holds: renew-and-pay / 1\n", "").replace("recorded", "noted")       # a test no red was recorded for, and it fails
        self.lay({"tests/checks.py": hidden, "tests/support/__init__.py": "", "tests/support/unused.txt": "made up\n"})
        said = self.no("- NO: tests/checks.py is among the tests, carries no mark, and the tests pass without it", "where nothing needs it, it is taken out",
                       "- NO: tests/support/unused.txt is among the tests, carries no mark, and the tests pass without it")
        self.assertEqual((said.count("- yes: "), said.count("- NO: ")), (13, 2), "an empty file holds no test, and is not tried")
        self.assertEqual(self.runs(), ["uv run python -m unittest"] * 3, "the tests as the step stands, and once without each")
        self.assertEqual((self.project / "tests" / "checks.py").read_text(encoding="utf-8"), hidden, "each is put back")
        for name in ("tests/checks.py", "tests/support/unused.txt", "tests/support/__init__.py"):
            (self.project / name).unlink()
        self.lay({"tests/made_up.py": "# kd-fake: the clock\nFAKE_NOW = 0\nWHAT = \"renew\"\n"})
        self.renew_is(A_TEST.replace("import unittest\n", "import unittest\n\nfrom tests import made_up\n").replace('"box.py", "renew"', '"box.py", made_up.WHAT'))
        self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("tests/made_up.py", self.git("show", "--name-only", "--format=", "HEAD"))
        self.assertEqual(self.register()["steps"]["1"]["fakes"], [{"file": "tests/made_up.py", "line": 2, "says": "FAKE_NOW = 0", "stands for": "the clock"}],
                         "the fake list is recorded on the step at its commit")

    def test_a_fake_of_a_part_of_the_slice_is_refused(self):
        self.lay({"tests/helpers.py": "from unittest import mock\nimport till\nquiet = mock.patch.object(till, 'answer')\n"})
        self.unchecked("- NO: tests/helpers.py:3 `quiet = mock.patch.object(till, 'answer')`: it replaces `till`, a part of this project")

    def test_an_import_the_design_does_not_allow_is_refused_at_the_step_and_one_it_allows_is_not(self):
        # Decision 108: who may import whom is held by the build's own import rule at every step, not only at the slice's end.
        self.lay({"playhouse/__init__.py": "", "playhouse/renewal.py": "from playhouse import records\n", "playhouse/records.py": "", "playhouse/cards.py": "PAYRIGHT = None\n",
                  "playhouse/pages.py": "from playhouse import renewal\nfrom playhouse.cards import PAYRIGHT\n"})
        said = self.unchecked("- NO: playhouse/pages.py:2 imports playhouse/cards.py (C4, Card payments), and the design does not let C7 (Subscriber and office pages) use C4",
                              "the import is taken out")
        self.assertEqual(said.count("- NO: "), 2, "the one import, and the tests not run")
        self.lay({"playhouse/pages.py": "from playhouse import renewal\n"})
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("only what the design's parts allow", said)
        self.assertIn("no part of the design has its name: box.py, till.py", said)

    def test_an_import_cycle_when_the_code_runs_is_refused_and_one_for_the_type_checker_alone_is_not(self):
        self.lay({"till.py": "import box\n\n" + TILL})
        self.unchecked("- NO: an import cycle when the code runs: box.py:3 imports till.py, and till.py:1 imports box.py", "one of the imports is taken out")
        self.lay({"till.py": "from typing import TYPE_CHECKING\n\nif TYPE_CHECKING:\n    import box\n\n" + TILL})
        self.assertIn("no import makes a cycle when the code runs", self.ok("gate", "Renewing: her ticket renewed"))

    def test_a_document_of_the_plan_changed_or_added_under_the_build_is_refused(self):
        self.lay({"planning/slice-002/004_slice.md": "# A slice the build wrote\n"})
        self.unchecked("- NO: 1 documents of the plan are not as they were when the step began (the first: planning/slice-002/004_slice.md)", "a thing the plan lacks is a `gap`")

    def test_a_file_the_stack_says_is_never_committed_and_a_line_that_reads_as_a_secret_are_refused(self):
        ignore = self.project / ".gitignore"
        ignore.write_text(ignore.read_text(encoding="utf-8").replace(".env\n", ""), encoding="utf-8", newline="\n")
        key = "sk_" + "live_" + "abcdefgh12345678"
        self.lay({".env": "PAYRIGHT_SECRET_KEY=x\n", "settings.py": f"PAYRIGHT = '{key}'\n", "tests/made_up.py": "API_TOKEN = \"made-up-4242-abcd\"\n"})
        said = self.unchecked("- NO: .env would be committed, and the stack says `.env` is never committed",
                              "- NO: `.gitignore` no longer holds `.env`, which the stack says is never committed: the line is put back as the stack wrote it",
                              "- NO: settings.py:1 holds what reads as a live payment key: no secret is in the tree",
                              "- NO: tests/made_up.py:1 holds what reads as a value written beside a secret's name", "made at run time or read from the environment")
        self.assertEqual(said.count(".env would be committed"), 1, "a file is refused once")

    def test_what_the_product_stored_a_file_of_settings_or_a_key_and_the_value_this_machine_has_for_a_setting_are_refused(self):
        value = "made0up1made2up3-" + "not-a-shape"
        self.machine.environ["PAYRIGHT_SECRET_KEY"], self.machine.environ["PAYRIGHT_ADDRESS"], self.machine.environ["PAYRIGHT_REGION"] = value, "http://127.0.0.1:9042", "eu-west-9"
        for name, held in (("data", "data/"), ("settings", "PAYRIGHT_ADDRESS, PAYRIGHT_SECRET_KEY")):
            self.assertEqual(self.go("set", name, held)[0], 0)
        self.lay({"tests/made-up/key.txt": value + "\n", "tests/made-up/where.txt": "at http://127.0.0.1:9042/pay in eu-west-9\n", "data/tickets.csv": "subscriber\n",
                  ".env.local": "A=1\n", ".env.example": "PAYRIGHT_ADDRESS=\n", "keys/office.pem": "made up\n"})
        said = self.unchecked("- NO: data/tickets.csv would be committed, and `data/` is where the product keeps what it is given (the register's `data`)",
                              "- NO: .env.local would be committed, and a file of that name holds settings or a key",
                              "- NO: keys/office.pem would be committed, and a file of that name holds settings or a key",
                              "- NO: tests/made-up/key.txt:1 holds the value this machine has for PAYRIGHT_SECRET_KEY: a secret is read from the settings where it is used",
                              "- NO: tests/made-up/where.txt:1 holds the value this machine has for PAYRIGHT_ADDRESS")
        self.assertNotIn(value, said, "the secret is not said again")
        self.assertNotIn(".env.example would", said)
        self.assertNotIn("PAYRIGHT_REGION", said, "a variable that is no setting of the register's and has no secret's name is not looked for")
        self.assertEqual(said.count("- NO: "), 6)

    def test_a_stack_that_names_nothing_never_committed_cannot_be_answered_and_refuses(self):
        repository = start.repository
        self.addCleanup(setattr, start, "repository", repository)
        start.repository = lambda read, name: "" if name == "Ignored" else repository(read, name)
        self.unchecked("- NO: the stack's `Ignored:` line names nothing, so what is never committed cannot be told: cannot be answered", "That goes back to the stack stage")

    def test_a_message_of_fewer_than_three_words_is_refused_before_any_check_runs(self):
        """Met in the builder's paid runs: `gate SLICE "x"` called as a probe would have made the step's one commit with "x"."""
        for message in ("x", "Renewing", "Renewing it", "  "):
            self.refused(("gate", message), "is no sentence", "the message is the commit's", "says what the step now does")
        self.assertEqual((self.runs(), self.register()["steps"]["1"]["commit"]), ([], ""), "nothing is run and nothing committed")
        self.ok("gate", "She renews her ticket")

    def test_a_test_seen_red_in_the_step_and_gone_from_the_project_since_is_refused(self):
        """Met in the builder's paid runs: test files were moved out of the project to get round the order of reds."""
        (self.project / AMOUNT).unlink()
        self.unchecked(f"- NO: {AMOUNT} was seen red in this step and is no longer in the project", "a test is never moved out of the project or set aside",
                       "It is put back where it was, and made green")

    def test_a_mark_naming_what_the_design_does_not_allow_to_be_faked_is_refused_however_the_stand_in_is_handed_in(self):
        """Met in the builder's paid runs: a stand-in for the project's own store, marked as such and handed in through a constructor, passed the gate."""
        self.lay({"tests/memory.py": "# kd-fake: the provider of payments and the store of renewals, in memory\nclass Store:\n    def __init__(self):\n        self.kept = {}\n",
                  "tests/test_kept.py": "from tests.memory import Store\n\nrenewal = Renewal(store=Store())\n"})
        self.unchecked("- NO: tests/memory.py:1 `# kd-fake: the provider of payments and the store of renewals, in memory`: a stand-in for your own part C1 (Renewal): "
                       "the test runs against the real part", "`gap ROW design")

    def test_a_commit_made_by_hand_since_the_step_was_opened_is_refused(self):
        self.commit("By hand", "box.py")
        self.no("something was committed since the step was opened", "a step is one commit, and this script makes it", "git reset --soft")

    def test_a_run_stopped_half_way_leaves_a_file_changed_and_the_next_command_puts_it_back(self):
        read = start.load(self.folder)
        with self.assertRaises(KeyboardInterrupt):
            with builder.Altered(read, "box.py", "broken\n"):
                self.assertEqual((self.project / "box.py").read_text(encoding="utf-8"), "broken\n")
                (self.made / "kept").write_bytes((self.made / "test-as-it-was").read_bytes())
                raise KeyboardInterrupt
        (self.project / "box.py").write_text("broken\n", encoding="utf-8")                   # as a run that was killed would leave it
        (self.made / "kept").replace(self.made / "test-as-it-was")
        said = self.ok("fakes")
        self.assertIn("- box.py had been left changed or taken away by a run that was stopped: it is put back as it was", said)
        self.assertEqual((self.project / "box.py").read_text(encoding="utf-8"), BOX)
        with builder.Altered(read, "box.py", None):                                              # taken away, as the gate does to a file the tests may not need
            self.assertFalse((self.project / "box.py").exists())
            kept = (self.made / "test-as-it-was").read_bytes()
        (self.project / "box.py").unlink()
        (self.made / "test-as-it-was").write_bytes(kept)
        self.assertIn("- box.py had been left changed or taken away", self.ok("next"))
        self.assertEqual((self.project / "box.py").read_text(encoding="utf-8"), BOX)


THANKS, REFUSE = "tests/test_thanks.py", "tests/test_refused.py"
B_TEST = A_TEST.replace("/ 1", "/ 2").replace("class Renew", "class Refused").replace('"box.py", "renew"', '"box.py", "refuse"').replace('"Your renewal is recorded."', '"The card was refused."')
TILL_2 = TILL + '    if what == "refuse":\n        return "The card was refused."\n'
A_SECOND = A_TEST.replace("/ 1", "/ 2").replace("class Renew", "class Thanks").replace('"Your renewal is recorded."', '"Thank you."')
TILL_THANKS = TILL.replace("You paid {PRICE}.", "You paid {PRICE}. Thank you.")
RENAMED = A_TEST.replace("said = ", "printed = ").replace(", said)", ", printed)")
NOT_REACHED = A_TEST.replace("        said = subprocess", "        import till\n\n        self.assertEqual(till.PRICE, 180)\n        said = subprocess")


class RedAgain(Building):
    """A test changed after code was written under its red: the script shows it red itself, on the project as it stood."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()

    def test_a_test_changed_after_its_green_is_seen_red_again_by_the_script_and_no_code_is_taken_out(self):
        first, green = self.stamps()
        self.lay({RENEW: RENAMED})
        self.refused(("green", RENEW), "is no longer the test that was seen red", f"seen red again as it stands (`red {RENEW}`)", "no code is taken out")
        before = len(self.runs())
        said = self.ok("red", RENEW)
        self.assertIn(f"red again: {RENEW}, as it stands now, fails on what it asserts on the project as it stood at its first red (FAILED (failures=1)), laid out alone by this script "
                      "with the tests as they are now: no code was taken out. It passes on the project as it stands: that is its green again, with the lines its first green was given "
                      "and its place among the greens.", said)
        self.assertEqual(self.runs()[before:], ["uv sync --frozen" + CLEAN, f"uv run python -m unittest {RENEW}" + CLEAN, f"uv run python -m unittest {RENEW}"])
        red, again = self.stamps()[-2:]
        self.assertEqual((red["what"], red["again"], red["tree"], red["hash"]), ("red", True, first["tree"], builder.content({"project": self.project}, self.register(), RENEW)))
        self.assertNotEqual(red["hash"], first["hash"])
        self.assertEqual((again["what"], again["again"], again["lines"], again["changed"]), ("green", True, green["lines"], green["changed"]))
        self.assertEqual((again["order"], again["carried"]), (green["n"], True), "the green is carried: its lines, and its place in the order")
        self.assertEqual(((self.project / "box.py").read_text(encoding="utf-8"), (self.project / "till.py").read_text(encoding="utf-8")), (BOX, TILL))
        self.assertEqual(builder.standing({"project": self.project}, self.register(), RENEW), "green")
        self.assertFalse((self.made / "index.red").exists())
        self.assertEqual(self.git("worktree", "list").count("\n"), 1)

    def test_the_audit_ties_each_line_to_the_row_it_had_after_a_test_is_seen_red_again(self):
        self.lay({RENEW: RENAMED})
        self.ok("red", RENEW)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.ok("gate", "Renewing: her ticket renewed")
        self.ok("audit", "1")
        self.assertEqual({each["row"] for each in self.audit()["changes"].values()}, {ROW1})

    def test_a_changed_test_that_passes_on_the_project_as_it_stood_is_no_red(self):
        stamps = len(self.stamps())
        self.lay({RENEW: A_TEST.replace('self.assertIn("Your renewal is recorded.", said)', "self.assertEqual(said, said)")})
        self.assertIn("held already", self.ok("red", RENEW))
        self.assertEqual(len(self.stamps()), stamps + 2, "its red and its green, together")

    def test_a_changed_test_is_run_there_with_the_helpers_as_they_are_now(self):
        self.lay({"tests/support.py": "WORDS = \"Your renewal is recorded.\"\n",
                  RENEW: A_TEST.replace("import unittest\n", "import unittest\n\nfrom tests import support\n").replace('"Your renewal is recorded.", said', "support.WORDS, said")})
        self.assertIn("red again:", self.ok("red", RENEW))

    def test_a_test_changed_before_any_code_is_written_is_seen_red_where_it_stands(self):
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        self.lay({THANKS: A_SECOND.replace("said = ", "printed = ").replace(", said)", ", printed)")})
        before = len(self.runs())
        self.assertNotIn("red again", self.ok("red", THANKS))
        self.assertEqual(self.runs()[before:], [f"uv run python -m unittest {THANKS}"])

    def test_a_test_seen_red_a_second_time_by_hand_takes_no_line_from_the_row_that_had_it(self):
        (self.project / "box.py").unlink(), (self.project / "till.py").unlink()        # every line of the step taken out, as a stash does
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        self.lay({"box.py": BOX, "till.py": TILL_THANKS})
        self.ok("green", THANKS)
        tied = builder.rows_of(self.register(), "1")
        self.assertEqual(tied[builder.key("till.py", "PRICE = 180\n")], ROW1, "the line stays with the first test that went green as it was added")
        self.assertEqual(tied[builder.key("till.py", '        return f"Your renewal is recorded. You paid {PRICE}. Thank you."\n')], ROW2)

    def test_the_lines_of_a_later_criterion_stay_under_it_when_an_earlier_test_is_seen_red_again(self):
        self.lay({REFUSE: B_TEST})
        self.ok("red", REFUSE)
        self.lay({RENEW: RENAMED})
        self.assertIn("red again:", self.ok("red", RENEW))                       # beneath another criterion's red: it opens nothing new
        self.lay({"till.py": TILL_2})
        self.ok("green", REFUSE)
        self.lay({RENEW: RENAMED.replace("printed", "shown")})
        self.assertIn("red again:", self.ok("red", RENEW))
        first, last = [each for each in self.stamps() if each["what"] == "green"][::2]
        self.assertEqual((last["order"], last["lines"]), (first["n"], first["lines"]), "carried twice, the green keeps the place and the lines of the first")
        self.ok("gate", "Renewing, and a card refused")
        said = self.ok("audit", "1")
        self.assertIn(f"- {ROW2}: 3 changes, 3 noticed", said)
        rows = {each["was"]: each["row"] for each in self.audit()["changes"].values()}
        self.assertEqual((rows['if what == "refuse":'], rows['return "The card was refused."'], rows["PRICE = 180"]), (ROW2, ROW2, ROW1))
        self.assertIn("; 2 reds made again after a change to a test", builder.counts(start.load(self.folder), self.machine, self.register(), "1", self.register()["steps"]["1"], {}, "HEAD"))

    def test_a_green_carried_over_a_red_made_again_keeps_its_place_whatever_lines_a_later_stamp_gives_it(self):
        kept = {"rows": [{"name": ROW1, "stamps": [{"what": "green", "step": "1", "n": 2, "lines": [1, 2]}, {"what": "green", "step": "1", "n": 9, "order": 2, "carried": True, "lines": [1, 2, 3]}]},
                         {"name": ROW2, "stamps": [{"what": "green", "step": "1", "n": 5, "lines": [3, 4]}]}]}
        self.assertEqual(builder.rows_of(kept, "1"), {1: ROW1, 2: ROW1, 3: ROW1, 4: ROW2}, "by its place, the carried green is the first to have seen line 3")
        del kept["rows"][0]["stamps"][1]["order"]
        self.assertEqual(builder.rows_of(kept, "1")[3], ROW2, "and a green made by hand a second time takes no line from the row that had it")


class NotReached(Building):
    """A test that cannot reach what it asserts until the step's code is there, and a failed assertion with errors beside it."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1)

    def test_a_test_that_stops_before_what_it_asserts_is_a_red_by_an_error(self):
        self.lay({RENEW: NOT_REACHED})
        said = self.ok("red", RENEW)
        self.assertIn("failed by an error, not on what it asserts", said)
        self.assertNotIn("put right until", said, "no advice that puts code before its test")
        self.assertEqual(self.stamps()[-1]["shown"], "error")

    def test_recorded_as_not_reached_its_green_is_its_passing_run_and_no_code_is_broken_to_show_it_can_fail(self):
        self.lay({RENEW: NOT_REACHED})
        said = self.ok("red", RENEW, "--unreached")
        self.assertIn(f"red: {RENEW} failed by an error, not on what it asserts (ModuleNotFoundError: No module named 'till'): recorded so", said)
        self.lay({"box.py": BOX, "till.py": TILL})
        self.assertIn("never seen failing on what it asserts", self.ok("green", RENEW))
        self.assertEqual([each["what"] for each in self.stamps()], ["red", "green"])
        self.assertNotIn("asserts", self.stamps()[-1])

    def test_not_reached_is_still_no_red_for_a_test_that_passes_or_gives_no_answer_and_takes_no_words(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL})
        self.refused(("red", RENEW, "--unreached", *TURN), "by words or recorded as not reached, and not both")
        self.machine.told = [("unittest", (124, "no answer after 600 seconds"))]
        self.refused(("red", RENEW, "--unreached"), "could not be run or gave no answer")
        self.machine.told = []
        self.assertIn("held already", self.ok("red", RENEW, "--unreached"), "one that passes is held already, not reached or not")

    def test_a_failed_assertion_with_errors_beside_it_is_a_red_by_an_error(self):
        both = A_TEST + "\n    def test_her_price(self):\n        import till\n\n        self.assertEqual(till.PRICE, 180)\n"
        self.lay({RENEW: both})
        self.assertIn(f"red: {RENEW} failed by an error, not on what it asserts", self.ok("red", RENEW))
        self.assertEqual(self.stamps()[-1]["shown"], "error", "a failed assertion with an error beside it is a red by an error")

    def test_a_red_by_the_sign_needs_the_sign_of_a_failure_that_is_none_written_and_proven(self):
        self.lay({RENEW: A_TEST})
        self.assertEqual(self.go("unset", "errored")[0], 0)
        self.refused(("red", RENEW), "the register's `errored` is not written", "as `^ERROR: ` for Python's own runner", "or the red is shown by words")
        self.assertEqual(self.go("set", "errored", OTHER)[0], 0)
        self.refused(("red", RENEW), "the register's `errored` is not proven as it stands")
        self.ok("red", RENEW, *TURN)

    def test_a_sign_of_a_mistake_that_a_failed_assertion_also_prints_is_not_proven(self):
        self.assertEqual(self.go("set", "errored", "^(FAIL|ERROR): ")[0], 0)
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(code, 1, said)
        self.assertIn("prints the sign of a test that failed otherwise: a failed assertion could not be told from a mistake ('^(FAIL|ERROR): '). `test-one` is proven, and the register "
                      "says so; `errored` is not", said)
        self.assertIsNone(self.register()["entries"]["errored"]["proven"])
        self.assertIsNotNone(self.register()["entries"]["asserted"]["proven"])
        self.assertEqual(self.go("set", "errored", "^NEVER PRINTED")[0], 0)
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertIn("fails both times and prints no such sign at either", said)


TILL_FULL = '''PRICE = 180


def answer(what):
    if what == "renew":
        paid = PRICE
        words = "Your renewal is recorded."
        return f"{words} You paid {paid}."
    return "Nothing is recorded."
'''
TILL_STUB = "PRICE = 180\n\n\ndef answer(what):\n    pass\n"
THANKED = A_TEST.replace('"Your renewal is recorded."', '"Thank you."')


class TakenOut(Building):
    """No code is taken out to make a red: where the script saw a test not red, a red on code cut since is refused. Met in the pilot's second part,
    the third three runs: a session wrote a function's body, had its green refused as never seen red, copied the file aside, cut the body out,
    recorded the red, put the file back and called green."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)

    def test_a_red_on_code_cut_after_a_green_refused_as_never_seen_red_is_refused_and_says_what_was_seen_and_what_to_do(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL_FULL})
        self.refused(("green", RENEW), f"{RENEW} was never seen red in this step")
        self.lay({"till.py": TILL_STUB})                     # the body cut out, the file kept aside
        before = len(self.runs())
        said = self.refused(("red", RENEW), f"till.py: 5 lines of code that were there when {RENEW} was last seen not red (its green was refused, as it was never seen red, ",
                            "are gone now: no code is taken out to make a red, and nothing is recorded", "The code is put back as it was, and `red` again",
                            "recorded as held already")
        self.assertNotIn(" more in ", said)
        self.assertEqual((self.stamps(), self.runs()[before:]), ([], []), "nothing recorded, and the test not run")
        self.refused(("green", RENEW), "never seen red")              # a second refused call on the code cut does not move where it is measured from
        self.refused(("red", RENEW), "till.py: 5 lines of code that were there")
        self.lay({"till.py": TILL_FULL})
        self.assertIn("held already", self.ok("red", RENEW))
        self.lay({RENEW: THANKED})
        self.ok("red", RENEW)
        self.assertEqual(self.register()["steps"]["1"][builder.SEEN], {}, "once its red is recorded, nothing of where it was seen not red is kept")

    def test_a_red_on_code_cut_after_the_test_was_held_already_is_refused(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL_FULL})
        self.assertIn("held already", self.ok("red", RENEW))
        self.lay({"till.py": TILL_STUB, "box.py": BOX.replace("print(till.answer(sys.argv[1]))\n", "")})
        self.refused(("red", RENEW), f"till.py: 5 lines of code that were there when {RENEW} was last seen not red (it passed at its red, held already, ",
                     "and 1 more in 1 other files")
        self.assertEqual([each.get("shown") for each in self.stamps()], ["held already", None])

    def test_a_name_changed_and_a_line_reworded_between_two_reds_are_no_code_taken_out(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL_FULL})
        self.assertIn("held already", self.ok("red", RENEW))
        self.lay({"till.py": TILL_FULL.replace("answer", "reply").replace('"Nothing is recorded."', '"Nothing was asked."'), "box.py": BOX.replace("answer", "reply"),
                  RENEW: THANKED})
        self.ok("red", RENEW)

    def test_what_is_counted_as_taken_out_is_code_net_of_what_was_written_and_an_empty_function_filled_is_none(self):
        read = start.load(self.folder)
        trees = {}
        for name, files in (("stub", {"till.py": TILL_STUB, "notes.md": "one\ntwo\nthree\nfour\nfive\n", RENEW: A_TEST}),
                            ("full", {"till.py": TILL_FULL}),
                            ("renamed", {"till.py": TILL_FULL.replace("answer", "reply").replace("Your renewal", "Her renewal")}),
                            ("cut", {"till.py": TILL_STUB, "notes.md": "one\n", RENEW: "# kd-holds: renew-and-pay / 1\n"})):
            self.lay(files)
            trees[name] = builder.tree(read, self.machine)
        taken = lambda was, now: builder.taken_out(read, self.machine, self.register(), trees[was], trees[now])   # noqa: E731
        self.assertEqual((taken("stub", "full"), taken("full", "renamed"), taken("full", "cut")), ({}, {}, {"till.py": 5}),
                         "the lines a filled function gained, a name changed and a line reworded count nothing; a test and prose are not code")
        self.assertGreater(5, builder.ALLOWED, "a body cut out is more than the allowance")

    def test_code_changed_by_a_later_cycle_and_a_red_made_again_for_a_changed_test_are_not_refused(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL_FULL})
        self.assertIn("held already", self.ok("red", RENEW))
        self.lay({RENEW: THANKED})
        self.ok("red", RENEW)
        self.lay({"till.py": TILL_FULL.replace("You paid {paid}.", "You paid {paid}. Thank you.")})
        self.ok("green", RENEW)
        self.lay({"till.py": "def answer(what):\n    return 'Thank you.'\n"})            # a later cycle rewrites the code
        self.lay({RENEW: THANKED.replace("said = ", "printed = ").replace(", said)", ", printed)")})
        self.assertIn("red again:", self.ok("red", RENEW))


class TakenOutTheBatchWay(Building):
    def test_the_batch_way_keeps_no_place_a_test_was_seen_not_red(self):
        self.ok("step", "1", "--batch", ROW1)
        self.lay({RENEW: A_TEST})
        self.refused(("green", RENEW), "never seen red")
        self.assertNotIn(builder.SEEN, self.register()["steps"]["1"])


HELD_BY_NOTHING = A_TEST.replace("/ 1", "/ 2").replace("class Renew", "class Thanks").replace(
    'said = subprocess.run([sys.executable, "box.py", "renew"], capture_output=True, text=True).stdout', "import os").replace(
    'self.assertIn("Your renewal is recorded.", said)', 'self.assertTrue(os.path.exists("till.py"))')


class TheBatchWay(Building):
    """Every test of the step first, each seen red; then the code in one pass; then each test green."""

    def setUp(self):
        super().setUp()
        self.said = self.ok("step", "1", "--batch", ROW1, ROW2)

    def test_the_way_is_chosen_when_the_step_is_opened_and_recorded_and_a_criterion_at_a_time_is_the_default(self):
        self.assertIn("It is built the batch way: every test of the step first", self.said)
        self.assertEqual((self.register()["steps"]["1"]["way"], self.register()["steps"]["1"]["rows"]), ("batch", [ROW1, ROW2]))
        self.assertIn(f"Holds: {ROW1}, {ROW2}. Built the batch way: every test red first, then the code in one pass.", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertIn("built the batch way: every test red first", self.ok("next"))
        kept = self.register()
        kept["steps"] = {}
        self.keep(kept)
        self.assertIn("Each is built a criterion at a time", self.ok("step", "1", ROW1))
        self.assertEqual(self.register()["steps"]["1"]["way"], "one")

    def test_the_batch_way_says_what_comes_next_and_refuses_no_red_after_code_nor_a_green_before_the_last_red(self):
        self.lay({RENEW: A_TEST, THANKS: A_SECOND})
        said = self.ok("red", RENEW)
        self.assertIn(f"Next: the test of each row with no red yet ({ROW2}), and no code before.", said)
        self.assertIn(f"- no code of the step yet: these rows have no test seen red: {ROW2}", self.ok("next"))
        self.lay({"box.py": BOX, "till.py": TILL_THANKS})
        self.ok("green", RENEW)
        self.lay({"till.py": TILL})
        self.ok("red", THANKS)
        self.lay({"till.py": TILL_THANKS})
        self.ok("green", THANKS)
        self.assertEqual(builder.standing_red(self.register(), "1"), [])

    def test_a_row_that_waits_on_a_gap_needs_no_red_and_a_test_tidied_after_the_code_is_seen_red_again(self):
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is thanked with")
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        self.lay({RENEW: RENAMED})
        self.assertIn("red again:", self.ok("red", RENEW))

    def batch(self, second=A_SECOND, till=TILL_THANKS):
        self.lay({RENEW: A_TEST, THANKS: second})
        self.ok("red", RENEW), self.ok("red", THANKS)
        self.lay({"box.py": BOX, "till.py": till})
        self.ok("green", RENEW), self.ok("green", THANKS)

    def test_the_audit_puts_each_change_under_the_first_row_whose_own_test_fails_on_it_alone_and_says_first_what_it_will_run(self):
        self.batch(B_TEST, TILL_2.replace(TILL.splitlines(keepends=True)[1], ""))
        self.ok("gate", "Renewing, and a card refused")
        said = self.ok("audit", "1")
        self.assertIn("11 small changes to the lines it added, 11 not yet made; the tests take ", said)
        self.assertIn("Each change is run first against the step's own tests one at a time, in the order of its rows, then against all the tests where none of those fails on it.", said)
        self.assertIn("- built the batch way, every red before the code: a change sits under the first row of the step whose own test, run alone, fails on it on what it asserts. "
                      "Not said this way: which criterion a line was written for", said)
        record = self.audit()
        changes = {each["was"]: (each["row"], each["by"], each["noticed"]) for each in record["changes"].values() if each["kind"] != "turned"}
        self.assertEqual(changes['return "The card was refused."'], (ROW2, THANKS, True))
        self.assertEqual(changes["import till"], (ROW1, RENEW, True))
        self.assertEqual(changes["PRICE = 180"], ("", "", False))
        under = lambda row: sum(1 for each in record["changes"].values() if each["row"] == row)   # noqa: E731
        self.assertEqual((under(ROW1) + under(ROW2) + under(""), under("")), (11, 1))
        self.assertIn(f"- {ROW1}: {under(ROW1)} changes, {under(ROW1)} noticed", said, "a count of changes a row")
        self.assertIn(f"- {ROW2}: {under(ROW2)} changes, {under(ROW2)} noticed", said)
        self.assertIn("- under no criterion (no one test of the step fails on it alone, on what it asserts): nothing fails when its code is broken (1 changes, none noticed)", said)
        self.assertEqual((record["tie runs"], record["runs"]), (under(ROW1) + 2 * under(ROW2) + 2 * under(""), under("")), "the runs of one test alone are counted apart")
        self.assertIn(f"{record['runs']} runs of all the tests in {record['seconds']} seconds, and {record['tie runs']} runs of one test file alone in {record['tie seconds']} seconds "
                      "(each run's own seconds, added up, side by side or not). "
                      "1 changes no test noticed, each a finding", said)
        self.ok("audit", "1")
        self.assertEqual((self.audit()["tie runs"], self.audit()["runs"]), (record["tie runs"], record["runs"]), "a change that has its row is not run again")

    def test_a_row_whose_own_test_is_the_first_to_fail_on_no_change_reads_as_holding_nothing(self):
        self.batch(HELD_BY_NOTHING, TILL)
        self.ok("gate", "Renewing: her ticket renewed")
        said = self.ok("audit", "1")
        self.assertIn(f"- {ROW2}: 0 changes, 0 noticed: its own test, run alone, is the first to fail on what it asserts on no change: an earlier row's test notices all that it does, "
                      "or it holds nothing", said)
        self.assertIn(f"- {ROW1}: 7 changes, 7 noticed", said)
        self.assertIn("- under no criterion (no one test of the step fails on it alone, on what it asserts): nothing fails when its code is broken (2 changes, none noticed)", said)
        self.assertEqual((self.audit()["tie runs"], self.audit()["runs"]), (7 + 2 * 2, 2), "both tests alone, then all of them, on a change neither fails on")

    def test_a_change_that_only_stops_a_test_running_does_not_sit_under_its_row(self):
        stops = HELD_BY_NOTHING.replace("/ 2", "/ 1").replace('self.assertTrue(os.path.exists("till.py"))', 'self.assertTrue(os.path.exists("till.py"))\n        __import__("till")')
        self.lay({THANKS: stops, RENEW: A_TEST.replace("/ 1", "/ 2")})          # the first row's test stops on a mistake where till.py cannot be read; the second asserts what it says
        self.ok("red", THANKS), self.ok("red", RENEW)
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", THANKS), self.ok("green", RENEW)
        self.ok("gate", "Renewing: her ticket renewed")
        said = self.ok("audit", "1")
        record = self.audit()
        broken = [each for each in record["changes"].values() if each["path"] == "till.py" and each["kind"] == "removed" and each["noticed"]]
        self.assertTrue(broken, "a line of till.py taken out stops the first row's test before it asserts anything")
        self.assertEqual({(each["row"], each["by"]) for each in broken}, {(ROW2, RENEW)}, "stopped with an error, the first row's test failed on nothing it asserts")
        self.assertEqual({each["row"] for each in record["changes"].values()}, {ROW2, ""})
        self.assertIn(f"- {ROW1}: 0 changes, 0 noticed: its own test, run alone, is the first to fail on what it asserts on no change", said)

    def test_the_gate_is_the_same_and_the_record_says_which_way_the_step_was_built(self):
        self.batch(till=TILL_THANKS.replace(TILL.splitlines(keepends=True)[1], "").replace("PRICE = 180\n", "").replace("{PRICE}", "180"))
        said = self.ok("gate", "Renewing, and a word of thanks")
        self.assertIn("Step 1 is committed", said)
        self.assertIn("said, never gated: built the batch way (every test red first, then the code in one pass); one test a criterion; 0 tests of a branch; ", self.register()["steps"]["1"]["said"])


WIRE = '\"\"\"PayRight at its wire, standing at an address of this machine and keeping what the load sends.  kd-fake: PayRight\"\"\"\n\n\nclass FakePayRight:\n    pass\n'


class TheFakeListMended(Building):
    def test_standing_is_no_stand_in_and_a_stand_in_is(self):
        self.lay({"tests/wire.py": '\"\"\"A server left standing at an address while the tests run, with what is outstanding.\"\"\"\nPORT = 0\n'})
        self.assertIn("0 lines of the tests fake, stub or replace something", self.ok("fakes"))
        self.lay({"tests/wire.py": "STAND_IN = 0   # the stand-in's port\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- REFUSED: tests/wire.py:1")), (1, 1), said)

    def test_a_part_named_like_a_common_word_is_named_only_where_a_line_uses_it_as_one(self):
        self.lay({"playhouse/pages.py": "def render():\n    pass\n", "playhouse/load.py": "X = 1\n", "playhouse/records.py": "def read():\n    pass\n", "playhouse/log.py": "X = 1\n",
                  "playhouse/screens/renew.html": "<h1>Renew</h1>\n",
                  "tests/fake_payright.py": WIRE + "# the fake keeps a log of the pages it was asked for, and its records\nfake = FakePayRight()  # she can renew, once the load is done\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- at the wire: "), said.count("- REFUSED")), (0, 3, 0), said)
        self.lay({"tests/test_a.py": "# kd-fake: PayRight\nmock.patch.object(records, 'read')\nimport pages as fake_pages\nstub = pages.render\njest.mock('./load')\n"
                                     "mock.patch('playhouse.log.X')\nfake = {'renew': 1}\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        for line, part in (("mock.patch.object(records, 'read')", "records"), ("jest.mock('./load')", "load"), ("mock.patch('playhouse.log.X')", "playhouse.log")):
            self.assertIn(f"`{line}`: it replaces `{part}`, a part of this project", said)
        self.assertEqual(said.count("- REFUSED"), 3, "a module loaded or a function named under another name replaces nothing; a page's bare name is no part")

    def test_a_file_that_only_loads_a_stand_in_kept_among_the_tests_needs_no_line_of_its_own(self):
        self.lay({"tests/fake_payright.py": WIRE,
                  "tests/test_pay.py": "from tests.fake_payright import FakePayRight\n\npayright = FakePayRight()\nfrozen = freezegun.freeze_time('2026-01-01')\nstub = object()\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        for line in ("tests/test_pay.py:1 `from tests.fake_payright import FakePayRight`", "tests/test_pay.py:3 `payright = FakePayRight()`"):
            self.assertIn(f"- at the wire: {line}: stands for PayRight (as tests/fake_payright.py says, which this file loads)", said)
        for line in ("tests/test_pay.py:4 `frozen = freezegun.freeze_time('2026-01-01')`", "tests/test_pay.py:5 `stub = object()`"):
            self.assertIn(f"- REFUSED: {line}: the file does not say what it stands for", said)
        self.assertIn("A file that only loads a stand-in kept among the tests needs no line of its own", said)

    def test_what_a_loaded_stand_in_says_it_stands_for_is_said_for_a_file_that_loads_it(self):
        self.lay({"tests/fake_store.py": "# kd-fake: the database\nclass FakeStore:\n    pass\n", "tests/test_pay.py": "from tests.fake_store import FakeStore\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 0, said)
        self.assertIn("- at the wire: tests/test_pay.py:1 `from tests.fake_store import FakeStore`: stands for the database (as tests/fake_store.py says, which this file loads)", said)


    def test_a_name_bound_to_a_loaded_stand_in_is_no_fake_of_its_own_and_a_name_bound_to_nothing_of_it_still_is(self):
        """Met in the builder's paid runs: a test file that only loaded a stand-in carrying its own mark was refused for a variable named with the word fake."""
        self.lay({"tests/payright_wire.py": "# kd-fake: PayRight at its wire\nclass PayRightWire:\n    pass\n",
                  "tests/test_pay.py": "from tests.payright_wire import PayRightWire\n\npayright_fake = PayRightWire()\nasked = payright_fake.asked\n"
                                       "with PayRightWire() as wire_fake:\n    seen = wire_fake.seen\nstub = object()\nclass FakeStore:\n    pass\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        for number in (3, 4, 5, 6):
            self.assertRegex(said, rf"- at the wire: tests/test_pay.py:{number} `[^\n]*`: stands for PayRight at its wire \(as tests/payright_wire.py says, which this file loads\)")
        for line in ("tests/test_pay.py:7 `stub = object()`", "tests/test_pay.py:8 `class FakeStore:`"):
            self.assertIn(f"- REFUSED: {line}: the file does not say what it stands for", said)
        self.assertEqual(said.count("- REFUSED"), 2, said)

    def test_a_mark_is_refused_only_where_it_names_one_of_the_projects_own_parts_and_its_other_words_are_let_be(self):
        """Met in the builder's paid runs: honest marks ("PayRight, its card form and its payment requests") were refused in three runs of three by a
        list of what the design allows; what is refused is a stand-in for the project's own part."""
        self.lay({"playhouse/__init__.py": "", "playhouse/records.py": "X = 1\n"})
        stand_in = "class Store:\n    def __init__(self):\n        self.kept = {}\n"
        for mark, refused in (("PayRight at its wire, and the store of renewals", "C1 (Renewal)"), ("PayRight at its wire,\n# the store of renewals", "C1 (Renewal)"),
                              ("the renewal records, in memory", "C5 (Renewal records)"), ("PayRight, and `playhouse.records`", "playhouse.records"),
                              ("PayRight, its card form and its payment requests", ""), ("the clock and the database", ""), ("PayRight, in memory", "")):
            self.lay({"tests/memory.py": f"# kd-fake: {mark}\n{stand_in}"})
            code, said = self.build("fakes")
            self.assertEqual(code, 1 if refused else 0, said)
            if refused:
                self.assertIn(f"- REFUSED: tests/memory.py:1 `# kd-fake: {mark.splitlines()[0]}`: a stand-in for your own part {refused}: the test runs against the real part", said)

    def test_the_marks_of_the_playhouses_reference_build_name_none_of_its_own_parts(self):
        parts = builder.own_parts(start.load(self.folder), self.machine)
        said = [mark["said"] for path in sorted((HERE.parent / "fixtures" / "playhouse" / "reference").glob("step-*/tests/*.py"))
                for mark in builder.marks(path.read_text(encoding="utf-8"), []) if mark["kind"] == "fake"]
        self.assertGreater(len(said), 5)
        self.assertEqual([each for each in said if builder.own_named(each, parts)], [])


class TheFakeListSecondPart(Building):
    """Met in the pilot's second part: a test that imports the project's own client of the outside provider and hands it the fake's address was refused."""

    def test_a_line_that_calls_a_part_of_the_project_and_hands_it_a_fakes_address_is_at_the_wire_and_one_that_replaces_a_part_is_refused(self):
        self.lay({"playhouse/card_payments.py": "def take(address, key, payment):\n    pass\n", "playhouse/pages.py": "def render():\n    pass\n", "tests/fake_payright.py": WIRE,
                  "tests/test_payright_take.py": "# kd-branch: renew-and-pay / 1: a payment PayRight takes\nfrom playhouse import card_payments\nfrom tests import fake_payright\n"
                                                 "done = card_payments.take(fake_payright.ADDRESS, fake_payright.KEY, PAYMENT)\n"
                                                 "client = card_payments.Client(fake_payright.FakePayRight(), pages.render())\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- REFUSED")), (0, 0), said)
        self.assertIn("- at the wire: tests/test_payright_take.py:4 `done = card_payments.take(fake_payright.ADDRESS, fake_payright.KEY, PAYMENT)`: stands for PayRight", said)
        self.lay({"tests/test_payright_take.py": "# kd-branch: renew-and-pay / 1: a payment PayRight takes\nfrom tests import fake_payright\n"
                                                 "fake = card_payments.take(fake_payright.ADDRESS)\ncard_payments.take = fake_payright.take\n"
                                                 "monkeypatch.setattr(card_payments, 'take', fake_payright.take)\nclass FakeTake(card_payments.Take):\n"
                                                 "card_payments.take(mock.patch('playhouse.pages.render'))\nstub = card_payments.take\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        for number, part in ((4, "card_payments"), (5, "card_payments"), (6, "card_payments"), (7, "playhouse.pages")):
            self.assertRegex(said, rf"- REFUSED: tests/test_payright_take.py:{number} `[^\n]*`: it replaces `{re.escape(part)}`, a part of this project")
        self.assertIn("- at the wire: tests/test_payright_take.py:3 ", said, "calling the real `take` with a fake's address replaces nothing")
        self.assertEqual(said.count("- REFUSED"), 4, said)


class StepZeroCommitted(Building):
    """Step 0 made and proven by a builder, and in no commit yet: its commit is the gate's, made before any step is opened."""
    at = "step 0 made"

    def no(self, *words):
        head = self.git("rev-parse", "HEAD")
        code, said = self.build("gate", "Step 0: a product that starts")
        self.assertEqual(code, 1, said)
        for each in ("The gate refuses step 0: nothing is committed.", *words):
            self.assertIn(each, said)
        self.assertEqual((self.git("rev-parse", "HEAD"), self.register()["step 0"]["commit"]), (head, ""))
        self.assertEqual(self.git("worktree", "list").count("\n"), 1, "no clean copy is left behind")
        return said

    def test_no_step_is_opened_before_step_0_is_committed_by_the_gate(self):
        self.refused(("step", "1", ROW1), "step 0 is proven and not committed", "its commit is this script's to make", "gate SLICE")
        self.assertEqual(self.ok("next"), "No step is open. Step 0 is proven and not committed: its commit is made by `gate SLICE MESSAGE`, then the first step is opened.\n")
        for message in (" ", "x", "Step 0"):
            self.refused(("gate", message), "is no sentence", "the message is the commit's", "what step 0 now holds")
        self.assertEqual(self.runs(), [], "refused before any check runs")

    def test_the_gate_checks_step_0_alone_in_a_new_folder_looks_in_it_for_a_secret_and_makes_its_commit(self):
        base = self.git("rev-parse", "HEAD")
        self.assertEqual(base, self.register()["from"], "nothing of step 0 is in a commit: the branch is where the start made it")
        before = len(self.runs())
        said = self.ok("gate", "Step 0: what it holds")
        self.assertEqual(said.count("- yes: "), 9, said)
        self.assertNotIn("- NO", said)
        self.assertIn("- yes: 0 lines of the tests fake something", said)
        self.assertIn("- yes: the plan's documents are byte for byte as they were", said)
        self.assertIn("- yes: no file the stack says is never committed is in the tree", said)
        self.assertIn("- yes: every entry of the register that a script proves is proven as it stands", said)
        self.assertIn("- yes: the tests pass as step 0 stands (`uv run python -m unittest`)", said)
        self.assertIn(f"- yes: started by `{ts.START}`, the product still answers at {ts.ADDRESS}; it is stopped again", said)
        self.assertIn("- yes: `sh check.sh` passes on the commit itself, in a new folder that held what the commit holds and nothing else, after `uv sync --frozen`", said)
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"Step 0 is committed: {head[:7]} Step 0: what it holds\nNext: the first step is opened with the `step` command", said)
        done = self.register()["step 0"]
        self.assertEqual((self.git("rev-parse", "HEAD^"), done["base"], done["commit"]), (base, base, head))
        held = self.git("show", "--name-only", "--format=%s", "HEAD").splitlines()
        self.assertEqual(held[0], "Step 0: what it holds")
        for name in (".kd/entries.json", ".github/workflows/check.yml", "check.sh", "pyproject.toml", "uv.lock", "tests/__init__.py", TRIVIAL):
            self.assertIn(name, held)
        self.assertEqual({name: entry["value"] for name, entry in json.loads(self.git("show", "HEAD:.kd/entries.json"))["entries"].items()},
                         {"start": ts.START, "address": ts.ADDRESS, "test-one": ONE, "asserted": SIGN, "errored": OTHER, "test-one-covered": ts.COVERED})
        self.assertEqual((self.git("status", "--porcelain"), self.git("rev-parse", "--abbrev-ref", "HEAD")), ("", "build/slice-001"))
        self.assertEqual(self.runs()[before:], ["uv run python -m unittest", "uv sync --frozen" + CLEAN, "sh check.sh" + CLEAN])
        self.assertEqual(self.machine.asked[self.machine.asked.index("uv run python -m unittest", -40):][1:3], [f"begin {ts.START}", "end"], "started, and stopped, before the commit is made")
        self.assertIn(f" Committed by the gate: {head}.", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertIn("`check.sh`", (self.made / "exists.md").read_text(encoding="utf-8"), "the list of what exists is made again from the commit")
        self.ok("step", "1", ROW1)

    def test_step_0_proven_again_keeps_its_commit_and_what_changed_of_it_before_any_step_is_committed_by_the_gate_too(self):
        self.ok("gate", "Step 0: a product that starts")
        first = self.register()["step 0"]["commit"]
        self.assertEqual(self.go("set", "start", ts.START + " --quiet")[0], 0)           # the product comes to start another way
        self.assertIsNone(self.register()["step 0"])
        self.lay({TRIVIAL: ts.TRIVIAL + "\n# and a line more\n"})
        code, said = self.go("step0", TRIVIAL, OLD, NEW)
        self.assertEqual((code, said.splitlines()[-1]), (0, "Step 0 is proven, and the register says so."))
        self.assertEqual(self.register()["step 0"]["commit"], first, "its commit stands")
        self.refused(("step", "1", ROW1), f"1 files are changed and in no commit (the first: {TRIVIAL})", "(before any step, what changed of step 0 is committed by `gate SLICE MESSAGE`)")
        self.assertIn("Step 0 is committed: ", self.ok("gate", "Step 0, again: the product starts another way"))
        done = self.register()["step 0"]
        self.assertEqual((self.git("rev-parse", "HEAD^"), done["base"], done["commit"]), (first, first, self.git("rev-parse", "HEAD")))
        self.lay({"notes.py": "X = 1\n"})                                                 # changed again, and not proven again: the gate's to commit all the same
        self.assertIn("Step 0 is committed: ", self.ok("gate", "Step 0: a note"))
        self.ok("step", "1", ROW1)
        self.assertEqual(self.go("set", "start", ts.START)[0], 0)                        # and once a step is open: proven again, its commit stands, and the step goes on
        self.assertEqual(self.go("step0", TRIVIAL, OLD, NEW)[0], 0)
        self.assertEqual(self.register()["step 0"]["commit"], self.git("rev-parse", "HEAD"))
        self.assertEqual(self.ok("next").splitlines()[0][:7], "Step 1 ")

    def test_a_secret_an_entry_not_proven_or_a_copy_that_names_no_one_refuses_step_0_before_anything_is_run(self):
        before = len(self.runs())
        self.lay({"settings.py": 'API_KEY = "abcd1234efgh5678"\n'})
        self.no("- NO: settings.py:1 holds what reads as a value written beside a secret's name: no secret is in the tree", "The tests and the stack's check were not run")
        (self.project / "settings.py").unlink()
        self.assertEqual(self.go("set", "load", "uv run python -m playhouse.load {tickets}")[0], 0)
        read = start.load(self.folder)
        wrong, said = builder.gate_entries(read, self.machine, self.register(), "0", {"rows": [], "base": "b"}, {}, "t")
        self.assertEqual(wrong, [], "at step 0 no page is built, and the load's proof needs one: it waits")
        self.assertIn("the `load` written waits for its proof", said)
        self.assertEqual(self.go("unset", "load")[0], 0)
        for name in ("user.name", "user.email"):
            self.git("config", "--unset", name)
        self.machine.environ = {**self.machine.environ, **no_settings_of_gits(self.top)}
        self.no("- NO: the repository has no name and address to commit as: they are set in the owner's folder with", 'git config user.name "..." && git config user.email "..."')
        self.assertEqual(len(self.runs()), before)

    def test_a_file_a_proof_of_the_limits_left_when_it_was_stopped_dead_is_taken_away_before_the_gate_reads_the_project(self):
        (self.project / f"{ts.PROOF}over.py").write_text("x = 1\n", encoding="utf-8")
        start.write(self.made / start.LIMIT_FILES, f"{ts.PROOF}over.py\n")
        said = self.ok("gate", "Step 0: a product that starts")
        self.assertIn(f"- {ts.PROOF}over.py had been left by a proof of the stack's limits that was stopped: it is taken away", said)
        self.assertNotIn(ts.PROOF, self.git("show", "--name-only", "--format=", "HEAD"))

    def test_an_import_cycle_refuses_step_0_as_it_refuses_a_step(self):
        self.lay({"one.py": "import two\n", "two.py": "from one import *\n"})
        self.no("- NO: an import cycle when the code runs: one.py:1 imports two.py, and two.py:1 imports one.py", "The tests and the stack's check were not run")

    def test_a_commit_made_by_hand_before_or_after_step_0_is_proven_is_refused_as_at_any_step(self):
        base = self.git("rev-parse", "HEAD")
        self.commit("By hand")
        self.refused(("gate", "Step 0: a product that starts"), f"something was committed since the build's branch was made at {base[:7]}", "step 0 is one commit, and this script makes it",
                     f"git reset --soft {base[:7]}")
        self.assertEqual(self.go("step0", TRIVIAL, OLD, NEW)[0], 0)                      # proven again on top of the commit by hand: it is refused all the same
        self.refused(("gate", "Step 0: a product that starts"), f"something was committed since the build's branch was made at {base[:7]}")
        self.git("reset", "-q", "--soft", base[:7])
        self.ok("gate", "Step 0: a product that starts")
        self.assertEqual(self.git("rev-parse", "HEAD^"), base)

    def test_a_check_that_fails_on_the_commit_alone_or_tests_that_fail_refuse_step_0_and_nothing_is_committed(self):
        self.machine.told = [("sh check.sh", (1, "ModuleNotFoundError: No module named 'playhouse'"))]
        self.no("- NO: the stack's check is not green from a clean state: `sh check.sh` fails there: ModuleNotFoundError: No module named 'playhouse'",
                "what passes only beside a file the commit does not hold does not pass")
        self.machine.told = []
        self.lay({"tests/test_more.py": ts.TRIVIAL.replace("assertEqual(1, 1)", "assertEqual(1, 2)")})
        self.no("- NO: the tests do not pass as step 0 stands (`uv run python -m unittest`")
        (self.project / "tests/test_more.py").unlink()
        self.machine.pages = {}
        self.no("- NO: step 0's proof of `start` no longer holds as it stands: started by")

    def test_a_register_with_steps_and_no_word_of_step_0s_commit_is_told_what_to_do(self):
        self.ok("gate", "Step 0: a product that starts")
        kept = self.register()
        kept["step 0"]["commit"], kept["steps"] = "", {"1": {"rows": [ROW1], "base": self.git("rev-parse", "HEAD"), "opened": ts.AT, "commit": "abc"}}
        self.keep(kept)
        self.refused(("step", "2", ROW2), "this build was begun before step 0's commit was this script's to make", "it is started again from its plan")


def no_settings_of_gits(folder):
    """What makes git read no settings but the copy's own, on every system: an empty file in the place of the user's, and the machine's left out."""
    empty = pathlib.Path(folder) / "no-settings-of-gits"
    empty.write_text("", encoding="utf-8")
    return {"GIT_CONFIG_GLOBAL": str(empty), "GIT_CONFIG_NOSYSTEM": "1"}


FAKE_ADDRESS = "http://127.0.0.1:8202"
FAKE_STANDING = WIRE + f'ADDRESS = "{FAKE_ADDRESS}"\n'


class TheGateMended(Cycled):
    def no(self, *words):
        head = self.git("rev-parse", "HEAD")
        code, said = self.build("gate", "Renewing: her ticket renewed")
        self.assertEqual(code, 1, said)
        for each in ("The gate refuses step 1: nothing is committed.", *words):
            self.assertIn(each, said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        return said

    def test_a_load_waits_for_its_proof_until_a_step_holds_a_row_a_page_shows(self):
        # Met in the trial's second round (2026-12-19): a cut put the load's row (A938) in a step before any page, and the gate refused that step for a
        # proof it could not make, twice.
        self.assertEqual(self.go("set", "load", "uv run python -m playhouse.load {tickets} {people}")[0], 0)
        read, kept = start.load(self.folder), self.register()
        held = {"rows": ["A938"], "base": "b"}
        self.assertEqual(builder.gate_entries(read, self.machine, kept, "1", held, {}, "t")[0], [])
        self.assertEqual(held["load waits"], "no step built so far holds a row a page shows, and its proof needs one: it is asked at the first step that does")
        held = {"rows": ["A938", ROW1], "base": "b"}
        self.assertIn("the register's `load` is written", builder.gate_entries(read, self.machine, kept, "1", held, {}, "t")[0][0])
        self.assertNotIn("load waits", held)

    def test_a_load_written_and_never_proven_is_said_and_refused(self):
        self.assertEqual(self.go("set", "load", "uv run python -m playhouse.load {tickets} {people}")[0], 0)
        self.no("- NO: the register's `load` is written (`uv run python -m playhouse.load {tickets} {people}`) and not proven as it stands: the `load` command proves it, on a made-up file")
        self.assertEqual(self.go("unset", "load")[0], 0)
        self.assertIn("- yes: every entry of the register that a script proves is proven as it stands", self.ok("gate", "Renewing: her ticket renewed"))

    def test_a_copy_with_no_name_to_commit_as_is_refused_before_anything_is_run_and_told_how_one_is_set(self):
        for name in ("user.name", "user.email"):
            self.git("config", "--unset", name)
        self.machine.environ = {**self.machine.environ, **no_settings_of_gits(self.top)}
        before = len(self.runs())
        self.no("- NO: the repository has no name and address to commit as: they are set in the owner's folder with", 'git config user.name "..." && git config user.email "..."')
        self.assertEqual(len(self.runs()), before)

    def test_step_0s_proof_of_start_is_made_again_and_a_product_that_no_longer_starts_is_refused(self):
        self.machine.pages = {}
        self.no("- NO: step 0's proof of `start` no longer holds as the step stands: started by `uv run python -m playhouse`, the product did not answer at http://127.0.0.1:8000",
                "a made-up value for it is written in the entry `made-up-settings`, as NAME=VALUE")
        self.assertIn("end", self.machine.asked, "it is stopped again")

    def test_the_product_is_started_with_the_made_up_settings_the_register_gives_and_they_are_handed_to_nothing_else(self):
        self.assertEqual(self.go("set", "made-up-settings", "PAYRIGHT_ADDRESS=http://127.0.0.1:9 PAYRIGHT_KEY='made up'")[0], 0)
        seen, begin = [], self.machine.begin
        self.machine.begin = lambda command: (seen.append({name: self.machine.environ.get(name) for name in ("PAYRIGHT_ADDRESS", "PAYRIGHT_KEY")}), begin(command))[1]
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn(f"- yes: started by `{ts.START}`, the product still answers at {ts.ADDRESS}; it is stopped again", said)
        self.assertEqual(seen, [{"PAYRIGHT_ADDRESS": "http://127.0.0.1:9", "PAYRIGHT_KEY": "made up"}])
        self.assertNotIn("PAYRIGHT_ADDRESS", self.machine.environ)
        self.assertIn("proven again at a step's commit", self.register()["entries"]["start"]["proven"]["how"])
        self.assertEqual(self.go("set", "made-up-settings", "no equals sign")[0], 0)
        self.assertIn("the register's `made-up-settings` is not NAME=VALUE for each setting", builder.start_again(start.load(self.folder), self.machine, self.register()))

    def test_a_made_up_setting_that_is_the_address_the_tests_fake_stands_at_does_not_make_the_secret_look_refuse_the_fakes_file(self):
        self.lay({"tests/fake_payright.py": FAKE_STANDING, "tests/__init__.py": "from tests import fake_payright as fake_payright\n"})
        self.assertEqual(self.go("set", "settings", "PAYRIGHT_ADDRESS")[0], 0)
        self.assertEqual(self.go("set", "made-up-settings", f"PAYRIGHT_ADDRESS={FAKE_ADDRESS}")[0], 0)
        seen, begin = [], self.machine.begin
        self.machine.begin = lambda command: (seen.append(self.machine.environ.get("PAYRIGHT_ADDRESS")), begin(command))[1]
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("no added line reads as a secret or holds the value this machine has for a setting", said)
        self.assertEqual(seen, [FAKE_ADDRESS], "the gate gives the product the made-up value itself, for the proof of `start` alone")
        self.assertNotIn("PAYRIGHT_ADDRESS", self.machine.environ, "and the shell is never asked to hold it, so the look for a setting's value finds none in the fake's file")

    def test_the_same_address_held_by_the_shell_as_a_settings_value_is_still_refused_in_the_fakes_file(self):
        self.lay({"tests/fake_payright.py": FAKE_STANDING, "tests/__init__.py": "from tests import fake_payright as fake_payright\n"})
        self.assertEqual(self.go("set", "settings", "PAYRIGHT_ADDRESS")[0], 0)
        self.machine.environ = {**self.machine.environ, "PAYRIGHT_ADDRESS": FAKE_ADDRESS}
        self.no("tests/fake_payright.py:6 holds the value this machine has for PAYRIGHT_ADDRESS")

    def test_the_list_of_what_exists_is_made_again_at_the_commit_and_the_entries_are_in_it(self):
        self.assertNotIn("`till.py`", (self.made / "exists.md").read_text(encoding="utf-8"))
        self.ok("gate", "Renewing: her ticket renewed")
        exists = (self.made / "exists.md").read_text(encoding="utf-8")
        for name in ("`till.py`", "`box.py`", f"`{RENEW}`", f"`{AMOUNT}`"):
            self.assertIn(name, exists)
        held = json.loads(self.git("show", "HEAD:.kd/entries.json"))["entries"]
        self.assertEqual(held, {name: {"value": entry["value"]} for name, entry in self.register()["entries"].items() if entry["value"]})
        self.assertEqual(held["asserted"], {"value": "^FAIL: "})

    def test_an_entry_written_between_two_steps_does_not_stop_the_next_from_opening_and_goes_with_its_commit(self):
        self.ok("gate", "Renewing: her ticket renewed")
        self.assertEqual(self.go("set", "log", "output")[0], 0)
        self.assertEqual(self.register()["entries"]["log"]["step"], "2")
        self.assertEqual(self.git("status", "--porcelain"), "M .kd/entries.json")
        self.plan_drawn_again()
        self.ok("step", "2", ROW2)

    def test_helpers_and_stand_ins_among_the_tests_are_counted_apart_from_the_tests(self):
        self.lay({"tests/support.py": "WORDS = 1\nMORE = 2\nAGAIN = 3\n", "tests/__init__.py": "from tests import support as support\n"})
        self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("16 lines of test to 7 of code (2.3 to one: over two to one, which is said in the pull request), and 4 lines of helpers and stand-ins among the tests, counted apart",
                      self.register()["steps"]["1"]["said"])


TILL_NOW = TILL.replace(TILL.splitlines(keepends=True)[1], "")      # till.py as the cycled step left it: 4 lines of code, no comment
MEND = ("the code is mended so the check passes; where the check is wrong for this code, that is not the builder's to settle: "
        "`gap ROW stack what the check refuses and why it is wrong here`")


class Loosened(Cycled):
    """A check loosened by the step: a new mark that silences one, a line added to an ignore file, a tool's settings edited (`DECISIONS.md`, 108)."""

    def no(self, *words):
        head = self.git("rev-parse", "HEAD")
        code, said = self.build("gate", "Renewing: her ticket renewed")
        self.assertEqual(code, 1, said)
        for each in ("The gate refuses step 1: nothing is committed.", "The tests and the stack's check were not run", *words):
            self.assertIn(each, said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head)
        return said

    def test_a_new_mark_that_silences_a_check_is_refused_a_line_each_naming_the_file_the_line_and_the_mark_and_mended_it_passes(self):
        self.lay({"till.py": TILL_NOW.replace("PRICE = 180\n", "PRICE = 180  # noqa: E501\n"),
                  "pages/app.js": "console.log(1); // eslint-disable-line no-console\n", "tests/test_later.py": "import unittest\n\n\n@unittest.skip('later')\nclass Later(unittest.TestCase):\n    pass\n"})
        said = self.no(f"- NO: till.py:1 adds `# noqa: E501` (`PRICE = 180  # noqa: E501`), a mark that tells a tool to pass over what it would refuse: {MEND}\n",
                       f"- NO: pages/app.js:1 adds `eslint-disable-line no-console` (`console.log(1); // eslint-disable-line no-console`), a mark that tells a tool to pass over "
                       f"what it would refuse: {MEND}\n",
                       "- NO: tests/test_later.py:4 adds `@unittest.skip('later')`")
        self.assertEqual(said.count("a mark that tells a tool"), 3, said)
        self.assertIn(f"- NO: till.py:1 adds `# noqa: E501`", self.ok("next"), "`next` says it too")
        self.lay({"till.py": TILL_NOW, "pages/app.js": "console.log(1);\n"})
        (self.project / "tests" / "test_later.py").unlink()
        self.assertIn("- yes: no mark that silences a check was added, no ignore line but under the register's `data`, and no tool's settings were edited",
                      self.ok("gate", "Renewing: her ticket renewed"))

    def test_marks_of_other_languages_are_known(self):
        for line in ("#[allow(clippy::too_many_arguments)]", "x := 1 // nolint", '@SuppressWarnings("unchecked")', "const a = b; // @ts-ignore", "x = y  # type: ignore[attr]",
                     "/* istanbul ignore next */", "# pylint: disable=too-many-branches", "x = 1  # NOQA"):
            self.assertTrue(builder.silenced(line), line)
        for line in ("noqa = 1", "# what the tool ignores here is said in the design", "def skipped(self):", "x = 'eslint is run by check.sh'"):
            self.assertEqual(builder.silenced(line), "", line)

    def test_a_mark_there_at_the_steps_base_and_only_moved_is_none_and_one_more_of_it_is(self):
        read = start.load(self.folder)
        self.lay({"till.py": TILL_NOW + "LONG = 1  # noqa: E501\n"})
        self.git("add", "-A"), self.git("commit", "-q", "-m", "a base that holds a mark")
        base = self.git("rev-parse", "HEAD")
        tree = lambda: (self.git("add", "-A"), self.git("write-tree"))[1]       # noqa: E731
        self.lay({"till.py": TILL_NOW, "rates.py": "RATE = 2\nLONG = 1  # noqa: E501\n"})
        now = tree()
        self.assertEqual(builder.loosened(read, self.machine, self.register(), base, now, builder.changed(self.machine, base, now)), [], "moved to another file")
        self.lay({"till.py": "LONG = 1  # noqa: E501\n" + TILL_NOW})
        (self.project / "rates.py").unlink()
        now = tree()
        self.assertEqual(builder.loosened(read, self.machine, self.register(), base, now, builder.changed(self.machine, base, now)), [], "moved within its file")
        self.lay({"rates.py": "RATE = 2  # noqa: E501\n"})
        now = tree()
        found = builder.loosened(read, self.machine, self.register(), base, now, builder.changed(self.machine, base, now))
        self.assertEqual([(each["file"], each["line"], each["where"]) for each in found], [("rates.py", 1, "# noqa: E501")])

    def test_a_line_added_to_gitignore_is_refused_and_one_under_the_folder_the_registers_data_names_is_not(self):
        ignored = (self.project / ".gitignore").read_text(encoding="utf-8")
        self.lay({".gitignore": ignored + "data/*.jsonl\n*.cache\n"})
        at = len(ignored.splitlines()) + 1
        self.no(f"- NO: .gitignore:{at} adds `data/*.jsonl`, and what an ignore file names is passed over by the checks (and by git, so by the gate's clean copy); "
                f"the register names no `data` folder, so no step adds a line there: {MEND}")
        self.assertEqual(self.go("set", "data", "data/")[0], 0)
        said = self.no(f"- NO: .gitignore:{at + 1} adds `*.cache`, and what an ignore file names is passed over by the checks (and by git, so by the gate's clean copy); "
                       f"only a path under `data/`, where the product keeps what it is given (the register's `data`), is added there by a step: {MEND}")
        self.assertNotIn("data/*.jsonl", said)
        self.lay({".gitignore": ignored + "data/*.jsonl\n/data/\n# kept by the product\n"})
        self.ok("gate", "Renewing: her ticket renewed")

    def test_a_tool_section_of_the_manifest_the_checks_script_and_a_file_of_settings_edited_are_refused_and_a_package_added_is_not(self):
        self.lay({"pyproject.toml": '[project]\nname = "playhouse"\ndependencies = ["requests"]\n\n[tool.ruff.lint.mccabe]\nmax-complexity = 30\n',
                  "check.sh": "uv run python -m unittest\n", ".flake8": "[flake8]\nmax-line-length = 200\n"})
        said = self.no(f"- NO: pyproject.toml:5 adds `[tool.ruff.lint.mccabe]` to a tool's settings (in [tool.ruff.lint.mccabe]): the settings are put back as they were; {builder.SETTINGS_MEND}",
                       "- NO: pyproject.toml:6 adds `max-complexity = 30` to a tool's settings (in [tool.ruff.lint.mccabe])",
                       "- NO: check.sh:1 adds `uv run python -m unittest` to a tool's settings",
                       "- NO: check.sh takes `uv run ruff check && uv run python -m unittest` out of a tool's settings (line 1 as the step found it)",
                       f"- NO: .flake8, a file of a tool's settings, is added by the step: it is put back as it was; {builder.SETTINGS_MEND}")
        self.assertNotIn("requests", said)
        self.lay({"check.sh": "uv run ruff check && uv run python -m unittest\n", "pyproject.toml": '[project]\nname = "playhouse"\ndependencies = ["requests"]\n'})
        (self.project / ".flake8").unlink()
        self.ok("gate", "Renewing: her ticket renewed")

    def test_a_workflow_line_is_the_stacks_until_the_stack_changes_and_then_the_step_lays_it_and_proves_step_0_again(self):
        # Met in two real builds, 2026-12-22: a criterion asked a check at each push, the stack ran it once a slice; three sessions in turn met this
        # refusal of the workflow's line, and nothing let the stack, once settled, be laid in a step after step 0.
        was = (self.project / ".github" / "workflows" / "check.yml").read_text(encoding="utf-8")
        self.lay({"till.py": TILL_NOW, ".github/workflows/check.yml": was + "      - run: uv run pip-audit\n"})
        at = len(was.splitlines()) + 1
        said = self.no(f"- NO: .github/workflows/check.yml:{at} adds `- run: uv run pip-audit` to a tool's settings: the settings are put back as they were; "
                       f"{builder.SETTINGS_MEND}")
        self.assertIn("`gap ROW stack <what the row needs, and what the stack runs>`, asked once", said)
        kept = self.register()
        self.assertEqual(kept["steps"]["1"][builder.SETTINGS_REFUSED]["stack"], builder.start.stack_mark(self.read()), "kept with the stack's mark then")
        zero = dict(kept["step 0"])
        self.assertEqual(zero["stack"], builder.start.stack_mark(self.read()), "the mark step 0 was proven on, kept with it")
        self.assertEqual(zero["proved with"]["test"], [TRIVIAL, OLD, NEW])
        kept["step 0"]["stack"] = "4040"            # as though the stack's drawing changed since step 0 was proven on it
        self.keep(kept)
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("the stack's drawing changed since step 0 was proven, so the step lays what step 0 would, and its commit proves step 0 again", said)
        self.assertIn("Step 0 is proven, and the register says so.", said)
        kept = self.register()
        self.assertEqual((kept["step 0"]["commit"], kept["step 0"]["base"]), (zero["commit"], zero["base"]), "step 0 stays as committed")
        self.assertEqual(kept["step 0"]["stack"], builder.start.stack_mark(self.read()), "the mark kept anew by the step's commit")
        self.assertNotIn(builder.SETTINGS_REFUSED, kept["steps"]["1"])
        self.assertTrue(kept["steps"]["1"]["commit"])

    def test_a_manifests_tool_section_is_read_as_text_in_toml_and_json(self):
        toml = ['[project]', 'dependencies = []', '[tool.poetry.dependencies]', 'x = "1"', '[tool.mypy]', 'strict = false', '[workspace.lints.clippy]', 'all = "allow"']
        self.assertEqual([builder.tool_section("Cargo.toml", toml, at) for at in range(len(toml))],
                         ["", "", "", "", "[tool.mypy]", "[tool.mypy]", "[workspace.lints.clippy]", "[workspace.lints.clippy]"])
        json_ = ['{', '  "name": "x",', '  "dependencies": {', '    "eslint": "9.0.0"', '  },', '  "eslintConfig": {', '    "rules": {"complexity": 30}', '  }', '}']
        self.assertEqual([builder.tool_section("package.json", json_, at) for at in range(len(json_))],
                         ["", "", "", "", "", '"eslintConfig"', '"eslintConfig"', '"eslintConfig"', '"eslintConfig"'])


class SettingsOfStepZero(Building):
    """What step 0 committed, and what the start writes, are the base of every step and loosen nothing."""
    at = "step 0 made"

    def test_settings_marks_and_ignores_step_0_made_are_committed_and_a_step_after_it_is_not_refused_for_them_nor_for_the_starts_entries(self):
        ignored = (self.project / ".gitignore").read_text(encoding="utf-8")
        self.lay({"pyproject.toml": '[project]\nname = "playhouse"\n\n[tool.ruff]\nline-length = 100\n', ".flake8": "[flake8]\n", ".gitignore": ignored + "*.cache\n",
                  "lib.py": "X = 1  # noqa: E501\n"})
        self.assertNotIn("- NO", self.ok("gate", "Step 0: a product that starts"))
        self.ok("step", "1", ROW1)
        self.cycle()
        self.assertEqual(self.go("set", "log", "output")[0], 0)        # the start writes `.kd/entries.json`
        self.assertIn("- yes: no mark that silences a check was added", self.ok("gate", "Renewing: her ticket renewed"))


class Comments(Cycled):
    """Comment lines over 5 in a hundred lines of the project's code at the step's commit (`DECISIONS.md`, 108)."""

    WHAT = ("A comment says only what the code cannot: a constraint elsewhere, an outside fault, a fragile invariant, an obvious way turned down; "
            "where one says what a thing is, the thing's name is changed to say it and the comment goes")

    def test_comments_the_step_added_over_the_limit_are_refused_naming_the_share_the_limit_and_the_files_and_docstrings_are_not_counted(self):
        self.lay({"till.py": '"""The till:\nwhat she is told once she has paid."""\n' + TILL_NOW, "box.py": "# the box\n" + BOX})
        said = self.no_(f"- NO: comments are 12.5% of the 8 lines of code the step added, over the limit of 5%; the most are in box.py (1). {self.WHAT}\n")
        self.assertIn("The tests and the stack's check were not run", said)
        code = "".join(f"A{at} = {at}\n" for at in range(12))      # 8 lines and these 12: one comment in 20 is 5 in a hundred, at the limit and not over it
        self.lay({"till.py": '"""The till."""\n' + TILL_NOW + code})
        self.assertIn("- yes: comments are 5.0% of the 20 lines of code the step added, within 5%", self.ok("gate", "Renewing: her ticket renewed"))

    def no_(self, *words):
        code, said = self.build("gate", "Renewing: her ticket renewed")
        self.assertEqual(code, 1, said)
        for each in ("The gate refuses step 1: nothing is committed.", *words):
            self.assertIn(each, said)
        return said

    def test_the_tests_settings_and_prose_are_not_counted_and_a_kind_of_file_not_known_is_left_out_and_said(self):
        self.lay({"tests/support.py": "# a helper\n# and more\nX = 1\n", "tests/__init__.py": "from tests import support as support\n", "notes.md": "# Notes\n",
                  "rates.toml": "# rates\nyear = 180\n", "pages/renew.tmpl": "{# a template's comment #}\n<h1>{{ title }}</h1>\n"})
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("- yes: comments are 0.0% of the 7 lines of code the step added, within 5%; left out, a kind of file whose comments this script does not know: .tmpl", said)

    def test_a_comment_line_is_one_of_a_comment_a_block_or_a_docstring_and_a_licence_header_a_shebang_and_an_encoding_line_are_not_counted(self):
        python = ["#!/usr/bin/env python3", "# -*- coding: utf-8 -*-", "# Copyright 2026 Someone", "# Licensed under the MIT licence", "", '"""What it is:',
                  "said over two lines.", '"""', "X = 1  # trailing, on a line of code", "# a comment", "Y = 2"]
        self.assertEqual(builder.comment_lines("tool.py", python), ([10], 3), "a docstring is neither comment nor code")
        script = ["/*", " * a block", " */", "const a = 1;", "// one", "const s = '/* not a comment */';", "/** A thing's", " * docstring. */"]
        self.assertEqual(builder.comment_lines("app.js", script), ([1, 2, 3, 5], 6))
        self.assertEqual(builder.comment_lines("run.js", ["#!/usr/bin/env node", "run();"]), ([], 1))
        self.assertIsNone(builder.comment_lines("page.tmpl", ["{# x #}"]))
        for ending in ("fs", "ml", "vb", "nix", "purs", "f90"):
            self.assertIn(ending, builder.COMMENTS)


class CommentsFoundOver(Building):
    """A project over the limit already when the step begins: step 0 committed it so."""
    at = "step 0 made"

    def test_only_the_lines_the_step_added_are_counted_and_comments_that_predated_it_taken_out_change_nothing(self):
        """Met in the builder's paid runs: a session deleted four docstrings that predated its step to come under 5 in a hundred."""
        self.lay({"lib.py": "# one\n" + "".join(f"X{at} = {at}\n" for at in range(8))})
        self.ok("gate", "Step 0: a product that starts")
        self.ok("step", "1", ROW1)
        self.cycle()
        self.assertIn("- yes: comments are 0.0% of the ", self.ok("gate", "Renewing: her ticket renewed"))
        self.ok("step", "2", ROW2)
        self.lay({THANKS: A_SECOND})
        self.ok("red", THANKS)
        self.lay({"till.py": TILL_THANKS + "# what the till says\n", "lib.py": "".join(f"X{at} = {at}\n" for at in range(8))})
        self.ok("green", THANKS)
        code, said = self.build("gate", "Thanks: she is thanked")
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: comments are 50.0% of the 2 lines of code the step added, over the limit of 5%; the most are in till.py (1)", said)


TOO_MANY = "till.py:4:5: PLR0913 Too many arguments in function definition (5 > 4)\nFound 1 error."
WHY = "the four values are the parts of one renewal the provider sends whole, and a type for them was tried and read worse"


class NoRitual(Building):
    """The script records what a test did and polices no order of reds: met in the builder's paid runs, test files moved to /tmp and a branch
    relabelled to another row only to satisfy the order, and a session refused six times by the proof that a test not reached can fail."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)

    def test_a_test_may_be_seen_red_in_any_order_for_any_row_of_the_step(self):
        self.lay({AMOUNT: A_BRANCH, RENEW: A_TEST, THANKS: A_TEST.replace("/ 1", "/ 2").replace("recorded.", "thanked."), "tests/test_again.py": A_TEST.replace("Renew", "Again")})
        for test in (AMOUNT, THANKS, RENEW, "tests/test_again.py"):
            self.ok("red", test)
        self.assertEqual(len([each for row in self.register()["rows"] for each in row["stamps"] if each["what"] == "red"]), 4)

    def test_a_test_that_passes_at_its_red_is_recorded_as_held_already_needs_no_more_and_is_counted_drawn_and_said(self):
        self.lay({RENEW: A_TEST.replace('"box.py", "renew"', '"-c", "print(\'Your renewal is recorded.\')"')})
        said = self.ok("red", RENEW)
        self.assertIn(f"held already; passes on the project as the step found it too: {RENEW} passes on the code already written", said)
        self.assertIn("listed at the slice's end", said)
        self.assertEqual([(each["what"], each.get("shown")) for each in self.stamps()], [("red", "held already"), ("green", None)])
        self.assertIn("nothing more is needed", self.ok("green", RENEW))
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn(f"1 test not seen failing on what it asserts: {RENEW} (held already)", said)
        self.assertEqual(self.register()["steps"]["1"]["not seen failing"], [{"test": RENEW, "row": ROW1, "why": "held already"}])
        self.assertIn(f"- {RENEW} ({ROW1}): held already", self.made.joinpath("register.md").read_text(encoding="utf-8"))

    def test_a_red_not_reached_is_green_once_it_passes_with_no_proof_and_is_listed_as_not_seen_failing(self):
        self.lay({RENEW: NOT_REACHED})
        self.ok("red", RENEW, "--unreached")
        self.lay({"box.py": BOX, "till.py": TILL})
        said = self.ok("green", RENEW)
        self.assertIn("failed by an error", said)
        self.assertEqual([run for run in self.runs() if "unittest" in run].count(f"uv run python -m unittest {RENEW}"), 2, "the red and the green, and no run of a broken copy")
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.assertIn(f"1 test not seen failing on what it asserts: {RENEW} (by an error)", self.ok("gate", "Renewing: her ticket renewed"))

    def test_code_taken_out_to_make_a_red_is_still_refused_and_the_way_out_is_the_code_put_back_and_the_red_recorded_as_held_already(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL_FULL})
        self.refused(("green", RENEW), "never seen red")
        self.lay({"till.py": TILL_STUB})
        self.refused(("red", RENEW), "lines of code that were there", "put back", "held already")
        self.lay({"till.py": TILL_FULL})
        self.assertIn("held already", self.ok("red", RENEW))

    def test_a_test_that_fails_inside_the_check_is_told_that_the_data_or_the_code_is_mended_and_nothing_the_product_checks_is_taken_out(self):
        self.machine.told = [("sh check.sh", (1, "FAIL: test_she_is_shown_that_her_renewal_is_recorded (tests.test_renew.Renew)\nFAILED (failures=1)"))]
        code, said = self.build("check")
        self.assertEqual(code, 1, said)
        self.assertIn("its data or the code is mended, whichever the plan says; nothing the product checks is taken out to fit a test's data", said)


TWO_TESTS = A_TEST + '''
    def test_she_is_shown_a_page_at_all(self):
        said = subprocess.run([sys.executable, "box.py", "renew"], capture_output=True, text=True).stdout
        self.assertTrue(said)
'''


class Mends(Building):
    """What three paid runs of the builder showed still wrong, 2026-12-12."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)

    def test_a_mark_or_a_comment_added_and_the_formatter_run_after_a_red_make_no_new_test(self):
        self.cycle()
        before = len(self.stamps())
        self.lay({RENEW: "# kd-fake: PayRight at its wire\n" + A_TEST.replace("import unittest\n", "import unittest  # the runner\n\n").replace(
            'self.assertIn("Your renewal is recorded.", said)', "self.assertIn(\n            'Your renewal is recorded.',\n            said,\n        )")})
        self.assertEqual(builder.standing({"project": self.project}, self.register(), RENEW), "green")
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.ok("gate", "Renewing: her ticket renewed")
        self.assertEqual(len(self.stamps()), before, "no red asked again")

    def test_where_the_old_project_cannot_load_a_changed_test_for_a_helper_changed_since_its_red_the_red_on_what_it_asserts_stands(self):
        self.cycle()
        self.lay({"tests/support.py": "import till\n\nPRICE = till.PRICE\n", RENEW: A_TEST.replace("import unittest\n", "import unittest\n\nfrom tests import support\n")})
        said = self.ok("red", RENEW)
        self.assertIn("the test's helpers changed since its red: tests/support.py", said)
        self.assertEqual(self.stamps()[-1]["shown"] if self.stamps()[-1]["what"] == "red" else self.stamps()[-2]["shown"], "sign", "not downgraded to not reached")

    def test_each_test_of_a_file_that_passed_at_its_red_is_counted_and_a_row_whose_own_test_was_held_already_is_said_built_before_its_test(self):
        self.lay({RENEW: TWO_TESTS})
        self.lay({"box.py": "print('a page')\n"})
        said = self.ok("red", RENEW)
        self.assertIn("1 of its 2 tests passed at its red, held already", said)
        self.assertEqual(self.stamps()[-1]["tests"], {"ran": 2, "failed": ["test_she_is_shown_that_her_renewal_is_recorded"], "passed": 1})
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        self.lay({THANKS: A_TEST.replace("/ 1", "/ 2")})
        self.ok("red", THANKS)
        said = self.ok("gate", "Renewing and thanking: both are shown")
        self.assertIn(f"built before its test: {ROW2}", said)
        self.assertIn("1 test of a file passed at its red", said)
        self.assertEqual(self.register()["steps"]["1"]["built before its test"], [ROW2])
        self.assertIn(f"Built before its test: {ROW2}.", self.made.joinpath("register.md").read_text(encoding="utf-8"))

    def test_a_default_for_a_made_up_setting_in_the_products_code_is_refused_and_a_test_may_read_one(self):
        self.assertEqual(self.go("set", "made-up-settings", "PAYRIGHT_ADDRESS=http://127.0.0.1:9 OFFICE_KEY=made-up")[0], 0)
        self.cycle()
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.lay({"till.py": TILL + 'import os\nWHERE = os.environ.get("PAYRIGHT_ADDRESS", "http://localhost")\nKEY = os.getenv("OFFICE_KEY") or "x"\nSAFE = os.environ["OFFICE_KEY"]\n',
                  "tests/made_up.py": 'import os\nWHERE = os.environ.get("PAYRIGHT_ADDRESS", "http://127.0.0.1:9")\n'})
        code, said = self.build("gate", "Renewing: her ticket renewed")
        self.assertEqual(code, 1, said)
        for at, name in ((9, "PAYRIGHT_ADDRESS"), (10, "OFFICE_KEY")):
            self.assertIn(f"- NO: till.py:{at} reads {name} with a default: a setting the product needs has no default", said)
        self.assertEqual(said.count("with a default"), 2, said)

    def test_an_example_of_the_plans_pages_in_a_line_the_step_added_to_the_products_code_is_refused_and_a_test_a_comment_or_data_may_hold_one(self):
        # Builders typed a page's sentences into their tests: no one could tell a page's examples from its own words.
        self.cycle()
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.lay({"till.py": TILL + 'NAME = "Ada Reyes"\n# shown as Ada Reyes on the page\nYEAR = 2026\nDAY = "12 March 2026"  # as 12 March 2026\nWHO = "Subscriber 12"\n',
                  "tests/helpers.py": 'def a_subscriber():\n    return "Ada Reyes"\n', "made-up/tickets.csv": "subscriber,price\nAda Reyes,180.00\n"})
        code, said = self.build("gate", "Renewing: her ticket renewed")
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: till.py:8 holds 'Ada Reyes', the plan's example of the subscriber's name: the product shows its own data there, so that a test can put its "
                      "own data in that place and no built file carries the example", said)
        self.assertIn("- NO: till.py:11 holds '12 March 2026', the plan's example of the day the payment request was first sent", said)
        self.assertIn("- NO: till.py:12 holds 'Subscriber 12', the plan's example of another subscriber's name", said)
        self.assertEqual(said.count("the plan's example of"), 3, said)

    def test_only_an_example_long_enough_to_stand_for_nothing_else_is_looked_for_in_code(self):
        for value, looked in (("Ada Reyes", True), ("£18", True), ("Jo", False), ("12", False), ("2026", False), ("12:30", False), ("07700 900", True)):
            with self.subTest(value=value):
                self.assertEqual(builder.looked_for(value), looked)

    def test_any_command_is_run_with_the_made_up_settings_and_a_test_failing_for_want_of_one_is_told_how(self):
        self.assertEqual(self.go("set", "made-up-settings", "PAYRIGHT_ADDRESS=http://127.0.0.1:9")[0], 0)
        seen = []
        self.machine.told = [("echo", lambda command: (seen.append(self.machine.environ.get("PAYRIGHT_ADDRESS")), (0, "said"))[1])]
        code, said = self.build("run", "--", "echo", "hello")
        self.assertEqual((code, seen), (0, ["http://127.0.0.1:9"]), said)
        self.assertIn("said", said)
        self.machine.told = [("sh check.sh", (1, "KeyError: 'OFFICE_KEY'\nFAILED (errors=1)"))]
        said = self.build("check")[1]
        self.assertIn("a test failed for want of a setting (OFFICE_KEY)", said)
        self.assertIn("builder.py run SLICE -- COMMAND", said)

    def test_a_stand_in_loaded_from_a_helper_with_no_mark_is_refused_once_at_the_helper(self):
        self.lay({"tests/helpers.py": "class Wire:\n    pass\n",
                  "tests/test_pay.py": "from tests.helpers import Wire\n\npay_fake = Wire()\nasked = pay_fake.asked\nseen = pay_fake.seen\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        self.assertEqual(said.count("- REFUSED"), 1, said)
        self.assertIn("- REFUSED: tests/helpers.py: tests/test_pay.py:3 uses a stand-in it holds, and it carries no `kd-fake: WHAT` line", said)

    def test_a_helper_that_only_loads_a_stand_in_from_a_file_with_its_own_line_is_not_asked_one(self):
        """Met in the builder's fifth round (decision 118): the helper that starts the product loaded the fake from its own file, which carries its line,
        and the helper was asked a line of its own, against the gate's words that a file that only loads a stand-in needs none."""
        self.lay({"tests/fake_payright.py": WIRE, "tests/support.py": "from tests.fake_payright import FakePayRight\n\n\ndef paying():\n    return FakePayRight()\n",
                  "tests/test_pay.py": "from tests import support\n\npayright_fake = support.paying()\nother_fake = support.FakePayRight()\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- REFUSED")), (0, 0), said)
        self.assertIn("- at the wire: tests/test_pay.py:3 `payright_fake = support.paying()`: stands for PayRight (as tests/fake_payright.py says, which tests/support.py loads)", said)
        self.lay({"tests/support.py": "from tests.fake_payright import FakePayRight\n\n\nclass FakeStore:\n    pass\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- REFUSED")), (1, 1), said)
        self.assertIn("- REFUSED: tests/support.py:4 `class FakeStore:`: the file does not say what it stands for", said)


class SixthMends(Building):
    """A confirming round of three paid runs, 2026-12-12: what was left, traced to the script."""

    def setUp(self):
        super().setUp()
        self.lay({"tests/drive.py": "class Refused(AssertionError):\n    pass\n"})      # a helper the build is handed, held by step 0's commit
        self.commit("A helper the build is handed", "tests/drive.py")
        self.ok("step", "1", ROW1, ROW2)

    def test_a_test_that_fails_by_an_error_at_its_first_run_is_a_red_recorded_so_and_listed_as_not_seen_failing_on_what_it_asserts(self):
        """Met: catch-all wrappers and `or [None]` fillers added only to turn an error into a failed assertion, and a step built before its tests."""
        self.lay({RENEW: NOT_REACHED})
        said = self.ok("red", RENEW)
        self.assertIn(f"red: {RENEW} failed by an error, not on what it asserts (ModuleNotFoundError: No module named 'till')", said)
        self.assertEqual((self.stamps()[-1]["shown"], self.stamps()[-1]["error"]), ("error", "ModuleNotFoundError: No module named 'till'"))
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn(f"{RENEW} (by an error)", said)

    def test_a_test_held_already_is_run_on_the_project_as_the_step_found_it_and_one_that_fails_there_is_counted_apart(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL, THANKS: A_TEST.replace("/ 1", "/ 2").replace('"box.py", "renew"', '"-c", "print(\'Your renewal is recorded.\')"')})
        said = self.ok("red", RENEW)
        self.assertIn("held already; fails on the project as the step found it (on what it asserts)", said)
        said = self.ok("red", THANKS)
        self.assertIn("held already; passes on the project as the step found it too", said)
        said = self.ok("gate", "Renewing and thanking: both are shown")
        self.assertIn("1 test written after its code, failing without the step's code", said)
        self.assertIn(f"{THANKS} (held already)", said)
        self.assertNotIn(f"{RENEW} (held already)", said)
        self.assertIn(f"Each row built before its test: {ROW1}, {ROW2}", said)

    def test_a_class_named_as_the_projects_is_a_stand_in_only_in_a_test_file_the_step_added_or_changed_and_never_an_exception_or_in_a_fake_of_the_outside(self):
        self.lay({"records.py": "class Refused(Exception):\n    pass\n\n\nclass Store:\n    pass\n\n\nclass Wire:\n    pass\n",
                  "tests/memory.py": "class Store:\n    pass\n\n\nclass Refused(Exception):\n    pass\n",
                  "tests/wire.py": "# kd-fake: PayRight at its wire\nclass Wire:\n    pass\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- REFUSED")), (1, 1), said)
        self.assertIn("- REFUSED: tests/memory.py:1 `class Store:`: a stand-in for your own part Store (a class of records.py): the test runs against the real part; "
                      "a helper's class that only shares a name is renamed in the test", said)

    def test_a_line_stands_in_for_a_part_of_the_project_by_what_it_does_and_building_the_real_thing_is_none(self):
        self.lay({"card_payments.py": "def take(address):\n    pass\n\n\ndef save(record):\n    pass\n\n\nclass Take:\n    pass\n",
                  "tests/fake_payright.py": WIRE,
                  "tests/test_take.py": "# kd-branch: renew-and-pay / 1: a payment PayRight takes\nfrom tests import fake_payright\n"
                                        "client = card_payments.Take(fake_payright.FakePayRight())\ntaken = card_payments.take\n"
                                        "card_payments.take = fake_payright.take\nmock.patch(\n    'card_payments.save')\n"
                                        "card_payments.take(fake_payright.ADDRESS, save=lambda record: None)\n"
                                        "def keep(record):\n    pass\ncard_payments.take(fake_payright.ADDRESS, save=keep)\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        for number in (5, 6, 8, 11):
            self.assertRegex(said, rf"- REFUSED: tests/test_take.py:{number} `[^\n]*`: it replaces `card_payments")
        self.assertEqual(said.count("- REFUSED"), 4, said)

    def test_a_marks_words_shorter_at_the_gate_than_at_its_red_are_listed(self):
        self.lay({RENEW: A_TEST, AMOUNT: A_BRANCH})
        self.ok("red", RENEW), self.ok("red", AMOUNT)
        self.lay({"box.py": BOX, "till.py": TILL, AMOUNT: A_BRANCH.replace(": the amount she paid is shown", ": amount")})
        self.ok("green", RENEW), self.ok("green", AMOUNT)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn(f"Marks shortened since their red: {AMOUNT} (kd-branch: \"{ROW1}: the amount she paid is shown\" to \"{ROW1}: amount\")", said)
        self.assertEqual(self.register()["steps"]["1"]["marks shortened"], [{"test": AMOUNT, "kind": "branch", "was": f"{ROW1}: the amount she paid is shown", "now": f"{ROW1}: amount"}])

    def test_the_purpose_of_a_lines_length_says_first_that_a_mark_or_a_quote_is_wrapped(self):
        self.assertTrue(builder.PURPOSES["a line"].startswith("a mark or a quote is wrapped onto the next comment line"))


class ThePlayhousesLimits(Building):
    def test_each_limit_of_the_playhouses_stack_names_the_rules_that_hold_it_where_a_tool_holds_it(self):
        """Without its rules in brackets, `check` named no limit of the playhouse's stack and `unmet` was closed: a pilot would try nothing of either."""
        read = start.load(self.folder)
        self.assertEqual({name: each["rules"] for name, each in builder.stack_limits(read).items()},
                         {"complexity": ["C901"], "depth": ["PLR1702"], "parameters": ["PLR0913"], "a function": ["PLR0915"], "a file": [], "a line": ["E501"],
                          "an unused import": ["F401", "F841"], "a to-do": ["FIX001", "FIX002", "FIX003", "FIX004"]})
        self.assertEqual({each[1]: each[6] for each in start.limits_of(read)[0]},
                         {"complexity": "C901", "depth": "PLR1702", "parameters": "PLR0913", "a function": "PLR0915", "a file": "check.sh", "a line": "E501",
                          "an unused import": "", "a to-do": "", "a file the formatter would change": ""})

    def test_a_tests_time_picked_with_what_holds_it_in_brackets_is_no_limit_a_file_is_written_to_break(self):
        # The stack's script asks a test's number what holds it (`a test 5 seconds (--timeout 5)`); the builder's limits read the row as before.
        read = start.load(self.folder)
        checks = read["stacked_"]["sections"]["checks"]
        at = next(index for index, line in enumerate(checks) if line.startswith("| test timeouts and order |"))
        before = builder.stack_limits(read)
        for row in ("| test timeouts and order | pytest-timeout 2.4.0 | uv run pytest -p timeout | a test 5 seconds (--timeout 5) |",
                    "| test timeouts and order | the runtime's faulthandler timer | uv run python -m unittest | a test 5 seconds (not held: nothing stops a test) |"):
            with self.subTest(row=row):
                checks[at] = row
                self.assertEqual(builder.stack_limits(read), before)
                self.assertNotIn("test timeouts and order", {each[0] for each in start.limits_of(read)[0]})


class Bracketed(Building):
    """A step open on the playhouse's stack, whose size limits each name their rule in brackets, but a file's lines, which its check script holds."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, ROW2)

    def checks(self):
        return self.register()["steps"]["1"].get("checks", [])

    def refusing(self, said=TOO_MANY):
        self.machine.told = [("sh check.sh", (1, said))]


class TheCheck(Bracketed):
    """`builder.py check`: the stack's check run through the script, with the made-up settings, each run recorded, and each limit it names told with
    its purpose and what a mend is. Met in the builder's paid runs: parameters bundled into a tuple to come under a limit of four."""

    def test_a_refusal_on_a_limit_is_told_after_the_tools_words_with_the_limits_purpose_and_what_a_mend_is_and_each_run_is_recorded(self):
        self.cycle()
        self.refusing()
        code, said = self.build("check")
        self.assertEqual(code, 1, said)
        self.assertIn("PLR0913 Too many arguments in function definition (5 > 4)", said)
        self.assertLess(said.index("PLR0913 Too many"), said.index("- parameters 4 (PLR0913): "))
        for words in ("does two jobs", "a type of its own", "a tuple or a dictionary", "names nothing"):
            self.assertIn(words, said)
        self.machine.told = []
        self.assertIn("passes", self.ok("check"))
        first, second = self.checks()
        self.assertEqual((first["passed"], first["limits"], second["passed"], second["limits"]), (False, ["parameters"], True, []))
        self.assertRegex(first["code"], r"^[0-9a-f]{64}$")
        self.assertEqual(first["code"], second["code"], "nothing of the code changed between the two")

    def test_while_the_rows_test_is_not_green_it_says_shape_is_mended_once_it_is_and_still_prints_what_the_tool_said(self):
        self.lay({RENEW: A_TEST})
        self.ok("red", RENEW)
        self.refusing()
        code, said = self.build("check")
        self.assertEqual(code, 1, said)
        self.assertIn("PLR0913 Too many arguments", said)
        self.assertIn("the limits of shape (the size limits, cognitive complexity and duplication) are mended once the row's test is green, with the tests green", said)
        self.assertNotIn("- REFUSED", said)

    def test_the_check_and_the_gates_runs_of_the_tests_and_the_check_are_given_the_made_up_settings_and_nothing_else_keeps_them(self):
        self.assertEqual(self.go("set", "made-up-settings", "PAYRIGHT_ADDRESS=http://127.0.0.1:9")[0], 0)
        seen = []
        hand = lambda command: (seen.append((command, self.machine.environ.get("PAYRIGHT_ADDRESS"))), (0, "All checks passed!"))[1]   # noqa: E731
        self.cycle()
        self.machine.told = [("sh check.sh", hand), ("unittest", hand)]
        self.ok("check")
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.ok("gate", "Renewing: her ticket renewed")
        given = {(command, value) for command, value in seen if not command.endswith(RENEW)}
        self.assertEqual(given, {("sh check.sh", "http://127.0.0.1:9"), ("uv run python -m unittest", "http://127.0.0.1:9")}, seen)
        self.assertNotIn("PAYRIGHT_ADDRESS", self.machine.environ)

    def test_the_runs_of_red_green_and_the_audit_are_given_the_made_up_settings_too_and_nothing_keeps_them(self):
        """A setting the product needs must not fail in one place and pass in another: every run of the tests the script makes is given them."""
        self.assertEqual(self.go("set", "made-up-settings", "PAYRIGHT_ADDRESS=http://127.0.0.1:9")[0], 0)
        seen, vm = [], self.machine.shell
        self.machine.shell = lambda command, *more, **named: (seen.append((command, self.machine.environ.get("PAYRIGHT_ADDRESS"))), vm(command, *more, **named))[1]
        self.cycle()
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        self.ok("gate", "Renewing: her ticket renewed")
        self.ok("audit", "1")
        tests = [value for command, value in seen if "unittest" in command]
        self.assertGreater(len(tests), 4)
        self.assertEqual(set(tests), {"http://127.0.0.1:9"}, seen)
        self.assertNotIn("PAYRIGHT_ADDRESS", self.machine.environ)

    def test_a_limit_whose_row_names_no_rule_is_named_by_nothing(self):
        self.refusing("till.py: a file of 301 lines")
        code, said = self.build("check")
        self.assertEqual(code, 1, said)
        self.assertNotIn("- a file 300", said)
        self.assertEqual(self.checks()[0]["limits"], [])


class Unmet(Bracketed):
    """The one earned exit: a limit of shape knowingly not met in one file, after a mend was tried and refused again, with why."""

    def setUp(self):
        super().setUp()
        self.cycle()

    def tried_twice(self):
        self.refusing()
        self.build("check")
        self.lay({"till.py": TILL + "\n\nLIMIT = 3\n"})
        self.build("check")
        self.machine.told = []

    def test_it_is_earned_by_two_refusals_of_the_limit_with_the_code_changed_between_and_a_why_of_eight_words(self):
        self.refused(("unmet", ROW1, "parameters", "till.py", WHY), "`check` has refused on parameters 0 times in this step", "the limit is mended first", "`check` again")
        self.refusing()
        self.build("check"), self.build("check")
        self.refused(("unmet", ROW1, "parameters", "till.py", WHY), "with the code the same each time", "a mend is tried")
        self.lay({"till.py": TILL + "\n\nLIMIT = 3\n"})
        self.build("check")
        self.machine.told = []
        self.refused(("unmet", ROW1, "parameters", "till.py", "it reads worse"), f"{builder.WHY_AT_LEAST} words or more", "what was tried and why no mend leaves the code clearer")
        said = self.ok("unmet", ROW1, "parameters", "till.py", WHY)
        self.assertIn("parameters 4 (PLR0913) is knowingly not met in till.py", said)
        self.assertIn("# noqa: PLR0913", said.replace("`", ""))
        unmet = self.register()["steps"]["1"]["unmet"]
        self.assertEqual([(each["row"], each["limit"], each["file"], each["rules"], each["why"]) for each in unmet], [(ROW1, "parameters", "till.py", ["PLR0913"], WHY)])
        self.assertIn(f"- parameters knowingly not met in till.py ({ROW1}): {WHY}", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertIn(f"- parameters knowingly not met in till.py ({ROW1}): {WHY}", self.ok("next"))

    def test_only_a_limit_of_shape_with_a_rule_named_in_a_file_of_code_and_at_most_two_a_step(self):
        self.tried_twice()
        for limit, words in (("an unused import", "is no limit of shape"), ("format", "is no limit of shape"), ("a file", "the stack's row names no rule for it"),
                             ("a file", "`gap renew-and-pay / 1 stack")):
            self.refused(("unmet", ROW1, limit, "till.py", WHY), words)
        self.refused(("unmet", ROW1, "parameters", RENEW, WHY), "is among the tests")
        self.refused(("unmet", ROW1, "parameters", "gone.py", WHY), "there is no file 'gone.py'")
        self.refused(("unmet", "A931", "parameters", "till.py", WHY), "not held by step 1")
        kept = self.register()
        kept["steps"]["1"]["unmet"] = [{"row": ROW1, "limit": "depth", "file": "box.py", "rules": ["PLR1702"], "why": WHY}] * 2
        self.keep(kept)
        self.refused(("unmet", ROW1, "parameters", "till.py", WHY), "at most 2 in a step", "the step's shape is the matter", "`gap ROW design", "`gap ROW stack")

    def test_the_gate_lets_through_one_mark_naming_the_limits_rule_in_that_file_and_refuses_every_other_new_mark(self):
        self.tried_twice()
        self.ok("unmet", ROW1, "parameters", "till.py", WHY)
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown when her card has run out")
        marked = TILL + "\n\nLIMIT = 3\n"
        for line, refused in (("def answer(what):  # noqa\n", True), ("def answer(what):  # noqa: PLR0913, E501\n", True), ("def answer(what):  # noqa: E501\n", True)):
            self.lay({"till.py": marked.replace("def answer(what):\n", line)})
            self.assertEqual(self.build("gate", "Renewing: her ticket renewed")[0], 1, line)
        self.lay({"till.py": marked.replace("def answer(what):\n", "def answer(what):  # noqa: PLR0913\n"), "box.py": BOX + "x = 1  # noqa: PLR0913\n"})
        self.assertIn("box.py:6 adds `# noqa: PLR0913`", self.build("gate", "Renewing: her ticket renewed")[1])
        self.lay({"box.py": BOX})
        said = self.ok("gate", "Renewing: her ticket renewed")
        self.assertIn("1 limit knowingly not met: parameters in till.py", said)


ERRED_AND_FAILED = """EF
======================================================================
ERROR: setUpClass (tests.test_pay.Paying)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "tests/test_pay.py", line 7, in setUpClass
    raise KeyError("PAYRIGHT_ADDRESS")
KeyError: 'PAYRIGHT_ADDRESS'

======================================================================
FAIL: test_shown (tests.test_pay.Shown.test_shown)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "tests/test_pay.py", line 15, in test_shown
    self.assertEqual(1, 2)
AssertionError: 1 != 2

----------------------------------------------------------------------
Ran 1 test in 0.000s

FAILED (failures=1, errors=1)
"""
PYTEST_ERRED = """==================================== ERRORS ====================================
_________________________ ERROR at setup of test_paid __________________________
    def paying():
>       raise KeyError("PAYRIGHT_ADDRESS")
E       KeyError: 'PAYRIGHT_ADDRESS'
=================================== FAILURES ===================================
_________________________________ test_shown ___________________________________
E       AssertionError: assert 1 == 2
=========================== short test summary info ============================
"""


class TheErrorOfARed(unittest.TestCase):
    """Met in the builder's fifth round (decision 118): a red by an error quoted the assertion of another test of its file, which unittest prints after
    the errors."""

    def test_a_red_by_an_error_quotes_the_errors_own_last_line_and_says_a_set_up_it_came_from(self):
        self.assertEqual(builder.first_error(ERRED_AND_FAILED), "KeyError: 'PAYRIGHT_ADDRESS', raised in the set-up of the class Paying (tests.test_pay)")
        module = ERRED_AND_FAILED.replace("setUpClass (tests.test_pay.Paying)", "setUpModule (tests.test_pay)")
        self.assertEqual(builder.first_error(module), "KeyError: 'PAYRIGHT_ADDRESS', raised in the set-up of the module tests.test_pay")
        self.assertEqual(builder.first_error(PYTEST_ERRED), "KeyError: 'PAYRIGHT_ADDRESS', raised in the set-up of test_paid")
        plain = ERRED_AND_FAILED.replace("setUpClass (tests.test_pay.Paying)", "test_paid (tests.test_pay.Paying.test_paid)")
        self.assertEqual(builder.first_error(plain), "KeyError: 'PAYRIGHT_ADDRESS'")
        self.assertEqual(builder.first_error("Traceback:\nValueError: no\nit stopped"), "ValueError: no")


class WrittenAfter(unittest.TestCase):
    """Met in the builder's paid runs: a real red overwritten by a later `held already` counted the test as written after its code."""

    def test_a_test_is_counted_written_after_its_code_by_its_first_red_of_the_step_and_never_its_last(self):
        held = {"what": "red", "test": RENEW, "step": "1", "shown": builder.HELD, "without": "on what it asserts"}
        real = {"what": "red", "test": RENEW, "step": "1", "shown": "sign"}
        kept = lambda *reds: {"rows": [{"name": ROW1, "stamps": [{**each, "n": n} for n, each in enumerate(reds, 1)]}]}   # noqa: E731
        self.assertEqual(builder.written_after(kept(real, held), "1"), 0)
        self.assertEqual(builder.written_after(kept(held, real), "1"), 1)
        self.assertEqual(builder.written_after(kept(held, real), "2"), 0)


class AsItWas(Building):
    def test_a_copy_of_the_project_as_a_step_found_it_holds_what_the_scripts_draw_as_it_stands_now(self):
        # Met in the builder's paid runs: the script's own copies, a red tried on the step's opening commit among them, lacked each state's sentences.
        self.ok("step", "1", ROW1)
        (self.project / ".kd" / "shown-words.json").write_text('{"drawn": "now"}\n', encoding="utf-8")
        read = start.load(self.folder)
        with builder.as_it_was(read, self.machine, self.register()["steps"]["1"]["base"]) as copy:
            self.assertEqual((copy / ".kd" / "shown-words.json").read_text(encoding="utf-8"), '{"drawn": "now"}\n')
            self.assertTrue((copy / ".kd" / "entries.json").is_file())


class Words(unittest.TestCase):
    """What is read as text, the same in every language."""

    def test_a_file_changed_twice_within_a_second_has_another_time_each_time(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "a.py"
            seen = []
            for text in ("x == 1", "x != 1", "x == 1"):
                path.write_text(text, encoding="utf-8")
                start.moved_on(path)
                seen.append(int(path.stat().st_mtime))
        self.assertEqual(len(set(seen)), 3)
        self.assertEqual(seen, sorted(seen))

    def test_a_command_can_be_run_in_another_folder_than_the_projects(self):
        with tempfile.TemporaryDirectory() as one, tempfile.TemporaryDirectory() as other:
            (pathlib.Path(other) / "here.txt").write_text("x", encoding="utf-8")
            machine = start.Machine(pathlib.Path(one))
            look = [sys.executable, "-I", "-c", "import os; print(os.path.exists('here.txt'))"]
            self.assertEqual((machine.here(look), machine.here(look, at=other)), ((0, "False"), (0, "True")))

    def test_a_tests_content_is_everything_in_its_file_but_the_white_space(self):
        with tempfile.TemporaryDirectory() as folder:
            read = {"project": pathlib.Path(folder)}
            for name, text in (("a", A_TEST), ("b", FOLDED), ("c", A_TEST.replace("assertIn", "assertNotIn")), ("d", A_TEST.replace("recorded.", "recorded"))):
                (read["project"] / name).write_bytes(text.encode("utf-8"))
            (read["project"] / "e").write_bytes(b"\xff\xfe not text")
            marks = [builder.content(read, {"rows": []}, name) for name in "abcde"]
        self.assertEqual(marks[0], marks[1])
        self.assertEqual(len(set(marks)), 4)

    def test_a_tests_content_is_blind_to_comments_blank_lines_and_format_and_sees_its_code_its_docstrings_and_its_marks_row(self):
        """Met in the builder's paid runs: a `kd-fake` mark added and the formatter run made every test 'changed since its red', and one run lost all eight reds."""
        kept = {"rows": [{"name": ROW1}, {"name": ROW2}]}
        python = A_TEST.replace("class Renew(unittest.TestCase):\n", 'class Renew(unittest.TestCase):\n    """She renews."""\n')
        same = {"a.py": python, "b.py": "# kd-fake: PayRight at its wire\n# a comment\n" + python.replace('"box.py", "renew"', "'box.py',\n            'renew'") + "\n\n# the end\n"}
        other = {"c.py": python.replace("She renews.", "She renews her ticket."), "d.py": python.replace("/ 1", "/ 2"), "e.py": python.replace("recorded.", "recorded")}
        script = "// kd-holds: renew-and-pay / 1\nconst a = 1; // one\n/* a\n   block */\nexpect(a).toBe(1);\n"
        scripts = {"f.js": script, "g.js": script.replace("/* a\n   block */\n", "\n\n").replace("const a = 1; // one", "const a  =  1;"), "h.js": script.replace("toBe(1)", "toBe(2)")}
        with tempfile.TemporaryDirectory() as folder:
            read = {"project": pathlib.Path(folder)}
            for name, text in {**same, **other, **scripts}.items():
                (read["project"] / name).write_text(text, encoding="utf-8")
            marks = {name: builder.content(read, kept, name) for name in {**same, **other, **scripts}}
        self.assertEqual(marks["a.py"], marks["b.py"], "a mark of a fake, a comment and the format are no part of the content")
        self.assertEqual(len({marks[name] for name in ("a.py", "c.py", "d.py", "e.py")}), 4, "a docstring, the row a mark names and a string are")
        self.assertEqual(marks["f.js"], marks["g.js"])
        self.assertNotEqual(marks["f.js"], marks["h.js"])

    def test_a_marks_words_wrapped_onto_the_next_comment_line_are_read_as_one_mark(self):
        """Met in the builder's paid runs: a mark's words were emptied to fit the stack's line length; they are wrapped onto a comment line instead."""
        names = [ROW1, "A931"]
        for text, wanted in (("# kd-holds: renew-and-pay\n# / 1\nx = 1\n", [("holds", ROW1, "", ROW1)]),
                             ("# kd-branch: renew-and-pay / 1:\n# the amount she paid is shown\n", [("branch", ROW1, "the amount she paid is shown", f"{ROW1}: the amount she paid is shown")]),
                             ("// kd-branch: A931: the provider fails part way and\n// the renewal is kept\n", [("branch", "A931", "the provider fails part way and the renewal is kept", "A931: the provider fails part way and the renewal is kept")]),
                             ("/* kd-fake: PayRight at its wire,\n * the clock */\n", [("fake", None, "", "PayRight at its wire, the clock")]),
                             ("# kd-fake: PayRight at its wire\n# and the store of renewals\n", [("fake", None, "", "PayRight at its wire and the store of renewals")]),
                             ("# kd-fake: PayRight at its wire\n# Each reply is copied from the research.\n", [("fake", None, "", "PayRight at its wire")]),
                             ("# kd-holds: A931\n# The renewal is shown to her.\n", [("holds", "A931", "", "A931")]),
                             (f"# kd-holds: {ROW1}\n# kd-fake: PayRight at its wire\n", [("holds", ROW1, "", ROW1), ("fake", None, "", "PayRight at its wire")]),
                             ('"""kd-fake: PayRight at its wire,"""\n# the clock\n', [("fake", None, "", "PayRight at its wire,")])):
            self.assertEqual([(each["kind"], each["row"], each["words"], each["said"]) for each in builder.marks(text, names)], wanted, text)
        kept = {"rows": [{"name": ROW1}]}
        with tempfile.TemporaryDirectory() as folder:
            read = {"project": pathlib.Path(folder)}
            for name, text in (("a", A_BRANCH.replace(": the amount she paid is shown", ": the amount she\n# paid is shown")), ("b", A_BRANCH.replace(": the amount she paid is shown", ": amount shown"))):
                (read["project"] / name).write_bytes(text.encode("utf-8"))
            self.assertEqual(builder.content(read, kept, "a"), builder.content(read, kept, "b"), "what a branch is, wrapped, is still no part of the test's content")

    def test_what_a_branch_is_is_no_part_of_a_tests_content_and_its_kind_and_row_are(self):
        """Met in the pilot's second part: a `kd-branch:` line shortened to a linter's line length made its test's red stand no more."""
        kept = {"rows": [{"name": ROW1}, {"name": ROW2}]}
        with tempfile.TemporaryDirectory() as folder:
            read = {"project": pathlib.Path(folder)}
            for name, text in (("a", A_BRANCH), ("b", A_BRANCH.replace(": the amount she paid is shown", ": amount shown")), ("c", A_BRANCH.replace("/ 1:", "/ 2:")),
                               ("d", A_BRANCH.replace("kd-branch: renew-and-pay / 1: the amount she paid is shown", "kd-holds: renew-and-pay / 1")),
                               ("e", A_BRANCH.replace("You paid 180.", "You paid 181."))):
                (read["project"] / name).write_bytes(text.encode("utf-8"))
            marks = [builder.content(read, kept, name) for name in "abcde"]
        self.assertEqual(marks[0], marks[1])
        self.assertEqual(len(set(marks)), 4)

    def test_a_mark_is_read_in_any_comment(self):
        names = ["renew-and-pay / 1", "A931", "A93"]
        for line, kind, row, words in (("# kd-holds: renew-and-pay / 1", "holds", "renew-and-pay / 1", ""), ("// kd-holds: A931", "holds", "A931", ""),
                                       ("<!-- kd-holds: renew-and-pay / 1 -->", "holds", "renew-and-pay / 1", ""), ("/* kd-branch: A931: sent twice within a day */", "branch", "A931", "sent twice within a day"),
                                       ("-- kd-branch: renew-and-pay / 1: the provider fails part way.", "branch", "renew-and-pay / 1", "the provider fails part way"),
                                       ("  * kd-holds: A9", "holds", None, ""), ("(* kd-fake: PayRight *)", "fake", None, "")):
            found = builder.marks("code\n" + line + "\nmore code\n", names)
            self.assertEqual([(each["kind"], each["row"], each["words"]) for each in found], [(kind, row, words)], line)
        self.assertEqual(builder.marks("no mark here: kd-holds A931\n", names), [])
        self.assertEqual(builder.marks("branch: main\n# holds: A931\nx = {\"branch\": \"main\"}\n", names), [], "a bare word a file may hold for another reason is no mark")

    def test_a_test_is_told_by_its_files_name_and_a_helper_by_its_folder(self):
        for name in ("tests/test_renew.py", "renew_test.go", "src/renew.spec.ts", "src/__tests__/renew.test.js", "src/test/java/RenewTest.java", "spec/renew_spec.rb", "tests/TestRenew.cs"):
            self.assertTrue(builder.among_tests(name) and builder.named_test(name), name)
        for name in ("tests/helpers.py", "tests/conftest.py", "src/__tests__/standin.js", "spec/support/pages.rb", "testing/drive.go"):
            self.assertTrue(builder.among_tests(name) and not builder.named_test(name), name)
        for name in ("shop/renewal.py", "src/latest.ts", "contest.py", "protest/main.go"):
            self.assertFalse(builder.among_tests(name), name)

    def test_what_is_no_code_is_left_alone_and_said(self):
        read = {"project": pathlib.Path("/p"), "planning": pathlib.Path("/p/planning")}
        for name, why in (("planning/slice-001/004_slice.md", "the plan's"), ("building/slice-001/register.json", "the plan's"), (".github/workflows/check.yml", "a tool's"),
                          ("pyproject.toml", "the stack's"), ("uv.lock", "the stack's"), ("web/package-lock.json", "the stack's"), ("README.md", "prose"), ("LICENSE", "prose"),
                          ("shop/renewal.py", ""), ("check.sh", ""), ("pages/renew.html", ""), ("pages/renew.css", ""), ("templates/renew.tmpl", ""), ("data/prices.json", "settings or data"),
                          ("rates.YAML", "settings or data"), ("seats.csv", "settings or data"), ("logo.svg", "settings or data"), ("app.ini", "settings or data")):
            self.assertEqual(builder.no_code(read, name), why, name)

    def test_each_line_takes_one_small_change_of_each_kind_it_has_and_is_removed_where_it_has_none(self):
        for path, line, wanted in (
                ("a.py", "    if days <= 10 and paid == \"yes\":  # at most 10\n", [("turned", "    if days < 10 and paid == \"yes\":  # at most 10\n"),
                                                                                    ("compared", "    if days <= 10 and paid != \"yes\":  # at most 10\n"),
                                                                                    ("number", "    if days <= 11 and paid == \"yes\":  # at most 10\n"),
                                                                                    ("string", "    if days <= 10 and paid == \"\":  # at most 10\n")]),
                ("a.js", "  if (left === 0 || !paid) {\r\n", [("turned", "  if (left !== 0 || !paid) {\r\n"), ("number", "  if (left === 1 || !paid) {\r\n")]),
                ("a.go", "\treturn total > limit, nil // over the limit by 1\n", [("turned", "\treturn total >= limit, nil // over the limit by 1\n")]),
                ("a.rb", "    renewal.save\n", [("removed", None)]),
                ("a.rs", "    let wait = 10.5;\n", [("number", "    let wait = 11.5;\n")]),
                ("a.html", "<h1>Your renewal is recorded</h1>\n", [("removed", None)]),
                ("a.html", "<p>Pay £180.00 and renew</p>\n", [("turned", "<p>Pay £180.00 or renew</p>\n"), ("number", "<p>Pay £181.00 and renew</p>\n")]),
                ("a.css", "  width: 10px; color: #102030;\n", [("removed", None)]),
                ("a.py", "    return f'You paid {PRICE}.'\n", [("string", "    return f''\n")]),
                ("a.py", "x = d[\"a - b\"]\n", [("string", "x = d[\"\"]\n")]),
                ("a.js", "  } else {\n", []), ("a.py", "    pass\n", []), ("a.rb", "end\n", []), ("a.c", "}\n", [])):
            self.assertEqual(builder.small_changes(path, line), wanted, line)

    def test_a_comparison_beside_a_quoted_text_is_turned_where_the_line_turns_another_first(self):
        written = ('"""Renewal."""\n\nimport datetime\n\nfrom playhouse import records\n\n\ndef renew(kept, code):\n'
                   '    renewal = kept["renewals"].get(code)\n'
                   '    if renewal and renewal["payment"] != "refused":\n'
                   '        return records.keep(kept)\n'
                   '    if not code or kept.get("stands") == "pending":\n'
                   '        return None\n'
                   '    if renewal["payment"] != "refused":\n'
                   '        return datetime.date.today()\n')
        changed = [becomes for line in written.splitlines(keepends=True) for _kind, becomes in builder.small_changes("playhouse/renewal.py", line)]
        for wanted in ('    if renewal and renewal["payment"] == "refused":\n', '    if not code or kept.get("stands") != "pending":\n', '    if renewal["payment"] == "refused":\n'):
            self.assertIn(wanted, changed)
        self.assertEqual([kind for kind, _becomes in builder.small_changes("a.py", '    if renewal["payment"] != "refused":\n')], ["turned", "string"],
                         "the comparison that is the first turn is not turned twice")
        self.assertEqual([kind for kind, _becomes in builder.small_changes("a.py", '    if kind == plan and paid:\n')], ["turned"], "no quoted text beside it: nothing more")

    def test_a_line_that_is_all_comment_is_not_changed_in_a_kind_of_file_whose_comments_are_known(self):
        for path, text, quiet in (("a.py", "# one\nx = 1\n\n\"\"\"Two\nlines.\"\"\"\ny = 2  # three\n'''One line.'''\n", {0, 2, 3, 4, 6}),
                                  ("a.ts", "// one\n/* two\n   three */\nlet x = 1; // four\n/** five */ let y = 2;\n", {0, 1, 2}),
                                  ("a.html", "<!-- one -->\n<p>two</p>\n<!--\nthree\n-->\n", {0, 2, 3, 4}), ("a.c", "#include <x.h>\n// one\n", {1}), ("a.sql", "-- one\nselect 1;\n", {0})):
            self.assertEqual(builder.comments(path, text.splitlines()), (quiet, True), path)
        self.assertEqual(builder.comments("a.tmpl", ["# perhaps a comment", "", "x"]), ({1}, False), "an unknown kind of file: only a blank line is passed over, and that is said")

    def test_what_the_stack_says_is_never_committed_is_found_at_any_depth(self):
        for path, pattern, wanted in ((".env", ".env", True), ("web/.env", ".env", True), ("data/held.db", "*.db", True), (".venv/bin/python", ".venv/", True),
                                      ("a/__pycache__/b.pyc", "__pycache__/", True), ("env.py", ".env", False), ("shop/db.py", "*.db", False), ("venv.py", ".venv/", False)):
            self.assertEqual(start.never_committed(path, pattern), wanted, (path, pattern))

    def test_the_shapes_of_a_secret_are_found_and_plain_code_is_not(self):
        shape = lambda line: next((name for name, each in start.SECRETS if each.search(line)), None)   # noqa: E731
        for line, name in (("-----BEGIN RSA " + "PRIVATE KEY-----", "a private key"), ("key = AKIA" + "ABCDEFGHIJKLMNOP", "a cloud access key"), ("ghp_" + "a" * 36, "a code host's token"),
                           ("password = \"correct-horse-42\"", "a value written beside a secret's name"), ("\"apiKey\": \"abcdef123456\"", "a value written beside a secret's name")):
            self.assertEqual(shape(line), name, line)
        for line in ("key = os.environ[\"PAYRIGHT_SECRET_KEY\"]", "token = secrets.token_hex(16)", "password = \"\"", "secret_key = settings.secret_key", "sk_test_ is how a test key begins"):
            self.assertIsNone(shape(line), line)

    def test_every_refusal_this_script_cannot_decide_in_every_language_is_said(self):
        self.assertEqual(builder.LIMITS.count("\n- "), 8)


class AnEarlierRowsTest(unittest.TestCase):
    # Met on 2026-12-14: an earlier test asked for an invoice of a client no sheet has; a later row refuses such a client, and could not be built.
    KEPT = {"rows": [], "steps": {"1": {"rows": ["a / 1", "a / 2"], "commit": "c" * 40, "waits": ["a / 2"]}, "2": {"rows": ["b / 1"], "commit": ""}}}

    def test_a_later_step_may_correct_the_test_of_a_row_a_committed_step_built(self):
        held = self.KEPT["steps"]["2"]
        self.assertEqual(builder.built_earlier(self.KEPT), {"a / 1"})
        self.assertTrue(builder.may_name(self.KEPT, held, "a / 1"))
        self.assertTrue(builder.may_name(self.KEPT, held, "b / 1"))

    def test_but_not_of_a_row_that_waited_there_or_that_no_step_has_built(self):
        held = self.KEPT["steps"]["2"]
        self.assertFalse(builder.may_name(self.KEPT, held, "a / 2"))
        self.assertFalse(builder.may_name(self.KEPT, held, "c / 1"))


if __name__ == "__main__":
    unittest.main()


# --- the outer loop, the inner loop and the journeys at the gate, where the stack picks a client (the owner's method of 2026-12-17) ------------------

THROUGH = '''# kd-holds: renew-and-pay / 1
import subprocess
import sys
import unittest
import urllib.request


class Renewed(unittest.TestCase):
    def test_she_is_told(self):
        product = subprocess.Popen([sys.executable, "playhouse/__main__.py"])
        self.addCleanup(product.kill)
        self.assertTrue(urllib.request)
'''
IMPORTS = "# kd-holds: renew-and-pay / 1\nimport unittest\n\nimport till\n\n\nclass Till(unittest.TestCase):\n    def test_it_answers(self):\n        self.assertTrue(till.answer)\n"
UNIT = "# kd-branch: renew-and-pay / 1: the price\nimport unittest\n\nfrom till import answer\n\n\nclass Price(unittest.TestCase):\n    def test_it(self):\n        self.assertTrue(answer)\n"
JOURNEY_FILE = '''"""kd-journey: J1"""


def test_j1(page):
    with page.context.tracing.group("renew-and-pay / 1: her renewal is recorded"):
        pass
'''


class RunningGates(Building):
    """The gate's four new checks, each where the stack picks an integration client and only of files the step adds; nothing of them where it picks
    none, as every plan drawn before them."""

    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1)
        self.lay({"playhouse/__init__.py": "", "playhouse/__main__.py": "import till\n\nprint(till.answer('renew'))\n"})
        self.read_ = start.load(self.folder)

    def picked(self, *names):
        loaded = start.load

        def load(folder):
            read = loaded(folder)
            stacked = read["stacked_"]
            read["stacked_"] = {**stacked, "blocks": [*stacked["blocks"], *(ts.PICKS[name] for name in names)]}
            return read
        start.load = load
        self.addCleanup(setattr, start, "load", loaded)
        self.read_ = start.load(self.folder)

    def check(self, gate, moved, held=None):
        return gate(self.read_, self.machine, self.register(), "1", held or self.register()["steps"]["1"], moved, builder.tree(self.read_, self.machine))

    def test_with_no_client_picked_none_of_them_refuses_anything(self):
        self.lay({RENEW: IMPORTS, "till.py": TILL, "tests/journeys/test_j1.py": JOURNEY_FILE})
        moved = {RENEW: "A", "till.py": "A", "tests/journeys/test_j1.py": "A"}
        for gate in (builder.gate_outer, builder.gate_journeys_placed, builder.gate_journeys):
            self.assertEqual(self.check(gate, moved)[0], [], gate.__name__)
            self.assertIn(gate, builder.CHECKS)

    def test_a_rows_own_test_goes_through_the_product_with_the_client(self):
        self.picked("integration")
        self.lay({RENEW: IMPORTS, "till.py": TILL})
        self.assertEqual(self.check(builder.gate_outer, {RENEW: "A"})[0],
                         [f"{RENEW} is {ROW1}'s own test and imports the code without going through the product: the row's own test speaks to the product whole "
                          f"with urllib.request; what it imports now is a unit test of it, marked `kd-branch: {ROW1}: ...`"])
        self.assertEqual(self.check(builder.gate_outer, {RENEW: "M"})[0], [], "a test an earlier step committed is left alone")
        self.lay({RENEW: THROUGH.replace("import urllib.request\n", "").replace("self.assertTrue(urllib.request)", "self.assertTrue(product)")})
        self.assertIn("neither it nor a helper it uses names the stack's integration client (urllib.request)", self.check(builder.gate_outer, {RENEW: "A"})[0][0])
        self.lay({RENEW: THROUGH})
        wrong, said = self.check(builder.gate_outer, {RENEW: "A"})
        self.assertEqual(wrong, [])
        self.assertIn("goes through the product with urllib.request", said)

    def test_journeys_are_written_in_their_own_step(self):
        self.picked("integration", "parser", "journeys")
        self.assertEqual(self.go("set", start.JOURNEYS_AT, "tests/journeys")[0], 0)
        self.lay({"tests/journeys/test_j1.py": JOURNEY_FILE, "tests/test_browser.py": "# kd-holds: renew-and-pay / 1\nfrom playwright.sync_api import Page\n"})
        wrong, _said = self.check(builder.gate_journeys_placed, {"tests/journeys/test_j1.py": "A", "tests/test_browser.py": "A"})
        self.assertEqual(len(wrong), 2, wrong)
        self.assertIn("tests/journeys/test_j1.py drives a browser in step 1: journeys are written in their own step, after the rows are built; this row's own "
                      "test speaks to the product with urllib.request", wrong)
        self.assertEqual(self.check(builder.gate_journeys_placed, {"tests/journeys/test_j1.py": "A"}, {**self.register()["steps"]["1"], "way": "journeys"})[0], [])

    def test_the_journeys_step_holds_every_drawn_journey_and_every_shown_row_is_a_step(self):
        self.picked("integration", "parser", "journeys")
        self.assertEqual(self.go("set", start.JOURNEYS_AT, "tests/journeys")[0], 0)
        self.lay({".kd/journeys.json": json.dumps({"drawn": "made up", "journeys": {"J1": {"states": ["S1", "S2"], "rows": {"S2": [ROW1]}},
                                                                                   "J2": {"states": ["S1", "S3"], "rows": {"S3": [ROW2]}}}})})
        kept = self.register()
        self.assertEqual(builder.journey_rows(self.read_, kept, "2", []), ["J1", "J2"])
        self.assertEqual([row["name"] for row in kept["rows"] if row.get("journey")], ["J1", "J2"])
        self.assertNotIn("J1", [row["name"] for row in start.register.criteria(kept)], "a journey is no criterion of the plan")
        self.keep(kept)
        held = {"way": "journeys", "rows": ["J1", "J2"]}
        self.lay({"tests/journeys/test_j1.py": JOURNEY_FILE})
        wrong, _said = self.check(builder.gate_journeys, {"tests/journeys/test_j1.py": "A"}, held)
        self.assertEqual(wrong, ["the journey J2 (S1 to S3) has no file: one file of the journey tool marked `kd-journey: J2`",
                                 f"{ROW2} is shown at S3 and no journey file the step adds names it as a step: in the file of J2, whose path passes S3, "
                                 f"`test.step('{ROW2}: what the person sees there', ...)`"])
        self.lay({"tests/journeys/test_j2.py": JOURNEY_FILE.replace("J1", "J2").replace(ROW1, ROW2)})
        self.assertEqual(self.check(builder.gate_journeys, {"tests/journeys/test_j1.py": "A", "tests/journeys/test_j2.py": "A"}, held)[0], [])
        with self.assertRaises(builder.Refused) as said:
            builder.journey_rows(self.read_, kept, "2", [ROW1])
        self.assertIn("the journeys step names no row", str(said.exception))

    def test_a_journey_is_run_alone_by_journey_one_its_record_in_the_builds_folder(self):
        for name, value in ((start.JOURNEYS_AT, "tests/journeys"), (start.JOURNEY_ONE, "uv run pytest {file} --output {out}")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        kept = self.register()
        with self.assertRaises(builder.Refused) as said:
            builder.one_test(self.read_, kept, "tests/journeys/test_j1.py")
        self.assertIn("`journey-one` is not proven as it stands: the start's `step0` proves it on the trivial journey", str(said.exception))
        kept["entries"][start.JOURNEY_ONE]["proven"] = {"at": "now", "how": "made up"}
        command = builder.one_test(self.read_, kept, "tests/journeys/test_j1.py")
        self.assertTrue(command.startswith("uv run pytest tests/journeys/test_j1.py --output "), command)
        self.assertTrue(command.endswith("building/slice-001/journey-run"), command)
        self.assertEqual(builder.one_test(self.read_, kept, RENEW), f"uv run python -m unittest {RENEW}", "any other test by `test-one`")

    def test_the_journey_tools_settings_are_no_code_and_a_copys_install_fetches_no_browser(self):
        self.assertEqual(builder.no_code(self.read_, "playwright.config.ts"), "the journey tool's settings")
        self.assertTrue(builder.TOOL_FILES.search("playwright.config.ts"))

        class Seen:
            environ = {"KEPT": "1"}

            def shell(self, command, timeout=1800, at=None):
                self.seen = dict(self.environ)
                return 0, ""
        machine = Seen()
        builder.installed(self.read_, machine, self.top)
        self.assertEqual(machine.seen.get(builder.NO_BROWSER), "1")
        self.assertEqual(machine.environ, {"KEPT": "1"})

    # A journey is written over the rows that are built, so its red shows it able to fail, as step 0 proves its trivial tests: it passes as written,
    # fails with an expected word turned, and is never recorded as held already nor listed at the slice's end as not seen failing.
    def test_a_journeys_red_shows_it_able_to_fail_and_its_green_follows(self):
        self.picked("integration", "parser", "journeys")
        for name, value in ((start.JOURNEYS_AT, "tests/journeys"), (start.JOURNEY_ONE, "uv run pytest {file} --output {out}")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        self.lay({".kd/journeys.json": json.dumps({"drawn": "made up", "journeys": {"J1": {"states": ["S1", "S2"], "rows": {"S2": [ROW1]}}}}),
                  "tests/journeys/test_j1.py": JOURNEY_FILE.replace("pass", 'assert page.title() == "Renewed"')})
        kept = self.register()
        builder.journey_rows(self.read_, kept, "1", [])
        kept["steps"]["1"].update(way="journeys", rows=["J1"])
        kept["entries"][start.JOURNEY_ONE]["proven"] = {"at": "now", "how": "made up"}
        self.keep(kept)
        journey = self.project / "tests" / "journeys" / "test_j1.py"
        self.machine.told.insert(0, ("uv run pytest tests/journeys/test_j1.py", lambda _command: (0, "1 passed") if '"Renewed"' in journey.read_text(encoding="utf-8")
                                     else (1, "FAILED tests/journeys/test_j1.py::test_j1 - AssertionError")))
        self.refused(("red", "tests/journeys/test_j1.py"), "is a journey, written over code that is there: its red shows it able to fail, by words")
        said = self.ok("red", "tests/journeys/test_j1.py", '"Renewed"', '"Refused"')
        self.assertIn("it is able to fail", said)
        red = builder.seen(self.register(), "tests/journeys/test_j1.py", "red")
        self.assertEqual((red["shown"], red["kind"], red["row"]), (builder.ABLE, "journey", "J1"))
        self.assertEqual(journey.read_text(encoding="utf-8").count('"Renewed"'), 1, "put back as written")
        self.ok("green", "tests/journeys/test_j1.py")
        self.assertEqual(builder.not_seen_failing(self.read_, self.register(), "1"), [])
        self.machine.told[0] = ("uv run pytest tests/journeys/test_j1.py", (0, "1 passed"))
        self.refused(("red", "tests/journeys/test_j1.py", '"Renewed"', '"Refused"'), "still passes with")


class TheTestsLeaveNothingRunning(Building):
    """The gate refuses a step whose tests left processes running once they ended (ended by then, `start.left_behind`), with how many and what to do."""

    def test_the_gate_refuses_what_the_tests_left_running(self):
        self.ok("step", "1", ROW1)
        self.cycle()
        vm = self.machine.shell

        def leaving(command, *more, **named):
            said = vm(command, *more, **named)
            if command == ts.TEST:
                self.machine.left = [{"command": command, "processes": 3}]
            return said
        self.machine.shell = leaving
        code, said = self.build("gate", "Renewing: her renewal recorded")
        self.assertEqual(code, 1, said)
        self.assertIn("the tests left 3 processes running once they ended, which are ended now: a test stops what it starts, the whole of it", said)
        self.machine.shell = vm
        self.assertIn("committed", self.ok("gate", "Renewing: her renewal recorded"))


class TheOwnersFolderStill(Building):
    """A step's commit is refused where the owner's folder or another worktree of the project moved since the step opened (`start.moved_since`): a
    guard of the commit, not a lock. `still` keeps them as they are now, where it was the owner who moved them. Real git, a real worktree."""

    def test_a_change_in_the_owners_folder_since_the_step_opened_refuses_the_commit_until_it_is_kept(self):
        self.ok("step", "1", ROW1)
        self.cycle()
        (self.owner / "notes.txt").write_text("written outside the build's worktree\n", encoding="utf-8")
        code, said = self.build("gate", "Renewing: her renewal recorded")
        self.assertEqual(code, 1, said)
        self.assertIn(f"{self.owner.as_posix()}: its status moved", said)
        self.assertIn("builder.py still SLICE", said)
        self.assertNotEqual(self.git("rev-parse", "HEAD"), self.register()["steps"]["1"].get("commit") or "", "nothing was committed")
        self.assertIn("kept as they are now", self.ok("still"))
        self.assertIn("committed", self.ok("gate", "Renewing: her renewal recorded"))

    def test_a_worktree_made_elsewhere_since_the_step_opened_is_said(self):
        self.ok("step", "1", ROW1)
        self.cycle()
        other = self.top / "elsewhere"
        self.git("worktree", "add", "-q", "--detach", str(other), "main", where=self.owner)
        code, said = self.build("gate", "Renewing: her renewal recorded")
        self.assertEqual(code, 1, said)
        self.assertIn(f"{other.resolve().as_posix()} is a new worktree of the project", said)


class TheFloorByLines(RunningGates):
    """Decision 141 (the owner's): unit tests run at least 80% of the lines a step adds or changes, whichever unit test reaches them, directly or through
    what consumes them; a line only the product whole reaches is recorded with why (`whole`), counted apart. No file and no name must be imported."""
    test_with_no_client_picked_none_of_them_refuses_anything = None
    test_a_rows_own_test_goes_through_the_product_with_the_client = None
    test_journeys_are_written_in_their_own_step = None
    test_the_journeys_step_holds_every_drawn_journey_and_every_shown_row_is_a_step = None
    test_a_journey_is_run_alone_by_journey_one_its_record_in_the_builds_folder = None
    test_the_journey_tools_settings_are_no_code_and_a_copys_install_fetches_no_browser = None
    test_a_journeys_red_shows_it_able_to_fail_and_its_green_follows = None
    test_the_gate_refuses_what_the_tests_left_running = None

    def setUp(self):
        super().setUp()
        self.picked("integration")
        self.assertEqual(self.go("set", "test-one-covered", ts.COVERED)[0], 0)
        self.hits = {}
        self.machine.told.insert(0, ("uv run kd-cover", self.covered))
        self.lay({"till.py": TILL, AMOUNT: UNIT})
        self.ok("whole", "playhouse/__main__.py", "it starts the product and wires its parts, and only the product whole runs it")

    def covered(self, command):
        out = pathlib.Path(shlex.split(command)[-1])
        out.mkdir(parents=True, exist_ok=True)
        (out / "lcov.info").write_text("SF:till.py\n" + "".join(f"DA:{line},{hits}\n" for line, hits in self.hits.items()) + "end_of_record\n", encoding="utf-8")
        return 0, "ok"

    def floor(self):
        read, kept = start.load(self.folder), self.register()
        held = kept["steps"]["1"]
        return builder.unit_lines(read, self.machine, kept, "1", held, builder.tree(read, self.machine)), held

    def test_the_lines_unit_tests_run_are_counted_against_the_floor(self):
        self.hits = {1: 1, 2: 1, 5: 1, 6: 1, 7: 1}
        (wrong, said), held = self.floor()
        self.assertEqual(wrong, "")
        self.assertIn("unit tests run 5 of the 5 lines the step adds or changes (100%; the floor 80%, the build's own)", said)
        self.hits = {1: 1, 2: 0, 5: 0, 6: 0, 7: 1}
        (wrong, said), held = self.floor()
        self.assertIn("unit tests run 2 of the 5 lines the step adds or changes (40%; the floor 80%, the build's own); 2 lines left to the product whole, "
                      "each file with its why (playhouse/__main__.py): under the floor. The lines no unit test runs, by file: till.py (3)", wrong)
        self.assertEqual(held["unit lines"]["missed"], {"till.py": 3})

    def test_a_file_only_the_product_whole_reaches_is_recorded_with_why_and_counted_apart(self):
        self.hits = {1: 1, 2: 0, 5: 0, 6: 0, 7: 1}
        self.refused(("whole", "till.py", "too short"), "is said in 8 words or more")
        self.ok("whole", "till.py", "it starts the product and wires its parts, and only the product whole runs it")
        (wrong, said), held = self.floor()
        self.assertEqual(wrong, "")
        self.assertIn("unit tests run 2 of the 2 lines", said)
        self.assertEqual([each["file"] for each in held["unit lines"]["whole"]], ["playhouse/__main__.py", "till.py"])
        self.assertEqual(held["unit lines"]["whole"][1], {"file": "till.py", "lines": 3, "why": "it starts the product and wires its parts, and only the product whole runs it"})

    def test_an_entry_point_the_script_names_is_counted_apart_with_no_exception(self):
        self.hits = {1: 1, 2: 0, 5: 0, 6: 0, 7: 1}
        read, kept = start.load(self.folder), self.register()
        held = kept["steps"]["1"]
        wrong, said = builder.unit_lines(read, self.machine, kept, "1", held, builder.tree(read, self.machine), {"till.py": "the serving module: it opens the port"})
        self.assertEqual(wrong, "")
        self.assertIn("3 lines of the entry points left to the product whole by the script (till.py)", said)
        self.assertEqual(held["unit lines"]["entry points"], [{"file": "till.py", "lines": 3, "why": "the serving module: it opens the port"}])

    def test_a_file_no_unit_tests_report_names_counts_every_line_and_no_client_holds_nothing(self):
        self.hits = {}
        self.machine.told[0] = ("uv run kd-cover", lambda command: (pathlib.Path(shlex.split(command)[-1]).mkdir(parents=True, exist_ok=True), (0, "ok"))[1])
        (wrong, _said), _held = self.floor()
        self.assertIn("unit tests run 0 of the", wrong)
        self.assertEqual(builder.unit_floor(start.load(self.folder)), (80, "the build's own"))
