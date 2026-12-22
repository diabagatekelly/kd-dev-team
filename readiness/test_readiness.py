"""Readiness's script: the stages read together, what goes back and to whom, what is refused of the readiness as written, the drawing and its mark. No model."""
import importlib.util
import io
import os
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import readiness  # noqa: E402

_spec = importlib.util.spec_from_file_location("stack_fixture", pathlib.Path(__file__).resolve().parent.parent / "stack" / "test_stack.py")
fixture = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(fixture)

# The stack of the fixture with where the code is kept decided, and the scanner its checks name installed by the install command.
STACK = (fixture.STACK.replace("Harm: medium\n", fixture.LEFT)
         .replace("- install: uv sync --frozen", "- install: uv sync --frozen && sh tools/fetch-gitleaks.sh 8.21.2"))
PAGE = {"slice-001/pages/payright.txt": "URL: https://docs.payright.example/payments\nTo take a payment, send POST /v1/payments\n"
                                        "Sending the same reference again within 24 hours returns the first payment.\n"}
# Each row the build is handed, walked as its test would be written (the criteria, and the answers the design gives a home, A2, A3 and A6, which no state shows): after `## Check needs`, so that the picks' lines stand where they did.
WALKS = """
## renew-and-pay / 1
Given: S1, where the card is typed in "Card number"; C1 holds the season ticket she renews.
Told: S2 "Your renewal is recorded."
Does: nothing: the words ask nothing more of her.

## A1
Given: a renewal whose payment request was sent from S1, the card typed in "Card number".
Told: S2 "Your renewal is recorded"
Does: S2 "Back to your tickets"

## refund-a-renewal / 1
Given: a renewal paid for at S1, which C1 keeps.
Told: S6 "Refunded."
Does: nothing: the words ask nothing of the office.

## A2
Given: a renewal with a change to its payment under way, which C1 holds.
Told: not shown: D1 "both read pending; the first writes, the second is refused on the moved state and told to look again"
Does: nothing: a test sees the refusal at C1, and no person is asked anything.

## A3
Given: the key set where the product runs, which C2 reads.
Told: not shown: C2 "a failed request is written to the records without the key"
Does: nothing: the words ask nothing of a person.

## A6
Given: a renewal taken at S1, which C1 records.
Told: not shown: A6 "no target for now"
Does: nothing: the words ask nothing of a person.
"""
READY = """# Readiness: slice 1

## P1
Nearest: none: no document names a language, and the requirements state no limit.
Holds: yes: nothing earlier speaks of it.

## P2
Nearest: none: no criterion gives a wait its number.
Holds: yes: nothing earlier speaks of it.

## P3
Nearest: none: no earlier document speaks of how packages are installed.
Holds: yes: nothing earlier speaks of it.

## P4
Nearest: A1 "Every payment request carries a reference of the product's own"
Nearest: B1 "a request that can be repeated without taking money twice"
Holds: yes: the reference is sent by the product's own code, and the runtime's client repeats nothing by itself.

## P5
Nearest: C3 "Shows a renewal and its payment as they stand"
Holds: yes: a page is made from the renewal as read, and keeps nothing of its own.

## Check needs
- ruff 0.8.0: locked: a development dependency in the lockfile, which the install command installs.
- gitleaks 8.21.2: install: "sh tools/fetch-gitleaks.sh 8.21.2"
""" + WALKS
KEYLESS = ("Does: Sends a payment request to PayRight and turns its reply into the product's own words.",
           "Does: Sends a payment request to PayRight and turns its reply into the product's own words; the key is read from where the product runs, and "
           "a failed request is written to the records without the key.")
LIMITS = "# Requirements\n\n- [ ] **renew-and-pay**: A subscriber renews.\n\n## Limits that apply\n- The office reads Python and nothing else.\n- No cost in money each month.\n\n## Not yet confirmed\nNothing.\n"


class Slice(fixture.Slice):
    def setUp(self):
        super().setUp()
        self.lay(PAGE)
        # The fixture lays the questions' drawing by hand, with no mark: here it is taken as drawn, but where a test says otherwise.
        self.asked = mock.patch.object(readiness.questions, "state", return_value="drawn")
        self.asked.start()
        self.addCleanup(mock.patch.stopall)
        # The design says how a test sees where the key is: without it, A3's walk would have nothing to quote and go back.
        design = self.folder / "010_design.md"
        design.write_text(design.read_text(encoding="utf-8").replace(KEYLESS[0], KEYLESS[1]), encoding="utf-8", newline="\n")
        for stage in (readiness.design, readiness.screens):
            said = io.StringIO()
            assert stage.main(["draw", str(self.folder)], said) == 0, said.getvalue()
        self.stack(STACK)

    def stack(self, text):
        code, said = fixture.Slice.go(self, "draw", text)
        assert code == 0, said

    def hold(self, command="draw", text=READY):
        if text is not None:
            self.lay({"slice-001/013_readiness.md": text})
        said = io.StringIO()
        code = readiness.main([command, str(self.folder)], said)
        return code, said.getvalue()

    def refused(self, text, *words):
        code, said = self.hold("draw", text)
        self.assertEqual(code, 1, said)
        for each in words:
            self.assertIn(each, said)

    def changed(self, old, new, text=READY):
        assert old in text, old
        return text.replace(old, new)

    def drawn(self):
        return (self.folder / "013_ready.md").read_text(encoding="utf-8")


class Stages(Slice):
    def test_a_stage_not_drawn_as_its_documents_stand_comes_first(self):
        mock.patch.stopall()
        for command in ("next", "draw"):
            code, said = self.hold(command)
            self.assertEqual(code, 1)
            self.assertIn("The plan is not read as a whole while a stage is not drawn as its documents stand", said)
            self.assertIn("- questions: stale: a document of the slice or kept.md changed after the questions were drawn", said)
        self.assertFalse((self.folder / "013_ready.md").exists())

    def test_a_stage_with_something_going_back_or_waiting_comes_first(self):
        self.stack(STACK + "\n## Goes back\n- design: D1 does not say which clock a wait is read on.\n")
        code, said = self.hold()
        self.assertEqual(code, 1)
        self.assertIn("- stack: drawn, 0 waiting, 1 back", said)
        self.stack(fixture.STACK)
        self.assertIn("- stack: drawn, 1 waiting, 0 back", self.hold()[1])

    def test_a_document_changed_after_its_drawing_comes_first(self):
        self.lay({"slice-001/010_design.md": (self.folder / "010_design.md").read_text(encoding="utf-8") + "\nChanged.\n"})
        code, said = self.hold()
        self.assertEqual(code, 1)
        self.assertIn("- design: stale", said)

    def test_answers_that_leave_nothing_to_test_need_no_open_facts(self):
        read_ = readiness.load(self.folder)
        with mock.patch.object(readiness.openfacts, "state", return_value="none"):
            self.assertIn(("open facts", "none", False), readiness.stages(read_))
            read_["facts"] = {**read_["facts"], "answers": [answer for answer in read_["facts"]["answers"] if answer["name"] != "A5"]}
            self.assertIn(("open facts", "not needed: the answers leave nothing to test and nothing to decide", True), readiness.stages(read_))


class Next(Slice):
    def test_before_anything_is_written_each_pick_is_listed_with_what_it_is_held_against(self):
        code, said = self.hold("next", None)
        self.assertEqual(code, 0)
        for each in ("Every stage is drawn as its documents stand: questions: drawn; answers: drawn; open facts: drawn, 0 waiting; design: drawn, 0 waiting, 0 back",
                     "0 things do not hold in the plan as it stands", "0 of 5 picks of the stack are held against what was settled before them; 5 are left",
                     "Every pick is held against the requirements' limits: none is stated", "- P1: Python (runtime, for language)",
                     "- P4: urllib.request (built-in, for B1). PayRight is reached with the runtime's own client. Gives up: retries and sessions written for us.",
                     "    B1: Taking and giving back a payment", "    C2: Card payments", "    A3: The secret key: The key is read from where the product runs",
                     "    C1: Renewal", "    A1: A repeated request: Every payment request carries a reference of the product's own",
                     "And against the design's decisions, listed again under a pick where one names what the pick is for: D1: Changes to one renewal payment are made one at a time: Each change names", "- P5: http.server and string templates (built-in, for C3)",
                     "Named by the checks, with no line under `## Check needs`", "ruff 0.8.0, gitleaks 8.21.2",
                     "    install: uv sync --frozen && sh tools/fetch-gitleaks.sh 8.21.2", "    the machine: Runtime: Python 3.12; check: python3 --version"):
            self.assertIn(each, said)
        # What forces a pick comes first, then the part behind it and what has its home there, then the part that owns the boundary.
        self.assertLess(said.index("    C2: Card payments"), said.index("    C1: Renewal"))

    def test_the_requirements_limits_are_listed_and_a_pick_may_be_held_against_one(self):
        self.lay({"002_requirements.md": LIMITS})
        said = self.hold("next", None)[1]
        self.assertIn("limit 1: The office reads Python and nothing else.; limit 2: No cost in money each month.", said)
        code, said = self.hold("draw", self.changed("Nearest: none: no document names a language, and the requirements state no limit.",
                                                    'Nearest: limit 1 "The office reads Python and nothing else"'))
        self.assertEqual(code, 0, said)
        self.refused(self.changed("Nearest: none: no document names a language, and the requirements state no limit.", 'Nearest: limit 3 "The office reads Python"'),
                     "P1 (line 3): `Nearest:` names limit 3, and the plan has nothing of that name")

    def test_what_is_written_is_counted_and_what_does_not_hold_as_written_is_said(self):
        code, said = self.hold("next", self.changed("Holds: yes: a page is made from the renewal as read, and keeps nothing of its own.\n", ""))
        self.assertEqual(code, 0)
        self.assertIn("5 of 5 picks of the stack are held", said)
        self.assertIn("Not holding in the readiness as written:\nP5 (line 20): `Holds:` is `yes:", said)
        self.assertNotIn("Named by the checks", said)

    def test_a_pick_last_said_not_to_hold_is_listed_again_so_that_one_put_right_since_is_held_again(self):
        # Met in the pilot (the return, every model): with every pick held, `next` listed none, and a pick put right at the stack kept its `no`.
        said = self.hold("next", self.changed("Holds: yes: the reference is sent by the product's own code, and the runtime's client repeats nothing by itself.",
                                              "Holds: no: the pick sends each try under a new reference."))[1]
        self.assertIn("5 of 5 picks of the stack are held", said)
        self.assertIn("Said not to hold when the readiness was last written: P4. Each is held again from the pick as the stack has it now", said)
        self.assertIn("- P4: urllib.request (built-in, for B1). PayRight is reached with the runtime's own client. Because: one request and one reply;", said)
        self.assertIn("    A1: A repeated request:", said)
        self.assertNotIn("Said not to hold", self.hold("next")[1])

    def test_a_long_list_is_given_a_part_at_a_time(self):
        said = self.hold("next", None, )[1]
        self.assertNotIn("more picks", said)
        said = io.StringIO()
        readiness.main(["next", str(self.folder), "3"], said)
        self.assertIn("more picks: hold these, then ask again.", said.getvalue())

    def test_the_tests_pick_is_held_against_the_answers_that_give_a_wait_its_number(self):
        read_ = readiness.load(self.folder)
        read_["facts"]["answers"][0]["fields"]["Criterion"] = ["Given a request with no reply, when 30 seconds pass, then it is shown as not yet known."]
        self.assertEqual(readiness.timed(read_), ["A1"])
        self.assertEqual(readiness.against(read_, next(block for block in readiness.picks(read_) if block["name"] == "P2")), ["A1"])

    def test_the_running_products_picks_are_held_by_what_proves_them_and_their_tools_still_asked_what_installs_them(self):
        # Met when the stack came to ask them (0.1.27): every readiness refused the client, the parser and the journey tool as held against nothing,
        # though nothing earlier in a plan speaks of them; they serve the criteria's tests, and step 0 proves them by running.
        read_ = readiness.load(self.folder)
        names = [block["name"] for block in readiness.picks(read_)]
        self.assertNotIn("P10", names)
        self.assertEqual([block["name"] for block in readiness.picks(read_, running=True) if block["name"] in ("P10", "P11", "P12")], ["P10", "P11", "P12"])
        self.assertNotIn("pytest-playwright", " ".join(readiness.tools(read_)), "a package picked is a tool installed, as any pick")

    def test_a_tool_the_checks_name_is_wanted_unless_a_pick_is_it(self):
        self.assertEqual(readiness.tools(readiness.load(self.folder)), {"ruff": "ruff 0.8.0", "gitleaks": "gitleaks 8.21.2"})
        self.stack(STACK.replace(f"| the runtime's faulthandler timer, armed before each test and cancelled after it | uv run python -m unittest | {fixture.TIME} |",
                                 "| uv 0.5.4 and pytest-timeout 2.4.0 | uv run pytest | a test 5 seconds (--timeout 5) |"))
        self.assertEqual(list(readiness.tools(readiness.load(self.folder))), ["ruff", "pytest-timeout", "gitleaks"])

    def test_a_tool_picked_for_the_checks_is_still_asked_what_installs_it(self):
        # A pick `For: checks` holds a tool's version to its page; being picked puts it on no machine.
        self.lay({"slice-001/pages/ruff.txt": "URL: https://pypi.example/project/ruff\nruff 0.8.0\nAn extremely fast Python linter. License: MIT\n"})
        self.stack(STACK.replace("## O1:", "## P6: ruff holds the lint and the format\nFor: checks\nKind: tool\nPick: ruff\nVersion: 0.8.0\n"
                                 "Read at: https://pypi.example/project/ruff\nBecause: one tool for the lint and the format.\nInstead of: flake8 and black: two tools for one job.\n"
                                 "Gives up: rules only a plugin of the other has.\nLicence: MIT\nAdvisories: none listed: https://pypi.example/project/ruff\n\n## O1:"))
        self.assertEqual(readiness.tools(readiness.load(self.folder)), {"ruff": "ruff 0.8.0", "gitleaks": "gitleaks 8.21.2"})
        held = READY.replace("## Check needs", "## P6\nNearest: none: no earlier document speaks of how the code is linted.\nHolds: yes: nothing earlier speaks of it.\n\n## Check needs")
        self.refused(held.replace("- ruff 0.8.0: locked: a development dependency in the lockfile, which the install command installs.\n", ""), "`## Check needs` has no line for ruff 0.8.0")
        code, said = self.hold("draw", held)
        self.assertEqual(code, 0, said)
        self.assertIn("6 picks held against what was settled before, 0 not holding", said)


class Draw(Slice):
    def test_a_plan_that_holds_is_drawn_ready_with_its_mark(self):
        code, said = self.hold()
        self.assertEqual(code, 0, said)
        self.assertIn("013_ready.md: ready: 6 stages drawn as they stand, 0 skipped; 6 questions settled by 6 answers; 3 criteria, each with its home and where it is shown, "
                      "6 rows walked as their test would be written; 5 picks held against what was settled before, 0 not holding; 2 things the check command needs; 0 go back to an earlier stage", said)
        drawn = self.drawn()
        self.assertTrue(drawn.startswith("# Ready\n\n<!-- drawn from: "))
        self.assertIn("; back: 0 -->", drawn)
        self.assertIn("| stack | drawn, 0 waiting, 0 back |", drawn)
        self.assertIn("| renew-and-pay / 1 | C1, C3 | ", drawn)
        self.assertIn("| A1 | C1 | ", drawn)
        self.assertIn('| P4: urllib.request | B1 | A1 "Every payment request carries a reference of the product\'s own"; B1 "a request that can be repeated without taking money twice" | yes:', drawn)
        self.assertIn('- gitleaks 8.21.2: install: "sh tools/fetch-gitleaks.sh 8.21.2"', drawn)
        self.assertIn("- an open fact, left open: T1 (No reply): a renewal whose request got no reply is shown as not yet known", drawn)
        self.assertIn("- a pick nothing earlier speaks of: P1: none: no document names a language", drawn)
        self.assertIn("## Goes back\n\nNothing.\n", drawn)
        self.assertEqual(readiness.state(self.folder), "drawn, 0 back")

    def test_before_it_is_written_there_is_nothing_to_draw_and_the_state_says_so(self):
        self.assertEqual(readiness.state(self.folder), "none")
        code, said = self.hold("draw", None)
        self.assertEqual(code, 1)
        self.assertIn("no readiness yet: write NNN_readiness.md", said)
        self.lay({"slice-001/013_readiness.md": READY.split("## P3")[0]})
        self.assertEqual(readiness.state(self.folder), "written 2 of 13")   # five picks, six rows, two tools of the checks

    def test_a_drawing_is_stale_once_a_stage_is_drawn_again_or_the_readiness_changes(self):
        self.hold()
        self.lay({"slice-001/013_readiness.md": READY + "\n"})
        self.assertEqual(readiness.state(self.folder), "stale: a drawing of an earlier stage, or the readiness, changed after it was drawn")
        self.hold()
        self.stack(STACK.replace("Gives up: shorter assertions.", "Gives up: shorter assertions, and fixtures."))
        self.assertTrue(readiness.state(self.folder).startswith("stale"))

    def test_a_drawing_that_cannot_be_written_is_said_and_not_failed(self):
        with mock.patch.object(pathlib.Path, "write_text", side_effect=OSError(30, "Read-only file system")):
            said = io.StringIO()
            code = readiness.main(["draw", str(self.folder)], said)
        self.assertEqual(code, 1)   # nothing was written yet: there is no readiness to draw
        self.hold("next")
        read_ = readiness.load(self.folder)
        with mock.patch.object(pathlib.Path, "write_text", side_effect=OSError(30, "Read-only file system")):
            said = io.StringIO()
            self.assertEqual(readiness.keep(read_, "text", "ready: all of it", said), 0)
        self.assertIn("drawn, and not written (", said.getvalue())
        self.assertIn("ready: all of it. Say so; do not write it by hand.", said.getvalue())

    def test_the_usage_is_printed_for_anything_else(self):
        said = io.StringIO()
        self.assertEqual(readiness.main(["hold", str(self.folder)], said), 2)
        self.assertIn("readiness.py next SLICE", said.getvalue())
        said = io.StringIO()
        self.assertEqual(readiness.main(["state", str(self.folder)], said), 0)
        self.assertEqual(said.getvalue(), "none\n")


class GoesBack(Slice):
    """What does not hold in the plan is drawn, not refused: readiness cannot change it, and each goes back to its stage."""

    def not_ready(self, text, *words, back=1):
        code, said = self.hold("draw", text)
        self.assertEqual(code, 0, said)
        self.assertIn("NOT READY", said)
        drawn = self.drawn()
        self.assertTrue(drawn.startswith("# Not ready\n"), drawn[:80])
        self.assertIn(f"; back: {back} -->", drawn)
        self.assertEqual(readiness.state(self.folder), f"drawn, {back} back")
        for each in words:
            self.assertIn(each, drawn)
        return said

    def test_a_pick_an_earlier_document_settles_differently_goes_back_to_the_stack(self):
        said = self.not_ready(self.changed("Holds: yes: the reference is sent by the product's own code, and the runtime's client repeats nothing by itself.",
                                           "Holds: no: the pick sends each try under a new reference, where the answer keeps one reference a renewal."),
                              "- stack: P4 (urllib.request) does not hold against A1, B1: the pick sends each try under a new reference, where the answer keeps one reference a "
                              "renewal. Said there: A1 \"Every payment request carries a reference of the product's own\"")
        self.assertIn("5 picks held against what was settled before, 1 not holding", said)
        self.assertIn("1 go back to an earlier stage (stack)", said)

    def test_a_package_the_install_rule_cannot_install_goes_back_to_the_stack(self):
        self.stack(STACK.replace("## O1:", fixture.PACKAGE + "## O1:"))
        held = READY.replace("## Check needs", "## P6\nNearest: C3 \"Shows a renewal and its payment as they stand\"\nHolds: yes: a receipt is one more page.\n\n## Check needs")
        self.refused(held, "P6 (line 24): a package says `Installs:`")
        said = self.hold("next", held)[1]
        self.assertNotIn("    installs under:", said)   # every pick has its block: nothing is listed again
        (self.folder / "013_readiness.md").unlink()
        self.assertIn("    installs under: uv sync --frozen && sh tools/fetch-gitleaks.sh 8.21.2; the rule: yes: its lockfile records a hash", self.hold("next", None)[1])
        self.not_ready(held.replace("Holds: yes: a receipt is one more page.", "Holds: yes: a receipt is one more page.\nInstalls: no: its page gives a source archive only, "
                                    "and the install refuses to build from source."),
                       "- stack: P6 (paperwork) does not install under the install command as written: its page gives a source archive only")
        code, said = self.hold("draw", held.replace("Holds: yes: a receipt is one more page.", "Holds: yes: a receipt is one more page.\nInstalls: yes: its page lists a built file "
                                                    "for Linux and for macOS."))
        self.assertEqual(code, 0, said)
        self.assertIn("ready: ", said)

    def test_what_the_check_command_needs_and_nothing_installs_goes_back_to_the_stack(self):
        self.not_ready(self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', "nothing: the install command installs what is locked, and this is no package of the language"),
                       "- stack: the check command needs gitleaks 8.21.2 and nothing installs it: the install command installs what is locked")

    def test_what_is_installed_on_the_machine_only_is_known_and_does_not_go_back(self):
        self.stack(STACK.replace("## The machine\n", "## The machine\nScanner: gitleaks 8.21.2; check: gitleaks version; install: brew install gitleaks\n"))
        code, said = self.hold("draw", self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', 'machine: "Scanner: gitleaks 8.21.2; check: gitleaks version"'))
        self.assertEqual(code, 0, said)
        self.assertIn("ready: ", said)
        self.assertIn("- on the machine and not installed by the install command, so CI installs it too: gitleaks 8.21.2", self.drawn())

    def test_a_quotation_that_is_not_on_its_page_goes_back_to_research_with_no_word_of_the_session(self):
        self.lay({"slice-001/pages/payright.txt": fixture.PAGES["slice-001/pages/payright.txt"]})
        said = self.hold("next")[1]
        self.assertIn('1 things do not hold in the plan as it stands', said)
        self.assertIn('- research: payright.md:4: not on its page: "To take a payment, send POST /v1/payments"', said)
        self.not_ready(READY, '- research: payright.md:4: not on its page: "To take a payment, send POST /v1/payments"')

    def test_a_fact_with_no_quotation_goes_back_to_research_and_one_shown_by_a_test_does_not(self):
        research = self.folder / "006_research" / "payright.md"
        text = research.read_text(encoding="utf-8")
        research.write_text(text + "\n## Shown by a test\n- F9: The test environment answers a repeat with the first payment. \"status: 200, the first payment\" (test T1)\n", encoding="utf-8", newline="\n")
        self.assertEqual([each for each in readiness.broken(readiness.load(self.folder)) if each[0] == "research"], [])
        research.write_text(text.replace("## Open", "- F7: A refund is asked for by the payment's id.\n\n## Open"), encoding="utf-8", newline="\n")
        self.assertIn(("research", "payright.md:7: F7 has no quote with its page"), readiness.broken(readiness.load(self.folder)))

    def test_words_a_pick_quotes_that_no_page_has_any_more_go_back_to_the_stack(self):
        # A research fact or a kept page changed after a stage was drawn makes no drawing stale: only here is it met.
        research = self.folder / "006_research" / "payright.md"
        research.write_text(research.read_text(encoding="utf-8").replace("Sending the same reference again within 24 hours returns the first payment",
                                                                         "A reference seen before within 24 hours returns the first payment"), encoding="utf-8", newline="\n")
        self.lay({"slice-001/pages/payright.txt": "URL: https://docs.payright.example/payments\nTo take a payment, send POST /v1/payments\n"
                                                  "A reference seen before within 24 hours returns the first payment.\n"})
        found = readiness.broken(readiness.load(self.folder))
        self.assertEqual([stage for stage, _text in found], ["stack"], found)
        self.assertIn('P4 (line 38): "sending the same reference again within 24 hours r" is in no page kept for the slice and no research document', found[0][1])

    def test_what_the_session_found_besides_goes_back_to_the_stage_it_names(self):
        self.not_ready(READY + "\n## Goes back\n- design: D1 keeps two changes apart and says nothing of a third.\n- none\n",
                       "## Goes back\n\n- design: D1 keeps two changes apart and says nothing of a third.\n")
        self.refused(READY + "\n## Goes back\n- the builder: decide it then.\n", "`## Goes back` names the stage whose it is (stack, screens, design, open facts, answers",
                     "'the builder: decide it then.'")

    def test_one_thing_written_under_goes_back_as_well_is_counted_once(self):
        # Met in kept runs with no text: the pick that did not hold was written a second time under `## Goes back`, and the drawing
        # counted two things for one.
        no = self.changed("Holds: yes: the reference is sent by the product's own code, and the runtime's client repeats nothing by itself.",
                          "Holds: no: the pick sends each try under a new reference, where the answer keeps one reference a renewal.")
        for line in ("- stack: P4 sends each try under a new reference, against A1.", "- stack: urllib.request sends each try under a new reference."):
            said = self.not_ready(no + "\n## Goes back\n" + line + "\n",
                                  "- stack: P4 (urllib.request) does not hold against A1, B1: the pick sends each try under a new reference",
                                  " Written besides: " + line[9:] + "\n")
            self.assertIn("1 go back to an earlier stage (stack)", said)
            self.assertEqual(self.drawn().split("## Goes back")[1].count("\n- "), 1)
        nothing = self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', "nothing: no command of the stack installs it")
        self.not_ready(nothing + "\n## Goes back\n- stack: gitleaks is fetched by no command.\n",
                       "- stack: the check command needs gitleaks 8.21.2 and nothing installs it: no command of the stack installs it Written besides: gitleaks is fetched by no command.\n")
        # Another thing of the same stage, and the same pick named for another stage, are things of their own.
        self.not_ready(no + "\n## Goes back\n- stack: the install command names a file no pick writes.\n- design: D1 says nothing of what P4 does on a second try.\n",
                       "- stack: the install command names a file no pick writes.\n", "- design: D1 says nothing of what P4 does on a second try.\n", back=3)

    def test_a_package_that_does_not_install_and_is_written_as_well_is_counted_once(self):
        # The third thing that goes back by itself, beside a pick that does not hold and a tool nothing installs.
        self.stack(STACK.replace("## O1:", fixture.PACKAGE + "## O1:"))
        package = READY.replace("## Check needs", "## P6\nNearest: C3 \"Shows a renewal and its payment as they stand\"\nHolds: yes: a receipt is one more page.\n"
                                "Installs: no: its page gives a source archive only.\n\n## Check needs")
        self.not_ready(package + "\n## Goes back\n- stack: paperwork is published as source only, and the install refuses to build.\n",
                       " Written besides: paperwork is published as source only, and the install refuses to build.\n", back=1)

    def test_what_goes_back_is_drawn_the_latest_stage_first(self):
        self.lay({"slice-001/pages/payright.txt": fixture.PAGES["slice-001/pages/payright.txt"]})
        self.not_ready(self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', "nothing: no command of the stack installs it") + "\n## Goes back\n- answers: A2 names no number.\n",
                       "- stack: the check command needs gitleaks 8.21.2 and nothing installs it: no command of the stack installs it\n- answers: A2 names no number.\n- research: payright.md:4",
                       back=3)


class Refused(Slice):
    """What does not hold in the readiness as written is refused: it is the session's own to put right."""

    def test_a_block_for_no_pick_of_the_stack_and_a_name_used_twice(self):
        self.refused(READY.replace("## P5", "## P9"), "P9 (line 20): the stack has no pick of that name (P1, P2, P3, P4, P5)",
                     "1 picks of the stack are held against nothing yet (P5)")
        self.refused(READY.replace("## P5", "## P4"), "P4 (line 20): this name is used twice")

    def test_a_pick_with_no_nearest_words(self):
        self.refused(self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"\n', ""), "P5 (line 20): `Nearest:` gives the earlier words that bind this pick")
        self.refused(self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"', "Nearest: the design"), "P5 (line 20): `Nearest:` begins with the name of what says the words")
        self.refused(self.changed("Nearest: none: no criterion gives a wait its number.", "Nearest: none"), "P2 (line 7): `Nearest:` begins with the name")

    def test_nearest_words_that_are_not_the_documents_own(self):
        self.refused(self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"', "Nearest: C3 shows what the renewal says"),
                     "P5 (line 20): `Nearest: C3` gives its own words, in quotes")
        self.refused(self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"', 'Nearest: C3 "Shows whatever the page framework renders"'),
                     'P5 (line 20): "shows whatever the page framework renders" is not in C3 as written')
        self.refused(self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"', 'Nearest: A77 "Shows a renewal and its payment as they stand"'),
                     "P5 (line 20): `Nearest:` names A77, and the plan has nothing of that name")

    def test_words_in_curly_quotes_and_a_criterion_by_its_name_are_found(self):
        code, said = self.hold("draw", self.changed('Nearest: C3 "Shows a renewal and its payment as they stand"',
                                                    "Nearest: renew-and-pay / 1 “when she renews it and pays by card”\nNearest: T1 \"a renewal whose request got no reply is shown as not yet known\""))
        self.assertEqual(code, 0, said)

    def test_a_pick_that_does_not_say_whether_it_holds(self):
        self.refused(self.changed("Holds: yes: nothing earlier speaks of it.\n\n## P2", "Holds: yes\n\n## P2"), "P1 (line 3): `Holds:` is `yes: <how the pick does what those words say>` or `no:")

    def test_a_pick_nothing_earlier_speaks_of_still_says_that_it_holds_and_the_refusal_says_so(self):
        # Met in 14 runs of 2026-12-05: with `Nearest: none` there are no words to hold the pick against, sessions wrote a bare `yes` or
        # no line, and the refusal did not say what was wanted; ten then patched the file through the shell.
        still = "With `Nearest: none` it is still said, with its reason: `Holds: yes: nothing earlier speaks of it`"
        self.refused(self.changed("Holds: yes: nothing earlier speaks of it.\n\n## P2", "Holds: yes\n\n## P2"), "P1 (line 3): `Holds:` is `yes:", still)
        self.refused(self.changed("Holds: yes: nothing earlier speaks of it.\n\n## P2", "\n## P2"), "P1 (line 3): `Holds:` is `yes:", still)
        code, said = self.hold("draw", self.changed("Holds: yes: the reference is sent by the product's own code, and the runtime's client repeats nothing by itself.\n", ""))
        self.assertEqual(code, 1)
        self.assertIn("P4 (line 15): `Holds:` is `yes:", said)
        self.assertNotIn("With `Nearest: none`", said)   # a pick held against words says how it does what they say

    def test_a_tool_of_the_checks_with_no_line_and_a_line_that_does_not_say_how(self):
        self.refused(self.changed("- ruff 0.8.0: locked: a development dependency in the lockfile, which the install command installs.\n", ""),
                     "`## Check needs` has no line for ruff 0.8.0")
        self.refused(self.changed("ruff 0.8.0: locked: a development dependency", "ruff 0.8.0: with uv: a development dependency"),
                     "`## Check needs`: '- ruff 0.8.0: with uv: a development dependency", "says how it gets onto the machine")

    def test_words_of_the_install_command_or_the_machine_that_are_not_there(self):
        self.refused(self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', 'install: "brew install gitleaks"'),
                     "`## Check needs`: gitleaks 8.21.2 is said installed by the install command, and its words in quotes are not there as the stack writes it")
        self.refused(self.changed('install: "sh tools/fetch-gitleaks.sh 8.21.2"', 'machine: "gitleaks from its release page"'), "is said installed by `## The machine`")


class Walked(Slice):
    """Each row the build is handed, walked as its test would be written: where it starts from, the words that tell the person (or how a test sees it), what they do then."""

    UNWALKED = READY.replace(WALKS, "")

    def test_next_lists_each_row_with_its_home_and_the_states_that_show_it(self):
        code, said = self.hold("next", self.UNWALKED)
        self.assertEqual(code, 0)
        for each in ("0 of 6 rows the build is handed (each criterion, and each answer the design gives a home) are walked as their test would be written; 6 are left.",
                     "- renew-and-pay / 1: Given Ada Reyes holds a season ticket, when she renews it and pays by card, then she is shown that her renewal is recorded.\n"
                     "    home: C1, C3\n",
                     '    shown by S1 (Ready to renew): says "Renew your season ticket"; on its page: "Card number"; "Pay and renew"',
                     '    shown by S5 (No renewals yet): says "No renewals yet."; on its page: nothing to press or fill',
                     '- A1: Given a renewal whose payment request was sent, when it is sent again within 24 hours, then one payment is shown.',
                     # An answer the design gives a home, with no criterion of its own and no state: its words are what it says.
                     "- A3: The key is read from where the product runs and is in no record.\n    home: C2\n    no state shows it\n"):
            self.assertIn(each, said)
        self.assertNotIn("- renew-and-pay / 1:", self.hold("next", self.UNWALKED + WALKS.split("## A1")[0])[1])
        self.assertIn("1 of 6 rows the build is handed", self.hold("next", self.UNWALKED + WALKS.split("## A1")[0])[1])
        self.lay({"slice-001/013_readiness.md": self.UNWALKED})
        said = io.StringIO()
        readiness.main(["next", str(self.folder), "1"], said)
        self.assertIn("and 5 more rows: walk these, then ask again.", said.getvalue())

    def test_draw_refuses_while_a_row_is_not_walked_and_the_state_counts_it(self):
        self.refused(self.UNWALKED, "6 rows the build is handed are walked by no block yet (renew-and-pay / 1, refund-a-renewal / 1, A1, A2, A3, A6)")
        self.assertEqual(readiness.state(self.folder), "written 7 of 13")   # every pick and tool, and no row
        # An answer the design gives a home, which no state shows and which has no criterion, is a row as much as a criterion is.
        self.refused(READY.split("\n## A2\n")[0], "3 rows the build is handed are walked by no block yet (A2, A3, A6)")
        self.lay({"slice-001/013_readiness.md": READY})
        self.assertEqual(readiness.state(self.folder), "written 13 of 13")

    def test_a_block_for_no_row_and_a_name_used_twice(self):
        self.refused(READY + "\n## A4\nGiven: x.\nTold: nothing: y.\nDoes: nothing: z.\n",
                     "A4 (line 58): no criterion or answer of that name is a row the build is handed (renew-and-pay / 1, refund-a-renewal / 1, A1, A2, A3, A6)")
        self.refused(READY + "\n## A1\nGiven: x.\nTold: nothing: y.\nDoes: nothing: z.\n", "A1 (line 58): this name is used twice: one block a row")
        code, said = self.hold("draw", READY.replace("## refund-a-renewal / 1", "## refund-a-renewal/1"))
        self.assertEqual(code, 0, said)

    def test_given_missing_or_cannot_with_no_reason(self):
        self.refused(READY.replace("Given: a renewal paid for at S1, which C1 keeps.\n", ""), "refund-a-renewal / 1 (line 38): `Given:` says how what it starts from")
        self.refused(READY.replace("Given: a renewal paid for at S1, which C1 keeps.", "Given:"), "refund-a-renewal / 1 (line 38): `Given:` says how")
        self.refused(READY.replace("Given: a renewal paid for at S1, which C1 keeps.", "Given: cannot:"), "refund-a-renewal / 1 (line 38): `Given: cannot:` says what it starts from")

    def test_told_names_a_state_that_shows_the_row_and_quotes_its_words(self):
        told = 'Told: S6 "Refunded."'
        self.refused(READY.replace(told, "Told: S6 says it is refunded"), "refund-a-renewal / 1 (line 38): `Told:` is a line for each thing the person is told or refused",
                     "it says 'S6 says it is refunded'")
        self.refused(READY.replace(told + "\n", ""), "refund-a-renewal / 1 (line 38): `Told:` is a line for each thing")
        self.refused(READY.replace(told, told + "\nTold: not shown:"), "refund-a-renewal / 1 (line 38): `Told: not shown:` names where the design says how a test sees it")
        # Several lines, one a thing told; each held as one line is.
        code, said = self.hold("draw", READY.replace(told, told + '\nTold: S4 "Renewals"'))
        self.assertEqual(code, 0, said)
        self.refused(READY.replace(told, told + '\nTold: S2 "Your renewal is recorded."'), "`Told:` names S2, which does not show refund-a-renewal / 1 (shown by S4, S5, S6)")
        self.refused(READY.replace(told, 'Told: S9 "Refunded."'), "`Told:` names S9, and the screens have no such state")
        self.refused(READY.replace(told, 'Told: S2 "Your renewal is recorded."'), "`Told:` names S2, which does not show refund-a-renewal / 1 (shown by S4, S5, S6)")
        self.refused(READY.replace(told, 'Told: S6 "Refund made."'), '"Refund made." is not in what S6 says (its `Says:`): quote the state\'s own words')
        code, said = self.hold("draw", READY.replace('Told: S2 "Your renewal is recorded"', "Told: S2 “Your   renewal is”"))
        self.assertEqual(code, 0, said)   # within a sentence, in curly quotes, spaces as they fall

    def test_a_row_no_state_shows_is_told_by_any_state_or_not_shown_with_how_a_test_sees_it(self):
        told = 'Told: not shown: D1 "both read pending; the first writes, the second is refused on the moved state and told to look again"'
        for each in ('Told: S2 "Your renewal is recorded."', told + '\nTold: S6 "Refunded."'):
            code, said = self.hold("draw", READY.replace(told, each))
            self.assertEqual(code, 0, said)   # no state shows A2: any state's own words are its words
        self.refused(READY.replace(told, 'Told: S2 "Your refund is recorded."'), 'A2 (line 43): "Your refund is recorded." is not in what S2 says')
        self.refused(READY.replace(told, 'Told: S7 "Refunded."'), "A2 (line 43): `Told:` names S7, and the screens have no such state")
        # Not shown: where the design says how a test sees it, and its own words, quoted.
        self.refused(READY.replace(told, "Told: not shown: C1 gives back an event (refused, reason) a test reads"),
                     "A2 (line 43): `Told: not shown:` names where the design says how a test sees it", "Where the design says nothing of how a test sees it, the line is "
                     "`nothing: <what a test must see, and nothing in the plan says>`; it says 'C1 gives back an event (refused, reason) a test reads'")
        self.refused(READY.replace(told, 'Told: not shown: "the second is refused on the moved state"'), "A2 (line 43): `Told: not shown:` names where the design says")
        self.refused(READY.replace(told, 'Told: not shown: D1 "the second change gives back an event with its reason"'),
                     'A2 (line 43): "the second change gives back an event with its rea" is not in D1 as written: quote its own words')
        self.refused(READY.replace(told, 'Told: not shown: D9 "the second is refused on the moved state"'), "A2 (line 43): `Told: not shown:` names D9, and the plan has nothing of that name")
        self.refused(READY.replace(told, 'Told: not shown: D1 "refused"'), "A2 (line 43): `Told: not shown:` names where")   # under twelve letters
        code, said = self.hold("draw", READY.replace(told, 'Told: not shown: C1 “refuses the second of two changes”'))
        self.assertEqual(code, 0, said)
        code, said = self.hold("draw", READY.replace(told, "Told: nothing: that the second change was refused, and nothing in the plan says how a test sees it."))
        self.assertIn("1 go back to an earlier stage (screens)", said)
        self.assertIn("- screens: A2: nothing in the plan says what a person must be told, or a test must see: that the second change was refused", self.drawn())

    def test_does_names_a_drawn_state_and_a_button_a_link_or_a_fields_label_of_its_page(self):
        does = 'Does: S2 "Back to your tickets"'
        self.refused(READY.replace(does + "\n", ""), "A1 (line 33): `Does:` is a line for each thing those words tell the person to do")
        self.refused(READY.replace(does, "Does: goes back to the tickets"), "A1 (line 33): `Does:` is a line", "it says 'goes back to the tickets'")
        self.refused(READY.replace(does, "Does: nothing:"), "A1 (line 33): `Does:` is a line")
        self.refused(READY.replace(does, 'Does: S9 "Back"'), "`Does:` names S9, and the screens have no such state")
        self.refused(READY.replace(does, 'Does: S2 "Back to tickets"'), '"Back to tickets" is no button, link or field\'s label on the page of S2: name it as the page does (Back to your tickets)')
        self.refused(READY.replace(does, 'Does: S2 "Your renewal is recorded."'), "is no button, link or field's label on the page of S2")
        code, said = self.hold("draw", READY.replace(does, does + '\nDoes: S1 "Card number"\nDoes: S4 "Refund"\nDoes: S1 "Pay and renew"'))
        self.assertEqual(code, 0, said)
        page = readiness.screens.Page('<button aria-label="Close the message">x</button><a href="#">Help</a><input type="submit" value="Send"><h2>Heading</h2>')
        self.assertEqual(readiness.actions(page), ["Close the message", "Help", "Send", "x"])
        read_ = readiness.load(self.folder)
        read_["screened"] = {**read_["screened"], "files": {name: path for name, path in read_["screened"]["files"].items() if name != "recorded.html"}}
        self.assertIn("A1 (line 33): `Does:` names S2, and it has no page drawn", readiness.walk_problems(read_)[0])

    def test_what_cannot_be_walked_goes_back_to_the_slice_and_to_the_screens(self):
        walked = (READY.replace("Given: a renewal paid for at S1, which C1 keeps.", "Given: cannot: a paid renewal; no state takes a payment the office can see.")
                  .replace('Told: S2 "Your renewal is recorded"', "Told: nothing: that the repeat took no second payment.")
                  .replace('Does: S2 "Back to your tickets"', 'Does: S2 "Back to your tickets"\nDoes: cannot: the words say to look again, and no state lets her.'))
        code, said = self.hold("draw", walked + "\n## Goes back\n- screens: A1 has no words for a repeat.\n")
        self.assertEqual(code, 0, said)
        self.assertIn("3 go back to an earlier stage (screens, slice)", said)
        drawn = self.drawn()
        self.assertIn("; back: 3 -->", drawn)
        self.assertEqual(readiness.state(self.folder), "drawn, 3 back")
        self.assertIn("## Goes back\n\n- screens: A1: nothing in the plan says what a person must be told, or a test must see: that the repeat took no second payment. Written besides: A1 has no words for a repeat.\n"
                      "- screens: A1: no state lets the person do what the words tell them: the words say to look again, and no state lets her.\n"
                      "- slice: refund-a-renewal / 1: what it starts from, nothing in the slice puts there: a paid renewal; no state takes a payment the office can see.\n", drawn)
        self.assertIn("| A1 | a renewal whose payment request was sent from S1, the card typed in \"Card number\". | nothing: that the repeat took no second payment. | "
                      "S2 \"Back to your tickets\"; cannot: the words say to look again, and no state lets her. |", drawn)

    def test_a_slice_with_no_screen_or_whose_screens_were_skipped_walks_nothing(self):
        for text in ("No screen: the slice runs at night and nobody sees it.\n", "Skipped at the user's word, 2026-12-14: \"No screens.\"\n"):
            self.lay({"slice-001/011_screens.md": text, "slice-001/013_readiness.md": READY})
            read_ = readiness.load(self.folder)
            self.assertEqual(readiness.walked(read_), {})
            found, left = readiness.walk_problems(read_)
            self.assertEqual(left, [])
            self.assertIn("A1 (line 33): no criterion or answer of that name is a row the build is handed (none is walked: the slice has no screen): a block is headed "
                          "by the name of a criterion, or of an answer the design gives a home", found)
            read_["walks"] = []
            self.assertEqual(readiness.walk_problems(read_), ([], []))
            self.assertIn("None walked: the slice has no screen, or its screens were skipped.", readiness.drawing(read_)[0])


class Skipped(Slice):
    def test_a_skip_at_the_users_word_is_drawn_with_what_the_script_finds_as_known(self):
        self.lay({"slice-001/pages/payright.txt": fixture.PAGES["slice-001/pages/payright.txt"]})
        code, said = self.hold("draw", "Skipped at the user's word, 2026-11-29: \"Skip it, build.\"\n")
        self.assertEqual(code, 0, said)
        self.assertIn("skipped at the user's word: 0 of 5 picks were held against what was settled before; 1 things do not hold, and are drawn as known and accepted", said)
        drawn = self.drawn()
        self.assertIn("; back: 0 -->", drawn)
        self.assertIn("Skipped at the user's word, 2026-11-29", drawn)
        self.assertIn("- does not hold, and accepted with the skip: research: payright.md:4: not on its page", drawn)
        self.assertEqual(readiness.state(self.folder), "drawn, 0 back")
        self.assertTrue(drawn.startswith("# Skipped at the user's word\n"))

    def test_a_skip_once_something_goes_back_keeps_what_was_held_and_sends_nothing_back(self):
        held = READY.replace('install: "sh tools/fetch-gitleaks.sh 8.21.2"', "nothing: no command of the stack installs it")
        self.assertIn("NOT READY", self.hold("draw", held)[1])
        code, said = self.hold("draw", "Skipped at the user's word, 2026-11-29: \"Build it anyway.\"\n\n" + held)
        self.assertEqual(code, 0, said)
        self.assertIn("skipped at the user's word: 5 of 5 picks were held against what was settled before; 1 things do not hold, and are drawn as known and accepted", said)
        drawn = self.drawn()
        self.assertIn("; back: 0 -->", drawn)
        self.assertIn("| P4: urllib.request | B1 |", drawn)
        self.assertIn("- does not hold, and accepted with the skip: stack: the check command needs gitleaks 8.21.2 and nothing installs it", drawn)
        self.assertIn("## Goes back\n\nNothing.\n", drawn)

    def test_a_stage_skipped_before_is_named_and_not_read(self):
        self.lay({"slice-001/012_stack.md": "Skipped at the user's word, 2026-11-29: \"Skip the stack.\"\n"})
        said = io.StringIO()
        self.assertEqual(readiness.stack.main(["draw", str(self.folder)], said), 0, said.getvalue())
        code, said = self.hold("next", None)
        self.assertIn("Skipped at the user's word, and not read here: stack", said)
        self.assertIn("0 of 0 picks of the stack are held", said)
        code, said = self.hold("draw", "# Readiness: slice 1\n\nThe stack was skipped: there is no pick to hold.\n" + WALKS)
        self.assertEqual(code, 0, said)
        self.assertIn("ready: 6 stages drawn as they stand, 1 skipped;", said)
        self.assertIn("- skipped at the user's word: stack", self.drawn())



class NoSuchFolder(unittest.TestCase):
    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        # Met in a third of the runs of 2026-12-05: the shell had moved into the planning folder, the command was given from the
        # project's folder, and the script said a stage was missing where the folder was simply not found.
        with tempfile.TemporaryDirectory() as project:
            planning = pathlib.Path(project).resolve() / "planning"
            (planning / "slice-001").mkdir(parents=True)
            here = os.getcwd()
            os.chdir(planning)
            try:
                for arguments in (("next", "planning/slice-001"), ("draw", "planning/slice-001"), ("state", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(readiness.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
