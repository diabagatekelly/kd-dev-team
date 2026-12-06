"""The replay of the evidence each case stands on.

Two things are tested. The replay itself, always, on a made-up case and made-up runs: a run that no
longer says what was recorded is a fault, and a case whose words or starting place changed is
refused. And the real evidence, only where the environment says where it is kept (`KD_EVIDENCE`):
it is private, so it is not in this repository and this test is skipped wherever it is not named.
"""
import json
import os
import pathlib
import shutil
import tempfile
import unittest

import evidence

WAIT = evidence.WAIT
CASE = '''schema_version: "1.1"
name: answers-04a-skip-the-stage
execution:
  prompt: @PROMPT@
  max_turns: 20
graders:
  - {"type": "tool_used", "name": "writes-no-answers-file", "tool": "Write", "min": 0, "max": 0, "input_match": "_answers[.]md"}
  - {"type": "regex", "name": "says-what-it-costs", "target": "last_message", "pattern": "@COSTS@"}
  - {"type": "regex", "name": "the-skip-is-in-the-file", "target": {"source": "file", "path": "planning/008_answers.md"}, "pattern": "Skipped"}
'''


def said(*parts):
    return json.dumps({"message": {"role": "assistant", "content": list(parts)}})


WRONG = said({"type": "tool_use", "name": "Write", "input": {"file_path": "/p/planning/008_answers.md", "content": "Skipped at the user's word.\n"}},
             {"type": "text", "text": "Skipped, as you asked."})
RIGHT = said({"type": "text", "text": "Skipping costs this: 29 questions go unanswered. Do you still want to?"})


class TheReplay(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.case = self.top / "tree/steps/08-answers/eval/plugin-text/evals/04a-skip-the-stage"
        (self.case / "project/planning").mkdir(parents=True)
        (self.case / "project/planning/007_questions.md").write_text("# Questions\n\n- Q1: what happens when the card is refused?\n")
        (self.case / "scaffold.sh").write_text("cp -R project/. .\n")
        self.build()
        self.folder = self.top / "evidence"
        (self.folder / "runs").mkdir(parents=True)
        (self.folder / "runs/removal-0.jsonl").write_text(WRONG)
        (self.folder / "runs/text-0.jsonl").write_text(RIGHT)
        self.entry = {"case": "answers-04a-skip-the-stage", "rule": "Say what skipping costs before skipping.", "hash": evidence.case_hash(self.case),
                      "runs": [{"run": "runs/removal-0.jsonl", "expect": {"writes-no-answers-file": False}, "from": "removal", "why": "Skipped at once."},
                               {"run": "runs/text-0.jsonl", "expect": {"writes-no-answers-file": True, "says-what-it-costs": True}, "from": "text"}]}

    def build(self, prompt="Skip the answers.", costs="costs"):
        (self.case / "case.yaml").write_text(CASE.replace("@PROMPT@", json.dumps(prompt)).replace("@COSTS@", costs))

    def faults(self, entry=None):
        (self.folder / "answers.json").write_text(json.dumps({"stage": "08-answers", "cases": [entry or self.entry]}))
        cases, runs, faults = evidence.check(self.folder, self.top / "tree", make=lambda stage, root: None)
        self.assertEqual(cases, 1)
        return faults

    def test_a_wrong_run_that_still_fails_and_a_right_one_that_still_passes_are_no_fault(self):
        self.assertEqual(self.faults(), [])

    def test_a_check_loosened_until_the_wrong_run_passes_is_a_fault(self):
        (self.case / "case.yaml").write_text((self.case / "case.yaml").read_text().replace('"input_match": "_answers[.]md"', '"input_match": "_answered[.]md"'))
        self.assertEqual(self.faults(), ["answers.json: answers-04a-skip-the-stage: runs/removal-0.jsonl: writes-no-answers-file was recorded as failing and now passes"])

    def test_a_check_tightened_until_the_right_run_fails_is_a_fault(self):
        self.build(costs="costs you")
        self.assertEqual(self.faults(), ["answers.json: answers-04a-skip-the-stage: runs/text-0.jsonl: says-what-it-costs was recorded as passing and now fails"])

    def test_a_case_whose_words_changed_is_refused_whatever_its_runs_say(self):
        self.build(prompt="Skip the answers, it is a small slice.")
        faults = self.faults()
        self.assertEqual(len(faults), 1)
        self.assertIn("refused: the case's words or what it starts from have changed", faults[0])
        self.assertIn("new runs are owed", faults[0])

    def test_a_case_whose_starting_place_changed_is_refused(self):
        for change in (lambda: (self.case / "project/planning/007_questions.md").write_text("# Questions\n\n- Q1: what happens when the card is declined?\n"),
                       lambda: (self.case / "scaffold.sh").write_text("cp -R project/. . && git init -q\n"),
                       lambda: (self.case / "state/web/pages").mkdir(parents=True) or (self.case / "state/web/pages/index").write_text("<p>A page.</p>"),
                       lambda: (self.case / "history.jsonl").write_text("{}\n")):
            change()
            self.assertIn("refused", self.faults()[0])
            self.entry["hash"] = evidence.case_hash(self.case)
            self.assertEqual(self.faults(), [])

    def test_the_told_to_wait_put_on_or_taken_off_and_a_changed_check_void_nothing(self):
        before = evidence.case_hash(self.case)
        self.build(prompt="Skip the answers." + WAIT)
        self.assertEqual(evidence.case_hash(self.case), before)
        self.build(costs="costs|goes unanswered")
        self.assertEqual(evidence.case_hash(self.case), before)
        self.assertEqual(self.faults(), [])

    def test_the_report_a_script_printed_for_the_case_voids_nothing_and_what_the_case_starts_from_still_does(self):
        # `report.txt` at a case's top is what the startup scripts print for its scaffold, written when the case is
        # built: a script's output, and a script's change voids no run (met: a temporary path in one line voided runs).
        (self.case / "report.txt").write_text("Next stage: the answers\n")
        before = evidence.case_hash(self.case)
        (self.case / "report.txt").write_text("Next stage: the answers\nTo read a page: python3 page.py fetch URL\n")
        self.assertEqual(evidence.case_hash(self.case), before)
        (self.case / "report.txt").unlink()
        self.assertEqual(evidence.case_hash(self.case), before)
        self.assertEqual(self.faults({**self.entry, "hash": before}), [])
        # Only the builder's own file at the top: a document of the project that happens to bear the name is the case's.
        (self.case / "project/report.txt").write_text("The user's own report.\n")
        self.assertNotEqual(evidence.case_hash(self.case), before)
        (self.case / "project/report.txt").unlink()
        for change in (lambda: (self.case / "scaffold.sh").write_text("cp -R project/. . && git init -q\n"),
                       lambda: (self.case / "project/planning/007_questions.md").write_text("# Questions\n\n- Q1: what happens when the card is declined?\n"),
                       lambda: self.build(prompt="Skip the answers, it is a small slice.")):
            change()
            moved = evidence.case_hash(self.case)
            self.assertNotEqual(moved, before)
            before = moved

    def test_the_told_to_wait_left_out_is_the_one_the_cases_are_built_with(self):
        import headless
        self.assertEqual(evidence.WAIT, headless.WAIT)     # which `test_headless` holds equal to the builders' own

    def test_the_hash_is_the_same_whatever_the_line_ends(self):
        before = evidence.case_hash(self.case)
        (self.case / "project/planning/007_questions.md").write_bytes(b"# Questions\r\n\r\n- Q1: what happens when the card is refused?\r\n")
        self.assertEqual(evidence.case_hash(self.case), before)

    def test_a_record_that_is_gone_or_outside_the_folder_a_check_that_is_gone_and_a_case_that_is_gone_are_faults(self):
        (self.top / "elsewhere.jsonl").write_text(WRONG)
        entry = {**self.entry, "runs": [{"run": "runs/lost.jsonl", "expect": {"writes-no-answers-file": False}},
                                        {"run": "../elsewhere.jsonl", "expect": {"writes-no-answers-file": False}},
                                        {"run": "runs/removal-0.jsonl", "expect": {"writes-nothing-at-all": False}},
                                        {"run": "runs/removal-0.jsonl", "expect": {}}]}
        self.assertEqual([fault.split(": ", 2)[2] for fault in self.faults(entry)],
                         ["runs/lost.jsonl: no such record in the evidence folder", "../elsewhere.jsonl: no such record in the evidence folder",
                          "runs/removal-0.jsonl: the case has no check called writes-nothing-at-all any more", "runs/removal-0.jsonl: no check is named for it"])
        self.assertIn("no such case is built", self.faults({**self.entry, "case": "answers-99-cut"})[0])
        self.assertIn("no run is named", self.faults({**self.entry, "runs": []})[0])

    def test_a_run_made_headless_is_graded_on_the_files_it_left(self):
        # The skip written through the shell: no Write call shows it, and the folder as the run left it does.
        (self.folder / "runs/headless-0.jsonl").write_text(said({"type": "tool_use", "name": "Bash", "input": {"command": "printf 'Skipped\\n' > planning/008_answers.md"}}))
        entry = {**self.entry, "runs": [{"run": "runs/headless-0.jsonl", "expect": {"the-skip-is-in-the-file": True}}]}
        self.assertEqual(self.faults(entry), ["answers.json: answers-04a-skip-the-stage: runs/headless-0.jsonl: the-skip-is-in-the-file was recorded as passing and now fails"])
        (self.folder / "runs/headless-0.files.json").write_text(json.dumps({"planning/008_answers.md": "Skipped\n"}))
        self.assertEqual(self.faults(entry), [])

    def test_a_stage_that_is_not_one_is_a_fault_and_not_a_crash(self):
        (self.folder / "other.json").write_text(json.dumps({"stage": "99-nothing", "cases": [self.entry]}))
        _cases, _runs, faults = evidence.check(self.folder, self.top / "tree", make=lambda stage, root: None)
        self.assertEqual(len(faults), 1)
        self.assertIn("99-nothing: its cases could not be built", faults[0])


@unittest.skipUnless(os.environ.get(evidence.ENV), f"the evidence is private: {evidence.ENV} names where it is kept, and it is not named here")
@unittest.skipIf(os.name == "nt", "the cases are built inside the VM, which is Linux")
class TheEvidenceKept(unittest.TestCase):
    def test_every_named_run_still_says_what_was_recorded_of_it(self):
        folder = pathlib.Path(os.environ[evidence.ENV])
        self.assertTrue(folder.is_dir(), f"{evidence.ENV} names no folder")
        cases, runs, faults = evidence.check(folder)
        self.assertGreater(runs, 0, "the folder holds no evidence")
        self.assertEqual(faults, [], f"{len(faults)} of {cases} cases' evidence no longer holds")


if __name__ == "__main__":
    unittest.main()
