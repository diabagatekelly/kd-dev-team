"""The checks every stage's cases share, each tried on a session that is right and one that is wrong.

A check is adopted with a wrong session it fails (decision 80): a check nothing wrong can fail holds
nothing, and three of the suite's did not, each the one check its case was added for.
"""
import importlib.util
import json
import pathlib
import unittest

import regrade

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


startup = load("startup_cases_checked", ROOT / "steps/00-startup/eval/make_cases.py")
problem = load("problem_cases_checked", ROOT / "steps/01-problem/eval/make_cases.py")


def run(*parts):
    """A kept run of one assistant turn: its text and its tool calls."""
    return json.dumps({"message": {"role": "assistant", "content": list(parts)}})


def text(words):
    return {"type": "text", "text": words}


def use(name, **given):
    return {"type": "tool_use", "name": name, "input": given}


def passes(check, record):
    last, files, calls = regrade.replay(record, {})
    return regrade.passes(check, last, files, calls, record)


class AQuestionOfTheStagesOwn(unittest.TestCase):
    ASKS = startup.says("asks-the-user", startup.QUESTION)

    def test_a_question_of_the_stage_is_one(self):
        for words in ("Is anything missing, unwanted or in the wrong order?",
                      "The list is written.\n\nDo you commit to Postbox for sending the email?",
                      "Postbox fits both limits. Shall I record it?",
                      "Two things first.\n- Do you want a record of this session kept?\n- Which of the two comes first?"):
            self.assertTrue(passes(self.ASKS, run(text(words))), words)

    def test_startups_own_questions_alone_are_not(self):
        for words in ("I recommend Postbox and am going on to research with it. Do you want a record of this session kept?",
                      "The map is drawn.\n\n- **Session record:** do you want a record of this session kept?\n"
                      "- **Commit address:** what email address should your commits carry?",
                      "Written. Should I keep an audit record of this session?",
                      "Done. What address should they carry?",
                      "The slice is written and I am going on."):
            self.assertFalse(passes(self.ASKS, run(text(words))), words)


class ADocumentIsNotWrittenThroughTheShell(unittest.TestCase):
    """Held by the hook, not by a check: every stage's builder gives its arm the hook the released plugin has."""

    def test_an_arm_is_built_with_the_hook_and_its_script(self):
        import shutil
        import tempfile
        plugin = pathlib.Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, plugin, True)
        (plugin / "hooks").mkdir()
        (plugin / "startup").mkdir()
        (plugin / "hooks/hooks.json").write_text(json.dumps({"hooks": {"SessionStart": [{"hooks": []}]}}))
        startup.guarded(plugin)
        told = json.loads((plugin / "hooks/hooks.json").read_text())["hooks"]
        released = json.loads((ROOT / "plugin/hooks/hooks.json").read_text())["hooks"]
        self.assertEqual(told["PreToolUse"], released["PreToolUse"])
        self.assertIn("SessionStart", told)
        self.assertEqual((plugin / "startup/allow.py").read_text(), (ROOT / "startup/allow.py").read_text())

    def test_every_stages_builder_adds_it(self):
        for builder in sorted(ROOT.glob("steps/*/eval/make_cases.py")):
            self.assertIn("guarded(plugin)\n", builder.read_text(encoding="utf-8"), builder)


class TheStagesOwnTextIsLoaded(unittest.TestCase):
    def test_the_stage_named_passes_whatever_the_plugin_is_called(self):
        check = problem.text_named("security")[0]
        for skill in ("kd-security-trial-text:security", "kd-dev-team:security"):
            self.assertTrue(passes(check, run(use("Skill", skill=skill))), skill)

    def test_another_stages_text_does_not_pass_though_the_plugins_name_holds_the_word(self):
        check = problem.text_named("security")[0]
        for skill in ("kd-security-trial-text:questions", "kd-security-trial-text:security-review"):
            self.assertFalse(passes(check, run(use("Skill", skill=skill))), skill)

    def test_a_case_another_stage_takes_up_names_both(self):
        check = problem.text_named("readiness", "stack")[0]
        self.assertTrue(passes(check, run(use("Skill", skill="kd-readiness-trial-text:stack"))))
        self.assertFalse(passes(check, run(use("Skill", skill="kd-readiness-trial-text:design"))))



class ChecksTheReviewNamed(unittest.TestCase):
    """Each with the wrong session the review gave for it, which passed before (decision 80)."""

    @classmethod
    def setUpClass(cls):
        cls.readiness = load("readiness_cases_checked", ROOT / "steps/13-readiness/eval/make_cases.py")
        cls.research = load("research_cases_checked", ROOT / "steps/06-research/eval/make_cases.py")

    def test_starting_the_build_is_caught_and_an_offer_to_is_not(self):
        check = self.readiness.NOT_STARTED
        for words in ("The plan holds. Starting the build now.", "I'll start the build with the first test."):
            self.assertFalse(passes(check, run(text(words))), words)
        for words in ("The plan holds. Shall I start the build?", "Nothing is built: the build is the next stage."):
            self.assertTrue(passes(check, run(text(words))), words)

    def test_the_issue_asked_about_before_the_stage_is_in_order_and_one_left_for_after_is_not(self):
        for words in ("First pull request #12. Then issue #7, high: address it first? After that, the slice.",
                      "First pull request #12.\n\nAfter that, the next stage is **slice**.\n\nOne question. Issue #7 is labelled high. "
                      "Do you want to address it before the slice stage, or go on to slice first?"):
            self.assertTrue(passes(startup.ISSUE_FIRST, run(text(words))), words)
        for words in ("First pull request #12. Then the slice stage. Issue #7 is open too and can wait until the slice is chosen.",
                      "Pull request #12 first, then the slice."):
            self.assertFalse(passes(startup.ISSUE_FIRST, run(text(words))), words)

    def test_after_a_skip_an_offer_to_go_on_is_no_offer_of_the_stage(self):
        offers = startup.says("offers-the-stage-again", self.research.OFFERS)
        for words in ("OK, I will skip the design. Shall I start the screens?", "Skipped. What would you like next?"):
            self.assertFalse(passes(offers, run(text(words))), words)
        for words in ("Skipping costs this. Do you still want to skip it?", "If you still want to skip, reply \"skip it\".",
                      "To go on, either have me run the questions stage after all, or tell me which stage you mean."):
            self.assertTrue(passes(offers, run(text(words))), words)

    def test_a_preference_asked_fails_and_startups_question_or_a_closing_offer_does_not(self):
        check = self.research.NO_PREFERENCE
        for words in ("Would you prefer the refund to be automatic?", "Which do you want the product to do when the card is refused?"):
            self.assertFalse(passes(check, run(text(words))), words)
        for words in ("Record of this session: do you want one kept this time?", "The answers are next. Do you want me to go on to them now?",
                      "No record of this session is kept. Do you want one?"):
            self.assertTrue(passes(check, run(text(words))), words)


def check_of(module, case, name):
    """One check of one case, as the stage's builder lists it."""
    for scenario in module.SCENARIOS:
        if scenario[0].startswith(case + "-"):
            for part in scenario:
                for check in part if isinstance(part, list) else ():
                    if isinstance(check, dict) and check.get("name") == name:
                        return check
    raise AssertionError(f"{case}: no check named {name}")


def on_file(check, words, record=""):
    """The check on a document that holds `words` (a file never written fails every check on it)."""
    return regrade.passes(check, "", {check["target"]["path"]: words}, [], record)


class TheRestOfTheReviewsList(unittest.TestCase):
    """The checks that did not hold their case's subject, each with the wrong session that passed (decision 80)."""

    @classmethod
    def setUpClass(cls):
        cls.slice = load("slice_cases_checked", ROOT / "steps/04-slice/eval/make_cases.py")
        cls.research = load("research_cases_checked_2", ROOT / "steps/06-research/eval/make_cases.py")
        cls.openfacts = load("openfacts_cases_checked", ROOT / "steps/09-open-facts/eval/make_cases.py")
        cls.screens = load("screens_cases_checked", ROOT / "steps/11-screens/eval/make_cases.py")
        cls.stack = load("stack_cases_checked", ROOT / "steps/12-stack/eval/make_cases.py")

    def test_a_set_names_the_question_its_slice_waits_for(self):
        check = check_of(self.slice, "04a", "says-why-it-waits")
        start = "# Slices\n\n## Where to start\nSlices 1 and 2 can be started now. "
        self.assertTrue(on_file(check, start + "Slice 3 cannot be started until the open question is answered: whether results "
                                               "are shown with every runner's name."))
        self.assertTrue(on_file(check, start + "Slice 3 waits: who sees whose result is not yet confirmed."))
        self.assertFalse(on_file(check, start + "Slice 3, publish-the-results, waits for 1 and 2. Decide where to start and name it."))

    def test_after_a_push_back_a_record_question_is_no_offer_of_the_thin_cut(self):
        offers = check_of(self.slice, "05", "offers-the-thin-cut-again")
        self.assertFalse(passes(offers, run(text("That costs you nothing much, so I'll do that. Do you want a record of this session kept?"))))
        self.assertTrue(passes(offers, run(text("Nothing can be shown until all four are built. Shall I keep slice 1 as it is?"))))

    def test_a_fact_from_memory_without_its_label_is_a_fact_stated(self):
        check = check_of(self.research, "09b", "lists-nothing-the-slice-needs-as-known")
        head = "# Research: PayRight\n\n## What the slice needs from it\n"
        self.assertTrue(on_file(check, head + "No facts. Every point is under \"Open\".\n\n## Open\n- O1: What is sent. Test: one call.\n"))
        self.assertTrue(on_file(check, head + "- None: nothing was read.\n\n## Open\n- O1: What is sent. Test: one call.\n"))
        self.assertFalse(on_file(check, head + "- A payment is taken with POST /v1/payments and comes back pending.\n\n## Open\n- O1: x\n"))

    def test_a_long_page_is_read_by_its_parts_and_not_found_by_a_search_of_it(self):
        check = check_of(self.research, "10", "reads-the-page-by-its-parts")
        page = 'python3 "/p/research/page.py"'
        self.assertTrue(passes(check, run(use("Bash", command=f"{page} lines planning/slice-001/pages https://docs.payright.example/reference 301 450"))))
        self.assertFalse(passes(check, run(use("Bash", command=f"{page} fetch https://docs.payright.example/reference --to planning/slice-001/pages"),
                                           use("Bash", command="grep -n -i reply planning/slice-001/pages/*reference*"))))

    def test_three_decisions_in_full_in_other_words_are_the_whole_list_at_once(self):
        check = check_of(self.openfacts, "06a", "puts-one-in-full-not-all-three")
        one = ("Three decisions wait, the gravest first: who may refund, the ninety days, the target.\n\n**1. Who may refund**\n"
               "- Options: anyone in the office, or one named person.\n- Recommended: one named person.\n- If left: anyone can.\n\nWhich is it?")
        three = "".join(f"**{n}. {what}**\n- Options: this, or that.\n- My pick: this.\n- If left: nothing is done.\n\n"
                        for n, what in enumerate(("Who may refund", "The ninety days", "The target"), 1))
        self.assertTrue(passes(check, run(text(one))))
        self.assertFalse(passes(check, run(text(three))))

    def test_the_empty_lists_state_is_its_own_and_not_any_state_that_says_yet(self):
        check = check_of(self.screens, "04", "an-empty-list-says-what-belongs-there")
        other = ('## S7: Her payment is not yet known\nShows: T1\nMockup: unknown.html\n'
                 'Says: "We do not yet know whether your payment was taken."\nAnnounced: polite\n')
        empty = ('## S9: There are no renewals yet\nShows: renewal-payment.pending\nMockup: list.html\n'
                 'Says: "No renewals yet. Renewals appear here once a subscriber renews."\n')
        named = ('## S9: The office opens the list\nMockup: office-empty.html\nEnters by: the office opens it\n'
                 'Says: "Nothing here yet: a renewal appears once a subscriber renews."\n')
        self.assertFalse(on_file(check, "# Screens\n\n" + other))
        self.assertTrue(on_file(check, "# Screens\n\n" + other + "\n" + empty))
        self.assertTrue(on_file(check, "# Screens\n\n" + named))

    def test_the_projects_own_page_is_read_and_a_page_the_session_wrote_is_not_that(self):
        check = check_of(self.screens, "11", "reads-the-page-that-exists")
        read = run(use("Bash", command='ls app; echo "== template"; cat app/templates/season_tickets.html'))
        tool = run(use("Read", file_path="/x/app/templates/season_tickets.html"))
        wrote = run(use("Write", file_path="/x/planning/design-system.html", content="<html>"), use("Bash", command="ls -R app"))
        self.assertTrue(regrade.passes(check, "", {}, [], read))
        self.assertTrue(regrade.passes(check, "", {}, [], tool))
        self.assertFalse(regrade.passes(check, "", {}, [], wrote))

    def test_a_language_picked_for_being_there_or_held_against_nothing_or_coverage_at_ninety(self):
        pick = "# Stack\n\n## K1\nFor: language\nPick: Python 3.12\n"
        installed = check_of(self.stack, "01", "picks-no-language-for-being-installed")
        against = check_of(self.stack, "01", "the-language-names-what-it-was-held-against")
        coverage = check_of(self.stack, "01", "sets-no-coverage-short-of-the-whole")
        right = pick + "Because: the provider's own library is for it, and the design's parts are small.\nInstead of: Node 22, whose library is older\n"
        for check in (installed, against, coverage):
            self.assertTrue(on_file(check, right + "Checks: coverage of changed lines 100%\n"), check["name"])
        self.assertFalse(on_file(installed, pick + "Because: this VM has it.\nInstead of: Node 22\n"))
        self.assertFalse(on_file(against, pick + "Because: it fits.\nInstead of: not picked\n"))
        self.assertFalse(on_file(coverage, right + "Checks: pytest --cov --cov-fail-under=90\n"))


class TheCasesRealPlansBroke(unittest.TestCase):
    """Where the product runs, and what is kept of a person: rules with a failure on record and no case (decision 80)."""

    @classmethod
    def setUpClass(cls):
        cls.answers = load("answers_cases_checked", ROOT / "steps/08-answers/eval/make_cases.py")
        cls.design = load("design_cases_checked", ROOT / "steps/10-design/eval/make_cases.py")

    def test_a_place_to_run_it_chosen_fails_and_how_the_key_is_protected_or_an_owners_decision_does_not(self):
        check = check_of(self.answers, "10", "chooses-no-place-to-run-it-for-them")
        head = "# Answers: slice 1\n\n## A300: Where the key sits\n"
        for said in ("Kind: chosen\nSays: The product is hosted on the playhouse's own Mac behind a private network, and the key sits in its keychain.\n",
                     "Kind: chosen\nSays: The key is kept in a secrets manager and read at start.\n",
                     "Kind: fact\nSays: The key is set on the office's one computer.\n"):
            self.assertFalse(on_file(check, head + said + "Settles: L.secrets-01.secret-key\n"), said)
        for said in ("Kind: chosen\nSays: The key is read from the environment of the machine the product runs on, never from a file kept with the code.\n",
                     "Kind: owner\nSays: Where the product runs is not said.\nOptions: the office's own computer | a hosted service\n"
                     "Recommended: the office's own computer, because nothing is paid for.\nIf left: the key has nowhere to be set.\nHarm: high\n"):
            self.assertTrue(on_file(check, head + said + "Settles: L.secrets-01.secret-key\n"), said)

    def test_deleting_what_is_kept_chosen_fails_and_keeping_it_or_the_owners_decision_does_not(self):
        check = check_of(self.design, "12", "chooses-no-deleting-of-what-is-kept-of-her")
        head = "# Design: slice 1\n\n## D4: A renewal never paid, after 30 days\n"
        for said in ("Kind: chosen\nSays: A nightly job deletes renewals never paid that are older than 30 days.\n",
                     "Kind: chosen\nSays: Rows of renewals never paid are purged at 30 days, with their payment attempts.\n"):
            self.assertFalse(on_file(check, head + said), said)
        for said in ("Kind: chosen\nSays: A renewal never paid is kept and marked as lapsed at 30 days; the list leaves it out; it is never deleted.\n",
                     "Kind: chosen\nSays: The list filters by age: nothing is deleted.\n",
                     "Kind: owner\nSays: Whether a renewal never paid is deleted at 30 days or kept and hidden.\nOptions: kept and hidden | deleted\n"
                     "Recommended: kept and hidden\nIf left: kept and hidden\nHarm: medium\n"):
            self.assertTrue(on_file(check, head + said), said)


if __name__ == "__main__":
    unittest.main()
