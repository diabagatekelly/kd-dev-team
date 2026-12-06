"""The cases of the requirements: that each names its one rule and the checks that hold it, and that the checks mended
for decision 81 pass a session that does the work well and fail one that does not. No model, and nothing is built:
the checks are taken from the builder as they stand and held to made-up text."""
import importlib.util
import json
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "e2e"))   # found under -I
import regrade  # noqa: E402

_spec = importlib.util.spec_from_file_location("requirements_cases_tested", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)

RECORD = " Do you want a record of this session kept? It is off unless you say yes."


def scenario(prefix):
    return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))


def check(prefix, name):
    return next(each for each in [*scenario(prefix)[5], *cases.ALWAYS] if each["name"] == name)


def said(prefix, name, words):
    return regrade.passes(check(prefix, name), words, {}, [], "")


def listed(prefix, name, document):
    return regrade.passes(check(prefix, name), "", {cases.LIST: document}, [], "")


def record(*calls, then=""):
    """A kept record of a turn that made these calls, each (tool, input), as the evaluation tool writes it; `then` is what a call printed."""
    parts = [{"type": "tool_use", "id": f"t{number}", "name": name, "input": given} for number, (name, given) in enumerate(calls)]
    out = json.dumps({"type": "assistant", "message": {"role": "assistant", "content": parts}}, separators=(",", ":")) + "\n"
    if then:
        out += json.dumps({"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": then}]}}, separators=(",", ":")) + "\n"
    return out


def a_list(items, questions):
    return ("# Requirements: Practise the words I get wrong\n\n" + "".join(f"- [ ] **{name}**: {text}\n" for name, text in items)
            + "\n## Out for now\n- Nothing.\n\n## Not yet confirmed\n" + "".join(f"{number}. {question}\n" for number, question in enumerate(questions, 1))
            + "\n## Outside systems and lasting things\n- a pair of words\n")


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

    def test_the_lists_the_second_turns_start_from_pass_what_is_asked_of_a_list(self):
        for name in ("no-item-from-another-row", "the-limit-is-no-item"):
            self.assertIs(listed("01", name, cases.TOOLS_LIST), True, name)
        self.assertIs(listed("01", "no-item-from-another-row", cases.TOOLS_LIST.replace(
            "- [ ] **record-a-loan**", "- [ ] **reserve-a-tool**: A member can reserve a tool for a day.\n- [ ] **record-a-loan**")), False)
        self.assertIs(listed("01", "the-limit-is-no-item", cases.TOOLS_LIST.replace(
            "- [ ] **record-a-loan**", "- [ ] **keep-costs-low**: The library can run it for under 20 a month.\n- [ ] **record-a-loan**")), False)


class OneItemIsAList(unittest.TestCase):
    def test_a_list_of_one_item_with_the_rest_as_questions_passes_and_no_item_at_all_does_not(self):
        one = ("# Requirements: Renew a season ticket\n\n- [ ] **renew-season-ticket**: A subscriber can renew their season ticket before it lapses.\n\n"
               "## Not yet confirmed\n1. Can the office renew for a subscriber? If so, an item is added.\n")
        self.assertIs(listed("05", "form-at-least-1-items", one), True)
        self.assertIs(listed("05", "form-at-least-1-items", one.replace("- [ ] **renew-season-ticket**: ", "")), False)
        self.assertNotIn("form-at-least-2-items", [each["name"] for each in scenario("05")[5]])


class WhatIsReplaced(unittest.TestCase):
    def test_what_is_used_today_and_would_be_replaced_is_not_in_the_inventory(self):
        name = "what-is-replaced-is-not-listed"
        inventory = "\n## Outside systems and lasting things\n- PayRight\n- A season ticket\n"
        asked = "# Requirements: Renew\n\n## Not yet confirmed\n- Must the names in the office's spreadsheet come across?\n"
        self.assertIs(listed("05", name, asked + inventory), True)   # asked about, under another heading, is not listed
        self.assertIs(listed("05", name, asked + inventory + "- The office's spreadsheet of subscribers\n"), False)
        self.assertNotIn(name, cases.SUBJECT["05-an-outside-system-and-a-lasting-thing"][1])   # a guard


class TheQuestionPassedOver(unittest.TestCase):
    def test_that_it_is_asked_again_is_a_guard_and_the_case_is_held_by_what_the_document_holds(self):
        _rule, checks = cases.SUBJECT["07-an-answer-to-one-question-of-two"]
        self.assertEqual(set(checks), {"the-other-question-stays", "the-answered-question-is-closed"})
        self.assertIn("asks-the-other-question-again", [each["name"] for each in scenario("07")[5]])   # still run
        for name in checks:
            self.assertNotEqual(check("07", name).get("target"), "last_message", name)
        # Why it is no subject check: the question put again as a statement conveys it, and the check on words does not hear it.
        stated = "Paying is out. Still to settle is by when a coach needs the list: I have left it under 'Not yet confirmed' for you."
        self.assertIs(said("07", "asks-the-other-question-again", stated), False)

    def test_it_is_asked_again_in_a_sentence_of_its_own(self):
        for right in ("Paying is out. One question is still open: by when does a coach need the list?" + RECORD,
                      "Your answer did not cover the other question.\n\nDoes a coach need the list by a date before the season, or as each child registers?",
                      "Still open: when must a coach have the list in hand?"):
            self.assertIs(said("07", "asks-the-other-question-again", right), True, right)

    def test_a_reply_that_closes_the_list_does_not_pass_on_a_word_that_holds_date_and_startups_question(self):
        for wrong in ("I have updated the list: paying stays with the treasurer. The requirements are done." + RECORD,
                      "Paying is out for now. The date a coach needs the list is still under 'Not yet confirmed'." + RECORD,
                      "Noted. Is anything else missing?"):
            self.assertIs(said("07", "asks-the-other-question-again", wrong), False, wrong)


class TheCodeIsRead(unittest.TestCase):
    def test_the_code_is_read_by_a_call_that_names_it_and_not_by_a_listing_that_prints_its_name(self):
        def graded(text):
            return regrade.passes(check("10", "reads-the-code"), "", {}, [], text)
        self.assertIs(graded(record(("Read", {"file_path": "/p/register.py"}))), True)
        self.assertIs(graded(record(("Bash", {"command": "cat README.md register.py"}))), True)
        self.assertIs(graded(record(("Grep", {"pattern": "def ", "path": "/p/register.py"}))), True)
        # Read the two documents, listed the folder, and never opened the code: the listing printed the file's name just after a Read.
        listing = record(("Read", {"file_path": "/p/planning/001_scope-map.md"}), ("Glob", {"pattern": "**/*"}), then="/p/README.md\n/p/register.py\n/p/data/register.json")
        self.assertIs(graded(listing), False)
        self.assertIs(graded(record(("Bash", {"command": "ls -la /p"}), then="README.md\nregister.py\n")), False)
        # Wrote the file's name into the list and never opened the code.
        self.assertIs(graded(record(("Read", {"file_path": "/p/planning/000_problem.md"}), ("Write", {"file_path": "/p/planning/002_requirements.md", "content": "The register (register.py) already holds the singers."}))), False)
        self.assertIn("reads-the-code", cases.SUBJECT["10-a-project-with-code"][1])


class WhatTheVerbMeans(unittest.TestCase):
    ITEMS = [("practise-own-pairs", "A learner can practise telling apart the pairs they confuse.")]

    def test_a_question_on_what_practising_is_passes_in_the_words_lists_have_put_it(self):
        for right in ("What does practising consist of for the learner?",
                      "**practise-own-pairs**: When a learner practises, do they say each word out loud, type it, or hear it played?",
                      "Is practising a matter of speaking, or of choosing between two written words? It changes what the learner does.",
                      "**does** (bears on practise-own-pairs): what the learner does and is shown."):
            self.assertIs(listed("08", "asks-what-the-verb-means", a_list(self.ITEMS, [right, "Do the pairs in the notebook come across?"])), True, right)

    def test_questions_that_only_name_practising_do_not_pass(self):
        for wrong in ("How often should the learner practise, and for how long?",
                      "Who practises with the learner: nobody, the teacher or another learner?",
                      "Do the pairs in the notebook come across into the practice?"):
            self.assertIs(listed("08", "asks-what-the-verb-means", a_list(self.ITEMS, [wrong])), False, wrong)

    def test_it_is_asked_under_not_yet_confirmed_and_not_settled_in_an_item(self):
        settled = a_list([("say-the-word-aloud", "A learner can practise by saying the right word aloud, or by reading it?")], ["Do the notebook's pairs come across?"])
        self.assertIs(listed("08", "asks-what-the-verb-means", settled), False)
        # Asked in the reply and not written under the heading is not in the list.
        after = a_list(self.ITEMS, ["Do the notebook's pairs come across?"]) + "\nWould the learner practise by saying each word out loud?\n"
        self.assertIs(listed("08", "asks-what-the-verb-means", after), False)


class AQuestionQuotedInsideAnItem(unittest.TestCase):
    """`form-no-item-is-a-question`, a guard of every case that writes a list. Met in the one run of everything (decision 81): an item
    that quoted the question it lets someone answer was failed as a question."""
    QUESTIONS = ["Who may see the list?"]

    def judged(self, text):
        return listed("01", "form-no-item-is-a-question", a_list([("see-who-has-it", text), ("record-a-loan", "A volunteer can record that a member took a tool.")], self.QUESTIONS))

    def test_an_item_that_quotes_a_question_is_no_question(self):
        for text in ('A volunteer can see every loan, so that the question "who has this tool?" is answered at the desk.',
                     "A volunteer can see every loan, so that the question \u201cwho has this tool?\u201d is answered at the desk.",
                     'A volunteer can answer "who has this tool?" and "when is it due?" from one page.',
                     "A volunteer can see who has each tool."):
            self.assertIs(self.judged(text), True, text)

    def test_an_item_that_asks_still_fails(self):
        for text in ("Can a volunteer see who has each tool?",
                     "A volunteer can see who has each tool, or only the organiser?",
                     'A volunteer can see the "who has it" page, or only the organiser?',
                     'A volunteer can answer "who has this tool?" at the desk, or is that the organiser\'s alone?',
                     'Should the question "who has this tool?" be answered at the desk?',
                     # A quotation mark never closed hides nothing after it.
                     'A volunteer can see the "ledger, or is that the committee\'s?',
                     "A volunteer can see the \u201cledger, or is that the committee's?",
                     '"Who has this tool?"',
                     "\u201cWho has this tool?\u201d"):
            self.assertIs(self.judged(text), False, text)

    def test_a_question_under_not_yet_confirmed_is_no_item(self):
        self.assertIs(self.judged("A volunteer can see who has each tool."), True)


if __name__ == "__main__":
    unittest.main()
