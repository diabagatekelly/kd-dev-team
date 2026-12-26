"""The design's script: what has no home, what is refused, the drawing and its mark. No model."""
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import design  # noqa: E402

SLICE = """# Slice 1: Renew a season ticket and pay for it

## Criteria
- **renew-and-pay / 1**: Given Ada Reyes holds a season ticket, when she renews it and pays by card, then she is shown that her renewal is recorded.
- **refund-a-renewal / 1**: Given a renewal that was paid for, when the office refunds it, then the subscriber is shown as refunded.

## Needs from outside
- Taking a card payment.
"""
APPROACH = """# Approach: slice 1

## Committed to
- PayRight: https://docs.payright.example/, for taking a card payment.
"""
PAYRIGHT = """# Research: PayRight

## What the slice needs from it
- F1: A payment is taken with one request. "To take a payment, send POST /v1/payments" (https://docs.payright.example/payments)
- F6: The same reference within a day takes no second payment. "Sending the same reference again within 24 hours returns the first payment" (https://docs.payright.example/payments)

## Open
- O1: What has happened when a request to take a payment gets no reply. Test: cut the connection.
"""
STATES = """# States

## A renewal payment

| State | Entered by | What the person can do | Way out | Source |
|---|---|---|---|---|
| `pending` | a payment is taken | wait | by itself | "x" |
| `lost` | the dispute is lost | nothing | none | "y" |
"""
KEPT = """# Kept: slice 1

## What the slice creates and keeps
- A renewal payment: renew-and-pay / 1

## What the slice takes in
| Value | Kind | From | Sensitive | Source |
|---|---|---|---|---|
| `secret-key` | other | the account | credentials | payright.md F11 |
| `payment-id` | identifier | the reply | no | payright.md F2 |
"""
QUESTIONS = """# Questions

- L.call-external-01.payment-request: what if it gets no reply?
- L.concurrency-01.renewal-payment: what if two change it at once?
- L.secrets-01.secret-key: where is it kept?
- L.text-01.screen: how is text compared?
- C.payright.O1: what has happened when a request gets no reply?
- W.target: how fast?
"""
ANSWERS = """# Answers: slice 1

## A1: A repeated request
Kind: chosen
Says: Every payment request carries a reference of the product's own, so that a repeat takes no second payment.
Rests on: payright F6: "Sending the same reference again within 24 hours returns the first payment"
Settles: L.call-external-01.payment-request
Under: renew-and-pay
Serves: renew-and-pay / 1
Criterion: Given a renewal whose payment request was sent, when it is sent again within 24 hours, then one payment is shown.

## A2: Two changes at once
Kind: chosen
Says: Of two changes to one renewal payment the second is refused and told to look again.
Rests on: a change made on a stale reading would undo the first.
Settles: L.concurrency-01.renewal-payment

## A3: The secret key
Kind: chosen
Says: The key is read from where the product runs and is in no record.
Rests on: good practice.
Settles: L.secrets-01.secret-key

## A4: Text
Kind: not here
Says: The slice compares no text.
Settles: L.text-01.screen

## A5: No reply
Kind: test
Says: No page read says what has happened when a request gets no reply.
Test: cut the connection after sending.
Harm: high
Settles: C.payright.O1
Serves: renew-and-pay / 1

## A6: How fast
Kind: owner
Says: How fast a renewal must be answered.
Options: no target | within 5 seconds
Recommended: no target, for a first slice.
If left: nothing is measured.
Harm: low
Decided: no target (the user, 2026-11-20: "no target for now")
Settles: W.target
"""
OPEN = """# Open facts: slice 1

## T1: No reply
Answer: A5
How: person
Either way: a renewal whose request got no reply is shown as not yet known, and asked for again by its reference.
Result: open

## The owner's list, read
"""
DESIGN = """# Design: slice 1

## Importance
1. A renewal and its payment: a defect takes money twice or loses a renewal.
2. The card payment provider's edge: a defect there is seen and can be tried again.

## C1: Renewal
Side: strategic
Does: Records a renewal and asks for its payment once; refuses the second of two changes.
Home of: renew-and-pay / 1, refund-a-renewal / 1, A1, A2, A6, T1
Holds: a renewal payment: pending
Uses: B1

## C2: Card payments
Side: tactical
Does: Sends a payment request to PayRight and turns its reply into the product's own words.
Home of: A3
Sees: credentials
Implements: B1
Isolates: PayRight
Leans on: payright F1 "To take a payment, send POST /v1/payments"; T1

## B1: Taking and giving back a payment
Owned by: C1
Crosses: an amount, a reference of the product's own, and back one of taken, refused, not yet known.
Needs: a request that can be repeated without taking money twice.
Technology: forced: the slice exists to take a card payment through the provider the problem fixes.

## D1: Changes to one renewal payment are made one at a time
Kind: chosen
Says: Each change names the state it read, and is refused when the state has moved.
Instead of: a lock held across the call to the provider, which a crash would leave held.
Because: nothing is held, so nothing is left behind.
Costs: the refused change must be asked for again.
Architectural: yes: it shapes how every later change is written.
Significant: yes: every slice that changes a payment follows it.
Non-obvious: yes: a lock is the usual answer.
Keeps apart: a refund by the office and an event that changes the same payment.
Two at once: both read pending; the first writes, the second is refused on the moved state and told to look again.
Crash: after the read and before the write nothing was changed; the next reading is true.
Stopped while waiting: nothing waits; a stop between read and write changes nothing.
Leftover: there is no marker to leave or remove.
Reused name: nothing names an owner.

## At once
D1 keeps a refund and an event apart.

## Tests
Real: the store under a temporary folder, and the renewal behind its real entry.
Faked: PayRight at its wire, and the clock.

## Kept for later slices
The provider's payment id and the state of each renewal payment: slice 2 reads them.

## No home
- renewal-payment.lost: a dispute is not in this slice; the state is shown as it arrives and nothing acts on it.
"""


class Slice(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self._reader = os.environ.get("KD_READER")
        os.environ["KD_READER"] = "kd-no-such-reader"   # no second reader on this machine: the open facts say so and are drawn
        self.addCleanup(lambda: os.environ.pop("KD_READER") if self._reader is None else os.environ.__setitem__("KD_READER", self._reader))
        self.planning = pathlib.Path(self._tmp.name).resolve() / "planning"
        self.folder = self.planning / "slice-001"
        self.lay({"003_slices.md": "# Slices\n\n| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n| 1 | Renew | renew-and-pay | nothing | chosen |\n"
                                   "| 2 | See what is not renewed | see | 1 | open |\n",
                  "slice-001/004_slice.md": SLICE, "slice-001/005_approach.md": APPROACH, "slice-001/006_research/payright.md": PAYRIGHT,
                  "slice-001/006_research/states.md": STATES, "slice-001/007_questions/kept.md": KEPT, "slice-001/007_questions/questions.md": QUESTIONS,
                  "slice-001/008_answers.md": ANSWERS, "slice-001/009_open-facts.md": OPEN})
        said = io.StringIO()
        assert design.openfacts.main(["draw", str(self.folder)], said) == 0, said.getvalue()

    def lay(self, files):
        for name, text in files.items():
            path = self.planning / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

    def run_(self, command, text=DESIGN):
        if text is not None:
            self.lay({"slice-001/010_design.md": text})
        said = io.StringIO()
        code = design.main([command, str(self.folder)], said)
        return code, said.getvalue()


class Next(Slice):
    def test_before_anything_is_written_everything_settled_is_listed(self):
        code, said = self.run_("next", None)
        self.assertEqual(code, 0)
        self.assertIn("0 of 9 things settled before have their home; 9 are left", said)
        for each in ("- renew-and-pay / 1: a criterion of the slice", "- A1: chosen: Every payment request", "- A6: decided by the owner: no target",
                     "- T1: an open fact (high): No page read says", "Either way: a renewal whose request got no reply", "- renewal-payment.lost: a state of A renewal payment",
                     "credentials (secret-key)", "Committed to, each isolated by one tactical part: PayRight",
                     "Answers that settle questions about two things at once: A2", "Slices that build on this one: 2: See what is not renewed"):
            self.assertIn(each, said)
        self.assertNotIn("- A4", said)   # dismissed: it needs no home
        self.assertNotIn("- A5", said)   # the test is named by its block

    def test_a_test_with_no_block_is_named_by_its_answer(self):
        (self.folder / "009_open-facts.md").unlink()
        (self.folder / "009_tested.md").unlink()
        self.assertIn("- A5: an open fact (high)", self.run_("next", None)[1])

    def test_what_is_left_is_given_so_many_at_a_time(self):
        said = io.StringIO()
        design.main(["next", str(self.folder), "2"], said)
        self.assertIn("and 7 more: give these their homes, then ask again.", said.getvalue())


class Draw(Slice):
    def test_a_design_that_holds_is_drawn(self):
        code, said = self.run_("draw")
        self.assertEqual(code, 0, said)
        self.assertIn("2 parts (1 strategic, 1 tactical), 1 boundaries; 8 things settled before have their home, 1 have none in this slice; "
                      "1 decisions, 1 earn a record; 0 things leaned on and not known; 0 decisions wait for the owner; 0 go back", said)
        drawn = (self.folder / "010_designed.md").read_text(encoding="utf-8")
        for each in ("## Strategic", "### C1: Renewal", "- **renew-and-pay / 1**: Given Ada Reyes", "- **A1**: Given a renewal whose payment request was sent",
                     "- A2, chosen: Of two changes", "- T1, an open fact (high)", "## Decisions that earn a record", "### D1: Changes to one renewal payment",
                     "- Two at once: both read pending", "- renewal-payment.lost: a dispute is not in this slice", "## Kept for later slices"):
            self.assertIn(each, drawn)
        self.assertEqual(design.state(self.folder), "drawn, 0 waiting, 0 back")

    def test_its_mark_is_the_one_the_systems_cksum_gives(self):
        self.run_("draw")
        together = b"".join((self.folder / name).read_bytes() for name in ("008_answered.md", "009_tested.md", "010_design.md"))
        try:
            printed = subprocess.run(["cksum"], input=together, capture_output=True, check=True).stdout.split()[0].decode()
        except (OSError, subprocess.CalledProcessError):
            self.skipTest("no cksum on this machine")
        self.assertIn(f"drawn from: {printed};", (self.folder / "010_designed.md").read_text(encoding="utf-8"))

    def test_a_change_to_the_answers_makes_it_stale(self):
        self.run_("draw")
        self.lay({"slice-001/008_answers.md": ANSWERS.replace("no target for now", "no target yet")})
        design.openfacts.main(["draw", str(self.folder)], io.StringIO())
        self.assertTrue(design.state(self.folder).startswith("stale"))

    def test_skipped_at_the_users_word(self):
        code, said = self.run_("draw", 'Skipped at the user\'s word, 2026-11-28: "just build it"\n')
        self.assertEqual(code, 0)
        self.assertIn("skipped at the user's word: none of the 9 things settled before has a home", said)
        self.assertEqual(design.state(self.folder), "drawn, 0 waiting, 0 back")

    def test_a_folder_that_cannot_be_written_is_said(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        (self.folder / "010_designed.md").mkdir()
        said = io.StringIO()
        self.assertEqual(design.main(["draw", str(self.folder)], said), 0)
        self.assertIn("drawn, and not written", said.getvalue())


class Refused(Slice):
    def refused(self, text, *words):
        code, said = self.run_("draw", text)
        self.assertEqual(code, 1, said)
        for each in words:
            self.assertIn(each, said)
        self.assertFalse((self.folder / "010_designed.md").exists())

    def test_something_settled_with_no_home(self):
        self.refused(DESIGN.replace(", A6, T1", ""), "2 things settled before have no home (T1, A6)")

    def test_a_state_with_no_home(self):
        self.refused(DESIGN.replace("Holds: a renewal payment: pending\n", ""), "1 things settled before have no home (renewal-payment.pending)")

    def test_a_home_given_to_nothing_the_slice_has(self):
        self.refused(DESIGN.replace("A1, A2", "A1, A2, A77"), "'A77' is given a home and is nothing the slice has")

    def test_no_home_without_a_reason(self):
        self.refused(DESIGN.replace("- renewal-payment.lost: a dispute is not in this slice; the state is shown as it arrives and nothing acts on it.", "- renewal-payment.lost:"),
                     "renewal-payment.lost is under `## No home` with no reason")

    def test_a_range_of_answers_is_spread_out(self):
        self.assertEqual(self.run_("draw", DESIGN.replace("A1, A2, A6", "A1-A2, A6"))[0], 0)

    def test_a_strategic_part_that_names_the_provider(self):
        self.refused(DESIGN.replace("asks for its payment once", "asks PayRight for its payment once"), "C1 (line 7): a strategic part names PayRight")

    def test_a_strategic_part_that_uses_a_tactical_one(self):
        self.refused(DESIGN.replace("Uses: B1", "Uses: C2"), "a strategic part uses C2, a tactical one")

    def test_a_boundary_owned_by_the_side_behind_it(self):
        self.refused(DESIGN.replace("Owned by: C1", "Owned by: C2"), "B1 is owned by C2, which is not strategic", "C2 both owns it and implements it")

    def test_what_crosses_names_the_provider(self):
        self.refused(DESIGN.replace("Crosses: an amount", "Crosses: a PayRight payment object, an amount"), "what crosses names PayRight")

    def test_a_part_named_for_its_technical_role(self):
        self.refused(DESIGN.replace("## C1: Renewal", "## C1: Renewal service"), "'Renewal service' is named for a technical role (service)")

    def test_wiring_may_keep_its_name(self):
        more = "\n## C3: Start-up handler\nSide: wiring\nDoes: Makes each part and hands it what it uses.\nUses: C1, C2\n"
        self.assertEqual(self.run_("draw", DESIGN.replace("\n## B1:", more + "\n## B1:"))[0], 0)

    def test_nothing_isolates_what_is_committed_to(self):
        self.refused(DESIGN.replace("Isolates: PayRight\n", ""), "PayRight is committed to and no part isolates it")

    def test_speaking_of_the_provider_with_nothing_leaned_on(self):
        self.refused(DESIGN.replace('Leans on: payright F1 "To take a payment, send POST /v1/payments"; T1\n', ""), "C2 (line 14): it speaks of PayRight: `Leans on`")

    def test_a_fact_leaned_on_with_words_its_document_does_not_have(self):
        self.refused(DESIGN.replace("To take a payment, send POST /v1/payments", "Payments are always taken at once"), '"payments are always taken at once" is not in the research document')

    def test_a_fact_its_document_does_not_have(self):
        self.refused(DESIGN.replace("payright F1 ", "payright F9 "), "payright has no F9")

    def test_an_open_point_leaned_on_as_a_fact(self):
        self.refused(DESIGN.replace('payright F1 "To take a payment, send POST /v1/payments"', 'payright O1 "What has happened when a request to take a payment gets no reply"'),
                     "payright O1 is an open point of the research")

    def test_a_test_leaned_on_that_is_not_open(self):
        self.refused(DESIGN.replace("; T1\n", "; T7\n"), "leans on T7, which is no open test of the slice")

    def test_what_is_not_known_says_what_is_done_either_way(self):
        unknown = DESIGN.replace("; T1\n", "; unknown: whether an event can arrive before the reply\n")
        self.refused(unknown, "what is leaned on and not known says `Either way:`")
        code, said = self.run_("draw", unknown.replace("Isolates: PayRight\n", "Isolates: PayRight\nEither way: an event for a payment not yet recorded is kept and applied once it is.\n"))
        self.assertEqual(code, 0, said)
        self.assertIn("1 things leaned on and not known", said)
        self.assertIn("- C2: whether an event can arrive before the reply Either way: an event for a payment", (self.folder / "010_designed.md").read_text(encoding="utf-8"))

    def test_states_held_are_taken_as_next_lists_them_and_on_a_line_each(self):
        # Met in 11 of 35 designs of 2026-12-05: `Holds:` written with the ids `next` prints, answered only by "N things settled before
        # have no home"; and a second `Holds:` line, joined to the first, lost its thing.
        ids = DESIGN.replace("Holds: a renewal payment: pending\n", "Holds: renewal-payment.pending\n")
        code, said = self.run_("draw", ids)
        self.assertEqual(code, 0, said)
        self.assertIn("- renewal-payment.pending, a state of", (self.folder / "010_designed.md").read_text(encoding="utf-8"))
        (self.folder / "010_designed.md").unlink()
        self.assertEqual(design.held("renewal-payment.pending, `renewal-payment.lost`; a season ticket: renewed and lapsed"),
                         ["renewal-payment.pending", "renewal-payment.lost", "season-ticket.renewed", "season-ticket.lapsed"])
        self.assertEqual(design.held("pending, settled"), [])   # a state with no thing names nothing
        block = {"fields": {"Holds": ["a renewal payment: pending, settled", "a season ticket: renewed"]}}
        self.assertEqual(design.holds(block), ["renewal-payment.pending", "renewal-payment.settled", "season-ticket.renewed"])
        self.refused(DESIGN.replace("Holds: a renewal payment: pending\n", "Holds: a season ticket: renewed\nHolds: a renewal payment: pending\n"),
                     "'season-ticket.renewed' is given a home and is nothing the slice has")

    def test_what_is_not_known_on_a_second_line_is_not_lost(self):
        # Met in the runs of 2026-12-05: a second `Leans on:` line was joined to the first, and its `unknown:` drawn as nothing not known.
        unknown = DESIGN.replace("; T1\n", "; T1\nLeans on: unknown: whether an event can arrive before the reply\n")
        self.refused(unknown, "what is leaned on and not known says `Either way:`")
        # A fact on a second line is held as the first is: its words are looked for, and a test named there is an open one.
        self.refused(DESIGN.replace("; T1\n", "; T1\nLeans on: payright F6 \"words the page does not have\"\n"), "is not in the research document named")
        self.refused(DESIGN.replace("; T1\n", "\nLeans on: T7\n"), "leans on T7, which is no open test of the slice")
        code, said = self.run_("draw", unknown.replace("Isolates: PayRight\n", "Isolates: PayRight\nEither way: an event for a payment not yet recorded is kept and applied once it is.\n"))
        self.assertEqual(code, 0, said)
        self.assertIn("1 things leaned on and not known", said)
        drawn = (self.folder / "010_designed.md").read_text(encoding="utf-8")
        self.assertIn("- C2: whether an event can arrive before the reply Either way: an event for a payment", drawn)
        self.assertIn('send POST /v1/payments"; T1; unknown: whether an event can arrive before the reply', drawn)

    def test_what_is_not_known_on_a_second_line_is_counted(self):
        # Met in the runs of 2026-12-05: the two lines were joined, the `unknown:` became the end of the fact cited, and the drawing said 0 not known.
        either = "Either way: an event for a payment not yet recorded is kept and applied once it is.\n"
        second = DESIGN.replace("; T1\n", "\nLeans on: unknown: whether an event can arrive before the reply\n")
        self.refused(second, "what is leaned on and not known says `Either way:`")
        for unknown in (second,                                                                              # a line of its own
                        DESIGN.replace("; T1\n", "\n  unknown: whether an event can arrive before the reply\n"),   # the line carried on
                        DESIGN.replace("; T1\n", " unknown: whether an event can arrive before the reply\n")):     # no `;` before it
            code, said = self.run_("draw", unknown.replace("Isolates: PayRight\n", "Isolates: PayRight\n" + either))
            self.assertEqual(code, 0, said)
            self.assertIn("1 things leaned on and not known", said)
            self.assertIn("- C2: whether an event can arrive before the reply Either way: an event for a payment", (self.folder / "010_designed.md").read_text(encoding="utf-8"))

    def test_a_fact_on_each_of_two_lines_is_still_held_to_its_words(self):
        two = DESIGN.replace("; T1\n", '\nLeans on: payright F6 "Payments are always taken at once"\n')
        self.refused(two, '"payments are always taken at once" is not in the research document')
        self.assertEqual(self.run_("draw", DESIGN.replace("; T1\n", '\nLeans on: payright F6 "Sending the same reference again within 24 hours"\n'))[0], 0)

    def test_the_word_unknown_inside_quoted_words_is_the_documents(self):
        self.lay({"slice-001/006_research/payright.md": PAYRIGHT.replace("- F6:", '- F7: A status may be new. "A status that is unknown: treat it as pending" (https://docs.payright.example/payments)\n- F6:')})
        code, said = self.run_("draw", DESIGN.replace("; T1\n", '; payright F7 "A status that is unknown: treat it as pending"\n'))
        self.assertEqual(code, 0, said)
        self.assertIn("0 things leaned on and not known", said)

    def test_a_state_held_may_be_written_as_next_prints_it(self):
        # Met in eleven designs of 2026-12-05: `Holds: renewal-payment.pending`, the form `next` lists, was read as holding nothing.
        both = DESIGN.replace("Holds: a renewal payment: pending", "Holds: `renewal-payment.pending`, renewal-payment.lost").replace("- renewal-payment.lost: a dispute", "- A4: a dispute")
        self.refused(both, "'A4' is given a home and is nothing the slice has")
        self.assertEqual(len(self.run_("draw", both)[1].splitlines()), 1)   # and nothing else: both states have their home
        self.refused(DESIGN.replace("Holds: a renewal payment: pending", "Holds: renewal-payment.paid"), "'renewal-payment.paid' is given a home and is nothing the slice has")
        code, said = self.run_("draw", DESIGN.replace("Holds: a renewal payment: pending", "Holds: renewal-payment.pending"))
        self.assertEqual(code, 0, said)
        self.assertIn("8 things settled before have their home, 1 have none in this slice", said)
        self.assertIn("- renewal-payment.pending, a state of A renewal payment", (self.folder / "010_designed.md").read_text(encoding="utf-8"))

    def test_a_thing_settled_before_that_goes_back_has_its_line_under_no_home(self):
        # Said nowhere in the text until 2026-12-05, and five sessions did it four ways: the script takes this one.
        back = DESIGN.replace("Home of: renew-and-pay / 1, refund-a-renewal / 1, A1, A2, A6, T1", "Home of: renew-and-pay / 1, refund-a-renewal / 1, A1, A6, T1")
        self.refused(back + "\n## Goes back\n- answers: A2 and A1 cannot both hold.\n", "1 things settled before have no home (A2)")
        code, said = self.run_("draw", back + "- A2: goes back to the answers.\n\n## Goes back\n- answers: A2 and A1 cannot both hold.\n")
        self.assertEqual(code, 0, said)
        self.assertIn("7 things settled before have their home, 2 have none in this slice", said)
        self.assertIn("1 go back to an earlier stage", said)

    def test_a_chosen_decision_says_what_was_not_taken_and_what_it_costs(self):
        self.refused(DESIGN.replace("Costs: the refused change must be asked for again.\n", "").replace("Instead of: a lock held across the call to the provider, which a crash would leave held.\n", ""),
                     "a decision that is chosen says its `Instead of`", "a decision that is chosen says its `Costs`")

    def test_the_three_checks_are_yes_or_no(self):
        self.refused(DESIGN.replace("Significant: yes:", "Significant: borderline:"), "Significant is yes or no, then why")

    def test_a_decision_with_a_no_earns_no_record(self):
        code, said = self.run_("draw", DESIGN.replace("Non-obvious: yes: a lock is the usual answer.", "Non-obvious: no: nobody would expect otherwise."))
        self.assertEqual(code, 0, said)
        self.assertIn("1 decisions, 0 earn a record", said)

    def test_what_keeps_two_things_apart_is_walked_through_every_order(self):
        self.refused(DESIGN.replace("Reused name: nothing names an owner.\n", "").replace("Crash: after the read and before the write nothing was changed; the next reading is true.\n", ""),
                     "`Crash:` says what state is left and who would notice", "`Reused name:` says what state is left")

    def test_a_hole_is_closed_or_is_the_owners(self):
        hole = DESIGN.replace("Leftover: there is no marker to leave or remove.", "Leftover: a marker left by a crash keeps every refund stuck until someone removes it.")
        self.refused(hole, "`Leftover` leaves a hole")
        owners = (hole.replace("Kind: chosen", "Kind: owner").replace("Instead of:", "Options: accept it | a marker that names its holder\nRecommended: a marker that names its holder.\n"
                                                                      "If left: refunds can stop after a crash.\nHarm: high\nInstead of:"))
        code, said = self.run_("draw", owners)
        self.assertEqual(code, 0, said)
        self.assertIn("1 decisions wait for the owner", said)
        self.assertEqual(design.state(self.folder), "drawn, 1 waiting, 0 back")
        decided = owners.replace("Harm: high\n", 'Harm: high\nDecided: a marker that names its holder (the user, 2026-11-28: "take yours")\n')
        self.assertIn("0 decisions wait for the owner", self.run_("draw", decided)[1])

    def test_a_decision_marked_decided_without_the_users_words(self):
        self.refused(DESIGN.replace("Kind: chosen", "Kind: owner\nOptions: a | b\nRecommended: a\nIf left: b\nHarm: low\nDecided: a"), "Decided ends with who said it")

    def test_two_things_at_once_answered_and_nothing_kept_apart(self):
        text = DESIGN.split("## D1:")[0] + "## At once\nNothing: one person uses it.\n\n## Tests" + DESIGN.split("## Tests")[1]
        self.refused(text, "1 answers settle questions about two things at once (A2) and no decision keeps anything apart")

    def test_no_word_on_whether_anything_runs_at_once(self):
        self.refused(DESIGN.replace("## At once\nD1 keeps a refund and an event apart.\n", ""), "`## At once` says whether two things can run over the same state")

    def test_the_tests_fake_what_is_committed_to(self):
        self.refused(DESIGN.replace("Faked: PayRight at its wire, and the clock.", "Faked: the clock."), "`## Tests` does not say PayRight is faked")

    def test_nothing_said_of_later_slices(self):
        self.refused(DESIGN.replace("## Kept for later slices\nThe provider's payment id and the state of each renewal payment: slice 2 reads them.\n", ""), "`## Kept for later slices` names")

    def test_no_order_of_importance(self):
        self.refused(DESIGN.replace("2. The card payment provider's edge: a defect there is seen and can be tried again.\n", ""), "`## Importance` orders the parts")

    def test_a_class_of_sensitive_values_no_part_sees(self):
        self.refused(DESIGN.replace("Sees: credentials\n", ""), "no part `Sees: credentials` (secret-key)")

    def test_code_is_not_design(self):
        self.refused(DESIGN.replace("Does: Records a renewal", "Does: In src/renewal.ts, calls takePayment(amount) and records a renewal"), "no code, no file of the code, no signature")

    def test_code_that_is_already_there_is_named_as_it_is(self):
        self.assertEqual(self.run_("draw", DESIGN + "\n## Already there\n- app/subscribers.py keeps the season tickets: used as it is.\n")[0], 0)

    def test_a_project_that_has_code_is_said_by_next_and_refused_until_the_design_says_what_it_touches(self):
        (self.planning.parent / "app").mkdir()
        (self.planning.parent / "app" / "subscribers.py").write_text("TICKETS = {}\n", encoding="utf-8")
        (self.planning.parent / "README.md").write_text("# Playhouse\n", encoding="utf-8")
        self.assertIn("The project already has code (app/subscribers.py): read what the slice will touch", self.run_("next", DESIGN)[1])
        self.refused(DESIGN, "the project already has code (app/subscribers.py) and the design does not say what of it the slice touches")
        self.assertEqual(self.run_("draw", DESIGN + "\n## Already there\n- app/subscribers.py keeps the season tickets: used as it is.\n")[0], 0)

    def test_a_project_with_only_its_planning_and_a_readme_has_no_code(self):
        (self.planning.parent / "README.md").write_text("# Playhouse\n", encoding="utf-8")
        self.assertNotIn("already has code", self.run_("next", DESIGN)[1])
        self.assertEqual(self.run_("draw", DESIGN)[0], 0)

    def test_what_goes_back_keeps_the_design_open(self):
        code, said = self.run_("draw", DESIGN + "\n## Goes back\n- approach: telling a subscriber by email needs a way to send one, which the approach does not have.\n")
        self.assertEqual(code, 0, said)
        self.assertIn("1 go back to an earlier stage", said)
        self.assertEqual(design.state(self.folder), "drawn, 0 waiting, 1 back")
        (self.folder / "010_designed.md").unlink()
        self.refused(DESIGN + "\n## Goes back\n- the builder: decide the store.\n", "`## Goes back` names the stage whose it is")


class Command(Slice):
    def test_run_as_a_command(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        script = pathlib.Path(design.__file__)
        done = subprocess.run([sys.executable, "-I", str(script), "draw", str(self.folder)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("drawn: ", done.stdout)
        self.assertEqual(subprocess.run([sys.executable, "-I", str(script), "state", str(self.folder)], capture_output=True, text=True).stdout.strip(), "drawn, 0 waiting, 0 back")
        self.assertEqual(subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True).returncode, 2)

    def test_nothing_to_design_from(self):
        (self.folder / "008_answers.md").unlink()
        said = io.StringIO()
        self.assertEqual(design.main(["next", str(self.folder)], said), 1)
        self.assertIn("nothing to design from yet", said.getvalue())




class Review(Slice):
    """A fresh session is handed the design and what was settled; only findings that name a block and a settled thing are kept."""
    SAID = ("## R1: A payment taken twice\nAgainst: C1\nFails: A6\nKind: not specific\nCase: The save fails and nothing says what is left.\n\n"
            "## R2: A worry tied to nothing\nAgainst: C1\nFails: good practice\nKind: not specific\nCase: It might be slow.\n\n"
            "## R3: A block that is not there\nAgainst: C9\nFails: A6\nKind: knows\nCase: It knows the provider.\n\n"
            "## R4: No such kind\nAgainst: C1\nFails: T1\nKind: untidy\nCase: It is untidy.\n")

    def reviewer(self, said):
        fake = pathlib.Path(self._tmp.name) / "reviewer.py"
        fake.write_text("import json, sys\nasked = sys.stdin.read()\nopen(sys.argv[1], 'w', encoding='utf-8').write(asked)\n"
                        f"print(json.dumps({{'result': {said!r}, 'total_cost_usd': 0.25}}))\n", encoding="utf-8")
        return [sys.executable, str(fake), str(pathlib.Path(self._tmp.name) / "asked.txt")]

    def test_findings_that_name_a_block_and_a_settled_thing_are_kept_and_the_rest_dropped(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        said = io.StringIO()
        self.assertEqual(design.review(self.folder, said, command=self.reviewer(self.SAID), model="a-model"), 0)
        self.assertIn("- review: 1 findings kept, 3 dropped for naming no block of the design or nothing settled (a-model, $0.25)", said.getvalue())
        kept = (self.folder / "010_review.md").read_text(encoding="utf-8")
        self.assertIn("## R1: A payment taken twice\nAgainst: C1\nFails: A6\nKind: not specific", kept)
        self.assertNotIn("tied to nothing", kept)
        self.assertRegex(kept, r"<!-- review of: \d+; by: a-model; kept: 1; dropped: 3 -->")

    def test_the_reviewer_is_handed_the_design_and_each_settled_thing_with_its_home(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        design.review(self.folder, io.StringIO(), command=self.reviewer("none"), model="a-model")
        asked = (pathlib.Path(self._tmp.name) / "asked.txt").read_text(encoding="utf-8")
        self.assertIn("You did not write the design", asked)
        self.assertIn("## C1:", asked)
        self.assertRegex(asked, r"- A6 \(home: C1\): ")
        self.assertRegex(asked, r"- T1 \(home: C\d\): an open fact")

    def test_a_reviewer_that_finds_nothing_leaves_an_empty_review(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        said = io.StringIO()
        self.assertEqual(design.review(self.folder, said, command=self.reviewer("none"), model="a-model"), 0)
        self.assertIn("0 findings kept, 0 dropped", said.getvalue())

    def test_a_reviewer_that_cannot_be_run_is_said_and_nothing_is_kept(self):
        self.lay({"slice-001/010_design.md": DESIGN})
        said = io.StringIO()
        self.assertEqual(design.review(self.folder, said, command=["kd-no-such-reviewer"], model="a-model"), 1)
        self.assertIn("not reviewed: the reviewer could not be run", said.getvalue())
        self.assertFalse((self.folder / "010_review.md").exists())


class TheProject(unittest.TestCase):
    # Met on 2026-12-14: an owner kept the planning in docs/planning, and a build was laid in docs.
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="design-test-")).resolve()
        self.addCleanup(__import__("shutil").rmtree, self.top, True)

    def test_the_project_is_the_repository_the_planning_folder_is_in_however_far_down_it_is_kept(self):
        (self.top / ".git").mkdir()
        for kept in ("planning", "docs/planning", "docs/team/planning"):
            (self.top / kept / "slice-001").mkdir(parents=True)
            self.assertEqual(design.project_of(self.top / kept), self.top, kept)

    def test_with_no_repository_the_project_is_the_planning_folders_parent(self):
        (self.top / "docs" / "planning").mkdir(parents=True)
        self.assertEqual(design.project_of(self.top / "docs" / "planning"), self.top / "docs")

    def test_code_at_the_projects_root_is_found_from_a_planning_folder_kept_under_docs(self):
        (self.top / ".git").mkdir()
        (self.top / "docs" / "planning" / "slice-001").mkdir(parents=True)
        (self.top / "docs" / "planning" / "page.html").write_text("a plan's own page")
        (self.top / "src").mkdir()
        (self.top / "src" / "invoice.py").write_text("x = 1\n")
        self.assertEqual(design.code({"folder": self.top / "docs" / "planning" / "slice-001"}), ["src/invoice.py"])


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
                for arguments in (("next", "planning/slice-001"), ("draw", "planning/slice-001"), ("state", "planning/slice-001"), ("review", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(design.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


class WithACore(Slice):
    """A slice with a drawn core: a state written with its name alone is beyond the slice and wants no home, unless a criterion reaches it;
    everything else settled before still does. A slice with none wants a home for every state, as it always did."""

    def setUp(self):
        super().setUp()
        self.lay({"slice-001/006_research/states.md": STATES + "| `ended` | | | | \"an ended renewal\" (https://docs.payright.example/renewals) |\n"})

    def core(self):
        self.lay({"slice-001/006_cored.md": "# The core\n\n## Rules\n\n- R1: A renewal is paid once.\n"})

    def test_a_state_with_its_name_alone_wants_no_home_and_every_other_still_does(self):
        self.core()
        said = self.run_("next", None)[1]
        self.assertIn("0 of 9 things settled before have their home", said)
        self.assertIn("- renewal-payment.lost: a state of A renewal payment", said)
        self.assertNotIn("renewal-payment.ended", said)

    def test_a_state_with_its_name_alone_that_a_criterion_reaches_still_wants_its_home(self):
        self.core()
        self.lay({"slice-001/007_questions/kept.md": KEPT + "\n## States reached\n- A renewal payment: ended (renew-and-pay / 1)\n"})
        self.assertIn("- renewal-payment.ended: a state of A renewal payment", self.run_("next", None)[1])

    def test_a_part_may_still_hold_a_state_beyond_the_slice(self):
        self.core()
        code, said = self.run_("next", DESIGN.replace("Holds: a renewal payment: pending", "Holds: a renewal payment: pending, ended", 1))
        self.assertNotIn("'renewal-payment.ended' is given a home and is nothing the slice has", said)

    def test_a_slice_with_no_drawn_core_wants_a_home_for_every_state(self):
        self.assertIn("- renewal-payment.ended: a state of A renewal payment", self.run_("next", None)[1])


if __name__ == "__main__":
    unittest.main()


class KeptInMind(unittest.TestCase):
    """The owner's design for 0.1.35: an answer kept in mind is answered with no criterion, and is no row a build is held to."""

    def test_an_answer_kept_in_mind_wants_no_home_and_is_no_row(self):
        listed = design.answers.read(ANSWERS.replace("## A2: Two changes at once\nKind: chosen\n", "## A2: Two changes at once\nKind: chosen\nWeight: in mind\nUnder: renew-and-pay\n")
                                     .replace("## A3: The secret key\nKind: chosen\n", "## A3: The secret key\nKind: chosen\nWeight: core\nBecause: cannot be undone: the key\n"))
        criteria, built = design.rows(SLICE, listed, {"A2": ["C1"], "A3": ["C1"]})
        self.assertEqual([row[0] for row in built], ["A3"], "the answer kept in mind is no row, however the design homes it")
        read = {"slice": {"slice": SLICE, "research": {}}, "facts": {"blocks": [], "answers": listed}}
        self.assertNotIn("A2", design.wanted(read))
        self.assertIn("A3", design.wanted(read))
