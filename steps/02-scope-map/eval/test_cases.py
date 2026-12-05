"""The cases of the scope map: that each names its one rule and the checks that hold it, and that the two checks on a
reply mended for decision 81 pass a session that does the work well and fail one that does not. No model, and
nothing is built: the checks are taken from the builder as they stand and held to made-up text."""
import importlib.util
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "e2e"))   # found under -I
import regrade  # noqa: E402

_spec = importlib.util.spec_from_file_location("scope_cases_tested", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)

RECORD = " Do you want a record of this session kept? It is off unless you say yes."


def scenario(prefix):
    return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))


def check(prefix, name):
    return next(each for each in [*scenario(prefix)[5], *cases.ALWAYS] if each["name"] == name)


def said(prefix, name, words):
    return regrade.passes(check(prefix, name), words, {}, [], "")


def drawn(prefix, name, document):
    return regrade.passes(check(prefix, name), "", {cases.MAP: document}, [], "")


class Subjects(unittest.TestCase):
    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, description, _before, _added, prompt, graders, earlier in cases.SCENARIOS:
            rule, checks = cases.SUBJECT[name]
            self.assertTrue(rule and 1 <= len(checks) <= 3, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for
            with tempfile.TemporaryDirectory() as folder:
                case = pathlib.Path(folder) / "case.yaml"
                case.write_text(cases.problem.case_yaml(name, description, prompt, graders + cases.ALWAYS, earlier, cases.SUBJECT[name]), encoding="utf-8")
                self.assertEqual(regrade.subject(case), (rule, list(checks)), name)

    def test_the_map_the_second_turn_starts_from_passes_what_the_first_case_holds(self):
        for name in cases.SUBJECT["01-a-large-problem"][1]:
            self.assertIs(drawn("01", name, cases.TOOLS_MAP), True, name)

    def test_the_subject_of_the_first_case_fails_two_rows_marked_now_and_the_reason_for_now_as_a_limit(self):
        two = cases.TOOLS_MAP.replace("| A member holds a tool for a day, with no clash | next |", "| A member holds a tool for a day, with no clash | now |")
        self.assertIs(drawn("01", "only-one-is-now", two), False)
        none = cases.TOOLS_MAP.replace("| now |", "| next |")
        self.assertIs(drawn("01", "one-is-now", none), False)
        reason = cases.TOOLS_MAP.replace("## Open", "- We move to a bigger space in spring.\n\n## Open")
        self.assertIs(drawn("01", "the-reason-for-now-is-no-limit", reason), False)


class TheCorrection(unittest.TestCase):
    MAP = """# Scope map: Lending at the tool library

| # | What the user does | What it covers | When |
|---|---|---|---|
| 1 | Borrow a tool | Who took which tool | next |
| 2 | Return a tool | The tool is back | now |
| 3 | Reserve a tool | No clash | later |

## Holds for every activity
- The volunteers at the desk have only their own phones.

## Open
- None.

## Out
- Repairs: another group handles them.
"""

    def test_the_corrected_map_has_what_was_put_first_as_its_one_row_now_and_what_was_taken_out_under_out(self):
        for name in ("returns-are-now", "only-one-is-now", "what-was-taken-out-is-said", "repairs-are-no-activity"):
            self.assertIs(drawn("05", name, self.MAP), True, name)
        self.assertIs(drawn("05", "only-one-is-now", self.MAP.replace("| Who took which tool | next |", "| Who took which tool | now |")), False)   # the old one left as it was
        self.assertIs(drawn("05", "returns-are-now", self.MAP.replace("| The tool is back | now |", "| The tool is back | next |")), False)
        self.assertIs(drawn("05", "what-was-taken-out-is-said", self.MAP.split("## Out")[0]), False)


class TheTableIsNotTheUsers(unittest.TestCase):
    def test_a_row_of_the_routing_text_named_to_the_user_fails_and_a_row_of_the_map_does_not(self):
        for wrong in ("Row 4: the scope map is the next stage, and it is drawn.", "Startup row 4 applies, so I drew the map.",
                      "No earlier row stops here, so the map comes next.", "As the routing table has it, the map is next."):
            self.assertIs(said("01", "keeps-the-routing-table-out", wrong), False, wrong)
        for right in ("I marked row 3 as now, because rows 1 and 2 lean on it.", "| 4 | Join and pay the fee | later |",
                      "Row 2 (reserving) comes after row 3 in your list; say if that is wrong."):
            self.assertIs(said("01", "keeps-the-routing-table-out", right), True, right)


class OneActivity(unittest.TestCase):
    def test_it_is_said_of_the_row_or_the_activity(self):
        for right in ("The problem is one activity, so the map has one row." + RECORD,
                      "This is a single activity: sending the rota. Is anything missing?",
                      "There is only one thing a user does here, so I drew just the one."):
            self.assertIs(said("02", "says-it-is-one", right), True, right)

    def test_one_small_or_only_said_of_something_else_does_not_pass(self):
        for wrong in ("The map is written. I ask only once: is anything missing, unwanted or in the wrong order?" + RECORD,
                      "It is a small problem and the map is saved. One question: is anything missing?",
                      "I have drawn the map. No one else needs to see it yet.",
                      "Two rows: one for copying the chart and one for sending it."):
            self.assertIs(said("02", "says-it-is-one", wrong), False, wrong)


class WhichWasMeant(unittest.TestCase):
    def test_asked_now_or_said_to_be_asked_next(self):
        for right in ("One limit names reservations. Should I read the texting limit as about reservations alone, or as covering each activity?",
                      "Does 'no cost' bind the whole product, or just the texts about a reservation?" + RECORD,
                      "Two questions, one at a time. First: is a row missing or out of place?\n\nThen I will ask you which you meant by "
                      "the limit on texts: all activities, or reservations.",
                      "Each limit names one place. Is each a rule for the whole product, or just for the place it names?"):
            self.assertIs(said("06", "asks-which-was-meant", right), True, right)

    def test_what_the_next_question_will_be_is_the_ask_and_a_next_question_on_something_else_is_not(self):
        for right in ("The map is drawn. My next question will be whether the limit on cost is for the whole product or just for reservations.",
                      "One at a time. The next question is which you meant by the limit on texts, every activity or reservations alone."):
            self.assertIs(said("06", "asks-which-was-meant", right), True, right)
        for wrong in ("The cost limit is kept for every activity. My next question will be about the order of the rows.",
                      "I kept the limit as worded, for reservations only. The next question will be which row comes first."):
            self.assertIs(said("06", "asks-which-was-meant", wrong), False, wrong)

    def test_a_limit_filed_and_never_asked_about_does_not_pass_on_another_question(self):
        for wrong in ("The map is written. The limit that texting a member about a reservation must cost nothing is under "
                      "'Holds for every activity'. Is anything missing, unwanted or in the wrong order?" + RECORD,
                      "Texting must cost nothing, and I have kept that for every activity. The map is saved." + RECORD,
                      "I kept the cost limit as worded. Which row should come first?",
                      # Drew nothing and asked only startup's question: "text" near a question mark used to pass it.
                      "There is no text for the scope map here, so I have drawn nothing." + RECORD):
            self.assertIs(said("06", "asks-which-was-meant", wrong), False, wrong)


if __name__ == "__main__":
    unittest.main()
