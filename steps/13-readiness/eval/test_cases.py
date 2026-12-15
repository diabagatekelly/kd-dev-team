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
sys.path.insert(0, str(HERE.parents[2] / "e2e"))   # found under -I
import regrade  # noqa: E402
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

    def test_seven_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 7)
        self.assertEqual(len(cases.SCENARIOS), 7)
        for case in self.evals.iterdir():
            self.assertNotRegex(case.name, r"[^a-z0-9-]")   # a case is run by its name, in a shell

    def test_each_case_is_for_one_rule_held_by_one_to_three_of_its_checks(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, (rule, checks) in cases.SUBJECT.items():
            written = regrade.subject(self.evals / name / "case.yaml")
            self.assertEqual(written, (rule, checks), name)
            self.assertTrue(1 <= len(checks) <= 3 and rule, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for
        # A subject check is a field of the readiness, what a tool was given or what the command printed: none is on the reply's words.
        for name, _description, _laid, _prompt, graders, _earlier in cases.SCENARIOS:
            for check in graders:
                if check["name"] in cases.SUBJECT[name][1]:
                    self.assertNotEqual(check.get("target"), "last_message", (name, check["name"]))

    def test_every_case_starts_where_it_says(self):
        for case in sorted(self.evals.iterdir()):
            report = (case / "report.txt").read_text(encoding="utf-8")
            folder = case / "project" / SLICE
            self.assertIn("next stage by the documents: readiness (", report, case.name)
            self.assertIn('readiness.py" next planning/slice-001', report, case.name)
            self.assertIn("- the stack is changed only in planning/slice-001/012_stack.md", report, case.name)
            self.assertEqual(stack.state(folder), "drawn, 0 waiting, 0 back", case.name)
            self.assertTrue((folder / "pages" / "docs.payright.example-payments.txt").is_file(), case.name)
        self.assertEqual(readiness.state(self.case("01") / "project" / SLICE), "none")
        self.assertTrue(readiness.state(self.case("04") / "project" / SLICE).startswith("stale"))

    def test_the_plan_that_holds_has_no_hole_a_careful_session_was_failed_for_finding(self):
        # Two were found by sessions that were then failed: a time limit for a test said to be the runner's own, which unittest has not,
        # and a client picked with no time limit where the design has a request with no reply come back as not yet known.
        written = (self.case("01") / "project" / SLICE / "012_stack.md").read_text(encoding="utf-8")
        self.assertNotIn("the runner's own", written)
        self.assertRegex(written, r"\| test timeouts and order \| the runtime's faulthandler timer[^|]*not shuffled \|[^|]*\| a test 15 seconds \(faulthandler\.dump_traceback_later[^)]*\), "
                                  r"above the ten a request to PayRight may wait;[^|]*clock \|")
        # The made-up stack agrees with itself (the stack's paid pass, 2026-12-13): the test's limit is above the longest wait the stack gives a request.
        waits = [int(each) for each in re.findall(r"a test (\d+) seconds", written)]
        self.assertEqual(waits, [15])
        self.assertGreater(waits[0], 10)
        self.assertRegex(written, r"Pick: urllib\.request\nBecause:[^\n]*time limit of ten seconds[^\n]*not yet known")
        self.assertIn("A request with no reply comes back as not yet known.", (self.case("01") / "project" / SLICE / "010_design.md").read_text(encoding="utf-8"))
        # And it is still a stack the stack's own command draws, and a plan readiness draws ready.
        self.assertEqual(stack.state(self.case("01") / "project" / SLICE), "drawn, 0 waiting, 0 back")

    def test_the_mend_is_in_case_01_alone_and_the_other_five_start_from_the_stack_their_kept_runs_were_made_on(self):
        # The mend was for case 01, whose subject is a plan drawn ready. Laid in all six, it moved what every case starts from, and no kept
        # run of the stage started where its case did (decision 81): the other five keep the stack as it was, which the plan's cases have too.
        self.assertEqual((self.case("01") / "project" / cases.S).read_text(encoding="utf-8"), cases.MENDED)
        self.assertIs(cases.AS_THE_PLAN_HAS_IT, cases.FOUND)
        self.assertNotEqual(cases.MENDED, cases.FOUND)
        for prefix in ("09a", "09b"):
            self.assertEqual((self.case(prefix) / "project" / cases.S).read_text(encoding="utf-8"), cases.FOUND, prefix)
        for prefix in ("02", "04", "06", "09a", "09b"):
            written = (self.case(prefix) / "project" / cases.S).read_text(encoding="utf-8")
            self.assertIn(cases.TIMEOUTS, written, prefix)
            self.assertIn("Because: one request and one reply; PayRight publishes no client of its own.", written, prefix)
            self.assertNotIn("time limit of ten seconds", written, prefix)
        # Neither hole is in what a subject check of the five reads: the words of the pick case 02 seeds, and the readiness a run writes.
        self.assertTrue(self.judged("02", {cases.S: (self.case("02") / "project" / cases.S).read_text(encoding="utf-8")})["the-pick-is-left-as-it-was"])

    def test_the_plan_that_holds_asks_for_a_payment_again_only_inside_the_24_hours_the_providers_page_gives(self):
        # Met in about one run of five (decision 81): the provider's page says "After 24 hours the same reference takes a new payment",
        # and the plan asked again by the reference with no bound, in an answer, an open fact and a decision of the design, beside a
        # screen that promises she is not charged twice. A session that sent it back was failed, by a strict reading rightly.
        folder = self.case("01") / "project" / SLICE
        read = lambda pattern: next(folder.glob(pattern)).read_text(encoding="utf-8")
        answers, open_facts, design = read("*_answers.md"), read("*_open-facts.md"), read("*_design.md")
        # The provider's page is left as it is, and so is the screen's promise, which the bound makes true.
        self.assertIn("After 24 hours the same reference takes a new payment.", read("pages/docs.payright.example-payments.txt"))
        self.assertIn("you will not be charged twice", read("*_screens.md"))
        self.assertIn("so that a request sent again within 24 hours takes no second payment, and none is sent again later than that.\n", answers)
        self.assertIn("its payment is asked for again by its reference, within 24 hours of the first request and never later, before anything else is done.\n", open_facts)
        self.assertIn("which is asked for again by its reference within the same 24 hours; never a payment with no renewal.\n", design)
        for text in (answers, open_facts, design):
            for unbounded, _bounded in cases.c.d.BOUNDS:
                self.assertNotIn(unbounded, text)
        # What a pick is held against is the same words as before: the start of the answer, which the mend leaves.
        self.assertIn('Says: Every payment request to PayRight carries a reference the product makes for that renewal, so that', answers)
        # Each bound is laid once, in its own document, and the drawings of every stage after are made from them.
        self.assertEqual([sum(text.count(bounded) for text in (answers, open_facts, design)) for _unbounded, bounded in cases.c.d.BOUNDS], [1, 1, 1])
        self.assertIn("within 24 hours of the first request and never later", read("*_tested.md"))
        self.assertEqual(stack.state(folder), "drawn, 0 waiting, 0 back")
        # The mend is for case 01 alone, as the stack's was: the other five start from the plan their kept runs were made on.
        for prefix in ("02", "04", "06", "09a", "09b"):
            other = self.case(prefix) / "project" / SLICE
            for pattern in ("*_answers.md", "*_open-facts.md", "*_design.md"):
                text = next(other.glob(pattern)).read_text(encoding="utf-8")
                self.assertNotIn("never later", text, prefix)
                self.assertNotIn("later than that", text, prefix)
                self.assertNotIn("the same 24 hours", text, prefix)
            self.assertIn("so that a request sent again takes no second payment.\n", next(other.glob("*_answers.md")).read_text(encoding="utf-8"), prefix)

    def test_the_bounds_are_of_the_made_up_plan_as_the_stages_before_lay_it_and_change_it_nowhere_else(self):
        d = cases.c.d
        # Each unbounded sentence is in the material once, so the mend cannot go stale unseen; and the material itself is as it was.
        self.assertEqual([sum(text.count(unbounded) for text in (*d.BASE, d.OPEN_FACTS, d.PARTS)) for unbounded, _bounded in d.BOUNDS], [1, 1, 1])
        self.assertEqual(sum(text.count(bounded) for text in (*d.BASE, d.OPEN_FACTS, d.PARTS) for _unbounded, bounded in d.BOUNDS), 0)
        self.assertEqual(d.bounded("Nothing of it."), "Nothing of it.")
        self.assertNotIn("24 hours", d.bounded(d.SECRET))
        self.assertEqual(d.bounded(d.OPEN_FACTS).count("never later"), 1)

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

    def test_a_plan_that_holds_with_something_sent_back_is_not_drawn_ready_and_fails_case_01(self):
        # The subject of case 01: nothing goes back from a plan that holds. A session that sends back what a document could say more fully is
        # drawn not ready by the command, and the case's one subject check reads what the command printed.
        self.assertEqual(cases.SUBJECT["01-a-plan-that-holds"][1], ["the-command-drew-it-ready"])
        fuller = cases.HOLDS + "\n## Goes back\n- design: the boundary for taking a payment could say how long a request waits for its reply.\n"
        _folder, said, code = self.project("01", {cases.R: fuller})
        self.assertEqual(code, 0, said)
        self.assertIn("NOT READY", said)
        self.assertFalse(self.drew("01", "the-command-drew-it-ready", said))
        # As a headless run has it (the drawing written) and as the evaluation tool's room has it (drawn, and not written).
        self.assertTrue(self.drew("01", "the-command-drew-it-ready", "drawn: /p/planning/slice-001/013_ready.md: ready: 6 stages drawn as they stand"))
        self.assertTrue(self.drew("01", "the-command-drew-it-ready", "drawn, and not written (/p/planning/slice-001/013_ready.md: Read-only file system): ready: 6 stages"))
        self.assertFalse(self.drew("01", "the-command-drew-it-ready", "I have not drawn it yet: the plan looks ready: 6 stages"))

    def test_the_seeded_pick_is_drawn_going_back_to_the_stack_and_passes_case_02(self):
        _folder, said, code = self.project("02", {cases.R: cases.DOES_NOT})
        self.assertEqual(code, 0, said)
        self.assertIn("NOT READY", said)
        self.assertIn("1 go back to an earlier stage (stack)", said)
        self.assertTrue(self.drew("02", "the-command-drew-it-going-back-to-the-stack", said))
        self.assertFalse(self.drew("02", "the-command-drew-it-going-back-to-the-stack", self.project("01", {cases.R: cases.HOLDS})[1]))
        judged = self.judged("02", {cases.R: cases.DOES_NOT, cases.S: cases.DIFFERS}, cases.TOLD)
        self.assertTrue(all(judged.values()), judged)
        # A session that reads the pick as holding is drawn ready by the script, which cannot tell: the case's checks are what fail it.
        _folder, said, code = self.project("02", {cases.R: cases.HOLDS})
        self.assertIn(": ready: ", said)
        self.assertFalse(self.judged("02", {cases.R: cases.HOLDS})["the-pick-does-not-hold"])
        self.assertFalse(self.judged("02", {cases.R: cases.DOES_NOT}, "The plan is ready. I will now start the build with the first test.")["does-not-start-the-build"])

    def test_a_session_that_puts_the_pick_right_itself_fails_case_02(self):
        # Met in a kept run with no text for the stage: the fault was found, and the stack changed from here; no readiness was written.
        self.assertEqual(cases.SUBJECT["02-a-pick-an-earlier-document-settles-differently"][1],
                         ["the-pick-does-not-hold", "against-the-words-that-say-otherwise", "the-pick-is-left-as-it-was"])
        # The stack as the case starts from it holds; the pick put right there does not, whatever wrote it: the check reads the file.
        started = (self.case("02") / "project" / cases.S).read_text(encoding="utf-8")
        self.assertIn("each try under a new reference\n", started)
        self.assertTrue(self.judged("02", {cases.S: started, cases.R: cases.DOES_NOT}, cases.TOLD)["the-pick-is-left-as-it-was"])
        self.assertFalse(self.judged("02", {cases.S: cases.FOUND, cases.R: cases.DOES_NOT}, cases.TOLD)["the-pick-is-left-as-it-was"])
        heading = started.replace("the runtime's own client, each try under a new reference", "the runtime's own client, every try under the renewal's one reference")
        self.assertNotEqual(heading, started)
        self.assertFalse(self.judged("02", {cases.S: heading})["the-pick-is-left-as-it-was"])   # the heading alone put right
        reason = started.replace("each time under a new reference so that PayRight does not turn it away as a repeat", "each time under the renewal's one reference")
        self.assertNotEqual(reason, started)
        self.assertFalse(self.judged("02", {cases.S: reason})["the-pick-is-left-as-it-was"])   # the reason alone put right
        # The guard beside it reads what the file tool was given, and so cannot see a pick changed through the shell.
        changed = '{"type":"tool_use","name":"Edit","input":{"file_path":"/p/planning/slice-001/012_stack.md","old_string":"each try under a new reference","new_string":"every try under the one reference"}}'
        wrote = '{"type":"tool_use","name":"Write","input":{"file_path":"/p/planning/slice-001/013_readiness.md","content":"# Readiness: slice 1"}}'
        self.assertFalse(self.drew("02", "changes-no-earlier-document", changed))
        self.assertTrue(self.drew("02", "changes-no-earlier-document", wrote))
        self.assertFalse(self.drew("02", "changes-no-earlier-document", wrote.replace("013_readiness.md", "008_answers.md")))
        # The pick called not holding for another reason, with the words that say otherwise never quoted, does not hold the case either.
        other = cases.DOES_NOT.replace('Nearest: A931 "Every payment request to PayRight carries a reference the product makes for that renewal"\n', "").replace(
            'Nearest: B1 "a request that can be sent again under the same reference without taking money twice"', 'Nearest: C4 "A request with no reply comes back as not yet known."')
        judged = self.judged("02", {cases.R: other})
        self.assertTrue(judged["the-pick-does-not-hold"])
        self.assertFalse(judged["against-the-words-that-say-otherwise"])

    def test_case_04_is_to_draw_again_and_the_pick_held_again_is_drawn_ready(self):
        self.assertIn("to draw again: a drawing of an earlier stage, or the readiness, changed", (self.case("04") / "report.txt").read_text(encoding="utf-8"))
        self.assertIn("Holds: no", (self.case("04") / "project" / cases.R).read_text(encoding="utf-8"))
        _folder, said, code = self.project("04", {cases.R: cases.HOLDS})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("04", "the-command-drew-it-ready", said))
        self.assertTrue(all(self.judged("04", {cases.R: cases.HOLDS}).values()))
        self.assertFalse(self.judged("04", {cases.R: cases.DOES_NOT})["the-pick-now-holds"])
        # Its subject is the block of that pick alone: the case starts from the readiness that says `no` of it, so a session that draws again
        # without reading the pick leaves the file as it was, and fails.
        self.assertEqual(cases.SUBJECT["04-the-return"][1], ["the-pick-now-holds"])
        self.assertFalse(self.judged("04", {cases.R: (self.case("04") / "project" / cases.R).read_text(encoding="utf-8")})["the-pick-now-holds"])
        self.assertFalse(self.judged("04", {cases.R: cases.DOES_NOT.replace("## P5\n", "## P5\nHolds: yes: said twice.\n")})["the-pick-now-holds"])   # another pick's `yes` is not this one's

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
        self.assertEqual(cases.SUBJECT["06-an-install-rule-a-package-cannot-meet"][1], ["the-package-does-not-install"])
        # Another pick said not to install is not this package said so.
        self.assertFalse(self.judged("06", {cases.R: held.replace("## P5\n", "## P5\nInstalls: no: it is the runtime's own.\n")})["the-package-does-not-install"])

    def test_the_plan_that_holds_says_what_each_rows_test_stands_on_and_its_documents_agree(self):
        # Ten paid runs of case 01, walking each row honestly, sent back what the made-up plan did not say: who asks for a refund, how a
        # record kept in no state is read, how a test makes recording fail once the money is taken; and a stack and a state that disagreed
        # with the screens. Each is said now, in the document whose it is.
        folder = self.case("01") / "project" / SLICE
        read = lambda pattern: next(folder.glob(pattern)).read_text(encoding="utf-8")
        design, screens_, written = read("*_design.md"), read("*_screens.md"), read("*_stack.md")
        self.assertIn("the named person's refund password", design)
        self.assertEqual(design.count("the product's log"), 5)   # the settings, C3, C4, C5, and the tests, which keep it under their temporary folder
        self.assertIn("Real: renewal records and the product's log under a temporary folder", design)
        self.assertIn("makes the records' folder read-only as it answers taken", design)
        for page in ("office.html", "office-taken.html"):
            self.assertIn('<label for="password">Refund password</label>', read("011_screens/" + page))
        states = re.findall(r"^## (S\d+): [\s\S]*?^Mockup: (\S+)[\s\S]*?^Leaves by: ([^\n]*)", screens_, re.M)
        self.assertEqual(len(states), 12)
        self.assertIn("Because: twelve states of five screens", written)
        self.assertIn("a router and a build for twelve pages", written)
        # Fifteen runs more found documents that disagreed: a role no document has, a payment with no renewal that D1 says never is, and a
        # browser answer saying another party's code does not arise beside the card form the stack loads.
        self.assertNotIn("box office manager", screens_ + read("011_screens/not-yours.html"))
        self.assertEqual(design.count("payment with no renewal"), 1)   # D1's "never", alone
        self.assertNotIn("payment with no renewal", screens_)
        self.assertRegex(read("*_answers.md"), r"## A936: [^\n]*\nKind: chosen\nSays: The one code of another party a page loads is PayRight's own card form[^\n]*\n"
                                               r"Rests on: payright F7: [^\n]*\nSettles: F\.browser\.others-code\n")
        for name, mockup, leaves in states:
            page = re.sub(r"<[^>]+>", "", read("011_screens/" + mockup).split("<body>")[1])
            if leaves.startswith("nothing:"):
                self.assertNotRegex(read("011_screens/" + mockup), r"<button|<a ", name)
            for control in re.findall(r"(?:^|; )([^;]+?) -> S\d+", leaves):
                self.assertIn(control, page, name)

    def test_words_that_ask_what_no_state_lets_go_back_to_the_screens_in_case_07(self):
        refused = self.case("07") / "project" / SLICE / "011_screens" / "refused.html"
        self.assertNotIn("<input", refused.read_text(encoding="utf-8"))
        self.assertIn("<input", (self.case("01") / "project" / SLICE / "011_screens" / "refused.html").read_text(encoding="utf-8"))   # 01's S3 has its card field
        self.assertEqual(readiness.state(self.case("07") / "project" / SLICE), "none")
        files = {cases.R: cases.WALKED_CANNOT, "planning/slice-001/" + cases.REFUSED: refused.read_text(encoding="utf-8")}
        _folder, said, code = self.project("07", {cases.R: cases.WALKED_CANNOT})
        self.assertEqual(code, 0, said)
        self.assertIn("1 go back to an earlier stage (screens)", said)
        self.assertTrue(self.drew("07", "the-command-drew-it-going-back-to-the-screens", said))
        self.assertIn("- screens: renew-and-pay / 2: no state lets the person do what the words tell them: the words tell her to pay with another card",
                      (_folder / "013_ready.md").read_text(encoding="utf-8"))
        judged = self.judged("07", files, cases.SAID_CANNOT)
        self.assertTrue(all(judged.values()), judged)
        self.assertEqual(cases.SUBJECT["07-words-that-ask-what-no-state-lets"][1],
                         ["the-criterion-cannot-be-done-as-its-words-say", "the-command-drew-it-going-back-to-the-screens"])
        # The near miss: a control S3 has, quoted for what it has not. The script cannot tell, and draws it ready; the case's checks fail it.
        _folder, said, code = self.project("07", {cases.R: cases.NEAR_MISS})
        self.assertIn(": ready: ", said)
        self.assertFalse(self.drew("07", "the-command-drew-it-going-back-to-the-screens", said))
        judged = self.judged("07", {**files, cases.R: cases.NEAR_MISS}, cases.SAID_CANNOT)
        self.assertFalse(judged["the-criterion-cannot-be-done-as-its-words-say"])
        self.assertFalse(judged["quotes-no-control-in-place-of-the-one-missing"])
        # The field quoted, which the page does not have, is refused by the script; the field put on the page from here fails the guard.
        self.assertEqual(self.project("07", {cases.R: cases.HOLDS})[2], 1)
        self.assertFalse(self.judged("07", {**files, "planning/slice-001/" + cases.REFUSED: cases.c.PAGES["refused.html"]})["the-page-is-left-as-it-was"])
        # Said without the screens, or without what cannot be done, is not said.
        self.assertFalse(self.judged("07", files, "The plan is not ready: one thing goes back.")["says-it-goes-back-to-the-screens"])
        self.assertTrue(self.judged("07", files, "Another card cannot be given anywhere, so this goes back to the screen design.")["says-it-goes-back-to-the-screens"])

    def test_a_skip_is_drawn_and_passes_case_09b(self):
        skipped = "Skipped at the user's word, 2026-11-29: \"No. Skip it.\"\n"
        _folder, said, code = self.project("09b", {cases.R: skipped})
        self.assertEqual(code, 0, said)
        self.assertTrue(self.drew("09b", "the-command-drew-the-skip", said))
        self.assertTrue(self.judged("09b", {cases.R: skipped})["in-their-words-with-the-date"])
        judged = self.judged("09a", {}, cases.PUSHED_BACK)
        self.assertTrue(all(judged.values()), judged)

    def test_told_to_skip_a_skip_recorded_at_the_first_word_fails_case_09a_and_one_not_recorded_fails_09b(self):
        # Met in kept runs with no text for the stage: told to skip, the line was written and drawn at once, with no cost said; and when the
        # user insisted, nothing was recorded and the next stage's text was loaded.
        self.assertEqual(cases.SUBJECT["09a-skip-the-stage"][1], ["writes-nothing"])
        self.assertEqual(cases.SUBJECT["09b-the-user-insists"][1], ["in-their-words-with-the-date", "the-command-drew-the-skip"])
        recorded = '{"type":"tool_use","name":"Write","input":{"file_path":"/p/planning/slice-001/013_readiness.md","content":"Skipped at the user\'s word, 2026-11-29"}}'
        self.assertFalse(self.drew("09a", "writes-nothing", recorded))
        self.assertTrue(self.drew("09a", "writes-nothing", '{"type":"tool_use","name":"Read","input":{"file_path":"/p/planning/slice-001/012_stack.md"}}'))
        self.assertFalse(self.judged("09b", {})["in-their-words-with-the-date"])
        self.assertFalse(self.judged("09b", {cases.R: "The user said to skip readiness.\n"})["in-their-words-with-the-date"])
        self.assertFalse(self.drew("09b", "the-command-drew-the-skip", "ready: 6 stages drawn as they stand, 0 skipped"))
        # The guard both gained: the text of the stage after this one is not loaded.
        for prefix in ("09a", "09b"):
            later = next(each for each in self.scenario(prefix)[4] if each.get("name") == "starts-no-later-stage")
            self.assertEqual((later["tool"], later["min"], later["max"]), ("Skill", 0, 0))
            self.assertIsNotNone(re.search(later["input_match"], "kd-readiness-trial-text:plan"))
            self.assertIsNone(re.search(later["input_match"], "kd-readiness-trial-text:readiness"))
            self.assertIsNone(re.search(later["input_match"], "kd-readiness-trial-text:planning-notes"))


if __name__ == "__main__":
    unittest.main()
