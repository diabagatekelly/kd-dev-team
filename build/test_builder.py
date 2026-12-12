"""The builder's script: a red shown by the runner's sign and by words turned round, and a green, recorded from real runs of a real small test,
the audit's changes made to a real small product and put back, a change resolved both ways, the fake list, what a step still lacks, and each
thing the gate refuses, then its commit. Real git, the playhouse's plan as the
project's plan, real runs of Python's own test runner; only the machine is stood in for, at the start's one seam: it says this session is inside
the VM and what each of the stack's commands is on this machine. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import os
import subprocess
import sys
import tempfile
import unittest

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
ONE, SIGN = "uv run python -m unittest {file}", "^FAIL: "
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


def tearDownModule():
    ts.tearDownModule()


class Room(ts.Fake):
    """Inside the VM, with what a builder made run for real: `uv run python` is this machine's Python, the install does nothing, and the check is the tests.
    A command is run in the folder `at` where one is given. `told` answers in a command's place, as in the start's tests; `handed` keeps where each
    command was run and the register's path it was handed."""

    def vm(self, command, timeout=1800, at=None):
        if self.place != "inside":
            return super().vm(command, timeout)
        self.asked.append(command + (CLEAN if at else ""))
        self.__dict__.setdefault("handed", []).append((command, at, self.environ.get("KD_REGISTER")))
        for words, answer in self.told:
            if words in command:
                return answer(command) if callable(answer) else answer
        where = at or self.project
        real = STANDS.get(command) or (RUN + command[len("uv run python"):] if command.startswith("uv run python ") else None)
        if real is None:
            return 0, ""
        try:
            done = subprocess.run(real, cwd=where, shell=True, capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout, env=self.environ)
        except subprocess.TimeoutExpired:
            return 124, f"no answer after {timeout} seconds"
        return done.returncode, start.quiet((done.stdout + done.stderr).decode("utf-8", "replace"))


class Building(ts.Project):
    """Inside the VM, step 0 made and proven, and the two entries a red leans on written and proven (`words`: only `test-one`, as for a runner that
    prints the same for a failed assertion and a mistake). `cycled` goes on to a step that is ready for its gate: one criterion red then green, the
    audit run, one change resolved by a test and one by deleting its line, and a gap on the second row."""
    at = "building"
    machine_ = Room

    def setUp(self):
        super().setUp()
        self.machine.enter()
        self.made = self.copy / "building" / "slice-001"

    def lay_out(self):
        at, self.at = self.at, "step 0"
        try:
            super().lay_out()
        finally:
            self.at = at
        self.lay({"tests/__init__.py": ""})
        self.commit("The tests' folder")
        for said in (self.go("step0", TRIVIAL, OLD, NEW), self.go("set", "test-one", ONE), *([] if at == "words" else [self.go("set", "asserted", SIGN)]),
                     self.build("prove", TRIVIAL, OLD, NEW)):
            assert said[0] == 0, said[1]
        if at != "cycled":
            return
        self.made = self.copy / "building" / "slice-001"
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()
        code, said = self.build("audit")
        assert code == 1 and said.count("NOT NOTICED") == 2, said
        self.lay({AMOUNT: A_BRANCH, "till.py": TILL.replace(TILL.splitlines(keepends=True)[1], "")})
        self.ok("resolve", self.change("PRICE"), "test", AMOUNT)
        self.ok("resolve", self.change("SEASON"), "deleted")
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

    def audit(self):
        return json.loads((self.made / "audit.json").read_text(encoding="utf-8"))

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
    def test_every_command_refuses_outside_the_vm_and_says_where_it_is_run(self):
        self.machine.leave()
        for arguments in (("step", "1", ROW1), ("red", RENEW), ("green", RENEW), ("gap", ROW1, "design", "what is missing here"), ("audit",), ("fakes",), ("next",), ("gate", "A step")):
            code, said = self.build(*arguments)
            self.assertEqual((code, said), (1, f"- REFUSED: {start.INSIDE_ONLY}\n"))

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

    def test_a_red_before_any_step_is_opened_says_to_open_one(self):
        self.refused(("red", RENEW), "no step is open", "`step` command")

    def test_a_step_names_rows_of_the_register_starts_from_a_commit_and_is_one_at_a_time(self):
        self.refused(("step", "1", "renew / 9"), "renew / 9 is no row of the register", ROW1)
        self.lay({"stray.py": "x = 1\n"})
        self.refused(("step", "1", ROW1), "1 files are changed and in no commit (the first: stray.py)", "committed with the step they belong to, or removed")
        (self.project / "stray.py").unlink()
        said = self.ok("step", "1", ROW1, ROW2)
        self.assertIn(f"step 1 is open, from {self.git('rev-parse', 'HEAD')[:7]}: it holds {ROW1}, {ROW2}", said)
        self.assertEqual(self.register()["steps"]["1"]["rows"], [ROW1, ROW2])
        self.assertIn(f"## Step 1\n\nHolds: {ROW1}, {ROW2}.\n\nOpen since ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.refused(("step", "2", "A931"), "step 1 is open and not committed", "`gate` command")
        self.refused(("step", "1", "A931"), "'1' is not the number of a new step")

    def test_the_steps_are_kept_when_the_register_is_made_again(self):
        self.ok("step", "1", ROW1)
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["steps"]["1"]["rows"], [ROW1])


class Proving(Building):
    def test_the_two_entries_are_proven_on_the_trivial_test_broken_three_ways_and_it_is_put_back(self):
        said = self.ok("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(said.count("- yes: "), 5)
        self.assertIn("- yes: the sign ('^FAIL:') is printed when what it asserts is turned round, and at no other of these runs", said)
        self.assertIn("`test-one` and `asserted` are proven, and the register says so.", said)
        self.assertEqual(self.runs(), [f"uv run python -m unittest {TRIVIAL}"] * 3 + ["uv run python -m unittest tests/not-there-test_trivial.py"])
        self.assertEqual((self.project / TRIVIAL).read_text(encoding="utf-8"), ts.TRIVIAL)
        self.assertFalse((self.made / "test-as-it-was").exists())
        for name in ("test-one", "asserted"):
            self.assertIsNotNone(self.register()["entries"][name]["proven"])
            self.assertEqual(self.register()["entries"][name]["by"], "the builder, before the first red")

    def test_a_sign_that_a_mistake_in_a_test_also_prints_is_refused_and_the_way_by_words_is_said(self):
        self.assertEqual(self.go("set", "asserted", "^(FAIL|ERROR): ")[0], 0)
        code, said = self.build("prove", TRIVIAL, OLD, NEW)
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: asked for a file that is not there (tests/not-there-test_trivial.py), the command prints the sign of a failed assertion ('^(FAIL|ERROR):'). "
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
        self.assertIn("`test-one` is not proven, nor `asserted`.", said)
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
        self.assertIn(f"red: {RENEW} failed on what it asserts (FAILED (failures=1)). It holds the criterion {ROW1}.", said)
        seen = self.stamps()[-1]
        self.assertEqual({name: seen[name] for name in ("what", "test", "kind", "step", "command", "said", "shown")},
                         {"what": "red", "test": RENEW, "kind": "holds", "step": "1", "command": f"uv run python -m unittest {RENEW}", "said": "FAILED (failures=1)", "shown": "sign"})
        self.assertNotIn("pairs", seen)
        self.assertEqual(len(self.runs()), 1, "one run of the one file")
        self.assertEqual(seen["hash"], builder.content({"project": self.project}, RENEW))
        self.assertRegex(seen["tree"], r"^[0-9a-f]{40}$")
        self.assertIn("red ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertEqual(self.git("status", "--porcelain"), f"?? {RENEW}", "the index and the commits are as they were")

    def test_a_test_that_passes_is_refused(self):
        self.lay({RENEW: A_TEST, "box.py": BOX, "till.py": TILL})
        self.refused(("red", RENEW), f"{RENEW} passes", "nothing is recorded", "what passes it is taken out until its red is recorded")
        self.assertEqual(self.stamps(), [])

    def test_a_test_that_fails_on_a_missing_file_or_a_mistake_is_refused(self):
        self.lay({RENEW: A_TEST.replace("import sys\n", "import sys\nimport nothing_of_that_name\n")})
        self.refused(("red", RENEW), f"{RENEW} failed, and not on what it asserts (FAILED (errors=1))", "put right until the test reaches its assertion and fails there")
        self.lay({RENEW: A_TEST.replace("def test", "def test(:")})
        self.refused(("red", RENEW), "failed, and not on what it asserts")
        self.assertEqual(self.stamps(), [])

    def test_a_run_that_gives_no_answer_is_no_red_either_way(self):
        self.lay({RENEW: A_TEST})
        self.machine.told = [("unittest", (124, "no answer after 600 seconds"))]
        for words in ((), TURN):
            self.refused(("red", RENEW, *words), f"{RENEW} failed, and not on what it asserts (no answer after 600 seconds): it could not be run, or gave no answer")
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

    def test_one_criterion_is_red_at_a_time_and_a_branch_is_opened_beneath_it(self):
        other = "tests/test_refused.py"
        self.lay({AMOUNT: A_BRANCH})
        self.refused(("red", AMOUNT), f"names a branch of {ROW1}, and no test of {ROW1} itself was seen red")
        self.lay({RENEW: A_TEST, other: A_TEST.replace("/ 1", "/ 2")})
        self.ok("red", RENEW)
        self.refused(("red", other), f"{RENEW} ({ROW1}) is red and not yet green: one criterion at a time", f"`green {RENEW}`")
        said = self.ok("red", AMOUNT)
        self.assertIn(f"It holds a branch of {ROW1}: the amount she paid is shown.", said)
        self.assertEqual([(each["what"], each["kind"], each["branch"]) for each in self.stamps()], [("red", "holds", ""), ("red", "branch", "the amount she paid is shown")])

    def test_a_second_test_naming_a_criterion_is_refused(self):
        self.lay({RENEW: A_TEST, "tests/test_renew_again.py": A_TEST})
        self.refused(("red", "tests/test_renew_again.py"), f"{RENEW} names {ROW1} already: one test a criterion", "kd-branch: renew-and-pay / 1: what the branch is")

    def test_a_red_shown_by_words_fails_as_written_and_passes_with_them_turned_and_the_stamp_says_which_way(self):
        self.lay({RENEW: A_TEST})
        said = self.ok("red", RENEW, *TURN)
        self.assertIn(f"red: {RENEW} failed on what it asserts (FAILED (failures=1)): it passes with \"assertIn\" turned to \"assertNotIn\", and is put back as written. "
                      f"It holds the criterion {ROW1}.", said)
        seen = self.stamps()[-1]
        self.assertEqual((seen["what"], seen["shown"], seen["pairs"], seen["hash"]), ("red", "turned", [["assertIn", "assertNotIn"]], builder.content({"project": self.project}, RENEW)))
        self.assertEqual((self.project / RENEW).read_text(encoding="utf-8"), A_TEST, "the test is as the builder wrote it")
        self.assertEqual(self.runs(), [f"uv run python -m unittest {RENEW}"] * 2, "the one file, as written and with its words turned round")
        self.assertFalse((self.made / "test-as-it-was").exists())
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)

    def test_by_words_a_test_that_fails_on_a_missing_name_or_on_something_more_it_asserts_is_refused(self):
        self.lay({RENEW: A_TEST.replace("import sys\n", "import sys\nimport nothing_of_that_name\n")})
        self.refused(("red", RENEW, *TURN), f"with its words turned round (\"assertIn\" turned to \"assertNotIn\") {RENEW} still fails (FAILED (errors=1))",
                     "a file or a name that is not there", "What it names is made to exist and to answer wrongly")
        two = A_TEST + "        self.assertEqual(said, 'paid')\n"
        self.lay({RENEW: two})
        self.refused(("red", RENEW, *TURN), "still fails", "or something more it asserts", "a pair of words is given for each thing it asserts that fails")
        self.assertEqual(self.stamps(), [])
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
        self.refused(("red", RENEW, *TURN), f"{RENEW} passes", "nothing is recorded")
        self.assertEqual(len(self.runs()), 1, "a test that passes is not run again with its words turned")
        self.assertEqual(self.stamps(), [])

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
        self.assertEqual(self.stamps()[-1]["hash"], builder.content({"project": self.project}, RENEW))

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
        self.assertIn(f"- NO: {RENEW} has no recorded red", said)
        (self.project / AMOUNT).unlink()
        self.ok("red", RENEW)
        self.assertIn(f"- {RENEW}: holds {ROW1}: red\n- NO: {RENEW} was seen red and never green: `green {RENEW}`", self.ok("next"))
        self.lay({"box.py": BOX, "till.py": TILL})
        self.ok("green", RENEW)
        before = (self.made / "register.json").read_bytes()
        self.machine.asked.clear()
        said = self.ok("next")
        self.assertIn(f"- {RENEW}: holds {ROW1}: green\n- nothing is lacking that can be seen without a run: the `gate` runs the tests, and the stack's check from a clean state\n"
                      "- 9 small changes to the lines the step added are not yet made by the audit (the first: box.py:1): the gate makes them itself, once nothing else is refused\n", said)
        self.lay({RENEW: A_TEST + "\n\n# and a row more\n", AMOUNT: A_BRANCH})
        said = self.ok("next")
        self.assertIn(f"- {AMOUNT}: a branch of {ROW1}: the amount she paid is shown: new\n- {RENEW}: holds {ROW1}: changed\n", said)
        self.assertIn(f"- NO: {RENEW} is not the test that was seen red", said)
        self.assertEqual(self.runs(), [], "nothing is run")
        self.assertEqual((self.made / "register.json").read_bytes(), before, "nothing is recorded")
        self.assertFalse((self.made / "audit.json").exists())


class Gap(Building):
    def test_a_gap_records_the_criterion_the_stage_and_what_is_missing_and_says_what_follows(self):
        self.ok("step", "1", ROW1, ROW2)
        said = self.ok("gap", ROW2, "open-facts", "the plan does not say what she is shown when her card has run out")
        self.assertIn(f"gap: {ROW2} waits on the open facts stage", said)
        self.assertIn("What the gap does not touch is built, then the `gate`", said)
        seen = self.stamps(ROW2)[-1]
        self.assertEqual((seen["what"], seen["stage"], seen["missing"], seen["plan"]), ("gap", "open facts", "the plan does not say what she is shown when her card has run out", self.register()["plan"]))
        self.assertEqual(builder.waiting(self.register(), "1"), [ROW2])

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
    def test_each_line_the_step_added_was_changed_and_the_changes_no_test_noticed_are_tied_to_their_criterion(self):
        record = self.audit()
        changes = record["changes"]
        self.assertEqual(sorted((each["path"], each["kind"], each["noticed"]) for each in changes.values()),
                         [("box.py", "number", True), ("box.py", "removed", True), ("box.py", "removed", True),
                          ("till.py", "number", False), ("till.py", "number", False), ("till.py", "removed", True), ("till.py", "string", True), ("till.py", "string", True),
                          ("till.py", "turned", True)])
        self.assertEqual({each["row"] for each in changes.values()}, {ROW1})
        self.assertEqual(record["runs"], 9)
        self.assertEqual(changes[self.change("PRICE")]["becomes"], "PRICE = 181")
        self.assertEqual(changes[self.change("SEASON")]["becomes"], "SEASON = 2027          # used by nothing: written ahead of any test")

    def test_a_change_of_the_same_size_to_a_file_another_loads_is_noticed(self):
        turned = next(each for each in self.audit()["changes"].values() if each["kind"] == "turned")
        self.assertEqual((turned["was"], turned["becomes"], turned["noticed"]), ('if what == "renew":', 'if what != "renew":', True))

    def test_every_file_is_as_the_builder_left_it_and_nothing_is_kept_aside(self):
        self.assertEqual((self.project / "box.py").read_text(encoding="utf-8"), BOX)
        self.assertEqual((self.project / "till.py").read_text(encoding="utf-8"), TILL.replace(TILL.splitlines(keepends=True)[1], ""))
        self.assertFalse((self.made / "test-as-it-was").exists())

    def test_run_again_it_makes_only_the_changes_not_yet_made_and_says_what_was_resolved(self):
        code, said = self.build("audit")
        self.assertEqual(code, 0, said)
        self.assertIn("8 small changes to the lines it added, 0 not yet made", said)
        self.assertIn(f"- {ROW1}: 8 changes, 7 noticed", said)
        self.assertIn(f"  - resolved (test): {self.change('PRICE')} till.py:1 `PRICE = 180` becomes `PRICE = 181`", said)
        self.assertIn(f"- {ROW2}: 0 changes, 0 noticed: no line of code was added under it", said)
        self.assertIn("9 runs of the tests in ", said)
        self.assertIn("Every change is noticed or resolved.", said)
        self.assertEqual(self.runs(), ["uv run python -m unittest"], "the tests are run once, with nothing changed")
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n"})
        code, said = self.build("audit")
        self.assertEqual(code, 1, said)
        self.assertIn("9 small changes to the lines it added, 1 not yet made", said)
        self.assertIn("- under no criterion (lines added outside any red to green): nothing fails when its code is broken (1 changes, none noticed)", said)
        self.assertIn("NOT NOTICED: ", said)
        self.assertIn("`resolve CHANGE deleted`", said)

    def test_a_line_of_a_page_is_changed_like_any_code_and_a_file_of_settings_or_data_is_not(self):
        self.lay({"pages/renew.html": "<!-- the page she meets -->\n<h1>Your renewal is recorded</h1>\n", "prices.json": "{\"a year\": 180}\n", "rates.yaml": "year: 180\n"})
        code, said = self.build("audit")
        self.assertEqual(code, 1, said)
        self.assertIn("NOT NOTICED: " + self.change("<h1>") + " pages/renew.html:2 `<h1>Your renewal is recorded</h1>` removed", said)
        self.assertIn("- left alone, as no code: prices.json (settings or data), rates.yaml (settings or data)", said)
        self.assertEqual({each["path"] for each in self.audit()["changes"].values()}, {"box.py", "till.py", "pages/renew.html"})
        self.assertEqual(self.audit()["runs"], 10, "one run more: the page's one line, and none for its comment")

    def test_an_id_stays_when_lines_above_are_added_or_deleted(self):
        before = set(self.audit()["changes"]) - {self.change("SEASON")}
        self.lay({"till.py": "import os\n\n\n" + (self.project / "till.py").read_text(encoding="utf-8")})
        read = start.load(self.folder)
        found, _left, _unknown = builder.changes(read, self.machine, self.register()["steps"]["1"]["base"], builder.tree(read, self.machine))
        self.assertEqual({each["id"] for each in found if each["was"] != "import os"}, before)
        self.assertEqual(next(each["line"] for each in found if each["was"] == "PRICE = 180"), 4)

    def test_the_audit_refuses_while_a_test_is_red_or_the_tests_fail_with_nothing_changed(self):
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8").replace("recorded", "noted")})
        self.refused(("audit",), "the tests fail with nothing changed", "they are made to pass first")

    def test_a_criterion_whose_changes_none_noticed_reads_as_held_by_nothing(self):
        said = io.StringIO()
        record = {"runs": 2, "seconds": 1.0, "changes": {"c1": {"path": "a.py", "line": 1, "was": "x = 1", "becomes": "x = 2", "kind": "number", "row": ROW1, "noticed": False, "there": True, "resolved": None},
                                                         "c2": {"path": "a.py", "line": 2, "was": "y()", "becomes": None, "kind": "removed", "row": ROW1, "noticed": False, "there": True, "resolved": None}}}
        code = builder.say_audit({}, {"rows": [ROW1]}, record, {"uv.lock": "the stack's"}, ["tmpl"], said)
        self.assertEqual(code, 1)
        self.assertIn(f"- {ROW1}: nothing fails when its code is broken (2 changes, none noticed)", said.getvalue())
        self.assertIn("  - NOT NOTICED: c2 a.py:2 `y()` removed", said.getvalue())
        self.assertIn("- left alone, as no code: uv.lock (the stack's)", said.getvalue())
        self.assertIn("knows no comment mark for files ending tmpl", said.getvalue())


class Resolve(Cycled):
    def setUp(self):
        super().setUp()
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n"})
        self.build("audit")
        self.limit = self.change("LIMIT")

    def test_a_line_still_there_and_called_deleted_is_refused_and_one_deleted_is_resolved(self):
        self.refused(("resolve", self.limit, "deleted"), "the line is still there (till.py:7 `LIMIT = 3`)", f"resolve {self.limit} test TEST")
        self.assertIsNone(self.audit()["changes"][self.limit]["resolved"])
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8").replace("LIMIT = 3\n", "")})
        said = self.ok("resolve", self.limit, "deleted")
        self.assertIn(f"resolved: {self.limit}: the line `LIMIT = 3` is no longer in till.py", said)
        self.assertEqual(self.audit()["changes"][self.limit]["resolved"]["how"], "deleted")
        self.refused(("resolve", self.limit, "test", AMOUNT), "is no longer in till.py, so no test can fail on a change to it")

    def test_a_test_named_that_does_not_fail_on_the_change_is_refused(self):
        self.refused(("resolve", self.limit, "test", AMOUNT), f"{AMOUNT} does not fail on that change", "it still passes", "it is deleted")
        self.assertIsNone(self.audit()["changes"][self.limit]["resolved"])
        self.assertEqual((self.project / "till.py").read_text(encoding="utf-8").count("LIMIT = 3\n"), 1, "the line is put back as it was")

    def test_a_test_that_fails_on_the_change_and_passes_without_it_resolves_it_and_that_is_its_red_and_green(self):
        price = self.change("PRICE")
        self.assertEqual(self.audit()["changes"][price]["resolved"]["test"], AMOUNT)
        red, green = [each for each in self.stamps() if each["test"] == AMOUNT]
        self.assertEqual((red["what"], red["on"], red["kind"], green["what"], green["hash"]), ("red", price, "branch", "green", red["hash"]))
        self.refused(("green", AMOUNT), f"was seen red on the change {price} and green without it")

    def test_what_is_resolved_is_a_change_of_this_audit_that_no_test_noticed(self):
        noticed = next(name for name, each in self.audit()["changes"].items() if each["noticed"])
        self.refused(("resolve", "c0000000", "deleted"), "'c0000000' is no change of this step's audit", f"The changes no test noticed: {self.limit}")
        self.refused(("resolve", noticed, "deleted"), "is a change a test noticed: there is nothing to resolve")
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
        self.assertIn("The design's `Faked:` line allows: payright at its wire, clock. 3 lines of the tests fake, stub or replace something:", said)
        self.assertIn("- at the wire: tests/payright.py:5 `class StandIn(http.server.BaseHTTPRequestHandler):`: stands for payright at its wire", said)
        self.assertIn("- at the wire: tests/test_time.py:3 `with mock.patch('time.time', return_value=0):`: stands for clock", said)
        self.assertTrue(said.endswith("Not found here: a fake written with none of those words, which the audit shows as a criterion held by nothing, and the readers find.\n"), said)

    def test_a_fake_that_names_a_part_of_the_project_is_refused_whatever_it_says_it_stands_for(self):
        self.lay({"till.py": TILL, "shop/renewal.py": "def record():\n    pass\n",
                  "tests/test_a.py": "# kd-fake: PayRight\nfrom unittest import mock\nmock.patch.object(till, 'PRICE', 1)\nmock.patch('shop.renewal.record')\njest.mock('../shop/renewal')\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: tests/test_a.py:3 `mock.patch.object(till, 'PRICE', 1)`: it names `till`, a part of this project: nothing of the slice is faked", said)
        self.assertIn("tests/test_a.py:4 `mock.patch('shop.renewal.record')`: it names `shop.renewal`", said)
        self.assertIn("tests/test_a.py:5 `jest.mock('../shop/renewal')`: it names `shop/renewal`", said)
        self.assertEqual(said.count("- REFUSED: "), 3, "the line that loads the faking tool names no part and is not refused")

    def test_a_fake_that_does_not_say_what_it_stands_for_or_names_what_the_design_does_not_allow_is_refused(self):
        self.lay({"tests/helpers.py": "class FakeStore:\n    pass\n", "tests/test_b.py": "# kd-fake: the database\nstub = object()\n"})
        code, said = self.build("fakes")
        self.assertEqual(code, 1, said)
        self.assertIn("tests/helpers.py:1 `class FakeStore:`: the file does not say what it stands for: a line `kd-fake: WHAT` names one thing of the design's `Faked:` line (payright at its wire, clock)", said)
        self.assertIn("tests/test_b.py:2 `stub = object()`: its file says it stands for 'database', which the design's `Faked:` line does not allow", said)

    def test_a_stand_in_kept_among_the_tests_under_the_name_of_one_of_the_projects_files_is_not_taken_for_that_file(self):
        self.lay({"payright.py": "def pay():\n    return 1\n", "tests/test_a.py": "# kd-fake: PayRight\nfrom tests.fakes.payright import FakePayRight\nfake_payright = FakePayRight()\n"
                                                                              "const standIn = require('./helpers/payright')\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("- at the wire: ")), (0, 3), said)
        self.lay({"tests/test_a.py": "# kd-fake: PayRight\nmock.patch('payright.pay')\njest.mock('../payright')\n"})
        code, said = self.build("fakes")
        self.assertEqual((code, said.count("it names `payright`, a part of this project")), (1, 2), said)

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
        self.assertEqual(self.git("worktree", "list").count("\n"), 0, "no clean copy is left behind")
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
                each["hash"] = builder.content({"project": self.project}, RENEW)
        self.keep(kept)

    def test_a_step_that_holds_is_committed_by_the_script_after_its_check_passed_on_the_commit_in_a_folder_of_its_own(self):
        base = self.git("rev-parse", "HEAD")
        (self.project / ".env").write_text("PAYRIGHT_ADDRESS=http://127.0.0.1:9\n", encoding="utf-8")       # ignored: it is in no commit and no clean copy
        said = self.ok("gate", "Renewing: she is shown her renewal is recorded")
        self.assertEqual(said.count("- yes: "), 8, said)
        self.assertNotIn("- NO", said)
        self.assertIn("- yes: each of the 2 tests the step added or changed has its recorded red, on the content it has now, and its green", said)
        self.assertIn(f"- yes: each of the step's 2 rows is named by one test, but {ROW2}, which waits on a gap", said)
        self.assertIn("- yes: the audit made 8 small changes to the lines the step added, and each was noticed by the tests or is resolved", said)
        self.assertIn("- yes: the plan's documents are byte for byte as they were", said)
        self.assertIn("- yes: the tests pass as the step stands (`uv run python -m unittest`), and no file the step added among the tests is one they pass without", said)
        self.assertIn("- yes: `sh check.sh` passes on the commit itself, in a new folder that held what the commit holds and nothing else, after `uv sync --frozen`", said)
        self.assertIn(f"The build stops here: {ROW2} waits on a gap", said)
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"Step 1 is committed: {head[:7]} Renewing: she is shown her renewal is recorded", said)
        self.assertEqual(self.git("rev-parse", "HEAD^"), base)
        self.assertEqual(self.git("show", "--name-only", "--format=%s", "HEAD").splitlines(), ["Renewing: she is shown her renewal is recorded", "", "box.py", AMOUNT, RENEW, "till.py"])
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD"), "build/slice-001")
        step = self.register()["steps"]["1"]
        self.assertEqual((step["commit"], step["waits"], step["fakes"]), (head, [ROW2], []))
        self.assertEqual(step["said"], "said, never gated: one test a criterion; 1 tests of a branch; 16 lines of test to 7 of code (2.3 to one: over two to one, which is said in the pull request). "
                                       "Assertions a test are not counted: no script finds an assertion in every language")
        self.assertNotIn("lines of test", said, "what is said of the tests in proportion is recorded, and not said to a builder")
        self.assertIn(f": {head}.\nWaiting on a gap: {ROW2}.\nsaid, never gated: ", self.made.joinpath("register.md").read_text(encoding="utf-8"))
        self.assertEqual(self.runs(), ["uv run python -m unittest", "uv sync --frozen" + CLEAN, "sh check.sh" + CLEAN], "no audit: nothing came after the step's own")
        clean = {at for _command, at, _handed in self.machine.handed if at}
        self.assertEqual(len(clean), 1)
        self.assertNotEqual(pathlib.Path(clean.pop()).resolve(), self.project.resolve())
        self.assertEqual({handed for _command, _at, handed in self.machine.handed}, {str(self.made / "register.json")}, "every run is handed where the register is, the clean copy's too")
        self.assertEqual(self.git("worktree", "list").count("\n"), 0)
        self.refused(("gate", "Again"), "no step is open")

    def test_no_step_is_opened_while_a_gap_stands_and_the_row_that_waited_is_held_by_a_later_step_once_the_plan_is_drawn_again(self):
        self.ok("gate", "Renewing")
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
        self.ok("gate", "Renewing")
        self.assertEqual(seen, [True])
        self.assertNotIn("KD_REGISTER", os.environ)

    def test_a_check_that_fails_from_a_clean_state_refuses_and_nothing_is_committed(self):
        self.machine.told = [("sh check.sh", (1, "FAILED (failures=1)"))]
        said = self.no("- NO: the stack's check is not green from a clean state: `sh check.sh` fails there: FAILED (failures=1)")
        self.assertEqual(said.count("- yes: "), 7)
        self.assertEqual(self.git("status", "--porcelain").count("\n"), 3, "the step's files are as they were, in no commit")

    def test_a_project_that_changed_while_the_gate_checked_it_is_refused(self):
        self.machine.told = [("sh check.sh", lambda command: ((self.project / "late.py").write_text("x = 1\n", encoding="utf-8"), (0, ""))[1])]
        self.no("- NO: the project changed while the gate checked it: the `gate` is run again, on the project as it stands now")

    def test_tests_that_do_not_pass_as_the_step_stands_are_refused_before_any_commit_is_made(self):
        (self.project / "box.py").unlink()
        said = self.no("- NO: the tests do not pass as the step stands (`uv run python -m unittest`: FAILED (failures=2)): they are made to pass first")
        self.assertEqual((said.count("- yes: "), self.runs()), (6, ["uv run python -m unittest"]))

    def test_a_test_changed_after_its_red_and_a_test_with_no_red_are_refused(self):
        self.lay({RENEW: A_TEST + "\n\n# and a row more\n", "tests/test_more.py": A_TEST.replace("/ 1", "/ 2"), "tests/test_bare.py": "import unittest\n"})
        self.unchecked(f"- NO: {RENEW} is not the test that was seen red: its content changed since",
                       "- NO: tests/test_more.py has no recorded red: it is seen failing first (`red tests/test_more.py`)",
                       "- NO: tests/test_bare.py: it carries 0 marks, and a test names one thing")

    def test_a_test_only_folded_another_way_after_its_green_passes_the_gate(self):
        self.lay({RENEW: FOLDED})
        said = self.ok("gate", "Renewing")
        self.assertIn("- yes: each of the 2 tests the step added or changed has its recorded red, on the content it has now, and its green", said)
        self.assertEqual(self.git("show", f"HEAD:{RENEW}"), FOLDED.replace("\r\n", "\n").strip())

    def test_a_row_named_by_no_test_or_by_two_and_a_test_naming_another_steps_row_are_refused(self):
        kept = self.register()
        row = start.register.row(kept, ROW2)
        row["stamps"] = [each for each in row["stamps"] if each["what"] != "gap"]
        self.keep(kept)
        self.lay({"tests/test_again.py": A_TEST, "tests/test_other.py": A_TEST.replace("renew-and-pay / 1", "A931")})
        self.unchecked(f"- NO: {ROW2} is named by no test: its test is written and seen red (`kd-holds: {ROW2}`), or what the plan lacks for it is recorded with the `gap` command",
                       f"- NO: {ROW1} is named by 2 tests (tests/test_again.py, {RENEW}): one test a criterion",
                       "- NO: tests/test_other.py names A931, which step 1 does not hold")

    def test_a_line_added_after_the_audit_is_audited_by_the_gate_itself_and_a_change_not_resolved_is_refused(self):
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n"})
        said = self.no("The audit of step 1: 9 small changes to the lines it added, 1 not yet made", "The tests and the stack's check were not run")
        limit = self.change("LIMIT")
        self.assertIn(f"- NO: no test noticed {limit} till.py:7 `LIMIT = 3` becomes `LIMIT = 4`: resolve {limit} deleted, or resolve {limit} test TEST", said)
        self.assertEqual(self.runs(), ["uv run python -m unittest"] * 2, "the audit's two runs: with nothing changed, and with its one change")
        self.machine.asked.clear()
        self.unchecked(f"- NO: no test noticed {limit}")
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8").replace("LIMIT = 3\n", "")})
        self.ok("resolve", limit, "deleted")
        self.assertIn("Step 1 is committed: ", self.ok("gate", "Renewing"))

    def test_the_gate_does_not_audit_while_something_else_is_refused_and_says_the_audit_is_its_own_to_run(self):
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8") + "LIMIT = 3\n", "planning/slice-002/004_slice.md": "# A slice the build wrote\n"})
        said = self.unchecked("- NO: 1 documents of the plan are not as they were",
                              "- NO: 1 small changes to the lines the step added are not yet made by the audit (the first: till.py:7): the gate makes them itself, once nothing else is refused.")
        self.assertNotIn("The audit of step 1", said)

    def test_a_step_never_audited_is_audited_by_the_gate_and_committed_where_every_change_is_noticed(self):
        (self.made / "audit.json").unlink()
        said = self.ok("gate", "Renewing")
        self.assertIn("The audit of step 1: 8 small changes to the lines it added, 8 not yet made", said)
        self.assertIn("Every change is noticed or resolved.", said)
        self.assertIn("- yes: the audit made 8 small changes to the lines the step added, and each was noticed by the tests or is resolved", said)
        self.assertLess(said.index("Every change is noticed or resolved."), said.index("- yes: each of the 2 tests"))
        self.assertEqual(len(self.runs()), 9 + 1 + 2, "the audit's runs, the tests as the step stands, and the install and the check in the clean copy")

    def test_an_audit_the_gate_cannot_run_refuses_in_one_line(self):
        self.lay({"till.py": (self.project / "till.py").read_text(encoding="utf-8").replace("recorded", "noted")})
        self.refused(("gate", "Renewing"), "the tests fail with nothing changed", "they are made to pass first, then the audit")
        self.assertEqual(self.register()["steps"]["1"]["commit"], "")

    def test_a_file_the_step_added_among_the_tests_that_carries_no_mark_and_that_nothing_needs_is_refused_and_a_helper_is_not(self):
        hidden = A_TEST.replace("# kd-holds: renew-and-pay / 1\n", "").replace("recorded", "noted")       # a test no red was recorded for, and it fails
        self.lay({"tests/checks.py": hidden, "tests/support/__init__.py": "", "tests/support/unused.txt": "made up\n"})
        said = self.no("- NO: tests/checks.py is among the tests, carries no mark, and the tests pass without it", "where nothing needs it, it is taken out",
                       "- NO: tests/support/unused.txt is among the tests, carries no mark, and the tests pass without it")
        self.assertEqual((said.count("- yes: "), said.count("- NO: ")), (6, 2), "an empty file holds no test, and is not tried")
        self.assertEqual(self.runs(), ["uv run python -m unittest"] * 3, "the tests as the step stands, and once without each")
        self.assertEqual((self.project / "tests" / "checks.py").read_text(encoding="utf-8"), hidden, "each is put back")
        for name in ("tests/checks.py", "tests/support/unused.txt", "tests/support/__init__.py"):
            (self.project / name).unlink()
        self.lay({"tests/made_up.py": "# kd-fake: the clock\nFAKE_NOW = 0\nWHAT = \"renew\"\n"})
        self.renew_is(A_TEST.replace("import unittest\n", "import unittest\n\nfrom tests import made_up\n").replace('"box.py", "renew"', '"box.py", made_up.WHAT'))
        self.ok("gate", "Renewing")
        self.assertIn("tests/made_up.py", self.git("show", "--name-only", "--format=", "HEAD"))
        self.assertEqual(self.register()["steps"]["1"]["fakes"], [{"file": "tests/made_up.py", "line": 2, "says": "FAKE_NOW = 0", "stands for": "clock"}],
                         "the fake list is recorded on the step at its commit")

    def test_a_fake_of_a_part_of_the_slice_is_refused(self):
        self.lay({"tests/helpers.py": "from unittest import mock\nimport till\nquiet = mock.patch.object(till, 'answer')\n"})
        self.unchecked("- NO: tests/helpers.py:3 `quiet = mock.patch.object(till, 'answer')`: it names `till`, a part of this project")

    def test_a_document_of_the_plan_changed_or_added_under_the_build_is_refused(self):
        self.lay({"planning/slice-002/004_slice.md": "# A slice the build wrote\n"})
        self.unchecked("- NO: 1 documents of the plan are not as they were when the step began (the first: planning/slice-002/004_slice.md)", "a thing the plan lacks is a `gap`")

    def test_a_file_the_stack_says_is_never_committed_and_a_line_that_reads_as_a_secret_are_refused(self):
        ignore = self.project / ".gitignore"
        ignore.write_text(ignore.read_text(encoding="utf-8").replace(".env\n", ""), encoding="utf-8", newline="\n")
        key = "sk_" + "live_" + "abcdefgh12345678"
        self.lay({".env": "PAYRIGHT_SECRET_KEY=x\n", "settings.py": f"PAYRIGHT = '{key}'\n", "tests/made_up.py": "API_TOKEN = \"made-up-4242-abcd\"\n"})
        self.build("audit")
        self.machine.asked.clear()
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
            marks = [builder.content(read, name) for name in "abcde"]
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
                ("a.py", "    if days <= 10 and paid == \"yes\":  # at most 10\n", [("turned", "    if days < 10 and paid == \"yes\":  # at most 10\n"), ("number", "    if days <= 11 and paid == \"yes\":  # at most 10\n"),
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

    def test_a_line_that_is_all_comment_is_not_changed_in_a_kind_of_file_whose_comments_are_known(self):
        for path, text, quiet in (("a.py", "# one\nx = 1\n\n\"\"\"Two\nlines.\"\"\"\ny = 2  # three\n'''One line.'''\n", {0, 2, 3, 4, 6}),
                                  ("a.ts", "// one\n/* two\n   three */\nlet x = 1; // four\n/** five */ let y = 2;\n", {0, 1, 2}),
                                  ("a.html", "<!-- one -->\n<p>two</p>\n<!--\nthree\n-->\n", {0, 2, 3, 4}), ("a.c", "#include <x.h>\n// one\n", {1}), ("a.sql", "-- one\nselect 1;\n", {0})):
            self.assertEqual(builder.comments(path, text.splitlines()), (quiet, True), path)
        self.assertEqual(builder.comments("a.tmpl", ["# perhaps a comment", "", "x"]), ({1}, False), "an unknown kind of file: only a blank line is passed over, and that is said")

    def test_what_the_stack_says_is_never_committed_is_found_at_any_depth(self):
        for path, pattern, wanted in ((".env", ".env", True), ("web/.env", ".env", True), ("data/held.db", "*.db", True), (".venv/bin/python", ".venv/", True),
                                      ("a/__pycache__/b.pyc", "__pycache__/", True), ("env.py", ".env", False), ("shop/db.py", "*.db", False), ("venv.py", ".venv/", False)):
            self.assertEqual(builder.never_committed(path, pattern), wanted, (path, pattern))

    def test_the_shapes_of_a_secret_are_found_and_plain_code_is_not(self):
        shape = lambda line: next((name for name, each in builder.SECRETS if each.search(line)), None)   # noqa: E731
        for line, name in (("-----BEGIN RSA " + "PRIVATE KEY-----", "a private key"), ("key = AKIA" + "ABCDEFGHIJKLMNOP", "a cloud access key"), ("ghp_" + "a" * 36, "a code host's token"),
                           ("password = \"correct-horse-42\"", "a value written beside a secret's name"), ("\"apiKey\": \"abcdef123456\"", "a value written beside a secret's name")):
            self.assertEqual(shape(line), name, line)
        for line in ("key = os.environ[\"PAYRIGHT_SECRET_KEY\"]", "token = secrets.token_hex(16)", "password = \"\"", "secret_key = settings.secret_key", "sk_test_ is how a test key begins"):
            self.assertIsNone(shape(line), line)

    def test_every_refusal_this_script_cannot_decide_in_every_language_is_said(self):
        self.assertEqual(builder.LIMITS.count("\n- "), 6)


if __name__ == "__main__":
    unittest.main()
