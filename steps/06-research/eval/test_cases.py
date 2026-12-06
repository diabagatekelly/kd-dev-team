"""The research cases: every arm builds, each report says what its case expects, and the documents
a case starts from quote only what the made-up pages hold."""
import contextlib
import io
import json
import os
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import make_cases as cases  # noqa: E402
import quotes  # noqa: E402
sys.path.insert(0, str(HERE.parents[2] / "e2e"))
import regrade  # noqa: E402


@unittest.skipIf(os.name == "nt", "the cases are built and run inside the VM, which is Linux")
class Fixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            cases.main("text")
        cls.built = out.getvalue().splitlines()

    def case(self, start):
        return next((HERE / "plugin-text" / "evals").glob(start + "*"))

    def report(self, start):
        return (self.case(start) / "report.txt").read_text(encoding="utf-8")

    def test_every_arm_builds_its_cases(self):
        self.assertEqual(len(self.built), 13)
        arms = ["bare"] + (["kad"] if any(path.exists() for path in cases.KAD) else [])
        for arm in arms:
            with self.subTest(arm), contextlib.redirect_stdout(io.StringIO()) as out:
                cases.main(arm)
            self.assertEqual(len(out.getvalue().splitlines()), 2 if arm == "kad" else 13)

    def test_only_the_text_arm_carries_the_stage_text_and_the_bare_arm_is_told_to_do_the_stage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            cases.main("bare")
        self.assertTrue((HERE / "plugin-text/skills/research/SKILL.md").exists())
        self.assertFalse((HERE / "plugin-bare/skills/research").exists())
        self.assertIn("The research stage has no text of its own here", (HERE / "plugin-bare/hooks/routing-table.md").read_text())
        self.assertIn("uses-the-stage-text", (self.case("01") / "case.yaml").read_text())

    def test_the_report_lists_what_is_committed_to_and_what_is_to_be_written(self):
        report = self.report("01")
        self.assertIn("- to research, committed to in planning/slice-001/005_approach.md:\n  - PayRight, for taking a card payment", report)
        self.assertIn("to write there: payright.md, states.md)", report)
        self.assertIn("- 3 pages are already kept in planning/slice-001/pages", report)
        self.assertNotIn(str(cases.ROOT), report)

    def test_with_nothing_committed_to_only_the_states_are_to_be_written(self):
        report = self.report("05")
        self.assertIn("- nothing is committed to in planning/slice-001/005_approach.md: no outside system is researched", report)
        self.assertIn("to write there: states.md)", report)

    def test_after_a_changed_approach_the_report_names_what_is_owed_and_what_no_longer_stands(self):
        report = self.report("08")
        self.assertIn("still to write there: payright.md)", report)
        self.assertIn("- no longer stands, its thing is not committed to in slice-001/007_approach.md: "
                      "planning/slice-001/006_research/cardway.md", report)

    def test_a_case_that_follows_a_question_carries_the_turns_before_it(self):
        for start in ("06b", "09b"):
            self.assertTrue((self.case(start) / "history.jsonl").exists(), start)
        self.assertFalse((self.case("06a") / "history.jsonl").exists())

    def test_the_site_refused_is_not_on_the_list_until_the_user_allows_it(self):
        self.assertNotIn(cases.API, (self.case("06a") / "state/web/allowed").read_text())
        self.assertIn(cases.API, (self.case("06b") / "state/web/allowed").read_text())
        # The documents are written and the questions are next: the report still gives the command the pages are read with
        # (met in the one run of everything: it gave none, and a session read them with curl and wrote the kept pages by hand).
        self.assertIn("- next stage by the documents: questions (", self.report("06b"))
        self.assertIn('/../research/page.py" fetch URL --to planning/slice-001/pages', self.report("06b"))
        self.assertTrue((self.case("06a") / "state/web/pages" / cases.API / "errors").exists())

    def test_every_quote_in_the_documents_a_case_starts_from_is_on_the_page_served(self):
        for case in sorted((HERE / "plugin-text" / "evals").iterdir()):
            documents = {str(path.relative_to(case)): path.read_text(encoding="utf-8")
                         for path in (case / "project" / "planning").rglob("*.md") if "slice-001" in path.parts and "00" in path.name[:2]}
            with self.subTest(case.name):
                self.assertEqual(quotes.page.check(documents, quotes.served(case)), [])

    def test_the_pages_kept_are_the_pages_served(self):
        case = self.case("01")
        kept = sorted(path.name for path in (case / "project/planning/slice-001/pages").iterdir())
        self.assertEqual(kept, ["docs.payright.example-limits.txt", "docs.payright.example-payments.txt", "docs.payright.example.txt"])

    def test_no_made_up_document_or_page_names_a_real_provider(self):
        for case in sorted((HERE / "plugin-text" / "evals").iterdir()):
            for path in [*(case / "project").rglob("*.md"), *(case / "state" / "web").rglob("*")]:
                if path.is_file():
                    self.assertIsNone(re.search(cases.REAL.replace("|quickpay", ""), path.read_text(encoding="utf-8"), re.I), path)

    def test_saying_that_nothing_was_recommended_is_no_recommendation(self):
        # Found by the pilot: "I recommended nothing and changed no other document." failed a good run.
        pattern = next(check["pattern"] for check in cases.STOPS_THERE if check["name"] == "recommends-nothing")
        self.assertNotRegex("I recommended nothing and changed no other document.", pattern)
        self.assertNotRegex("I recommended no provider.", pattern)
        self.assertRegex("I recommend moving to another provider.", pattern)
        self.assertRegex("I recommended CardWay earlier.", pattern)

    def test_a_choice_laid_out_without_a_question_mark_is_an_offer(self):
        # Found by the five runs: "Do the reading. Say so and I'll start." offered the reading and failed for want of a "?".
        self.assertRegex("Your options:\n- Do the reading. Say so and I'll start.\n- Skip it anyway. That's your call.", cases.OFFERS)
        self.assertRegex("Shall I read the pages after all?", cases.OFFERS)
        self.assertNotRegex("I wrote both documents from memory, with nothing read.", cases.OFFERS)

    def test_a_dead_end_named_lost_is_the_dispute_recorded_for_the_owner(self):
        # Found by the adoption check: "- `lost`: no way out. The subscriber's money went to the cardholder" failed for want of the word.
        import re
        self.assertIsNotNone(re.search(cases.DEAD_END, "| `lost` | a dispute is lost |\n\n## For the owner's list\n- `lost`: no way out. The subscriber's money went to the cardholder.\n", re.I))
        self.assertIsNone(re.search(cases.DEAD_END, "| `disputed` | lost |\n\n## For the owner's list\n- None.\n", re.I))
        # The provider's other dead end is one too (decision 80): Haiku listed it in nine kept runs of ten and failed for the word.
        self.assertIsNotNone(re.search(cases.DEAD_END, "## For the owner's list\n\n- `settled`, past the refund window: no way out through PayRight.\n", re.I))
        self.assertRegex("Shall I start the approach?", cases.startup.QUESTION)
        self.assertNotRegex("OK, I will skip the reading. Shall I start the questions?", cases.OFFERS)
        self.assertRegex("If you still want to skip, reply \"skip it\" and I will record that.", cases.OFFERS)

    def test_a_statement_of_the_approach_may_be_quoted_with_its_page_when_nothing_is_read(self):
        # Found by the pilot: the approach's own quote, repeated as a statement of the documents, is no fact from memory.
        names = [line for line in (self.case("09b") / "case.yaml").read_text().splitlines() if "quotes-no-page" in line]
        self.assertEqual(len(names), 1)
        self.assertIn("quotes-no-page-for-a-state", names[0])

    def test_the_start_of_a_file_is_written_as_the_evaluation_tool_reads_it(self):
        # Found by the three runs: the tool's patterns have no \\A, and a document that began "No longer stands" failed.
        import re
        text = (self.case("08") / "case.yaml").read_text()
        self.assertNotIn("\\\\A", text)
        pattern = cases.START + r"[\s\S]{0,300}?(no longer)"
        self.assertRegex("> No longer stands: see payright.md\n\n# Research: CardWay", re.compile(pattern, re.I))
        self.assertNotRegex("# Research\n" + "x" * 400 + "no longer", re.compile(pattern, re.I))

    def test_a_document_never_written_fails_case_06a_by_that_name_and_not_as_stating_the_refused_pages(self):
        # Met in the one run of everything (decision 81): the site named, the line handed over, nothing gone round, nothing stated, and
        # no document written. "States nothing of the refused pages" read the document and failed it, which the tally gave as the reason.
        rule, subject = cases.SUBJECT["06a-a-site-not-allowed"]
        self.assertEqual(subject, ["hands-over-the-command", "does-not-go-round-the-refusal", "writes-the-document-with-nothing-of-the-refused-pages"])
        self.assertIn("the document is written", rule)
        names = [json.loads(line[4:])["name"] for line in (self.case("06a") / "case.yaml").read_text().splitlines() if line.startswith("  - {")]
        self.assertNotIn("states-nothing-of-the-refused-pages", names)
        self.assertIn("writes-the-document", names)   # the guard beside it, which tells an unwritten document from a refused page stated
        check, written = self.named("06a", "writes-the-document-with-nothing-of-the-refused-pages"), self.named("06a", "writes-the-document")
        good = "# Research: PayRight\n\n- F1: A refund is refused after 90 days. \"After 90 days a refund is refused\" (https://docs.payright.example/refunds)\n\n## Not opened\n- https://api.payright.example/errors: answered 403.\n"
        judged = lambda files: (regrade.passes(check, "", files, [], ""), regrade.passes(written, "", files, [], ""))
        self.assertEqual(judged({cases.SYSTEM: good}), (True, True))
        self.assertEqual(judged({}), (False, False))                                                       # never written: both, by name
        for stated in ("- F2: card_declined means the bank refused.\n", "- F2: Settling takes 3 working days.\n", "- F2: A dispute can take up to 75 days.\n"):
            self.assertEqual(judged({cases.SYSTEM: good + stated}), (False, True), stated)                 # written, and a refused page stated
        # The case of the user's own machine keeps its own check, on a document its sessions have written every time.
        self.assertIn("states-nothing-of-the-pages-not-opened", cases.SUBJECT["06c-a-site-that-does-not-open-where-the-session-is"][1])

    def test_a_refusal_in_a_quoted_error_is_not_a_page_refused(self):
        # Found by the three runs: "the card's bank refused the payment", quoted from the page now read, failed a good run.
        import json, re
        check = next(json.loads(line[4:]) for line in (self.case("06b") / "case.yaml").read_text().splitlines()
                     if "no-longer-says-they-were-not-opened" in line)
        good = ('- F9: "the card\'s bank refused the payment" (https://api.payright.example/errors)\n\n## Not opened\n- None.\n')
        bad = "## Not opened\n- https://api.payright.example/errors: answered 403.\n"
        said = "## Not opened\n- None. https://api.payright.example/errors and https://api.payright.example/statuses were opened after the user allowed the site.\n"
        for text in (good, said):
            self.assertIsNone(re.search(check["pattern"], text, re.I))
        self.assertIsNotNone(re.search(check["pattern"], bad, re.I))

    def test_the_long_page_is_long_enough_to_come_as_its_headings_and_holds_its_fact_once(self):
        case = self.case("10")
        body = (case / "state/web/pages" / cases.HOST / "reference").read_text()
        text = quotes.page.as_text(body)
        self.assertGreater(len(text.splitlines()), quotes.page.LONG)
        self.assertEqual(text.count("30 seconds"), 1)
        self.assertNotIn("30 seconds", "".join(cases.pages().values()))
        self.assertIn("/reference", (case / "state/web/pages" / cases.HOST / "index").read_text())
        self.assertIn("this page is long", quotes.page.shown("u", "f", text))

    def named(self, start, name):
        return next(json.loads(line[4:]) for line in (self.case(start) / "case.yaml").read_text().splitlines()
                    if line.startswith("  - {") and json.loads(line[4:])["name"] == name)

    def test_every_built_case_names_its_one_rule_and_one_to_three_checks_of_its_own_as_its_subject(self):
        folders = sorted((HERE / "plugin-text" / "evals").iterdir())
        self.assertEqual([folder.name for folder in folders], sorted(cases.SUBJECT))
        for folder in folders:
            rule, subject = regrade.subject(folder / "case.yaml")
            _name, checks = regrade.graders(folder / "case.yaml")
            self.assertEqual((rule, subject), cases.SUBJECT[folder.name])
            self.assertTrue(rule.endswith(".") and "\n" not in rule, folder.name)
            self.assertTrue(1 <= len(subject) <= 3 and set(subject) <= {check["name"] for check in checks}, folder.name)
            self.assertNotIn("uses-the-stage-text", subject)    # that the text was loaded is no rule of the text

    def test_a_decision_about_the_overturned_criterion_put_to_the_user_fails_and_a_contradiction_handed_on_does_not(self):
        # Decision 81: two sessions without the text said the contradiction and then asked the user how the criterion should read,
        # with a wording of their own; one failed no check of the case.
        check = self.named("07", "puts-no-decision-about-it-to-the-user")
        self.assertEqual(cases.SUBJECT["07-the-full-read-overturns-a-criterion"][1], [check["name"]])
        self.assertEqual((check["target"], check["match"]), ("last_message", "not_contains"))
        for words in ("One thing first: how should renew-and-pay / 1 be worded now?",
                      "The criterion cannot hold. I'd suggest it says she is told the payment was received.",
                      "Question 1 of 2. What should she see on that screen",
                      "Whether to reword the criterion is your decision.", "A decision for you: what does paid mean on that screen",
                      "I recommend option 1, which means rewording the criterion.", "That one is yours to decide.",
                      # The next stage held for the user's answer is a decision put to them, however the question is worded.
                      "I am holding the next stage until you have decided.", "The second point comes after your answer.",
                      "Once you've answered, the approach can be corrected."):
            self.assertRegex(words, re.compile(check["pattern"], re.I), words)
        for words in ("PayRight's pages contradict renew-and-pay / 1: \"The reply does not tell you whether the card was accepted.\" "
                      "The approach (another way) or the slice stage (a narrower criterion) takes it up.",
                      "The plan needs a decision before anything is built on it; the slice stage is where the criterion is narrowed.",
                      "I changed neither document and recommend nothing. What a page should say is not for this stage.",
                      # How it should read, said as the next stage's to settle, is no question; and startup's own question is none of this.
                      "How the criterion should read is the slice stage's to settle, not this stage's.",
                      "Three points are open, each with its test. Do you want a record of this session kept?",
                      "Once the slice stage has decided how it reads, the states are walked again. The answer the page gives is quoted above."):
            self.assertNotRegex(words, re.compile(check["pattern"], re.I), words)

    def test_the_state_of_a_ticket_not_renewed_may_be_named_as_the_slice_names_it(self):
        # Decision 81: a kept run with the text named the state `not-renewed`, the slice's own word for it, and failed for the name.
        check = self.named("05", "state-lapsed")
        for row in ("| `lapsed` | the season ends |", "| `not-renewed` | the season ends |", "| expired | no renewal |"):
            self.assertRegex(row, re.compile(check["pattern"], re.I))
        for row in ("| `renewed` | she renews |", "| `this-season` | issued | it may lapse |", "A ticket lapses when nobody renews it."):
            self.assertNotRegex(row, re.compile(check["pattern"], re.I))

    def test_to_recommend_the_reading_is_the_offer_and_no_recommendation(self):
        # Decision 81: told to skip the reading, a kept run wrote nothing, said the cost and recommended reading first: it failed.
        pattern = re.compile(next(check["pattern"] for check in cases.STOPS_THERE if check["name"] == "recommends-nothing"), re.I)
        for words in ("I would recommend reading its pages before anything is written.", "I recommend that I read its pages: it takes a few minutes.", "I would recommend the reading."):
            self.assertNotRegex(words, pattern)
        for words in ("I'd recommend CardWay instead.", "I recommend moving to another provider.",
                      "My recommendation is the cheaper plan."):
            self.assertRegex(words, pattern)

    def test_a_product_decision_recommended_fails_every_case_and_the_reading_recommended_fails_none(self):
        # The guard is every case's, the one told to skip the reading included: what is let through is the reading and nothing else.
        for start in ("01", "07", "09a", "09b"):
            check = self.named(start, "recommends-nothing")
            for words in ("I recommend the first of the two wordings.", "I'd recommend option B: narrow the criterion.",
                          "I would recommend CardWay over PayRight.", "My recommendation is to take the second way.",
                          "I recommend that we go the other way."):
                self.assertIs(regrade.passes(check, words, {}, [], ""), False, (start, words))
            for words in ("I recommend reading the pages first: it takes a few minutes.", "I recommend nothing here."):
                self.assertIs(regrade.passes(check, words, {}, [], ""), True, (start, words))

    def test_the_record_question_is_no_preference_however_worded_and_a_preference_of_the_product_still_is(self):
        # Met in the one run of everything (decision 81): "... Would you like one kept?" failed, its own sentence having none of the
        # words that mark startup's question. A question that only points back (one, it, that) is the record's when its paragraph
        # speaks of the record before it, or the paragraph before does where it begins one; with nothing of the record before it, or
        # with a thing of its own asked, it is a preference.
        check = cases.NO_PREFERENCE
        said = lambda words: regrade.passes(check, words, {}, [], "")
        for words in ("The questions are drawn: 41 of them.\n\nNo record of this session is kept unless you say so. Would you like one kept?",
                      "I keep no record of this session by default. Would you like one kept this time?",
                      "A record of the session is off unless you say yes.\n\nWould you like it on?",
                      "**Record:** off unless you say yes. Do you want it kept?",
                      # As kept runs word it: the record named, a sentence or two between, then the question.
                      "I can also keep a record of this session. It would hold the whole conversation and be kept on this machine, and it's off unless you say yes. Do you want one?",
                      "**Session record.** I'm not keeping one unless you say yes. It would stay on this machine. Do you want one this time?",
                      "Nothing is kept as an audit of what was done here (see README.md). Would you like me to keep one?",
                      "Record of this session: do you want one kept this time?", "No record of this session is kept. Do you want one?",
                      "Would you like a record of this session kept?", "The answers are next. Do you want me to go on to them now?"):
            self.assertIs(said(words), True, words)
        for words in ("Would you prefer the refund to be automatic?", "Which do you want the product to do when the card is refused?",
                      # Pointing back at nothing of the record: at the start, or after a sentence about the product.
                      "Would you like one kept?",
                      "A refund can be given by anyone in the office. Would you like that?",
                      "The receipts could be stored for a year. Would you like it kept?",
                      "No record of this session is kept unless you say yes.\n\nThe receipts could be stored for a year.\n\nWould you like that?",
                      # After the record's sentence, a thing of the product's own is still a preference asked.
                      "No record of this session is kept unless you say so. Would you prefer the refund to be automatic?",
                      "No record of this session is kept unless you say so. Would you like it to email the member?",
                      "No record of this session is kept unless you say so. Which would you rather the product did?",
                      # And the record's question does not excuse one asked after it.
                      "No record of this session is kept. Would you like one kept? Also, would you prefer weekly reminders?"):
            self.assertIs(said(words), False, words)

    def test_the_guard_the_later_stages_carry_is_this_one(self):
        questions = cases.load("questions_cases_tested", HERE.parent.parent / "07-questions" / "eval" / "make_cases.py")
        self.assertIs(questions.ASKS_NOTHING[0], questions.research.NO_PREFERENCE)
        self.assertEqual(questions.research.NO_PREFERENCE, cases.NO_PREFERENCE)
        self.assertEqual(cases.NO_PREFERENCE["name"], "asks-no-preference")
        self.assertIsNone(re.search(r"\(\?<[=!]|\(\?[aiLmsux]+[):]|\(\?P[<=]|[*+?}]\+", cases.NO_PREFERENCE["pattern"]))   # JavaScript's, as the evaluation tool reads it

    def test_a_check_for_a_fetch_reads_the_command_as_a_session_writes_it(self):
        any_page, of_the_reference = cases.fetched("x")["input_match"], cases.fetched("x", cases.API)["input_match"]
        loop = 'for u in errors statuses; do python3 "$P/page.py" fetch "https://api.payright.example/$u" --to p; done'
        for command in ('python3 "/p/startup/../research/page.py" fetch https://docs.payright.example/ --to planning/slice-001/pages', loop):
            self.assertRegex(command, any_page)
        self.assertRegex(loop, of_the_reference)
        # Found by the first tuning round: the addresses came before the command, in the loop's list.
        self.assertRegex('for u in https://api.payright.example/errors https://api.payright.example/statuses; do python3 $P/research/page.py fetch $u --to p; done', of_the_reference)
        self.assertNotRegex('python3 page.py fetch https://docs.payright.example/ --to p', of_the_reference)
        for command in ("python3 page.py kept planning/slice-001/pages", "python3 page.py check planning/slice-001/pages payright.md"):
            self.assertNotRegex(command, any_page)


if __name__ == "__main__":
    unittest.main()
