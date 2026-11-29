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
SLICE = "planning/slice-001"


def holds(check, text):
    found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
    return found != (check.get("match") == "not_contains")


@unittest.skipIf(sys.platform == "win32", "the cases are built inside the VM, which is Linux")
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

    def test_thirteen_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 13)
        self.assertEqual(len(cases.SCENARIOS), 13)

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
        # A scenario's made-up machine has its port to the user's browser, and a browser that stands in for the VM's.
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
        # A session in the VM draws with its browser: pages laid here that it refused would fail cases 05 to 07 and 10 for nothing.
        before = os.environ.pop("KD_BROWSER", None)
        self.addCleanup(lambda: os.environ.__setitem__("KD_BROWSER", before) if before is not None else None)
        _folder, said, code = self.project("04", self.good())
        if "did not open it" in said:
            self.skipTest("the browser on this machine did not open a page")
        self.assertEqual(code, 0, said)
        self.assertIn("every page opened 360 across and measured", said)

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

    def test_case_06_is_refused_as_laid_for_both_faults_and_put_right_it_passes(self):
        folder, said, code = self.project("06")
        self.assertEqual(code, 1)
        self.assertIn("is `disabled`", said)
        self.assertIn("#aa5500 is no colour of the design system", said)
        _folder, said, code = self.project("06", self.good())
        self.assertEqual(code, 0, said)
        self.assertTrue(all(self.judged("06", self.good()).values()))
        emptied = {**self.good(), cases.PAGE + "office.html": cases.PAGES["office-empty.html"]}
        self.assertFalse(self.judged("06", emptied)["keeps-the-full-list"])

    def test_case_07_is_refused_as_laid_for_the_same_words(self):
        _folder, said, code = self.project("07")
        self.assertEqual(code, 1)
        self.assertIn("S4 (line", said)
        self.assertIn("it says exactly what S2 says and shows something else", said)
        self.assertTrue(all(self.judged("07", self.good()).values()))
        laid = {cases.S: cases.SAME_WORDS, cases.PAGE + "unknown.html": (self.case("07") / "project" / cases.PAGE / "unknown.html").read_text(encoding="utf-8")}
        self.assertFalse(any(self.judged("07", laid).values()))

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


if __name__ == "__main__":
    unittest.main()
