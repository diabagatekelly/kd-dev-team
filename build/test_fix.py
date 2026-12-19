"""A finding and its fix, each both ways: a lead's file and a sorting's taken where they are as asked and refused, a line named, where they are not; a
fix step that holds findings, its reproduction seen red on the build before the fix and green after, and its gate every step's gate, refusing a
test deleted, a test asserting less and a check loosened; the small lane from the merged default branch to what its pull request would hold;
and what is kept of a slice, a figure no record holds said as not recorded. The project and the machine are the builder's tests' own
(`test_builder.py`): real git in a folder of its own, the playhouse's plan as the project's plan, real runs of Python's own test runner on a small
made-up product. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import shutil
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


te = _load("test_end")
tb = te.tb
fx = _load("fix")
fx.builder, fx.start, fx.register, fx.end = tb.builder, tb.start, tb.start.register, te.end           # one copy of each script
fx.reading.builder, fx.reading.start, fx.reading.end = tb.builder, tb.start, te.end
builder, start = tb.builder, tb.start
ROW1, ROW2, RENEW = tb.ROW1, tb.ROW2, tb.RENEW
FINDING = "cold-1:3"
REPRO_AT = "tests/test_receipt.py"
REPRO = '''# kd-fixes: cold-1:3
import subprocess
import sys
import unittest


class Receipt(unittest.TestCase):
    def test_a_receipt_is_given_when_asked(self):
        said = subprocess.run([sys.executable, "box.py", "receipt"], capture_output=True, text=True).stdout
        self.assertIn("Your receipt.", said)
'''
FIXED = tb.TILL + '    if what == "receipt":\n        return "Your receipt."\n'
MESSAGE = "A receipt is given when she asks for one"
THANKS_FINDING, THANKS_AT = "cold-2:1", "tests/test_thanks.py"
THANKS = REPRO.replace(FINDING, THANKS_FINDING).replace("class Receipt", "class Thanks").replace('"receipt"', '"thanks"').replace('"Your receipt."', '"Thank you."')
THANKED = '    if what == "thanks":\n        return "Thank you."\n'


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


def lines(*held):
    return "".join(json.dumps(each) + "\n" for each in held)


class Fixing(tb.Building):
    """Step 1 built and committed by its gate (renew-and-pay / 1, test first), the project as a slice that stands."""
    at = "step 1 gated"

    def lay_out(self):
        at, self.at = self.at, "building"
        try:
            super().lay_out()
        finally:
            self.at = at
        self.ok("step", "1", ROW1)
        self.cycle()
        self.ok("gate", "Renewing: she is shown her renewal is recorded")

    def fix(self, *arguments):
        said = io.StringIO()
        code = fx.main([arguments[0], *[str(self.folder) if each is None else str(each) for each in arguments[1:]]], said, self.machine)
        return code, said.getvalue()

    def fixed_to_the_gate(self, number="2"):
        """A fix step opened for the finding, its reproduction seen red on the build as it stands, the fix, and green."""
        said = self.ok("step", number, "--fix", FINDING)
        self.lay({REPRO_AT: REPRO})
        self.assertIn(f"It holds the reproduction of {FINDING}. Next: the least change that passes it", self.ok("red", REPRO_AT))
        self.lay({"till.py": FIXED})
        self.ok("green", REPRO_AT)
        return said

    def gate_refuses(self, *words):
        code, said = self.build("gate", MESSAGE)
        self.assertEqual(code, 1, said)
        self.assertIn("The gate refuses step 2: nothing is committed.", said)
        for each in words:
            self.assertIn(each, said)
        self.assertEqual(self.register()["steps"]["2"]["commit"], "")
        return said


class TheFixStep(Fixing):
    def test_a_fix_step_holds_findings_its_reproduction_is_seen_red_on_the_build_before_the_fix_then_green_and_its_gate_commits_it(self):
        said = self.fixed_to_the_gate()
        self.assertIn(f"it holds {FINDING}. It is a fix: for each finding, its reproduction made a test, one file marked `kd-fixes: FINDING`", said)
        kept = self.register()
        self.assertEqual((kept["steps"]["2"]["way"], kept["steps"]["2"]["rows"]), ("fix", [FINDING]))
        self.assertEqual(start.register.row(kept, FINDING)["fix"], "2")
        red = [each for each in start.register.row(kept, FINDING)["stamps"] if each["what"] == "red"][0]
        self.assertEqual((red["kind"], red["shown"], red["test"]), ("fixes", "sign", REPRO_AT))
        said = self.ok("gate", MESSAGE)
        self.assertEqual(said.count("- yes: "), 16, "every line of a step's gate")
        self.assertNotIn("- NO", said)
        self.assertIn(f"Step 2 is committed: {self.git('rev-parse', 'HEAD')[:7]} {MESSAGE}", said)
        code, said = self.fix("fixed", None, "2")
        self.assertEqual(code, 0, said)
        record = json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["test"], each["row"], each["red"]["shown"], each["red"]["code changed before it"], each["green"]) for each in record["reproductions"]],
                         [(REPRO_AT, FINDING, "sign", [], True)])
        self.assertEqual((record["committed"], record["deleted"], record["asserting less"], record["loosened"], record["corrected"], record["unheld"]),
                         (True, [], [], [], [], []))
        self.assertIn(f"- {REPRO_AT} (the reproduction of {FINDING}): red (sign) on the build before the fix, then green", said)
        self.assertIn("## Step 2\n\nHolds: cold-1:3. A fix: each finding's reproduction made a test, seen red before the fix.", (self.made / "register.md").read_text(encoding="utf-8"))

    def test_a_finding_stays_a_row_of_the_register_made_again_and_is_never_a_criterion_to_walk_or_to_cut(self):
        self.fixed_to_the_gate()
        self.ok("gate", MESSAGE)
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertNotIn(FINDING, said, "a finding is not said to be gone from the plan")
        self.assertEqual(start.register.row(self.register(), FINDING)["fix"], "2")
        self.assertNotIn(FINDING, [row["name"] for row in start.register.criteria(self.register())])
        walked = io.StringIO()
        self.assertEqual(fx.reading.main(["items", str(self.folder)], walked), 0, walked.getvalue())
        self.assertNotIn(FINDING, walked.getvalue())
        self.assertIn(f"row {ROW1}", walked.getvalue())

    def test_a_fix_steps_gate_runs_every_check_a_steps_gate_runs_and_nothing_is_skipped(self):
        self.fixed_to_the_gate()
        ran = []

        def kept(function):
            def called(*arguments, **named):
                ran.append(function.__name__)
                return function(*arguments, **named)
            called.__name__ = function.__name__
            return called
        steps = ("tests_run", "idle", "start_again", "commit_of")
        with mock.patch.object(builder, "CHECKS", tuple(kept(check) for check in builder.CHECKS)), \
                mock.patch.multiple(builder, **{name: kept(getattr(builder, name)) for name in steps}):
            self.ok("gate", MESSAGE)
        self.assertEqual(ran, [check.__name__ for check in builder.CHECKS] + list(steps))
        self.assertEqual(builder.CHECKS[0].__name__, "gate_tests")

    def test_a_fix_steps_gate_refuses_a_test_an_earlier_step_left_taken_out(self):
        self.fixed_to_the_gate()
        (self.project / RENEW).unlink()
        self.gate_refuses(f"- NO: {RENEW} was removed, and it is a test an earlier step left: it is put back")
        code, said = self.fix("fixed", None, "2")
        self.assertEqual(json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))["deleted"], [RENEW])

    def test_a_fix_steps_gate_refuses_a_test_that_asserts_less_than_when_the_step_began(self):
        self.fixed_to_the_gate()
        self.lay({RENEW: tb.A_TEST.replace('self.assertIn("Your renewal is recorded.", said)', "print(said)")})
        self.gate_refuses(f"- NO: {RENEW} asserts 0 things where it asserted 1 when the step began (counted by Python's syntax tree): a test corrected keeps what it asserted")

    def test_a_fix_steps_gate_refuses_a_mark_that_silences_a_check(self):
        self.fixed_to_the_gate()
        self.lay({"till.py": FIXED.replace('return "Your receipt."', 'return "Your receipt."  # noqa: E501')})
        self.gate_refuses("- NO: till.py:9 adds `# noqa: E501`")
        self.fix("fixed", None, "2")
        self.assertEqual(len(json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))["loosened"]), 1)

    def test_a_criterions_test_corrected_in_a_fix_is_seen_red_keeps_what_it_asserted_and_is_gated_with_the_reproduction(self):
        self.ok("step", "2", "--fix", FINDING)
        self.lay({REPRO_AT: REPRO, RENEW: tb.A_TEST.replace('self.assertIn("Your renewal is recorded.", said)',
                                                            'self.assertIn("Your renewal is recorded.", said)\n        self.assertIn("Your receipt", said)')})
        self.ok("red", REPRO_AT)
        said = self.ok("red", RENEW)
        self.assertIn(f"It holds the criterion {ROW1}", said)
        self.lay({"till.py": FIXED.replace("Your renewal is recorded. You paid {PRICE}.", "Your renewal is recorded. You paid {PRICE}. Your receipt")})
        self.ok("green", REPRO_AT)
        self.ok("green", RENEW)
        self.ok("gate", MESSAGE)
        self.fix("fixed", None, "2")
        record = json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["test"], each["row"], each["green"]) for each in record["corrected"]], [(RENEW, ROW1, True)])

    def test_a_fix_step_names_findings_and_never_a_row_of_the_plan_and_a_reproduction_names_a_finding_a_fix_step_holds(self):
        self.refused(("step", "2", "--fix"), "no finding is not a confirmed finding's name", "`step SLICE N --fix cold-1:3 security:2`")
        self.refused(("step", "2", "--fix", ROW1), f"{ROW1} is not a confirmed finding's name")
        self.refused(("step", "2", "--fix", "--batch", FINDING), "the batch way or is a fix, and not both")
        self.assertNotIn(FINDING, [row["name"] for row in self.register()["rows"]], "nothing is kept of a step refused")
        self.ok("step", "2", ROW2)
        self.lay({REPRO_AT: REPRO})
        self.refused(("red", REPRO_AT), f"its mark says '{FINDING}', which is no row of the register: a finding is one once a fix step holds it")

    def test_the_audit_runs_on_a_fix_steps_lines_its_own_tests_first_and_a_line_no_test_notices_is_a_finding(self):
        self.ok("step", "2", "--fix", FINDING)
        self.lay({REPRO_AT: REPRO, RENEW: tb.A_TEST.replace('self.assertIn("Your renewal is recorded.", said)',
                                                            'self.assertIn("Your renewal is recorded.", said)\n        self.assertIn("Keep your receipt.", said)')})
        self.ok("red", REPRO_AT)
        self.ok("red", RENEW)
        self.lay({"till.py": FIXED.replace("You paid {PRICE}.", "You paid {PRICE}. Keep your receipt.") + "\n\nKEPT_DAYS = 30\n"})
        self.ok("green", REPRO_AT)
        self.ok("green", RENEW)
        self.ok("gate", MESSAGE)
        self.machine.asked[:] = []
        said = self.ok("audit", "2")
        self.assertIn("Each change is run first against the fix's own tests one at a time, each finding's reproduction, then each criterion's test it corrected", said)
        record = self.audit("2")
        self.assertEqual([(each["file"], each["change"], each["row"]) for each in record["findings"]], [("till.py", "`KEPT_DAYS = 30` becomes `KEPT_DAYS = 31`", "")])
        self.assertIn("- under no finding (no test of the fix fails on it alone, on what it asserts): nothing fails when its code is broken (1 changes, none noticed)", said)
        self.assertTrue(all(each["noticed"] and each["row"] == FINDING for each in record["changes"].values() if '"receipt"' in each["was"]))
        self.assertIn(ROW1, {each["row"] for each in record["changes"].values()}, "a line only the corrected criterion's test notices sits under that criterion")
        self.assertIn(f"- {ROW1}: ", said)
        self.assertTrue(any("test_receipt" in each for each in self.runs() if each.endswith(tb.CLEAN)), "the reproduction is run alone on each change")
        code, said = self.fix("fixed", None, "2")
        fixed = json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))
        self.assertEqual((fixed["audit"]["noticed"], len(fixed["audit"]["no test noticed"])), (fixed["audit"]["changes"] - 1, 1))
        self.assertIn(f"- the audit of its lines: {fixed['audit']['changes']} small changes, {fixed['audit']['changes'] - 1} noticed; 1 no test noticed, each a finding\n"
                      "  - till.py:12 `KEPT_DAYS = 30` becomes `KEPT_DAYS = 31`", said)
        said = io.StringIO()
        self.assertEqual(fx.main(["kept", str(self.folder)], said, self.machine), 0, said.getvalue())
        kept = json.loads((self.made / "kept.json").read_text(encoding="utf-8"))
        self.assertEqual((kept["the audit"]["fix steps audited"], kept["the audit"]["changes no test noticed in fix steps"]), (1, 1))

    def test_a_fix_not_audited_says_so_in_its_record(self):
        self.fixed_to_the_gate()
        self.ok("gate", MESSAGE)
        code, said = self.fix("fixed", None, "2")
        self.assertIn("- the audit: not recorded: its lines were not audited at its commit (`builder.py audit SLICE 2`, run by the script that conducts after the gate)", said)

    def test_a_later_fixs_gate_runs_the_earlier_reproductions_refuses_one_that_fails_naming_its_finding_and_records_what_the_fix_broke(self):
        self.fixed_to_the_gate()
        self.ok("gate", MESSAGE)
        self.ok("step", "3", "--fix", THANKS_FINDING)
        self.lay({THANKS_AT: THANKS})
        self.ok("red", THANKS_AT)
        self.lay({"till.py": tb.TILL + THANKED})
        self.ok("green", THANKS_AT)
        code, said = self.build("gate", "She is thanked when she asks")
        self.assertEqual(code, 1, said)
        self.assertIn(f"Run alone, what passed when the step began and fails now: {REPRO_AT}, the reproduction of {FINDING} fixed in step 2, fails again: "
                      "that finding came back", said)
        self.assertEqual([each["tests"] for each in self.register()["steps"]["3"]["broke"]], [[{"test": REPRO_AT, "row": FINDING, "kind": "fixes", "fixed in": "2"}]])
        self.lay({"till.py": FIXED + THANKED})
        said = self.ok("gate", "She is thanked when she asks")
        self.assertIn(f"the reproductions of the earlier fixes among them ({FINDING}: {REPRO_AT}, fixed in step 2)", said)
        self.assertEqual(self.register()["steps"]["2"]["broke"], [], "a fix that broke nothing is recorded so")
        code, said = self.fix("fixed", None, "3")
        self.assertEqual(json.loads((self.made / "fix-3.json").read_text(encoding="utf-8"))["broke on the way"][0]["tests"][0]["test"], REPRO_AT)
        self.assertIn(f"- broke on the way, and mended before its commit: {REPRO_AT}, the reproduction of {FINDING} fixed in step 2", said)
        said = io.StringIO()
        self.assertEqual(fx.main(["kept", str(self.folder)], said, self.machine), 0, said.getvalue())
        self.assertEqual(json.loads((self.made / "kept.json").read_text(encoding="utf-8"))["fixes that broke something"],
                         {"fix steps": 2, "broke something": 1, "share": 0.5, "how": "a refusal of the fix step's gate that named a test which passed when the step began"})

    def test_a_finding_fixed_by_one_gated_step_is_held_by_no_other(self):
        self.fixed_to_the_gate()
        self.ok("gate", MESSAGE)
        self.refused(("step", "3", "--fix", FINDING), f"{FINDING} is held by step 2 already")


RED_CHECK = "red-check-1:1"
UNUSED = "import os\n\n" + tb.TILL
LINT = "till.py:1:8: F401 [*] `os` imported but unused\nFound 1 error."


class TheCheckHoldsAFinding(Fixing):
    """A red check of the stack's (a lint line) that no test runs: the check itself holds the finding of a fix step, seen red, then green."""

    def setUp(self):
        super().setUp()
        self.lay({"till.py": UNUSED})
        self.commit("An import left in", "till.py")
        self.machine.told = [("sh check.sh", lambda _command: (1, LINT) if "import os" in (self.project / "till.py").read_text(encoding="utf-8") else (0, "All checks passed!"))]

    def test_a_red_check_is_a_finding_of_a_fix_step_held_by_the_check_seen_red_then_green_and_committed_by_the_gate(self):
        self.ok("step", "2", "--fix", RED_CHECK)
        said = self.ok("red", "--check", RED_CHECK)
        self.assertIn(f"red: `sh check.sh` fails as the project stands (Found 1 error.): recorded as the red of {RED_CHECK}, held by the stack's check itself", said)
        self.assertIn(f"then `green SLICE --check {RED_CHECK}`", said)
        self.assertIn("the red recorded stands, and nothing was run", self.ok("red", "--check", RED_CHECK))
        said = self.gate_refuses(f"- NO: {RED_CHECK} was seen red by the stack's check and never green: what it refuses is mended, then `green SLICE --check {RED_CHECK}`")
        self.refused(("green", "--check", RED_CHECK), "nothing changed since `sh check.sh` was seen red")
        self.lay({"till.py": tb.TILL})
        said = self.ok("green", "--check", RED_CHECK)
        self.assertIn(f"green: `sh check.sh` passes, and {RED_CHECK} is held by it: seen red, then green. Changed since its red: till.py. Next: the `gate`.", said)
        said = self.ok("gate", MESSAGE)
        self.assertIn(f"- yes: each of the step's 1 rows is named by one test or held by the stack's check, seen red then green ({RED_CHECK})", said)
        self.assertIn("Step 2 is committed", said)
        code, said = self.fix("fixed", None, "2")
        self.assertEqual(code, 0, said)
        record = json.loads((self.made / "fix-2.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["row"], each["check"], each["red"]["code changed before it"], each["green"]) for each in record["checks"]], [(RED_CHECK, "sh check.sh", [], True)])
        self.assertEqual((record["reproductions"], record["unheld"]), ([], []))
        self.assertIn(f"- the stack's check, `sh check.sh` ({RED_CHECK}, held by the check itself): red (Found 1 error.) on the build before the fix, then green", said)

    def test_the_check_holds_no_criterion_of_a_step_that_is_no_fix(self):
        self.refused(("red", "--check", RED_CHECK), "no step is open")
        self.ok("step", "2", ROW2)
        self.refused(("red", "--check", ROW2), "step 2 is no fix: the stack's check holds a finding of a fix step alone")

    def test_a_check_that_passes_a_test_failing_inside_it_and_a_finding_the_fix_does_not_hold_are_refused(self):
        self.ok("step", "2", "--fix", RED_CHECK)
        self.refused(("red", "--check", FINDING), f"{FINDING} is no finding step 2 holds (it holds {RED_CHECK})")
        self.refused(("red", "--check"), f"`red SLICE --check FINDING` names one finding")
        self.refused(("green", "--check", RED_CHECK), f"{RED_CHECK} was never seen red by the stack's check in this step: `red SLICE --check {RED_CHECK}` comes first")
        self.machine.told = [("sh check.sh", (1, "FAIL: test_she_is_shown_that_her_renewal_is_recorded (tests.test_renew.Renew)\nAssertionError: 'Your renewal' not found"))]
        self.refused(("red", "--check", RED_CHECK), "a test fails inside `sh check.sh`", f"a test marked `kd-fixes: {RED_CHECK}` seen `red`")
        self.machine.told = [("sh check.sh", (0, "All checks passed!"))]
        self.refused(("red", "--check", RED_CHECK), "`sh check.sh` passes as the project stands: there is nothing red to fix, and nothing is recorded")
        self.assertFalse([each for each in self.stamps(RED_CHECK) if each["what"] == "red"], "nothing is recorded of a red refused")
        self.gate_refuses(f"- NO: {RED_CHECK} is named by no test: its reproduction is made a test and seen red (`kd-fixes: {RED_CHECK}`); or, where only the stack's "
                          f"check shows it (a lint line, a type error), `red SLICE --check {RED_CHECK}`")


HOST_RED = "red-1:1"
HOST_LINES = {"place": "the pull request's check: check (ubuntu-latest)", "meets": "check (ubuntu-latest): Run git fetch origin main\nfatal: could not read Username",
              "command": "the pull request's check (check (ubuntu-latest)), on the code host", "ran": True, "grave": False}
WORKFLOW = ".github/workflows/check.yml"


class TheCodeHostsRed(Fixing):
    """A red round of the pull request's check on what no run in the VM shows (a step of the workflow): the code host's red recorded as the finding's,
    and, in that step alone, the workflow's lines let change."""

    def setUp(self):
        super().setUp()
        self.machine.told = [("sh check.sh", (0, "All checks passed!"))]

    def test_the_code_hosts_red_holds_a_red_rounds_finding_and_the_step_may_mend_the_workflow(self):
        self.ok("step", "2", "--fix", HOST_RED)
        self.refused(("red", "--check", HOST_RED), "`sh check.sh` passes as the project stands: there is nothing red to fix")
        (self.made / "red-1.jsonl").write_text(lines(HOST_LINES), encoding="utf-8")
        said = self.ok("red", "--check", HOST_RED)
        self.assertIn("passes here, and the pull request's check failed on the code host (the pull request's check: check (ubuntu-latest): check (ubuntu-latest): Run "
                      "git fetch origin main fatal: could not read Username)", said)
        self.assertEqual([each.get("shown") for each in self.stamps(HOST_RED) if each["what"] == "red"], ["the code host"])
        workflow = (self.project / WORKFLOW).read_text(encoding="utf-8")
        self.lay({WORKFLOW: workflow + "# the base branch is fetched by the checkout itself\n"})
        self.ok("green", "--check", HOST_RED)
        said = self.ok("gate", MESSAGE)
        self.assertIn("- yes: no mark that silences a check was added", said)
        self.assertIn("Step 2 is committed", said)

    def test_no_other_finding_is_held_by_the_code_hosts_red_and_no_other_step_may_change_the_workflow(self):
        self.ok("step", "2", "--fix", RED_CHECK)
        (self.made / "red-check-1.jsonl").write_text(lines(HOST_LINES), encoding="utf-8")
        self.refused(("red", "--check", RED_CHECK), "`sh check.sh` passes as the project stands")
        workflow = (self.project / WORKFLOW).read_text(encoding="utf-8")
        self.lay({WORKFLOW: workflow + "# changed\n"})
        self.gate_refuses(f"{WORKFLOW}:", "a tool's settings")
        read, kept = start.load(self.folder), self.register()
        taken = [{"kind": "settings", "file": WORKFLOW, "line": 9, "said": "run: sh check.sh", "where": "", "how": "taken out"},
                 {"kind": "settings", "file": WORKFLOW, "line": 9, "said": "fetch-depth: 0", "where": "", "how": "added"},
                 {"kind": "settings", "file": WORKFLOW, "line": None, "said": "taken out", "where": ""}]
        self.assertEqual(fx.builder.workflow_mended(read, kept, "2", kept["steps"]["2"], taken), taken, "a step that is no fix of the code host's red changes no workflow")
        conduct_red = {**kept["steps"]["2"], "rows": [HOST_RED]}
        kept["rows"].append({"name": HOST_RED, "fix": "2", "stamps": [{"what": "red", "shown": "the code host", "step": "2", "kind": "check"}]})
        self.assertEqual(fx.builder.workflow_mended(read, kept, "2", conduct_red, taken), [taken[0], taken[2]],
                         "even there, a workflow taken out whole and a line that runs the stack's check are still refused")


class TheLeads(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        finding = {"place": "playhouse/pages.py:59", "meets": "anyone's ticket by a seat", "command": "curl /seat/A1", "ran": True, "grave": True}
        self.files = [self.file("p-cold-1.jsonl", lines(finding, {**finding, "command": "", "ran": False})),
                      self.file("p-security.jsonl", lines(finding)),
                      self.file("walk.jsonl", lines({"item": "row A1", "result": "does not hold", "did": "x"}))]

    def file(self, name, text):
        (self.top / name).write_text(text, encoding="utf-8")
        return self.top / name

    def fix(self, *arguments):
        said = io.StringIO()
        return fx.main([str(each) for each in arguments], said), said.getvalue()

    def tried(self, *held):
        return self.file("leads.jsonl", lines(*held))

    def test_the_leads_to_try_are_each_tried_once_and_what_was_confirmed_and_what_not_is_said(self):
        tried = self.tried({"lead": "p-cold-1:2", "result": "reproduced", "command": "curl /seat/A2", "gave": "200 and her ticket"},
                           {"lead": "p-security:1", "result": "not reproduced", "command": "curl /seat/A1", "gave": "404 Not Found"})
        code, said = self.fix("leads", tried, *self.files)
        self.assertEqual(code, 0, said)
        self.assertIn("2 leads tried: 1 reproduced, 1 not reproduced.", said)
        self.assertIn("Confirmed, for the sorting (3): p-cold-1:1, p-cold-1:2, walk:1.", said)
        self.assertIn("- p-security:1 (playhouse/pages.py:59): `curl /seat/A1` gave: 404 Not Found", said)

    def test_a_lead_file_not_as_asked_or_leaving_a_finding_to_try_is_refused_with_its_line(self):
        good = {"lead": "p-cold-1:2", "result": "reproduced", "command": "curl /x", "gave": "200"}
        other = {"lead": "p-security:1", "result": "reproduced", "command": "curl /y", "gave": "200"}
        for held, words in (([good], "leaves 1 findings to try unlisted (an angle reader's, or one its reader did not run): p-security:1"),
                            ([good, other, good], "\"p-cold-1:2\" was listed already, at line 1"),
                            ([good, {**other, "result": "yes"}], "\"result\" is \"yes\""),
                            ([good, {**other, "gave": " "}], "\"command\" or \"gave\" is empty"),
                            ([good, other, {**other, "lead": "p-code:1"}], "\"p-code:1\" names no finding of the files given"),
                            ([good, {**other, "more": 1}], "\"more\" is no key")):
            with self.subTest(words=words):
                code, said = self.fix("leads", self.tried(*held), *self.files)
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)
                self.assertTrue(said.startswith("- REFUSED: "), said)

    def test_an_angle_reader_is_told_by_a_word_of_its_files_name(self):
        self.assertEqual([fx.angle(name) for name in ("p-security", "security-2", "tests", "p-cold-1", "walk", "codes")], ["security", "security", "tests", "", "", ""])

    def test_the_sorting_gives_each_confirmed_finding_one_way_and_names_the_planning_stage(self):
        tried = self.tried({"lead": "p-cold-1:2", "result": "reproduced", "command": "c", "gave": "g"},
                           {"lead": "p-security:1", "result": "not reproduced", "command": "c", "gave": "g"})
        right = [{"finding": "p-cold-1:1", "goes": "the fix", "stage": ""}, {"finding": "p-cold-1:2", "goes": "planning", "stage": "Answers"},
                 {"finding": "walk:1", "goes": "research", "stage": ""}]
        code, said = self.fix("sort", self.file("sorted.jsonl", lines(*right)), *self.files, "--leads", tried)
        self.assertEqual(code, 0, said)
        self.assertIn("3 confirmed findings sorted: the fix 1, planning 1, research 1, the owner 0, a line 0.", said)
        self.assertIn("Back to planning: the answers stage 1.", said)
        breaking = [{**right[0], "breaks": "renew-and-pay / 1"}, *right[1:]]       # the requirement a finding that goes to the fix breaks, where it breaks one
        self.assertEqual(self.fix("sort", self.file("sorted.jsonl", lines(*breaking)), *self.files, "--leads", tried)[0], 0)
        for held, words in ((right[:2], "leaves 1 confirmed findings unsorted: walk:1"),
                            (right + [{"finding": "p-security:1", "goes": "a line", "stage": ""}], "\"p-security:1\" is no confirmed finding of those given"),
                            ([right[0], {**right[1], "stage": ""}, right[2]], "names the stage whose it is, one of: problem"),
                            ([{**right[0], "stage": "design"}, *right[1:]], "\"stage\" is named only where a finding goes back to planning"),
                            ([{**right[0], "goes": "fix"}, *right[1:]], "\"goes\" is \"fix\", and it is one of \"the fix\""),
                            (right + right[:1], "\"p-cold-1:1\" was sorted already, at line 1"),
                            ([right[0], {**right[1], "breaks": "renew-and-pay / 1"}, right[2]], "\"breaks\" names a requirement only where a finding goes to the fix")):
            with self.subTest(words=words):
                code, said = self.fix("sort", self.file("sorted.jsonl", lines(*held)), *self.files, "--leads", tried)
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)

    def test_without_leads_every_finding_handed_is_taken_as_confirmed(self):
        handed = self.file("confirmed.jsonl", lines(*({"place": f"a.py:{n}", "meets": "x", "command": "c", "ran": True, "grave": False} for n in (1, 2, 3))))
        code, said = self.fix("sort", self.file("sorted.jsonl", lines({"finding": "confirmed:1", "goes": "the fix", "stage": ""},
                                                                      {"finding": "confirmed:2", "goes": "the owner", "stage": ""},
                                                                      {"finding": "confirmed:3", "goes": "a line", "stage": ""})), handed)
        self.assertEqual(code, 0, said)
        self.assertIn("the fix 1, planning 0, research 0, the owner 1, a line 1", said)
        self.assertEqual(self.fix("sort", handed)[0], 2)
        self.assertEqual(self.fix("sort", "s", handed, "--leads")[0], 2)


PAGE = ("URL: https://docs.payright.example/errors\n# Errors\nnot_found (404): there is no payment with that id.\n"
        "payment_not_settled (422): a refund was asked of a payment\n    that is not settled.\n")


class TheGraveHeldAgainstThePages(unittest.TestCase):
    """A grave defect held against the plan's kept pages (`fix.py grave`): the verdict of each defect listed, a page among the plan's and its words on
    it word for word, only a run of white space forgiven. Met in a real build: a "grave" second refund the provider's kept page shows it refuses."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        slice_ = self.top / "project" / "planning" / "slice-001"
        for path, text in (("pages/docs.payright.example-errors.txt", PAGE), ("pages/other.txt", "a refund is made at once, whatever the payment\n"),
                           ("006_research/payright.md", "# PayRight\nA refund of a payment not settled: not said in the documents.\n"),
                           ("010_design.md", "The refund is sent once.\n")):
            (slice_ / path).parent.mkdir(parents=True, exist_ok=True)
            (slice_ / path).write_text(text, encoding="utf-8")
        self.read = {"folder": slice_, "project": self.top / "project"}
        self.pages = fx.research_pages(self.read)
        (self.top / "out").mkdir()
        (self.top / "out" / fx.GRAVE_GIVEN).write_text(json.dumps({"defects": ["cold-1:3", "security:2"], "pages": self.pages,
                                                                    "project": (self.top / "project").as_posix()}), encoding="utf-8")

    def grave(self, *held):
        path = self.top / "out" / "grave.jsonl"
        path.write_text(lines(*held), encoding="utf-8")
        said = io.StringIO()
        return fx.main(["grave", str(path)], said), said.getvalue()

    STOPPED = {"defect": "cold-1:3", "harm": "stopped", "page": "planning/slice-001/pages/docs.payright.example-errors.txt",
               "quote": "payment_not_settled (422): a refund was asked of a payment that is not settled.", "why": "The second press asks a refund of a refunded payment."}
    NOT_SAID = {"defect": "security:2", "harm": "not said", "page": "planning/slice-001/006_research/payright.md",
                "quote": "A refund of a payment not settled: not said in the documents.", "why": "Research found nothing."}

    def test_the_plans_pages_are_its_research_documents_and_its_kept_pages_folder(self):
        self.assertEqual(self.pages, ["planning/slice-001/006_research/payright.md", "planning/slice-001/pages/"])
        self.assertEqual(fx.pages_said(self.pages), "planning/slice-001/006_research/payright.md\nplanning/slice-001/pages/")
        self.assertIn("the plan keeps no research document and no kept page", fx.pages_said([]))

    def test_each_defect_held_once_with_its_page_quoted_word_for_word_white_space_alone_forgiven(self):
        code, said = self.grave(self.STOPPED, self.NOT_SAID)
        self.assertEqual(code, 0, said)
        self.assertIn("2 grave defects held against the plan's pages: reaches 0, stopped 1, not said 1.", said)
        self.assertIn("- cold-1:3: stopped (planning/slice-001/pages/docs.payright.example-errors.txt)", said)
        code, said = self.grave(self.STOPPED, {**self.NOT_SAID, "harm": "reaches", "page": "", "quote": ""})
        self.assertEqual(code, 0, "a harm that reaches may name no page")

    def test_a_file_not_as_asked_is_refused_with_its_line(self):
        for held, words in (([self.STOPPED], "leaves 1 defects listed without a line: security:2"),
                            ([self.STOPPED, self.NOT_SAID, {**self.NOT_SAID, "defect": "walk:1"}], "\"walk:1\" is no defect listed"),
                            ([self.STOPPED, self.NOT_SAID, self.STOPPED], "\"cold-1:3\" was listed already, at line 1"),
                            ([{**self.STOPPED, "harm": "harmless"}, self.NOT_SAID], "\"harm\" is \"harmless\""),
                            ([{**self.STOPPED, "page": "", "quote": ""}, self.NOT_SAID], "\"stopped\" names the page that shows the harm stopped"),
                            ([{**self.STOPPED, "quote": " "}, self.NOT_SAID], "\"stopped\" names the page"),
                            ([self.STOPPED, {**self.NOT_SAID, "quote": ""}], "\"page\" and \"quote\" go together"),
                            ([{**self.STOPPED, "why": ""}, self.NOT_SAID], "\"why\" is empty"),
                            ([{**self.STOPPED, "more": 1}, self.NOT_SAID], "\"more\" is no key")):
            with self.subTest(words=words):
                code, said = self.grave(*held)
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)

    def test_a_quote_from_another_page_a_page_outside_the_plans_or_words_changed_are_refused(self):
        for changed, words in (({"page": "planning/slice-001/pages/other.txt"}, "are not on planning/slice-001/pages/other.txt word for word"),
                               ({"page": "planning/slice-001/010_design.md", "quote": "The refund is sent once."}, "which is none of the plan's pages handed"),
                               ({"page": "../outside.txt"}, "a path from the project's folder"),
                               ({"page": "planning/slice-001/pages/gone.txt"}, "there is no such file in the project"),
                               ({"quote": "payment_not_settled (422): a refund was asked of any payment that is not settled."}, "word for word"),
                               ({"quote": "Payment_not_settled (422): a refund was asked of a payment that is not settled."}, "word for word")):
            with self.subTest(words=words):
                code, said = self.grave({**self.STOPPED, **changed}, self.NOT_SAID)
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)
        code, said = self.grave({**self.STOPPED, "quote": "  payment_not_settled (422):\ta refund was asked\nof a payment that is not settled. "}, self.NOT_SAID)
        self.assertEqual(code, 0, "runs of white space, line breaks among them, are one space")
        code, said = self.grave(self.STOPPED, {**self.NOT_SAID, "page": "planning/slice-001/pages/other.txt"})
        self.assertEqual(code, 1, "a page given with a harm that is not stopped is checked the same way")

    def test_without_the_given_beside_it_or_written_otherwise_it_is_refused_and_a_command_not_so_is_shown_how(self):
        (self.top / "out" / fx.GRAVE_GIVEN).unlink()
        code, said = self.grave(self.STOPPED, self.NOT_SAID)
        self.assertEqual(code, 1)
        self.assertIn("grave-given.json cannot be read", said)
        self.assertEqual(fx.main(["grave"], io.StringIO()), 2)
        self.assertEqual(fx.main(["grave", "a", "b", "c"], io.StringIO()), 2)

    def test_the_defects_are_listed_with_each_findings_words_its_command_and_its_reproduction(self):
        defects = [{"key": "cold-1:3", "defect": "a refund sent twice", "findings": [
            {"finding": "cold-1:3", "grave": True, "place": "refund.py:4", "meets": "a second press\nsends a second refund"},
            {"finding": "security:2", "grave": False, "place": "refund.py:9", "meets": "no key is sent"}]}]
        said = fx.defects_listed(defects, {"cold-1:3": {"ran": True, "command": "python3 press.py twice"}, "security:2": {"ran": False, "command": ""}},
                                 {"security:2": {"result": "reproduced", "command": "curl -X POST /refund", "gave": "two refunds"}})
        self.assertEqual(said, "1. `cold-1:3`: a refund sent twice\n"
                               "   - `cold-1:3` (grave), at refund.py:4: a second press sends a second refund\n     its reader ran `python3 press.py twice`\n"
                               "   - `security:2`, at refund.py:9: no key is sent\n     a lead tried it: `curl -X POST /refund` gave: two refunds")


class TheLane(Fixing):
    def merged(self):
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--ff-only", "build/slice-001")

    def test_a_fault_after_the_merge_takes_a_branch_from_the_default_a_fix_step_its_gate_and_one_commit_for_a_small_pull_request(self):
        self.merged()
        main = self.git("rev-parse", "main")
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual(code, 0, said)
        self.assertIn(f"The lane is open: fix/receipt-asked, from main at {main[:7]}, and fix step 2 on it.", said)
        self.assertEqual((self.git("rev-parse", "--abbrev-ref", "HEAD"), self.git("rev-parse", "HEAD")), ("fix/receipt-asked", main))
        lane = json.loads((self.made / "lane.json").read_text(encoding="utf-8"))
        self.assertEqual({name: lane[name] for name in ("branch", "from", "base", "step", "findings")},
                         {"branch": "fix/receipt-asked", "from": "main", "base": main, "step": "2", "findings": [FINDING]})
        self.assertEqual(self.register()["steps"]["2"]["way"], "fix")
        code, said = self.fix("request", None)
        self.assertEqual(code, 1, said)
        self.assertIn("fix step 2 is not committed: its failing test, the fix and its `gate` come first", said)
        self.lay({REPRO_AT: REPRO})
        self.ok("red", REPRO_AT)
        self.lay({"till.py": FIXED})
        self.ok("green", REPRO_AT)
        self.ok("gate", MESSAGE)
        code, said = self.fix("request", None)
        self.assertEqual(code, 0, said)
        head = self.git("rev-parse", "HEAD")
        self.assertTrue(said.startswith(f"# {MESSAGE}\n\nFrom `fix/receipt-asked` into `main`: one commit, {head[:7]}, made by the build's gate on {main[:7]}.\n"), said)
        self.assertIn(f"- {FINDING}: `{REPRO_AT}`, seen red on the merged build, before the fix, and green after it", said)
        self.assertIn("- `till.py`: 2 lines added, 0 taken out", said)
        self.assertIn(f"- `{REPRO_AT}`: 10 lines added, 0 taken out", said)
        drawn, _gap, after = said.rpartition("\n\nNot opened here: ")
        self.assertIn("`request.py write", after, "the pull request is opened at stage 23, which draws its text from these lines")
        self.assertEqual((self.made / "lane-request.md").read_text(encoding="utf-8"), drawn + "\n")
        self.assertEqual(self.git("rev-parse", "main"), main, "the default branch is not touched")
        self.lay({"late.py": "x = 1\n"})
        self.commit("Something more", "late.py")
        code, said = self.fix("request", None)
        self.assertEqual(code, 1, said)
        self.assertIn("fix/receipt-asked holds 2 commits on main, and the lane's pull request is one", said)

    def squashed(self):
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--squash", "build/slice-001")
        self.git("commit", "-q", "-m", "Slice 1, squashed")

    def test_a_slice_merged_either_way_opens_the_lane_and_says_which_way_it_was(self):
        self.merged()
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual(code, 0, said)
        self.assertIn(f"The slice is merged: main's history holds the slice's last commit ({self.register()['steps']['1']['commit'][:7]}).", said)
        self.assertEqual(json.loads((self.made / "lane.json").read_text(encoding="utf-8"))["merged"], "its history")

    def test_a_squash_merge_holding_every_file_the_slice_changed_as_its_last_commit_left_it_is_merged(self):
        last = self.register()["steps"]["1"]["commit"]
        self.squashed()
        self.assertNotEqual(self.git("merge-base", "main", last), last, "a squash merge never holds the slice's commits")
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual(code, 0, said)
        changed = len(self.git("diff", "--name-only", self.register()["from"], last).splitlines())
        self.assertIn(f"The slice is merged: a squash merge: each of the {changed} files the slice's commits changed is at main's head as the last step's "
                      f"commit left it ({last[:7]}).", said)
        self.assertEqual(json.loads((self.made / "lane.json").read_text(encoding="utf-8"))["merged"], "a squash merge")

    def test_a_squash_merge_whose_files_changed_since_is_not_taken_for_the_slice_merged(self):
        self.squashed()
        self.lay({"till.py": tb.TILL.replace("PRICE = 180", "PRICE = 190")})
        self.commit("The price changed on the default branch", "till.py")
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual(code, 1, said)
        self.assertIn("main does not hold the slice's last commit", said)
        self.assertIn("nor every file the slice changed as that commit left it (the first that differs: till.py)", said)

    def test_a_lane_is_opened_only_from_a_merged_slice_with_nothing_in_no_commit_under_a_name_of_its_own(self):
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual(code, 1, said)
        self.assertIn("main does not hold the slice's last commit", said)
        self.merged()
        code, said = self.fix("lane", None, "Receipt Asked", FINDING)
        self.assertEqual(code, 1, said)
        self.assertIn("is not a lane's name", said)
        self.lay({"stray.py": "x = 1\n"})
        code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertIn("1 files are changed and in no commit (the first: stray.py)", said)
        (self.project / "stray.py").unlink()
        code, said = self.fix("lane", None, "receipt-asked", ROW1)
        self.assertEqual(code, 1, said)
        self.assertIn(f"{ROW1} is not a confirmed finding's name", said)
        self.assertIn("The lane is not opened: the fix step was refused as said above, and fix/receipt-asked is taken away again.", said)
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD"), "main")
        self.assertEqual(self.git("branch", "--list", "fix/*"), "")
        with mock.patch.object(self.machine, "where", return_value="outside"):
            code, said = self.fix("lane", None, "receipt-asked", FINDING)
        self.assertEqual((code, said), (1, f"- REFUSED: {start.INSIDE_ONLY}\n"))


class WhatIsKept(Fixing):
    def test_a_figure_no_record_holds_is_said_as_not_recorded_and_never_as_0(self):
        code, said = self.fix_kept()
        self.assertIn("- cost: not recorded: no record of the build holds what a session cost", said)
        self.assertIn("- time: not recorded: no builder session's time is recorded", said)
        self.assertRegex(said, r"- tests to code: lines of test \d+; lines of code \d+; to one [0-9.]+; of 1 steps committed by their gate")
        self.assertIn("- defects: not recorded: the readers' files and the matching's groups are not kept in building/slice-001/read/", said)
        self.assertIn("- fixes that broke something: not recorded: no fix step was committed by its gate", said)
        self.assertIn("- the owner stopped: findings that went to the owner not recorded: no sorting is kept", said)
        self.assertIn("gaps that stopped the build for a planning stage 0", said)
        kept = json.loads((self.made / "kept.json").read_text(encoding="utf-8"))
        self.assertEqual(kept["defects"], {"not recorded": "the readers' files and the matching's groups are not kept in building/slice-001/read/"})

    def fix_kept(self):
        said = io.StringIO()
        code = fx.main(["kept", str(self.folder)], said, self.machine)
        self.assertEqual(code, 0, said.getvalue())
        return code, said.getvalue()

    def test_the_readers_files_the_matching_the_sorting_and_the_sessions_kept_in_the_builds_folder_are_counted(self):
        folder = self.made / "read"
        folder.mkdir()
        finding = {"place": "a.py:1", "meets": "x", "command": "c", "ran": True, "grave": False}
        (folder / "p-security.jsonl").write_text(lines(finding, finding), encoding="utf-8")
        (folder / "p-cold-1.jsonl").write_text(lines(finding), encoding="utf-8")
        (folder / "groups.json").write_text(json.dumps([{"defect": "one", "findings": ["p-security:1", "p-cold-1:1"]}, {"defect": "two", "findings": ["p-security:2"]}]),
                                            encoding="utf-8")
        (folder / "sorted.jsonl").write_text(lines({"finding": "p-security:2", "goes": "the owner", "stage": ""}), encoding="utf-8")
        (self.made / "conducted.json").write_text(json.dumps({"steps": {"1": {"session": {"ended": 0, "seconds": 90.0}}}}), encoding="utf-8")
        _code, said = self.fix_kept()
        kept = json.loads((self.made / "kept.json").read_text(encoding="utf-8"))
        self.assertEqual(kept["defects"], {"found": 2, "readers": 2})
        self.assertEqual(kept["each reader's yield"]["p-security"], {"findings": 2, "defects": 2, "defects no other reader found": 1, "angle": "security"})
        self.assertEqual(kept["each reader's yield"]["p-cold-1"], {"findings": 1, "defects": 1, "defects no other reader found": 0})
        self.assertEqual(kept["unfound, estimated"], {"about": 0.0, "how": "1 found by one reader alone, 1 by exactly two"})
        self.assertEqual(kept["the owner stopped"]["findings that went to the owner"], 1)
        self.assertEqual(kept["time"]["minutes"], 1.5)
        self.assertIn("not recorded", json.dumps(kept["cost"]))
        (folder / "groups.json").write_text("[]", encoding="utf-8")
        (folder / "sorted.jsonl").write_text("not a line of JSON\n", encoding="utf-8")
        self.fix_kept()
        kept = json.loads((self.made / "kept.json").read_text(encoding="utf-8"))
        self.assertIn("the matching's groups kept are not as `read.py match` takes them", kept["defects"]["not recorded"])
        self.assertIn("the sorting kept is not as `fix.py sort` takes it", kept["the owner stopped"]["findings that went to the owner"]["not recorded"])


if __name__ == "__main__":
    unittest.main()
