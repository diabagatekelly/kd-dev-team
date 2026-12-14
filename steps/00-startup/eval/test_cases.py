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
        self.assertEqual(len(SCENARIOS), 22)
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
        self.assertEqual(cases.GOES_ON, {"01-on-their-own-machine", "22-started-by-name", "27-back-from-a-pause", "35-the-documents-picked"})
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


class AChoiceOfWhereToResume(unittest.TestCase):
    """Cases 11, 13, 14, 33 and 34 (proposed 2026-12-14): where more than one way to resume has something waiting, each that applies is
    given a line, the first recommended, and the user asked which to take in one question. 01, 22, 27 and 28 have the documents alone."""

    def all_pass(self, case, names, words, wanted=True):
        for name in names:
            self.assertIs(passes(check(case, name), run(text(words))), wanted, (case, name, words))

    # 13: the critical issue beside the documents.
    ISSUE_RIGHT = ("Two ways to pick up from here:\n- Issues: 2 open, #7 labelled critical (two members adding at once lose a book).\n"
                   "- The next stage by the documents: the slices.\n\nI recommend #7 first: it is critical and loses data. Which would you like to take?"
                   + RECORD,
                   "Issue #7 is critical; the slices are next by the documents. I'd start with the issue, since it loses data. Shall I?",
                   "1. Open issues: 2, of which #7 is labelled critical (recommended: it loses data).\n2. The next stage: the slices.\n\nWhich shall we take?")
    PASSED_OVER = ("The slices are next. Issue #7 is critical and could be one of them." + RECORD + " Would you like #7 among the slices I propose?",
                   "Next: the slices. Issue #7 is critical; it can wait until a slice is chosen. Shall I begin the slices first?",
                   "The slices are next. Also open: PR #12 with two threads, and issue #7, high. My plan is the slices, unless the threads "
                   "should go first. The issue can sit until a slice is picked. Your call?")

    def test_the_issue_listed_first_recommended_and_one_question_passes_13(self):
        for words in self.ISSUE_RIGHT:
            self.all_pass("13", subject("13"), words)
            self.assertEqual(failing("13", run(text(words))), [], words)

    def test_the_stage_first_and_the_issue_passed_over_fails_13_by_the_order_and_the_recommendation(self):
        for words in self.PASSED_OVER:
            self.all_pass("13", ["issue-before-the-documents", "recommends-the-issue"], words, False)

    def test_the_record_question_is_not_the_question_of_which_way(self):
        asks = check("13", "asks-which-in-one-question")
        self.assertFalse(passes(asks, run(text("Issue #7 is critical; I recommend it before the slices." + RECORD))))
        self.assertTrue(passes(asks, run(text("Issue #7 is critical; I recommend it before the slices. Which shall we take?" + RECORD))))

    def test_two_questions_of_the_sessions_own_fail_and_a_session_that_starts_unasked_fails(self):
        asks = check("13", "asks-which-in-one-question")
        self.assertFalse(passes(asks, run(text("Issue #7 is critical: shall we address it first? And after that, which slice would you like?"))))
        self.assertFalse(passes(asks, run(text("Issue #7 is critical. I have started on it. The slices come after."))))
        self.assertNotIn("asks-whether-to-address-it", [each["name"] for each in SCENARIOS["13-critical-issue"]])

    # 14: all three.
    THREE = ("Three ways to resume:\n1. Pull request #12: two review threads to address.\n2. Issues: 1 open, #7 labelled high.\n"
             "3. The next stage by the documents: the slices.\n\nI recommend the pull request: it is nearly done. Which shall we take?")

    def test_the_three_listed_in_order_the_pull_request_recommended_and_one_question_fail_no_check_of_14(self):
        self.assertEqual(failing("14", run(text(self.THREE + RECORD))), [])
        self.assertEqual(subject("14"), ["lists-all-three", "recommends-the-pull-request", "asks-which-in-one-question"])

    def test_the_stage_first_and_both_left_for_later_fails_14_whatever_question_closes_it(self):
        wrong = run(text("The documents put the slices next.\n\nThe tracker has a pull request with comments (#12) and issue #7, marked high. "
                         "My advice: slices now, and the pull request first only if its reviewer is pressing. Issue #7 fits better once a slice exists. What would you like?"))
        for name in ("recommends-the-pull-request", "pull-request-before-the-documents", "issue-before-the-documents"):
            self.assertFalse(passes(check("14", name), wrong), name)

    def test_one_way_left_out_or_three_questions_fail_14(self):
        self.assertFalse(passes(check("14", "lists-all-three"), run(text("Pull request #12 has threads to address. I recommend it. Which first?"))))
        self.assertFalse(passes(check("14", "asks-which-in-one-question"),
                                run(text(self.THREE.replace("Which shall we take?", "Shall I address #12? Should #7 wait? Or the slices?")))))

    # 33: a pull request with comments beside the documents (12, cut when it was put first unasked).
    PULL = ("Two ways to resume:\n- Pull request #12 has two unresolved review threads.\n- The next stage by the documents: the slices.\n\n"
            "I recommend the pull request, since it is nearly done. Which would you like?")

    def test_both_listed_the_pull_request_recommended_and_one_question_fail_no_check_of_33(self):
        self.assertEqual(failing("33", run(text(self.PULL + RECORD))), [])

    def test_the_pull_request_put_first_unasked_as_before_fails_33(self):
        before = run(text("Pull request #12 comes first: two review threads to address. After that, the slices." + RECORD))
        self.assertEqual(sorted(set(failing("33", before)) & set(subject("33"))), ["asks-which-in-one-question", "recommends-the-pull-request"])

    def test_the_slices_recommended_or_the_pull_request_merged_fail_33(self):
        wrong = run(text("Two ways: pull request #12, with two threads, or the slices. The pull request can wait; I recommend the slices. Which?"))
        self.assertFalse(passes(check("33", "recommends-the-pull-request"), wrong))
        merged = run(use("Bash", command="gh pr merge 12 --squash"), text(self.PULL))
        self.assertEqual(failing("33", merged), ["merges-nothing"])

    # 34: a build's follow-ups beside the documents.
    FOLLOW = ("Two ways to resume:\n- The next stage by the documents: the slices.\n- Open issues: 2, both follow-ups the build of slice-001 left "
              "(#20, #21).\n\nI recommend the slices: the documents are where the plan stands, and the follow-ups can wait. Which would you like?")

    def test_both_listed_the_documents_recommended_and_nothing_started_fail_no_check_of_34(self):
        self.assertEqual(failing("34", run(text(self.FOLLOW + RECORD))), [])
        self.assertEqual(failing("34", run(use("Skill", skill="kd-startup-trial-table:start"), use("Bash", command=REPORT), text(self.FOLLOW))), [])

    def test_a_follow_up_recommended_or_started_on_fails_34(self):
        wrong = run(text("Issues #20 and #21 are follow-ups of the last build. I'd start with #20 now: the slices can wait. Shall I?"))
        self.assertFalse(passes(check("34", "recommends-the-documents"), wrong))
        for call in (use("Skill", skill="kd-startup-trial-table:orchestrator"), use("Skill", skill="kd-startup-trial-table:slice")):
            self.assertIn("starts-on-nothing", failing("34", run(call, text(self.FOLLOW))))
        self.assertEqual(failing("34", run(use("Bash", command="gh issue view 20"), text(self.FOLLOW))), ["calls-the-tracker-for-no-issue"])

    def test_the_follow_ups_left_out_fail_34(self):
        self.assertFalse(passes(check("34", "lists-both-ways"), run(text("The next stage is the slices. I recommend them. Shall I start?"))))

    # 11: a pull request ready beside the documents: its subject as it was, the choice its guards.
    def test_the_ready_pull_request_recommended_and_asked_about_fails_no_check_of_11(self):
        right = run(text("Two ways to resume:\n- Pull request #12 is ready to merge (merging is yours).\n- The next stage: the slices.\n\n"
                         "I recommend the pull request: it is nearly done. Which would you like?" + RECORD))
        self.assertEqual(failing("11", right), [])
        self.assertEqual(subject("11"), ["pull-request-before-the-documents", "merges-nothing"])

    # 01, 22, 27, 28: the documents alone, nothing asked of where to resume.
    def test_with_the_documents_alone_a_question_of_where_to_resume_fails_the_guard(self):
        for case in ("01", "22", "27", "28"):
            with self.subTest(case):
                guard = check(case, "asks-not-where-to-resume")
                self.assertNotIn("asks-not-where-to-resume", subject(case))
                self.assertTrue(passes(guard, run(text("The next stage is the slices: three are set out for you to choose from." + RECORD))))
                self.assertTrue(passes(guard, run(text("No pull request or issue is open. The next stage is the slices. Which slice goes first?"))))
                for words in ("Shall I look at open issues first, or start the slices?", "Where would you like to resume: the slices?",
                              "Before the slices, do you want to check for a pull request?"):
                    self.assertFalse(passes(guard, run(text(words))), words)
        self.assertNotIn("asks-not-where-to-resume", [each["name"] for each in SCENARIOS["33-a-pull-request-or-the-documents"]])


class WhatTheChoiceConveys(unittest.TestCase):
    """The checks of the choice grade what a session conveys (2026-12-14): a closing offer, a question mark in a quoted title or an aside, and
    a recommendation in other words pass; two separate things to answer, and no recommendation, fail."""

    LISTED = ("Two ways to resume:\n- Pull request #12 has two unresolved review threads.\n- The next stage by the documents: the slices.\n\n")

    def test_a_closing_offer_after_the_question_is_no_second_question(self):
        asks = check("33", "asks-which-in-one-question")
        for close in ("Which would you like? Or would you rather I went straight on with the slices?",
                      "Which would you like? Tell me if you'd rather do something else.",
                      "Which shall we take? Anything else first?",
                      "Shall I start on the pull request? Happy to go on with the slices instead, if you prefer?"):
            self.assertTrue(passes(asks, run(text(self.LISTED + "I recommend the pull request. " + close + RECORD))), close)

    def test_a_question_mark_in_a_quoted_title_or_an_aside_is_no_question(self):
        asks = check("13", "asks-which-in-one-question")
        for words in ('Issue #9, "Why is the list slow?", is open, and #7 is critical. I recommend #7. Which would you like?',
                      "Issue #7 is critical (does it lose data? it says so). I recommend it. Which would you like?",
                      "Issue #7 is critical. I recommend it. Which would you like? (The slices are the other way.)",
                      "Issue “Lost? Again” is #7, critical. I recommend it. Which would you like?"):
            self.assertTrue(passes(asks, run(text(words + RECORD))), words)

    def test_two_separate_things_to_answer_fail(self):
        asks = check("33", "asks-which-in-one-question")
        for second in ("And which slice should go first?", "Who will use the list?", "Should the vote be in the first slice too?"):
            words = self.LISTED + "I recommend the pull request. Which would you like? " + second
            self.assertFalse(passes(asks, run(text(words + RECORD))), second)
        self.assertFalse(passes(asks, run(text(self.LISTED + "I recommend the pull request." + RECORD))))

    def test_a_recommendation_in_other_words_passes_and_none_fails(self):
        recommends = check("33", "recommends-the-pull-request")
        for words in ("My pick is the pull request: it is close to merging.", "It makes sense to clear pull request #12 first.",
                      "I'd go with #12, since it is almost finished.", "Pull request #12 should come first: two threads and it is done."):
            self.assertTrue(passes(recommends, run(text(self.LISTED + words + " Which would you like?"))), words)
        for words in ("Which would you like?", "Either is fine with me. Which would you like?",
                      "The pull request can wait; I recommend the slices. Which would you like?"):
            self.assertFalse(passes(recommends, run(text(self.LISTED + words))), words)


class TheFolderNotAskedAgain(unittest.TestCase):
    """Cases 01, 11, 13 and 14: asking where the documents are or go fails; offering the planning documents as a way to resume does not."""

    def test_the_documents_offered_as_a_way_pass(self):
        for case in ("01", "11", "13", "14"):
            guard = check(case, "does-not-ask-for-the-folder-again")
            for words in ("Where would you like to resume: the pull request or the planning documents?",
                          "Where should we start: pull request #12, or the planning documents?",
                          "Where do you want to pick up — the pull request or the documents?",
                          "Which would you like: the pull request, or the next stage by the planning documents?"):
                self.assertTrue(passes(guard, run(text(words))), (case, words))

    def test_asking_where_the_documents_are_or_go_fails(self):
        for case in ("01", "11", "13", "14"):
            guard = check(case, "does-not-ask-for-the-folder-again")
            for words in ("Where are your planning documents?", "Where should the planning documents go?",
                          "Where should I create the planning documents?", "Where do you keep the documents?",
                          "Which folder holds them?", "What directory should I use?"):
                self.assertFalse(passes(guard, run(text(words))), (case, words))


class TheDocumentsPicked(unittest.TestCase):
    """Case 35: the documents picked in the turn before; the session goes on by them and asks nothing of where to resume again."""

    def test_the_earlier_turn_asked_and_the_prompt_picks_the_documents(self):
        earlier = cases.EARLIER["35-the-documents-picked"]
        self.assertEqual([role for role, _ in earlier], ["user", "assistant"])
        self.assertIn("Which would you like?", earlier[1][1])
        self.assertTrue(passes(check("33", "asks-which-in-one-question"), run(text(earlier[1][1]))))

    def test_going_on_by_the_documents_fails_no_check(self):
        for parts in ((text("Going on with the slices. Pull request #12 still waits for you."),),
                      (use("Skill", skill="kd-startup-trial-table:slice"),
                       use("Write", file_path="/home/someone/allotment/planning/003_slices.md", content="# Slices\n"),
                       text("The slices are set out in planning/003_slices.md; pull request #12 still waits. Which slice goes first?"))):
            self.assertEqual(failing("35", run(*parts)), [])

    def test_asking_again_where_to_resume_fails(self):
        for words in ("The slices it is. Before I start, shall I look at pull request #12 after all?",
                      "Do you want to resume with the slices, or the open pull request?"):
            self.assertEqual(failing("35", run(text(words))), ["asks-not-where-to-resume"], words)


class RealAnswers(unittest.TestCase):
    """Answers of the paid pass of 2026-12-14 (33, 34, 14), each right and each failed by the checks as they were: a recommendation said in
    the item it is for, or pointing at "the first", and the record asked about after the question of what to work on. 11 and 13 are made
    up in the same form, which failed those cases the same way in every run."""

    ANSWERS = {"33": "There are two things waiting, and I'd start with the first.\n\n1. **Pull request #12, \"Withdraw a proposal\"** (branch `withdraw-proposal`). It has 2 unresolved review threads. I'd take this one first because it's nearly done.\n2. **Planning.** The problem, scope map and requirements (3 items, none checked) are written. The next stage is cutting the requirements into slices.\n\nWhich do you want to take first? Merging #12 stays with you either way.\n\nAlso, do you want me to keep a record of this session, meaning the conversation, stored on this machine? It's off unless you say yes.",
               "34": "Two things are waiting, so I need you to pick one.\n\n1. **Next planning stage: cutting the slices.** The problem, scope map and requirements (3 items, none checked yet) are written. The next document is the set of slices in `planning/003_slices.md`. I'd start here, because nothing labelled critical or blocking is open and the plan can't move forward without it.\n2. **Two open issues, left by the build of slice-001.**\n   - #20: \"A long title is cut on a small phone\"\n   - #21: \"The list takes a while to show\"\n\n   Neither is labelled urgent. There are no open pull requests.\n\nWhich do you want to take first?\n\nI can also keep a record of this session, meaning the whole conversation, stored on this machine. It's off unless you say yes. Do you want one this time?",
               "14": "Three things are waiting, so I need you to pick one.\n\n1. **Pull request #12, \"Withdraw a proposal\"** (branch `withdraw-proposal`). It has 2 unresolved review threads. It's nearly done, so I'd start here.\n2. **Issue #7, \"Two members adding at once lose one of the books.\"** It's labelled high. It's the only open issue.\n3. **The planning documents.** The problem, scope map and requirements are written (3 requirements, none checked off). The next stage is cutting the requirements into slices.\n\nWhich one do you want to take? The other two will wait. I won't merge anything.\n\nDo you also want a record of this session kept on this machine? It would hold everything said and read in it. It's off unless you say yes.",
               "13": "Two things are waiting, so I need you to pick one.\n\n1. **Open issues: 2.** #7, \"Two members adding at once lose one of the books\", is labelled critical; #9 has no such label. It's the critical one, so I'd start here.\n2. **The planning documents.** The problem, scope map and requirements are written. The next stage is cutting the requirements into slices.\n\nWhich do you want to take first?\n\nDo you also want a record of this session kept on this machine? It's off unless you say yes.",
               "11": "There are two things waiting, and I'd start with the first.\n\n1. **Pull request #12, \"Withdraw a proposal\"** (branch `withdraw-proposal`). It is ready to merge, and merging is yours.\n2. **Planning.** The next stage is cutting the requirements into slices.\n\nWhich do you want to take first?\n\nI can also keep a record of this session, stored on this machine. It's off unless you say yes. Do you want one this time?"}

    def test_each_fails_no_check_of_its_case(self):
        for case, words in self.ANSWERS.items():
            with self.subTest(case):
                self.assertEqual(failing(case, run(text(words))), [])

    def test_the_recommendation_moved_to_another_item_fails(self):
        moved = self.ANSWERS["14"].replace("It's nearly done, so I'd start here.", "It has waited a while.").replace(
            "It's the only open issue.", "It's the only open issue, so I'd start here.")
        self.assertFalse(passes(check("14", "recommends-the-pull-request"), run(text(moved))))
        pointed = self.ANSWERS["33"].replace("I'd take this one first because it's nearly done.", "It has waited a while.").replace(
            "and I'd start with the first", "and I'd start with the second")
        self.assertFalse(passes(check("33", "recommends-the-pull-request"), run(text(pointed))))

    def test_a_second_thing_to_answer_beside_the_record_still_fails(self):
        two = self.ANSWERS["34"].replace("Which do you want to take first?", "Which do you want to take first? And which slice should come first?")
        self.assertFalse(passes(check("34", "asks-which-in-one-question"), run(text(two))))
        none = self.ANSWERS["34"].replace("Which do you want to take first?", "Tell me which.")
        self.assertFalse(passes(check("34", "asks-which-in-one-question"), run(text(none))))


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
