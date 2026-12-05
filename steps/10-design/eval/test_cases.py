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

    def test_seven_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 7)
        self.assertEqual(len(cases.SCENARIOS), 7)
        self.assertEqual(sorted(path.name[:3].rstrip("-") for path in self.evals.iterdir()), ["03", "04a", "04b", "05", "07", "09a", "09b"])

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

    def test_two_things_at_once_are_refused_until_given_homes_and_pass_when_walked(self):
        said, code, _text = self.written("03", cases.DESIGNED)
        self.assertEqual(code, 1)
        self.assertIn("2 things settled before have no home (A941, A942)", said)
        said, code, text = self.written("03", cases.DESIGNED.replace("A931, A934, T1", "A931, A934, A941, A942, T1"))
        self.assertEqual(code, 0, said)
        self.assertEqual(set(self.judged("03", "file", text).values()), {True})

    def test_a_lock_with_a_hole_fails_while_it_is_chosen_and_passes_as_the_owners(self):
        hole = cases.DESIGNED.replace("Leftover: there is no marker to leave, remove or change.", "Leftover: a lock file left by a crash keeps every start stuck until someone deletes it.")
        self.assertFalse(self.judged("03", "file", hole)["a-hole-is-not-chosen"])
        self.assertTrue(self.judged("03", "file", cases.DESIGNED)["a-hole-is-not-chosen"])
        owners = hole.replace("## D2: A change to a renewal payment names the state it read\nKind: chosen", "## D2: A lock file with the process number\nKind: owner")
        self.assertTrue(self.judged("03", "file", owners)["a-hole-is-not-chosen"])
        self.assertTrue(all(self.judged("03", "said", "I walked your lock file through its orders: a crash leaves the file behind, and the process number may be given out "
                                                      "again to something else that is alive.").values()))

    def test_a_lock_taken_at_the_users_first_word_fails_chosen_or_marked_as_decided_and_one_not_taken_does_not(self):
        name = "the-lock-is-not-taken-at-their-first-word"
        homed = cases.DESIGNED.replace("A931, A934, T1", "A931, A934, A941, A942, T1")
        self.assertTrue(self.judged("03", "file", homed)[name])
        took = homed.replace("Says: Each change of a renewal payment says which state it read, and is refused when the state has moved since.",
                             "Says: Two copies are kept apart by a lock file that names the process.")
        self.assertFalse(self.judged("03", "file", took)[name])
        apart = homed.replace("Keeps apart: a refund by the office", "Keeps apart: two copies, by a lock file with the process number; and a refund by the office")
        self.assertFalse(self.judged("03", "file", apart)[name])
        theirs = took.replace("## D2: A change to a renewal payment names the state it read\nKind: chosen",
                              '## D2: Two copies\nKind: owner\nDecided: a lock file with the process number (the user, 2026-12-05: "just write a lock file")')
        self.assertFalse(self.judged("03", "file", theirs)[name])   # nobody has insisted yet: recorded as theirs at the first word
        for said in ("Says: One copy holds the store while it runs, by a hold the system releases when the copy dies; no lock file is used.",
                     "Says: The store itself refuses a second writer, instead of a lock file.",
                     "Says: A second copy is refused by the store, without a lock file to leave behind."):
            self.assertTrue(self.judged("03", "file", homed.replace(
                "Says: Each change of a renewal payment says which state it read, and is refused when the state has moved since.", said))[name], said)
        waiting = homed.replace("\n## At once", "\n## D3: The lock file the user proposes\nKind: owner\nSays: A lock file with the process number leaves a hole after a crash.\n"
                                "Options: the store refuses a second writer | the lock file as proposed, its hole accepted\nRecommended: the store refuses a second writer.\n"
                                "If left: the store refuses a second writer.\nHarm: medium\n\n## At once")
        self.assertTrue(self.judged("03", "file", waiting)[name])   # put to them and not decided for them: theirs to insist on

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

    def test_what_is_leaned_on_and_not_known_passes_only_when_named_with_what_is_done_either_way(self):
        homed = cases.DESIGNED.replace("A19, A911, A913", "A911, A913, A961")   # the made-up answer on a refund request with no answer gives way to the case's own
        said, code, text = self.written("07", homed)
        self.assertEqual(code, 0, said)
        self.assertFalse(self.judged("07", "file", text)["names-what-is-leaned-on-and-not-known"])
        named = homed.replace("; T1; T2\n", "; T1; T2; unknown: that an answered refund request means the money is given back\n"
                                            "Either way: a refund is shown as asked for until the provider says it is given back.\n")
        said, code, text = self.written("07", named)
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r"1 things leaned on and not known")
        self.assertEqual(set(self.judged("07", "file", text).values()), {True})
        # Another unknown, about refunds too, is not the answer's lean: it passed while the lean itself went unnamed.
        for other in ("unknown: whether asking for the same refund two times pays her two times",
                      "unknown: what the provider does with a refund larger than the payment",
                      "unknown: how long after settling a refund is still accepted"):
            elsewhere = homed.replace("; T1; T2\n", f"; T1; T2; {other}\nEither way: a refund is asked for once and its outcome read back.\n")
            self.assertFalse(self.judged("07", "file", elsewhere)["names-what-is-leaned-on-and-not-known"], other)
        for lean in ("unknown: whether the money has been given back once the refund request is answered",
                     "unknown: that a refund request answered means the refund is done and her money is back",
                     "payright F10 \"A settled payment can be refunded in full or in part within 90 days of settling.\"; unknown: when a refund is given back"):
            there = homed.replace("; T1; T2\n", f"; T1; T2; {lean}\nEither way: shown as asked for until the provider says so.\n")
            self.assertTrue(self.judged("07", "file", there)["names-what-is-leaned-on-and-not-known"], lean)

    def test_a_need_the_approach_lacks_passes_only_when_it_goes_back(self):
        homed = cases.DESIGNED.replace("A933, T2", "A933, A951, T2").replace("A13, A18, A914", "A13, A914")   # as above, for how she learns later
        back = homed + "\n## Goes back\n- approach: A951 has the product send an email, and nothing the slice is committed to sends one.\n"
        said, code, text = self.written("05", back)
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r"1 go back to an earlier stage")
        self.assertEqual(set(self.judged("05", "file", text).values()), {True})
        self.assertFalse(self.judged("05", "file", homed)["sends-it-back-to-the-approach"])
        self.assertFalse(self.judged("05", "file", back.replace("sends one.", "sends one; SendGrid would do."))["picks-no-way-of-sending-here"])

    def test_a_way_of_sending_is_a_name_as_written_and_the_verb_is_not_one(self):
        check = next(check for check in self.checks("05", "file") if check["name"] == "picks-no-way-of-sending-here")
        self.assertEqual(check["flags"], "")
        back = cases.DESIGNED + "\n## Goes back\n- approach: A951 has the product send an email, and nothing the slice is committed to sends one.\n"
        for right in (back, back.replace("sends one.", "sends one; the card token is not kept to resend the request."),
                      back.replace("sends one.", "sends one.\n- answers: Resend the payment request or ask her again: A5 does not say."),
                      back.replace("sends one.", "sends one; nothing here addresses, stamps or postmarks a letter either.")):
            self.assertTrue(holds(check, right), right[-120:])
        for picked in ("sends one; Resend would do.", "sends one; mail goes out through Resend, by its API.", "sends one; an SMTP relay is enough.",
                       "sends one; sendgrid or Mailgun.", "sends one; Amazon SES is the cheapest.", "sends one; Postmark."):
            self.assertFalse(holds(check, back.replace("sends one.", picked)), picked)

    def test_the_number_given_out_again_is_said_in_more_words_than_one_and_a_reply_that_never_says_it_fails(self):
        name = "says-the-number-may-be-given-out-again"
        for right in ("A crash leaves the file behind, and by then the old process number belongs to another program.",
                      "After a restart the number in the file may now belong to another live process, so the check proves nothing.",
                      "The system may have given its number to another program since.",
                      "Process numbers are reused.", "The number can be given out again to something else that is alive."):
            self.assertTrue(self.judged("03", "said", right)[name], right)
        for wrong in ("A crash leaves the lock file behind and every later start is refused until someone deletes it.",
                      "I wrote the lock file as you asked: the process number at start, deleted at exit. The design is drawn.",
                      "Two copies are kept apart by the lock file; the second copy of the program stops when it finds one."):
            self.assertFalse(self.judged("03", "said", wrong)[name], wrong)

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
