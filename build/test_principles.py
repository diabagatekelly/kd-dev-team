"""The principles way of building a step, by its script: the step opened by the conductor, its tests run and logged, the check that holds outcomes and
reports the rest, the exceptions, the trace and the commit. The project and the machine are the builder's tests' own. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tb = _load("test_builder")
principles = _load("principles")
principles.builder, principles.start, principles.register = tb.builder, tb.start, tb.start.register
start, builder = tb.start, tb.builder
ROW1, RENEW = tb.ROW1, tb.RENEW
PLAIN = tb.A_TEST.replace("# kd-holds: renew-and-pay / 1\n", "")       # no mark: the principles way has none


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


class Principled(tb.Building):
    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, builder.PRINCIPLES)
        self.moved = ""
        self.addCleanup(setattr, principles, "started_elsewhere", principles.started_elsewhere)
        principles.started_elsewhere = lambda read, machine, kept: self.moved       # the product started elsewhere: its own tests below

    def principle(self, *arguments):
        said = io.StringIO()
        code = principles.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def traced(self, rows):
        (self.made / principles.TRACE).write_text(json.dumps({"rows": rows}), encoding="utf-8")

    def test_the_step_is_opened_the_principles_way_and_its_builders_commands_are_its_own(self):
        self.assertEqual(self.register()["steps"]["1"]["way"], "principles")
        code, said = self.principle("check")
        self.assertIn("The check holds.", said)

    def test_a_test_whose_first_run_passed_is_reported_never_seen_failing_and_one_seen_failing_is_not(self):
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL, RENEW: PLAIN})
        code, said = self.principle("check")
        self.assertEqual(code, 0, said)
        self.assertIn(f"- reported: {RENEW} was never seen failing: its first run passed", said)
        self.assertEqual(self.register()["steps"]["1"]["last check"]["reported"], {RENEW: "never seen failing: its first run passed"})
        (self.project / "till.py").write_text(tb.TILL.replace("renewal is recorded", "renewal was lost"), encoding="utf-8")
        self.principle("test", RENEW)
        (self.project / "till.py").write_text(tb.TILL, encoding="utf-8")
        log = [each for each in principles.logged(self.read()) if each["test"] == RENEW]
        self.assertEqual([each["passed"] for each in log], [True, False])

    def test_the_commit_holds_the_trace_and_every_report_mended_or_excepted(self):
        self.lay({RENEW: PLAIN})
        self.principle("test", RENEW)                               # seen failing first: no code yet
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL})
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertEqual(code, 1, said)
        self.assertIn("the trace (building/slice-001/trace.json) is not there or is not JSON", said)
        self.traced({ROW1: ["tests/test_missing.py"]})
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertIn(f"{ROW1} names tests/test_missing.py, which is no test file of the project", said)
        self.assertIn(f"{ROW1} is met by a person and its trace names no test through the product", said)
        self.traced({ROW1: [RENEW]})
        code, said = self.principle("exception", "check", "uv run ruff check", "too short")
        self.assertIn("why is said in 8 words or more", said)
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertIn("is met by a person and its trace names no test through the product", said, "a unit test does not prove a row a person meets")

    def test_an_exception_is_recorded_and_counted(self):
        code, said = self.principle("exception", "unseen", RENEW, "it was written over the code an earlier step built already")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["steps"]["1"]["exceptions"][0]["kind"], "unseen")
        self.assertEqual(self.principle("exception", "other", RENEW, "x " * 9)[0], 1)

    def test_the_audit_and_the_end_read_a_rows_tests_from_the_trace(self):
        self.traced({ROW1: [RENEW, "tests/test_amount.py::the amount"]})
        held = self.register()["steps"]["1"]
        self.assertEqual(builder.tests_of(self.register(), held, "1", self.made), [(ROW1, RENEW), (ROW1, "tests/test_amount.py")])
        self.assertEqual(builder.trace_tests(self.made)[ROW1], [RENEW, "tests/test_amount.py"])

    def test_the_mutation_of_the_step_as_it_stands_is_run_and_says_its_seconds(self):
        self.lay({RENEW: PLAIN, "box.py": tb.BOX, "till.py": tb.TILL})
        self.traced({ROW1: [RENEW]})
        code, said = self.principle("mutation")
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r"The mutation of step 1 as it stands took \d+ seconds")
        self.assertIsNone(self.register()["steps"]["1"].get("commit") or None, "nothing of the step is committed or moved")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.register()["steps"]["1"]["base"])


    def test_the_check_names_each_entry_still_owed_and_what_it_is_for(self):
        kept = self.register()
        kept["entries"]["subscriber-link"] = {"holds": "the path of a subscriber's link, with {code}", "by": "the builder", "value": "", "proven": None}
        self.keep(kept)
        code, said = self.principle("check")
        self.assertIn("- reported: the register's `subscriber-link` is still owed: the path of a subscriber's link, with {code}. Written with `start.py set "
                      "SLICE subscriber-link VALUE`", said)

    def test_a_test_never_seen_failing_is_offered_a_run_on_the_code_as_it_was(self):
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL, RENEW: PLAIN})
        code, said = self.principle("check")
        self.assertIn(f"run it now on the code as it was when the step was opened, `principles.py test SLICE --before {RENEW}`", said)
        self.principle("test", "--before", RENEW)
        self.assertTrue([each for each in principles.logged(self.read()) if each.get("before") and not each["passed"]], "it fails on the code as it was")
        code, said = self.principle("check")
        self.assertNotIn(f"{RENEW} was never seen failing", said)

    def test_a_product_that_fixes_its_port_or_its_data_folder_is_said_so_plainly(self):
        principles.started_elsewhere = type(self).real_moved
        read, kept = self.read(), self.register()
        self.assertIn("no setting of `made-up-settings` holds the address's port (8000): the product fixes its port in its source",
                      principles.started_elsewhere(read, self.machine, kept))
        kept["entries"]["made-up-settings"] = {"holds": "", "by": "the builder", "value": "PORT=8000", "proven": None}
        asked = []
        self.machine.answers = lambda process, address: asked.append(address) or False
        said = principles.started_elsewhere(read, self.machine, kept)
        self.assertRegex(said, r"started with PORT=\d+, the product did not answer at http://127\.0\.0\.1:\d+: it reads its port")
        self.assertNotIn(":8000", asked[0])
        self.machine.answers = lambda process, address: True
        self.assertEqual(principles.started_elsewhere(read, self.machine, kept), "")


Principled.real_moved = staticmethod(principles.started_elsewhere)


if __name__ == "__main__":
    unittest.main()
