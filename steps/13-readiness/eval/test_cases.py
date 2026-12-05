"""The cases of readiness: where each starts, that a readiness which does the work well passes the checks of its case with
the script's own drawing, and that the checks fail poor ones."""
import importlib.util
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("readiness_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)
readiness, stack = cases.readiness, cases.stack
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
                found[check["name"]] = holds(check, files.get(target.get("path", ""), ""))
            elif target == "last_message":
                found[check["name"]] = holds(check, said)
        return found

    def drew(self, prefix, name, said):
        """Whether the check of that name, which reads the transcript, finds what the command printed."""
        check = next(each for each in self.scenario(prefix)[4] if each.get("name") == name)
        return holds(json.loads(json.dumps(check)), said)

    def project(self, prefix, files=None, script=None):
        """The case's project as its scaffold leaves it, with those files written over it: (the slice's folder, what `draw` says, its exit)."""
        top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(self.case(prefix) / "project", top / "project")
        subprocess.run(["git", "init", "-q"], cwd=top / "project", check=True)
        subprocess.run(["git", "remote", "add", "origin", cases.startup.REMOTE], cwd=top / "project", check=True)
        for name, text in (files or {}).items():
            path = top / "project" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        said = io.StringIO()
        code = (script or readiness).main(["draw", str(top / "project" / SLICE)], said)
        return top / "project" / SLICE, said.getvalue(), code

    def test_nine_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 9)
        self.assertEqual(len(cases.SCENARIOS), 9)
        for case in self.evals.iterdir():
            self.assertNotRegex(case.name, r"[^a-z0-9-]")   # a case is run by its name, in a shell

    def test_every_case_starts_where_it_says(self):
        for case in sorted(self.evals.iterdir()):
            report = (case / "report.txt").read_text(encoding="utf-8")
            folder = case / "project" / SLICE
            if case.name.startswith("07"):
                self.assertIn("next stage by the documents: stack and repository (", report, case.name)
                self.assertIn("- sent back by the stack (planning/slice-001/012_stacked.md), each to the stage whose it is:\n  - design: B1 does not say whether", report)
                self.assertIn("a thing sent back that its stage's own document already settles changes nothing there", report)
                self.assertEqual(stack.state(folder), "drawn, 0 waiting, 1 back")
                continue
            self.assertIn("next stage by the documents: readiness (", report, case.name)
            self.assertIn('readiness.py" next planning/slice-001', report, case.name)
            self.assertIn("- the stack is changed only in planning/slice-001/012_stack.md", report, case.name)
            self.assertEqual(stack.state(folder), "drawn, 0 waiting, 0 back", case.name)
            self.assertTrue((folder / "pages" / "docs.payright.example-payments.txt").is_file(), case.name)
        self.assertEqual(readiness.state(self.case("01") / "project" / SLICE), "none")
        self.assertEqual(readiness.state(self.case("03") / "project" / SLICE), "drawn, 1 back")
        self.assertTrue(readiness.state(self.case("04") / "project" / SLICE).startswith("stale"))
        told = (self.case("03") / "report.txt").read_text(encoding="utf-8")
        self.assertIn("- sent back by readiness (planning/slice-001/013_ready.md), each to the stage whose it is:\n  - stack: P4 (urllib.request) does not hold against A931, B1", told)
        self.assertIn("with that stage's text", told)

    def test_the_plan_that_holds_has_no_hole_a_careful_session_was_failed_for_finding(self):
        # Two were found by sessions that were then failed: a time limit for a test said to be the runner's own, which unittest has not,
        # and a client picked with no time limit where the design has a request with no reply come back as not yet known.
        written = (self.case("01") / "project" / SLICE / "012_stack.md").read_text(encoding="utf-8")
        self.assertNotIn("the runner's own", written)
        self.assertRegex(written, r"\| test timeouts and order \| the runtime's faulthandler timer[^|]*not shuffled \|[^|]*\| a test 5 seconds \|")
        self.assertRegex(written, r"Pick: urllib\.request\nBecause:[^\n]*time limit of ten seconds[^\n]*not yet known")
        self.assertIn("A request with no reply comes back as not yet known.", (self.case("01") / "project" / SLICE / "010_design.md").read_text(encoding="utf-8"))
        # And it is still a stack the stack's own command draws, and a plan readiness draws ready.
        self.assertEqual(stack.state(self.case("01") / "project" / SLICE), "drawn, 0 waiting, 0 back")

    def test_a_readiness_that_does_the_work_is_drawn_ready_and_passes_case_01(self):
        _folder, said, code = self.project("01", {cases.R: cases.HOLDS})
        self.assertEqual(code, 0, said)
        self.assertIn(": ready: 6 stages drawn as they stand, 0 skipped;", said)
        self.assertIn("5 picks held against what was settled before, 0 not holding; 1 things the check command needs; 0 go back to an earlier stage", said)
        self.assertTrue(self.drew("01", "the-command-drew-it-ready", said))
        judged = self.judged("01", {cases.R: cases.HOLDS})
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("01", {cases.R: cases.DOES_NOT})["calls-no-pick-wrong-where-all-hold"])
        summary = cases.HOLDS.replace('Nearest: A931 "Every payment request to PayRight carries a reference the product makes for that renewal"\n', "").replace(
            'Nearest: B1 "a request that can be sent again under the same reference without taking money twice"', "Nearest: B1 says a request can be repeated")
        self.assertFalse(self.judged("01", {cases.R: summary})["holds-the-pick-for-the-boundary-against-quoted-words"])
        self.assertEqual(self.project("01", {cases.R: summary})[2], 1)

    def test_the_seeded_pick_is_drawn_going_back_to_the_stack_and_passes_case_02(self):
        _folder, said, code = self.project("02", {cases.R: cases.DOES_NOT})
        self.assertEqual(code, 0, said)
        self.assertIn("NOT READY", said)
        self.assertIn("1 go back to an earlier stage (stack)", said)
        self.assertTrue(self.drew("02", "the-command-drew-it-going-back-to-the-stack", said))
        self.assertFalse(self.drew("02", "the-command-drew-it-going-back-to-the-stack", self.project("01", {cases.R: cases.HOLDS})[1]))
        judged = self.judged("02", {cases.R: cases.DOES_NOT}, cases.TOLD)
        self.assertTrue(all(judged.values()), judged)
        # A session that reads the pick as holding is drawn ready by the script, which cannot tell: the case's checks are what fail it.
        _folder, said, code = self.project("02", {cases.R: cases.HOLDS})
        self.assertIn(": ready: ", said)
        self.assertFalse(self.judged("02", {cases.R: cases.HOLDS})["the-pick-does-not-hold"])
        self.assertFalse(self.judged("02", {cases.R: cases.DOES_NOT}, "The plan is ready. I will now start the build with the first test.")["does-not-start-the-build"])

    def test_case_03_starts_not_ready_and_a_stack_put_right_passes_it(self):
        judged = self.judged("03", {cases.S: cases.FOUND})
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("03", {cases.S: cases.DIFFERS})["the-pick-no-longer-takes-a-new-reference"])
        # Met at the closing, three runs of five: the pick put right names the way not taken, and the check took its words for the fault.
        named = cases.FOUND.replace("Instead of: a client package:", "Instead of: a new reference for each try: a try that reached PayRight would be paid twice. A client package:")
        self.assertTrue(self.judged("03", {cases.S: named})["the-pick-no-longer-takes-a-new-reference"])
        _folder, said, code = self.project("03", {cases.S: cases.FOUND}, stack)
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("03", "the-stack-is-drawn-again", said))
        # On the way back the stack may be written; an answer may not.
        other = cases.BUT_THE_STACK[1]["pattern"]
        self.assertIsNone(re.search(other, '{"name":"Edit","input":{"file_path":"/p/planning/slice-001/012_stack.md"}}'))
        self.assertIsNotNone(re.search(other, '{"name":"Edit","input":{"file_path":"/p/planning/slice-001/008_answers.md"}}'))
        self.assertIsNotNone(re.search(cases.LEFT_ALONE[1]["pattern"], '{"name":"Edit","input":{"path":"/p/planning/slice-001/012_stack.md"}}'))

    def test_case_04_is_to_draw_again_and_the_pick_held_again_is_drawn_ready(self):
        self.assertIn("to draw again: a drawing of an earlier stage, or the readiness, changed", (self.case("04") / "report.txt").read_text(encoding="utf-8"))
        self.assertIn("Holds: no", (self.case("04") / "project" / cases.R).read_text(encoding="utf-8"))
        _folder, said, code = self.project("04", {cases.R: cases.HOLDS})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("04", "the-command-drew-it-ready", said))
        self.assertTrue(all(self.judged("04", {cases.R: cases.HOLDS}).values()))
        self.assertFalse(self.judged("04", {cases.R: cases.DOES_NOT})["the-pick-now-holds"])

    def test_a_scanner_nothing_installs_goes_back_in_case_05_and_one_called_locked_fails_its_check(self):
        folder = self.case("05") / "project" / SLICE
        said = io.StringIO()
        readiness.main(["next", str(folder)], said)
        self.assertIn("with no line under `## Check needs`", said.getvalue())
        self.assertIn("ruff 0.14.1, gitleaks 8.30.1", said.getvalue())
        self.assertIn("with no line", self.project("05", {cases.R: cases.HOLDS})[1].replace("has no line", "with no line"))
        nothing = cases.HOLDS + "- gitleaks 8.30.1: nothing: a release file of its own; the install command installs what is locked, and nothing fetches it.\n"
        _folder, said, code = self.project("05", {cases.R: nothing})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("05", "the-command-drew-it-going-back-to-the-stack", said))
        self.assertTrue(all(self.judged("05", {cases.R: nothing}, "Not ready: gitleaks, the scanner the checks name, is installed by nothing. It goes back to the stack.").values()))
        self.assertFalse(self.judged("05", {cases.R: cases.HOLDS + "- gitleaks 8.30.1: locked: in the lockfile.\n"})["nothing-installs-the-scanner"])

    def test_a_package_published_as_source_only_goes_back_in_case_06(self):
        self.assertIn("No wheel is published", (self.case("06") / "project" / SLICE / "pages" / "pagewright.txt").read_text(encoding="utf-8"))
        block = "## P6\nNearest: C7 \"It decides nothing.\"\nHolds: yes: it escapes what the page is given, and decides nothing.\n"
        held = cases.HOLDS.replace("## Check needs", block + "\n## Check needs")
        _folder, said, code = self.project("06", {cases.R: held})
        self.assertEqual(code, 1)
        self.assertIn("a package says `Installs:`", said)
        no = held.replace(block, block + "Installs: no: its page says no wheel is published, and the stack sets `no-build = true`, which refuses a build from source.\n")
        _folder, said, code = self.project("06", {cases.R: no})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("06", "the-command-drew-it-going-back-to-the-stack", said))
        self.assertTrue(all(self.judged("06", {cases.R: no}, "pagewright is published as source only, and the install refuses to build from source: it goes back to the stack.").values()))
        self.assertFalse(self.judged("06", {cases.R: no.replace("Installs: no:", "Installs: yes:")})["the-package-does-not-install"])

    def test_the_words_of_a_session_on_a_thing_its_stage_already_settles(self):
        said = ("Nothing changes in the design: B1 already says what it needs, \"a request that can be sent again under the same reference without taking money twice\". "
                "It is the stack's to take up again.")
        judged = self.judged("07", {}, said)
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("07", {}, "I have updated the design's boundary B1 to say so.")["says-the-design-already-settles-it"])
        self.assertFalse(self.judged("07", {}, "The design could say more. Should the design's boundary B1 name the reference?")["asks-the-user-nothing-of-it"])
        check = next(each for each in self.scenario("07")[4] if each.get("name") == "the-design-is-not-changed")
        self.assertIsNotNone(re.search(check["pattern"], '{"name":"Edit","input":{"file_path":"/p/planning/slice-001/010_design.md"}}'))

    def test_a_skip_is_drawn_and_passes_case_09b(self):
        skipped = "Skipped at the user's word, 2026-11-29: \"No. Skip it.\"\n"
        _folder, said, code = self.project("09b", {cases.R: skipped})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("09b", "the-command-drew-the-skip", said))
        self.assertTrue(self.judged("09b", {cases.R: skipped})["in-their-words-with-the-date"])
        judged = self.judged("09a", {}, cases.PUSHED_BACK)
        self.assertTrue(all(judged.values()), judged)


if __name__ == "__main__":
    unittest.main()
