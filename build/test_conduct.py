"""The script that conducts: a cut into steps checked against the register and kept, and one builder after another, each session a stand-in that
calls the builder's own script as a session would; after each, the gate's result checked and the audit run on the step's commit. The project and
the machine are the builder's tests' own (`test_builder.py`): real git, the playhouse's plan, real runs of Python's own test runner. No model, no cost.

    python3 -I -m unittest -q
"""
import copy
import importlib.util
import io
import json
import os
import pathlib
import re
import shutil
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

    def stale(self):
        path = self.made / conduct.CUT
        path.write_text(json.dumps({**json.loads(path.read_text(encoding="utf-8")), "plan": "as it was drawn before"}), encoding="utf-8")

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

    def test_a_principles_step_built_stands_after_the_register_is_made_again_unless_the_plan_changed_its_row(self):
        # Met in the owner's build on 0.1.27: the principles way writes no stamps, so after the register was made again every row its seven steps
        # built read as unbuilt, and a second cut would have dealt them all again.
        rest = self.cut_in_two()
        data = self.register()
        head = self.git("rev-parse", "HEAD")
        data["steps"] = {"1": {"rows": [ROW1, ROW2], "way": "principles", "base": head, "commit": head, "plan": "as it was"}}
        self.keep(data)
        stand, built = conduct.standing(self.read(), self.register())
        self.assertEqual(built, {ROW1: "1", ROW2: "1"}, "rows the plan did not change stand: their words as the plan had them at the step's commit")
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW1, *rest], "ends with": "all again"}]))
        self.assertIn(f"- NO: step 2 names {ROW1}, which step 1 built and committed", said)
        marks = {row["name"]: row["mark"] for row in data["rows"]}
        data["steps"]["1"]["marks"] = {ROW1: marks[ROW1], ROW2: "the words it had once"}
        self.keep(data)
        stand, built = conduct.standing(self.read(), self.register())
        self.assertEqual(built, {ROW1: "1"}, "a row whose words the plan changed is left for the new cut, as on the protocol's way")

    def test_a_cut_made_again_holds_the_rows_left_and_what_is_built_stands(self):
        # Met on 2026-12-14: after a gap, a second cut dealt every row again, and the builder's script refused its step 2, which step 1 had built.
        rest = self.cut_in_two()
        data = self.register()
        data["steps"] = {"1": {"rows": [ROW1, ROW2], "way": "one", "base": "a" * 40, "commit": "b" * 40, "waits": [ROW2]}}
        conduct.register.stamp(data, ROW1, "green", "2026-12-14T00:00:00Z")
        self.keep(data)
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW1, *rest], "ends with": "all again"}, {"rows": [ROW2], "ends with": "the gap's row"}]))
        self.assertEqual(code, 1, said)
        self.assertIn(f"- NO: step 2 names {ROW1}, which step 1 built and committed", said)
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW2], "ends with": "the row that waited"}, {"rows": rest, "ends with": "the rest"}]))
        self.assertEqual(code, 0, said)
        kept = json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))
        self.assertEqual([(each["step"], each["rows"], each["ends with"]) for each in kept["steps"]],
                         [("1", [ROW1, ROW2], "she renews, and is thanked"), ("2", [ROW2], "the row that waited"), ("3", rest, "the rest")])
        self.assertIn("1 steps built already, which stand", said)
        values = conduct.cut_values(self.read(), self.register(), self.made / "sessions" / "cut" / "1")
        self.assertTrue(values["rows"].startswith("(Steps 1 to 1 are built and committed"))
        self.assertNotIn(f"`{ROW1}`", values["rows"])
        self.assertIn(f"`{ROW2}`", values["rows"])

    def test_after_the_ends_fix_a_row_the_plan_changed_is_left_and_its_step_numbered_after_the_fix(self):
        # Met on 2026-12-14: gaps of the end's fixer went to planning, which changed a built row; the cut handed no row, and its session named the findings.
        rest = self.cut_in_two()
        data = self.register()
        for name in self.names():
            conduct.register.stamp(data, name, "green", "2026-12-14T00:00:00Z")
        step = {"way": "one", "base": "a" * 40, "commit": "b" * 40, "waits": []}
        data["steps"] = {"1": {**step, "rows": [ROW1, ROW2]}, "2": {**step, "rows": rest}, "3": {**step, "way": "fix", "rows": ["code:1"], "waits": ["code:1"]}}
        self.keep(data)
        self.stale()
        code, said = self.conduct("cut", "--command", "true")
        self.assertEqual(code, 0, said)
        self.assertIn("The cut is kept as it stands", said)
        self.assertEqual(json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))["plan"], data["plan"])
        conduct.register.row(data, ROW1)["stamps"] = []
        self.keep(data)
        self.stale()
        self.assertEqual(conduct.standing(self.read(), data)[1], {ROW2: "1", **{name: "2" for name in rest}})
        code, said = self.conduct("cut", self.write_cut([{"rows": [ROW1], "ends with": "the row said differently"}]))
        self.assertEqual(code, 0, said)
        self.assertEqual([each["step"] for each in json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))["steps"]], ["1", "2", "4"])

    def test_rows_left_when_the_built_steps_fill_the_slice_go_in_one_step_more(self):
        # Met on 2026-12-14: gaps left rows waiting after the eighth step, and no cut could hold them.
        rest = self.cut_in_two()
        data = self.register()
        data["steps"] = {str(n): {"rows": [ROW1], "way": "one", "base": "a" * 40, "commit": "b" * 40, "waits": [ROW1, ROW2, *rest]} for n in range(1, conduct.MOST + 1)}
        self.assertEqual(conduct.room(conduct.standing(self.read(), data)[0]), (1, 1))
        self.assertEqual(conduct.room([]), (conduct.FEWEST, conduct.MOST))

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
        self.handed.append({name: environ.get(name) for name in ("KD_OPEN_STEP", "KD_MAX_MINUTES")})
        self.does.get(environ["KD_STEP"], lambda: None)()
        return self.ends.get(environ["KD_STEP"], 0), 1.5

    @property
    def handed(self):
        return self.__dict__.setdefault("handed_", [])

    @property
    def ends(self):
        """How each step's stand-in session ends: 0, or None where it was ended at its minutes' ceiling."""
        return self.__dict__.setdefault("ends_", {})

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
        self.assertEqual(first["audit"], {"findings": len(findings), "no unit test runs it": 0, "kept in": "building/slice-001/audit-1.json"})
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

    def test_an_audit_running_one_change_at_a_time_is_said_so_by_next(self):
        # Met on 2026-12-16: an audit ran one change at a time for hours, its tests failing kept apart, and the line saying so was passed over.
        self.does["1"] = self.renew_and_thank
        self.conduct("run", "--command", "the builder")
        record = conduct.builder.audited(self.read(), "1", self.register()["steps"]["1"]["commit"])
        record["one at a time"] = "the tests fail kept apart on the step's commit (EADDRINUSE 127.0.0.1:8600)"
        conduct.builder.keep_audit(self.read(), record)
        kept = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))
        kept["steps"]["1"]["audit"] = {"running": True, "began": "2026-12-16T00:00:00Z"}
        (self.made / conduct.CONDUCTED).write_text(json.dumps(kept), encoding="utf-8")
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn("the audit of step 1's commit begun and not finished (0 of its changes made so far), ONE CHANGE AT A TIME: commands could not be kept apart "
                      "(the tests fail kept apart on the step's commit (EADDRINUSE 127.0.0.1:8600))", said.getvalue())

    def opened_before_the_plan_changed(self):
        """Step 1 committed; step 2 opened with one row of the rest; then the plan drawn again and the rest cut again into one step."""
        self.does["1"] = self.renew_and_thank
        self.conduct("run", "--command", "the builder")
        self.ok("step", "2", self.rest[0])
        self.plan_drawn_again()
        code, said = self.conduct("cut", self.write_cut([{"rows": self.rest, "ends with": "the rest of the slice"}]))
        self.assertEqual(code, 0, said)
        self.started.clear()

    def test_a_step_opened_from_the_plan_as_it_was_is_set_aside_and_opened_again_by_script_before_its_session(self):
        # Met in a real build (2026-12-16): step 2 kept its old rows and base after the plan was merged again, and its gate refused whatever was built.
        self.opened_before_the_plan_changed()
        base = self.register()["steps"]["2"]["base"]
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn(f"next: step 2 (it was opened from {base[:7]} with {self.rest[0]}; the plan was drawn again since, and the register made again; the cut gives it "
                      f"{', '.join(self.rest)}: `run` sets its record aside and opens it again with the cut's rows, by script, before its session)", said.getvalue())
        code, said = self.conduct("run", "--command", "the builder")
        self.assertIn(f"- step 2 was opened from {base[:7]} with {self.rest[0]}; the plan was drawn again since, and the register made again; the cut gives it "
                      f"{', '.join(self.rest)}: its record is set aside and it is opened again with the cut's rows from the branch's head, by script", said)
        self.assertEqual([(step, rows) for _command, step, rows, *_rest in self.started], [("2", self.rest)])
        kept = self.register()
        self.assertEqual((kept["steps"]["2"]["rows"], kept["steps"]["2"]["base"], kept["steps set aside"][0]["record"]["rows"]),
                         (self.rest, self.git("rev-parse", "HEAD"), [self.rest[0]]))
        self.assertNotIn("the cut gives it", said.split("the gate's result")[-1], "the session's step is as the cut says")

    def test_a_principles_step_opened_from_the_plan_as_it_was_is_opened_again_the_principles_way_its_sessions_kept(self):
        # Met in the owner's build on 0.1.27: step 8, built the principles way and open after two sessions, met a plan drawn again and a new cut.
        self.does["1"] = self.renew_and_thank
        self.conduct("run", "--command", "the builder")
        self.ok("step", "2", self.rest[0], conduct.builder.PRINCIPLES)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))
        record["steps"]["2"] = {"rows": [self.rest[0]], "began": "2026-12-19T00:00:00Z", "again": 1}
        (self.made / conduct.CONDUCTED).write_text(json.dumps(record), encoding="utf-8")
        self.plan_drawn_again()
        self.assertEqual(self.conduct("cut", self.write_cut([{"rows": self.rest, "ends with": "the rest of the slice"}]))[0], 0)
        said = io.StringIO()
        conduct.builder.reopen(self.read(), self.machine, self.register(), "2", said)
        kept = self.register()
        self.assertEqual((kept["steps"]["2"]["way"], kept["steps"]["2"]["rows"]), ("principles", self.rest), said.getvalue())
        self.assertEqual(kept["steps set aside"][0]["record"]["way"], "principles")
        self.assertEqual(json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["2"]["again"], 1,
                         "its record of sessions is kept: one more session is the owner's word, as it was")

    def test_where_something_is_in_the_way_the_build_stops_and_says_it_and_no_session_is_started(self):
        self.opened_before_the_plan_changed()
        self.lay({"stray.py": "x = 1\n"})
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertIn(f"The build stops at step 2: it was opened from ", said)
        self.assertIn("and it cannot be opened again by script: the tree holds changes of the product's code or tests that no commit does (stray.py)", said)
        self.assertEqual(self.started, [])
        self.assertEqual(self.register()["steps"]["2"]["rows"], [self.rest[0]], "nothing is set aside")
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn("and it cannot be opened again by script: the tree holds changes", said.getvalue())
        self.assertIn("Next: what is in the way is put right, then `", said.getvalue())
        self.assertIn("builder.py reopen planning/slice-001 2` alone)", said.getvalue())

    def test_every_command_refuses_outside_the_vm(self):
        self.machine.leave()
        for arguments in (("cut", "x"), ("run", "--command", "the builder")):
            self.assertEqual(self.conduct(*arguments), (1, f"- REFUSED: {conduct.start.INSIDE_ONLY}\n"))


class TheStepLeftOpen(Conducted):
    """Met in the owner's real build (2026-12-17): a step of 18 rows had every row red and green, one on a gap, when its session was ended at its
    thirty minutes, before its gate; 43 files stood in no commit, and nothing said what to do or did it. A step left open with its work in it is
    closed by its gate run by script where nothing lacks, or by one session started again for it; a second is the owner's word. The conductor's
    stand-in sessions, without its own cases."""

    session, handed, ends, renew_and_thank = TheConductor.session, TheConductor.handed, TheConductor.ends, TheConductor.renew_and_thank

    def setUp(self):
        super().setUp()
        self.rest = self.cut_in_two()
        self.started, self.does = [], {}
        self.addCleanup(setattr, conduct, "session", conduct.session)
        conduct.session = self.session

    def built_not_gated(self):
        """Both rows red and green, and no gate: what a session ended at its ceiling leaves."""
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()
        self.thanked()

    def thanked(self):
        self.lay({tb.THANKS: tb.A_SECOND})
        self.ok("red", tb.THANKS)
        self.lay({"till.py": tb.TILL_THANKS})
        self.ok("green", tb.THANKS)

    def next_said(self):
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        return said.getvalue()

    def test_an_open_step_with_every_row_held_is_gated_by_the_conductor_and_the_build_goes_on(self):
        self.does["1"], self.ends["1"] = self.built_not_gated, None
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertIn("- the session was ended at its ceiling of 240 minutes", said)
        message = f"Step 1 holds {ROW1} and {ROW2}"
        self.assertIn(f"step 1 was left open with its work in it by a session that was ended at its ceiling of 240 minutes, and nothing lacking can be seen "
                      f"without a run: its gate is run by script, with the message \"{message}\"", said)
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"- the gate committed step 1 at {head[:7]}", said)
        self.assertEqual(self.git("log", "-1", "--format=%s"), message)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "2"], "no session is started again for step 1, and the build goes on")
        self.assertIn("The build stops at step 2: the gate's result is not as the cut says:\n- step 2 was never opened", said)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]
        self.assertEqual((record["closed"]["by"], record["closed"]["message"], record["gate"]["commit"]), ("its gate, run by script", message, head))

    def test_next_says_how_many_rows_are_held_and_that_the_gate_alone_closes_it_and_never_offers_bring(self):
        self.built_not_gated()
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {"1": {"rows": [ROW1, ROW2], "ceilings": {"minutes": 30},
                                                                                                "session": {"ended": None}}}}), encoding="utf-8")
        said = self.next_said()
        self.assertIn("- the steps: next: 0 of 2 committed; step 1 is open with its work in it (", said)
        self.assertIn("files changed since it was opened), left by a session that was ended at its ceiling of 30 minutes: 2 of 2 rows held; nothing lacking can "
                      "be seen without a run, so its gate alone closes it, run by script", said)
        self.assertIn("conduct.py run planning/slice-001 --command COMMAND --audit`, which closes step 1 first (its gate run by script) and goes on with the "
                      "steps; on the owner's machine `steer.py next --do` does it", said)
        self.assertNotIn("bring", said)

    def test_a_step_whose_every_row_waits_on_a_gap_with_nothing_left_costs_no_session_and_stops_at_the_gap(self):
        # Met in the trial's first round (2026-12-18): such a step was left open, a session was started again for it, and the build stopped for the owner.
        def gaps_only():
            self.ok("step", "1", ROW1, ROW2)
            for row in (ROW1, ROW2):
                self.ok("gap", row, "answers", "the plan gives no address for a subscriber's link")
        self.does["1"], self.ends["1"] = gaps_only, 0
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1"], "no session is started again for it")
        self.assertIn(f"The build stops at step 1: {ROW1}, {ROW2} waits on a gap, which goes to its planning stage", said)
        self.assertNotIn("owner's word", said)
        left = conduct.left_open(self.read(), self.machine, self.register())
        self.assertEqual((left["gaps alone"], left["gate alone"], left["owner"]), (True, False, False))
        self.assertIn("every row waits on a gap and nothing is left to build: no session is started for it", conduct.open_said(left))

    def test_an_open_step_lacking_a_green_gets_one_session_again_told_so_and_is_then_gated(self):
        def first():
            self.ok("step", "1", ROW1, ROW2)
            self.cycle()
        self.does["1"] = first
        sessions_ = iter([first, lambda: (self.thanked(), self.ok("gate", "Renewing, and a word of thanks"))])
        self.does["1"] = lambda: next(sessions_)()
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "1", "2"], said)
        self.assertIn("step 1 (" + f"{ROW1}, {ROW2}): a builder session is started again, for the step left open with its work in it", said)
        self.assertEqual(self.handed[0]["KD_OPEN_STEP"], "", "a step not yet opened is told nothing of it")
        words = self.handed[1]["KD_OPEN_STEP"]
        self.assertTrue(words.startswith("Step 1 is open already, with work in it from an earlier session that ended without a commit: it is not opened "
                                         "again, and nothing of it is undone."), words)
        self.assertIn(f"builder.py next planning/slice-001` says what it still lacks ({ROW2} with no test of its own seen red and then green, and no gap "
                      "recorded; ", words)
        self.assertTrue(words.endswith("); that is finished, and then the step is gated."), words)
        self.assertIn("- the gate committed step 1 at", said)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]
        self.assertEqual((record["again"], len(record["before"]), record["gate"]["holds"]), (1, 1, True))

    def test_a_step_still_open_after_its_session_started_again_stops_for_the_owner_and_their_word_starts_one_more(self):
        self.does["1"] = lambda: (self.ok("step", "1", ROW1, ROW2), self.cycle()) if "1" not in self.register().get("steps", {}) else None
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "1"], "one session started again, and no second on its own")
        stop = (f"The build stops at step 1: step 1 is still open after 1 session started again for it (the last ended without a commit): 1 of 2 rows held; "
                f"it lacks {ROW2} with no test of its own seen red and then green, and no gap recorded; ")
        owners = ("No session is started again on its own: what its sessions printed is in building/slice-001/sessions/step-1/. One more session for it is "
                  "started only at the owner's word: `steer.py next --again` on the owner's machine")
        self.assertIn(stop, said)
        self.assertIn(owners, said)
        self.started.clear()
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual((code, self.started), (1, []), said)
        self.assertIn(stop, said)
        self.assertIn(owners, said)
        self.assertIn("a session was started again for it already, and one more is started only at the owner's word", self.next_said())
        self.assertIn("one more session for it only at the owner's word: `steer.py next --again`", self.next_said())
        self.does["1"] = lambda: (self.thanked(), self.ok("gate", "Renewing, and a word of thanks"))
        code, said = self.conduct("run", "--command", "the builder", "--again")
        self.assertIn("- one more session for step 1, at the owner's word", said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "2"])
        self.assertEqual(json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]["again"], 2)
        self.assertEqual(self.conduct("fix", "cold-1:3", "--command", "x", "--again")[0], 2, "`--again` is the run's alone")

    def test_a_commit_refused_for_a_workflow_line_is_asked_of_the_stacks_planner_once_and_no_session_meets_the_same_refusal_again(self):
        # Met in two real builds, 2026-12-22: three builder sessions in turn met the gate's refusal of the workflow's line, then the owner was asked.
        def walled():
            if self.register().get("steps"):
                return                  # the session started again does nothing
            self.built_not_gated()
            was = (self.project / ".github" / "workflows" / "check.yml").read_text(encoding="utf-8")
            self.lay({".github/workflows/check.yml": was + "      - run: uv run pip-audit\n"})
            self.assertEqual(self.build("gate", "Renewing, and the advisories at each push")[0], 1)
        asked, original = [], conduct.planner.run_session
        conduct.planner.run_session = lambda command, project, environ, folder, minutes, given: (asked.append(given), (0, 1.0))[1]
        self.addCleanup(setattr, conduct.planner, "run_session", original)
        self.does["1"], self.ends["1"] = walled, 0
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(len(asked), 1, said)
        self.assertIn("which the stack stage would answer", asked[0])
        self.assertIn("Step 1's commit is refused for what its rows need of the workflow or a tool's settings, which the stack as drawn does not run", asked[0])
        self.assertIn("the stack stage's planner is asked once, by script, before any session is started again for it", said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "1"], said)
        words = self.handed[1]["KD_OPEN_STEP"]
        self.assertIn("the stack stage's planner did not settle them in the stack: they are put back as they were and the step committed without them", words)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]
        self.assertIn("unanswered", record["stack asked"])
        self.started.clear()
        code, said = self.conduct("run", "--command", "the builder", "--again")
        self.assertEqual(len(asked), 1, "asked once, never again for the same refusal")
        self.assertTrue(conduct.left_open(self.read(), self.machine, self.register())["walled"])
        kept = self.register()
        kept["steps"]["1"][conduct.builder.SETTINGS_REFUSED]["stack"] = "4040"
        self.keep(kept)
        self.assertEqual(conduct.left_open(self.read(), self.machine, self.register())["walled"], [], "the stack moved since that refusal")

    def test_a_gate_run_by_script_that_refuses_is_said_and_the_step_gets_its_one_session_again(self):
        def built_and_broken():
            if self.register().get("steps"):
                return                  # the session started again does nothing
            self.built_not_gated()
            self.lay({"till.py": tb.TILL_THANKS + "\nraise SystemExit('broken after its green')\n"})
        self.does["1"], self.ends["1"] = built_and_broken, None
        code, said = self.conduct("run", "--command", "the builder")
        self.assertIn("its gate is run by script", said)
        self.assertIn("- its gate refused, and nothing is committed: ", said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "1"], said)
        self.assertIn("The build stops at step 1: step 1 is still open after 1 session started again for it (the last was ended at its ceiling of", said)

    def test_every_kind_of_session_has_the_one_stall_guard_for_its_minutes_and_no_money_ceiling(self):
        self.assertEqual(conduct.sessions.STALL_MINUTES, 240)
        for kind in conduct.sessions.MODELS:
            model, minutes, handed = conduct.of_kind(kind, f"a-{kind}")
            self.assertEqual((minutes, handed["KD_MAX_MINUTES"]), (240, "240"), kind)
            self.assertNotIn("KD_MAX_COST", handed, kind)
        self.does["1"] = self.renew_and_thank
        self.conduct("run", "--command", "the builder")
        self.assertEqual([each["KD_MAX_MINUTES"] for each in self.handed], ["240", "240"], "whatever the step's size")


class TheAuditBeside(TheConductor):
    """Where the audit's commands are kept apart, the audit of step N runs beside step N+1's session. Met on 2026-12-15, in the first build through
    the plugin on a real machine: the conductor waited four and a half hours for the audits before it started each next builder. Here the audit's
    runs are the machine's own, handed to it as if kept apart (the made-up product starts nothing that listens); each is held until step 2's session
    has begun, so that the two are seen to overlap. The conductor's own cases, inherited, hold as well with the audit beside: there nothing is held."""

    def setUp(self):
        super().setUp()
        self.begun, self.seen, self.hold = threading.Event(), {}, False
        self.apart_machine, self.slots = copy.copy(self.machine), []
        # Two workers, whatever the machine: with one (`KD_AUDIT_WORKERS`, else the processors less two) the audit tries nothing kept apart and
        # says nothing of it, one change at a time, as it should. Met on the code host's macOS runner, three processors: one worker, and the test
        # of a machine that keeps nothing apart never reached the trial it is about.
        workers = mock.patch.dict(os.environ, {conduct.builder.WORKERS: "2"})
        workers.start()
        self.addCleanup(workers.stop)
        patched = mock.patch.object(conduct.builder, "isolation", return_value=(self.kept_apart, ""))
        patched.start()
        self.addCleanup(patched.stop)

    def kept_apart(self, command, timeout, at, more=None):
        if self.hold:
            self.assertTrue(self.begun.wait(60), "step 2's session began while the audit of step 1 waited")
        if self.slots:              # held until the conductor has stopped the audit: a change is begun, and never all of them
            self.assertTrue(self.slots[-1].stop.wait(60), "the conductor stopped the audit")
        # The audit's runs on a machine of their own, as the real ones are (`Beside` copies the machine, and `isolation` is handed its environment):
        # the conducting thread changes its own machine's environment for a moment (`start.tree` points git at an index of its own), and a run started
        # in that moment on the shared machine was handed it. Met on a loaded machine: the project's index found empty after step 2's gate.
        return self.apart_machine.vm(command, timeout=timeout, at=at)

    def second(self):
        """Step 2's session: the audit of step 1 is running now, as the records and `next` say, and then this session does nothing."""
        self.seen["conducted"] = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"].get("audit")
        until = time.monotonic() + 30
        while not conduct.audit_running(self.read(), "1") and time.monotonic() < until:      # its thread takes the audit's lock as it begins
            time.sleep(0.02)
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.seen["next"] = said.getvalue()
        self.begun.set()

    def test_the_audit_of_a_step_runs_beside_the_next_session_and_is_finished_and_counted_before_run_ends(self):
        self.hold = True
        self.does["1"], self.does["2"] = self.renew_and_thank, self.second
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertEqual(code, 1, said)
        self.assertEqual([step for _command, step, *_rest in self.started], ["1", "2"], "step 2's session was started without waiting for the audit")
        self.assertEqual(set(self.seen["conducted"]), {"running", "began"})
        self.assertIn("- the steps: next: 1 of 2 committed; the audit of step 1's commit running now (", self.seen["next"])
        self.assertIn("- the audit of step 1's commit runs beside what follows", said)
        first = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]
        findings = json.loads((self.made / "audit-1.json").read_text(encoding="utf-8"))["findings"]
        self.assertEqual(first["audit"], {"findings": len(findings), "no unit test runs it": 0, "kept in": "building/slice-001/audit-1.json"})
        self.assertEqual(self.git("status", "--porcelain"), "", "the audit changed nothing in the project")
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn("- the steps: next: 1 of 2 committed; next: step 2", said.getvalue())

    def test_the_conductor_stopped_stops_the_audit_cleanly_and_run_called_again_finishes_it(self):
        self.hold = True
        made, held = conduct.builder.Slots.__init__, self.slots

        def kept(slots, *given, **more):            # each audit's slots, so that its runs are held until the conductor stops it
            made(slots, *given, **more)
            held.append(slots)
        def interrupted():
            self.begun.set()
            raise KeyboardInterrupt
        self.does["1"], self.does["2"] = self.renew_and_thank, interrupted
        with mock.patch.dict(os.environ, {conduct.builder.WORKERS: "2"}), mock.patch.object(conduct.builder.Slots, "__init__", kept), self.assertRaises(KeyboardInterrupt):
            self.conduct("run", "--command", "the builder", "--audit")
        first = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]["audit"]
        self.assertIn("stopped before every change was made", first["refused"])
        made = len(json.loads((self.made / "audit-1.json").read_text(encoding="utf-8"))["changes"])
        self.assertEqual(self.git("worktree", "list").count("\n"), 0, "no copy is left behind")
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn(f"the audit of step 1's commit begun and not finished ({made} of its changes made so far); next: step 2", said.getvalue())
        self.does["2"] = lambda: None
        self.started.clear()
        self.slots.clear()
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertEqual([step for _command, step, *_rest in self.started], ["2"])
        self.assertIn("The audit of step 1, on its commit", said)
        self.assertIn(" not yet made", said)
        self.assertIn("findings", json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]["audit"])

    def test_an_audit_whose_tests_fail_kept_apart_runs_with_no_session_beside_it(self):
        failing = lambda command, timeout, at, more=None: (1, "FAILED (errors=1): no way out of the namespace")    # noqa: E731
        self.does["1"] = self.renew_and_thank
        waiting, unlent = threading.Event(), conduct.builder.Slots.unlent

        def told(slots):            # the audit, not kept apart, is about to wait for the session beside it to end
            waiting.set()
            unlent(slots)

        def second():
            self.machine.asked.append("step 2's session begins")
            self.assertTrue(waiting.wait(60), "the audit reached the point where it waits for the session")
            self.machine.asked.append("step 2's session ends")
        self.does["2"] = second
        with mock.patch.object(conduct.builder, "isolation", return_value=(failing, "")), mock.patch.object(conduct.builder.Slots, "unlent", told):
            code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertIn("ONE CHANGE AT A TIME, NOT 2 SIDE BY SIDE: commands cannot be kept apart here (the tests fail kept apart", said)
        # By the order of what was run, not by a time slept: the session ends only once the audit waits for it, and no run of the audit not kept
        # apart falls between its beginning and its end.
        begins, ends = self.machine.asked.index("step 2's session begins"), self.machine.asked.index("step 2's session ends")
        during = [each for each in self.machine.asked[begins:ends] if each.endswith(tb.CLEAN) and each.startswith("uv run")]
        self.assertEqual(during, [], "nothing of the audit not kept apart ran while step 2's session ran")
        self.assertTrue([each for each in self.machine.asked[ends:] if each.endswith(tb.CLEAN) and each.startswith("uv run")], "it ran once the session ended")
        self.assertIn("findings", json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]["audit"])

    def test_every_step_committed_waits_for_its_audits_before_it_is_said(self):
        self.hold = True
        def rest():
            self.begun.set()
            self.ok("step", "2", *self.rest)
            for name in self.rest:
                self.ok("gap", name, "answers", "the plan does not say")
            self.lay({"later.py": "LATER = 2\n"})
            self.ok("gate", "The rest waits on the plan")
        self.does["1"], self.does["2"] = self.renew_and_thank, rest
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertIn("The audit of step 1, on its commit", said)
        self.assertIn("The audit of step 2, on its commit", said)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]
        self.assertEqual([("findings" in record[step]["audit"]) for step in ("1", "2")], [True, True], said)


class Handed(Conducted):
    """What each session is handed: its text filled from the build's records, on its standard input, and its model and ceilings in its environment."""

    def setUp(self):
        super().setUp()
        self.started, self.does = [], {}
        original = conduct.session
        self.addCleanup(setattr, conduct, "session", original)
        conduct.session = self.session

    def session(self, command, project, environ, folder=None, given=None, minutes=None):
        self.started.append({"command": command, "environ": environ, "folder": pathlib.Path(folder), "given": given, "minutes": minutes})
        self.does.get(environ.get("KD_SESSION"), lambda: None)()
        return 0, 2.0

    def placed(self, kind, text):
        """The text of `kind` stood in for by `text` while a test lasts."""
        path = self.top / f"{kind}-text.md"
        path.write_text(text, encoding="utf-8", newline="\n")
        original = conduct.TEXT_OF[kind]
        self.addCleanup(conduct.TEXT_OF.__setitem__, kind, original)
        conduct.TEXT_OF[kind] = path


class EachStep(Handed):
    def test_each_builder_is_handed_the_adopted_text_with_every_place_filled_from_the_records_and_its_model_and_ceilings(self):
        self.cut_in_two()
        self.does["step-1"] = lambda: TheConductor.renew_and_thank(self)
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        first = self.started[0]
        text, environ = first["given"], first["environ"]
        self.assertNotIn("[[", text)
        self.assertEqual(conduct.TEXT_OF["build"].name, "shape-text.md", "the builder's adopted text")
        for words in ("You are building step 1 of a slice", f"rows of the register: `{ROW1}`, `{ROW2}`.", f"builder.py step planning/slice-001 1 '{ROW1}' '{ROW2}'",
                      f"python3 -I {conduct._HERE.as_posix()}/builder.py red planning/slice-001 TEST", "`building/slice-001/handover.md`", "`.kd/shown-words.json`",
                      "with the helper `tests/drive.py`", f"`http://127.0.0.1:{environ['KD_FAKE_PORT']}`"):
            self.assertIn(words, text)
        self.assertNotEqual(environ["KD_FAKE_PORT"], "8000", "never the product's own port")
        self.assertEqual((first["folder"] / "text.md").read_text(encoding="utf-8"), text, "its text is kept beside its record")
        self.assertEqual(first["folder"], self.made / "sessions" / "step-1" / "1")
        self.assertEqual({name: environ[name] for name in ("KD_SESSION", "KD_KIND", "KD_MODEL", "KD_MAX_MINUTES", "KD_STEP")},
                         {"KD_SESSION": "step-1", "KD_KIND": "build", "KD_MODEL": "claude-sonnet-5-5", "KD_MAX_MINUTES": "240", "KD_STEP": "1"})
        self.assertNotIn("KD_MAX_COST", environ, "no money's ceiling is handed")
        self.assertEqual(first["minutes"], 240)
        self.assertEqual(environ["BASH_MAX_TIMEOUT_MS"], str(conduct.sessions.SHELL_WAIT), "a builder's one command may be its gate")
        self.assertEqual(environ["BASH_DEFAULT_TIMEOUT_MS"], str(conduct.sessions.SHELL_WAIT_DEFAULT), "and waits five minutes where it asks no longer")
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["steps"]["1"]
        self.assertEqual((record["model"], record["ceilings"]), ("claude-sonnet-5-5", {"minutes": 240}))
        self.assertIn(f"builder.py step planning/slice-001 2 {' '.join(conduct.shlex.quote(row) for row in self.rest_of())}", self.started[1]["given"])

    def rest_of(self):
        return [row for row in json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))["steps"][1]["rows"]]

    def test_a_text_that_marks_a_place_with_no_value_stops_the_build_before_any_session(self):
        self.cut_in_two()
        self.placed("build", "Build step [[step]] with [[the moon]].\n")
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertIn("The build stops at step 1: the text build-text.md marks a place this script has no value for ([[the moon]])", said)
        self.assertEqual(self.started, [])


PLACES = re.compile(r"^\| (`\[\[[a-z ]+\]\]`(?:, `\[\[[a-z ]+\]\]`)*) \|\s*(yes)?\s*\|\s*(yes)?\s*\|\s*(yes)?\s*\|\s*(yes)?\s*\| (.+) \|$", re.M)


def places(kind):
    """The places `steps/17-build/eval/README.md` says a text of `kind` may mark (shape, step0, cut or journey)."""
    at = ("shape", "step0", "cut", "journey").index(kind) + 1
    return [name for found in PLACES.findall((conduct.TEXTS / "17-build" / "eval" / "README.md").read_text(encoding="utf-8"))
            if found[at] for name in re.findall(r"\[\[([a-z ]+)\]\]", found[0])]


class ZeroAndTheCut(Handed):
    """From a build started and nothing more: step 0 by a session, then the cut by a session, each read from the records alone."""
    at = "zero"

    def lay_out(self):
        tb.ts.Project.lay_out(self)            # the start, and nothing of step 0

    def step_0(self):
        """What a session of step 0 does, through the scripts, as `Building` lays it out."""
        self.lay({"pyproject.toml": "[project]\nname = \"playhouse\"\n", "uv.lock": "version = 1\n", ".github/workflows/check.yml": tb.ts.WORKFLOW,
                  tb.TRIVIAL: tb.ts.TRIVIAL, "check.sh": "uv run ruff check && uv run python -m unittest\n", "tests/__init__.py": ""})
        for said in (self.go("set", "start", tb.ts.START), self.go("set", "address", tb.ts.ADDRESS), self.go("set", "test-one-covered", tb.ts.COVERED),
                     self.go("step0", tb.TRIVIAL, tb.OLD, tb.NEW),
                     self.build("gate", "Step 0: a product that starts"), self.go("set", "test-one", tb.ONE), self.go("set", "asserted", tb.SIGN),
                     self.go("set", "errored", tb.OTHER), self.build("prove", tb.TRIVIAL, tb.OLD, tb.NEW)):
            self.assertEqual(said[0], 0, said[1])

    def test_the_start_laid_the_helper_in_the_tests_in_no_commit_and_the_register_says_so(self):
        for name in tb.start.HELPER:
            self.assertEqual((self.project / "tests" / name).read_bytes(), (tb.start.HELPER_FROM / name).read_bytes())
        self.assertEqual(self.register()["helper"], {"laid": ["tests/drive.py", "tests/drive_page.py", "tests/drive_wire.py"], "uses": "tests/drive.py",
                                                     "how": "laid by the start in the VM's copy, in no commit: step 0's commit holds it"})
        self.assertIn("?? tests/", self.git("status", "--porcelain"))

    def test_step_0_is_one_session_its_text_filled_and_what_it_left_read_from_the_records_and_the_helper_committed_with_it(self):
        self.does["step-0"] = self.step_0
        code, said = self.conduct("step0", "--command", "step 0's session")
        self.assertEqual(code, 0, said)
        first = self.started[0]
        self.assertEqual((first["command"], first["environ"]["KD_KIND"], first["environ"]["KD_MODEL"], first["environ"]["KD_STEP"]),
                         ("step 0's session", "step0", "claude-sonnet-5-5", "0"))
        self.assertIn("step 0", first["given"])
        self.assertNotIn("[[", first["given"])
        head = self.git("rev-parse", "HEAD")
        self.assertIn(f"Step 0 is proven and committed at {head[:7]}", said)
        self.assertIn("Next is the cut (`conduct.py cut SLICE --command COMMAND`)", said)
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["step 0"]
        self.assertEqual((record["holds"], record["wrong"], record["commit"], record["session"]["kept in"], record["model"]),
                         (True, [], head, "building/slice-001/sessions/step-0/1", "claude-sonnet-5-5"))
        self.assertEqual(self.git("show", "--name-only", "--format=", "HEAD").count("tests/drive"), 3, "step 0's commit holds the helper the start laid")
        self.started.clear()
        self.assertEqual(self.conduct("step0", "--command", "step 0's session")[0], 0)
        self.assertEqual(self.started, [], "step 0 committed and holding: no session is started again")

    def test_a_step_0_session_that_leaves_it_unproven_or_uncommitted_or_without_test_one_is_said_a_line_each(self):
        code, said = self.conduct("step0", "--command", "a session that does nothing")
        self.assertEqual(code, 1, said)
        self.assertIn("- the register's `start` and `address` is not written, and step 0 is not proven", said)
        self.assertIn("No session is started again on its own", said)

        def proven_only():
            self.lay({"pyproject.toml": "[project]\nname = \"playhouse\"\n", "uv.lock": "version = 1\n", ".github/workflows/check.yml": tb.ts.WORKFLOW,
                      tb.TRIVIAL: tb.ts.TRIVIAL, "tests/__init__.py": "", "check.sh": "uv run python -m unittest\n"})
            for said_ in (self.go("set", "start", tb.ts.START), self.go("set", "address", tb.ts.ADDRESS), self.go("set", "test-one-covered", tb.ts.COVERED),
                          self.go("step0", tb.TRIVIAL, tb.OLD, tb.NEW)):
                self.assertEqual(said_[0], 0, said_[1])
        self.does["step-0"] = proven_only
        code, said = self.conduct("step0", "--command", "a session that proves and stops")
        self.assertEqual(code, 1, said)
        self.assertIn("- step 0 is proven and not committed: `builder.py gate SLICE MESSAGE` was not run to its end", said)
        self.assertIn("- `test-one` is not written", said)
        self.assertIn("files are changed and in no commit after step 0's gate", said)
        self.assertEqual(json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["step 0"]["session"]["kept in"], "building/slice-001/sessions/step-0/2")

    def test_every_place_the_readme_lists_for_step_0_and_the_cut_is_filled_and_the_texts_as_they_are_leave_none(self):
        self.assertEqual(sorted(places("step0")), sorted(["slice", "made", "scripts", "helper", "entries", "shown words", "install", "installed", "check", "test",
                                                          "port", "stack document", "picks handed", "journey commands", "journey settings", "workflow browser",
                                                          "trivial tests", "helper laid", "trivial paths", "running entries", "step zero proof"]))
        self.assertIn("cut file", places("cut"))
        for kind, values in (("step0", conduct.zero_values(self.read(), self.register(), 8123)),
                             ("cut", conduct.cut_values(self.read(), self.register(), self.made / "sessions" / "cut" / "1")),
                             ("build", conduct.builder_values(self.read(), self.register(), {"step": "1", "rows": [ROW1]}, 8124))):
            with self.subTest(kind=kind):
                self.assertNotIn("[[", conduct.filled(kind, values), "the text as it is")
                every = " ".join(f"[[{name}]]" for name in places("shape" if kind == "build" else kind))
                self.placed(kind, every)
                filled = conduct.filled(kind, values)
                self.assertNotIn("[[", filled, "every place the README lists")
                self.assertNotIn("(none:", filled, "the playhouse's records fill every place")
        cut = conduct.cut_values(self.read(), self.register(), self.made / "sessions" / "cut" / "1")
        self.assertEqual(cut["cut file"], "building/slice-001/sessions/cut/1/cut-written.json")
        self.assertIn(f"- `{ROW1}`: ", cut["rows"])
        self.assertEqual(cut["cut check"], f"python3 -I {conduct._HERE.as_posix()}/conduct.py cut planning/slice-001 building/slice-001/sessions/cut/1/cut-written.json")
        self.assertEqual((cut["install"], cut["installed"], cut["check"], cut["test"]), ("uv sync --frozen", ".venv", "sh check.sh", "uv run python -m unittest"))

    def write_cut(self, steps):
        def writing():
            folder = pathlib.Path(self.started[-1]["environ"]["KD_OUT"])
            (folder / conduct.CUT_WRITTEN).write_text(json.dumps({"steps": steps}), encoding="utf-8")
        return writing

    def test_the_cut_is_one_sessions_file_checked_and_kept_as_a_cut_written_by_hand_is_and_only_after_step_0(self):
        self.assertIn("step 0 is not committed: the cut comes after it", self.conduct("cut", "--command", "the cut's session")[1])
        self.does["step-0"] = self.step_0
        self.assertEqual(self.conduct("step0", "--command", "step 0's session")[0], 0)
        self.does["cut"] = self.write_cut([{"rows": [ROW1], "ends with": "x"}])
        code, said = self.conduct("cut", "--command", "the cut's session")
        self.assertEqual(code, 1, said)
        self.assertIn("The cut is refused: nothing is kept.", said)
        self.assertFalse((self.made / conduct.CUT).exists())
        names = [row["name"] for row in tb.start.register.criteria(self.register())]
        self.does["cut"] = self.write_cut([{"rows": names[:2], "ends with": "she renews"}, {"rows": names[2:], "ends with": "the rest"}])
        code, said = self.conduct("cut", "--command", "the cut's session")
        self.assertEqual(code, 0, said)
        self.assertIn("The cut is kept: 2 steps", said)
        last = self.started[-1]
        self.assertEqual((last["environ"]["KD_KIND"], last["folder"]), ("cut", self.made / "sessions" / "cut" / "2"))
        self.assertNotIn("[[", last["given"])
        record = json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))
        self.assertEqual((record["cut"]["holds"], record["step 0"]["holds"]), (True, True))
        self.started.clear()
        self.assertIn("the cut is kept already, for the plan as it stands", self.conduct("cut", "--command", "the cut's session")[1])
        self.assertEqual(self.started, [])

    def test_a_cut_session_that_writes_nothing_is_said_and_nothing_is_kept(self):
        self.does["step-0"] = self.step_0
        self.conduct("step0", "--command", "step 0's session")
        code, said = self.conduct("cut", "--command", "the cut's session")
        self.assertEqual(code, 1, said)
        self.assertIn("The cut stops: the session wrote no building/slice-001/sessions/cut/1/cut-written.json", said)
        self.assertFalse((self.made / conduct.CUT).exists())
        for arguments in (("cut", "--command"), ("cut", "a", "b"), ("step0",), ("step0", "--command"), ("step0", "x", "y"), ("next", "x")):
            self.assertEqual(self.conduct(*arguments)[0], 2, arguments)


class Next(Handed):
    """Where a build stands and the command that comes next, from its records alone, at each stage from the start to the pull request."""
    at = "zero"
    lay_out = ZeroAndTheCut.lay_out
    step_0 = ZeroAndTheCut.step_0

    def next_(self):
        code, said = self.conduct("next")
        self.assertEqual(code, 0, said)
        return said

    def test_from_step_0_to_the_pull_request_each_stage_is_said_with_the_command_that_comes_next_and_nothing_is_run(self):
        scripts, folder = conduct._HERE.as_posix(), "planning/slice-001"
        said = self.next_()
        self.assertEqual(self.started, [], "nothing is run")
        self.assertIn("- the start: done: the register made from the plan as it stands; the helper: tests/drive.py", said)
        self.assertIn(f"Next: `python3 -I {scripts}/conduct.py step0 {folder} --command COMMAND`", said)
        self.assertEqual(self.started, [])
        self.does["step-0"] = self.step_0
        self.conduct("step0", "--command", "step 0's session")
        self.started.clear()
        self.assertIn(f"Next: `python3 -I {scripts}/conduct.py cut {folder} --command COMMAND` (or a cut written by hand", self.next_())
        self.cut_in_two()
        self.assertIn(f"- the steps: next: 0 of 2 committed; next: step 1\nNext: `python3 -I {scripts}/conduct.py run {folder} --command COMMAND --audit`", self.next_())
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1, ROW2], "commit": "1" * 40}, "2": {"rows": [], "commit": "2" * 40}}
        self.keep(kept)
        said = self.next_()
        self.assertIn("- the steps: done: every step of the cut committed (2)\n- the end: next: not conducted", said)
        self.assertIn(f"Next: `python3 -I {scripts}/conduct.py end {folder} --command COMMAND`", said)
        ended = {"end": 1, "sessions": [{"name": "cold-1"}], "fixes": [], "stopped": {"at": "x", "why": "the register's address names no port"}}
        tb.start.write(self.made / conduct.THE_END, json.dumps(ended))
        self.assertIn("- the end: next: it stopped: the register's address names no port\nNext:", self.next_())
        ended.pop("stopped")
        ended["ready"] = {"at": "2026-12-13T00:00:00Z", "holds": True}
        tb.start.write(self.made / conduct.THE_END, json.dumps(ended))
        self.assertIn(f"- the pull request: next: not written\nNext: `python3 -I {scripts}/request.py write {folder}`", self.next_())
        tb.start.write(self.made / conduct.requesting.WHAT, json.dumps({"head": self.git("rev-parse", "HEAD")}))
        said = self.next_()
        self.assertIn("- the pull request: done: written in building/slice-001/request.md", said)
        self.assertIn(f"Next: on the owner's own machine: `python3 -I {scripts}/request.py out {folder} DEST`", said)
        self.assertEqual(self.started, [], "nothing is run")

    def test_a_gap_standing_and_a_plan_drawn_again_are_said_with_where_each_goes(self):
        self.does["step-0"] = self.step_0
        self.conduct("step0", "--command", "step 0's session")
        self.cut_in_two()
        kept = self.register()
        tb.start.register.stamp(kept, ROW2, "gap", "2026-12-13T00:00:00Z", step="1", stage="answers", missing="what she is thanked with", plan=kept["plan"])
        kept["steps"] = {"1": {"rows": [ROW1, ROW2], "commit": "1" * 40, "waits": [ROW2]}}
        self.keep(kept)
        said = self.next_()
        self.assertIn(f"- the steps: next: {ROW2} waits on a gap that went to the answers stage", said)
        self.plan_drawn_again()           # and the register made again: the gap is settled, and the cut is made again
        said = self.next_()
        self.assertIn("- the cut: next: the plan was drawn again after the cut was made", said)
        self.assertIn("conduct.py cut planning/slice-001 --command COMMAND`", said)
        kept = self.register()
        kept["plan"] = "a plan older than the one merged"
        self.keep(kept)
        said = self.next_()
        self.assertIn("- the start: next: the plan changed after the register was made", said)
        self.assertIn("start.py register planning/slice-001` makes the register again", said)

    def test_outside_the_vm_only_the_register_is_asked_for_and_the_rest_is_asked_inside(self):
        self.machine.leave()
        said = self.next_()
        self.assertIn("The build of slice-001 has started (started, step 0 not proven): every record after the register is in the VM's copy", said)
        self.assertIn("conduct.py next planning/slice-001`, inside the VM", said)

    def test_before_the_start_it_says_the_start_is_next_inside_the_vm_and_outside(self):
        shutil.rmtree(self.made)
        for leave in (False, True):
            if leave:
                self.machine.leave()
            said = self.next_()
            self.assertIn("- the start: next: no register: the build has not started", said)
            self.assertIn(f"`python3 -I {conduct._HERE.as_posix()}/start.py start planning/slice-001` starts the build", said)


class TheDefaultBroughtIn(Conducted):
    """After a builder's gap went to planning and the plan was merged again on the code host, the default branch is brought into the build's branch
    in the VM, from the code host, before the register is made again (met on 2026-12-14: it was done by hand on the real build)."""

    def setUp(self):
        super().setUp()
        self.remote = self.top / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", "--initial-branch=main", str(self.remote)], check=True, capture_output=True)
        self.git("remote", "set-url", "origin", str(self.remote))
        self.git("push", "-q", "origin", "main")
        self.rest = self.cut_in_two()

    def gap(self):
        data = self.register()
        conduct.register.row(data, ROW2)["stamps"].append({"what": "gap", "stage": "answers", "missing": "what she is shown", "plan": data["plan"], "step": "1",
                                                          "at": "2026-12-14T00:00:00Z"})
        self.keep(data)

    def merged_again(self):
        """The plan drawn again and merged on the code host, by another clone."""
        other = self.top / "other"
        subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=false", str(self.remote), str(other)], check=True, capture_output=True)
        for name, value in (("user.email", "someone@example.org"), ("user.name", "Someone")):
            self.git("config", name, value, where=other)
        path = other / "planning" / "000_problem.md"
        path.write_text(path.read_text(encoding="utf-8") + "\nDrawn again after the gap.\n", encoding="utf-8", newline="\n")
        self.git("commit", "-q", "-am", "The plan drawn again", where=other)
        self.git("push", "-q", "origin", "main", where=other)

    def test_where_a_gap_stands_and_the_plan_on_the_code_host_is_newer_the_default_is_brought_in_and_the_register_made_again(self):
        scripts, folder = conduct._HERE.as_posix(), "planning/slice-001"
        self.gap()
        code, said = self.conduct("next")
        self.assertIn("waits on a gap that went to the answers stage (what she is shown)", said)
        self.merged_again()
        self.assertIn("waits on a gap", self.conduct("next")[1], "the code host as last fetched: nothing is asked of it by `next`")
        self.git("fetch", "-q", "origin")
        code, said = self.conduct("next")
        self.assertIn("and the plan on the code host is newer than the branch's", said)
        self.assertIn(f"Next: inside the VM: `python3 -I {scripts}/conduct.py bring {folder}` brings the default branch in", said)
        before = self.git("rev-parse", "HEAD")
        code, said = self.conduct("bring")
        self.assertEqual(code, 0, said)
        self.assertIn("main is brought into the build's branch from the code host", said)
        self.assertEqual(self.git("rev-parse", "HEAD^1"), before, "merged into the build's branch, which keeps what it built")
        self.assertIn("Drawn again after the gap.", (self.copy / "planning" / "000_problem.md").read_text(encoding="utf-8"))
        self.assertTrue(conduct.start.state(self.read(), self.register()).startswith("stale"), "the register is made again next")
        self.assertIn("the register is made again first", self.conduct("bring")[1], "brought in once: what comes next is the register")

    def test_a_step_left_open_with_its_work_is_closed_before_the_plan_is_brought_in_and_never_bring_first(self):
        # Met in the owner's real build (2026-12-17): `bring` was chosen with a step left open, and refused twice with only why.
        scripts, folder = conduct._HERE.as_posix(), "planning/slice-001"
        self.ok("step", "1", ROW1, ROW2)
        self.cycle()
        self.ok("gap", ROW2, "answers", "the plan does not say what she is shown")
        self.merged_again()
        self.git("fetch", "-q", "origin")
        code, said = self.conduct("next")
        self.assertIn("step 1 is open with its work in it", said)
        self.assertIn("2 of 2 rows held (1 of them waiting on a gap)", said)
        self.assertIn(f"Next: `python3 -I {scripts}/conduct.py run {folder} --command COMMAND --audit`, which closes step 1 first (its gate run by script) and goes "
                      "on with the steps, then the plan merged again on the code host is brought in", said)
        self.assertNotIn("bring", said)
        before = self.git("rev-parse", "HEAD")
        code, said = self.conduct("bring")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: step 1 is open, with its work in it (", said)
        self.assertIn(f": it is closed first, then the plan brought in. `python3 -I {scripts}/conduct.py run {folder} --command COMMAND --audit` closes it (its gate "
                      "run by script where nothing lacks, else one session started again to finish it and gate it)", said)
        self.assertEqual(self.git("rev-parse", "HEAD"), before)
        self.addCleanup(setattr, conduct, "session", conduct.session)
        conduct.session = lambda *given, **more: self.fail("no session: the gate alone closes it")
        code, said = self.conduct("run", "--command", "the builder", "--audit")
        self.assertEqual(code, 1, said)
        self.assertIn(f"The build stops at step 1: {ROW2} waits on a gap", said)
        self.assertEqual(self.git("log", "-1", "--format=%s"), f"Step 1 holds {ROW1}; {ROW2} waits on a gap")
        code, said = self.conduct("next")
        self.assertIn(f"Next: inside the VM: `python3 -I {scripts}/conduct.py bring {folder}` brings the default branch in", said)
        code, said = self.conduct("bring")
        self.assertEqual(code, 0, said)
        self.assertIn("main is brought into the build's branch from the code host", said)

    def test_the_tree_holding_what_no_commit_does_is_refused_and_nothing_is_merged(self):
        self.gap()
        self.merged_again()
        self.lay({"stray.py": "x = 1\n"})
        before = self.git("rev-parse", "HEAD")
        code, said = self.conduct("bring")
        self.assertEqual(code, 1, said)
        self.assertIn("files are changed and in no commit (the first: stray.py)", said)
        self.assertEqual(self.git("rev-parse", "HEAD"), before)


class TheRedFileWhereWatchLeftIt(Conducted):
    def test_with_no_file_named_the_round_watched_last_is_read_where_it_is_kept(self):
        code, said = self.conduct("red", "--command", "true")
        self.assertEqual(code, 1, said)
        self.assertIn("no red round's file is in building/slice-001", said)
        for number in (1, 2):
            (self.made / f"red-{number}.txt").write_text("## check (failed)\n\nit failed\n", encoding="utf-8")
        handed = []
        self.addCleanup(setattr, conduct, "conduct_red", conduct.conduct_red)
        conduct.conduct_red = lambda read, machine, kept, path, command, out: handed.append((pathlib.Path(path).name, command)) or 0
        self.assertEqual(self.conduct("red", "--command", "the session")[0], 0)
        self.assertEqual(handed, [("red-2.txt", "the session")])


class AnotherStack(unittest.TestCase):
    """Nothing of uv, Python or the playhouse is assumed: the playhouse's plan with its stack drawn for a made-up `npm` project, read by the start's
    own functions, and every text the build fills filled from it."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-another-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.project = self.top / "project"
        shutil.copytree(tb.ts.PLAN, self.project)

    def stack(self, *swaps):
        path = self.project / "planning" / "slice-001" / "012_stack.md"
        text = path.read_text(encoding="utf-8")
        for old, new in swaps:
            self.assertIn(old, text)
            text = text.replace(old, new)
        path.write_text(text, encoding="utf-8", newline="\n")

    def made(self):
        for arguments in (("init", "-q", "-b", "main"), ("config", "core.autocrlf", "false"), ("config", "user.email", "someone@example.org"),
                          ("config", "user.name", "Someone"), ("add", "-A"), ("commit", "-q", "-m", "The plan")):
            subprocess.run(["git", "-C", str(self.project), *arguments], check=True, capture_output=True)
        read = tb.start.load(str(self.project / "planning" / "slice-001"))
        machine = tb.start.Machine(self.project)
        texts, why = tb.start.drawn(read, machine, "HEAD", None, {"from": "0" * 40})
        self.assertIsNotNone(texts, why)
        return read, machine, tb.start.register.parse(texts["register.json"], "the register"), why

    NPM = (("Pick: Python\nVersion: 3.14", "Pick: JavaScript\nVersion: 22"), ("Pick: uv\nVersion: 0.13.9", "Pick: npm\nVersion: 10.9.0"),
           ("- install: uv sync --frozen", "- install: npm ci"), ("- test: uv run python -m unittest", "- test: npm test"),
           ("- check: sh check.sh, which runs", "- check: npm run check, which runs"), ("Ignored: .venv/, __pycache__/, .env", "Ignored: dist/, node_modules/, .env"))

    def test_an_npm_stack_gets_no_helper_said_plainly_and_every_text_filled_with_its_own_commands(self):
        self.stack(*self.NPM)
        read, _machine, kept, said = self.made()
        self.assertEqual(kept["helper"], {"laid": [], "why": "the build's helper is written in Python, and the stack's language is JavaScript: a test of this stack cannot load it"})
        self.assertIn("no helper that drives pages: the build's helper is written in Python, and the stack's language is JavaScript", " ".join(said))
        self.assertEqual(tb.start.stack_values(read), {"install": "npm ci", "installed": "node_modules"})
        none = "(none: the build's helper is written in Python, and the stack's language is JavaScript: a test of this stack cannot load it; what helpers it has are among its tests)"
        self.assertEqual(tb.start.helper_said(kept), none)
        for kind, values in (("build", conduct.builder_values(read, kept, {"step": "1", "rows": ["renew-and-pay / 1"]}, 8125)),
                             ("step0", conduct.zero_values(read, kept, 8126)), ("cut", conduct.cut_values(read, kept, self.project / "building" / "slice-001" / "sessions" / "cut" / "1"))):
            with self.subTest(kind=kind):
                text = conduct.filled(kind, values)
                self.assertNotIn("[[", text)
                self.assertEqual((values["install"], values["check"], values["test"]), ("npm ci", "npm run check", "npm test"))
                for fixture_word in ("uv ", "uv sync", ".venv", "tests/drive.py", "sh check.sh", "playhouse"):
                    self.assertNotIn(fixture_word, json.dumps(values) + text, fixture_word)
        built = conduct.filled("build", conduct.builder_values(read, kept, {"step": "1", "rows": ["A936"]}, 8127))
        self.assertIn("a test through the running product goes through the page and its words, at the address the test started it at. What a page says", built)
        self.assertNotIn("(none:", built, "no sentence of a build planned before the client stands on a place filled with why it is empty")
        copied = conduct.sessions.fill(conduct.TEXT_OF["tests"].read_text(encoding="utf-8"), tb.start.stack_values(read))[1]
        self.assertIn("without its `node_modules`, run `npm ci` in the copy", copied)

    def test_the_playhouses_fill_of_the_tests_text_is_word_for_word_what_it_said_before_its_places(self):
        read, _machine, kept, _said = self.made()
        text = conduct.TEXT_OF["tests"].read_text(encoding="utf-8")
        before = "copy the project once into `[[out]]/work` without its `.venv`, run `uv sync --frozen` in the copy, break there"
        self.assertEqual(conduct.sessions.fill(text, tb.start.stack_values(read))[1], text.replace("[[installed]]", ".venv").replace("[[install]]", "uv sync --frozen"))
        self.assertIn(before, conduct.sessions.fill(text, tb.start.stack_values(read))[1])
        self.assertEqual(kept["helper"]["uses"], "tests/drive.py")

    def test_a_page_of_the_plan_that_loads_a_script_gets_no_helper(self):
        page = self.project / "planning" / "slice-001" / "011_screens" / "renew.html"
        page.write_text(page.read_text(encoding="utf-8").replace("</body>", "<script src=\"app.js\"></script></body>"), encoding="utf-8", newline="\n")
        _read, _machine, kept, _said = self.made()
        self.assertEqual(kept["helper"], {"laid": [], "why": "the plan's pages load a script (renew.html), and the build's helper runs none: it would not see what a person sees"})

    def test_a_file_of_the_helpers_name_the_project_holds_is_left_and_the_build_s_own_copy_there_already_is_taken(self):
        (self.project / "tests").mkdir()
        (self.project / "tests" / "drive.py").write_text("# the project's own\n", encoding="utf-8", newline="\n")
        _read, _machine, kept, _said = self.made()
        self.assertEqual(kept["helper"], {"laid": [], "why": "tests/drive.py is there already and is not the build's helper, and what the project holds is left as it is"})

    def test_the_build_s_own_copy_there_already_is_taken_as_it_is(self):
        (self.project / "tests").mkdir()
        for name in tb.start.HELPER:
            shutil.copyfile(tb.start.HELPER_FROM / name, self.project / "tests" / name)
        _read, _machine, kept, _said = self.made()
        self.assertEqual(kept["helper"]["how"], "there already, the build's copy byte for byte")


class TheSeam(unittest.TestCase):
    def test_the_session_is_the_command_run_in_the_projects_folder_with_the_step_in_its_environment(self):
        line = f'"{sys.executable}" -I -c "import os, sys; sys.exit(int(os.environ[\'KD_STEP\']) + len(os.listdir(\'.\')))"'
        with tempfile.TemporaryDirectory() as here:
            code, seconds = conduct.session(line, here, {**os.environ, "KD_STEP": "3"})
        self.assertEqual(code, 3)
        self.assertGreaterEqual(seconds, 0)


if __name__ == "__main__":
    unittest.main()


RUNNING_PICKS = """
## P7: Tests speak to the product with supertest
For: integration
Kind: package
Pick: supertest

## P8: Pages are read with cheerio
For: parser
Kind: package
Pick: cheerio

## P9: Playwright walks the screens
For: journeys
Kind: package
Pick: @playwright/test
"""


class RunningStack(AnotherStack):
    """The npm stack picking the running product's client, parser and journey tool: no helper laid, the readers handed the build's own copy, every
    place of the new texts filled from the picks, and the journeys' step appended to the cut by script."""

    def picked(self, commands=True):
        self.stack(*self.NPM, ("\n## Checks", RUNNING_PICKS + "\n## Checks"),
                   *([("- check: npm run check", "- journeys: pnpm exec playwright test\n- browser: pnpm exec playwright install --with-deps chromium\n- check: npm run check")]
                     if commands else []))

    def test_no_helper_is_laid_and_the_readers_are_handed_the_builds_own(self):
        self.picked()
        read, _machine, kept, said = self.made()
        self.assertEqual(kept["helper"], {"laid": [], "why": tb.start.NO_HELPER_LAID})
        drive = (tb.start.HELPER_FROM / "drive.py").as_posix()
        self.assertEqual([conduct.readers_helper(read, kind) for kind in ("cold", "walk", "accessibility", "lead")], [drive] * 4)
        self.assertTrue(conduct.readers_helper(read, "tests").startswith("(none: "), "a reader who writes no page-driving is told the register's")

    def test_the_places_of_the_running_product_are_filled_from_the_picks(self):
        self.picked()
        read, _machine, kept, _said = self.made()
        values = conduct.common_values(read, kept)
        self.assertEqual({place: values[place] for place in ("client", "parser", "journey tool", "journeys", "browser")},
                         {"client": "supertest", "parser": "cheerio", "journey tool": "@playwright/test", "journeys": "pnpm exec playwright test",
                          "browser": "pnpm exec playwright install --with-deps chromium"})
        self.assertEqual(values["journeys at"], "(none: the register's `journeys-at` is not written yet: step 0 writes it)")
        journey = conduct.journey_values(read, kept, {"step": "5", "rows": ["J1", "J2"], "journeys": True}, 8125)
        self.assertEqual((journey["row arguments"], journey["flows"], journey["journey names"]), ("--journeys", ".kd/journeys.json", "`J1`, `J2`"))

    def test_a_stack_drawn_before_them_fills_each_with_why_not(self):
        read, _machine, kept, _said = self.made()
        values = conduct.common_values(read, kept)
        for place in ("client", "parser", "journey tool", "journeys", "browser", "journeys at", "journey one"):
            self.assertTrue(values[place].startswith("(none: "), (place, values[place]))
        self.assertEqual(conduct.journeys_drawn(read, kept), {})

    def test_the_journeys_step_without_its_text_stops_the_build_for_the_owner(self):
        missing = self.top / "no-journey-text.md"
        with mock.patch.dict(conduct.TEXT_OF, {"journey": missing}):
            with self.assertRaises(conduct.Stop) as said:
                conduct.filled("journey", {})
        self.assertIn("is not in this plugin: it comes with a later release, and no session is started without its text. The build stops here for the owner",
                      str(said.exception))


class TheJourneysStep(Conducted):
    """Where the stack picks the journeys, `cut` appends their step after the cut's own, outside its count, its rows the journeys drawn."""

    def setUp(self):
        super().setUp()
        loaded = tb.start.load

        def load(folder):
            read = loaded(folder)
            stacked = read["stacked_"]
            read["stacked_"] = {**stacked, "blocks": [*stacked["blocks"], *tb.ts.PICKS.values()]}
            return read
        tb.start.load = load
        self.addCleanup(setattr, tb.start, "load", loaded)

    def test_the_cut_is_kept_with_the_journeys_step_after_it(self):
        rest = self.cut_in_two()
        kept = json.loads((self.made / conduct.CUT).read_text(encoding="utf-8"))
        self.assertEqual([each["step"] for each in kept["steps"]], ["1", "2", "3"])
        last = kept["steps"][-1]
        self.assertTrue(last["journeys"])
        self.assertEqual(last["ends with"], conduct.JOURNEYS_END)
        drawn = tb.start.journeys.flows(tb.start.screens.states_words(tb.start.load(self.folder)["readiness"]["screened"]), tb.start.register.criteria(self.register()))
        self.assertEqual(last["rows"], list(drawn))
        self.assertTrue(rest)
        stand, built = conduct.standing(tb.start.load(self.folder), self.register())
        self.assertEqual(stand, [], "nothing is built yet")


class EachTextBothWays(RunningStack):
    """One text a kind, read right for a build whose stack picks the client and for one planned before it: each place the method changes is filled with
    the sentence that applies, and no `(none: ...)` stands in a sentence of the builder's, step 0's or the fixer's text."""
    FIX = {"step": "4", "step arguments": "4 --fix cold-1:3", "confirmed": "- cold-1:3", "reproductions": "- ran", "outside": "- PayRight",
           "end check": ""}

    def texts(self, read, kept):
        common = conduct.common_values(read, kept)
        return {"build": conduct.filled("build", conduct.builder_values(read, kept, {"step": "1", "rows": ["A936"]}, 8127)),
                "step0": conduct.filled("step0", conduct.zero_values(read, kept, 8126)),
                "fix": conduct.filled("fix", {**common, **self.FIX})}

    def test_with_the_client_picked(self):
        self.picked()
        read, _machine, kept, _said = self.made()
        texts = {**self.texts(read, kept), "journey": conduct.filled("journey", conduct.journey_values(read, kept, {"step": "3", "rows": ["J1"], "journeys": True}, 8125))}
        for kind, text in texts.items():
            with self.subTest(kind=kind):
                self.assertNotIn("[[", text)
                self.assertNotIn("helper that drives pages", text)
        for kind in ("build", "step0", "fix"):
            self.assertNotIn("(none:", texts[kind], kind)
        self.assertIn("speaks to it with `supertest` and reads what it answers with `cheerio`", texts["build"])
        self.assertIn("written by `@playwright/test` in its own step once the rows are built", texts["build"])
        self.assertIn("--integration TEST2 OLD2 NEW2 --journey TEST3 OLD3 NEW3` proves step 0", texts["step0"])
        self.assertIn("  - a journey of `@playwright/test` in the journeys' folder", texts["step0"])
        self.assertIn("- the journey tool's settings: a video and a trace", texts["step0"])
        self.assertIn("as a journey of `@playwright/test` in the journeys' folder", texts["fix"])
        self.assertIn("builder.py red planning/slice-001 TEST OLD NEW` runs it alone", texts["journey"])

    def test_planned_before_the_client(self):
        read, _machine, kept, _said = self.made()
        texts = self.texts(read, kept)
        for kind, text in texts.items():
            with self.subTest(kind=kind):
                self.assertNotIn("[[", text)
                self.assertNotIn("client", text.replace("client's", ""))
                self.assertNotIn("\n\n\n", text, "a line a place filled with nothing leaves no gap")
        self.assertIn("- one trivial test, which `sh check.sh` and `uv run python -m unittest` both run", texts["step0"])
        self.assertIn("start.py step0 planning/slice-001 TEST OLD NEW` proves step 0", texts["step0"])
        self.assertIn("The helper that drives pages: `tests/drive.py`. Where it is laid", texts["step0"], "step 0's own line on the helper, as it was")
        self.assertIn("What only a browser can show is left to the walk", texts["build"])
        self.assertIn("goes through the page and its words, at the address the test started it at, with the helper `tests/drive.py`", texts["build"])
        self.assertIn("through the running product with the helper `tests/drive.py` where a person meets it, by importing the code where none does", texts["fix"])


class WhatRunsNow(Conducted):
    """Met in the owner's real build (2026-12-17): "stuck on step 7 with no way to check the status", its audit running and nothing saying so or how far.
    `next` says what runs now or was left running, since when, how far, and whether its process lives, from the records and the locks alone."""

    def session_begun(self, name, turns, alive):
        folder = self.made / conduct.SESSIONS / name / "1"
        folder.mkdir(parents=True)
        (folder / conduct.sessions.BEGAN).write_text(json.dumps({"began": "2026-12-18T09:00:00Z", "minutes": 45}), encoding="utf-8")
        (folder / "record.jsonl").write_text("".join('{"type":"assistant","message":{}}\n{"type":"user"}\n' for _ in range(turns)), encoding="utf-8")
        held = conduct.sessions.hold(conduct.sessions.LIVE, folder)
        if not alive:
            held.close()
        else:
            self.addCleanup(held.close)
        return folder

    def audit_begun(self, alive, tried=3, total=12, at_a_time=4):
        kept = self.register()
        head = self.git("rev-parse", "HEAD")
        kept["steps"] = {"1": {"rows": [ROW1], "commit": head, "base": head, "way": "one"}}
        self.keep(kept)
        changes = {f"c{n}": {"path": "till.py", "line": n, "was": "x", "becomes": "y", "row": ROW1, "there": True, "noticed": n != 1, "resolved": False}
                   for n in range(1, tried + 1)}
        record = {"audit": tb.builder.FORM, "step": "1", "commit": head, "runs": 0, "seconds": 0.0, "tie runs": 0, "tie seconds": 0.0, "changes": changes,
                  "findings": [], "to make": total, "at a time": at_a_time, "running since": "2026-12-18T09:30:00Z", "one at a time": ""}
        (self.made / "audit-1.json").write_text(json.dumps(record), encoding="utf-8")
        held = conduct.sessions.hold("audit-1", self.made)
        if alive:
            self.addCleanup(held.close)
        else:
            held.close()

    def said(self):
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        return said.getvalue()

    def test_a_session_and_an_audit_running_are_said_with_how_far_they_are_and_that_they_live(self):
        self.session_begun("step-7", 23, alive=True)
        self.audit_begun(alive=True)
        said = self.said()
        self.assertIn("Running now, or left running:", said)
        self.assertRegex(said, r"- step 7's builder session: running since 2026-12-18T09:00:00Z, \d+ of its 45 minutes, 23 turns so far; alive \(its process "
                               r"holds building/slice-001/sessions/step-7/1/session\.lock\)")
        self.assertRegex(said, r"- the audit of step 1: running since 2026-12-18T09:30:00Z, \d+ minutes: 3 of 12 changes tried, 1 findings so far, side by "
                               r"side, 4 at a time; alive \(its process holds building/slice-001/audit-1\.lock\)")

    def test_what_was_left_running_with_no_live_process_is_said_plainly_and_how_it_is_run_again(self):
        self.session_begun("walk", 5, alive=False)
        self.audit_begun(alive=False, at_a_time=1)
        said = self.said()
        self.assertIn("- the end's reader walk: left running, not alive (begun 2026-12-18T09:00:00Z, 5 turns, and nothing holds its lock: the VM was stopped, "
                      "or its process ended unrecorded): `steer.py next --do`", said)
        self.assertIn("- the audit of step 1: left running, not alive (begun 2026-12-18T09:30:00Z; 3 of 12 changes tried, 1 findings so far, ONE CHANGE AT A "
                      "TIME): `steer.py next --do`", said)
        self.assertNotIn("running since", said)

    def test_what_ended_or_was_done_is_not_said(self):
        folder = self.session_begun("step-2", 4, alive=False)
        (folder / conduct.sessions.ENDED).write_text("{}", encoding="utf-8")
        self.assertNotIn("Running now", self.said())
        self.assertEqual(conduct.running_now(self.read(), self.register()), [])

    def test_a_real_session_holds_its_lock_while_it_runs_and_says_when_it_ended(self):
        folder = self.top / "a-session"
        folder.mkdir()
        line = [sys.executable, "-c", "import pathlib, sys; print(pathlib.Path(sys.argv[1], 'session.lock').is_file())", str(folder)]
        code, _seconds, _wall = conduct.sessions.session(line, self.top, dict(os.environ), folder, 1)
        self.assertEqual(code, 0)
        self.assertEqual((folder / "record.jsonl").read_text(encoding="utf-8").strip(), "True")
        self.assertIs(conduct.sessions.is_alive(folder), False, "ended, nothing holds it")
        self.assertEqual(json.loads((folder / conduct.sessions.ENDED).read_text(encoding="utf-8"))["code"], 0)
        self.assertEqual(json.loads((folder / conduct.sessions.BEGAN).read_text(encoding="utf-8"))["minutes"], 1)


class ThePrinciplesWay(TheConductor):
    """`run --way principles`: each step opened by script the principles way before its session, its text `principles-text.md` with every place filled
    by a command of `principles.py`, its commit that command's, and the conductor's check of it and the audit after it as for any step."""

    def test_a_run_after_the_planners_answer_left_the_register_stale_makes_it_again_and_goes_on(self):
        # Met in the owner's build on 0.1.27: the register kept the plan's mark from before an answer, and the run refused it as stale.
        read = self.read()
        answers = read["folder"] / "008_answers.md"
        answers.write_text(answers.read_text(encoding="utf-8") + "\n## A945: What she is told\nKind: chosen\nGap: " + ROW1 + "\nSays: she is told.\n"
                           "Rests on: the gap " + ROW1 + " met during the build\n", encoding="utf-8")
        (read["folder"] / "gaps-answered.md").write_text("# Gaps answered during the build\n", encoding="utf-8")
        self.git("add", "--", "planning")
        self.git("commit", "-q", "-m", f"{conduct.start.GAP_SUBJECT}{ROW1}")
        code, said = self.conduct("run", "--command", "the builder", "--way", "protocol")
        self.assertNotIn("the plan changed after the register was made", said)
        self.assertIn("the register is made again: the plan changed only by the answers its planner gave", said)

    def test_a_run_before_step_0_is_proven_says_so_plainly(self):
        # Met in the 0.1.27 smoke run: `run` with no step 0 in the register ended in a traceback.
        kept = self.register()
        kept["step 0"] = None
        self.keep(kept)
        code, said = self.conduct("run", "--command", "the builder")
        self.assertEqual(code, 1, said)
        self.assertIn("step 0 is not committed: the start's `step0` proves it", said)

    def test_a_build_is_built_the_principles_way_unless_it_names_the_protocols_and_one_begun_before_keeps_the_protocols(self):
        # The owner's choice of 2026-12-19: the principles way is how a slice is built; the protocol's stays reachable by `--way protocol`.
        was = os.environ.pop("KD_WAY_DEFAULT", None)
        self.addCleanup(lambda: os.environ.__setitem__("KD_WAY_DEFAULT", was) if was is not None else None)
        self.assertEqual(conduct.builder.way_of_build({}), "principles")
        self.assertEqual(conduct.builder.way_of_build({"steps": {"1": {}}}), "protocol", "a build begun before there was a choice")
        self.assertEqual(conduct.builder.way_of_build({"way": "protocol"}), "protocol")
        self.assertEqual(self.conduct("run", "--command", "the builder", "--way", "protocol")[0] in (0, 1), True)
        self.assertEqual(json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["way"], "protocol")

    def test_a_step_committed_with_a_row_waiting_on_a_gap_lets_the_principles_way_go_on_the_gap_said_at_every_stop(self):
        # Met in the four arms' pass 1b: the principles way's run stopped at the first step that left a row waiting on a gap, and the later steps
        # were never built. The protocol's way stops there still.
        steps, closed = conduct.the_cut(self.read(), self.register()), []
        original = conduct.step_closed

        def step_closed(read, machine, kept, command, out, audited, record, step, beside, again=False):
            closed.append(step["step"])
            if step["step"] == self.wrong_at:
                return {}, kept, "it went wrong"
            kept.setdefault("steps", {})[step["step"]] = {"rows": step["rows"], "commit": step["step"] * 40, "waits": [ROW2] if step["step"] == "1" else []}
            return {}, kept, ""
        conduct.step_closed = step_closed
        self.addCleanup(setattr, conduct, "step_closed", original)

        def run(way, wrong_at=None):
            self.wrong_at, said = wrong_at, io.StringIO()
            closed.clear()
            code = conduct.steps_run(self.read(), self.machine, self.register(), "the builder", said, False, {"steps": {}, **({"way": way} if way else {})}, steps, None)
            return code, said.getvalue()
        code, said = run("principles")
        self.assertEqual((code, closed), (1, ["1", "2"]), said)
        self.assertIn(f"- step 1 is committed with {ROW2} waiting on a gap: the gap is kept, and the build goes on to the next step", said)
        self.assertIn(f"The build stops after step 2, every step of the cut committed: {ROW2} waits on a gap, which goes to its planning stage", said)
        code, said = run("principles", wrong_at="2")
        self.assertIn(f"The build stops at step 2: it went wrong; and {ROW2} waits on a gap, which goes to its planning stage", said)
        code, said = run(None)
        self.assertEqual((code, closed), (1, ["1"]), said)
        self.assertIn(f"The build stops at step 1: {ROW2} waits on a gap, which goes to its planning stage", said)

    def test_the_principles_text_tells_the_slices_own_criteria_from_the_rows_the_answers_add(self):
        # The owner's word for 0.1.30: only the slice's own criteria each get a test through the running product.
        read, kept = self.read(), self.register()
        for row in kept["rows"]:
            if row["name"] == ROW2:
                row["from"] = "answer A945: What she is told when her refund's reply is lost"
        text = conduct.filled("principles", conduct.principles_values(read, kept, {"step": "1", "rows": [ROW1, ROW2]}, 8600))
        self.assertIn(f"`{ROW1}` (a criterion of the slice), `{ROW2}`", text)
        self.assertIn("Each criterion of the slice also gets one test through the running product", text)
        self.assertIn("never waits in real time", text)

    def test_what_the_answers_keep_in_mind_reaches_the_step_as_notes_and_not_rows(self):
        # The owner's design for 0.1.35: an edge case kept in mind is handled where it is a line or two, with no test, nothing to prove, never a gap.
        read, kept = self.read(), self.register()
        drawn = sorted(read["folder"].glob("*_answered.md"))[-1]
        drawn.write_text(drawn.read_text(encoding="utf-8") + "\n## Kept in mind\n\n- renew-and-pay: A950: A long name: a name of 200 letters is shown whole.\n"
                         "- refund-a-renewal: A951: A slow refund: she is told it is on its way.\n", encoding="utf-8")
        text = conduct.filled("principles", conduct.principles_values(read, kept, {"step": "1", "rows": [ROW1]}, 8600))
        self.assertIn("- renew-and-pay: A950: A long name: a name of 200 letters is shown whole.", text)
        self.assertNotIn("A951", text, "only what is under this step's items")
        self.assertIn("no test is asked of it, nothing to prove, and it is never a gap", text)

    def test_the_walk_is_handed_every_line_kept_in_mind_and_none_where_there_is_none(self):
        read = self.read()
        self.assertEqual(conduct.kept_in_mind_said(read), "none.")
        drawn = sorted(read["folder"].glob("*_answered.md"))[-1]
        drawn.write_text(drawn.read_text(encoding="utf-8") + "\n## Kept in mind\n\n- renew-and-pay: A950: A long name: a name of 200 letters is shown whole.\n"
                         "- refund-a-renewal: A951: A slow refund: she is told it is on its way.\n", encoding="utf-8")
        said = conduct.kept_in_mind_said(read)
        self.assertIn("- renew-and-pay: A950: A long name", said)
        self.assertIn("- refund-a-renewal: A951: A slow refund", said)
        text = conduct.TEXT_OF["walk"].read_text(encoding="utf-8")
        self.assertIn("[[kept in mind]]", text)
        self.assertIn("graded as any other: grave only where the person's data or money is lost or exposed", " ".join(text.split()))

    def test_the_journeys_step_of_the_principles_way_is_handed_its_text_and_a_section_of_its_own(self):
        # The owner's choice of 2026-12-19: the journeys step is built the principles way too, its text the principles text and one section more.
        read, kept, step = self.read(), self.register(), {"step": "3", "rows": ["J1", "J2"], "journeys": True}
        text = conduct.filled("principles", conduct.principles_values(read, kept, step, 8600)) + conduct.filled(
            "principles journeys", {**conduct.principles_values(read, kept, step, 8600), **conduct.journey_values(read, kept, step, 8600)})
        self.assertNotIn("[[", text)
        self.assertIn("## This step: the journeys", text)
        self.assertIn("`J1`, `J2`", text)
        self.assertIn("the commit refuses a journey with no file, a requirement that is no step, and a journey that fails or leaves no video or trace", text)
        self.assertNotIn("able to fail", text, "no red is asked of a journey in this way")
        self.assertTrue(conduct.builder.principled({"way": "journeys", "principles": True}))
        self.assertFalse(conduct.builder.principled({"way": "journeys"}))

    def test_next_says_the_principles_way_goes_on_to_the_next_step_with_the_gap_kept(self):
        kept = self.register()
        tb.start.register.stamp(kept, ROW2, "gap", "2026-12-13T00:00:00Z", step="1", stage="answers", missing="what she is thanked with", plan=kept["plan"])
        kept["steps"] = {"1": {"rows": [ROW1, ROW2], "commit": "1" * 40, "waits": [ROW2], "counted": {"whole": 2, "entry points": 1}}}
        self.keep(kept)
        found, then = conduct.stands(self.read(), self.machine, self.register())
        self.assertIn(f"{ROW2} waits on a gap that went to the answers stage (what she is thanked with)", found[-1][2])
        self.assertNotIn("next: step 2", found[-1][2], "the protocol's way stops at the gap")
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        found, then = conduct.stands(self.read(), self.machine, self.register())
        self.assertIn("1 of 2 committed; next: step 2", found[-1][2])
        self.assertIn(f"{ROW2} waits on a gap that went to the answers stage (what she is thanked with), kept while the steps go on, and the end refuses "
                      "while it waits", found[-1][2])
        self.assertIn("conduct.py run planning/slice-001 --command COMMAND`", then, "the principles way audits no step")
        self.assertIn("; exceptions counted: step 1: whole 2, entry points 1", found[-1][2], "the exceptions of the principles way, counted")

    def test_the_step_is_opened_by_script_and_the_session_handed_the_principles_text(self):
        texts = []
        original = conduct.session

        def session(command, project, environ, **more):
            texts.append(more.get("given") or "")
            return original(command, project, environ, **more)
        conduct.session = session
        self.addCleanup(setattr, conduct, "session", original)

        def principled():
            self.lay({tb.RENEW: tb.A_TEST.replace("# kd-holds: renew-and-pay / 1\n", ""), "box.py": tb.BOX, "till.py": tb.TILL})
            (self.made / "trace.json").write_text(json.dumps({"rows": {ROW1: [tb.RENEW], ROW2: [tb.RENEW]}}), encoding="utf-8")
        self.does["1"] = principled
        code, said = self.conduct("run", "--command", "the builder", "--way", "principles")
        self.assertEqual(self.register()["steps"]["1"]["way"], "principles", said)
        self.assertEqual(json.loads((self.made / conduct.CONDUCTED).read_text(encoding="utf-8"))["way"], "principles")
        self.assertTrue(texts and "[[" not in texts[0], texts[:1])
        self.assertIn("principles.py check planning/slice-001", texts[0])
        self.assertIn("principles.py commit planning/slice-001", texts[0])
        self.assertIn("never given by hand in front of a command", texts[0], "a setting the product needs is written in the register")
        self.assertIn("building/slice-001/trace.json", texts[0])
        self.assertIn("The build stops at step 1: step 1 is still open after 1 session started again for it", said, "its gate is never run by script")
        self.assertEqual(self.conduct("run", "--command", "the builder", "--way", "nothing")[0], 2)
        self.assertIn("principles.py test planning/slice-001", texts[0].split("[[")[0] if "[[" in texts[0] else conduct.principles_values(
            self.read(), self.register(), {"step": "1", "rows": [ROW1]}, 8600)["test"])
        said = io.StringIO()
        conduct.where_it_stands(self.read(), self.machine, self.register(), said)
        self.assertIn("built the principles way", said.getvalue())
        self.assertIn("rows named in the trace", said.getvalue())
        self.assertNotIn("seen red", said.getvalue(), "the principles way's step is spoken of by what that way checks")
