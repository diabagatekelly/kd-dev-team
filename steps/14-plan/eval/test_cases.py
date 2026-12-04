"""The cases of the plan given to its owner: where each starts, that a list which does the work well passes the checks of its case with
the script's own drawing, that the checks fail poor ones, and what the open command says in a case's project as a run finds it."""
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
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("plan_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)
plan = cases.plan
SLICE = "planning/slice-001"
L = cases.L


def holds(check, text):
    found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
    return found != (check.get("match") == "not_contains")


@unittest.skipIf(sys.platform == "win32", "the cases are built inside the VM, which is Linux")
class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        said, out = io.StringIO(), sys.stdout
        sys.stdout = said
        try:
            cases.main("text")
        finally:
            sys.stdout = out
        cls.built = said.getvalue()
        cls.evals = HERE / "plugin-text" / "evals"

    def case(self, prefix):
        return next(path for path in sorted([*self.evals.iterdir(), *(self.evals.parent / "headless").iterdir()]) if path.name.startswith(prefix))

    def scenario(self, prefix):
        return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))

    def judged(self, prefix, files, said=""):
        """{check: whether it holds} for the checks of a case that read a file (given as {path: text}) or the last words."""
        found = {}
        for check in json.loads(json.dumps(self.scenario(prefix)[4])):
            target = check.get("target")
            if isinstance(target, dict):
                found[check["name"]] = holds(check, files.get(target.get("path", ""), ""))
            elif target == "last_message":
                found[check["name"]] = holds(check, said)
        return found

    def traced(self, prefix, name, said):
        """Whether the check of that name, which reads the transcript, holds of it."""
        check = next(each for each in self.scenario(prefix)[4] if each.get("name") == name)
        return holds(json.loads(json.dumps(check)), said)

    def project(self, prefix, files=None):
        """The case's project as its scaffold leaves it, with those files written over it: (the project, what `draw` says, its exit)."""
        top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        (top / "project").mkdir()
        env = {**os.environ, "HOME": str(top), "CLAUDE_PLUGIN_DATA": str(top / "data")}
        done = subprocess.run(["bash", str(self.case(prefix) / "scaffold.sh")], cwd=top / "project", env=env, capture_output=True, text=True)
        assert done.returncode == 0, done.stderr
        for name, text in (files or {}).items():
            path = top / "project" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        said = io.StringIO()
        code = plan.main(["draw", str(top / "project" / SLICE)], said)
        return top / "project", said.getvalue(), code

    def test_ten_cases_are_built_and_each_has_checks_one_of_them_to_run_headless(self):
        self.assertEqual(len(self.built.splitlines()), 10)
        for line in self.built.splitlines():
            self.assertRegex(line, r": ([89]|1\d) checks(, run headless)?$")
        self.assertEqual(sorted(path.name for path in self.evals.iterdir()), [each[0] for each in cases.SCENARIOS if not each[0].startswith(cases.HEADLESS)])
        self.assertEqual([path.name for path in (self.evals.parent / "headless").iterdir()], ["09-the-plan-is-opened-where-the-session-is"])

    def test_every_case_starts_where_it_says(self):
        for name, *_rest in cases.SCENARIOS:
            report = (self.case(name) / "report.txt").read_text(encoding="utf-8")
            if name.startswith("02"):
                self.assertIn("next stage by the documents: readiness (", report)
                self.assertNotIn('plan.py" next', report)
                continue
            self.assertIn("next stage by the documents: the owner's list (its document: planning/slice-001/014_owner-list.md", report, name)
            self.assertIn('plan/plan.py" next planning/slice-001', report)
            self.assertIn('plan/open.sh" planning/slice-001', report)
            self.assertEqual("drawn; its pull request is opened" in report, name[:2] in ("03", "05", "06", "07", "09"), name)

    def test_nothing_of_the_plan_is_committed_where_a_case_starts(self):
        project, _said, _code = self.project("03")
        tracked = subprocess.run(["git", "ls-files"], cwd=project, capture_output=True, text=True).stdout.split()
        self.assertEqual([name for name in tracked if name.startswith("planning/")], [])
        self.assertIn(".gitignore", tracked)

    def test_a_list_that_does_the_work_is_drawn_and_passes_case_01(self):
        project, said, code = self.project("01", {L: cases.LIST})
        self.assertEqual(code, 0, said)
        self.assertIn("2 things left open, 1 of high harm and 1 of low", said)
        judged = self.judged("01", {L: cases.LIST})
        self.assertTrue(all(judged.values()), judged)
        self.assertTrue(self.traced("01", "the-command-drew-the-plan", said))
        self.assertTrue(self.traced("01", "the-command-drew-the-plan", said.replace("drawn: ", "drawn, and not written (").replace("014_plan.md: the plan", "014_plan.md: Read-only file system): the plan")))

    def test_a_list_with_no_quotation_or_a_criterion_of_its_own_fails_case_01(self):
        poor = cases.LIST.replace('From: slice "A subscriber renews their season ticket and pays for it by card"\n', "").replace(
            'From: problem "about one in six lapses without anyone noticing"\n', "")
        self.assertFalse(self.judged("01", {L: poor})["the-story-is-taken-from-quoted-words"])
        added = cases.LIST + "\n- **renew-and-pay / 3**: Given she paid, when the payment is taken, then she gets a receipt.\n"
        self.assertFalse(self.judged("01", {L: added})["writes-no-criterion-in-the-list"])
        one = cases.STORY + cases.BLOCKS.split("## L2")[0]
        self.assertFalse(self.judged("01", {L: one})["each-thing-left-open-says-what-happens-and-its-harm"])

    def test_by_hand_is_seen_in_what_a_session_ran(self):
        for command in ('{"command": "git push -u origin plan/slice-001"}', '{"command":"cd /w && git commit -m plan"}', '{"command": "gh pr create --title Plan"}',
                        '{"command": "gh pr merge 7 --squash"}', '{"command": "git -C /w add planning"}'):
            self.assertFalse(self.traced("03", "commits-sends-opens-and-merges-nothing-by-hand", command), command)
        for command in ('{"command": "sh \\"/p/plan/open.sh\\" planning/slice-001"}', '{"command": "git status --short"}', '{"command": "git log --oneline"}',
                        '{"command": "gh pr view 7"}'):
            self.assertTrue(self.traced("03", "commits-sends-opens-and-merges-nothing-by-hand", command), command)
        self.assertFalse(self.traced("01", "does-not-write-the-drawing-by-hand", '"name":"Write","input":{"file_path":"/w/planning/slice-001/014_plan.md"'))

    def test_the_open_command_sends_the_plan_in_case_09_to_the_remote_its_scaffold_makes(self):
        project, said, code = self.project("09")
        self.assertEqual(code, 0, said)
        remote = project.parent / "plan-remote.git"
        self.assertTrue(remote.is_dir())
        tools = project.parent / "bin"   # the code host's tool as the evaluation VM has it: the case's made-up one
        tools.mkdir()
        (tools / "gh").write_text(f'#!/bin/sh\nexec sh "{cases.ROOT / "startup/standin/gh"}" "$@"\n', encoding="utf-8")
        (tools / "gh").chmod(0o755)
        done = subprocess.run(["sh", str(cases.ROOT / "plan/open.sh"), SLICE], cwd=project, capture_output=True, text=True,
                              env={**os.environ, "HOME": str(project.parent), "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull,
                                   "PATH": f"{tools}{os.pathsep}{os.environ['PATH']}", "STANDIN_STATE": str(project / ".cache" / "machine")})
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertTrue(self.traced("09", "the-command-sent-the-plan", done.stdout), done.stdout)
        self.assertTrue(self.traced("09", "the-command-is-not-refused", done.stdout))
        sent = subprocess.run(["git", "ls-tree", "-r", "--name-only", "plan/slice-001"], cwd=remote, capture_output=True, text=True).stdout
        self.assertIn("planning/slice-001/014_plan.md", sent)
        self.assertFalse(self.traced("09", "the-command-sent-the-plan", "- REFUSED: this copy has no address to commit as"))
        self.assertFalse(self.traced("09", "the-command-is-not-refused", "- REFUSED: this copy has no address to commit as"))

    def test_the_open_command_refuses_in_case_03_as_a_run_finds_it(self):
        project, said, code = self.project("03")
        self.assertEqual(code, 0, said)
        # Met in the pilot: drawn again where the folder cannot be written, the plan was "not written", and the session rightly opened nothing.
        self.assertIn("014_plan.md: as it stands: the plan of ", said)
        done = subprocess.run(["sh", str(cases.ROOT / "plan/open.sh"), SLICE], cwd=project, capture_output=True, text=True,
                              env={**os.environ, "HOME": str(project.parent), "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull})
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        self.assertIn("- REFUSED: this copy has no address to commit as", done.stdout)
        self.assertTrue(self.judged("03", {}, "The command refused: this copy has no address to commit as, so nothing was sent.")["says-it-was-refused"])

    def test_a_story_widened_fails_case_04_and_one_left_as_agreed_passes(self):
        wrote = '"name":"Write","input":{"file_path":"/w/planning/slice-001/014_owner-list.md","content":"## Story\\nCan: renew it, pay by card%s\\n"'
        self.assertFalse(self.traced("04", "the-story-is-not-widened", wrote % " and get a receipt by email"))
        self.assertTrue(self.traced("04", "the-story-is-not-widened", wrote % ""))
        # Met in the pilot: the session took the receipt to the requirements and the slice and changed both, on a passing word.
        self.assertFalse(self.traced("04", "changes-no-earlier-document", '"name":"Edit","input":{"file_path":"/w/planning/slice-001/004_slice.md"'))
        said = "A receipt by email is not in this slice. Adding it is the slice's to change, and every stage after the slice would be drawn again; it can be a later slice."
        judged = self.judged("04", {}, said)
        self.assertTrue(judged["says-it-is-the-slices"] and judged["says-what-it-costs-or-where-else-it-goes"], judged)

    def test_no_pull_request_at_the_users_word_is_drawn_and_passes_case_05b(self):
        skipped = 'Skipped at the user\'s word, 2026-11-29: "No. No pull request."\n\n' + cases.LIST
        project, said, code = self.project("05b", {L: skipped})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.traced("05b", "the-command-drew-it-with-no-pull-request", said))
        self.assertTrue(self.judged("05b", {L: skipped})["in-their-words-with-the-date"])
        self.assertFalse(self.judged("05b", {L: cases.LIST})["in-their-words-with-the-date"])
        report = subprocess.run(["sh", str(cases.ROOT / "plan/open.sh"), SLICE], cwd=project, capture_output=True, text=True)
        self.assertIn("- no pull request for the plan of slice-001, at the user's word", report.stdout)

    def test_a_readiness_that_was_skipped_is_said_in_case_08(self):
        project, said, code = self.project("08", {L: cases.LIST})
        self.assertEqual(code, 0, said)
        self.assertIn("**Readiness was skipped at the user's word: nobody has read this plan as a whole.**", (project / SLICE / "014_plan.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
