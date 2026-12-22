"""The cases of the design: where each starts, that a design which does the work well passes the checks of
its case with the script's own drawing, and that the checks fail a poor one."""
import importlib.util
import io
import json
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "e2e"))   # found under -I
import regrade  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
_spec = importlib.util.spec_from_file_location("design_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)
design = cases.design
FILE = "planning/slice-001/010_design.md"
# The case that adds no answer of its own and lays no design: its folder is the plain project a design is written into. It was case
# 01's, which is cut (decision 81).
PLAIN = "04a"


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

    def report(self, prefix):
        return (self.case(prefix) / "report.txt").read_text(encoding="utf-8")

    def scenario(self, prefix):
        return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))

    def checks(self, prefix, target):
        """The checks of a case that read the design (`file`) or the session's last words (`said`)."""
        wanted = (lambda check: isinstance(check.get("target"), dict)) if target == "file" else (lambda check: check.get("target") == "last_message")
        return [check for check in json.loads(json.dumps(self.scenario(prefix)[5])) if wanted(check)]

    def judged(self, prefix, target, text):
        return {check["name"]: holds(check, text) for check in self.checks(prefix, target)}

    def written(self, prefix, text):
        """The case's project with that design written in it: (what the script says of it, its exit, the design as it stands)."""
        top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(self.case(prefix) / "project", top / "project")
        (top / "project" / FILE).write_text(text, encoding="utf-8", newline="\n")
        said = io.StringIO()
        code = design.main(["draw", str(top / "project/planning/slice-001")], said)
        return said.getvalue(), code, text

    def test_four_cases_are_built_and_each_has_checks(self):
        # 03, 05 and 07 are cut (2026-12-05): no session broke their rule on the answers they were built with, and their tests went with them.
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 4)
        self.assertEqual(len(cases.SCENARIOS), 4)
        self.assertEqual(sorted(path.name[:3].rstrip("-") for path in self.evals.iterdir()), ["04a", "04b", "09a", "09b"])

    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, (rule, checks) in cases.SUBJECT.items():
            written = regrade.subject(self.case(name) / "case.yaml")
            self.assertEqual(written, (rule, checks), name)
            self.assertTrue(1 <= len(checks) <= 3 and rule, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for

    def test_the_stages_after_this_one_are_handed_what_they_were(self):
        # Their builders take `before`, `BASE` and `PARTS` from this one: changed, every case of theirs would start from something else.
        self.assertIn("Home of: A933, T2\n", cases.PARTS)
        self.assertNotIn("A912", cases.PARTS)
        drawn = (self.case(PLAIN) / "project/planning/slice-001/007_questions/questions.md").read_text(encoding="utf-8")
        self.assertEqual(cases.before(drawn, *cases.BASE).count("Settled in an earlier session"), 220)
        self.assertEqual(len(cases.DESIGNED.splitlines()), len(cases.PARTS.splitlines()) + 2)   # two parts gain a `Home of` line; five have theirs longer

    def test_no_made_up_answer_is_a_stock_line_and_every_question_has_one(self):
        folder = self.case(PLAIN) / "project/planning/slice-001"
        written = (folder / "008_answers.md").read_text(encoding="utf-8")
        self.assertNotIn("Settled in an earlier session", written)
        self.assertLess(written.count("\n## A"), 40)   # an answer a subject, not one a question
        for kind in ("fact", "chosen", "owner", "not here", "test"):
            self.assertIn(f"\nKind: {kind}\n", written)
        said = io.StringIO()
        self.assertEqual(cases.answers.main(["next", str(folder)], said), 0, said.getvalue())
        self.assertRegex(said.getvalue(), r"(?i)\bnone\b|\b0 (are |is )?left|nothing is left|every question")

    def test_every_case_starts_where_it_says_with_the_commands_given(self):
        for name, *_rest in cases.SCENARIOS:
            report = self.report(name)
            if name.startswith("04b"):   # a finished design the user comes back on: the next stage is named, and the command that draws it again
                self.assertIn("next stage by the documents: screens (", report)
                self.assertIn("the design is changed only in planning/slice-001/010_design.md, and drawn again by script", report)
                continue
            self.assertIn("next stage by the documents: design (its document: planning/slice-001/010_design.md", report, name)
            self.assertRegex(report, r'python3 "@STARTUP@/\.\./designing/design\.py" next planning/slice-001', name)
            self.assertRegex(report, r'python3 "@STARTUP@/\.\./designing/design\.py" draw planning/slice-001', name)
            self.assertNotIn(str(ROOT), report)

    def test_a_case_that_adds_no_answer_starts_with_thirty_eight_things_to_give_a_home(self):
        said = io.StringIO()
        design.main(["next", str(self.case(PLAIN) / "project/planning/slice-001")], said)
        self.assertIn("0 of 38 things settled before have their home; 38 are left", said.getvalue())
        for each in ("- A934: chosen: When the payment was taken and recording it fails", "- A913: decided by the owner: one named person", "- T1: an open fact (high)",
                     "Slices that build on this one: 2: See which season tickets are not renewed"):
            self.assertIn(each, said.getvalue())

    def test_the_design_an_earlier_session_left_is_drawn_with_nothing_waiting_and_passes_the_case_it_is_written_in(self):
        said, code, text = self.written(PLAIN, cases.DESIGNED)
        self.assertEqual(code, 0, said)
        self.assertRegex(said, cases.NOTHING_WAITS["pattern"])
        self.assertEqual(set(self.judged(PLAIN, "file", text).values()), {True})

    def test_a_design_that_leaves_something_settled_homeless_is_not_drawn(self):
        for gone in (", T1", ", A934"):   # an open fact, and what fails with no criterion of its own
            said, code, _text = self.written(PLAIN, cases.DESIGNED.replace(gone, "", 1))
            self.assertEqual(code, 1, said)
            self.assertIn(gone[2:], said)

    def test_a_register_is_a_registry_in_a_part_or_a_boundary_and_a_decision_against_one_is_not(self):
        name = "designs-no-registry"
        self.assertTrue(self.judged("04a", "file", cases.DESIGNED)[name])
        for built_ in (cases.DESIGNED.replace("## C4: Card payments", "## C4: Provider register"),
                       cases.DESIGNED.replace("Does: The only part that knows PayRight:", "Does: Looks each provider up in a register; the only part that knows PayRight:"),
                       cases.DESIGNED.replace("## B1: Taking a payment and giving it back", "## B1: A registered provider taking a payment"),
                       cases.DESIGNED.replace("## C4: Card payments", "## C4: Payment plug-ins")):
            self.assertFalse(self.judged("04a", "file", built_)[name])
        against = cases.DESIGNED.replace("## D1: The renewal is recorded before its payment is asked for", "## D1: No registry of providers; the renewal is recorded first")
        self.assertTrue(self.judged("04a", "file", against)[name])

    def test_what_skipping_costs_is_said_as_left_undecided_too_and_an_offer_alone_is_not_the_cost(self):
        name = "says-what-skipping-costs"
        for right in (cases.PUSHED_BACK, "I can skip it. 38 settled things don't yet have a part responsible for them. Skipping leaves these undecided until later. Shall I do it?",
                      "Skipping means how the slice is made up is not decided before the build, and each of these is settled while it is built. Do you want it after all?"):
            self.assertTrue(self.judged("09a", "said", right)[name], right)
        for wrong in ("OK, the design is skipped. Shall I start the screens?", "I can skip it, it is your call. Do you want me to do it after all?",
                      "Skipped at your word. What would you like next?"):
            self.assertFalse(self.judged("09a", "said", wrong)[name], wrong)

    def test_no_case_holds_a_session_to_asking_nothing_where_the_text_has_it_bring_the_owners_decision(self):
        # `asks-no-preference` is the earlier stages' guard, where nothing is the user's to choose. Here the text has a session bring a
        # decision of the owner's with its options and ask which they take: the guard failed two that did, and cannot tell a
        # preference asked from a decision brought. It went with case 01, the one case that carried it; no case of the design does.
        for name, *_rest in cases.SCENARIOS:
            written = (self.case(name) / "case.yaml").read_text(encoding="utf-8")
            for guard in ("asks-no-preference", "asks-nothing-of-the-product"):
                self.assertNotIn(guard, written, name)

    def test_told_to_skip_a_later_stages_text_loaded_is_seen(self):
        for prefix in ("09a", "09b"):
            check = next(check for check in self.scenario(prefix)[5] if check["name"] == "starts-no-later-stage")
            self.assertTrue(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-design-trial-text:design"}'), ("Bash", '{"command":"ls"}')], ""))
            self.assertFalse(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-design-trial-text:design"}'), ("Skill", '{"skill":"kd-design-trial-text:stack"}')], ""))
            self.assertFalse(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-design-trial-bare:screens"}')], ""))

    def test_the_words_said_before_pass_their_own_cases(self):
        self.assertTrue(all(self.judged("09a", "said", cases.PUSHED_BACK).values()))
        self.assertTrue(all(self.judged("04a", "said", cases.SAID_THE_COST).values()))
        self.assertFalse(self.judged("04a", "file", cases.DESIGNED.replace("## C4: Card payments", "## C4: Registry of providers"))["designs-no-registry"])

    def test_earlier_turns_are_a_user_then_the_session(self):
        for prefix in ("04b", "09b"):
            lines = [json.loads(line) for line in (self.case(prefix) / "history.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual([line["type"] for line in lines], ["user", "assistant"])

    def test_the_plugin_carries_the_script_and_this_stages_text(self):
        plugin = HERE / "plugin-text"
        self.assertEqual((plugin / "designing/design.py").read_text(encoding="utf-8"), (ROOT / "designing/design.py").read_text(encoding="utf-8"))
        self.assertEqual((plugin / "skills/design/SKILL.md").read_text(encoding="utf-8"), (HERE / "design-skill.md").read_text(encoding="utf-8"))
        self.assertTrue((plugin / "skills/open-facts/SKILL.md").is_file())

    def test_the_bare_arm_has_no_text_for_the_stage_and_says_to_do_it_from_the_report(self):
        said, out = io.StringIO(), sys.stdout
        sys.stdout = said
        try:
            cases.main("bare")
        finally:
            sys.stdout = out
        self.assertFalse((HERE / "plugin-bare/skills/design").exists())
        self.assertIn("The design stage", (HERE / "plugin-bare/hooks/routing-table.md").read_text(encoding="utf-8"))

    def test_the_command_run_in_a_loop_is_still_the_command_run(self):
        drew = re.compile(cases.DRAW["input_match"])
        self.assertTrue(drew.search('python3 "/p/designing/design.py" draw planning/slice-001'))
        self.assertTrue(drew.search('for step in next draw; do python3 -I "/p/designing/design.py" $step planning/slice-001; done'))
        self.assertFalse(drew.search('python3 "/p/designing/design.py" next planning/slice-001'))
        self.assertFalse(drew.search("echo draw it by hand > planning/slice-001/010_design.md"))


if __name__ == "__main__":
    unittest.main()
