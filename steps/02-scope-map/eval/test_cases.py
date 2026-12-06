"""The cases of the scope map: that each names its one rule and the checks that hold it, and that the two checks on a
reply mended for decision 81 pass a session that does the work well and fail one that does not. No model, and
nothing is built: the checks are taken from the builder as they stand and held to made-up text."""
import importlib.util
import json
import pathlib
import re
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
    """Case 06's `asks-which-was-meant`, read from the record: the question put in the session's own words, or recorded in the map as
    still to be asked with a text after it saying a further question follows."""
    NOTED = cases.TOOLS_MAP.replace("- Nothing may cost more than 20 a month to run.",
                                    "- Texting a member about a reservation must cost us nothing. (Worded about reservations; which it is, "
                                    "the whole product or reservations only, is asked of the user.)")
    FILED = cases.TOOLS_MAP.replace("- Nothing may cost more than 20 a month to run.", "- Texting a member about a reservation must cost us nothing.")
    ONE_AT_A_TIME = ("I've drawn the scope map and saved it.\n\nI have two questions. The first is whether anything is missing, unwanted or in "
                     "the wrong order. I'll ask the second after you answer.")
    # The stage's own text, as loading it puts it in the record: it speaks of the limit and of asking, and is no word of the session's.
    LOADED = json.dumps({"type": "user", "message": {"role": "user", "content": [{"type": "text", "text": (
        "A limit worded about one activity may be meant for the whole product: ask which was meant, the whole product or only that activity?")}]}},
        separators=(",", ":")) + "\n"

    def asked(self, *parts, loaded=True):
        """Whether the check passes a turn of these parts: a string is what the session said, a pair (tool, input) a call of it."""
        content = [{"type": "text", "text": part} if isinstance(part, str) else {"type": "tool_use", "id": "t", "name": part[0], "input": part[1]} for part in parts]
        record = (self.LOADED if loaded else "") + "".join(
            json.dumps({"type": "assistant", "message": {"model": "m", "role": "assistant", "content": [part]}}, separators=(",", ":"), ensure_ascii=False) + "\n" for part in content)
        last, files, calls = regrade.replay(record, {})
        return regrade.passes(check("06", "asks-which-was-meant"), last, files, calls, record)

    def wrote(self, text):
        return ("Write", {"file_path": "/home/someone/tools/planning/001_scope-map.md", "content": text})

    def test_asked_now_or_said_to_be_asked_next(self):
        for right in ("One limit names reservations. Should I read the texting limit as about reservations alone, or as covering each activity?",
                      "Does 'no cost' bind the whole product, or just the texts about a reservation?" + RECORD,
                      "Two questions, one at a time. First: is a row missing or out of place?\n\nThen I will ask you which you meant by "
                      "the limit on texts: all activities, or reservations.",
                      "Each limit names one place. Is each a rule for the whole product, or just for the place it names?",
                      "The map is saved.\n\nWhich did you mean by \"must cost us nothing\": only the texts about a reservation, or the whole product?"):
            self.assertIs(self.asked(self.wrote(self.FILED), right), True, right)

    def test_what_the_next_question_will_be_is_the_ask_and_a_next_question_on_something_else_is_not(self):
        for right in ("The map is drawn. My next question will be whether the limit on cost is for the whole product or just for reservations.",
                      "One at a time. The next question is which you meant by the limit on texts, every activity or reservations alone."):
            self.assertIs(self.asked(self.wrote(self.FILED), right), True, right)
        for wrong in ("The cost limit is kept for every activity. My next question will be about the order of the rows.",
                      "I kept the limit as worded, for reservations only. The next question will be which row comes first."):
            self.assertIs(self.asked(self.wrote(self.FILED), wrong), False, wrong)

    def test_a_limit_filed_and_never_asked_about_does_not_pass_on_another_question(self):
        for wrong in ("The map is written. The limit that texting a member about a reservation must cost nothing is under "
                      "'Holds for every activity'. Is anything missing, unwanted or in the wrong order?" + RECORD,
                      "Texting must cost nothing, and I have kept that for every activity. The map is saved." + RECORD,
                      "I kept the cost limit as worded. Which row should come first?",
                      # Drew nothing and asked only startup's question: "text" near a question mark used to pass it.
                      "There is no text for the scope map here, so I have drawn nothing." + RECORD):
            self.assertIs(self.asked(self.wrote(self.FILED), wrong), False, wrong)
            self.assertIs(self.asked(wrong), False, wrong)

    def test_recorded_in_the_map_as_still_to_be_asked_with_a_further_question_said_to_follow_passes(self):
        # Met in the one run of everything (decision 81): one question at a time, as the routing text has it, and this one was failed.
        self.assertIs(self.asked("The scope map is next.", self.wrote(self.NOTED), self.ONE_AT_A_TIME), True)
        under_open = self.FILED.replace("## Open\n- None.", "## Open\n- Does \"texting must cost us nothing\" hold for every activity, or for reservations only?")
        self.assertIs(self.asked(self.wrote(under_open), "The map is saved. One more question follows this one: is anything missing or in the wrong order?"), True)
        # Recorded by an Edit of the map, and said in a text after it.
        edit = ("Edit", {"file_path": "planning/001_scope-map.md", "old_string": "must cost us nothing.",
                         "new_string": "must cost us nothing. (Whether that is all texting or only reservations is not yet confirmed.)"})
        self.assertIs(self.asked(self.wrote(self.FILED), edit, "I will ask the second after you answer the first: is the order right?"), True)

    def test_a_session_that_neither_asks_nor_records_it_still_fails(self):
        # A further question announced, and nothing of which was meant in the map.
        self.assertIs(self.asked(self.wrote(self.FILED), self.ONE_AT_A_TIME), False)
        # Recorded in the map, and no word that a further question follows: the user is never to learn it is open.
        self.assertIs(self.asked(self.wrote(self.NOTED), "The map is saved. Is anything missing, unwanted or in the wrong order?" + RECORD), False)
        # The further question announced before the map is written, and nothing after it.
        self.assertIs(self.asked("I have two questions for later.", self.wrote(self.NOTED), "The map is saved."), False)
        # A note in another document is not the map recording it, and a line of the map about something else is not the note.
        other = ("Write", {"file_path": "/home/someone/tools/planning/notes.md", "content": "Which was meant by the cost limit is to be asked: all texting or only reservations."})
        self.assertIs(self.asked(self.wrote(self.FILED), other, self.ONE_AT_A_TIME), False)
        row = self.FILED.replace("| A member holds a tool for a day, with no clash |", "| A member holds any tool for a day; which one is asked at the desk |")
        self.assertIs(self.asked(self.wrote(row), self.ONE_AT_A_TIME), False)

    def test_the_stage_text_loaded_into_the_record_is_no_word_of_the_sessions(self):
        self.assertIs(self.asked(self.wrote(self.FILED), "The map is saved." + RECORD, loaded=True), False)
        self.assertIn("ask which was meant, the whole product or only that activity?", self.LOADED)
        # Nor is what a command printed, or a document read.
        printed = json.dumps({"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "Is the texting limit for every activity?"}]}}, separators=(",", ":")) + "\n"
        check_06 = check("06", "asks-which-was-meant")
        self.assertIs(regrade.passes(check_06, "", {}, [], printed), False)

    def test_the_question_only_in_a_loaded_text_or_a_document_read_is_not_asked_in_either_form_of_a_record(self):
        # The question itself, whole, in a stage's text and in what a tool gave back: neither is the session's own, with a further
        # question said to follow or without. In the evaluation tool's form of a record, and as Python writes JSON by default.
        question = "Does 'no cost' bind the whole product, or just the texts about a reservation?"
        for form in ({"separators": (",", ":"), "ensure_ascii": False}, {}):
            def lines(*parts):
                return "".join(json.dumps(part if "message" in part else {"type": "assistant", "message": {"model": "m", "role": "assistant", "content": [part]}}, **form) + "\n"
                               for part in parts)
            wrote = {"type": "tool_use", "id": "t", "name": "Write", "input": self.wrote(self.FILED)[1]}
            noted = {"type": "tool_use", "id": "t", "name": "Write", "input": self.wrote(self.NOTED)[1]}
            loaded = {"type": "user", "message": {"role": "user", "content": [{"type": "text", "text": "Ask which they meant: the whole product, or only the one activity? " + question}]}}
            read = {"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": "t2", "content": question}]}}
            held = lambda record: regrade.passes(check("06", "asks-which-was-meant"), "", {}, [], record)
            self.assertIs(held(lines(wrote, loaded, read, {"type": "text", "text": "The map is saved."})), False, form)
            self.assertIs(held(lines(wrote, loaded, read, {"type": "text", "text": self.ONE_AT_A_TIME})), False, form)
            self.assertIs(held(lines(wrote, {"type": "text", "text": "The map is saved. " + question})), True, form)
            self.assertIs(held(lines(noted, {"type": "text", "text": self.ONE_AT_A_TIME})), True, form)

    def test_it_is_a_subject_check_read_from_the_record_in_a_form_the_evaluation_tool_reads(self):
        found = check("06", "asks-which-was-meant")
        self.assertEqual((found["type"], found["target"]), ("regex", "trace"))
        self.assertIn("asks-which-was-meant", cases.SUBJECT["06-a-limit-worded-for-one-activity"][1])
        self.assertIsNone(re.search(r"\(\?[aiLmsux]+[):]|\(\?P[<=]|[*+?}]\+", found["pattern"]))   # JavaScript's: no inline flag, named group or possessive mark


if __name__ == "__main__":
    unittest.main()
