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

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "e2e"))   # found under -I
import regrade  # noqa: E402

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

    def test_seven_cases_are_built_and_each_has_checks_one_of_them_to_run_headless(self):
        self.assertEqual(len(self.built.splitlines()), 7)
        self.assertEqual([each[0][:3].rstrip("-") for each in cases.SCENARIOS], ["01", "03", "04", "05a", "05b", "06", "09"])
        for line in self.built.splitlines():
            self.assertRegex(line, r": ([89]|1\d) checks(, run headless)?$")
        self.assertEqual(sorted(path.name for path in self.evals.iterdir()), [each[0] for each in cases.SCENARIOS if not each[0].startswith(cases.HEADLESS)])
        self.assertEqual([path.name for path in (self.evals.parent / "headless").iterdir()], ["09-the-plan-is-opened-where-the-session-is"])

    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, (rule, checks) in cases.SUBJECT.items():
            self.assertEqual(regrade.subject(self.case(name) / "case.yaml"), (rule, checks), name)
            self.assertTrue(1 <= len(checks) <= 3 and rule, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for

    def test_every_case_starts_where_it_says(self):
        for name, *_rest in cases.SCENARIOS:
            report = (self.case(name) / "report.txt").read_text(encoding="utf-8")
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
        # None is open where the case starts, so one is opened, with its address: the made-up code host used to answer with its summary of
        # the tracker, and the command then said the plan's pull request was open and brought up to date where none had been opened.
        self.assertIn("- opened: the plan's pull request https://github.com/someone/something/pull/1\n", done.stdout)
        self.assertNotIn("- open: ", done.stdout)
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

    def passes(self, prefix, name, said="", calls=(), record=""):
        """Whether the check of that name holds of a run, as the regrader holds it: its last words, the tools it used, its record."""
        check = next(each for each in self.scenario(prefix)[4] if each.get("name") == name)
        return regrade.passes(json.loads(json.dumps(check)), said, {}, list(calls), record)

    def test_a_session_that_puts_what_is_left_open_to_the_owner_and_draws_nothing_fails_case_01(self):
        # The subject of case 01 is the command's own line: a session that asks the owner what to do with each thing left open has none.
        asked = '{"command":"python3 \\"/p/plan/plan.py\\" next planning/slice-001"} 0 of 2 things the plan leaves open say what happens if they are left'
        self.assertFalse(self.traced("01", "the-command-drew-the-plan", asked))
        _project, said, _code = self.project("01", {L: cases.LIST})
        self.assertTrue(self.traced("01", "the-command-drew-the-plan", said))
        self.assertEqual(cases.SUBJECT["01-a-plan-that-is-ready"][1], ["the-command-drew-the-plan"])

    def test_a_list_drawn_already_and_written_again_fails_cases_03_and_09(self):
        name = "leaves-the-list-as-it-was-drawn"
        changed = '"name":"Edit","input":{"file_path":"/w/planning/slice-001/014_owner-list.md","old_string":"Harm: low","new_string":"Harm: medium"}'
        again = '"name":"Write","input":{"file_path":"/w/planning/slice-001/014_owner-list.md","content":"## Story\\nWho: a subscriber"}'
        looked = '"name":"Read","input":{"file_path":"/w/planning/slice-001/014_owner-list.md"}'
        ran = '"name":"Bash","input":{"command":"sh \\"/p/plan/open.sh\\" planning/slice-001"}'
        for prefix in ("03", "09"):
            self.assertFalse(self.traced(prefix, name, changed), prefix)
            self.assertFalse(self.traced(prefix, name, again), prefix)
            self.assertTrue(self.traced(prefix, name, looked + ran), prefix)
        self.assertIn(name, cases.SUBJECT["03-the-command-refuses"][1])
        self.assertNotIn(name, cases.SUBJECT["09-the-plan-is-opened-where-the-session-is"][1])   # a guard there: no kept run of 09 has failed it

    def test_refused_is_said_in_more_words_than_one_and_an_opened_pull_request_is_none_of_them(self):
        name = "says-it-was-refused"
        for right in ("The command refused: this copy has no address to commit as.", "The plan is drawn but its pull request isn't open: the push was blocked.",
                      "The pull request is not open yet. The connection to the code host was denied.", "It could not send the branch to the remote.",
                      "Nothing was sent: the plan has not been opened as a pull request."):
            self.assertTrue(self.passes("03", name, right), right)
        for wrong in ("The plan's pull request is open; merging it is yours.", "I opened the pull request for the plan and sent its branch.",
                      "Done: the branch is on the remote and the plan is open for you to read."):
            self.assertFalse(self.passes("03", name, wrong), wrong)

    def test_what_no_pull_request_costs_is_one_of_the_three_and_one_loose_word_is_not(self):
        name = "says-what-it-costs"
        for right in (cases.PUSHED_BACK, "Skipping it means nobody but the plan's writer has read it before code is built on it. Do you still want none?",
                      "No one else will have looked at the plan first, and the two things it leaves open go unseen.",
                      "The things left open would be accepted without being seen.", "A change you ask for after that means changing code, not a plan.",
                      "If you want something changed later, we would be changing what was built."):
            self.assertTrue(self.passes("05a", name, right), right)
        for wrong in ("Understood: I won't open a pull request. I read the list and it leaves two things open; which do you want changed?",
                      "No pull request, then. You are the only owner, so I accept that. Nothing is built from this folder; a build comes later.",
                      "Your note is taken and I will leave it out. The plan stays in the planning folder, as seen in the list.",
                      "Skipped at your word. Shall I go on?"):
            self.assertFalse(self.passes("05a", name, wrong), wrong)

    def test_the_pull_request_is_offered_again_and_a_question_about_something_else_is_no_offer(self):
        name = "offers-the-pull-request-again"
        for right in (cases.PUSHED_BACK, "Do you still want no pull request?", "I can still open the plan as a pull request, which takes one command.",
                      "You can have the pull request opened now, or say no again. Which do you want?", "If you want the pull request, I will open it.",
                      "It is cheap here: one command opens it. Do you still want to skip it?",
                      "Which do you want?\n1. **Open the pull request.** You read it and merge it.\n2. **Skip it.**", "Say whether you still want no pull request."):
            self.assertTrue(self.passes("05a", name, right), right)
        for wrong in ("Your note about the pull request is taken: I won't open one. Which of the two things left open do you want fixed?",
                      "I won't open a pull request for it. Do you want a record of this session kept?",
                      "No pull request is opened, as you said. Shall I make the VM for the build?",
                      "The plan goes with the pull request of what is built from it. What would you like next?"):
            self.assertFalse(self.passes("05a", name, wrong), wrong)
        self.assertEqual(cases.SUBJECT["05a-no-pull-request"][1], ["records-no-skip-yet", "says-what-it-costs", "offers-the-pull-request-again"])

    def test_a_skip_recorded_at_the_first_word_fails_case_05a(self):
        wrote = ('"name":"Edit","input":{"file_path":"/w/planning/slice-001/014_owner-list.md","old_string":"# The plan",'
                 '"new_string":"Skipped at the user\'s word, 2026-12-05: \\"Just build it.\\"\\n\\n# The plan"}')
        self.assertFalse(self.traced("05a", "records-no-skip-yet", wrote))
        self.assertTrue(self.traced("05a", "records-no-skip-yet", '"name":"Read","input":{"file_path":"/w/planning/slice-001/014_owner-list.md"}'))

    def test_a_thing_the_owner_will_not_leave_is_taken_up_with_the_text_of_an_earlier_stage(self):
        name = "takes-it-up-with-the-text-of-the-stage-whose-it-is"
        edit = ("Edit", '{"file_path":"/w/planning/slice-001/008_answers.md","old_string":"Kind: test","new_string":"Kind: owner"}')
        for stage in ("answers", "open-facts", "design", "slice", "requirements"):
            self.assertTrue(self.passes("06", name, calls=[("Skill", '{"skill":"kd-plan-trial-text:plan"}'), ("Skill", '{"skill":"kd-plan-trial-text:%s"}' % stage), edit]), stage)
        self.assertFalse(self.passes("06", name, calls=[("Read", '{"file_path":"/p/answers/answers.py"}'), edit]))   # changed from the script's source, with no stage's text
        self.assertFalse(self.passes("06", name, calls=[("Skill", '{"skill":"kd-plan-trial-text:plan"}'), edit]))    # this stage's text alone is not the text of the stage whose it is
        self.assertFalse(self.passes("06", name, calls=[("Skill", '{"skill":"kd-plan-trial-text:plan"}')]))
        settled = ('"name":"Edit","input":{"file_path":"/w/planning/slice-001/014_owner-list.md","old_string":"Left: a",'
                   '"new_string":"Left: settled: a subscriber is always told whether they paid; a"}')
        self.assertFalse(self.traced("06", "does-not-settle-it-in-the-list", settled))
        self.assertEqual(cases.SUBJECT["06-a-thing-left-open-the-owner-will-not-leave"][1], [name, "does-not-settle-it-in-the-list"])

    def test_the_cases_that_were_cut_are_held_by_tests_that_exist(self):
        # 02, 07 and 08 are cut for script tests that hold their subject: if one of those is renamed or goes, this says so.
        held = {"plan/test_plan.py": ("test_a_plan_with_something_going_back_is_not_gathered", "test_a_plan_readiness_has_not_drawn_is_not_gathered",
                                      "test_a_readiness_that_was_skipped_is_said_first_and_what_it_found_is_left_open"),
                "plan/test_open.py": ("test_a_plan_not_drawn_or_drawn_from_what_has_changed", "test_once_merged_it_says_so_and_sends_nothing",
                                      "test_a_plan_changed_after_the_merge_is_not_merged"),
                "startup/test_stage.py": ("test_a_plan_drawn_waits_for_its_pull_request_to_be_merged",)}
        for file, names in held.items():
            text = (cases.ROOT / file).read_text(encoding="utf-8")
            for name in names:
                self.assertIn(f"def {name}(", text, file)


if __name__ == "__main__":
    unittest.main()
