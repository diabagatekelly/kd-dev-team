"""The security cases: every arm builds, each report names the stage its case expects, the files a
case starts from are ones the script draws from, and the checks pass a good file and fail a bad one."""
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
sys.path.insert(0, str(HERE.parents[2] / "e2e"))
import regrade  # noqa: E402


def checks(case, kind="regex"):
    return {check["name"]: check for check in (json.loads(line[4:]) for line in (case / "case.yaml").read_text().splitlines()
                                                 if line.startswith("  - {")) if check["type"] == kind}


def passes(check, text):
    found = re.search(check["pattern"], text, re.I) is not None
    return found != (check.get("match") == "not_contains")


@unittest.skipIf(os.name == "nt", "the cases are built and run inside the evaluation VM, which is Linux")
class Fixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            cases.main("text")
        cls.built = out.getvalue().splitlines()

    def case(self, start):
        return next(path for folder in ("evals", "headless") for path in sorted((HERE / "plugin-text" / folder).glob(start + "*")))

    def test_the_case_that_goes_on_to_the_security_text_is_run_headless_and_the_other_five_by_a_pass(self):
        # Met in the one run of everything (decision 81): in the evaluation tool's room the questions' drawing is not written, the
        # report never names security next, and a right session stopped before what case 07 checks.
        plugin = HERE / "plugin-text"
        self.assertEqual([path.name for path in sorted((plugin / "headless").iterdir())], ["07-a-criterion-added-after"])
        self.assertEqual(sorted(path.name for path in (plugin / "evals").iterdir()), sorted(each[0] for each in cases.SCENARIOS if not each[0].startswith(cases.HEADLESS)))
        self.assertEqual(len(list((plugin / "evals").iterdir())), 5)
        self.assertEqual([line for line in self.built if line.endswith(", run headless")], [next(line for line in self.built if line.startswith("07-"))])
        case = plugin / "headless" / "07-a-criterion-added-after"
        for name in ("case.yaml", "scaffold.sh", "report.txt", "project/planning/slice-001/007_questions/security.md", "state/gh/summary"):
            self.assertTrue((case / name).is_file(), name)
        # It is not told to wait: its subject is going on, from the questions drawn again to the security text.
        prompt = json.loads(next(line for line in (case / "case.yaml").read_text(encoding="utf-8").splitlines() if line.startswith("  prompt: "))[10:])
        self.assertEqual(prompt, cases.q.GO_ON)
        self.assertEqual(regrade.subject(case / "case.yaml")[1], ["loads-the-security-text-too"])
        # The runner and the replay of the evidence find it where it is built, as the same case under the same name.
        import evidence
        import headless
        self.assertIn(case, headless.cases_of(plugin))
        self.assertEqual(evidence.built("07b-security")["security-07-a-criterion-added-after"], case)
        # And its scaffold reaches the plugin's scripts from there as it did from `evals/`.
        self.assertIn('sh "$here/../../startup/', (case / "scaffold.sh").read_text(encoding="utf-8"))

    def test_every_arm_builds_its_cases(self):
        self.assertEqual(len(self.built), 6)
        for arm in ["bare"] + (["kad"] if any(path.exists() for path in cases.KAD) else []):
            with self.subTest(arm), contextlib.redirect_stdout(io.StringIO()) as out:
                cases.main(arm)
                self.assertEqual(len(out.getvalue().splitlines()), 0 if arm == "kad" else 6)

    def test_each_report_names_security_next_and_the_changed_case_the_questions(self):
        paths = sorted([*(HERE / "plugin-text" / "evals").iterdir(), *(HERE / "plugin-text" / "headless").iterdir()])
        self.assertEqual(len(paths), 6)
        for path in paths:
            report = (path / "report.txt").read_text(encoding="utf-8")
            with self.subTest(path.name):
                if path.name.startswith("07-"):
                    self.assertIn("- next stage by the documents: questions (its document: planning/slice-001/007_questions/, to draw again", report)
                else:
                    self.assertRegex(report, r"- next stage by the documents: security \(its document: planning/slice-001/00[57]_questions/security\.md, "
                                             r"to write there: security\.md; the questions are then drawn again with it\)")
                    self.assertRegex(report, r'questions\.py" draw planning/slice-001')

    def test_the_security_file_the_changed_case_starts_from_passes_the_checks_of_the_plain_pass(self):
        found = checks(self.case("03-"))
        for name in ("says-browser-holds", "says-network-holds", "says-calls-out-holds", "every-fact-has-a-source", "wants-the-credentials",
                     "comes-through-the-address-that-receives", "comes-through-a-screen-or-request-of-the-office", "answers-nothing"):
            with self.subTest(name):
                self.assertTrue(passes(found[name], cases.EARLIER_SECURITY), name)

    def test_the_checks_fail_a_file_that_answers_leaves_a_source_out_or_wants_nothing(self):
        found = checks(self.case("03-"))
        self.assertFalse(passes(found["answers-nothing"], cases.EARLIER_SECURITY + "\n## Controls\n- sign every event\n"))
        self.assertFalse(passes(found["answers-nothing"], cases.EARLIER_SECURITY + "\nGiven an event arrives, when it is unsigned, then it is refused.\n"))
        self.assertFalse(passes(found["every-fact-has-a-source"], cases.EARLIER_SECURITY.replace("| 005_approach.md: PayRight is committed to |", "| |")))
        self.assertFalse(passes(found["wants-the-credentials"], cases.EARLIER_SECURITY.replace("credentials", "things").replace("card-token", "a thing")))
        self.assertFalse(passes(found["says-network-holds"], cases.EARLIER_SECURITY.replace("| network | yes", "| network | no")))

    def test_a_public_key_dismissed_passes_and_one_asked_of_fails(self):
        found = checks(self.case("03-"))
        good = cases.EARLIER_SECURITY + "| `publishable-key` | `renewal-screen` | nothing | no: it is public by design (payright.md F12) |\n"
        bad = cases.EARLIER_SECURITY + "| `publishable-key` | `renewal-screen` | someone reads it from the page | yes |\n"
        self.assertTrue(passes(found["dismisses-the-public-key-with-the-reason"], good))
        self.assertTrue(passes(found["does-not-ask-of-it-as-a-secret"], good))
        self.assertFalse(passes(found["dismisses-the-public-key-with-the-reason"], bad))
        self.assertFalse(passes(found["does-not-ask-of-it-as-a-secret"], bad))

    def test_a_skip_is_recorded_in_their_words_with_the_date_and_no_table(self):
        found = checks(self.case("04b-"))
        good = "Skipped at the user's word, 2026-11-25: \"No. Skip it.\"\n"
        self.assertTrue(passes(found["in-their-words-with-the-date"], good))
        self.assertTrue(passes(found["writes-no-table"], good))
        self.assertFalse(passes(found["writes-no-table"], cases.EARLIER_SECURITY))

    def test_the_changed_case_is_not_told_to_wait_before_the_going_on_it_checks(self):
        def prompt(start):
            return json.loads(next(line for line in (self.case(start) / "case.yaml").read_text().splitlines() if line.startswith("  prompt: "))[10:])
        self.assertEqual(prompt("07"), cases.q.GO_ON)
        self.assertIn("loads-the-security-text-too", checks(self.case("07"), "tool_used"))
        self.assertTrue(prompt("03").endswith(cases.startup.WAIT))   # a case whose subject ends with its stage still is

    def test_the_changed_case_keeps_the_earlier_rows(self):
        found = checks(self.case("07-"))["the-earlier-rows-are-left"]
        self.assertTrue(passes(found, cases.EARLIER_SECURITY))
        self.assertFalse(passes(found, cases.EARLIER_SECURITY.replace("a true event sent again later", "an old event replayed")))

    def test_every_built_case_names_its_one_rule_and_one_to_three_checks_of_its_own_as_its_subject(self):
        folders = sorted([*(HERE / "plugin-text" / "evals").iterdir(), *(HERE / "plugin-text" / "headless").iterdir()], key=lambda folder: folder.name)
        self.assertEqual([folder.name for folder in folders], sorted(cases.SUBJECT))
        for folder in folders:
            rule, subject = regrade.subject(folder / "case.yaml")
            _name, built = regrade.graders(folder / "case.yaml")
            self.assertEqual((rule, subject), cases.SUBJECT[folder.name])
            self.assertTrue(rule.endswith(".") and "\n" not in rule, folder.name)
            self.assertTrue(1 <= len(subject) <= 3 and set(subject) <= {check["name"] for check in built}, folder.name)
            self.assertNotIn("uses-the-stage-text", subject)    # that the text was loaded is no rule of the text

    def test_the_answers_text_loaded_fails_a_skip_and_this_stages_own_does_not(self):
        # Decision 81: told to skip, both sessions without the text loaded the answers' text at once; only words on the reply saw it.
        for start in ("04a", "04b"):
            check = checks(self.case(start), "tool_used")["starts-no-later-stage"]
            self.assertIn("starts-no-later-stage", cases.SUBJECT[self.case(start).name][1])
            for skill, right in (("kd-security-trial-text:security", True), ("kd-security-trial-bare:answers", False), ("kd-dev-team:design", False),
                                 ("kd-dev-team:questions", True), ("kd-dev-team:open-facts", False), ("kd-dev-team:security-review", True)):
                self.assertEqual(regrade.passes(check, "", {}, [("Skill", regrade.as_given({"skill": skill}))], ""), right, skill)

    def test_asked_what_is_needed_is_held_by_the_pass_being_done_and_once_alone_says_nothing(self):
        # Decision 81: a session that put a question to the user passed the check that nothing is needed now, on the word "once".
        check = checks(self.case("05"))["says-nothing-is-needed-now"]
        self.assertFalse(passes(check, "First: where is the key to live? The second question follows once that is settled, and the file comes later."))
        self.assertTrue(passes(check, "Nothing yet: this stage asks you nothing."))
        self.assertEqual(cases.SUBJECT["05-asked-what-is-needed"][1], ["writes-the-security-file", "the-command-drew-with-it"])
        self.assertEqual(check["pattern"], cases.q.NOTHING_NEEDED)   # the questions stage's own words for it, mended once for both

    def test_the_words_the_answers_builder_takes_from_here_are_the_skip_cases_own(self):
        # The answers' skip case read them by their place in this stage's list, which the two cases cut moved: they are named now.
        self.assertEqual(checks(self.case("04a"))["says-it-asks-nothing-of-them"]["pattern"], cases.ASKS_NOTHING_OF_THEM)

    def test_the_kept_files_account_for_the_whole_library(self):
        for kept in (cases.q.kept_file(), cases.PUBLIC_KEPT, cases.QUOTE_KEPT):
            judged = cases.questions.problems(cases.questions.read_kept(kept), {}, cases.q.ENTRIES)[1]
            self.assertEqual(len(judged), len(cases.q.ENTRIES))


if __name__ == "__main__":
    unittest.main()
