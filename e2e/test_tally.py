import pathlib
import shutil
import tempfile
import unittest

import tally


def run(*failed, error=None):
    names = ["writes-the-set", "form-the-table", "asks-the-user"]
    return {"error": error, "graders": [{"name": name, "passed": name not in failed} for name in names]}


class Tally(unittest.TestCase):
    def test_runs_are_counted_with_and_without_the_checks_of_form(self):
        result = {"costUsd": 1.2345, "cases": [
            {"name": "slice-01", "arms": {"with": [run(), run("form-the-table"), run("form-the-table", "asks-the-user")]}},
            {"name": "slice-02", "arms": {"with": [run("writes-the-set")]}}]}
        runs, passed, held, cost, failures = tally.tally(result)
        self.assertEqual((runs, passed, held, cost), (4, 1, 2, 1.23))
        self.assertEqual(failures, [("slice-01", 1, ["form-the-table"]), ("slice-01", 2, ["form-the-table", "asks-the-user"]),
                                    ("slice-02", 0, ["writes-the-set"])])

    def test_a_run_that_did_not_finish_is_a_failure_though_no_check_failed(self):
        runs, passed, held, _, failures = tally.tally({"cases": [{"name": "a", "arms": {"with": [{"error": "timed out", "graders": []}]}}]})
        self.assertEqual((runs, passed, held), (1, 0, 0))
        self.assertEqual(failures, [("a", 0, ["the run itself: timed out"])])

    def test_a_result_with_no_case_counts_nothing(self):
        self.assertEqual(tally.tally({})[:3], (0, 0, 0))


CASE = '''schema_version: "1.1"
name: @NAME@
graders:
  - {"type": "file_exists", "name": "writes-the-set", "path": "planning/003_slices.md"}
  - {"type": "regex", "name": "form-the-table", "target": "trace", "pattern": "x"}
  - {"type": "regex", "name": "asks-the-user", "target": "last_message", "pattern": "[?]"}
'''
SUBJECT = '# subject: {"rule": "The set is written before anything is asked.", "checks": ["writes-the-set"]}\n'


class BySubject(unittest.TestCase):
    """A case passes or fails by its subject checks alone; a guard that failed is listed apart."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        for folder, name, subject in (("evals/01", "slice-01", SUBJECT), ("evals/02", "slice-02", SUBJECT), ("headless/03", "slice-03", "")):
            (self.top / "plugin" / folder).mkdir(parents=True)
            (self.top / "plugin" / folder / "case.yaml").write_text(CASE.replace("@NAME@", name) + subject)
        self.result = {"cases": [
            {"name": "slice-01", "arms": {"with": [run(), run("asks-the-user"), run("form-the-table", "asks-the-user"), run(), run("writes-the-set")]}},
            {"name": "slice-02", "arms": {"with": [run("writes-the-set"), run("writes-the-set", "asks-the-user")]}},
            {"name": "slice-03", "arms": {"with": [run("asks-the-user")]}}]}

    def test_the_subject_is_read_from_the_case_of_the_plugin_named_or_the_folder_the_result_names(self):
        self.assertEqual(tally.subjects(self.result, self.top / "plugin"), {"slice-01": ["writes-the-set"], "slice-02": ["writes-the-set"]})
        self.assertEqual(tally.subjects(self.result), {})    # made elsewhere, and no plugin named: nothing is known of any subject
        self.result["cases"][0]["dir"] = str(self.top / "plugin/evals/01")
        self.assertEqual(tally.subjects(self.result), {"slice-01": ["writes-the-set"]})
        self.result["cases"][0]["dir"] = str(self.top / "gone")
        self.assertEqual(tally.subjects(self.result), {})

    def test_a_case_is_counted_by_its_subject_checks_and_a_guard_that_failed_is_listed_apart(self):
        cases, guards = tally.by_subject(self.result, tally.subjects(self.result, self.top / "plugin"))
        self.assertEqual(cases, [("slice-01", 4, 5, True, [(4, ["writes-the-set"])]),
                                 ("slice-02", 0, 2, True, [(0, ["writes-the-set"]), (1, ["writes-the-set"])]),
                                 ("slice-03", 0, 1, False, [(0, ["asks-the-user"])])])    # no subject named: by every check
        self.assertEqual(guards, {"asks-the-user": [("slice-01", 1), ("slice-01", 2), ("slice-02", 1)], "form-the-table": [("slice-01", 2)]})

    def test_four_runs_of_five_hold_a_case_and_fewer_runs_must_all_pass(self):
        self.assertEqual([tally.holds(*each) for each in ((5, 5), (4, 5), (3, 5), (8, 10), (7, 10), (2, 2), (1, 2), (1, 1), (0, 0))],
                         [True, True, False, True, False, True, False, True, False])

    def test_a_run_that_did_not_finish_and_a_subject_check_that_was_not_graded_fail_the_case(self):
        result = {"cases": [{"name": "slice-01", "arms": {"with": [run(error="timed out"), {"error": None, "graders": [{"name": "asks-the-user", "passed": True}]}]}}]}
        cases, guards = tally.by_subject(result, {"slice-01": ["writes-the-set"]})
        self.assertEqual(cases, [("slice-01", 0, 2, True, [(0, ["the run itself: timed out"]), (1, ["writes-the-set (not graded)"])])])
        self.assertEqual(guards, {})

    def test_the_pass_is_stated_in_cases_and_not_at_all_where_no_case_names_a_subject(self):
        lines = tally.stated("trial", self.result, tally.subjects(self.result, self.top / "plugin"))
        self.assertEqual(lines[:4], ["trial by subject checks: 1 of 3 cases hold",
                                     "  slice-01: 4 of 5; run 4: writes-the-set",
                                     "  slice-02: 0 of 2; run 0: writes-the-set; run 1: writes-the-set",
                                     "  slice-03: 0 of 1 (no subject named: by every check); run 0: asks-the-user"])
        self.assertEqual(lines[4:], ["  guards that failed, counted in no case:", "    asks-the-user: slice-01 run 1, slice-01 run 2, slice-02 run 1",
                                     "    form-the-table: slice-01 run 2"])
        self.assertEqual(tally.stated("trial", self.result, {}), [])


if __name__ == "__main__":
    unittest.main()
