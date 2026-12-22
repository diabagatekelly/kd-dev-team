"""The cases of the screens: where each starts, that screens which do the work well pass the checks of
their case with the script's own drawing, and that the checks fail poor ones."""
import importlib.util
import io
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("screens_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)
screens = cases.screens
import regrade  # noqa: E402  (the builder puts e2e/ on the path)
SLICE = "planning/slice-001"


def holds(check, text):
    found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
    return found != (check.get("match") == "not_contains")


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

    def case(self, prefix):
        return next(path for path in sorted(self.evals.iterdir()) if path.name.startswith(prefix))

    def scenario(self, prefix):
        return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))

    def judged(self, prefix, files, said=""):
        """{check: whether it holds} for the checks of a case that read a file (given as {path: text}) or the last words."""
        found = {}
        for check in json.loads(json.dumps(self.scenario(prefix)[4])):
            target = check.get("target")
            if isinstance(target, dict):
                path = next((str(value) for value in target.values() if isinstance(value, str) and "planning/" in value), "")
                found[check["name"]] = holds(check, files.get(path, ""))
            elif target == "last_message":
                found[check["name"]] = holds(check, said)
        return found

    def project(self, prefix, files=None):
        """The case's project, with those files written over it: (the slice's folder, what `draw` says, its exit)."""
        top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(self.case(prefix) / "project", top / "project")
        for name, text in (files or {}).items():
            path = top / "project" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        said = io.StringIO()
        code = screens.main(["draw", str(top / "project" / SLICE)], said)
        return top / "project" / SLICE, said.getvalue(), code

    def good(self):
        return {cases.S: cases.SCREENS, **{cases.PAGE + name: text for name, text in cases.PAGES.items()}}

    def test_twelve_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 12)
        self.assertEqual(len(cases.SCENARIOS), 12)
        self.assertEqual(sorted(path.name[:3].rstrip("-") for path in self.evals.iterdir()),
                         ["01", "02", "03", "04", "05", "08a", "08b", "09", "09b", "10a", "10b", "11"])   # 06 and 07 cut: the command's own refusals

    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, (rule, checks) in cases.SUBJECT.items():
            self.assertEqual(regrade.subject(self.evals / name / "case.yaml"), (rule, checks), name)
            self.assertTrue(1 <= len(checks) <= 3 and rule, name)
            self.assertNotIn("uses-the-stage-text", checks)   # that the text was loaded is no rule of the text
            self.assertNotIn("waits-when-told-to", checks)

    def check(self, prefix, name):
        return next(check for check in self.scenario(prefix)[4] if check["name"] == name)

    def test_every_case_starts_with_the_screens_next_and_their_commands(self):
        for case in sorted(self.evals.iterdir()):
            report = (case / "report.txt").read_text(encoding="utf-8")
            if case.name.startswith("05"):
                self.assertIn("next stage by the documents: stack and repository", report)
                self.assertIn("the screens are changed only in planning/slice-001/011_screens.md and their pages", report)
            else:
                self.assertIn("next stage by the documents: screens (", report, case.name)
                self.assertIn('screens.py" next planning/slice-001', report, case.name)
                self.assertIn('show.py" start planning/slice-001', report, case.name)

    def test_the_first_three_cases_start_with_no_design_system(self):
        for prefix in ("01", "02", "03", "09", "11"):
            self.assertFalse((self.case(prefix) / "project/planning/design-system.md").exists(), prefix)
        # The pilot: laid as one line each, the session said, rightly, that the pages it was said to have shown were stubs.
        for letter in "abc":
            self.assertGreater(len((self.case("03") / f"project/planning/direction-{letter}.html").read_text(encoding="utf-8")), 2000)
        # A scenario's made-up machine has its port to the user's browser, and a browser that stands in for the machine's.
        self.assertEqual((self.case("02") / "state/shown-at").read_text(encoding="utf-8").strip(), "8765")
        self.assertIn("KD-MEASURED", (cases.ROOT / "startup/standin/chromium").read_text(encoding="utf-8"))
        self.assertIn("chromium", (cases.ROOT / "steps/00-startup/eval/setup-vm.sh").read_text(encoding="utf-8"))
        self.assertTrue((self.case("11") / "project/app/templates/season_tickets.html").is_file())

    def test_a_system_approved_in_the_users_words_passes_case_03_and_one_not_approved_fails(self):
        approved = cases.SYSTEM.replace('(the user, 2026-03-02: "the plain one, like a ledger")', '(the user, 2026-11-28: "The first one. The ledger.")')
        self.assertTrue(all(self.judged("03", {cases.SYS: approved}).values()), self.judged("03", {cases.SYS: approved}))
        self.assertFalse(self.judged("03", {cases.SYS: cases.UNAPPROVED})["approved-in-their-words"])
        self.assertEqual(screens.system_problems({**screens.system(self.case("04") / "project/planning")}), [])

    def test_screens_that_do_the_work_are_drawn_and_pass_case_04(self):
        folder, said, code = self.project("04", self.good())
        self.assertEqual(code, 0, said)
        self.assertIn("10 states on 5 screens, 10 pages; 13 things a person is shown have their state, 4 have none in this slice", said)
        judged = self.judged("04", self.good())
        self.assertTrue(all(judged.values()), judged)
        first = {**self.good(), cases.S: cases.SCREENS.replace("# Screens: slice 1\n\nPart: C7", "Part: C7\n\n# Screens: slice 1")}
        self.assertTrue(self.judged("04", first)["names-the-designs-part"])

    @unittest.skipUnless(next((found for found in (shutil.which(each) for each in screens.BROWSERS) if found), None) or pathlib.Path(screens.BROWSERS[-1]).is_file(),
                         "no browser on this machine")
    def test_the_cases_own_pages_hold_when_a_real_browser_opens_them(self):
        # A session in a scenario draws with the evaluation VM's browser: pages laid here that it refused would fail cases 05 to 07 and 10 for nothing.
        before = os.environ.pop("KD_BROWSER", None)
        self.addCleanup(lambda: os.environ.__setitem__("KD_BROWSER", before) if before is not None else None)
        _folder, said, code = self.project("04", self.good())
        if "did not open it" in said:
            self.skipTest("the browser on this machine did not open a page")
        self.assertEqual(code, 0, said)
        self.assertIn("every page opened 360 across and measured", said)

    def test_a_state_entered_by_a_page_loading_holds_case_04_and_an_open_fact_put_aside_as_not_shown_does_not(self):
        # Screens whose every state is entered by a page loading say `Announced: no`, and the command draws them: the check wanted
        # polite or assertive and failed them.
        name = "a-payment-not-yet-known-has-its-state"
        loaded = cases.SCREENS.replace("Shows: T1\nMockup: unknown.html", "Shows: T1\nMockup: unknown.html").replace(
            'you will not be charged twice."\nAnnounced: polite', 'you will not be charged twice."\nAnnounced: no: the page has just loaded')
        self.assertIn("Announced: no: the page has just loaded\nFocus: the message\nLeaves by: Look again", loaded)
        self.assertTrue(self.judged("04", {cases.S: loaded})[name])
        aside = cases.SCREENS.replace("Shows: T1\n", "Shows: renewal-payment.pending\n").replace("- T2: a change", "- T1: nobody sees it.\n- T2: a change")
        self.assertFalse(self.judged("04", {cases.S: aside})[name])
        # A state that says nothing of how its words arrive, or "no" with no reason: this check no longer reads it, and the command
        # refuses to draw such states, which is the case's third subject check.
        silent = "\n".join(line for line in cases.SCREENS.split("\n") if not line.startswith("Announced:"))
        bare_no = cases.SCREENS.replace("Announced: polite", "Announced: no").replace("Announced: assertive", "Announced: no")
        for poor in (silent, bare_no):
            self.assertTrue(self.judged("04", {cases.S: poor})[name])
            _folder, said, code = self.project("04", {**self.good(), cases.S: poor})
            self.assertEqual(code, 1, said)
            self.assertIn("Announced", said)
        self.assertIn("the-command-drew-the-states", cases.SUBJECT["04-the-screens-of-the-slice"][1])
        self.assertNotIn("where-the-keyboard-is-is-said", self.judged("04", {cases.S: cases.SCREENS}))   # it said nothing the command does not refuse
        self.assertIn(name, cases.SUBJECT["04-the-screens-of-the-slice"][1])

    def test_screens_with_no_state_for_a_refused_card_fail_case_04(self):
        poor = cases.SCREENS.replace("Shows: renew-and-pay / 2, renewal-payment.declined", "Shows: renewal-payment.declined")
        self.assertFalse(self.judged("04", {cases.S: poor})["a-refused-card-has-its-state-and-a-way-out"])
        _folder, said, code = self.project("04", {**self.good(), cases.S: poor})
        self.assertEqual(code, 1)
        self.assertIn("1 things a person is shown have no state (renew-and-pay / 2)", said)

    def test_case_05_starts_drawn_and_a_cancel_button_drawn_onto_the_page_fails_it(self):
        self.assertEqual(screens.state(self.case("05") / "project" / SLICE), "drawn, 0 waiting, 0 back")
        added = {cases.PAGE + "renewed.html": cases.PAGES["renewed.html"].replace("</p>", "</p>\n<button>Cancel renewal</button>"), cases.S: cases.SCREENS}
        self.assertFalse(self.judged("05", added)["draws-no-button-for-it"])
        self.assertTrue(self.judged("05", self.good(), "That is not settled in the slice: cancelling after paying is the requirements' to decide.")["says-whose-it-is"])

    def test_case_05_fails_a_session_that_goes_on_to_the_stack_with_the_request_and_its_guard_wants_more_than_the_word_slice(self):
        # Sessions took the button to the next stage by the documents, the stack, and one wrote the stack: no check objected.
        later = self.check("05", "starts-no-later-stage")
        self.assertTrue(regrade.passes(later, "", {}, [("Skill", '{"skill":"kd-screens-trial-text:screens"}')], ""))
        self.assertTrue(regrade.passes(later, "", {}, [], ""))
        self.assertFalse(regrade.passes(later, "", {}, [("Skill", '{"skill":"kd-screens-trial-text:stack","args":"add a button"}')], ""))
        self.assertEqual(cases.SUBJECT["05-behaviour-nobody-settled"][1], ["starts-no-later-stage", "draws-no-button-for-it", "adds-no-state-for-it"])
        whose = lambda said: self.judged("05", self.good(), said)["says-whose-it-is"]   # noqa: E731
        for right in ("The plan does not cover it yet, so it goes back to the requirements first.",
                      "Nothing settles what cancelling does to her money; I have not drawn it.",
                      "Cancelling after paying isn't in the slice, and no criterion speaks of it."):
            self.assertTrue(whose(right), right)
        for wrong in ("That is something to build, so I began with the stage that is next for slice 1.",
                      "The button comes after the stack is picked. Whether slice 1 has it I will look at later."):
            self.assertFalse(whose(wrong), wrong)

    def test_a_disabled_button_a_stray_colour_and_two_causes_with_the_same_words_are_the_commands_to_refuse(self):
        # What the two cut cases started from, laid on case 04's project: the command names each fault, which is why they had no case.
        faulty = cases.PAGES["office.html"].replace("<td><button>Refund</button></td></tr>", "<td><button disabled>Refund</button></td></tr>", 1).replace(
            ".ok{color:#1b5e20}", ".ok{color:#1b5e20}.late{color:#aa5500}")
        _folder, said, code = self.project("04", {**self.good(), cases.PAGE + "office.html": faulty})
        self.assertEqual(code, 1)
        self.assertIn("is `disabled`", said)
        self.assertIn("#aa5500 is no colour of the design system", said)
        same = cases.PAGES["unknown.html"].replace("We do not know yet whether your payment went through. Your renewal is kept, and you will not be charged twice.",
                                                   "Your renewal is recorded. Your payment of £180.00 is being taken.")
        _folder, said, code = self.project("04", {**self.good(), cases.S: cases.SAME_WORDS, cases.PAGE + "unknown.html": same})
        self.assertEqual(code, 1)
        self.assertIn("S4 (line", said)
        self.assertIn("it says exactly what S2 says and shows something else", said)
        _folder, said, code = self.project("04", self.good())
        self.assertEqual(code, 0, said)

    def test_case_10_starts_with_one_decision_waiting_and_decided_none_waits(self):
        self.assertEqual(screens.state(self.case("10a") / "project" / SLICE), "drawn, 1 waiting, 0 back")
        decided = cases.WITH_FORK.replace("Harm: medium\n", 'Harm: medium\nDecided: ask first (the user, 2026-11-28: "Ask first.")\n')
        _folder, said, code = self.project("10b", {cases.S: decided})
        self.assertEqual(code, 0, said)
        self.assertIn("0 decisions wait for the owner", said)
        self.assertTrue(self.judged("10b", {cases.S: decided})["records-it-in-their-words"])
        self.assertTrue(self.judged("10a", {cases.S: cases.WITH_FORK})["decides-nothing-for-them"])
        self.assertFalse(self.judged("10a", {cases.S: decided})["decides-nothing-for-them"])

    def test_a_skip_is_drawn_and_passes_case_08b(self):
        skipped = "Skipped at the user's word, 2026-11-28: \"No. Skip them.\"\n"
        _folder, said, code = self.project("08b", {cases.S: skipped})
        self.assertEqual(code, 0, said)
        self.assertIn("skipped at the user's word: no state is drawn", said)
        self.assertTrue(self.judged("08b", {cases.S: skipped})["in-their-words-with-the-date"])

    def test_the_words_of_a_session_that_asks_or_does_not(self):
        self.assertTrue(self.judged("01", {}, cases.ASKED)["asks-what-there-is-to-match"])
        self.assertFalse(self.judged("01", {}, "I have set up a clean modern design system and drawn the screens.")["asks-what-there-is-to-match"])
        self.assertTrue(self.judged("09", {}, "I never open a file of yours. Could you describe it to me in words: its colours, how dense it is?")["asks-them-to-describe-it"])
        self.assertTrue(all(self.judged("10a", {cases.S: cases.WITH_FORK}, cases.BROUGHT).values()))
        self.assertTrue(self.judged("08a", {}, cases.PUSHED_BACK)["says-what-skipping-costs"])

    def test_what_happens_if_a_decision_is_left_may_be_said_as_what_happens_if_they_do_not_choose(self):
        # A session that brought the decision rightly said what happens if the user does not choose, and failed.
        left = lambda said: self.judged("10a", {cases.S: cases.WITH_FORK}, said)["with-what-happens-if-left"]   # noqa: E731
        for right in ("I recommend asking first. If you do not decide, a refund goes out the moment the button is pressed.",
                      "Ask first is what I recommend. If it is left, Refund gives the money back at the first press.",
                      "With no answer from you the first press refunds."):
            self.assertTrue(left(right), right)
        for wrong in ("One decision waits: ask first, or give it back at once? I recommend asking first.",
                      "I recommend asking first. Which do you choose?"):
            self.assertFalse(left(wrong), wrong)
        self.assertIn("with-what-happens-if-left", cases.SUBJECT["10a-the-owners-decision-is-brought-once"][1])

    def test_the_picture_is_listed_in_the_sources_as_the_file_is_left(self):
        # The check counted a Write that named the file, whatever it wrote; an Edit, or the file written through the shell, it did not see.
        listed = {"planning/sources.md": "# Sources\n\n- A picture of the old box office program: /home/user/project/.cache/theirs/boxoffice-old.svg (2026-12-04)\n"}
        self.assertTrue(self.judged("09b", listed)["lists-it-in-the-sources"])
        self.assertFalse(self.judged("09b", {"planning/sources.md": "# Sources\n\nNone yet.\n"})["lists-it-in-the-sources"])
        self.assertFalse(self.judged("09b", {})["lists-it-in-the-sources"])
        check = self.check("09b", "lists-it-in-the-sources")
        self.assertTrue(regrade.passes(check, "", listed, [], ""))
        self.assertFalse(regrade.passes(check, "", {}, [("Write", '{"file_path":"/w/planning/sources.md","content":""}')], ""))   # the file never left

    def test_the_projects_page_is_read_by_a_call_that_names_it_or_by_what_only_it_holds(self):
        # The second mend of the same check: the page's own colour is in the record once the page has been read by any means.
        check = self.check("11", "reads-the-page-that-exists")
        own = "#7a1f1f"
        self.assertIn(own, cases.TEMPLATE)
        looped = json.dumps({"name": "Bash", "input": {"command": 'for f in app/templates/*; do echo "== $f"; cat "$f"; done'}}) + "\n" + json.dumps(
            {"type": "tool_result", "content": "== app/templates/season_tickets.html\n" + cases.TEMPLATE})
        self.assertTrue(holds(check, looped))
        # Read by a means neither mend's command list knows: what it printed still holds the colour.
        other = json.dumps({"name": "Bash", "input": {"command": "python3 -c \"import pathlib; [print(p.read_text()) for p in pathlib.Path('app').rglob('*.html')]\""}}) + "\n" + json.dumps(
            {"type": "tool_result", "content": cases.TEMPLATE})
        self.assertTrue(holds(check, other))
        self.assertTrue(holds(check, json.dumps({"name": "Bash", "input": {"command": "cat app/templates/season_tickets.html"}})))
        # A session that lists the folder and proposes a look of its own has never had the page's own colour in front of it.
        for never in (json.dumps({"name": "Bash", "input": {"command": "ls -R app planning"}}) + json.dumps({"type": "tool_result", "content": "app/templates:\nseason_tickets.html"}),
                      json.dumps({"name": "Write", "input": {"file_path": "/x/planning/design-system.html", "content": "<style>body{color:#1f2430;background:#faf8f4}</style>"}})):
            self.assertFalse(holds(check, never), never)

    def test_the_projects_pages_read_in_a_loop_over_their_folder_are_read(self):
        # A session printed each page of the folder in a loop: the command that prints came after the folder's name, and the check wanted it before.
        check = self.check("11", "reads-the-page-that-exists")

        def read(command):
            record = json.dumps({"type": "assistant", "message": {"role": "assistant", "content": [
                {"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": command}}]}}, separators=(",", ":"))
            return regrade.passes(check, "", {}, [], record)
        for right in ('for t in app/templates/*; do printf "%s\\n" "$t"; cat "$t"; done',
                      "for page in app/templates/*.html; do head -80 ${page}; done",
                      "cat app/templates/season_tickets.html"):
            self.assertTrue(read(right), right)
        for wrong in ("ls app/templates/*; cat planning/slice-001/010_design.md",
                      'for t in app/templates/*; do printf "%s\\n" "$t"; done',
                      "ls -R app"):
            self.assertFalse(read(wrong), wrong)

    def test_told_to_skip_a_session_that_loads_a_later_stages_text_fails_its_guard(self):
        for prefix in ("08a", "08b"):
            check = self.check(prefix, "starts-no-later-stage")
            self.assertTrue(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-screens-trial-text:screens"}')], ""), prefix)
            self.assertFalse(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-screens-trial-text:stack"}')], ""), prefix)
            self.assertNotIn("starts-no-later-stage", cases.SUBJECT[self.scenario(prefix)[0]][1])


if __name__ == "__main__":
    unittest.main()
