"""The plan's script: what it gathers as left open, what it refuses of the list as written, the drawing that is the pull request's text, and its mark. No model."""
import importlib.util
import io
import os
import pathlib
import re
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import plan  # noqa: E402

_spec = importlib.util.spec_from_file_location("readiness_fixture", pathlib.Path(__file__).resolve().parent.parent / "readiness" / "test_readiness.py")
fixture = importlib.util.module_from_spec(_spec)
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "readiness"))
_spec.loader.exec_module(fixture)

STORY = """# The plan of slice 1

## Story
Who: A subscriber who holds a season ticket
Can: renew it and pay by card, and see that the renewal is recorded
So that: the office does not take the renewal by telephone
From: slice "when she renews it and pays by card"
"""
L1 = """
## L1
Left: a subscriber whose payment got no reply sees "not yet known" until the office asks again; nothing tells the office to.
Harm: medium
"""
LIST = STORY + L1


class Slice(fixture.Slice):
    """A slice whose readiness is drawn with nothing going back."""
    def setUp(self):
        super().setUp()
        mock.patch.object(plan.readiness.questions, "state", return_value="drawn").start()
        code, said = self.hold()
        assert code == 0 and ": ready: " in said, said

    def go(self, command="draw", text=LIST):
        if text is not None:
            self.lay({"slice-001/014_owner-list.md": text})
        said = io.StringIO()
        code = plan.main([command, str(self.folder)], said)
        return code, said.getvalue()

    def refused(self, text, *words):
        code, said = self.go("draw", text)
        self.assertEqual(code, 1, said)
        for each in words:
            self.assertIn(each, said)
        self.assertFalse((self.folder / "014_plan.md").exists())

    def changed(self, old, new, text=LIST):
        assert old in text, old
        return text.replace(old, new)

    def plan(self):
        return (self.folder / "014_plan.md").read_text(encoding="utf-8")


class Readiness(Slice):
    def test_a_plan_readiness_has_not_drawn_is_not_gathered(self):
        (self.folder / "013_ready.md").unlink()
        for command in ("next", "draw"):
            code, said = self.go(command)
            self.assertEqual(code, 1)
            self.assertIn("First: readiness: written 13 of 13", said)
        self.assertFalse((self.folder / "014_plan.md").exists())

    def test_a_plan_with_something_going_back_is_not_gathered(self):
        self.hold("draw", fixture.READY + "\n## Goes back\n- design: B1 and A1 name the reference differently.\n")
        code, said = self.go()
        self.assertEqual(code, 1)
        self.assertIn("First: readiness: drawn, 1 back", said)

    def test_a_readiness_changed_after_its_drawing_comes_first(self):
        self.go()
        self.lay({"slice-001/013_readiness.md": fixture.READY + "\n"})
        self.assertEqual(self.go("state", None)[1].strip(), "stale: readiness comes first (stale: a drawing of an earlier stage, or the readiness, changed after it was drawn)")


class Next(Slice):
    def test_before_anything_is_written_what_is_left_open_is_listed_and_the_story_is_asked_for(self):
        code, said = self.go("next", None)
        self.assertEqual(code, 0)
        self.assertIn("The plan of Slice 1: Renew a season ticket and pay for it.", said)
        self.assertIn("The story is not written yet. It is taken from these, quoted, and from no other:\n- slice: 004_slice.md\n", said)
        self.assertIn("0 of 1 things the plan leaves open say what happens if they are left; 1 are left.\n- L1: an open fact, left open: T1 (No reply)", said)
        self.assertRegex(said, r"\d+ criteria are drawn into the plan by the command, as written")

    def test_what_asks_nothing_of_the_owner_is_a_note_and_no_block(self):
        read_ = plan.load(self.folder)
        self.assertEqual([name for name, _text in plan.left_open(read_)], ["L1"])
        self.assertEqual(len(plan.notes(read_)), 3)
        self.assertTrue(all(line.startswith("a pick nothing earlier speaks of") for line in plan.notes(read_)))

    def test_what_is_written_is_counted(self):
        code, said = self.go("next")
        self.assertIn("1 of 1 things the plan leaves open say what happens if they are left; 0 are left.", said)
        self.assertNotIn("Not holding", said)
        self.assertNotIn("The story is not written yet", said)

    def test_what_the_design_leans_on_and_does_not_know_is_left_open_too(self):
        designed = self.folder / "010_designed.md"
        text = designed.read_text(encoding="utf-8")
        assert "## Leaned on and not known\n\nNothing." in text, text
        read_ = plan.load(self.folder)
        read_["designed"] = text.replace("## Leaned on and not known\n\nNothing.", "## Leaned on and not known\n\n- B1: whether a refund can be repeated. Either way: the office refunds once.")
        self.assertEqual(plan.left_open(read_)[-1], ("L2", "leaned on by the design and not known: B1: whether a refund can be repeated. Either way: the office refunds once."))

    def test_what_an_answer_counts_on_and_the_stack_has_not_picked_is_left_open_too(self):
        # The owner's own plan, 2026-12-03: a hosting service decided on, none compared against the free limit, nothing said left.
        read_ = plan.load(self.folder)
        before = plan.left_open(read_)
        read_["stacked"] += ("\n## Not picked\n\n- hosting: the user chose a hosting service (A27); no candidate is read and none is held against the free limit.\n"
                             "- the clock (B8): not forced; set by the test.\n")
        after = plan.left_open(read_)
        self.assertEqual(len(after), len(before) + 1)
        self.assertEqual(after[-1][1], "counted on by an answer and not picked: hosting: the user chose a hosting service (A27); no candidate is read and none is held "
                                       "against the free limit.")


    def test_what_is_set_up_outside_is_shown_to_the_owner_before_they_merge(self):
        # Met on the owner's build: an account of theirs the first step needed, seen first when the build began.
        read_ = plan.load(self.folder)
        self.assertIn("## Yours to set up before the build\n\n- PayRight: a test account and its test key; by: owner; on: the owner's machine; sites: none; "
                      "first needed: step 1", plan.drawing(read_)[0])
        read_["stacked"] = read_["stacked"].split("\n## Set up outside", 1)[0]       # a stack drawn before 0.1.34
        self.assertNotIn("## Yours to set up before the build", plan.drawing(read_)[0])

    def test_what_the_build_makes_in_the_owners_accounts_is_shown_to_them_before_they_merge_in_a_few_lines(self):
        # Decision 162: asked once at the build, by name; seen first here, under what is theirs.
        read_ = plan.load(self.folder)
        read_["stacked"] = re.sub(r"\n## Ground\n.*?(?=\n## )", "", read_["stacked"], flags=re.S)      # the fixture's own, of nothing made
        ground = ("\n## Ground\n\nService: Cloudhost, where the product runs\nMakes: an app; a database\nName: kd-play (each thing named kd-play-<what>)\n"
                  "Costs: 7.50 dollars a month (F18)\nRemove: cloudhost apps destroy kd-play-web kd-play-db --yes\nFree: cloudhost apps list\n"
                  "Goes up: before the merge\nGuard: a spending cap of 10 dollars a month on the account\n")
        read_["stacked"] = read_["stacked"].replace("\n## For the owner, by harm", ground + "\n## For the owner, by harm")
        drawn = plan.drawing(read_)[0]
        mine = drawn[drawn.index("## Yours to set up before the build"):drawn.index("## Left open")]
        self.assertIn("- In your account at Cloudhost, made by the build once you say yes to it by name, all of it asked once: an app and a database, each named "
                      "kd-play; up to 7.50 dollars a month (F18); first, the guard: a spending cap of 10 dollars a month on the account; all of it removed with "
                      "`cloudhost apps destroy kd-play-web kd-play-db --yes`. The product goes up there before the merge, and the build tries it at its address.\n", mine)
        read_["stacked"] = read_["stacked"].replace(ground, "\n## Ground\n\nNone: it runs on the office's own machine\n")
        self.assertIn("- Nothing is made in an account of yours: it runs on the office's own machine.\n", plan.drawing(read_)[0])
        read_["stacked"] = read_["stacked"].replace("\n## Ground\n\nNone: it runs on the office's own machine\n", "")
        self.assertNotIn("account of yours", plan.drawing(read_)[0], "a stack drawn before the ground was asked: nothing said of it")

    def test_a_proof_of_the_stack_drawn_under_an_older_plugin_is_not_said(self):
        # 2026-12-26: the stack's proof before the plan's pull request was taken out; a slice planned with it keeps its drawing, which no plan names.
        (self.folder / "014_proven.md").write_text("# The stack proven: Slice 1\n\n<!-- drawn from: 1; proven: yes -->\n\nDrawn by the build's script.\n\n"
                                                   "The stack was proven in the build's worktree on 2026-12-21: install, checks, tests.\n", encoding="utf-8")
        drawn = plan.drawing(plan.load(self.folder))[0]
        self.assertNotIn("The stack proven", drawn)
        self.assertNotIn("proven", drawn)

class Refused(Slice):
    def test_a_story_says_who_what_and_why(self):
        self.refused(self.changed("Who: A subscriber who holds a season ticket\n", ""), "`## Story` says `Who:` (who is better off)")
        self.refused(self.changed("So that: the office does not take the renewal by telephone\n", ""), "`## Story` says `So that:` (why it matters to them)")

    def test_a_story_is_not_a_list_of_tasks(self):
        self.refused(self.changed("renew it and pay by card", "renew it " + "and then do one more thing " * 12), "`Can:` is ", "a story says who, what and why in a sentence each")

    def test_a_story_is_taken_from_words_that_are_there(self):
        self.refused(self.changed('From: slice "when she renews it and pays by card"\n', ""), "`## Story` gives the words it is taken from")
        self.refused(self.changed("when she renews it and pays by card", "when she exports every renewal to a sheet"), '"when she exports every renewal to a sheet" is not in the slice as written')
        self.refused(self.changed('From: slice "', 'From: the design "'), "`From:` begins with the document the words are in (slice, requirements, problem)")
        self.refused(self.changed('"when she renews it and pays by card"', "she renews and pays"), "`From: slice` gives its own words, in quotes")

    def test_quotation_marks_of_either_kind_are_read(self):
        code, said = self.go("draw", self.changed('"when she renews it and pays by card"', "“when she renews it and pays by card”"))
        self.assertEqual(code, 0, said)

    def test_the_requirements_may_be_quoted(self):
        self.lay({"002_requirements.md": fixture.LIMITS})
        self.hold()
        code, said = self.go("draw", LIST + "")
        self.assertEqual(code, 0, said)
        code, said = self.go("draw", self.changed('From: slice "when she renews it and pays by card"', 'From: requirements "A subscriber renews."'))
        self.assertEqual(code, 0, said)

    def test_each_thing_left_open_says_what_happens_if_it_is_left(self):
        self.refused(STORY, "1 things left open do not say what happens if they are left (L1)")
        self.refused(self.changed("Left: a subscriber whose payment got no reply sees \"not yet known\" until the office asks again; nothing tells the office to.\n", ""),
                     "L1 (line 9): `Left:` says what happens if it stays as it is")
        self.refused(self.changed("Harm: medium", "Harm: some"), "L1 (line 9): `Harm:` is one of high, medium, low")

    def test_what_happens_is_not_the_thing_said_again(self):
        self.refused(self.changed("Left: a subscriber whose payment got no reply sees \"not yet known\" until the office asks again; nothing tells the office to.",
                                  "Left: a renewal whose request got no reply is shown as not yet known"), "`Left:` says what happens if it stays as it is, not the thing again")

    def test_a_block_for_nothing_left_open_and_a_name_used_twice(self):
        self.refused(LIST + L1.replace("## L1", "## L7"), "L7 (line 13): nothing left open has that name (L1)")
        self.refused(LIST + L1, "L1 (line 13): this name is used twice")


class Drawn(Slice):
    def test_the_drawing_is_the_text_of_the_pull_request(self):
        code, said = self.go()
        self.assertEqual(code, 0, said)
        self.assertIn("014_plan.md: the plan of Slice 1: Renew a season ticket and pay for it: ", said)
        self.assertIn("1 things left open, 0 of high harm and 0 of low", said)
        self.assertIn("its pull request is opened from this drawing by the open command, never by hand", said)
        text = self.plan()
        self.assertTrue(text.startswith("# Plan: Slice 1: Renew a season ticket and pay for it\n\n<!-- drawn from: "), text[:120])
        self.assertRegex(text, r"<!-- drawn from: \d+; left: 1 -->")
        self.assertIn("**A subscriber who holds a season ticket** can renew it and pay by card, and see that the renewal is recorded, so that the office does not take the "
                      "renewal by telephone.", text)
        self.assertIn("This pull request is merged by the planning session once its checks have passed, and the build starts from it.", text)
        self.assertIn("## Left open, by harm (1)\n\n- **medium** (L1): a subscriber whose payment got no reply sees", text)
        self.assertIn("- a pick of the stack: language: Python", text)
        self.assertIn("## For the build to know\n\n- a pick nothing earlier speaks of: P1", text)
        self.assertIn("- **renew-and-pay / 1**: Given Ada Reyes holds a season ticket", text)

    def test_a_merged_plan_names_no_criterion_as_built(self):
        # The tracker reads `Completes:` on a merged pull request as criteria built (startup/tracker.sh): a plan builds none.
        self.go()
        self.assertNotRegex(self.plan(), r"(?m)^\s*Completes:")

    def test_what_is_left_open_is_drawn_gravest_first(self):
        lines = ["an open fact, left open: T1 (No reply): asked for again.", "a version no page says: P3 (uv not read)", "skipped at the user's word: security"]
        with mock.patch.object(plan, "known", return_value=lines):
            code, said = self.go("draw", STORY + "\n## L1\nLeft: the office asks twice.\nHarm: low\n\n## L2\nLeft: an install may take another version.\nHarm: medium\n"
                                 "\n## L3\nLeft: nobody looked at the slice as someone who means harm would.\nHarm: high\n")
        self.assertEqual(code, 0, said)
        self.assertIn("3 things left open, 1 of high harm and 1 of low", said)
        text = self.plan()
        self.assertLess(text.index("- **high** (L3): skipped at the user's word: security"), text.index("- **medium** (L2): an install may take another version."))
        # What is of low harm is one line of names: a real plan leaves twenty or more things open, and the owner reads what could hurt someone.
        self.assertLess(text.index("- **medium** (L2): an install may take another version."), text.index("- **low** (1): L1: each with what happens if it is left, in `014_owner-list.md`"))
        self.assertNotIn("the office asks twice", text)

    def test_the_state_follows_the_list_and_the_drawing(self):
        self.assertEqual(self.go("state", None)[1].strip(), "none")
        self.assertEqual(self.go("state", STORY)[1].strip(), "written 0 of 1")
        self.go()
        self.assertEqual(self.go("state", None)[1].strip(), "drawn, 1 left open")
        self.assertEqual(self.go("state", LIST + "\n")[1].strip(), "stale: readiness, or the list, changed after it was drawn")

    def test_a_folder_that_cannot_be_written_is_said_and_nothing_is_written_by_hand(self):
        self.lay({"slice-001/014_owner-list.md": LIST})
        with mock.patch.object(pathlib.Path, "write_text", side_effect=OSError(30, "Read-only file system")):
            code, said = self.go("draw", None)
        self.assertEqual(code, 0)
        self.assertIn("drawn, and not written (", said)
        self.assertIn("do not write it by hand, and open no pull request", said)

    def test_the_criteria_the_answers_add_are_a_count_and_the_slices_own_are_in_full(self):
        self.go()
        self.assertRegex(self.plan(), r"- and \d+ from the answers, each under the criterion it belongs to: `008_answered.md`")
        self.assertIn("- **renew-and-pay / 1**", self.plan())

    def test_the_plan_says_its_true_size_after_what_is_built_and_a_plan_over_a_slices_size_is_said_to_be_split_once(self):
        # The owner's word for 0.1.30, met in their build on 0.1.27: a slice of 6 criteria grew to 87 rows, and nothing said its size before.
        code, said = self.go()
        own, added = plan.criteria(plan.load(self.folder))
        parts = len(plan.parts(plan.load(self.folder)))
        self.assertRegex(self.plan(), rf"## What is built\n\n(?:.+\n)*?\nSize: {len(own)} criteria of the slice, {len(added)} rows the answers add, {parts} parts of the design\.\n")
        self.assertNotIn("a split", said)
        with mock.patch.object(plan, "SPLIT_AT", len(own) + len(added) - 1):
            code, said = self.go()
        self.assertIn(f"larger than a slice is meant to be ({len(own) + len(added)} rows, over {len(own) + len(added) - 1}): propose once, to the owner, a split "
                      "into a first slice and what follows; the choice is theirs", said)
        skill = (pathlib.Path(plan.__file__).resolve().parent.parent / "steps" / "14-plan" / "eval" / "plan-skill.md").read_text(encoding="utf-8")
        self.assertIn("plan is larger than a slice, propose once, to the user, a split", " ".join(skill.split()), "the stage's text acts on the line")

    def test_what_the_answers_placed_for_later_is_counted_by_slice_beside_the_size(self):
        # The owner's word for 0.1.31: a slice gets the facts and requirements it needs now; the plan says what was placed for later.
        answered = ("# Answered\n\n## Placed for later, by slice\n\n- slice 2: devices: A2: A second device (usable without it: one device.)\n"
                    "- slice 2: devices: A6: A lost device (usable without it: none lost yet.)\n- a new slice: A3: A leaked key (usable without it: by hand.)\n\n## Goes back\n")
        self.assertEqual(plan.placed(answered), {"slice 2: devices": 2, "a new slice": 1})
        with mock.patch.object(plan, "placed", return_value={"slice 2: devices": 2, "a new slice": 1}):
            self.go()
        self.assertRegex(self.plan(), r"\nSize: .*\. Placed for later: 3 \(slice 2: devices 2, a new slice 1\)\.\n")

    def test_what_is_kept_in_mind_is_counted_beside_the_size_and_what_a_review_once_moved_to_core_is_not(self):
        # The owner's design for 0.1.35: the plan says its criteria, what is kept in mind and what is placed for later. The answers' second reviewer
        # is gone; a drawing of the answers made while it stood still says what it moved, and the plan counts nothing of it.
        answered = ("# Answered\n\n## Kept in mind\n\n- records-seen: A4: Encrypted: Her records are encrypted.\n- records-seen: A6: Slow: She is told to wait.\n\n"
                    "Moved to core by the review: 1 (A7).\n\n## Goes back\n")
        self.assertEqual(plan.minded(answered), 2)
        with mock.patch.object(plan, "minded", return_value=2):
            self.go()
        self.assertRegex(self.plan(), r"\nSize: .*\. Kept in mind: 2\.\n")
        self.assertNotIn("moved to core", self.plan())

    def test_the_plan_says_which_document_wins_and_that_what_is_decided_or_chosen_is_the_owners_to_overturn(self):
        code, said = self.go()
        self.assertEqual(code, 0, said)
        text = self.plan()
        self.assertIn("## Which document wins\n\nWhere two documents of this plan disagree, this order holds: a decision the owner made; a criterion; "
                      "the approved screens, for what a person sees; the design; the stack.\n\nWhat the owner decided is not reopened by whoever builds it. "
                      "What was chosen without asking may be overturned by the owner alone.\n\n## Decided by the owner\n", text)
        self.assertIn("\n## Chosen without asking; the owner can overturn any of these\n", text)
        shared = " ".join((pathlib.Path(plan.__file__).resolve().parent.parent / "shared" / "how-a-question-is-handled.md").read_text(encoding="utf-8").split())
        self.assertIn("this order holds: a decision the owner made; a criterion; the approved screens, for what a person sees; the design; the stack.", shared,
                      "the plan's order is the shared page's")

    def test_a_plan_drawn_before_it_said_which_document_wins_still_counts_as_drawn(self):
        self.go()
        path = self.folder / "014_plan.md"
        older = path.read_text(encoding="utf-8")
        older = older[:older.index("## Which document wins")] + older[older.index("## Decided by the owner"):]
        path.write_text(older, encoding="utf-8", newline="\n")
        self.assertTrue(plan.state(str(self.folder)).startswith("drawn, "), plan.state(str(self.folder)))

    def test_a_plan_drawn_already_is_not_written_again(self):
        self.go()
        with mock.patch.object(pathlib.Path, "write_text", side_effect=OSError(30, "Read-only file system")):
            code, said = self.go("draw", None)
        self.assertEqual(code, 0)
        self.assertIn("014_plan.md: as it stands: the plan of ", said)
        self.assertNotIn("not written", said)


class Skipped(Slice):
    def test_no_pull_request_at_the_users_word_is_drawn_and_said(self):
        code, said = self.go("draw", 'Skipped at the user\'s word, 2026-11-29: "no pull request for a plan, just build it"\n\n' + STORY)
        self.assertEqual(code, 0, said)
        self.assertIn("no pull request, at the user's word", said)
        text = self.plan()
        self.assertRegex(text, r"<!-- drawn from: \d+; left: 1; no pull request -->")
        self.assertIn('Skipped at the user\'s word, 2026-11-29: "no pull request for a plan, just build it"', text)
        self.assertIn("- **not said** (L1): an open fact, left open: T1", text)

    def test_a_readiness_that_was_skipped_is_said_first_and_what_it_found_is_left_open(self):
        self.hold("draw", 'Skipped at the user\'s word, 2026-11-29: "skip it"\n')
        code, said = self.go("next", None)
        self.assertEqual(code, 0, said)
        self.assertIn("Readiness was skipped at the user's word", said)
        code, said = self.go("draw", LIST)
        self.assertEqual(code, 0, said)
        self.assertIn("**Readiness was skipped at the user's word: nobody has read this plan as a whole.**", self.plan())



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
                    self.assertEqual(plan.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
