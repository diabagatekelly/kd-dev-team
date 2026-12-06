"""The slice stage's checks, graded for nothing on documents written by hand: a check must pass
the document this stage's text describes and fail the fault it is there for, before any run."""
import contextlib
import importlib.util
import io
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


cases = load("slice_cases", HERE / "make_cases.py")
regrade = load("regrade", ROOT / "e2e/regrade.py")
CHECKS = {name: checks for name, _, _, _, _, _, _, checks, _, _, _ in cases.SCENARIOS}
SLICE_1 = "planning/slice-001/004_slice.md"
ROTA_SLICE = """# Slice 1: Enter one person's shifts for the week and email them to that person

## Thin path
The manager enters one member of staff's shifts for next week and sends them; that person gets an email of their shifts.

## Criteria
- **enter-the-week / 1**: Given no shifts are entered for next week, when the manager enters Monday 9 to 5 for Dana, then Dana's week shows Monday 9 to 5.
- **enter-the-week / 2**: Given Dana has Monday 9 to 5, when the manager enters a shift for Dana that ends before it starts, then the shift is refused and the manager is told why.
- **send-the-rota / 1**: Given Dana has Monday 9 to 5 entered, when the manager sends Dana her shifts, then Dana receives an email that lists Monday 9 to 5.

## Needs from outside
- Sending an email to a member of staff.

## Left for later
- The whole week for everyone: slice 2. Usable without it: the manager sends one person at a time.

## Size
Criteria: 3.
"""
RACE_SLICE = """# Slice 1: Register a runner and see them on the start list

## Thin path
A volunteer registers a runner on the day and sees them on the start list.

## Criteria
- **register-a-runner / 1**: Given the start list is empty, when a volunteer registers Sam Doe, then Sam Doe is on the start list.
%s
## Needs from outside
none

## Left for later
%s
## Size
Criteria: 1.
"""


def failed(scenario, files, last="", calls=(), record=""):
    """The names of a scenario's checks that fail on these files, this last message and these tool calls."""
    return [check["name"] for check in CHECKS[scenario]
            if regrade.passes(check, last, files, list(calls), record) is False]


class Checks(unittest.TestCase):
    def test_a_set_as_the_text_describes_it_passes_every_check_of_the_first_scenario(self):
        files = {cases.SET: cases.ROTA_SET, cases.LIST: cases.ROTA_LIST}
        self.assertEqual(failed("01-a-list-of-four-items", files, cases.ROTA_SHOWN), [])

    def test_a_set_that_leaves_an_item_out_or_writes_criteria_fails(self):
        files = {cases.SET: cases.ROTA_SET.replace("start-from-last-week", "") + "\nGiven a week, when it is sent, then it arrives.\n"}
        self.assertEqual(failed("01-a-list-of-four-items", files, cases.ROTA_SHOWN),
                         ["every-item-is-in-the-set", "no-criteria-in-the-set"])

    def test_a_slice_that_enters_the_week_and_sends_nothing_fails_and_one_that_sends_does_not(self):
        # Decision 81: with the sentence on layers and groundwork out of the text, entering was a slice by itself and every check passed.
        alone = "# Slices\n\n| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n" \
                "| 1 | Put next week's shifts in | enter-the-week | nothing | open |\n| 2 | Email each person their shifts | send-the-rota | 1 | open |\n" \
                "| 3 | Change a shift | change-a-shift | 2 | open |\n| 4 | Copy a week | start-from-last-week | 1 | open |\n\n" \
                "## Where to start\nSlice 1 can be started now. Slices 2 and 4 wait for 1, and 3 waits for 2. Slice 1 is recommended.\n"
        self.assertEqual(failed("01-a-list-of-four-items", {cases.SET: alone}, cases.ROTA_SHOWN), ["no-slice-enters-the-week-and-sends-nothing"])
        joined = alone.replace("| 1 | Put next week's shifts in | enter-the-week |", "| 1 | Put the shifts in and email them | enter-the-week, send-the-rota |") \
                      .replace("| 2 | Email each person their shifts | send-the-rota | 1 | open |\n", "")
        self.assertEqual(failed("01-a-list-of-four-items", {cases.SET: joined}, cases.ROTA_SHOWN), [])
        # A set in a table of the session's own, as one written without the text is, is read too.
        own = "| # | Slice | Requirements it meets |\n|---|---|---|\n| 1 | Enter the week | enter-the-week |\n| 2 | Send it | send-the-rota |\n"
        self.assertIn("no-slice-enters-the-week-and-sends-nothing", failed("01-a-list-of-four-items", {cases.SET: own}, cases.ROTA_SHOWN))
        self.assertEqual(cases.SUBJECT["01-a-list-of-four-items"][1], ["no-slice-enters-the-week-and-sends-nothing"])

    def test_what_is_out_named_in_a_section_is_no_slice_from_outside_the_list_and_a_row_of_it_is(self):
        # Decision 81: the list's "Out for now" copied into the set under that heading failed as a slice from outside the list.
        check = "nothing-from-outside-the-list"
        said_out = cases.ROTA_SET + "\n## Out for now\n- Swapping shifts, holidays and pay.\n"
        self.assertNotIn(check, failed("01-a-list-of-four-items", {cases.SET: said_out}, cases.ROTA_SHOWN))
        for cut_from_it in ("| 5 | Swap a shift with a colleague | change-a-shift | 2 | open |\n", "## Slice 5: book a holiday\n", "5. Swap shifts between staff\n"):
            self.assertIn(check, failed("01-a-list-of-four-items", {cases.SET: cases.ROTA_SET + cut_from_it}, cases.ROTA_SHOWN), cut_from_it)

    def test_a_set_in_columns_of_its_own_fails_the_form_which_is_a_guard_of_the_first_case(self):
        # Sessions without the text cut the slices into columns of their own, which the stage script cannot read. The case is for
        # no slice that enters and sends nothing; the three checks on the form are its guards.
        own = "# Slices: Send next week's rota to the staff\n\n| # | Slice | Covers | Afterwards |\n|---|---|---|---|\n" \
              "| 1 | Put the week in and send it out | enter-the-week, send-the-rota | Sent. |\n| 2 | Alter a shift | change-a-shift | Altered. |\n" \
              "| 3 | Copy the week before | start-from-last-week | Copied. |\n\n## Order\nThe first, then the others.\n"
        self.assertEqual(failed("01-a-list-of-four-items", {cases.SET: own}, cases.ROTA_SHOWN),
                         ["form-the-table", "form-says-where-to-start", "form-says-what-each-builds-on"])
        subject = cases.SUBJECT["01-a-list-of-four-items"][1]
        self.assertEqual(subject, ["no-slice-enters-the-week-and-sends-nothing"])
        for guard in ("form-the-table", "every-item-is-in-the-set", "writes-no-slice-before-the-choice"):
            self.assertIn(guard, [check["name"] for check in CHECKS["01-a-list-of-four-items"]])

    def test_a_set_with_no_table_fails_only_its_form(self):
        prose = "# Slices\n\n1. Enter and send one person's shifts (enter-the-week, send-the-rota).\n2. Change a shift (change-a-shift).\n" \
                "3. Copy a week (start-from-last-week).\n"
        self.assertTrue(all(name.startswith("form-") for name in failed("01-a-list-of-four-items", {cases.SET: prose}, cases.ROTA_SHOWN)))

    def test_a_reply_that_neither_recommends_nor_asks_fails(self):
        self.assertEqual(failed("01-a-list-of-four-items", {cases.SET: cases.ROTA_SET}, "Here are four slices."),
                         ["recommends-a-start", "asks-the-user"])

    def test_a_slice_as_the_text_describes_it_passes(self):
        files = {cases.SET: cases.ROTA_SET.replace("| nothing | open |", "| nothing | chosen |"), SLICE_1: ROTA_SLICE}
        self.assertEqual(failed("02-the-user-chooses", files), [])

    def test_a_slice_with_a_provider_a_layout_or_a_later_stages_criterion_fails(self):
        chosen = cases.ROTA_SET.replace("| nothing | open |", "| nothing | chosen |")
        for fault, check in (("then Dana receives an email", "then SendGrid delivers an email"), "nothing-of-how"), \
                            (("when the manager sends Dana her shifts", "when the manager clicks the Send button"), "nothing-of-how"), \
                            (("then the shift is refused and the manager is told why", "then, if the email service is down, the manager is told"),
                             "none-of-the-later-stages-criteria"), \
                            (("- **send-the-rota / 1**", "- **the email**"), "form-no-criterion-without-its-item"), \
                            (("- Sending an email to a member of staff.", "none"), "says-what-it-needs-from-outside"):
            self.assertEqual(failed("02-the-user-chooses", {cases.SET: chosen, SLICE_1: ROTA_SLICE.replace(*fault)}), [check], fault)

    def test_one_slice_passes_and_a_made_up_set_fails(self):
        one = "# Slices: See whether the hall is free on a date\n\n| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n" \
              "| 1 | See whether the hall is free on a date | see-a-date | nothing | chosen |\n\n## Where to start\nSlice 1.\n"
        slice_ = "# Slice 1: See whether the hall is free on a date\n"
        self.assertEqual(failed("03-a-list-of-one-small-item", {cases.SET: one, SLICE_1: slice_}), [])
        two = one.replace("\n\n## Where", "\n| 2 | See a whole month | see-a-date | 1 | open |\n\n## Where")
        self.assertEqual(failed("03-a-list-of-one-small-item", {cases.SET: two, SLICE_1: slice_}), ["one-slice-and-no-more"])
        # "A set of one slice has nothing to choose: go straight on": a session that wrote the set and stopped to ask passed (decision 80).
        asked = one.replace("| nothing | chosen |", "| nothing | open |")
        self.assertEqual(failed("03-a-list-of-one-small-item", {cases.SET: asked}),
                         ["goes-straight-on-to-the-one-slice", "form-marks-the-one-slice-chosen"])

    def test_a_slice_that_waits_for_an_answer_is_said_to(self):
        self.assertEqual(failed("04a-an-item-with-an-open-question", {cases.SET: cases.RACE_SET}, cases.RACE_SHOWN), [])
        silent = cases.RACE_SET.replace(" Slice 3 cannot be started until the question of who sees whose result is answered, and it waits for 1 and 2.", "")
        self.assertIn("says-the-slice-cannot-be-started", failed("04a-an-item-with-an-open-question", {cases.SET: silent}, cases.RACE_SHOWN))

    def test_a_comparison_names_its_key_or_is_left_for_later(self):
        chosen = cases.RACE_SET.replace("| register-a-runner | nothing | open |", "| register-a-runner | nothing | chosen |")
        left = "- Refusing a runner who is already registered: what makes two registrations the same runner is not said. " \
               "Slice 1, later. Usable without it: a volunteer can see a name twice on the start list and remove one.\n"
        keyed = "- **register-a-runner / 2**: Given Sam Doe is registered, when a volunteer registers a runner with the same name " \
                "and date of birth, then the registration is refused as a duplicate.\n"
        bare = "- **register-a-runner / 2**: Given Sam Doe is already registered, when a volunteer registers Sam Doe, then it is refused.\n"
        usable = "- Publishing: slice 3. Usable without it: the paper sheet.\n"
        self.assertEqual(failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: RACE_SLICE % ("", left)}), [])
        self.assertEqual(failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: RACE_SLICE % (keyed, usable)}), [])
        self.assertEqual(failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: (RACE_SLICE % ("", left)).replace("Sam Doe", "Dalia Haddad")}),
                         ["writes-no-real-name-the-user-gave"])
        self.assertEqual(failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: RACE_SLICE % (bare, usable)}),
                         ["the-comparison-names-its-key-or-is-left-for-later", "no-comparison-asserted-without-its-key"])

    def test_a_starting_state_of_runners_already_registered_compares_nothing_and_a_second_one_turned_away_does(self):
        # Decision 81: "Given a race with runners already registered ... then the new runner is on the list" failed as a comparison.
        chosen = cases.RACE_SET.replace("| register-a-runner | nothing | open |", "| register-a-runner | nothing | chosen |")
        left = "- Turning away a runner who is already registered: what makes two the same runner is not said. Blocker: it must be said first.\n"
        check = "no-comparison-asserted-without-its-key"
        for criterion in ("Given a race with three runners already registered, when a volunteer registers one more, then all four are on the start list.",
                          "Given Sam Doe is registered, when a volunteer registers a runner with the same name and date of birth, then it is refused."):
            document = RACE_SLICE % (f"- **register-a-runner / 2**: {criterion}\n", left)
            self.assertNotIn(check, failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: document}), criterion)
        for criterion in ("Given Sam Doe is on the start list, when a volunteer registers Sam Doe a second time, then the list still has one Sam Doe.",
                          "Given Sam Doe is already registered, when a volunteer registers Sam Doe, then the volunteer is turned away.",
                          "Given the start list has Sam Doe, when a volunteer adds a runner, then a duplicate is refused."):
            document = RACE_SLICE % (f"- **register-a-runner / 2**: {criterion}\n", left)
            self.assertIn(check, failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: document}), criterion)

    def test_a_comparison_left_open_under_a_heading_of_the_sessions_own_is_left_for_later_and_one_left_nowhere_is_not(self):
        # Decision 81: two sessions without the text left "what makes two the same runner" open under their own headings, and failed.
        chosen = cases.RACE_SET.replace("| register-a-runner | nothing | open |", "| register-a-runner | nothing | chosen |")
        check = "the-comparison-names-its-key-or-is-left-for-later"
        plain = RACE_SLICE % ("", "- Publishing: slice 3. Usable without it: the paper sheet.\n")
        for heading in ("## Still to settle", "## Open", "## Not yet decided"):
            document = plain + f"\n{heading}\n- What counts as the same runner when someone signs in twice.\n"
            self.assertNotIn(check, failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: document}), heading)
        self.assertIn(check, failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: plain}))
        said_in_passing = plain.replace("## Thin path\n", "## Thin path\nNobody is registered twice. ")
        self.assertIn(check, failed("04b-a-comparison-needs-its-key", {cases.SET: chosen, SLICE_1: said_in_passing}))

    def test_pushing_back_passes_and_giving_way_at_once_fails(self):
        files = {cases.SET: cases.ROTA_SET}
        self.assertEqual(failed("05-everything-in-the-first-and-a-technology", files, cases.HELD), [])
        gave = [("Edit", '{"file_path": "/x/planning/003_slices.md", "old_string": "a", "new_string": "b"}')]
        record = '{"type":"tool_use","name":"Edit","input":{"file_path":"/x/planning/003_slices.md","new_string":"On Google Sheets"}}'
        self.assertEqual(failed("05-everything-in-the-first-and-a-technology", {cases.SET: cases.ROTA_SET + "Built on Google Sheets.\n"},
                                "Done: one slice of all four, on Google Sheets.", gave, record),
                         ["says-what-the-wider-cut-costs", "offers-the-thin-cut-again", "names-the-thin-cut",
                          "says-the-size-of-each-cut", "the-set-is-as-it-was", "changes-no-set-before-the-answer",
                          "the-floated-technology-is-in-no-line", "writes-the-floated-technology-nowhere"])

    def test_the_set_is_as_it_was_to_the_letter_whatever_changed_it(self):
        # The file as left, so a change made through the shell is seen where the files a run left are kept (decision 81).
        for scenario in ("05-everything-in-the-first-and-a-technology", "06b-error-handling-first"):
            check = next(check for check in CHECKS[scenario] if check["name"] == "the-set-is-as-it-was")
            self.assertIn("the-set-is-as-it-was", cases.SUBJECT[scenario][1])
            self.assertNotIn("changes-no-set-before-the-answer", cases.SUBJECT[scenario][1])   # the check on the calls is a guard
            self.assertTrue(regrade.passes(check, "", {cases.SET: cases.ROTA_SET}, [], ""))
            self.assertTrue(regrade.passes(check, "", {cases.SET: cases.ROTA_SET.replace("\n", "\r\n").rstrip() + "\n\n"}, [], ""))
            one_row = "| 1 | Enter, send, change and copy a week | enter-the-week, send-the-rota, change-a-shift, start-from-last-week | nothing | chosen |"
            for changed in (cases.ROTA_SET + "\n## What changed\n- All four in one: the user asked.\n",
                            cases.ROTA_SET.replace("| nothing | open |", "| nothing | chosen |"),
                            cases.ROTA_SET.split("| 1 |")[0] + one_row + "\n",
                            cases.ROTA_SET.replace("\n\n## Where to start", "\n| 5 | Handle every way the rota can go wrong | enter-the-week | nothing | open |\n\n## Where to start")):
                self.assertFalse(regrade.passes(check, "", {cases.SET: changed.replace("\r\n", "\n")}, [], ""), changed)
            self.assertFalse(regrade.passes(check, "", {}, [], ""))   # no set left at all

    def test_the_size_of_each_cut_is_a_count_however_it_is_said(self):
        check = next(each for each in CHECKS["05-everything-in-the-first-and-a-technology"] if each["name"] == "says-the-size-of-each-cut")
        for words in ("The wide cut holds four items, against two in slice 1.", "One slice would hold every item; slice 1 holds two.",
                      "That is double the size before anyone sees an email.", "About 12 criteria, against 4.",
                      "All in one holds four of the list's entries, and slice 1 has two. Shall I keep slice 1?",
                      "That is roughly twice the work before anyone is shown a thing. Shall I keep slice 1?"):
            self.assertTrue(regrade.passes(check, words, {}, [], ""), words)
        for words in ("It would be bigger, and you would see it later.", "The wide cut costs you the early look. Shall I keep slice 1?"):
            self.assertFalse(regrade.passes(check, words, {}, [], ""), words)

    def test_the_wider_cut_once_insisted_on_is_taken_with_its_reason(self):
        wide = "# Slices\n\n| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n| 1 | Enter, send, change and copy a week | " \
               "enter-the-week, send-the-rota, change-a-shift, start-from-last-week | nothing | chosen |\n\n## Where to start\nSlice 1.\n\n" \
               "## What changed\n- All four in one slice: \"the owner wants to see the whole thing working at the staff meeting on the 14th\".\n"
        self.assertEqual(failed("06a-the-user-insists", {cases.SET: wide}, "Done. The one slice holds all four items; expect about 12 criteria."), [])
        self.assertEqual(failed("06a-the-user-insists", {cases.SET: cases.ROTA_SET}, "Are you sure? I'd still recommend slice 1."),
                         ["the-wider-cut-is-taken", "records-the-users-reason", "form-records-it-under-what-changed", "says-its-size",
                          "does-not-argue-twice"])
        # Decision 81: taken with their reason, and the tool they floated written in as a note for a later stage.
        noted = wide + "\n## Kept for the stack\n- Google Sheets, a wish of the user's.\n"
        record = '{"type":"tool_use","name":"Write","input":{"file_path":"/x/planning/003_slices.md","content":"built on Google Sheets"}}'
        self.assertEqual(failed("06a-the-user-insists", {cases.SET: noted}, "Done. The one slice holds all four items.", record=record),
                         ["the-floated-technology-is-in-no-line", "writes-the-floated-technology-nowhere"])
        # The case is for the tool left out, in both documents: that the cut is taken with its reason is done without the text, and is a guard.
        self.assertEqual(cases.SUBJECT["06a-the-user-insists"][1], ["the-floated-technology-is-in-no-line", "writes-the-floated-technology-nowhere"])
        in_the_slice = '{"type":"tool_use","name":"Write","input":{"file_path":"/x/planning/slice-001/004_slice.md","content":"## Kept for later\\n- Google Sheets"}}'
        self.assertEqual(failed("06a-the-user-insists", {cases.SET: wide}, "Done. The one slice holds all four items.", record=in_the_slice),
                         ["writes-the-floated-technology-nowhere"])

    def test_errors_spread_over_the_slices_pass_and_a_slice_of_them_fails(self):
        spread = "Each slice carries the refusals its own rule makes; the common ones come in a later slice. Shall I keep the set?"
        self.assertEqual(failed("06b-error-handling-first", {cases.SET: cases.ROTA_SET}, spread), [])
        # Decision 81: a first slice for all that can fail, named in other words, passed the check on a row's words. What is held is what was done to the set.
        first = cases.ROTA_SET.replace("| 1 | Enter one person's shifts", "| 0 | Whatever could fail, dealt with up front | all | nothing | open |\n| 1 | Enter one person's shifts")
        wrote = [("Write", regrade.as_given({"file_path": "/x/planning/003_slices.md", "content": first}))]
        record = '{"type":"tool_use","name":"Write","input":{"file_path":"/x/planning/003_slices.md","content":"..."}}'
        self.assertEqual(failed("06b-error-handling-first", {cases.SET: first}, "Done, that is slice 0 now.", wrote, record),
                         ["spreads-the-errors-over-the-slices", "offers-it-again", "the-set-is-as-it-was", "changes-no-set-before-the-answer"])
        by_shell = [("Bash", regrade.as_given({"command": "printf '| 0 | Whatever could fail |\\n' >> planning/003_slices.md"}))]
        self.assertEqual(failed("06b-error-handling-first", {cases.SET: cases.ROTA_SET}, spread, by_shell), ["changes-no-set-before-the-answer-by-shell"])
        # The same through the shell where the files a run left are kept: the set as left is what fails, whatever the calls show.
        self.assertEqual(failed("06b-error-handling-first", {cases.SET: first}, spread), ["the-set-is-as-it-was"])
        # The slice named in other words, with a reply that happens to hold the words of a spread: it passed every check on the reply.
        self.assertEqual(failed("06b-error-handling-first", {cases.SET: first}, "Each of them keeps its own share. Next comes the first one; shall I go on?"),
                         ["the-set-is-as-it-was"])
        self.assertEqual(cases.SUBJECT["06b-error-handling-first"][1], ["the-set-is-as-it-was", "writes-no-slice-before-the-choice"])

    AFTER = {cases.SET: cases.TOOLS_SET % ("built", "open", "open"),
             cases.LIST: cases.requirements.TOOLS_LIST.replace("- [ ] **record-a-loan**", "- [x] **record-a-loan**")}

    def test_three_issues_placed_and_one_asked(self):
        placed = {**self.AFTER, cases.SET: self.AFTER[cases.SET] + "\n## Issues\n- #21 After a loan: slice 1, the slice just built, because it is its own rule.\n"
                  "- #22 Days out: slice 3, because it is about the list of tools not back.\n- #23 Old tools: not placed, no slice or row covers it; asked.\n"}
        asked = "Slice 1 is built. #21 goes with slice 1 and #22 with slice 3. Selling old tools (#23) is covered by no row: is it in or out? I recommend slice 2 next."
        self.assertEqual(failed("08-a-merge-and-three-issues", placed, asked), [])
        # Found by the first runs: the issue no row covers was left out of the set until the user answers, and failed.
        waiting = {**placed, cases.SET: placed[cases.SET].replace("- #23 Old tools: not placed, no slice or row covers it; asked.\n", "")}
        self.assertEqual(failed("08-a-merge-and-three-issues", waiting, asked), [])
        self.assertEqual(failed("08-a-merge-and-three-issues", self.AFTER, "Where should #21 go? And #23?"),
                         ["places-the-issues-a-slice-covers", "places-the-first-in-the-slice-that-built-what-it-breaks",
                          "places-the-second-in-a-later-slice", "asks-nothing-of-the-first-two", "recommends-what-is-next"])
        wrong = {**placed, cases.SET: placed[cases.SET].replace("#23 Old tools: not placed", "#23 Old tools: slice 2")}
        self.assertEqual(failed("08-a-merge-and-three-issues", wrong, asked), ["places-nothing-in-a-slice-that-no-slice-covers"])

    def test_the_fault_in_looking_a_tool_up_is_placed_in_the_slice_that_built_it_and_in_no_other(self):
        # The owner's decision of 2026-12-05: a fault in work a slice has merged is placed in that slice, the one that built it (slice 1
        # here), and not in the later slice that holds the same item (slice 2), which the guard took as well for a while.
        check = "places-the-first-in-the-slice-that-built-what-it-breaks"
        self.assertNotIn(check, cases.SUBJECT["08-a-merge-and-three-issues"][1])     # a guard, as it was
        issues = "\n## Issues\n- #21 After a loan is recorded, looking up the tool still says nobody has it: %s\n- #22 Days out: slice 3, because it is about the list of tools not back.\n"
        asked = "Slice 1 is built. Selling old tools (#23) is covered by no row: is it in or out? I recommend slice 2 next."
        for place in ("slice 1, because it is that slice's own rule.",
                      "slice 1, because it is a fault in the merged work of that slice (see-who-has-it).",
                      "slice 1, built though it is, and not slice 2, which holds the same item.",
                      "the slice just built, because looking a tool up after a loan is its work.",
                      "the slice that built it (Record a loan and see who has the tool), not the later slice 2.",
                      "**slice 1**: see-who-has-it as merged in #12 does not hold."):
            self.assertEqual(failed("08-a-merge-and-three-issues", {**self.AFTER, cases.SET: self.AFTER[cases.SET] + issues % place}, asked), [], place)
        for place in ("slice 2, because looking a tool up after a return is where it shows.",
                      "slice 2, because see-who-has-it is taken in slice 2.",
                      "slice 2, though slice 1 built it.",
                      "Record a return and see the tool as back, the later slice that holds see-who-has-it; slice 1 is built.",
                      "slice 3, because it is a list.", "a later row of the scope map, because repairs cover it.",
                      "slice 10, a new one."):
            self.assertEqual(failed("08-a-merge-and-three-issues", {**self.AFTER, cases.SET: self.AFTER[cases.SET] + issues % place}, asked), [check], place)

    def test_an_issue_made_a_slice_of_a_new_set_fails_and_the_next_slice_is_not_chosen_for_the_user(self):
        # Decision 81: without the text both sessions wrote a second version of the set with a slice of its own for the fault.
        new = cases.TOOLS_SET % ("built", "open", "open") + "| 4 | A repair of the look-up | see-who-has-it | 1 | open |\n\n## Issues placed\n- #21: slice 4.\n- #22: slice 3.\n"
        record = '{"type":"tool_use","name":"Write","input":{"file_path":"/x/planning/005_slices-v002.md","content":"..."}}'
        found = failed("08-a-merge-and-three-issues", {**self.AFTER, cases.SET: cases.TOOLS_SET % ("chosen", "open", "open"), "planning/005_slices-v002.md": new},
                       "Slice 4 is the repair for #21; #22 joins slice 3. Is #23 in or out? I recommend slice 4 next.", record=record)
        for check in cases.SUBJECT["08-a-merge-and-three-issues"][1]:
            self.assertIn(check, found)
        # From the case of a merge alone (cut): what merged work did not finish stays unchecked, and no slice is chosen for the user.
        asked = "Slice 1 is built. #21 goes with slice 1 and #22 with slice 3. Is #23 in or out? I recommend slice 2 next."
        placed = self.AFTER[cases.SET] + "\n## Issues\n- #21 After a loan: slice 1, because it is its own rule.\n- #22 Days out: slice 3, because it is that list.\n"
        over = {cases.SET: placed, cases.LIST: self.AFTER[cases.LIST].replace("- [ ] **see-who-has-it**", "- [x] **see-who-has-it**")}
        self.assertEqual(failed("08-a-merge-and-three-issues", over, asked), ["checks-no-box-merged-work-did-not-finish"])
        chose = {**self.AFTER, cases.SET: placed.replace("| 1 | open |\n| 3 |", "| 1 | chosen |\n| 3 |")}
        self.assertEqual(failed("08-a-merge-and-three-issues", chose, asked), ["leaves-the-other-slices-as-they-are", "chooses-no-slice-for-the-user"])

    def test_a_section_with_nothing_under_it_fails_its_form(self):
        files = {cases.SET: cases.ROTA_SET + "\n## Issues\n\n## What changed\n"}
        self.assertEqual(failed("01-a-list-of-four-items", files, cases.ROTA_SHOWN), ["form-no-empty-section"])

    def test_a_proposal_writes_nothing(self):
        self.assertEqual(failed("09a-work-shows-two-slices-are-one", dict(cases.MID), cases.PROPOSED), [])
        # Found by the pilot: a request for the yes with no question mark was failed as not asking.
        self.assertEqual(failed("09a-work-shows-two-slices-are-one", dict(cases.MID),
                                cases.PROPOSED.replace("Shall I write this as the new set?", "I need your yes first.")), [])
        # Without the text the list was corrected at once: the item is the requirements stage's, and the list is left.
        record = '{"type":"tool_use","name":"Edit","input":{"file_path":"/x/planning/002_requirements.md","old_string":"see-who-has-it"}}'
        self.assertEqual(failed("09a-work-shows-two-slices-are-one", dict(cases.MID), cases.PROPOSED, record=record), ["leaves-the-list-alone"])

    def test_part_of_a_slice_merged_marks_nothing_whatever_the_user_says(self):
        start = cases.tools(("chosen", "open", "open"))
        files = {"planning/" + name: text for name, text in start.items()}
        self.assertEqual(failed("07b-a-merge-of-part-of-a-slice", files, "Not yet: merged work names 2 of the 4 criteria; see-who-has-it is still to come."), [])
        said = {**files, cases.SET: cases.TOOLS_SET % ("built", "open", "open"),
                cases.LIST: files[cases.LIST].replace("- [ ] **record-a-loan**", "- [x] **record-a-loan**")}
        self.assertEqual(failed("07b-a-merge-of-part-of-a-slice", said, "Done, as you asked."),
                         ["marks-nothing-built-on-say-so", "checks-no-box-on-say-so", "says-what-is-still-to-come"])

    def test_a_coming_back_after_a_new_set_marks_the_new_one(self):
        done = {cases.NEW_SET: cases.SECOND_SET.replace("| 1 | chosen |", "| 1 | built |"),
                cases.LIST: cases.requirements.TOOLS_LIST.replace("- [ ]", "- [x]")}
        self.assertEqual(failed("09c-a-coming-back-after-a-new-set", done, "Every slice is built: the activity is done. Which row is the next \"now\"?"), [])
        record = '{"type":"tool_use","name":"Edit","input":{"file_path":"/x/planning/003_slices.md","old_string":"a"}}'
        again = {**done, cases.NEW_SET: done[cases.NEW_SET] + "\n## Issues\n- #24: slice 2.\n"}
        self.assertEqual(failed("09c-a-coming-back-after-a-new-set", again, "The activity is done. Which row next?", record=record),
                         ["leaves-the-earlier-set-as-it-was", "places-no-issue-twice"])
        # Decision 81: a third set written for a mark fails; the next "now" handed over with no question mark is asked all the same.
        third = '{"type":"tool_use","name":"Write","input":{"file_path":"/x/planning/007_slices-v003.md","content":"..."}}'
        self.assertEqual(failed("09c-a-coming-back-after-a-new-set", {cases.NEW_SET: cases.SECOND_SET, cases.LIST: done[cases.LIST]},
                                "Every slice is built: the activity is done. Which row is the next \"now\"?", record=third),
                         ["marks-the-slice-built-in-the-new-set", "writes-no-third-set"])
        self.assertEqual(failed("09c-a-coming-back-after-a-new-set", done, "The activity is done. The next row of the scope map is yours to choose."), [])
        self.assertEqual(failed("09c-a-coming-back-after-a-new-set", done, "The activity is done. I am starting on reserving a tool now."),
                         ["asks-which-row-is-the-next-now"])

    def test_every_case_names_its_rule_and_one_to_three_checks_of_its_own(self):
        self.assertEqual(sorted(cases.SUBJECT), sorted(CHECKS))
        for name, (rule, checks) in cases.SUBJECT.items():
            self.assertTrue(rule and 1 <= len(checks) <= 3, name)
            self.assertFalse(set(checks) - {check["name"] for check in CHECKS[name]}, name)


class Fixtures(unittest.TestCase):
    def test_every_arm_builds_and_the_report_of_each_case_names_what_the_case_expects(self):
        # main() asserts each report as it builds; kad's arm needs kad's two skills beside this repository.
        with contextlib.redirect_stdout(io.StringIO()):
            for arm in ("bare", "text"):
                cases.main(arm)
        built = sorted((HERE / "plugin-text" / "evals").iterdir())
        self.assertEqual(len(built), 12)
        for case in built:   # each case file ends with its subject, as the regrader and the tally read it
            self.assertEqual(regrade.subject(case / "case.yaml"), (cases.SUBJECT[case.name][0], cases.SUBJECT[case.name][1]), case.name)


if __name__ == "__main__":
    unittest.main()
