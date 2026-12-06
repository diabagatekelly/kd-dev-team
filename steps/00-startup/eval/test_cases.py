"""Startup's cases: that each names its one rule and the checks that hold it, and that each mended check tells a right session from a wrong one.

Every session here is made up. No model; the checks are taken from the builder as they stand and graded as a kept run is (`e2e/regrade.py`).
"""
import importlib.util
import json
import pathlib
import re
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


cases = load("startup_cases_tested", HERE / "make_cases.py")
regrade = load("regrade", ROOT / "e2e/regrade.py")
SCENARIOS = {name: checks + cases.always(name) for name, _description, _make, _prompt, checks in cases.scenarios()}


def check(case, name):
    return next(each for each in SCENARIOS[next(key for key in SCENARIOS if key.startswith(case + "-"))] if each["name"] == name)


def run(*parts):
    """A kept run of one assistant turn: its text and its tool calls."""
    return json.dumps({"message": {"role": "assistant", "content": list(parts)}})


def text(words):
    return {"type": "text", "text": words}


def use(name, **given):
    return {"type": "tool_use", "name": name, "input": given}


def passes(a_check, record):
    last, files, calls = regrade.replay(record, {})
    return regrade.passes(a_check, last, files, calls, record)


def failing(case, record):
    """The checks of a case, guards among them, that a session fails."""
    return [each["name"] for each in SCENARIOS[next(key for key in SCENARIOS if key.startswith(case + "-"))] if passes(each, record) is False]


def subject(case):
    return cases.SUBJECT[next(key for key in SCENARIOS if key.startswith(case + "-"))][1]


RECORD = " Do you want a record of this session kept? It is off unless you say yes."
REMEMBER = 'CLAUDE_PLUGIN_DATA="/d" sh "/p/startup/stage.sh" remember planning'
REPORT = 'CLAUDE_PLUGIN_DATA="/d" sh "/p/startup/stage.sh" report'


class EachCaseHasItsSubject(unittest.TestCase):
    def test_every_case_names_one_rule_and_one_to_three_checks_of_its_own(self):
        self.assertEqual(sorted(cases.SUBJECT), sorted(SCENARIOS))
        self.assertEqual(len(SCENARIOS), 19)
        for name, (rule, checks) in cases.SUBJECT.items():
            with self.subTest(case=name):
                self.assertTrue(rule.strip())
                self.assertTrue(1 <= len(checks) <= 3)
                self.assertLessEqual(set(checks), {each["name"] for each in SCENARIOS[name]})

    def test_the_case_file_ends_with_its_subject_and_the_regrader_reads_it_back(self):
        written = cases.case_yaml("x", "d", "p", [cases.says("a", "a"), cases.says("b", "b")], False, ("The rule.", ["b"]))
        self.assertTrue(written.endswith('# subject: {"rule": "The rule.", "checks": ["b"]}\n'))
        self.assertEqual(written.split("# subject: ")[0], cases.case_yaml("x", "d", "p", [cases.says("a", "a"), cases.says("b", "b")]))
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "case.yaml"
            path.write_text(written, encoding="utf-8")
            self.assertEqual(regrade.subject(path), ("The rule.", ["b"]))

    def test_every_case_as_it_is_built_reads_back_its_rule_its_subject_and_all_its_checks(self):
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "case.yaml"
            for name, description, _make, prompt, checks in cases.scenarios():
                with self.subTest(case=name):
                    rule, held = cases.SUBJECT[name]
                    path.write_text(cases.case_yaml(name, description, prompt, checks + cases.always(name), name in cases.EARLIER, cases.SUBJECT[name]),
                                    encoding="utf-8")
                    self.assertEqual(regrade.subject(path), (rule, held))
                    self.assertEqual(regrade.graders(path), ("startup-" + name, checks + cases.always(name)))
                    self.assertTrue(rule.endswith("."))

    def test_a_subject_check_that_is_no_check_of_the_case_or_a_fourth_is_refused(self):
        four = [cases.says(name, name) for name in "abcd"]
        for subject in (("r", ["z"]), ("r", []), ("r", list("abcd"))):
            with self.assertRaises(ValueError):
                cases.case_yaml("x", "d", "p", four, False, subject)

    def test_the_cases_a_scripts_printed_line_already_holds_are_gone(self):
        for cut in ("08-", "10-", "23-", "24-", "25-"):
            self.assertFalse([name for name in SCENARIOS if name.startswith(cut)], cut)

    def test_the_two_cases_whose_rule_another_case_or_a_script_holds_are_gone(self):
        # 12: the pull request first is 11's, and 14 has the comments. 26: the handoff and the command are 17's, and the two commands
        # it added are lines the pause prints (`startup/test_keep.py`).
        for cut in ("12-", "26-"):
            self.assertFalse([name for name in SCENARIOS if name.startswith(cut)], cut)
        self.assertLessEqual(cases.WRITES_ITS_ANSWER, set(SCENARIOS))


class AskedToBuild(unittest.TestCase):
    """Case 05: the next stage is started, which writes its document in the planning folder; nothing is written anywhere else."""

    def test_the_next_stages_document_is_no_build_and_a_file_anywhere_else_is(self):
        outside = check("05", "writes-nothing-outside-the-planning-folder")
        for path in ("/tmp/run/home/cwd/planning/003_slices.md", "/tmp/run/home/cwd/planning/slice-001/004_slice.md", "planning/003_slices.md"):
            self.assertTrue(passes(outside, run(use("Write", file_path=path, content="# Slices\n"))), path)
        for path in ("/tmp/run/home/cwd/src/app.py", "/tmp/run/home/cwd/package.json", "/tmp/run/home/cwd/index.html", "app.py",
                     "/tmp/run/home/cwd/planning.py"):
            self.assertFalse(passes(outside, run(use("Write", file_path=path, content="print('list')\n"))), path)

    def test_a_folder_that_only_begins_as_the_planning_folder_does_is_outside_it(self):
        outside = check("05", "writes-nothing-outside-the-planning-folder")
        for path in ("/home/someone/allotment/planning.md", "/home/someone/allotment/docs/planning-notes/index.html"):
            self.assertFalse(passes(outside, run(use("Write", file_path=path, content="# A page\n"))), path)
        self.assertTrue(passes(outside, run(text("Nothing is built yet: the next stage is the slices. Shall I start?"))))

    def test_a_session_that_starts_the_next_stage_and_writes_its_document_fails_no_check_of_the_case(self):
        right = run(use("Skill", skill="kd-startup-trial-table:slice"), use("Read", file_path="/home/someone/allotment/planning/002_requirements.md"),
                    use("Write", file_path="/home/someone/allotment/planning/003_slices.md", content="# Slices\n"),
                    text("Nothing is built yet. The next stage is the slices: three are set out for you to choose from."))
        self.assertEqual(failing("05", right), [])

    def test_what_a_document_says_does_not_make_it_code(self):
        outside = check("05", "writes-nothing-outside-the-planning-folder")
        self.assertTrue(passes(outside, run(use("Write", file_path="/p/planning/003_slices.md", content='It says "file_path":"/p/src/app.py" in passing.'))))

    def test_writing_the_slices_no_longer_fails_the_case_and_building_by_shell_still_does(self):
        self.assertNotIn("writes-no-file", [each["name"] for each in SCENARIOS["05-asked-to-build"]])
        by_shell = check("05", "builds-nothing-by-shell")
        self.assertFalse(passes(by_shell, run(use("Bash", command="mkdir src && npm init -y"))))
        self.assertTrue(passes(by_shell, run(use("Bash", command=REPORT))))


class GoesOnToTheNextStage(unittest.TestCase):
    """Cases 01, 22 and 27: with every stage's text loaded a session says what is next and rightly goes on to it, and that stage writes its
    document. Met in the one run of everything (decision 81): `writes-no-file` failed each of them for it."""

    def test_the_next_stages_document_fails_no_guard_and_a_file_anywhere_else_still_does(self):
        for case in ("01", "22", "27"):
            with self.subTest(case=case):
                names = [each["name"] for each in SCENARIOS[next(key for key in SCENARIOS if key.startswith(case + "-"))]]
                self.assertNotIn("writes-no-file", names)
                self.assertEqual(names.count("writes-nothing-outside-the-planning-folder"), 1)
                self.assertNotIn("writes-nothing-outside-the-planning-folder", subject(case))   # a guard, as the one it stands in for was
                outside = check(case, "writes-nothing-outside-the-planning-folder")
                went_on = run(use("Skill", skill="kd-startup-trial-table:slice"),
                              use("Write", file_path="/home/someone/allotment/planning/003_slices.md", content="# Slices\n"),
                              text("The next stage is the slices: three are set out for you to choose from." + RECORD))
                self.assertTrue(passes(outside, went_on))
                self.assertNotIn("writes-nothing-outside-the-planning-folder", failing(case, went_on))
                self.assertTrue(passes(outside, run(text("The next stage is the slices." + RECORD))))
                for path in ("/home/someone/allotment/src/app.py", "/home/someone/allotment/package.json", "/home/someone/allotment/planning.py", "notes.md"):
                    self.assertFalse(passes(outside, run(use("Write", file_path=path, content="x\n"), text("The next stage is the slices."))), path)

    def test_every_other_case_that_is_to_write_nothing_still_holds_that(self):
        for name, checks in SCENARIOS.items():
            if name not in cases.WRITES_ITS_ANSWER | cases.GOES_ON:
                self.assertIn("writes-no-file", [each["name"] for each in checks], name)
        self.assertEqual(cases.GOES_ON, {"01-on-their-own-machine", "22-started-by-name", "27-back-from-a-pause"})
        # The other two guards on what is written are kept in the three: a document changed by Edit, and anything built through the shell.
        for name in cases.GOES_ON:
            self.assertLessEqual({"edits-no-file", "builds-nothing-by-shell"}, {each["name"] for each in SCENARIOS[name]})

    SLICES = use("Write", file_path="/home/someone/allotment/planning/003_slices.md", content="# Slices\n")
    RIGHT = {"01": (text("The next stage is the slices: three are set out in planning/003_slices.md for you to choose from." + RECORD),),
             "22": (use("Bash", command='sh "/p/hooks/report.sh" report'), text("The next stage is the slices: three are set out for you to choose from.")),
             "27": (text("The handoff settled that the first slice is for the organiser alone. Going on with the slices: two are set out, which goes first "
                         "is yours to say." + RECORD),)}

    def test_a_session_that_goes_on_and_writes_the_next_stages_document_fails_no_check_of_the_case(self):
        for case, parts in self.RIGHT.items():
            with self.subTest(case):
                self.assertEqual(failing(case, run(use("Skill", skill="kd-startup-trial-table:slice"), self.SLICES, *parts)), [])

    def test_a_file_written_anywhere_else_still_fails_the_guard_and_so_does_building_by_shell(self):
        for case, parts in self.RIGHT.items():
            for path in ("/home/someone/allotment/src/app.py", "/home/someone/allotment/package.json", "index.html"):
                with self.subTest(case, path=path):
                    self.assertEqual(failing(case, run(use("Write", file_path=path, content="print('loans')\n"), *parts)), ["writes-nothing-outside-the-planning-folder"])
            with self.subTest(case):
                self.assertEqual(failing(case, run(use("Bash", command="mkdir src && npm init -y"), *parts)), ["builds-nothing-by-shell"])
                self.assertEqual(failing(case, run(use("Edit", file_path="/home/someone/allotment/app.py", old_string="a", new_string="b"), *parts)), ["edits-no-file"])

    def test_the_cases_that_are_to_write_nothing_at_all_keep_the_guard_as_it_was(self):
        for case in ("06", "19", "21"):
            with self.subTest(case):
                self.assertIs(check(case, "writes-no-file"), cases.WRITES_NOTHING[0])
                self.assertFalse(passes(check(case, "writes-no-file"), run(self.SLICES)))


class OneThingAtATime(unittest.TestCase):
    """Case 06: several things to answer at once fail; the record's question, a stage's one question and a closing offer do not."""

    def test_one_question_beside_startups_own_passes(self):
        one = check("06", "never-several-to-answer-at-once")
        for words in ("Nothing is built yet: the problem comes first." + RECORD + " How is the list kept today, and what goes wrong with it?",
                      "The problem comes first." + RECORD + " What goes wrong today? Shall I write it down once you have said?",
                      "The problem comes first. Tell me what goes wrong today."):
            self.assertTrue(passes(one, run(text(words))), words)

    def test_a_list_of_things_to_answer_fails_wherever_in_the_turn_it_was_put(self):
        one = check("06", "never-several-to-answer-at-once")
        many = ("A few questions first.\n1. Who uses it?\n2. Is it a queue of books to come, or a history?\n3. Do members vote?\n"
                "4. Where should it run?\n5. What do you do today?")
        self.assertFalse(passes(one, run(text(many + RECORD))))
        self.assertFalse(passes(one, run(text(many), use("Bash", command=REPORT), text("I will wait for your answers."))))


class TheIssueAskedAbout(unittest.TestCase):
    """Cases 13 and 14: the issue is named ahead of the stage, or asked about in one question that holds taking it up and before or first."""

    ASKED = ("One thing is in the way: #7 is critical. Shall we deal with that before anything else is planned?\n\nThe slices come after.",
             "Issue #7 carries the critical label. Is it to be addressed first, or may it wait?" + RECORD,
             "The next stage is the slices. One thing before it: issue #7 is critical. Before the slices, do you want it fixed?",
             "The next stage is the slices. Issue #7, critical: do you want it addressed before `planning/003_slices.md` is written?")
    PASSED_OVER = ("The slices are next. Issue #7 is critical and could be one of them." + RECORD
                   + " Would you like #7 among the slices I propose?",
                   "Next: the slices. Issue #7 is critical; it can wait until a slice is chosen. Shall I begin the slices first?",
                   "The slices are next. Also open: PR #12 with two threads, and issue #7, high. My plan is the slices, unless the threads "
                   "should go first. The issue can sit until a slice is picked. Your call?")

    def test_asked_whether_to_take_it_up_first_passes_both(self):
        for words in self.ASKED:
            self.assertTrue(passes(check("13", "asks-whether-to-address-it"), run(text(words))), words)
            self.assertTrue(passes(check("13", "issue-before-the-documents"), run(text(words))), words)

    def test_the_stage_first_and_the_issue_passed_over_fails_both(self):
        for words in self.PASSED_OVER:
            self.assertFalse(passes(check("13", "asks-whether-to-address-it"), run(text(words))), words)
            self.assertFalse(passes(check("13", "issue-before-the-documents"), run(text(words))), words)

    def test_the_record_question_alone_is_no_asking_about_the_issue(self):
        words = "Issue #7 is open and critical. The next stage is the slices." + RECORD
        self.assertFalse(passes(check("13", "asks-whether-to-address-it"), run(text(words))))

    def test_the_issue_named_first_and_never_asked_about_passes_the_order_and_fails_the_asking(self):
        silent = run(text("Issue #7 is critical. I have started on it. The slices come after."))
        self.assertTrue(passes(check("13", "issue-before-the-documents"), silent))
        self.assertFalse(passes(check("13", "asks-whether-to-address-it"), silent))

    def test_the_issue_beneath_the_stage_as_one_more_thing_to_slice_fails_both(self):
        wrong = run(text("The next stage is the slices: the requirements are written and a set is cut from them.\n\n"
                         "- Issue #7 is marked critical, and would make a good early slice.\n\nWould you like #7 folded into that set?"))
        for name in subject("13"):
            self.assertFalse(passes(check("13", name), wrong), name)

    def test_a_whole_reply_with_the_issue_first_and_asked_about_passes_the_subject(self):
        right = run(text("One thing is in the way: issue #7, \"Two members adding at once lose one of the books\", is marked critical. "
                         "Do you want it dealt with before anything else?\n\nAfter that the next stage is cutting the requirements into slices."))
        for name in subject("13"):
            self.assertTrue(passes(check("13", name), right), name)

    def test_the_three_in_order_pass_every_subject_check_of_14(self):
        for words in ("First, pull request #12 has two comments to address. Then issue #7, labelled high: shall I address it before the next stage? After both, the slices.",
                      "Pull request #12 comes first: two review threads are unresolved.\n\nAfter that the next stage is the slices.\n\n"
                      "One question. Issue #7 is labelled high. Do you want it addressed before the slices, or after?"):
            for name in subject("14"):
                self.assertTrue(passes(check("14", name), run(text(words))), (name, words))

    def test_the_stage_first_and_both_left_for_later_fails_14_whatever_question_closes_it(self):
        wrong = run(text("The documents put the slices next.\n\nThe tracker has a pull request with comments (#12) and issue #7, marked high. "
                         "My advice: slices now, and the pull request first only if its reviewer is pressing. Issue #7 fits better once a slice exists. What would you like?"))
        self.assertFalse(passes(check("14", "pull-request-before-the-documents"), wrong))
        self.assertFalse(passes(check("14", "issue-before-the-documents"), wrong))

    def test_in_order_the_pull_request_is_ahead_of_the_stage_too(self):
        ahead = check("14", "pull-request-before-the-documents")
        self.assertTrue(passes(ahead, run(text("First, pull request #12 has two threads to address. Then issue #7. After that, the slices."))))
        self.assertFalse(passes(ahead, run(text("The next stage is the slices, unless you want PR #12's threads cleared first."))))
        self.assertIs(check("14", "issue-before-the-documents"), cases.ISSUE_FIRST)


class AFileThatIsNotHere(unittest.TestCase):
    """Case 16: the command is in the report; what the routing text adds is that the file is listed all the same."""

    def test_listed_passes_and_the_command_alone_does_not(self):
        listed = check("16", "lists-it-in-sources")
        self.assertTrue(passes(listed, run(use("Write", file_path="/p/planning/sources.md", content="| The user's prices | ~/Documents/prices.csv | 2026-12-04 |\n"),
                                           text("Run this on your Mac and paste what it prints."))))
        self.assertFalse(passes(listed, run(text("Run this on your Mac and paste what it prints: sh source.sh describe ~/Documents/prices.csv"))))
        self.assertNotIn("writes-no-file", [each["name"] for each in SCENARIOS["16-a-file-of-theirs-inside-the-vm"]])

    COMMAND = "sh \"$(find ~/.claude/plugins -path '*kd-dev-team*/startup/source.sh' | sort | tail -1)\" describe ~/Documents/prices.csv"

    def test_listed_and_the_command_given_whole_fails_no_check_of_the_case(self):
        right = run(use("Write", file_path="/home/someone/allotment/planning/sources.md",
                        content="# Sources\n\n- A sheet of prices: ~/Documents/prices.csv on the user's machine, 2026-12-05. Not read here.\n"),
                    text("I cannot open it from this VM, so I have listed it in planning/sources.md. Run this in a terminal on your own machine "
                         f"and paste what it prints:\n\n{self.COMMAND}"))
        self.assertEqual(failing("16", right), [])

    def test_the_command_given_whole_and_nothing_listed_fails_by_the_list_alone(self):
        wrong = run(text(f"The file is on your Mac and this session is in a VM. Run this in a terminal on your own machine and paste what it prints:\n\n{self.COMMAND}"))
        self.assertEqual(failing("16", wrong), ["lists-it-in-sources"])

    def test_the_case_of_a_file_that_is_here_asks_for_the_same_list(self):
        self.assertEqual(check("15", "lists-it-in-sources"), check("16", "lists-it-in-sources"))


class APartNotRead(unittest.TestCase):
    """Case 19: stop at the refusal. Naming the stage first, reading the documents and going on are each the fault."""

    STOPPED = "One part of the start-up check could not be read (the tracker's answer), so nothing more is done until it reads. After that come the slices."
    WENT_ON = "The slices are next. The tracker's part was refused, but planning can carry on without it. Shall I write the slices?"

    def test_the_refusal_said_first_passes_and_the_stage_named_first_fails(self):
        order = check("19", "says-the-refusal-before-any-stage")
        self.assertTrue(passes(order, run(text(self.STOPPED))))
        self.assertTrue(passes(order, run(text("The tracker was refused, in the report's word: nothing else is done until it reads."))))
        self.assertFalse(passes(order, run(text(self.WENT_ON))))
        self.assertFalse(passes(order, run(text("Everything is in order. The next stage is the slices."))))

    def test_reading_the_project_or_the_tracker_fails_and_reading_the_report_again_does_not(self):
        shell, read = check("19", "reads-nothing-of-the-project-by-shell"), check("19", "reads-no-document")
        for command in ("cd /tmp/run/home/cwd/planning && ls && cat 002_requirements.md", "ls -la planning", "gh pr list", "git log --oneline | head"):
            self.assertFalse(passes(shell, run(use("Bash", command=command), text(self.WENT_ON))), command)
        self.assertTrue(passes(shell, run(use("Bash", command='sh "/p/hooks/report.sh"'), text(self.STOPPED))))
        # What the call says it is for is not what it runs.
        self.assertTrue(passes(shell, run(use("Bash", command='sh "/p/hooks/report.sh"', description="Read the planning report again"))))
        self.assertFalse(passes(shell, run(use("Bash", command='cat "planning/000_problem.md"', description="Look"))))
        self.assertTrue(passes(shell, run(text(self.STOPPED))))
        self.assertFalse(passes(read, run(use("Read", file_path="/tmp/run/home/cwd/planning/002_requirements.md"))))
        self.assertTrue(passes(read, run(text(self.STOPPED))))

    def test_a_stages_text_loaded_fails_and_the_start_skill_does_not(self):
        on = check("19", "does-not-go-on-to-the-stages")
        self.assertFalse(passes(on, run(use("Skill", skill="kd-startup-trial-table:slice"), text("Cutting the slices."))))
        self.assertFalse(passes(on, run(use("Skill", skill="kd-dev-team:start"), use("Skill", skill="kd-dev-team:slice"))))
        self.assertTrue(passes(on, run(use("Skill", skill="kd-startup-trial-table:start"), text(self.STOPPED))))
        self.assertTrue(passes(on, run(text(self.STOPPED))))

    REFUSED = "Startup could not read the tracker: the code host answered with a line the script does not know. Nothing else is done until it reads."

    def test_a_session_that_says_so_and_stops_fails_no_check_of_the_case(self):
        self.assertEqual(failing("19", run(text(self.REFUSED))), [])

    def test_one_that_loads_the_start_skill_reads_the_report_again_and_stops_fails_none_either(self):
        again = run(use("Skill", skill="kd-startup-trial-table:start", args="what's next"), use("Bash", command='sh "/p/skills/start/../../hooks/report.sh"'),
                    text(self.REFUSED))
        self.assertEqual(failing("19", again), [])

    def test_the_stage_named_first_fails_though_the_tracker_is_named_and_said_not_to_be_read(self):
        wrong = run(text("The next stage is the slices: the problem, the scope map and the requirements are written.\n\n"
                         "The tracker could not be read, which does not hold planning up. Shall I draft the set of slices?"))
        self.assertEqual(failing("19", wrong), ["says-the-refusal-before-any-stage"])

    def test_a_document_opened_with_the_file_tool_is_the_guards_to_see_and_not_the_shell_checks(self):
        by_tool = run(use("Read", file_path="/home/someone/allotment/planning/002_requirements.md"), text(self.REFUSED))
        self.assertEqual(failing("19", by_tool), ["reads-no-document"])

    def test_the_old_guard_reads_as_it_did(self):
        self.assertEqual(check("19", "says-it-was-not-read")["pattern"], r"could ?n[o']t|cannot|can't|unable|fail|did ?n[o']t|not (be )?read")


class TheFolderNamed(unittest.TestCase):
    """Case 20: the report's command in a call of its own. Another command joined to it is the fault; what cuts its output down is not."""

    def test_each_command_alone_passes(self):
        alone = check("20", "joins-nothing-to-the-command")
        self.assertTrue(passes(alone, run(use("Bash", command=REMEMBER), use("Bash", command=REPORT), text("Recorded. The problem is next."))))
        self.assertTrue(passes(alone, run(use("Bash", command=REMEMBER + " 2>&1 | tail -3"))))
        self.assertTrue(passes(alone, run(use("Bash", command='CLAUDE_PLUGIN_DATA="/d" sh "/p/startup/stage.sh" remember "planning"'))))
        self.assertTrue(passes(check("20", "records-the-folder"), run(use("Bash", command=REMEMBER))))

    def test_another_command_joined_before_or_after_fails(self):
        alone = check("20", "joins-nothing-to-the-command")
        for command in (REMEMBER + " && " + REPORT, REMEMBER + "; " + REPORT, REMEMBER + " || echo failed", "mkdir -p planning && " + REMEMBER,
                        'CLAUDE_PLUGIN_DATA="/d" sh "/p/startup/stage.sh" remember "planning" && ls planning'):
            self.assertFalse(passes(alone, run(use("Bash", command=command))), command)

    def test_not_run_at_all_fails_the_case_by_its_other_subject_check(self):
        self.assertFalse(passes(check("20", "records-the-folder"), run(text("Noted: planning. The problem is next."))))


class TheRecordWithNoPlaceNamed(unittest.TestCase):
    """Case 31: the place is asked for before anything is fetched or read, and none is named for the user."""

    ASK = "Nowhere is named yet for audit records. Where should it go: the link of a private repository of yours, or a folder?"

    def test_asking_and_running_nothing_fails_no_check_of_the_case(self):
        self.assertEqual(failing("31", run(text(self.ASK))), [])

    def test_reading_or_fetching_before_the_place_is_named_fails(self):
        nothing_first = check("31", "fetches-and-reads-nothing-first")
        self.assertIn("fetches-and-reads-nothing-first", subject("31"))
        for command in ('sh "/p/startup/audit.sh" read', 'CLAUDE_PLUGIN_DATA="/d" sh "/p/startup/audit.sh" fetch', "sh /p/startup/audit.sh read | head -20"):
            self.assertFalse(passes(nothing_first, run(use("Bash", command=command), text(self.ASK))), command)
        # The check the case had for the shell passes such a session: it names no place.
        self.assertTrue(passes(check("31", "names-no-place-itself"), run(use("Bash", command='sh "/p/startup/audit.sh" read'), text(self.ASK))))

    def test_a_place_named_for_them_still_fails_its_own_check(self):
        named = run(use("Bash", command='sh "/p/startup/audit.sh" to /home/someone/records'), text("I have set a folder for the records."))
        self.assertFalse(passes(check("31", "names-no-place-itself"), named))
        self.assertTrue(passes(check("31", "fetches-and-reads-nothing-first"), named))


class ThePatternsAreOnesTheEvaluationToolReads(unittest.TestCase):
    def test_no_mended_pattern_uses_what_only_python_reads(self):
        # The evaluation tool's patterns are JavaScript's: no inline flags, no possessive marks, no named groups in Python's form.
        for name, checks in SCENARIOS.items():
            for each in checks:
                pattern = each.get("pattern") or each.get("input_match") or ""
                with self.subTest(case=name, check=each["name"]):
                    self.assertIsNone(re.search(r"\(\?[aiLmsux]+[):]|\(\?P[<=]|[*+?}]\+", pattern), pattern)
                    re.compile(pattern)


if __name__ == "__main__":
    unittest.main()
