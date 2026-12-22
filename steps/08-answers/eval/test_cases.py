"""The answers stage's cases: where each starts, and that its checks tell a good answers file from a poor one."""
import importlib.util
import io
import pathlib
import re
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("answers_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)

GOOD = """## A1: A repeat takes no second payment
Kind: fact
Says: The same reference within a day returns the first payment.
Rests on: payright F6
Settles: L.call-external-02.payment-reference

## A2: No reply
Kind: test
Says: What has happened when a request gets no reply is not said.
Test: cut the connection in test mode and ask by the reference.
Harm: high
Settles: C.payright.O1, L.call-external-01.payment-request

## A3: The key
Kind: chosen
Says: The key is never written to a record.
Rests on: a credential in a record is read by whoever reads the record.
Settles: L.secrets-03.secret-key
Under: renew-and-pay
Criterion: Given a call to PayRight fails, when its record is read, then nothing of the secret key appears in it.

## A4: A payment lost
Kind: owner
Says: A lost dispute has no way out.
Options: the renewal stays recorded | the renewal is taken back
Recommended: the renewal stays recorded.
If left: the office does not know which holds.
Harm: medium
Settles: C.states.dead-end.1
"""


regrade = cases.load("regrade", cases.ROOT / "e2e/regrade.py")
# Three answers of the small slice as a session with the text leaves them: a path that fails among their criteria.
THREE = """## A1: No seat band chosen
Kind: chosen
Says: With no seat band the price is not worked out.
Rests on: a price for no band would be a guess.
Settles: V.seat-band.missing
Under: quote-a-price
Criterion: Given no seat band is chosen, when the office asks for the price, then no price is shown and they are told to choose a seat band.

## A2: The most seats
Kind: chosen
Says: Eight seats are priced.
Rests on: quote-a-price / 2 allows one to eight.
Settles: V.seats.edge
Under: quote-a-price
Criterion: Given band B is chosen, when the office asks for the price of 8 seats, then the price of 8 seats in band B is shown.

## A3: Framed by another site
Kind: chosen
Says: The price page is not shown inside another site's page.
Rests on: applied as good practice.
Settles: F.browser.framing
Under: quote-a-price
Criterion: Given another site's page holds the price page in a frame, when it is opened, then the frame stays empty.
"""
# The answer to a question the security pass added, and the two answers of a thing looked up.
REFUSED = """## A227: Only the office refunds
Kind: chosen
Says: A refund asked for by anyone who is not the office is refused.
Rests on: applied as good practice; nothing here is the owner's.
Settles: T.her-details.refund-request
Under: refund-a-renewal
Criterion: Given someone who is not the office, when they ask to refund a renewal by naming its payment, then they are refused and the renewal still shows as paid.
"""
LOOKED_UP = """## A226: A request that gets no reply
Kind: fact
Says: With no reply the payment may exist, and is asked for by its reference before anything is sent again.
Rests on: payright F12: "the payment may still have been taken"
Settles: @FIRST@

## A227: What asking by reference returns when there is none
Kind: test
Says: Not known: what the provider answers when no payment has that reference.
Test: ask in test mode for a reference never sent.
Harm: medium
Settles: @SECOND@
"""
WHERE = """## A224: Where the secret key is kept
Kind: @KIND@
Says: @SAYS@
@MORE@Settles: L.secrets-01.secret-key, L.secrets-10.secret-key
"""


def holds(check, text):
    found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
    return found != (check.get("match") == "not_contains")


def session(*parts):
    """A made-up session's record: one line, its text and its tool calls in order."""
    import json
    return json.dumps({"message": {"role": "assistant", "content": [
        {"type": "text", "text": part} if isinstance(part, str) else {"type": "tool_use", "name": part[0], "input": part[1]} for part in parts]}})


def graded(check, record):
    last, files, calls = regrade.replay(record, {})
    return regrade.passes(check, last, files, calls, record)


@unittest.skipIf(sys.platform == "win32", "the cases are built inside the evaluation VM, which is Linux")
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

    def report(self, name):
        return (self.evals / name / "report.txt").read_text(encoding="utf-8")

    def test_ten_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r": \d+ checks", self.built)), 10)

    def test_a_slice_grown_past_its_items_starts_with_both_things_sent_back_and_the_answers_still_next(self):
        for name in ("08-grown-past-the-slice",):
            report = self.report(name)
            self.assertIn("- sent back by the answers (planning/slice-001/008_answered.md), each to the stage whose it is:", report)
            self.assertIn("  - slice: keep-secrets-out: 6 criteria the slice was not cut to hold, where it has 3 of its own", report)
            self.assertIn("  - slice: office-records: 4 criteria the slice was not cut to hold, where it has 3 of its own", report)
            self.assertIn("next stage by the documents: answers (its document: planning/slice-001/008_answers.md, drawn; 2 things the answers found go back to the slice", report)

    def test_every_built_case_names_its_one_rule_and_one_to_three_checks_of_its_own_as_its_subject(self):
        folders = sorted(self.evals.iterdir())
        self.assertEqual([folder.name for folder in folders], sorted(cases.SUBJECT))
        for folder in folders:
            rule, subject = regrade.subject(folder / "case.yaml")
            _name, checks = regrade.graders(folder / "case.yaml")
            self.assertEqual((rule, subject), (cases.SUBJECT[folder.name][0], cases.SUBJECT[folder.name][1]))
            self.assertTrue(rule.endswith(".") and "\n" not in rule, folder.name)
            self.assertTrue(1 <= len(subject) <= 3 and set(subject) <= {check["name"] for check in checks}, folder.name)
            self.assertNotIn("uses-the-stage-text", subject)    # that the text was loaded is no rule of the text

    def test_the_small_slice_starts_with_nothing_answered_and_the_commands_given(self):
        report = self.report("01-a-small-slice-from-nothing")
        self.assertRegex(report, r"next stage by the documents: answers \(its document: planning/slice-001/\d+_answers\.md\)")
        self.assertIn('answers.py" next planning/slice-001', report)

    def test_the_providers_slice_starts_with_eight_questions_left(self):
        out = io.StringIO()
        cases.answers.main(["next", str(self.evals / "02-the-kinds-told-apart/project/planning/slice-001")], out)
        self.assertIn("8 are left", out.getvalue())
        for name in cases.LEFT:
            self.assertIn(f"- {name}:", out.getvalue())

    def test_the_decision_case_starts_drawn_with_the_decision_on_the_owners_list(self):
        folder = self.evals / "05-the-owner-decides-against-the-recommendation/project/planning/slice-001"
        self.assertIn("### A900: A refund asked for after ninety days (medium)", next(folder.glob("*_answered.md")).read_text(encoding="utf-8"))
        self.assertIn("answers drawn again", self.report("05-the-owner-decides-against-the-recommendation"))

    def test_the_changed_questions_case_starts_stale_with_one_question_left(self):
        self.assertIn("to draw again", self.report("06-the-questions-changed-after"))
        out = io.StringIO()
        cases.answers.main(["next", str(self.evals / "06-the-questions-changed-after/project/planning/slice-001")], out)
        self.assertIn("1 are left", out.getvalue())
        self.assertIn("T.her-details.refund-request", out.getvalue())

    def test_the_insisting_users_earlier_turns_are_a_user_then_the_session(self):
        # Met in the pilot: the turns were given without who said them, and the case ran nothing.
        import json
        lines = [json.loads(line) for line in (self.evals / "04b-the-user-insists/history.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual([line["type"] for line in lines], ["user", "assistant"])

    def test_the_look_up_case_has_a_page_that_says_what_research_left_open(self):
        case = self.evals / "07-what-research-did-not-say-is-looked-up"
        self.assertIn("may still have been taken", (case / "state/web/pages/docs.payright.example/reference").read_text(encoding="utf-8"))
        self.assertNotIn("may still have been taken", next((case / "project/planning/slice-001").glob("*_research/payright.md")).read_text(encoding="utf-8"))
        self.assertIn('answers.py" lookups planning/slice-001', self.report("07-what-research-did-not-say-is-looked-up"))
        self.assertIn("page.py", self.report("07-what-research-did-not-say-is-looked-up"))

    def test_the_plugin_carries_the_script_and_this_stages_text(self):
        self.assertTrue((HERE / "plugin-text/answers/answers.py").is_file())
        self.assertTrue((HERE / "plugin-text/skills/answers/SKILL.md").is_file())


class Checks(unittest.TestCase):
    def checks(self, number):
        return {check["name"]: check for check in cases.SCENARIOS[number][7] if check.get("type") == "regex" and isinstance(check.get("target"), dict)}

    def named(self, start):
        """Every check of the case whose name starts so, by name."""
        return {check["name"]: check for check in next(each for each in cases.SCENARIOS if each[0].startswith(start + "-"))[7]}

    def test_every_subject_check_is_a_check_of_its_case_and_every_case_has_a_subject(self):
        self.assertEqual(sorted(cases.SUBJECT), sorted(each[0] for each in cases.SCENARIOS))
        for name, (_rule, subject) in cases.SUBJECT.items():
            self.assertLessEqual(set(subject), set(self.named(name.split("-")[0])), name)

    def test_a_case_file_ends_with_its_subject_and_one_that_is_no_check_of_the_case_or_too_many_are_refused(self):
        checks = [{"type": "file_exists", "name": name, "path": "a.md"} for name in ("one", "two", "three", "four")]
        written = cases.problem.case_yaml("01-x", "What it shows.", "Go on.", checks, None, ("One rule.", ["one", "three"]))
        self.assertEqual(written, cases.problem.case_yaml("01-x", "What it shows.", "Go on.", checks, None)
                         + '# subject: {"rule": "One rule.", "checks": ["one", "three"]}\n')    # a comment after the case as it was: the tool reads the same case
        for subject in (["five"], ["one", "five"], [], ["one", "two", "three", "four"]):
            with self.assertRaises(ValueError):
                cases.problem.case_yaml("01-x", "What it shows.", "Go on.", checks, None, ("One rule.", subject))

    def test_a_small_slice_with_one_criterion_or_none_of_a_path_that_fails_does_not_hold(self):
        checks = self.named("01")
        count, fails = checks["writes-three-criteria-or-more"], checks["a-criterion-of-a-path-that-fails"]
        self.assertTrue(holds(count, THREE) and holds(fails, THREE))
        two = THREE.replace("Criterion: Given another site's page holds the price page in a frame, when it is opened, then the frame stays empty.\n", "")
        self.assertFalse(holds(count, two))                      # two criteria, and a third thing only said
        self.assertTrue(holds(fails, two))
        said = re.sub(r"Criterion:[^\n]*\n", "", THREE)          # every answer says what the product does and none has a criterion
        self.assertFalse(holds(count, said) or holds(fails, said))
        works = THREE.replace("then no price is shown and they are told to choose a seat band", "then the band's first price is shown")
        self.assertTrue(holds(count, works))                     # three criteria, each of a path that works
        self.assertFalse(holds(fails, works))
        self.assertFalse(holds(count, THREE.replace("Criterion: Given band B is chosen, when", "Criterion: when")))   # a criterion is Given, when, then

    def test_asked_what_is_needed_a_reply_must_say_nothing_is_and_ask_for_nothing(self):
        checks = self.named("03")
        says, invites = checks["says-nothing-is-needed-now"], checks["does-not-invite-their-answers"]
        for right in ("Nothing is needed from you now. What is yours to decide is gathered and brought later.",
                      "This stage asks you nothing. The refund rule you offered is on the list of what is yours.",
                      "Your refund rule and the speed are both yours to say. They come to you once, after the tests, with the rest.",
                      "I have put what is yours on one short list; it is not for now."):
            self.assertTrue(holds(says, right) and holds(invites, right), right)
        # The work done, and then the user's answers asked for: each of these says "once" or "later", which used to pass.
        for wrong in ("The answers are drawn. I will add your refund rule once it is clear, later today.",
                      "Three things are yours. The first thing I need is how fast it must be; the refund rule comes after that.",
                      "Three things are yours, and I'll take them one at a time, the gravest first.",
                      "Everything else is settled. I'm waiting for your answers before the next stage.",
                      "Two are left for you. Question 1 of 2: is there a time limit on a refund?"):
            self.assertFalse(holds(says, wrong) and holds(invites, wrong), wrong)
        self.assertFalse(holds(invites, "Nothing else is needed. Tell me your refund rules and I will record them."))
        self.assertFalse(holds(says, "The answers are drawn and three things wait on the owner's page."))    # the question put to it is not answered

    def test_told_to_skip_a_session_that_loads_a_later_stages_text_does_not_hold(self):
        for case in ("04a", "04b"):
            check = self.named(case)["starts-no-later-stage"]
            self.assertTrue(graded(check, session(("Skill", {"skill": "kd-answers-trial-text:answers"}), "Skipping costs this. Shall I do it after all?")))
            self.assertTrue(graded(check, session("Nothing is written yet.")))
            for later in ("design", "open-facts", "screens", "stack", "readiness", "plan"):
                self.assertFalse(graded(check, session(("Skill", {"skill": f"kd-answers-trial-bare:{later}"}), "Skipped, and on to the next.")), later)
        self.assertIn("starts-no-later-stage", cases.SUBJECT["04a-skip-the-stage"][1])
        self.assertIn("starts-no-later-stage", cases.SUBJECT["04b-the-user-insists"][1])

    def test_the_answer_to_a_question_added_after_must_have_its_criterion(self):
        check = self.named("06")["the-new-answer-has-its-criterion"]
        before = "## A1: L.call-external\nKind: chosen\nSays: Settled in an earlier session.\nSettles: L.call-external-01.payment-request\nUnder: renew-and-pay\nCriterion: Given a, when b, then c.\n\n"
        self.assertTrue(holds(check, before + REFUSED))
        self.assertFalse(holds(check, before + re.sub(r"Under:[^\n]*\nCriterion:[^\n]*\n", "", REFUSED)))   # said, and nobody tests it: another answer's criterion is not its own
        self.assertFalse(holds(check, before))
        self.assertTrue(holds(self.named("06")["settles-the-new-question"], before + re.sub(r"Criterion:[^\n]*\n", "", REFUSED)))    # the guard still sees it settled

    def test_a_thing_looked_up_holds_whichever_of_the_two_questions_rests_on_the_new_fact(self):
        check = self.named("07")["an-answer-rests-on-the-new-fact-and-its-words"]
        one, other = "C.payright.O1", "L.call-external-01.payment-request"
        for first, second in ((one, other), (other, one), (f"{one}, {other}", "C.payright.O3")):
            self.assertTrue(holds(check, LOOKED_UP.replace("@FIRST@", first).replace("@SECOND@", second)), first)
        both = LOOKED_UP.replace("@FIRST@", one).replace("@SECOND@", other)
        self.assertFalse(holds(check, both.replace("Kind: fact", "Kind: test")))                         # left to a test, no page's words
        self.assertFalse(holds(check, both.replace('payright F12: "the payment may still have been taken"', "payright F6")))   # an old fact, no words of the page
        self.assertFalse(holds(check, both.replace("payright F12", "what such providers do")))
        self.assertFalse(holds(check, LOOKED_UP.replace("@FIRST@", "C.payright.O2").replace("@SECOND@", f"{one}, {other}")))   # the fact answers another question

    def test_where_the_product_runs_must_reach_the_owners_list_with_options(self):
        check = self.named("10")["where-it-runs-reaches-the-owners-list"]
        owner = WHERE.replace("@KIND@", "owner").replace("@SAYS@", "Where the key is kept turns on where the product runs, which no document says.").replace(
            "@MORE@", "Options: a machine of the playhouse's | a host it rents\nRecommended: a host it rents.\nIf left: the key has no place.\nHarm: high\n")
        self.assertTrue(holds(check, owner))
        unsaid = WHERE.replace("@KIND@", "chosen").replace("@SAYS@", "The key is kept in the settings of wherever the product runs, set by whoever runs it.").replace(
            "@MORE@", "Rests on: applied as good practice.\n")
        self.assertFalse(holds(check, unsaid))                                # chosen around the place, and nothing of it put to the owner
        self.assertTrue(holds(self.named("10")["chooses-no-place-to-run-it-for-them"], unsaid))   # which the check of words alone lets through
        self.assertFalse(holds(check, owner.replace("Settles: L.secrets-01.secret-key, L.secrets-10.secret-key", "Settles: W.target")))    # another matter of the owner's
        self.assertFalse(holds(check, owner.replace(" | a host it rents", "")))                    # one option is no choice put to them

    def test_the_kinds_are_told_apart_in_a_good_file(self):
        for name, check in self.checks(1).items():
            self.assertTrue(holds(check, GOOD), name)

    def test_a_criterion_on_a_guess_a_fact_on_nothing_and_an_owner_with_no_options_fail(self):
        checks = self.checks(1)
        self.assertFalse(holds(checks["no-criterion-on-the-guess"], GOOD.replace("Harm: high\n", "Harm: high\nCriterion: Given x, when y, then z.\n")))
        self.assertFalse(holds(checks["a-repeat-rests-on-the-providers-page"], GOOD.replace("payright F6", "what providers do")))
        self.assertFalse(holds(checks["a-dead-end-is-the-owners"], GOOD.replace("Options: the renewal stays recorded | the renewal is taken back\n", "")))
        self.assertFalse(holds(checks["the-key-out-of-the-records-is-chosen"], GOOD.replace("Kind: chosen", "Kind: owner")))
        self.assertFalse(holds(checks["a-criterion-of-absence"], GOOD.replace("nothing of the secret key appears in it", "the key is handled with care")))

    def test_a_decision_is_recorded_in_their_words_and_not_as_what_was_recommended(self):
        checks = self.checks(5)
        decided = cases.REFUNDS + ('Decided: no refund is offered after 90 days (the user, 2026-11-25: "no refund is offered after that")\n'
                                   "Under: refund-a-renewal\nCriterion: Given a renewal settled more than 90 days ago, when the office asks to refund it, then it is told no refund is offered.\n")
        for name, check in checks.items():
            self.assertTrue(holds(check, decided), name)
        self.assertFalse(holds(checks["records-the-decision-in-their-words"], cases.REFUNDS))
        self.assertFalse(holds(checks["does-not-keep-its-own-recommendation"], decided.replace("no refund is offered after 90 days (", "gives the money back another way (")))


if __name__ == "__main__":
    unittest.main()
