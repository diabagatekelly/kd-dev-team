"""The script that conducts: a cut into steps checked against the register and kept, and one builder after another, each session a stand-in that
calls the builder's own script as a session would; after each, the gate's result checked and the audit run on the step's commit. The project and
the machine are the builder's tests' own (`test_builder.py`): real git, the playhouse's plan, real runs of Python's own test runner. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tb = _load("test_builder")
conduct = _load("conduct")
conduct.builder, conduct.start, conduct.register, conduct.Refused = tb.builder, tb.start, tb.start.register, tb.builder.Refused      # one copy of each script, as the builder's tests have them
ROW1, ROW2 = tb.ROW1, tb.ROW2
RECEIPT_AT = "tests/test_receipt.py"
RECEIPT = tb.A_TEST.replace("# kd-holds: renew-and-pay / 1", "# kd-fixes: cold-1:3").replace("class Renew", "class Receipt").replace(
    '"box.py", "renew"', '"box.py", "receipt"').replace('"Your renewal is recorded."', '"Your receipt."')


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


class Conducted(tb.Building):
    def conduct(self, *arguments):
        said = io.StringIO()
        code = conduct.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def names(self):
        return [row["name"] for row in self.register()["rows"]]

    def write_cut(self, steps):
        path = self.top / "cut-written.json"
        path.write_text(json.dumps({"steps": steps}), encoding="utf-8")
        return str(path)

    def cut_in_two(self):
        rest = [name for name in self.names() if name not in (ROW1, ROW2)]
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW1, ROW2], "ends with": "she renews, and is thanked"}, {"rows": rest, "ends with": "the rest of the slice"}]))
        self.assertEqual(code, 0, said)
        return rest


class TheCut(Conducted):
    def test_a_cut_that_puts_every_row_in_one_step_is_kept_numbered_from_1(self):
        rest = self.cut_in_two()
        kept = json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))
        self.assertEqual([(each["step"], each["rows"], each["ends with"]) for each in kept["steps"]],
                         [("1", [ROW1, ROW2], "she renews, and is thanked"), ("2", rest, "the rest of the slice")])
        self.assertEqual(kept["plan"], self.register()["plan"])

    def test_a_cut_with_a_row_in_two_steps_or_in_none_an_unknown_row_a_step_that_says_not_what_runs_or_too_few_steps_is_refused_and_nothing_is_kept(self):
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW1, "A000"], "ends with": "x"}, {"rows": [ROW1], "ends with": " "}]))
        self.assertEqual(code, 1, said)
        for words in ("- NO: step 1 names A000, which is no row of the register", f"- NO: {ROW1} is in steps 1, 2: a row is in one step",
                      f"- NO: {ROW2} is in no step: every row of the register is in one", "- NO: step 2 does not say what runs at its end",
                      "The cut is refused: nothing is kept."):
            self.assertIn(words, said)
        code, said = self.conduct("cut", self.write_cut([{"rows": self.names(), "ends with": "all of it"}]))
        self.assertIn("- NO: the cut has 1 steps: a slice is cut into 2 to 8", said)
        self.assertFalse((self.made / conduct.CUT).exists())

    def test_a_cut_that_is_no_list_of_steps_is_refused_in_one_line(self):
        path = self.top / "cut-written.json"
        for text in ("not JSON", json.dumps({"steps": [{"rows": []}]})):
            path.write_text(text, encoding="utf-8")
            code, said = self.conduct("cut", str(path))
            self.assertEqual((code, said.count("- REFUSED: ")), (1, 1), said)


class TheConductor(Conducted):
    """Each session is a stand-in put at the seam: it calls the builder's script as a builder would."""

    def setUp(self):
        super().setUp()
        self.rest = self.cut_in_two()
        self.started, self.does = [], {}
        original = conduct.session
        self.addCleanup(setattr, conduct, "session", original)
        conduct.session = self.session

    def session(self, command, project, environ, **more):
        self.started.append((command, environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ.get("KD_REGISTER"), pathlib.Path(project)))
        self.does.get(environ["KD_STEP"], lambda: None)()
        return 0, 1.5

    def renew_and_thank(self):
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()
        self.lay({tb.THANKS: tb.A_SECOND})
        self.ok("red", tb.THANKS)
        self.lay({"till.py": tb.TILL_THANKS})
        self.ok("green", tb.THANKS)
        self.ok("gate", "Renewing, and a word of thanks")

    def test_each_step_is_handed_to_a_session_then_its_commit_is_checked_and_audited_and_the_next_is_handed_on(self):
        self.does["1"] = self.renew_and_thank
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertEqual(code, 1, said)
        self.assertEqual([(command, step, rows) for command, step, rows, _at, _project in self.started], [("the builder", "1", [ROW1, ROW2]), ("the builder", "2", self.rest)])
        self.assertEqual({(at, project.resolve()) for *_rest, at, project in self.started}, {(str(self.made / "register.json"), self.project.resolve())})
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"- the gate committed step 1 at {head[:7]}", said)
        self.assertIn("The audit of step 1, on its commit", said)
        self.assertIn("The build stops at step 2: the gate's result is not as the cut says:\n- step 2 was never opened", said)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))
        first = record["steps"]["1"]
        self.assertEqual((first["session"], first["gate"]["holds"], first["gate"]["commit"], first["gate"]["waits"]),
                         ({"ended": 0, "seconds": 1.5, "cost usd": None, "turns": 0, "how": "finished", "why": "its command ended 0",
                           "kept in": "building/slice-001/sessions/step-1/1"}, True, head, []))
        findings = json.loads((self.made / "audit-1.json").read_text(encoding="utf-8"))["findings"]
        self.assertEqual(first["audit"], {"findings": len(findings), "kept in": "building/slice-001/audit-1.json"})
        self.assertIn("SEASON", " ".join(each["change"] for each in findings), "the line written ahead of any test is a finding, and refused nothing")
        self.assertEqual(record["steps"]["2"]["gate"], {"holds": False, "wrong": ["step 2 was never opened: the session ended before `builder.py step`"]})
        self.assertEqual(self.git("status", "--porcelain"), "", "the audit changed nothing in the project")

    def receipt(self, *opened):
        def fixer():
            self.ok("step", "2", *opened)
            self.lay({RECEIPT_AT: RECEIPT})
            self.ok("red", RECEIPT_AT)
            self.lay({"till.py": tb.TILL_THANKS + '    if what == "receipt":\n        return "Your receipt."\n\n\nKEPT_DAYS = 30\n'})
            self.ok("green", RECEIPT_AT)
            self.ok("gate", "A receipt is given when she asks for one")
        return fixer

    def test_a_fix_is_handed_to_a_fixer_session_its_gate_checked_and_its_lines_audited_as_any_steps(self):
        self.renew_and_thank()
        self.does["2"] = self.receipt("--fix", "cold-1:3")
        code, said = self.conduct("fix", "cold-1:3", "--command", "the fixer", "--audit")
        self.assertEqual(code, 0, said)
        self.assertEqual([(command, step, rows) for command, step, rows, _at, _project in self.started], [("the fixer", "2", ["cold-1:3"])])
        self.assertIn("The audit of step 2, on its commit", said)
        self.assertIn("The fix is committed and audited: step 2.", said)
        findings = json.loads((self.made / "audit-2.json").read_text(encoding="utf-8"))["findings"]
        self.assertIn("KEPT_DAYS", " ".join(each["change"] for each in findings), "a line the fix added that no test notices is a finding")
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["2"]
        self.assertEqual((record["fix"], record["gate"]["holds"], record["audit"]["findings"]), (True, True, len(findings)))

    def test_a_fix_the_session_opened_as_no_fix_or_left_uncommitted_stops_in_plain_words(self):
        self.renew_and_thank()
        self.does["2"] = lambda: self.ok("step", "2", "--fix", "cold-1:3")
        code, said = self.conduct("fix", "cold-1:3", "--command", "the fixer", "--audit")
        self.assertEqual(code, 1, said)
        self.assertIn("The fix stops at step 2: the gate's result is not as the fix asks:\n- step 2 is not committed", said)
        self.assertFalse((self.made / "audit-2.json").exists())
        for arguments in (("fix", "--command", "the fixer"), ("fix", "cold-1:3", "--command"), ("fix", "cold-1:3", "--command", "x", "--other")):
            self.assertEqual(self.conduct(*arguments)[0], 2, arguments)
        self.assertIn("step 2 is open and not committed: its gate comes first, then the fix", self.conduct("fix", "cold-1:4", "--command", "the fixer")[1])

    def test_a_step_already_committed_is_not_handed_again(self):
        self.does["1"] = self.renew_and_thank
        self.conduct("run", "--command", "the builder")
        self.started.clear()
        self.conduct("run", "--command", "the builder")
        self.assertEqual([step for _command, step, *_rest in self.started], ["2"])

    def test_without_audit_asked_for_a_step_is_committed_and_checked_and_no_audit_is_run(self):
        self.does["1"] = self.renew_and_thank
        code, said = self.conduct("run", "--command", "the builder")
        self.assertIn("- the gate committed step 1 at", said)
        self.assertNotIn("The audit of step 1", said)
        self.assertFalse((self.made / "audit-1.json").exists())
        self.assertNotIn("audit", json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"])
        self.assertEqual(self.conduct("run", "--command", "the builder", "--other")[0], 2)

    def test_a_step_left_waiting_on_a_gap_is_audited_and_stops_the_build(self):
        def renew():
            self.ok("step", "1", ROW1, ROW2)
            self.cycle()
            self.ok("gap", ROW2, "answers", "the plan does not say what she is thanked with")
            self.ok("gate", "Renewing: her ticket renewed")
        self.does["1"] = renew
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertEqual(code, 1, said)
        self.assertIn(f"The build stops at step 1: {ROW2} waits on a gap, which goes to its planning stage", said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1"])
        self.assertTrue((self.made / "audit-1.json").is_file())

    def test_a_step_the_gate_did_not_commit_or_opened_with_other_rows_stops_the_build_in_plain_words(self):
        self.does["1"] = lambda: (self.ok("step", "1", ROW1), self.cycle())
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertIn(f"- step 1 was opened with {ROW1}, and the cut gives it {ROW1}, {ROW2}", said)
        self.assertIn("- step 1 is not committed: its gate made no commit before the session ended", said)
        self.assertFalse((self.made / "audit-1.json").exists(), "a step not committed is not audited")

    def test_a_commit_made_after_the_gate_or_a_file_left_in_no_commit_is_seen(self):
        def renew_then_more():
            self.renew_and_thank()
            self.lay({"notes.py": "LATER = 1\n"})
        self.does["1"] = renew_then_more
        code, said = self.conduct("run", "--command", "the builder")
        self.assertIn("- 1 files are changed and in no commit after the step's gate (the first: notes.py)", said)

    def test_no_cut_a_cut_made_before_the_plan_was_drawn_again_and_no_command_are_refused(self):
        (self.made / conduct.CUT).unlink()
        self.assertIn("there is no cut yet", self.conduct("run", "--command", "the builder")[1])
        self.cut_in_two()
        self.plan_drawn_again()
        self.assertIn("the plan was drawn again after the cut was made", self.conduct("run", "--command", "the builder")[1])
        self.assertEqual(self.conduct("run", "--command")[0], 2)
        self.assertEqual(self.started, [])

    def test_every_command_refuses_outside_the_vm(self):
        self.machine.leave()
        for arguments in (("cut", "x"), ("run", "--command", "the builder")):
            self.assertEqual(self.conduct(*arguments), (1, f"- REFUSED: {conduct.start.INSIDE_ONLY}\n"))


class TheSeam(unittest.TestCase):
    def test_the_session_is_the_command_run_in_the_projects_folder_with_the_step_in_its_environment(self):
        line = f'"{sys.executable}" -I -c "import os, sys; sys.exit(int(os.environ[\'KD_STEP\']) + len(os.listdir(\'.\')))"'
        with tempfile.TemporaryDirectory() as here:
            code, seconds = conduct.session(line, here, {**os.environ, "KD_STEP": "3"})
        self.assertEqual(code, 3)
        self.assertGreaterEqual(seconds, 0)


if __name__ == "__main__":
    unittest.main()
