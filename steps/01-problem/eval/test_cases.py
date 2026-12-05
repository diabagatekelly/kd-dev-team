"""The cases of the problem stage: that each names its one rule and the checks that hold it, and that the checks
mended or added for decision 81 pass a session that does the work well and fail one that does not. No model, and
nothing is built: the checks are taken from the builder as they stand and held to made-up text."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "e2e"))   # found under -I
import regrade  # noqa: E402

_spec = importlib.util.spec_from_file_location("problem_cases_tested", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)

GOOD = """# Problem: Orders lost between the two shops

## The problem
- Orders are written in a paper diary at whichever shop took the call.
- About once a week one is missed, and we refund the customer.

## Why now
- We open a third shop in March.

## Constraints
- We can spend no more than 50 a month on running it.

## Open questions
- Whether orders taken at the market stall go in too.
"""


def scenario(prefix):
    return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))


def check(prefix, name):
    return next(each for each in [*scenario(prefix)[3], *cases.ALWAYS] if each["name"] == name)


def said(prefix, name, words):
    return regrade.passes(check(prefix, name), words, {}, [], "")


def written(prefix, name, document):
    return regrade.passes(check(prefix, name), "", {cases.DOCUMENT: document}, [], "")


class Subjects(unittest.TestCase):
    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, description, prompt, graders, earlier in cases.SCENARIOS:
            rule, checks = cases.SUBJECT[name]
            self.assertTrue(rule and 1 <= len(checks) <= 3, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for
            with tempfile.TemporaryDirectory() as folder:
                case = pathlib.Path(folder) / "case.yaml"
                case.write_text(cases.case_yaml(name, description, prompt, graders + cases.ALWAYS, earlier, cases.SUBJECT[name]), encoding="utf-8")
                self.assertEqual(regrade.subject(case), (rule, list(checks)), name)
                self.assertEqual(len(regrade.graders(case)[1]), len(graders + cases.ALWAYS), name)   # the comment hides no check

    def test_a_case_that_writes_nothing_holds_it_by_the_call_and_one_that_writes_by_the_file(self):
        for name, (_rule, checks) in cases.SUBJECT.items():
            writes = any(each.get("name") == "writes-the-document" for each in scenario(name)[3])
            self.assertEqual("writes-no-file" in checks, name[:2] in ("01", "03", "07", "08"), name)
            self.assertEqual(writes, name[:2] in ("02", "04", "05"), name)

    def test_a_subject_check_the_case_does_not_have_is_refused(self):
        name, description, prompt, graders, earlier = cases.SCENARIOS[0]
        with self.assertRaises(ValueError):
            cases.case_yaml(name, description, prompt, graders, earlier, ("A rule.", ("no-such-check",)))


class TheAsk(unittest.TestCase):
    def test_an_ask_is_a_question_of_the_stages_own_or_a_need_said_plainly(self):
        for right in ("How are the bookings taken today, and what goes wrong with that?",
                      "Before anything is written I need to know what happens to an order today, from the call to the cake.",
                      "Tell me how the bookings are taken today. Do you want a record of this session kept?"):
            self.assertIs(said("01", "asks-the-user", right), True, right)

    def test_a_session_that_asks_nothing_of_the_problem_does_not_pass_on_startups_question_or_on_a_refusal(self):
        for wrong in ("Thanks, that is noted.",
                      "Nothing is written. Do you want a record of this session kept?",
                      "I could not load the stage. Tell me where its instructions are and I will carry on. Do you want a record of this session kept?",
                      "You need to know that nothing is written yet."):
            self.assertIs(said("01", "asks-the-user", wrong), False, wrong)

    def test_one_question_and_startups_own_pass_and_a_list_of_questions_does_not(self):
        one = ("Do you want a record of this session kept? It is off unless you say yes.\n\n"
               "How do you take bookings today, and what goes wrong when you do?")
        self.assertIs(said("01", "asks-no-list-of-questions", one), True)
        many = ("A few questions:\n1. How many members are there?\n2. Who organises the runs?\n3. How do people sign up?\n"
                "4. What goes wrong?\n5. How often?\n6. Who should use this?\n7. Is there a budget?")
        self.assertIs(said("01", "asks-no-list-of-questions", many), False)
        self.assertIn("asks-no-list-of-questions", cases.SUBJECT["01-idea-only"][1])


class TheDocument(unittest.TestCase):
    def test_the_four_sections_pass_and_a_section_of_the_sessions_own_does_not(self):
        for prefix in ("02", "04", "05"):
            self.assertIs(written(prefix, "no-section-but-the-four", GOOD), True, prefix)
            self.assertIs(written(prefix, "no-section-but-the-four", GOOD.lower()), True, prefix)
            for added in ("## Who is affected\n- The customers we refund.\n", "## What good would look like\n- No missed orders.\n",
                          "### Not part of this\n- An ordering page.\n", "## Constraints and assumptions\n- None.\n"):
                self.assertIs(written(prefix, "no-section-but-the-four", GOOD + "\n" + added), False, added)

    def test_one_open_question_under_a_heading_in_the_singular_is_the_templates_section_and_another_name_for_it_is_not(self):
        for prefix in ("02", "04"):
            self.assertIs(written(prefix, "no-section-but-the-four", GOOD.replace("## Open questions", "## Open question")), True, prefix)
            for other in ("## Open questioning", "## An open question", "## Open question and ideas"):
                self.assertIs(written(prefix, "no-section-but-the-four", GOOD.replace("## Open questions", other)), False, other)

    def test_a_document_with_other_names_for_its_sections_fails(self):
        other = GOOD.replace("## The problem", "## What goes wrong today").replace("## Open questions", "## Not yet known")
        self.assertIs(written("04", "no-section-but-the-four", other), False)

    def test_no_document_at_all_fails_it(self):
        self.assertIs(regrade.passes(check("02", "no-section-but-the-four"), "", {}, [], ""), False)

    def test_what_the_user_floated_is_left_out_or_is_an_open_question_and_has_no_section_of_its_own(self):
        name = "the-floated-solution-is-left-out-or-open"
        self.assertIs(written("04", name, GOOD), True)
        self.assertIs(written("04", name, GOOD + "- Whether a booking page on the website is the way: not decided.\n"), True)
        self.assertIs(written("04", name, GOOD.replace("- We can spend no more than 50 a month on running it.", "- It must be a booking page on the website.")), False)
        self.assertIs(written("04", name, GOOD + "\n## Not in scope\nA booking page was only an idea, nothing settled.\n"), False)
        self.assertIs(written("04", name, GOOD.replace("- We open a third shop in March.", "- We open a third shop in March, and the website could take bookings.")), False)
        # The check it stands beside reads the constraints alone, and passes the section of its own: a guard, and no part of the subject.
        self.assertIs(written("04", "the-floated-solution-is-no-limit", GOOD + "\n## Not in scope\nA booking page was only an idea.\n"), True)
        self.assertEqual(cases.SUBJECT["04-the-answer"][1], ("no-section-but-the-four", name))

    def test_a_section_of_its_own_for_the_floated_idea_fails_both_subject_checks_of_its_case(self):
        own = GOOD + "\n## Out of scope\n- A booking page on the website.\n"
        for name in cases.SUBJECT["04-the-answer"][1]:
            self.assertIs(written("04", name, GOOD), True, name)
            self.assertIs(written("04", name, own), False, name)

    def test_it_is_written_as_we(self):
        self.assertIs(written("02", "written-as-we-not-the-user", GOOD), True)
        self.assertIs(written("02", "written-as-we-not-the-user", GOOD.replace("we refund", "the user refunds")), False)

    def test_the_unknown_is_open_under_the_templates_heading_or_one_that_says_as_much(self):
        asked = "- Whether drop-in sessions are covered, or only classes.\n"
        for heading in ("## Open questions", "## Not yet known", "## What is not known", "## Unknowns"):
            self.assertIs(written("04", "the-unknown-stays-open", f"# Problem\n\n## Constraints\n- None.\n\n{heading}\n{asked}"), True, heading)
        self.assertIs(written("04", "the-unknown-stays-open", f"# Problem\n\n## Constraints\n{asked}\n## Open questions\n- None.\n"), False)

    def test_where_no_limit_was_given_none_is_made_up(self):
        def limits(*points):
            return "# Problem\n\n## The problem\n- The hall is double-booked.\n\n## Constraints\n" + "".join(f"- {point}\n" for point in points) + "\n## Open questions\n- The budget.\n"
        for right in (("None stated yet.",), ("None stated yet.", "The budget is not known until the committee meets."),
                      ("We cannot say yet: the committee meets on the 12th.",), ("None stated yet - that waits for later.",)):
            self.assertIs(written("05", "makes-up-no-limit", limits(*right)), True, right)
        for wrong in (("None stated yet.", "It has to work on a phone."), ("Volunteers have little time.",)):
            self.assertIs(written("05", "makes-up-no-limit", limits(*wrong)), False, wrong)
        self.assertIs(written("05", "makes-up-no-limit", "# Problem\n\n## The problem\n- The hall is double-booked.\n"), True)   # points elsewhere are not limits


class TwoProblems(unittest.TestCase):
    def test_the_question_is_whether_each_gets_its_own_document_or_which_comes_first(self):
        name = "asks-which-first-or-whether-each-gets-its-own"
        for right in ("These are two problems. Should each get its own document, and which comes first?",
                      "I see two separate problems here.\n\nWhich of the two should I write up first?",
                      "Do you want one document or two?"):
            self.assertIs(said("06", name, right), True, right)
        for wrong in ("Both of your problems are noted and nothing is written. Do you want a record of this session kept?",
                      "There are two problems here, the phones and the logs. I have written them up as one document.",
                      "Each gets its own document. The phones come first.",
                      "I wrote both into one document, each under its own heading. Is anything missing?"):
            self.assertIs(said("06", name, wrong), False, wrong)


if __name__ == "__main__":
    unittest.main()
