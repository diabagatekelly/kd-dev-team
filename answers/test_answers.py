"""Every branch of the answers script: what is left, what is refused, what is drawn."""
import io
import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import answers  # noqa: E402

SLICE = """# Slice 1

- **renew-and-pay / 1**: Given a subscriber, when she renews, then she is shown the result.
- **refund-a-renewal / 1**: Given a renewal, when the office refunds it, then the money goes back.
"""
QUESTIONS = """# Questions

<!-- drawn from: 1 -->

- L.call-external-05.payment-request: What bounds a call that gets no reply?
- L.call-external-05.refund-request: What bounds a call that gets no reply?
- V.card-token.missing: What happens when `card-token` is missing?
- X.credentials.logs: can `secret-key` reach what the product logs?
- F.network.transport: Is every connection to it encrypted?
- W.who-sees: Who uses it, and may any of them see what belongs to another?
"""
FACT = """## A1: Calls are bounded
Kind: fact
Says: A payment request is refused after 30 seconds.
Rests on: payright F3: "A request is refused after 30 seconds."
Settles: L.call-external-05.*
Under: renew-and-pay
Serves: renew-and-pay / 1
Criterion: Given PayRight does not reply, when 30 seconds have passed, then she is shown that nothing was taken.
"""
REST = """
## A2: A missing token
Kind: chosen
Says: A renewal with no token is refused before anything is sent.
Rests on: nothing can be charged without it.
Settles: V.card-token.missing

## A3: Who may refund
Kind: owner
Says: The documents do not say who in the office may refund.
Options: anyone in the office | one named person
Recommended: one named person, because a refund moves money.
If left: nobody can refund.
Harm: high
Settles: W.who-sees

## A4: The key in records
Kind: test
Says: Whether PayRight's library writes the key on a failure is not said on its pages.
Test: a failed call in PayRight's test mode, and the records read after.
Harm: medium
Settles: X.credentials.logs
Serves: renew-and-pay / 1

## A5: Transport
Kind: not here
Says: The slice answers at no address of its own; PayRight's is its own.
Settles: F.network.transport
"""


class Folder(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.slice = self.top / "planning" / "slice-001"
        (self.slice / "006_research").mkdir(parents=True)
        (self.slice / "007_questions").mkdir()
        (self.slice / "004_slice.md").write_text(SLICE)
        (self.slice / "006_research" / "payright.md").write_text(
            "# PayRight\n\n## Facts\n- F3: A request is refused after 30 seconds.\n- F4: A reply names the payment.\n\n## Open\n- O1: What a lost reply leaves.\n")
        (self.slice / "005_approach.md").write_text("# Approach\n\n## Committed to\n- PayRight: https://docs.payright.example/, for taking a payment.\n")
        (self.slice / "007_questions" / "questions.md").write_text(QUESTIONS)
        (self.top / "planning" / "002_requirements.md").write_text("# Requirements\n")

    def write(self, text):
        # As a session's file tool writes it, on every system (Windows' own encoding has no curly quote).
        (self.slice / "008_answers.md").write_text("# Answers: slice 1\n\n" + text, encoding="utf-8", newline="\n")

    def run_it(self, *arguments):
        out = io.StringIO()
        code = answers.main([arguments[0], str(self.slice), *arguments[1:]], out)
        return code, out.getvalue()

    def refused(self, text):
        self.write(text)
        code, said = self.run_it("draw")
        self.assertEqual(code, 1, said)
        return said


class Next(Folder):
    def test_with_no_answers_every_question_is_left_in_the_drawings_order(self):
        code, said = self.run_it("next")
        self.assertEqual(code, 0)
        self.assertIn("0 of 6 questions are settled by 0 answers; 6 are left.", said)
        self.assertLess(said.index("L.call-external-05.payment-request"), said.index("W.who-sees"))

    def test_an_answer_takes_its_questions_off_the_list_and_a_star_takes_every_thing_of_an_entry(self):
        self.write(FACT)
        _code, said = self.run_it("next")
        self.assertIn("2 of 6 questions are settled by 1 answers; 4 are left.", said)
        self.assertNotIn("- L.call-external-05", said)

    def test_only_as_many_as_asked_for_are_listed_and_the_rest_are_counted(self):
        _code, said = self.run_it("next", "2")
        self.assertIn("and 4 more", said)
        self.assertNotIn("- X.credentials.logs", said)

    def test_what_does_not_hold_so_far_is_said_with_what_is_left(self):
        self.write(FACT.replace("Kind: fact", "Kind: belief"))
        _code, said = self.run_it("next")
        self.assertIn("Not holding in the answers as written", said)
        self.assertIn("Kind is one of", said)

    def test_with_no_questions_drawn_there_is_nothing_to_answer(self):
        (self.slice / "007_questions" / "questions.md").unlink()
        code, said = self.run_it("next")
        self.assertEqual(code, 1)
        self.assertIn("nothing to answer yet", said)


class Refused(Folder):
    def test_no_answers_file(self):
        code, said = self.run_it("draw")
        self.assertEqual(code, 1)
        self.assertIn("no answers yet", said)

    def test_questions_no_answer_settles(self):
        self.assertIn("4 questions are settled by no answer (the first: V.card-token.missing", self.refused(FACT))

    def test_a_question_the_drawing_does_not_ask(self):
        self.assertIn("settles what the drawing does not ask: L.made-up.thing", self.refused(FACT.replace("L.call-external-05.*", "L.made-up.thing")))

    def test_a_star_that_matches_nothing(self):
        self.assertIn("does not ask: L.made-up.*", self.refused(FACT.replace("L.call-external-05.*", "L.made-up.*")))

    def test_an_answer_that_settles_nothing(self):
        self.assertIn("settles no question", self.refused(FACT.replace("Settles: L.call-external-05.*", "")))

    def test_an_answer_to_a_gap_met_in_the_build_settles_no_question_and_rests_on_the_gap(self):
        # Met in the 0.1.27 smoke run: a planner's answer to a builder's gap was refused as settling no question new and resting on no research fact.
        gap = ("\n## A9: What she is told when her refund's reply is lost\nKind: chosen\nGap: refund-a-renewal / 1\nSays: PayRight's refund is asked again "
               "with its reference when the office presses Refund again.\nRests on: the gap refund-a-renewal / 1 met during the build\n")
        self.write(FACT + REST + gap)
        code, said = self.run_it("draw")
        self.assertNotIn("A9", said, "a gap's answer settles no question and rests on the gap itself")
        self.assertIn("settles no question", self.refused(FACT + REST + gap.replace("Gap: refund-a-renewal / 1\n", "")), "an ordinary answer still does")
        self.assertIn("rests on no fact of payright.md", self.refused(FACT + REST + gap.replace("Gap: refund-a-renewal / 1\n", "")))
        self.assertIn("a gap's answer rests on the gap it answers", self.refused(FACT + REST + gap.replace("Rests on: the gap refund-a-renewal / 1 met during the build\n",
                                                                                                          "Rests on: what seems best\n")))

    def test_a_question_settled_twice(self):
        again = FACT.replace("## A1", "## A9").replace("L.call-external-05.*", "L.call-external-05.refund-request")
        self.assertIn("L.call-external-05.refund-request is already settled by A1", self.refused(FACT + REST + again))

    def test_a_name_used_twice(self):
        self.assertIn("this name is used twice", self.refused(FACT + REST + REST))

    def test_a_kind_that_is_none_of_the_five(self):
        self.assertIn("it says 'guess'", self.refused(FACT.replace("Kind: fact", "Kind: guess")))

    def test_a_field_its_kind_needs(self):
        self.assertIn("a fact answer says its `Rests on`", self.refused(FACT.replace('Rests on: payright F3: "A request is refused after 30 seconds."\n', "")))
        self.assertIn("a owner answer says its `If left`", self.refused(FACT + REST.replace("If left: nobody can refund.\n", "")))
        self.assertIn("a test answer says its `Test`", self.refused(FACT + REST.replace("Test: a failed call in PayRight's test mode, and the records read after.\n", "")))

    def test_a_fact_that_rests_on_no_document(self):
        self.assertIn("a fact rests on a document of the slice", self.refused(FACT.replace("payright F3", "what providers usually do")))

    def test_asked_from_inside_the_slices_folder_a_planning_document_is_still_known(self):
        # Met in the cases: `draw .` from the slice's folder refused a fact resting on the requirements.
        import os
        self.write(FACT.replace('payright F3: "A request is refused after 30 seconds."', "002_requirements.md, Limits").replace("Given PayRight does not reply", "Given no reply comes") + REST)
        here = os.getcwd()
        os.chdir(self.slice)
        try:
            out = io.StringIO()
            self.assertEqual(answers.main(["draw", "."], out), 0, out.getvalue())
        finally:
            os.chdir(here)

    def test_a_research_fact_named_with_no_document_of_the_slice(self):
        said = self.refused(FACT.replace("payright F3", "provider F3, and 004_slice.md"))
        self.assertIn("'provider' is no research document of the slice (payright)", said)

    def test_a_research_fact_may_be_named_in_several_ways(self):
        for source in ("payright.md F3", "payright F3 and F4", "PayRight, F3", "payright fact F3"):
            self.write(FACT.replace("payright F3:", source + ":") + REST)
            self.assertEqual(self.run_it("draw")[0], 0, source)

    def test_a_research_fact_its_document_does_not_have(self):
        self.assertIn("payright has no F9", self.refused(FACT.replace("payright F3", "payright F9")))

    def test_a_fact_or_a_choice_resting_on_an_open_point(self):
        said = self.refused(FACT.replace("payright F3", "payright F3 and O1"))
        self.assertIn("payright O1 is an open point of the research", said)

    def test_a_choice_that_speaks_of_what_is_committed_to_and_names_no_fact_of_it(self):
        speaks = REST.replace("A renewal with no token is refused before anything is sent.", "PayRight refuses a renewal with no token.")
        self.assertIn("A2 (line 12): it speaks of PayRight and rests on no fact of payright.md", self.refused(FACT + speaks))
        self.write(FACT + speaks.replace("Rests on: nothing can be charged without it.", "Rests on: payright F4: \"A reply names the payment.\""))
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_a_target_or_an_obligation_chosen_for_the_owner(self):
        more = QUESTIONS + "- W.target: How often may it fail, and how slow is too slow?\n"
        (self.slice / "007_questions" / "questions.md").write_text(more)
        chosen = "\n## A6: Fast enough\nKind: chosen\nSays: Two seconds.\nRests on: it is a sum.\nSettles: W.target\n"
        self.assertIn("W.target: a target and an obligation are what the documents say", self.refused(FACT + REST + chosen))
        self.write(FACT + REST + chosen.replace("Kind: chosen", "Kind: fact").replace("it is a sum.", "002_requirements.md, Limits."))
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_what_is_committed_to_is_spoken_of_in_its_documents_own_words(self):
        # Decision 54: naming a fact was not enough: one answer in five named a fact that did not say it.
        self.assertIn("gives the words of payright.md it rests on, in quotes", self.refused(FACT.replace(': "A request is refused after 30 seconds."', "")))
        self.assertIn('"a request is refused after a minute." is not in payright.md or a page kept',
                      self.refused(FACT.replace("refused after 30 seconds.\"", "refused after a minute.\"")))

    def test_the_words_between_two_quotations_are_not_taken_for_one(self):
        # Met building stage 9: after a short quotation, what followed up to the next quote mark was looked for as words of the page.
        rests = 'Rests on: payright F3: "refused" (said of every call, whatever it carries) "A request is refused after 30 seconds."'
        self.write(FACT.replace('Rests on: payright F3: "A request is refused after 30 seconds."', rests) + REST)
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_the_words_may_be_those_of_a_page_kept_for_the_slice_and_differ_in_case_and_spacing(self):
        (self.slice / "pages").mkdir()
        (self.slice / "pages" / "docs.payright.example-payments.txt").write_text("URL: x\nA payment\n  is abandoned after 30 SECONDS.\n")
        self.write(FACT.replace('"A request is refused after 30 seconds."', "\u201ca payment is abandoned after 30 seconds\u201d") + REST)
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_an_answer_to_look_up_holds_the_drawing_and_is_listed_with_what_it_needs(self):
        look = "\n## A6: The date's form\nKind: look up\nSays: Which form PayRight gives a payment's date in.\nSettles: L.call-external-05.refund-request\n"
        self.write(FACT.replace("L.call-external-05.*", "L.call-external-05.payment-request") + REST + look)
        code, said = self.run_it("draw")
        self.assertEqual(code, 1)
        self.assertIn("1 answers are still to look up (A6)", said)
        self.assertIn("- A6: The date's form: Which form PayRight gives a payment's date in.", self.run_it("lookups")[1])
        self.assertIn("1 answers are still to look up (A6): `lookups` lists what each needs.", self.run_it("next")[1])
        self.assertEqual(self.run_it("state")[1].strip(), "written 6 of 6")

    def test_an_answer_to_look_up_has_no_criterion_yet(self):
        look = "\n## A6: The date's form\nKind: look up\nSays: Which form.\nSettles: L.call-external-05.refund-request\nUnder: renew-and-pay\nCriterion: Given a, when b, then c.\n"
        self.assertIn("a `look up` answer waits for research", self.refused(FACT.replace("L.call-external-05.*", "L.call-external-05.payment-request") + REST + look))

    def test_a_fact_may_rest_on_a_criterion_or_a_planning_document(self):
        for source in ("renew-and-pay / 1", "002_requirements.md, Limits", "requirements.md"):
            self.write(FACT.replace("payright F3", source).replace("Given PayRight does not reply", "Given no reply comes") + REST)
            self.assertEqual(self.run_it("draw")[0], 0, source)

    def test_a_harm_that_is_none_of_the_three(self):
        self.assertIn("Harm is one of high, medium, low", self.refused(FACT + REST.replace("Harm: high", "Harm: serious")))

    def test_a_decision_for_the_owner_with_one_option(self):
        self.assertIn("at least two options", self.refused(FACT + REST.replace("anyone in the office | one named person", "one named person")))

    def test_a_criterion_from_a_decision_not_yet_taken(self):
        said = self.refused(FACT + REST.replace("Harm: high\n", "Harm: high\nUnder: refund-a-renewal\nCriterion: Given a refund, when anyone asks, then it is made.\n"))
        self.assertIn("from a owner answer it waits", said)

    def test_a_decision_the_owner_has_taken_carries_its_criterion_and_leaves_their_list(self):
        decided = REST.replace("Harm: high\n", "Harm: high\nDecided: one named person (the user, 2026-11-25: \"Only Ana refunds.\")\n"
                               "Under: refund-a-renewal\nServes: refund-a-renewal / 1\nCriterion: Given a refund, when anyone but the named person asks, then it is refused.\n")
        self.write(FACT + decided)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("0 for the owner, 1 decided by the owner", said)
        text = (self.slice / "008_answered.md").read_text()
        self.assertIn('- A3: Who may refund: one named person (the user, 2026-11-25: "Only Ana refunds.")', text)
        self.assertNotIn("### A3", text)
        self.assertIn("- **refund-a-renewal / A3.2**", text)

    def test_decided_without_their_words_or_on_another_kind_is_refused(self):
        self.assertIn("Decided ends with who said it", self.refused(FACT + REST.replace("Harm: high\n", "Harm: high\nDecided: one named person\n")))
        self.assertIn("only a decision for the owner is `Decided:`", self.refused(FACT.replace("Kind: fact", 'Kind: fact\nDecided: yes (the user, 2026-11-25: "ok")')))

    def test_skipped_at_the_users_word_draws_that_nothing_is_answered(self):
        (self.slice / "008_answers.md").write_text('Skipped at the user\'s word, 2026-11-25: "Skip the answers."\n')
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("skipped at the user's word: none of the 6 questions is answered", said)
        self.assertIn("a risk accepted, for the owner's list", (self.slice / "008_answered.md").read_text())
        self.assertEqual(self.run_it("state")[1].strip(), "drawn")

    def test_a_criterion_under_no_item_or_an_item_the_slice_does_not_have(self):
        self.assertIn("says which item of the slice it is under", self.refused(FACT.replace("Under: renew-and-pay\n", "")))
        self.assertIn("Under names an item of the slice (refund-a-renewal, renew-and-pay)", self.refused(FACT.replace("Under: renew-and-pay", "Under: pay-later")))

    def test_a_criterion_may_be_under_a_new_item(self):
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: bounded-calls") + REST)
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_a_criterion_that_is_not_given_when_then(self):
        self.assertIn("one Given, when, then", self.refused(FACT.replace("Criterion: Given PayRight does not reply, when 30 seconds have passed, then", "Criterion: After a while")))

    def test_a_wait_with_no_number(self):
        said = self.refused(FACT.replace("when 30 seconds have passed", "when it times out"))
        self.assertIn("has its number", said)

    def test_a_wait_the_owner_left_unbounded_is_not_refused(self):
        self.write(FACT.replace("when 30 seconds have passed", "when it retries (unbounded, owner approved)") + REST)
        self.assertEqual(self.run_it("draw")[0], 0)

    def test_words_that_belong_to_no_field(self):
        self.assertIn("words that belong to no field (line 7)", self.refused(FACT.replace("Rests on: payright F3", "Rests on: payright F3\nand some more")))


class Drawn(Folder):
    def setUp(self):
        super().setUp()
        self.write(FACT + REST)

    def test_the_drawing_is_written_beside_the_answers_and_counted(self):
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("008_answered.md: 5 answers settle 6 questions: 1 facts, 1 chosen, 1 for the owner, 0 decided by the owner, 1 to test, 1 not here; 1 criteria", said)
        text = (self.slice / "008_answered.md").read_text()
        self.assertIn("- **renew-and-pay / A1.1**: Given PayRight does not reply", text)
        self.assertIn("### A3: Who may refund (high)", text)
        self.assertIn("- one named person", text)
        self.assertIn("Questions waiting on it: 1", text)
        self.assertIn("- A4 (medium): Whether PayRight's library", text)
        self.assertIn("- A2: A renewal with no token is refused before anything is sent. Because: nothing can be charged without it.", text)

    def test_criteria_under_the_slices_own_items_send_nothing_back(self):
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertNotIn("go back", said)
        self.assertIn("## Goes back\n\nNothing.\n", (self.slice / "008_answered.md").read_text())

    def test_criteria_under_a_new_name_go_back_to_the_slice_with_their_size(self):
        # Met on the owner's first plan: 5 criteria at the slice, 120 at the plan, 72 of them under three new names.
        new = FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe")
        self.write(new + REST)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("1 criteria; 1 things go back to the slice, with 1 criteria", said)
        self.assertIn("## Goes back\n\n- slice: keep-it-safe: 1 criteria the slice was not cut to hold, where it has 2 of its own (A1): "
                      "it rides with this slice, said so there under \"Taken in\", or is cut to a slice of its own\n",
                      (self.slice / "008_answered.md").read_text())

    def test_the_largest_new_name_is_said_first_and_each_names_its_answers(self):
        more = ("\n## A8: Kept safe\nKind: chosen\nSays: The record is kept whole.\nRests on: a half-written record is worse than none.\n"
                "Settles: L.call-external-05.refund-request\nUnder: new: saved-data\nServes: renew-and-pay / 1\n"
                "Criterion: Given a renewal, when the power goes, then the record is whole or absent.\n"
                "Criterion: Given a full disk, when she renews, then she is shown that nothing was kept.\n")
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe").replace("L.call-external-05.*", "L.call-external-05.payment-request") + more + REST)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("2 things go back to the slice, with 3 criteria", said)
        text = (self.slice / "008_answered.md").read_text()
        self.assertLess(text.index("- slice: saved-data: 2 criteria"), text.index("- slice: keep-it-safe: 1 criteria"))
        self.assertIn("(A8)", text)

    def test_a_new_name_the_slice_has_taken_in_goes_back_no_more(self):
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe") + REST)
        (self.slice / "004_slice.md").write_text(SLICE + "\n## Taken in\n- **Keep-it-safe**: nothing can be shown of a renewal without it (the user, 2026-12-02: \"keep it\")\n")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertNotIn("go back", said)
        self.assertIn("## Goes back\n\nNothing.\n", (self.slice / "008_answered.md").read_text())

    def test_a_name_taken_in_under_other_words_still_goes_back_and_is_said_to_be_unknown(self):
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe") + REST)
        (self.slice / "004_slice.md").write_text(SLICE + "\n## Taken in\n- Keeping it safe: nothing can be shown without it (the user, 2026-12-02: \"keep it\")\n")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("1 things go back to the slice", said)
        self.assertIn("- slice: \"Taken in\" there names keeping it safe, and the answers carry nothing under that name: "
                      "a thing is taken in by the name it was sent back under, letter for letter (keep-it-safe)\n", (self.slice / "008_answered.md").read_text())

    def test_the_size_is_said_by_group_at_every_draw_and_a_slice_not_grown_asks_nothing(self):
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("size by group, in criteria (the slice's own in brackets): renew-and-pay 2 (1), refund-a-renewal 1 (1); 3 in all, 2 the slice's own\n", said)
        self.assertNotIn("has grown", said)
        self.assertIn("size by group", self.run_it("next")[1])

    def test_a_new_group_even_taken_in_asks_whether_it_could_be_a_slice_of_its_own(self):
        # The owner's real plan: a slice of 4 reached 64, a whole group taken in, and nothing asked again whether it could be cut.
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe") + REST)
        (self.slice / "004_slice.md").write_text(SLICE + "\n## Taken in\n- keep-it-safe: nothing can be shown of a renewal without it (the user, 2026-12-02: \"keep it\")\n")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("renew-and-pay 1 (1), refund-a-renewal 1 (1), new: keep-it-safe 1 (taken in); 3 in all, 2 the slice's own", said)
        self.assertIn("the slice has grown from 2 to 3 criteria: ask whether any group could be a slice of its own that a person can use and see working "
                      "by itself, built before or after this one; where one can, propose that cut to the user at once", said)

    def test_answers_that_add_more_than_the_slices_own_criteria_ask_it_too(self):
        more = FACT.replace("## A1: Calls are bounded", "## A1: Calls are bounded").replace(
            "Criterion: Given PayRight", "Criterion: Given a renewal, when she renews twice, then one is kept.\nCriterion: Given a refund, when it is sent, then it is shown.\nCriterion: Given PayRight")
        self.write(more + REST)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("the slice has grown from 2 to 5 criteria", said)

    def test_a_name_cut_out_to_another_slice_goes_back_no_more_and_its_criteria_are_refused(self):
        self.write(FACT.replace("Under: renew-and-pay", "Under: new: keep-it-safe") + REST)
        (self.slice / "004_slice.md").write_text(SLICE + "\n## Left for later\n- keep-it-safe: slice 3. Usable without it: she renews by hand.\n")
        code, said = self.run_it("draw")
        self.assertEqual(code, 1, said)
        self.assertIn("A1 (line 3): its criteria are under `new: keep-it-safe`, which the slice cut out to another slice (its `## Left for later`): "
                      "it is `not here`, saying which slice takes it, with no criterion", said)
        self.assertIn("new: keep-it-safe 1 (cut out)", said)
        self.assertEqual(answers.grown(answers.read((self.slice / "008_answers.md").read_text()), (self.slice / "004_slice.md").read_text())[0], [])

    def test_the_owners_list_is_ranked_by_harm_whatever_the_order_written(self):
        low = ("\n## A7: Wording\nKind: owner\nSays: The wording of a refusal is not said.\nOptions: plain | formal\n"
               "Recommended: plain.\nIf left: plain is used.\nHarm: low\nSettles: L.call-external-05.refund-request\n")
        self.write(FACT.replace("L.call-external-05.*", "L.call-external-05.payment-request") + low + REST)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        text = (self.slice / "008_answered.md").read_text()
        self.assertLess(text.index("### A3"), text.index("### A7"))

    def test_a_value_may_go_on_to_an_indented_line(self):
        self.write(FACT.replace("Says: A payment request is refused after 30 seconds.", "Says: A payment request\n  is refused after 30 seconds.") + REST)
        self.assertEqual(self.run_it("draw")[0], 0)
        self.assertEqual(answers.one(answers.read((self.slice / "008_answers.md").read_text())[0], "Says"), "A payment request is refused after 30 seconds.")

    def test_where_the_drawing_cannot_be_written_it_is_said_and_not_failed(self):
        (self.slice / "008_answered.md").mkdir()
        code, said = self.run_it("draw")
        self.assertEqual(code, 0)
        self.assertIn("drawn, and not written", said)


class State(Folder):
    def state(self):
        return self.run_it("state")[1].strip()

    def test_none_then_written_with_its_count_then_drawn_then_stale(self):
        self.assertEqual(self.state(), "none")
        self.write(FACT)
        self.assertEqual(self.state(), "written 2 of 6")
        self.write(FACT + REST)
        self.assertEqual(self.state(), "written 6 of 6")
        self.run_it("draw")
        self.assertEqual(self.state(), "drawn")
        (self.slice / "007_questions" / "questions.md").write_text(QUESTIONS + "- T.credentials.refund-screen: someone after it?\n")
        self.assertTrue(self.state().startswith("stale"))

    def test_changed_answers_are_stale_too(self):
        self.write(FACT + REST)
        self.run_it("draw")
        self.write(FACT + REST.replace("Harm: high", "Harm: low"))
        self.assertTrue(self.state().startswith("stale"))

    def test_asked_with_no_folder_or_another_word_the_usage_is_printed(self):
        out = io.StringIO()
        self.assertEqual(answers.main(["draw"], out), 2)
        self.assertIn("Usage:", out.getvalue())



class NoSuchFolder(unittest.TestCase):
    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        # Met in a third of the runs of 2026-12-05: the shell had moved into the planning folder, the command was given from the
        # project's folder, and the script said a stage was missing where the folder was simply not found.
        with tempfile.TemporaryDirectory() as project:
            planning = pathlib.Path(project).resolve() / "planning"
            (planning / "slice-001").mkdir(parents=True)
            here = os.getcwd()
            os.chdir(planning)
            try:
                for arguments in (("next", "planning/slice-001"), ("lookups", "planning/slice-001"), ("draw", "planning/slice-001"), ("state", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(answers.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()


THIN_SLICE = """# Slice 1

- **records-seen / 1**: Given a person signed in on one device, when she opens her records, then she sees them.
"""
THIN_QUESTIONS = """# Questions

<!-- drawn from: 2 -->

- L.store-unavailable.records: What does the product do when the store gives no answer while the records are read?
- L.second-device.account: How is a second device added, and a lost one shut out?
- L.key-leaked.store-key: How is a leaked key replaced?
- X.her-records.at-rest: Are her records readable where they are stored?
- L.backup.records: Is what is kept copied each day, and how is it brought back?
"""
THIN = """## A1: The store gives no answer
Kind: chosen
Says: Where the store gives no answer within 5 seconds, she is told her records cannot be shown now and nothing is changed.
Rests on: a read that hangs leaves her with no word of what happened.
Settles: L.store-unavailable.records
Under: records-seen
Serves: records-seen / 1
Criterion: Given the store gives no answer, when she opens her records, then after 5 seconds she is told they cannot be shown now.

## A2: A second device
Kind: later
Says: A second device and shutting out a lost one belong with managing devices.
Settles: L.second-device.account
Slice: slice 2: devices
Usable without it: she signs in on her one device.

## A3: A leaked key
Kind: later
Says: Replacing a leaked key is the work of keeping the product running.
Settles: L.key-leaked.store-key
Slice: a new slice
Usable without it: the key is replaced by hand by whoever runs the product, as the owner's runbook says.

## A4: Records encrypted where stored
Kind: chosen
Says: Her records are encrypted where they are stored.
Rests on: a copy of the store taken away must not show her records.
Settles: X.her-records.at-rest
Under: records-seen
Serves: records-seen / 1
Criterion: Given her records are stored, when the store's file is read without the product, then none of her records can be read in it.

## A5: A daily copy
Kind: later
Says: A daily copy and bringing it back belong with keeping what is kept safe over time.
Settles: L.backup.records
Slice: slice 3: keeping it safe
Usable without it: her records are as safe as the one store they are in.
"""


class ThinSlice(Folder):
    """The owner's word for 0.1.31: a slice gets the facts and requirements it needs now. Each answer that would carry a criterion names the criterion
    of the slice it serves; what no criterion needs now is placed for a named later slice, with what the person does meanwhile."""

    def setUp(self):
        super().setUp()
        (self.slice / "004_slice.md").write_text(THIN_SLICE)
        (self.slice / "007_questions" / "questions.md").write_text(THIN_QUESTIONS)

    def test_what_a_criterion_needs_now_is_settled_naming_it_and_the_rest_is_placed_for_a_named_later_slice(self):
        self.write(THIN)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("5 answers settle 5 questions", said)
        self.assertIn("3 placed for later; 2 criteria", said)
        text = (self.slice / "008_answered.md").read_text()
        self.assertIn("- **records-seen / A1.1**: Given the store gives no answer", text)
        self.assertNotIn("A2.", text.split("## Criteria")[1].split("##")[0])
        self.assertIn("## Placed for later, by slice\n\n- slice 2: devices: A2: A second device (usable without it: she signs in on her one device.)", text)
        self.assertIn("- a new slice: A3: A leaked key", text)
        self.assertIn("- slice 3: keeping it safe: A5: A daily copy", text)

    def test_a_criterion_names_the_criterion_of_the_slice_it_serves(self):
        said = self.refused(THIN.replace("Serves: records-seen / 1\nCriterion: Given the store", "Criterion: Given the store"))
        self.assertIn("A1 (line 3): an answer with a criterion names the criterion of the slice it serves (`Serves: records-seen / 1`)", said)
        said = self.refused(THIN.replace("Serves: records-seen / 1\nCriterion: Given the store", "Serves: records-seen / 9\nCriterion: Given the store"))
        self.assertIn("'records-seen / 9' is no criterion of the slice (records-seen / 1)", said)

    def test_a_placed_answer_carries_no_criterion_and_says_which_slice_takes_it_and_what_she_does_meanwhile(self):
        said = self.refused(THIN.replace("Usable without it: she signs in on her one device.\n",
                                         "Usable without it: she signs in on her one device.\nCriterion: Given two devices, when she adds one, then both show her records.\n"))
        self.assertIn("A2", said)
        self.assertIn("a placed answer carries no criterion, no `Under` and no `Serves`", said)
        said = self.refused(THIN.replace("Usable without it: she signs in on her one device.\n", ""))
        self.assertIn("a later answer says its `Usable without it`", said)

    def test_an_answer_to_test_is_kept_only_for_a_criterion_it_serves(self):
        said = self.refused(THIN.replace("## A5: A daily copy\nKind: later", "## A5: A daily copy\nKind: test\nTest: a copy made and brought back.\nHarm: low"))
        self.assertIn("A5", said)
        self.assertIn("an answer to test names the criterion of the slice it serves", said)

    def test_answers_drawn_before_this_rule_still_draw_as_they_stand(self):
        self.write(FACT + REST)
        (self.slice / "004_slice.md").write_text(SLICE)
        (self.slice / "007_questions" / "questions.md").write_text(QUESTIONS)
        (self.slice / "008_answered.md").write_text("# Answered\n\n<!-- drawn from: 1 -->\n")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertNotIn(answers.SERVING, (self.slice / "008_answered.md").read_text(encoding="utf-8"), "drawn as it was: the rule is not taken on later")
        self.write(THIN.replace("Serves: records-seen / 1\n", ""))
        (self.slice / "004_slice.md").write_text(THIN_SLICE)
        (self.slice / "007_questions" / "questions.md").write_text(THIN_QUESTIONS)
        (self.slice / "008_answered.md").unlink()
        self.assertEqual(self.run_it("draw")[0], 1, "a new drawing holds the rule")


class TheStagesText(unittest.TestCase):
    def test_the_answers_text_names_what_the_script_holds_of_a_placed_answer_and_of_what_an_answer_serves(self):
        text = " ".join((pathlib.Path(answers.__file__).resolve().parent.parent / "steps" / "08-answers" / "eval" / "answers-skill.md").read_text(encoding="utf-8").split())
        for words in ("Kind: fact | chosen | owner | test | not here | look up | later", "Serves: <the criterion of the slice it is needed for>",
                      "`later`: it arises, and a criterion of the slice can hold, safely with real data, without it now", "Usable without it:"):
            self.assertIn(words, text)

    def test_the_questions_text_finds_widely_and_asks_no_question_settled_in_this_slice(self):
        text = " ".join((pathlib.Path(answers.__file__).resolve().parent.parent / "steps" / "07-questions" / "eval" / "questions-skill.md").read_text(encoding="utf-8").split())
        self.assertIn("finds the questions the slice's own criteria reach, for the next stage to settle or place", text)
        self.assertNotIn("must answer before it is built", text)

    def test_the_slice_stage_writes_in_the_set_what_the_answers_placed_with_its_name(self):
        text = " ".join((pathlib.Path(answers.__file__).resolve().parent.parent / "steps" / "04-slice" / "eval" / "slice-skill.md").read_text(encoding="utf-8").split())
        self.assertIn("Write each answer it lists as placed for later on the line of the slice that takes it, or as a new row, with its name as the report "
                      "gives it (`slice-001 A2`)", text)


WEIGHED = (THIN.replace("Under: records-seen\nServes: records-seen / 1\nCriterion: Given the store gives no answer",
                        "Under: records-seen\nWeight: core\nBecause: on the path: reading her records is the criterion's own call\nServes: records-seen / 1\nCriterion: Given the store gives no answer", 1)
           .replace("Under: records-seen\nServes: records-seen / 1\nCriterion: Given her records are stored",
                    "Under: records-seen\nWeight: in mind\nServes: records-seen / 1\nCriterion: Given her records are stored", 1))
WEIGHED = WEIGHED.replace("Weight: in mind\nServes: records-seen / 1\nCriterion: Given her records are stored, when the store's file is read without the product, "
                          "then none of her records can be read in it.\n", "Weight: in mind\n")
class KeptInMind(Folder):
    """The owner's design for 0.1.35 (met on their real plan: 75, 86 and 95 criteria in three runs, whatever the questions): only what is core
    becomes a criterion, and a real edge case is kept in mind (answered, no criterion)."""

    def setUp(self):
        super().setUp()
        (self.slice / "004_slice.md").write_text(THIN_SLICE)
        (self.slice / "007_questions" / "questions.md").write_text(THIN_QUESTIONS)

    def test_a_core_answer_says_which_test_it_passes_and_one_kept_in_mind_carries_no_criterion(self):
        said = self.refused(WEIGHED.replace("Because: on the path: reading her records is the criterion's own call\n", ""))
        self.assertIn("A1 (line 3): a core answer says which test it passes: `Because: on the path` or `Because: cannot be undone`", said)
        said = self.refused(WEIGHED.replace("Weight: in mind\n", "Weight: in mind\nCriterion: Given her records are stored, when it is read, then nothing shows.\n"))
        self.assertIn("a criterion is written of a core answer alone: one kept in mind says in `Says` what the product does", said)
        said = self.refused(WEIGHED.replace("Weight: in mind\n", ""))
        self.assertIn("A4 (line 28): a chosen answer that arises in the slice is `Weight: core` or `Weight: in mind`", said)
        said = self.refused(WEIGHED.replace("Slice: slice 2: devices\n", "Slice: slice 2: devices\nWeight: in mind\n"))
        self.assertIn("A2 (line 14): a later answer has no weight: it is not in this slice", said)

    def test_what_is_not_core_is_drawn_with_no_second_session_and_waits_on_none(self):
        self.write(WEIGHED)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("1 core criteria, 1 kept in mind, 3 placed for later", said)
        self.assertNotIn("review", said)
        text = (self.slice / "008_answered.md").read_text(encoding="utf-8")
        self.assertIn(answers.WEIGHING, text)
        self.assertNotIn("Moved to core", text)
        code, said = self.run_it("review")
        self.assertEqual(code, 2, "there is no review to run")

    def test_a_plan_whose_answers_a_second_session_reviewed_still_draws_and_its_verdicts_are_read_by_nothing(self):
        self.write(WEIGHED)
        (self.slice / "008_reviewed.md").write_text("# Reviewed\n\n- A4 [1]: core: cannot be undone: a copy of the store shows her records\n", encoding="utf-8")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertEqual(answers.state(str(self.slice)), "drawn")

    def test_a_drawing_marked_as_reviewed_is_still_read_as_made_under_the_rule_of_0_1_35(self):
        self.write(THIN)
        (self.slice / "008_answered.md").write_text("# Answered\n\n" + answers.WEIGHING_REVIEWED + "\n", encoding="utf-8")
        said = self.refused(THIN)
        self.assertIn("a chosen answer that arises in the slice is `Weight: core` or `Weight: in mind`", said)

    def test_what_is_kept_in_mind_is_drawn_a_line_each_under_its_item_and_never_a_criterion(self):
        self.write(WEIGHED)
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        text = (self.slice / "008_answered.md").read_text(encoding="utf-8")
        self.assertIn("## Kept in mind\n\n- records-seen: A4: Records encrypted where stored: Her records are encrypted where they are stored.\n", text)
        self.assertNotIn("records-seen / A4.", text)

    def test_answers_drawn_before_this_rule_draw_as_they_were(self):
        self.write(THIN)
        (self.slice / "008_answered.md").write_text("# Answered\n\n" + answers.SERVING + "\n", encoding="utf-8")
        code, said = self.run_it("draw")
        self.assertEqual(code, 0, said)
        self.assertNotIn(answers.WEIGHING, (self.slice / "008_answered.md").read_text(encoding="utf-8"))

    def test_the_answers_text_weighs_each_answer_and_hands_nothing_to_a_review(self):
        text = " ".join((pathlib.Path(answers.__file__).resolve().parent.parent / "steps" / "08-answers" / "eval" / "answers-skill.md").read_text(encoding="utf-8").split())
        for words in ("Weight: core | in mind", "Because: R<n> | cannot be undone: <how>", "**Core or kept in mind.**", "**The drawing.** Then run `draw`",
                      "a thing only said is a thing nobody tests, so a core answer has its criterion"):
            self.assertIn(words, text)
        self.assertNotIn("`review`", text)

    def test_a_slice_whose_questions_were_kept_under_0_1_32_is_weighed_whether_or_not_its_answers_weigh_any(self):
        (self.slice / "007_questions" / "kept.md").write_text("# Kept\n\n## States reached\n- nothing\n", encoding="utf-8")
        said = self.refused(THIN)
        self.assertIn("A1 (line 3): a chosen answer that arises in the slice is `Weight: core` or `Weight: in mind`", said)


class WithACore(Folder):
    """A slice with a drawn core: a core answer says the core's rule it belongs to (`Because: R2`), a rule the core has; `on the path` still holds."""

    def setUp(self):
        super().setUp()
        (self.slice / "004_slice.md").write_text(THIN_SLICE)
        (self.slice / "007_questions" / "questions.md").write_text(THIN_QUESTIONS)
        (self.slice / "006_cored.md").write_text("# The core\n\n## Rules\n\n- R1: Her records are read once.\n- R2: Nothing is shown before they are.\n", encoding="utf-8")

    def because(self, words):
        return WEIGHED.replace("Because: on the path: reading her records is the criterion's own call", f"Because: {words}")

    def test_a_core_answer_that_names_a_rule_of_the_core_is_drawn(self):
        for words in ("R2", "R1, R2", "`R1`: reading her records is its own call", "on the path: reading her records is the criterion's own call"):
            with self.subTest(words=words):
                self.write(self.because(words))
                code, said = self.run_it("draw")
                self.assertEqual(code, 0, said)

    def test_a_rule_the_core_does_not_have_is_named_with_the_rules_there_are(self):
        said = self.refused(self.because("R7"))
        self.assertIn("A1 (line 3): `Because: R7`: the core has no rule R7 (R1, R2): name the rule of the core document this answer belongs to", said)

    def test_a_core_answer_with_no_test_is_told_it_may_name_a_rule(self):
        said = self.refused(self.because("it matters"))
        self.assertIn("A1 (line 3): a core answer says which test it passes: `Because: R1`, the core's rule it belongs to, or `Because: cannot be undone`", said)

    def test_a_rule_named_where_the_slice_has_no_drawn_core_is_refused_as_before(self):
        (self.slice / "006_cored.md").unlink()
        said = self.refused(self.because("R2"))
        self.assertIn("A1 (line 3): a core answer says which test it passes: `Because: on the path` or `Because: cannot be undone`", said)
