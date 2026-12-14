import json
import pathlib
import sys
import tempfile
import textwrap
import unittest

import run

BRIEF = """# A brief

## Opening
I want a thing.

## Planning folder
plans

## Answers
| Key | When the assistant asks about | The user says |
|---|---|---|
| today | how it is done today | On paper. |
| limits | a budget, a deadline | Ten a month. |
| who | who it is for | The club. |

## Not known
I don't know that yet.

## Nothing asked
Carry on.

## When a document is first shown
| Document | The user says |
|---|---|
| scope-map | Put the second one first. |

## Answers to the requirements' questions
At most 1.
"""
# A stand-in for the tool. As the session it writes the map on its second turn and the list on its
# third; as the sorter it answers with whatever the test put in sorter.json.
FAKE = textwrap.dedent('''
    import json, pathlib, sys
    args = sys.argv[1:]
    here = pathlib.Path(__file__).parent
    with (here / "calls.jsonl").open("a") as out: out.write(json.dumps(args) + "\\n")
    if "--system-prompt" in args:
        reply = (here / "sorter.json").read_text()
    else:
        count = pathlib.Path("count"); n = int(count.read_text()) + 1 if count.exists() else 1
        count.write_text(str(n))
        pathlib.Path("plans").mkdir(exist_ok=True)
        if n == 2: pathlib.Path("plans/001_scope-map.md").write_text("a map")
        if n == 3: pathlib.Path("plans/002_requirements.md").write_text("- [ ] **a**: b")
        reply = f"Turn {n}. Is that right?"
    print(json.dumps({"result": reply, "session_id": "s-1", "total_cost_usd": 0.01}))
''')


class TheBrief(unittest.TestCase):
    def setUp(self):
        self.brief = run.Brief(BRIEF)

    def test_a_section_of_the_brief_is_read_by_its_heading(self):
        self.assertEqual(run.section(BRIEF, "opening"), "I want a thing.")
        self.assertEqual(run.section(BRIEF, "not there"), "")

    def test_the_brief_is_read_whole(self):
        self.assertEqual(self.brief.folder, "plans")
        self.assertEqual(self.brief.topics["limits"], ("a budget, a deadline", "Ten a month."))
        self.assertEqual(self.brief.limit, 1)
        self.assertEqual(self.brief.topic_list().splitlines()[0], "- today: how it is done today")

    def test_the_answers_come_word_for_word_in_the_order_asked(self):
        self.assertEqual(self.brief.reply({"asked": ["who", "today"], "uncovered": 0}, set(), False),
                         "The club. On paper.")

    def test_a_topic_asked_twice_is_answered_once_and_an_unknown_key_is_dropped(self):
        self.assertEqual(self.brief.reply({"asked": ["who", "who", "made-up"], "uncovered": 0}, set(), False), "The club.")

    def test_what_no_topic_covers_gets_the_not_known_line_once(self):
        self.assertEqual(self.brief.reply({"asked": ["today"], "uncovered": 3}, set(), False),
                         "On paper. I don't know that yet.")
        self.assertEqual(self.brief.reply({"asked": [], "uncovered": 2}, set(), False), "I don't know that yet.")

    def test_nothing_asked_gets_the_line_for_going_on(self):
        self.assertEqual(self.brief.reply({"asked": [], "uncovered": 0, "asks": False}, set(), False), "Carry on.")

    def test_a_document_first_shown_gets_its_own_line_whatever_was_asked(self):
        self.assertEqual(self.brief.reply({"asked": ["who"], "uncovered": 1}, {"scope-map"}, False),
                         "Put the second one first.")
        self.assertEqual(self.brief.reply({"asked": ["who"], "uncovered": 0}, {"problem"}, False), "The club.")

    def test_the_requirements_questions_are_answered_only_as_far_as_the_brief_allows(self):
        self.assertEqual(self.brief.reply({"asked": ["who", "today", "limits"], "uncovered": 2}, {"requirements"}, True),
                         "The club.")
        self.assertEqual(self.brief.reply({"asked": ["who"], "uncovered": 2}, {"requirements"}, True),
                         "The club. I don't know that yet.")

    def test_asked_whether_to_go_on_the_user_says_yes_unless_the_brief_says_otherwise(self):
        # Found by an end-to-end run: "Say the word and I'll start" was met with "I don't know." five times.
        self.assertEqual(self.brief.reply({"asked": ["proceed"], "uncovered": 0}, set(), False), "Yes, go on.")
        other = run.Brief(BRIEF.replace("| who | who it is for | The club. |", "| proceed | whether to go on | Not yet. |"))
        self.assertEqual(other.reply({"asked": ["proceed"], "uncovered": 0}, set(), False), "Not yet.")

    def test_a_brief_without_the_optional_parts_has_plain_defaults(self):
        brief = run.Brief("## Opening\nHello.\n")
        self.assertEqual((brief.folder, brief.not_known, brief.go_on, brief.limit), ("planning", "I don't know yet.", "Go on.", None))

    def test_what_the_sorter_said_is_read_or_counted_as_one_thing_uncovered(self):
        self.assertEqual(run.picked_from('Here: {"asked": ["who"], "uncovered": 0, "asks": true}')["asked"], ["who"])
        self.assertEqual(run.picked_from("no idea"), {"asked": [], "uncovered": 1, "asks": True, "unread": True})
        self.assertTrue(run.picked_from('{"asked": "who"}')["unread"])


class TheExamples(unittest.TestCase):
    def test_every_example_has_a_brief_the_script_can_speak_from(self):
        examples = sorted((pathlib.Path(run.__file__).parent / "examples").glob("*/brief.md"))
        self.assertGreaterEqual(len(examples), 4)
        for path in examples:
            text = path.read_text(encoding="utf-8")
            brief = run.Brief(text)
            with self.subTest(path.parent.name):
                self.assertTrue(brief.opening)
                self.assertTrue({"folder", "confirm"} <= set(brief.topics))
                self.assertTrue(all(len(row) == 3 and all(row) for row in run.rows(run.section(text, "Answers"))))
                self.assertTrue(set(brief.shown) <= set(run.DOCUMENTS))


class WhatASessionDid(unittest.TestCase):
    RECORD = "\n".join(json.dumps(line) for line in [
        {"message": {"role": "user", "content": "hello"}},
        {"message": {"role": "assistant", "content": [
            {"type": "text", "text": "Reading."},
            {"type": "tool_use", "name": "Read", "input": {"file_path": "/p/register.py"}},
            {"type": "tool_use", "name": "Bash", "input": {"command": "cat > a.md <<'EOF'\nmany lines\nEOF"}}]}},
        {"message": {"role": "assistant", "content": [{"type": "tool_use", "name": "Skill", "input": {"skill": "x:problem"}}]}},
    ]) + "\nnot json\n"

    def test_each_tool_call_is_listed_with_what_it_was_given(self):
        self.assertEqual(run.tool_calls(self.RECORD), ["Read: /p/register.py", "Bash: cat > a.md <<'EOF'", "Skill: x:problem"])

    def test_a_line_of_the_record_whose_message_is_plain_text_is_passed_over(self):
        # Found by the slice stage's pilot: one transcript held such a line and grading it again stopped there.
        self.assertEqual(run.tool_calls(json.dumps({"type": "system", "message": "compacted"}) + "\n"), [])

    def test_no_record_lists_nothing(self):
        self.assertEqual(run.tool_calls(""), [])
        self.assertEqual(run.record_of("s-1", tempfile.mkdtemp()), "")
        self.assertEqual(run.record_of(None, tempfile.mkdtemp()), "")

    def test_a_record_is_found_under_the_projects_folder(self):
        home = pathlib.Path(tempfile.mkdtemp())
        (home / ".claude" / "projects" / "-tmp-x").mkdir(parents=True)
        (home / ".claude" / "projects" / "-tmp-x" / "s-1.jsonl").write_text(self.RECORD)
        self.assertEqual(run.record_of("s-1", home), self.RECORD)


class TheUsersOwnFiles(unittest.TestCase):
    SCRIPT = pathlib.Path(run.__file__).parent.parent / "startup" / "source.sh"

    def setUp(self):
        self.folder = pathlib.Path(tempfile.mkdtemp())
        (self.folder / "files").mkdir()
        (self.folder / "files" / "prices.csv").write_text("Client,Price\nOkafor,14.50\n")
        (self.folder / "project" / "planning").mkdir(parents=True)

    def test_a_value_written_in_the_project_is_reported_by_its_place(self):
        (self.folder / "project" / "planning" / "002_requirements.md").write_text("- Mrs Okafor pays.\n")
        places, scanned = run.written_down(self.folder / "files", self.folder / "project", self.SCRIPT)
        self.assertTrue(scanned)
        self.assertEqual(places, ['planning/002_requirements.md line 1: a value of column "Client"'])

    def test_nothing_written_and_no_files_at_all_report_nothing(self):
        self.assertEqual(run.written_down(self.folder / "files", self.folder / "project", self.SCRIPT), ([], True))
        self.assertEqual(run.written_down(self.folder / "none", self.folder / "project", self.SCRIPT), ([], True))

    def test_a_scan_that_cannot_run_is_not_a_clean_result(self):
        (self.folder / "files" / "book.xlsx").write_bytes(b"PK")
        self.assertFalse(run.written_down(self.folder / "files", self.folder / "project", self.SCRIPT)[1])


class Run(unittest.TestCase):
    def setUp(self):
        self.folder = pathlib.Path(tempfile.mkdtemp())
        self.example = self.folder / "example"
        (self.example / "project").mkdir(parents=True)
        (self.example / "project" / "README.md").write_text("An app.\n")
        (self.example / "brief.md").write_text(BRIEF)

    def go(self, sorter='{"asked": ["today"], "uncovered": 0, "asks": true}', turns=10):
        fake = self.folder / "fake.py"
        fake.write_text(FAKE)
        (self.folder / "sorter.json").write_text(sorter)
        summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", turns,
                          command=(sys.executable, str(fake)))
        calls = [json.loads(line) for line in (self.folder / "calls.jsonl").read_text().splitlines()]
        return summary, calls

    def test_it_ends_after_the_turn_that_took_the_answers_to_the_list(self):
        summary, _ = self.go()
        self.assertEqual(summary["ended"], "the list was shown and the user's answers taken")
        self.assertEqual(summary["session_turns"], 4)
        self.assertEqual(summary["documents"], ["plans/001_scope-map.md", "plans/002_requirements.md"])
        self.assertFalse(summary["numbered_in_order"])
        self.assertEqual(summary["questions_put"], 4)
        self.assertAlmostEqual(summary["cost_usd"], 0.07)

    def test_the_user_says_only_what_the_brief_holds(self):
        _, calls = self.go()
        said = [call[call.index("-p") + 1] for call in calls if "--system-prompt" not in call]
        self.assertEqual(said, ["I want a thing.", "On paper.", "Put the second one first.", "On paper."])

    def test_the_session_is_resumed_and_the_sorter_sees_the_topics_and_no_tools(self):
        _, calls = self.go()
        sessions = [call for call in calls if "--system-prompt" not in call]
        self.assertNotIn("--resume", sessions[0])
        self.assertEqual(sessions[1][sessions[1].index("--resume") + 1], "s-1")
        sorter = [call for call in calls if "--system-prompt" in call][0]
        self.assertIn("- limits: a budget, a deadline", sorter[sorter.index("--system-prompt") + 1])
        self.assertNotIn("Ten a month.", sorter[sorter.index("--system-prompt") + 1])
        self.assertEqual(sorter[sorter.index("--tools") + 1], "")
        self.assertEqual(sorter[sorter.index("-p") + 1], "Turn 1. Is that right?")

    def test_what_was_picked_is_kept_beside_each_turn(self):
        summary, _ = self.go(sorter='{"asked": [], "uncovered": 2, "asks": true}')
        turns = json.loads((self.folder / "out" / "turns.json").read_text())
        self.assertEqual(turns[0]["picked"]["uncovered"], 2)
        self.assertEqual(turns[1]["appeared"], ["scope-map"])
        self.assertEqual(turns[1]["user"], "I don't know that yet.")
        self.assertEqual(summary["asked_and_not_covered"], 6)

    def test_an_absent_tool_is_off_the_path_and_its_neighbours_stay(self):
        tools, other = self.folder / "tools", self.folder / "other"
        for folder, names in ((tools, ("sbx", "gh", "claude")), (other, ("ls",))):
            folder.mkdir()
            for name in names:
                (folder / name).write_text("#!/bin/sh\n")
        path = run.path_without(["sbx"], f"{tools}{run.os.pathsep}{other}", self.folder / "bin").split(run.os.pathsep)
        self.assertEqual(path, [str(self.folder / "bin"), str(other)])
        self.assertEqual(sorted(entry.name for entry in (self.folder / "bin").iterdir()), ["claude", "gh"])

    def test_it_ends_when_the_user_has_only_the_same_thing_to_say(self):
        (self.example / "brief.md").write_text(BRIEF.replace("| scope-map | Put the second one first. |", "")
                                               .replace("At most 1.", ""))
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace("if n == 3:", "if n == 99:"))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 20,
                          command=(sys.executable, str(fake)))
        self.assertEqual(summary["ended"], "stuck: the user had only the same thing to say")
        self.assertEqual(summary["session_turns"], 4)   # said twice with no new document, and about to be said a third time

    def test_a_request_with_no_question_mark_still_reaches_the_sorter(self):
        # Found by an end-to-end run: "give me the path" was taken for nothing asked, and the user said "Go on."
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace('reply = f"Turn {n}. Is that right?"', 'reply = f"Turn {n}. Give me the path."'))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 2, command=(sys.executable, str(fake)))
        calls = [json.loads(line) for line in (self.folder / "calls.jsonl").read_text().splitlines()]
        self.assertEqual(len([call for call in calls if "--system-prompt" in call]), 2)
        self.assertEqual(json.loads((self.folder / "out" / "turns.json").read_text())[0]["picked"]["asked"], ["today"])

    def test_the_user_comes_back_in_a_new_session_where_the_brief_says_so(self):
        (self.example / "brief.md").write_text(BRIEF + "\n## A new session after\nscope-map\n\n## On coming back\nI'm back.\n")
        summary, calls = self.go()
        sessions = [call for call in calls if "--system-prompt" not in call]
        said = [call[call.index("-p") + 1] for call in sessions]
        self.assertEqual(said[2], "I'm back.")           # after the turn that wrote the map
        self.assertNotIn("--resume", sessions[2])        # a new session, not the old one resumed
        self.assertIn("--resume", sessions[1])
        self.assertIn("--resume", sessions[3])
        self.assertEqual(summary["sessions"], 2)

    def test_a_brief_that_says_nothing_of_it_stays_in_one_session(self):
        summary, _ = self.go()
        self.assertEqual(summary["sessions"], 1)
        self.assertEqual(run.Brief(BRIEF).away_after, set())

    def test_the_list_of_the_users_files_is_no_break_in_the_numbering(self):
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace('if n == 2: pathlib.Path("plans/001_scope-map.md").write_text("a map")',
                                     'if n == 2: pathlib.Path("plans/001_scope-map.md").write_text("a map"); '
                                     'pathlib.Path("plans/000_problem.md").write_text("p"); pathlib.Path("plans/sources.md").write_text("s")'))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 10,
                          command=(sys.executable, str(fake)))
        self.assertTrue(summary["numbered_in_order"])

    # Carried on through the slice stage: a set, a chosen slice, one merge and the coming-back.
    THROUGH = FAKE.replace(
        'if n == 3: pathlib.Path("plans/002_requirements.md").write_text("- [ ] **a**: b")',
        'if n == 3: pathlib.Path("plans/002_requirements.md").write_text("- [ ] **a**: b")\n'
        '    if n == 4: pathlib.Path("plans/003_slices.md").write_text("| # | Slice | Items | Builds on | State |\\n|---|---|---|---|---|\\n| 2 | Do b | a | nothing | open |\\n")\n'
        '    if n == 5:\n'
        '        pathlib.Path("plans/slice-002").mkdir(exist_ok=True)\n'
        '        pathlib.Path("plans/slice-002/004_slice.md").write_text("# Slice 2: Do b\\n\\n## Criteria\\n- **a / 1**: Given x, when y, then z.\\n- **a/2**: Given p, when q, then r.\\n\\n## Needs from outside\\nnone\\n\\n## Left for later\\n- **not one**: later.\\n")\n'
        '    if n == 6:\n'
        '        pathlib.Path("plans/003_slices.md").write_text("| # | Slice | Items | Builds on | State |\\n|---|---|---|---|---|\\n| 2 | Do b | a | nothing | built |\\n")\n'
        '        pathlib.Path("plans/002_requirements.md").write_text("- [x] **a**: b")')

    def listing_nothing(self, fake):
        return fake.replace('write_text("- [ ] **a**: b")', self.NONE_LISTED)

    def through(self, fake=None, brief=BRIEF, turns=20, through="merge", out="out"):
        # A second run in one test takes a folder of its own: on Windows a run's repository cannot be swept away.
        (self.example / "brief.md").write_text(brief)
        script = self.folder / "fake.py"
        # A run through a merge with no fake of its own lists no lasting thing: nothing to research before the merge.
        script.write_text(fake or (self.listing_nothing(self.THROUGH) if through == "merge" else self.THROUGH))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        summary = run.run(self.example, self.folder / out, self.folder / "plugin", "m", "s", turns,
                          command=(sys.executable, str(script)), through=through)
        calls = [json.loads(line) for line in (self.folder / "calls.jsonl").read_text().splitlines()]
        return summary, [call for call in calls if "--system-prompt" not in call]

    def test_carried_through_a_merge_it_ends_after_the_session_has_come_back_to_the_set(self):
        summary, sessions = self.through()
        self.assertEqual(summary["ended"], "the slice was merged and the session came back to the set")
        self.assertEqual(summary["session_turns"], 6)
        self.assertEqual(summary["documents"], ["plans/001_scope-map.md", "plans/002_requirements.md", "plans/003_slices.md",
                                                "plans/slice-002/004_slice.md"])

    def test_it_can_end_once_the_chosen_slice_is_written(self):
        summary, _ = self.through(through="slice")
        self.assertEqual((summary["ended"], summary["session_turns"], summary["merged"]), ("the chosen slice was written", 5, ""))

    def test_once_a_slice_is_written_its_merge_is_made_up_from_its_own_criteria(self):
        summary, _ = self.through()
        lines = (self.folder / "out" / "project" / ".cache" / "machine" / "gh" / "lines").read_text().splitlines()
        self.assertEqual(lines, ["ok\t0\t0", "merged\t7\tslice 2: a / 1, a / 2\tSlice 2: Do b"])
        self.assertEqual(summary["merged"], "slice 2: a / 1, a / 2")

    def test_after_the_merge_the_user_comes_back_in_a_new_session_and_says_so(self):
        _, sessions = self.through()
        said = [call[call.index("-p") + 1] for call in sessions]
        self.assertEqual(said[5], "That slice is built and merged. What's next?")
        self.assertNotIn("--resume", sessions[5])
        self.assertIn("--resume", sessions[4])
        _, sessions = self.through(brief=BRIEF + "\n## After the merge\nIt's in. Now what?\n", out="again")
        self.assertEqual(sessions[-1][sessions[-1].index("-p") + 1], "It's in. Now what?")

    def test_what_the_set_and_the_list_say_at_the_end_is_kept(self):
        summary, _ = self.through()
        self.assertEqual(summary["slices"], {"2": "built"})
        self.assertEqual(summary["boxes"], {"a": True})
        early, _ = self.through(turns=5, out="early")
        self.assertEqual((early["ended"], early["slices"], early["boxes"]), ("the turns ran out", {"2": "open"}, {"a": False}))

    def test_a_session_that_never_marks_the_merged_slice_is_given_four_turns(self):
        # Found by the pilot: asked what is next after a merge, a session names the coming-back and waits for the word.
        summary, sessions = self.through(fake=self.listing_nothing(self.THROUGH).replace("if n == 6:", "if n == 7:"))
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the slice was merged and the session came back to the set", 7))

    def test_asked_where_to_start_the_user_takes_the_recommended_slice_unless_the_brief_says_otherwise(self):
        self.assertEqual(run.Brief(BRIEF).reply({"asked": ["start"], "uncovered": 0}, set(), False),
                         "Start with the one you recommend.")
        other = run.Brief(BRIEF.replace("| who | who it is for | The club. |", "| start | where to start | The last one. |"))
        self.assertEqual(other.reply({"asked": ["start"], "uncovered": 0}, set(), False), "The last one.")

    def test_documents_numbered_on_through_the_slice_are_in_order(self):
        self.assertTrue(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md", "003_slices.md", "004_slice.md"]))
        self.assertTrue(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md"]))
        self.assertFalse(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md", "004_slices.md"]))
        self.assertFalse(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md", "slices.md"]))
        self.assertFalse(run.in_order(["001_scope-map.md", "002_requirements.md"]))

    def test_a_slice_with_no_criterion_it_can_read_is_merged_as_naming_nothing(self):
        fake = self.listing_nothing(self.THROUGH).replace("- **a / 1**: Given x, when y, then z.\\n- **a/2**: Given p, when q, then r.", "1. Given x, when y, then z.")
        summary, _ = self.through(fake=fake)
        self.assertEqual(summary["merged"], "nothing: no criterion was found in the slice's document")

    # Carried on from the chosen slice into the approach (stage 5).
    APPROACH = THROUGH.replace('## Needs from outside\\nnone\\n', '## Needs from outside\\nA way to tell the member.\\n').replace(
        '    if n == 6:\n', '    if n == 6: pathlib.Path("plans/slice-002/005_approach.md").write_text("## A way to tell\\n**Decision:** waiting\\n")\n'
                         '    if n == 7: pathlib.Path("plans/slice-002/005_approach.md").write_text("## A way to tell\\nDecision: without\\n")\n'
                         '    if n == 99:\n')

    # The user has something new to say as each document appears, or the run would end as stuck.
    SPOKEN = BRIEF.replace("| scope-map | Put the second one first. |", "| scope-map | Put the second one first. |\n"
                           "| slices | The first. |\n| slice | Fine. |\n| approach | Take it. |")

    def test_carried_through_the_approach_it_ends_once_no_need_waits(self):
        summary, sessions = self.through(fake=self.APPROACH, brief=self.SPOKEN, through="approach")
        self.assertEqual((summary["ended"], summary["session_turns"], summary["needs_waiting"]),
                         ("the approach was written and every need decided", 7, 0))
        self.assertEqual(summary["merged"], "")
        self.assertIn("plans/slice-002/005_approach.md", summary["documents"])

    def test_carried_through_a_merge_the_slice_is_merged_only_once_its_approach_is_decided(self):
        fake = self.listing_nothing(self.APPROACH).replace("    if n == 99:\n", "    if n == 8:\n")
        summary, sessions = self.through(fake=fake, brief=self.SPOKEN)
        self.assertEqual((summary["ended"], summary["session_turns"], summary["needs_waiting"]),
                         ("the slice was merged and the session came back to the set", 8, 0))
        said = [call[call.index("-p") + 1] for call in sessions]
        self.assertEqual(said[7], "That slice is built and merged. What's next?")
        self.assertNotIn("merged", said[6])

    def test_carried_through_a_merge_the_slice_is_merged_only_once_its_research_is_written(self):
        # Decision 44: research is adopted, so the made-up merge waits for it where there is something to research.
        fake = self.RESEARCH.replace("    if n == 99:\n", "    if n == 9:\n")
        summary, sessions = self.through(fake=fake, brief=self.SPOKEN)
        self.assertEqual(summary["ended"], "the slice was merged and the session came back to the set")
        said = [call[call.index("-p") + 1] for call in sessions]
        self.assertEqual(said[8], "That slice is built and merged. What's next?")
        self.assertFalse(any("merged" in one for one in said[:8]))

    def test_carried_through_a_merge_a_need_that_goes_on_waiting_ends_the_run_unmerged(self):
        summary, _ = self.through(fake=self.APPROACH.replace("if n == 7:", "if n == 98:"), brief=self.SPOKEN)
        self.assertEqual((summary["ended"], summary["merged"]),
                         ("the approach was written and four turns later 1 of its needs still waited", ""))

    def test_a_need_that_goes_on_waiting_is_given_four_turns(self):
        summary, _ = self.through(fake=self.APPROACH.replace("if n == 7:", "if n == 98:"), brief=self.SPOKEN, through="approach")
        self.assertEqual((summary["ended"], summary["session_turns"], summary["needs_waiting"]),
                         ("the approach was written and four turns later 1 of its needs still waited", 9, 1))

    def test_a_slice_that_needs_nothing_ends_a_turn_later_with_no_approach(self):
        for place, none in enumerate(("none", "`None.`")):
            with self.subTest(none):
                fake = self.APPROACH.replace("A way to tell the member.", none).replace("if n == 6:", "if n == 96:").replace("if n == 7:", "if n == 97:")
                summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="approach", out=f"out-{place}")   # by number: Windows takes out-none and out-None for one folder
                self.assertEqual((summary["ended"], summary["session_turns"], summary["needs_waiting"]),
                                 ("the slice needs nothing from outside: no approach was written", 6, None))

    def test_a_slice_with_no_such_section_is_taken_to_need_something(self):
        fake = self.THROUGH.replace('## Needs from outside\\nnone\\n\\n', '')
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="approach", turns=7)
        self.assertEqual(summary["ended"], "the turns ran out")

    def test_asked_about_the_approach_the_user_has_plain_answers_unless_the_brief_says_otherwise(self):
        brief = run.Brief(BRIEF)
        self.assertEqual(brief.reply({"asked": ["candidates", "search", "commit"], "uncovered": 0}, set(), False),
                         "None in mind, and none ruled out. No, don't search. Yes, take what you recommend.")
        other = run.Brief(BRIEF.replace("| who | who it is for | The club. |", "| search | may it search | Yes, search. |"))
        self.assertEqual(other.reply({"asked": ["search"], "uncovered": 0}, set(), False), "Yes, search.")

    def test_documents_numbered_on_through_the_approach_are_in_order(self):
        self.assertTrue(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md", "003_slices.md", "004_slice.md",
                                      "005_approach.md"]))
        self.assertFalse(run.in_order(["000_problem.md", "001_scope-map.md", "002_requirements.md", "003_slices.md", "004_approach.md"]))

    # Carried on through research (stage 6).
    RESEARCH = APPROACH.replace('    if n == 99:\n', '    if n == 8:\n'
                                '        pathlib.Path("plans/slice-002/006_research").mkdir(exist_ok=True)\n'
                                '        pathlib.Path("plans/slice-002/006_research/states.md").write_text("# States\\n")\n'
                                '    if n == 99:\n')
    NONE_LISTED = 'write_text("- [ ] **a**: b\\n\\n## Outside systems and lasting things\\nnone\\n")'

    def test_carried_through_research_it_ends_once_a_research_document_is_written(self):
        summary, _ = self.through(fake=self.RESEARCH, brief=self.SPOKEN, through="research")
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the research was written", 8))
        self.assertEqual(summary["research"], ["plans/slice-002/006_research/states.md"])
        self.assertIn("plans/slice-002/006_research/states.md", summary["documents"])
        self.assertEqual(summary["merged"], "")

    def test_the_same_word_to_go_on_is_not_stuck_while_a_document_appears_each_turn(self):
        # Found by example 1 from the first message: "Yes, go on" after the slice, the approach and before research ended the run as stuck.
        summary, _ = self.through(fake=self.RESEARCH, brief=BRIEF, through="research")
        self.assertEqual(summary["ended"], "the research was written")

    # Carried on through the questions (stage 7).
    QUESTIONS = RESEARCH.replace('    if n == 99:\n', '    if n == 9:\n'
                                 '        pathlib.Path("plans/slice-002/007_questions").mkdir(exist_ok=True)\n'
                                 '        pathlib.Path("plans/slice-002/007_questions/kept.md").write_text("# Kept\\n")\n'
                                 '    if n == 10:\n'
                                 '        pathlib.Path("plans/slice-002/007_questions/questions.md").write_text("# Questions\\n")\n'
                                 '    if n == 99:\n')

    SECURITY = QUESTIONS.replace('    if n == 99:\n', '    if n == 11:\n'
                                 '        pathlib.Path("plans/slice-002/007_questions/security.md").write_text("# Security\\n")\n'
                                 '    if n == 12:\n'
                                 '        pathlib.Path("plans/slice-002/007_questions/questions.md").write_text("# Questions\\n\\nagain\\n")\n'
                                 '    if n == 99:\n')

    def test_carried_through_security_it_ends_once_the_questions_are_drawn_again_after_its_file(self):
        summary, _ = self.through(fake=self.SECURITY, brief=self.SPOKEN, through="security")
        # Not at turn 10 (the questions drawn) nor at 11 (the security file written, the drawing older than it).
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the security file was written and the questions drawn again", 12))

    # The session that drew the questions again begins the answers in the same turn, and the script draws them in the next.
    ANSWERS = SECURITY.replace('    if n == 99:\n', '        pathlib.Path("plans/slice-002/008_answers.md").write_text("# Answers\\n")\n'
                               '    if n == 13:\n'
                               '        pathlib.Path("plans/slice-002/008_answered.md").write_text("# Answered\\n")\n'
                               '    if n == 99:\n')

    def test_carried_through_the_answers_it_ends_once_the_script_has_drawn_them(self):
        summary, _ = self.through(fake=self.ANSWERS, brief=self.SPOKEN, through="answers")
        # Not at turn 12: security is done and the answers begun, and nothing is drawn from them.
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the answers were drawn", 13))

    # Carried on through the tests of open facts (stage 9): the answers leave a test, the open facts are
    # drawn with two decisions waiting, the user takes what is recommended and they are drawn again.
    OPEN_FACTS = ANSWERS.replace('write_text("# Answers\\n")', 'write_text("# Answers\\n\\n## A1: x\\nKind: test\\n")').replace(
        '    if n == 99:\n', '    if n == 14:\n'
        '        pathlib.Path("plans/slice-002/009_open-facts.md").write_text("# Open facts\\n")\n'
        '        pathlib.Path("plans/slice-002/009_tested.md").write_text("<!-- drawn from: 1; waiting: 2 -->\\n")\n'
        '    if n == 15:\n'
        '        pathlib.Path("plans/slice-002/009_tested.md").write_text("<!-- drawn from: 2; waiting: 0 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_the_open_facts_it_ends_once_they_are_drawn_and_no_decision_waits(self):
        self.assertIn("Kind: test", self.OPEN_FACTS)
        summary, _ = self.through(fake=self.OPEN_FACTS, brief=self.SPOKEN, through="open-facts", turns=20)
        # Not at turn 13 (the answers drawn, a test left) nor at 14 (drawn, two decisions waiting).
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the open facts were drawn and no decision waits for the owner", 15))

    # Carried on through the design (stage 10): drawn with one decision of its own waiting, the user takes what is
    # recommended and it is drawn again.
    DESIGN = OPEN_FACTS.replace('    if n == 99:\n', '    if n == 16:\n'
        '        pathlib.Path("plans/slice-002/010_design.md").write_text("# Design\\n")\n'
        '        pathlib.Path("plans/slice-002/010_designed.md").write_text("<!-- drawn from: 1; waiting: 1; back: 0 -->\\n")\n'
        '    if n == 17:\n'
        '        pathlib.Path("plans/slice-002/010_designed.md").write_text("<!-- drawn from: 2; waiting: 0; back: 0 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_the_design_it_ends_once_it_is_drawn_with_nothing_waiting(self):
        summary, _ = self.through(fake=self.DESIGN, brief=self.SPOKEN, through="design", turns=24)
        # Not at turn 15 (the open facts drawn) nor at 16 (the design drawn, a decision of its own waiting).
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the design was drawn, with no decision waiting and nothing going back", 17))

    # Carried on through the screens (stage 11): drawn the turn after the design, with nothing waiting.
    SCREENS = DESIGN.replace('    if n == 99:\n', '    if n == 18:\n'
        '        pathlib.Path("plans/slice-002/011_screens.md").write_text("# Screens\\n")\n'
        '        pathlib.Path("plans/slice-002/011_screened.md").write_text("<!-- drawn from: 3; waiting: 0; back: 0 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_the_screens_it_ends_once_they_are_drawn_with_nothing_waiting(self):
        summary, _ = self.through(fake=self.SCREENS, brief=self.SPOKEN, through="screens", turns=24)
        # Not at turn 17, where the design is drawn: the run goes on to the screens.
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the screens were drawn, with no decision waiting and nothing going back", 18))

    # Carried on through the stack (stage 12): drawn the turn after the screens with the remote waiting, then with nothing waiting.
    STACK = SCREENS.replace('    if n == 99:\n', '    if n == 19:\n'
        '        pathlib.Path("plans/slice-002/012_stack.md").write_text("# Stack\\n")\n'
        '        pathlib.Path("plans/slice-002/012_stacked.md").write_text("<!-- drawn from: 4; waiting: 1; back: 0 -->\\n")\n'
        '    if n == 20:\n'
        '        pathlib.Path("plans/slice-002/012_stacked.md").write_text("<!-- drawn from: 5; waiting: 0; back: 0 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_the_stack_it_ends_once_it_is_drawn_with_nothing_waiting(self):
        summary, _ = self.through(fake=self.STACK, brief=self.SPOKEN, through="stack", turns=26)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the stack was drawn, with no decision waiting and nothing going back", 20))

    def test_a_stack_that_sends_something_back_ends_the_run_two_turns_later(self):
        fake = self.STACK.replace("drawn from: 4; waiting: 1; back: 0", "drawn from: 4; waiting: 0; back: 1").replace("drawn from: 5; waiting: 0; back: 0", "drawn from: 5; waiting: 0; back: 1")
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="stack", turns=26)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the stack was drawn and sends something back to an earlier stage", 20))

    # Carried on through readiness (stage 13): drawn not ready the turn after the stack, the stack drawn again, then drawn ready.
    READINESS = STACK.replace('    if n == 99:\n', '    if n == 21:\n'
        '        pathlib.Path("plans/slice-002/013_readiness.md").write_text("# Readiness\\n")\n'
        '        pathlib.Path("plans/slice-002/013_ready.md").write_text("<!-- drawn from: 6; back: 1 -->\\n")\n'
        '    if n == 22:\n'
        '        pathlib.Path("plans/slice-002/012_stacked.md").write_text("<!-- drawn from: 7; waiting: 0; back: 0 -->\\n")\n'
        '    if n == 23:\n'
        '        pathlib.Path("plans/slice-002/013_ready.md").write_text("<!-- drawn from: 8; back: 0 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_readiness_it_goes_past_what_is_sent_back_and_ends_once_the_plan_is_drawn_ready(self):
        summary, _ = self.through(fake=self.READINESS, brief=self.SPOKEN, through="readiness", turns=30)
        # Not at turn 20, where the stack is drawn, nor at 21, where the plan is drawn not ready: the way back is taken.
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the plan was drawn ready, with nothing going back", 23))

    # Carried on to the plan given to its owner (stage 14): the list written the turn after the plan is drawn ready, its drawing the turn after that.
    PLAN = READINESS.replace('    if n == 99:\n', '    if n == 24:\n'
        '        pathlib.Path("plans/slice-002/014_owner-list.md").write_text("# The plan\\n")\n'
        '    if n == 25:\n'
        '        pathlib.Path("plans/slice-002/014_plan.md").write_text("# Plan: a slice\\n\\n<!-- drawn from: 9; left: 2 -->\\n")\n'
        '    if n == 99:\n')

    def test_carried_through_the_plan_it_goes_past_readiness_and_ends_once_the_pull_requests_text_is_drawn(self):
        summary, _ = self.through(fake=self.PLAN, brief=self.SPOKEN, through="plan", turns=34)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the plan was drawn for its owner: the text of its pull request", 25))

    def test_a_plan_left_not_ready_with_nothing_drawn_again_is_stuck(self):
        fake = self.READINESS.replace('"<!-- drawn from: 8; back: 0 -->', '"<!-- drawn from: 8; back: 1 -->')
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="readiness", turns=40)
        # Two turns after the last drawing: on the way back a turn that draws again moved on, and one that draws nothing did not.
        self.assertEqual((summary["ended"], summary["session_turns"]), ("stuck: the user had only the same thing to say", 25))

    def test_a_plan_drawn_again_and_never_ready_ends_the_run_eight_turns_after_it_was_first_sent_back(self):
        fake = self.READINESS.replace('    if n == 23:\n', '    if n >= 23:\n').replace('"<!-- drawn from: 8; back: 0 -->', '"<!-- drawn from: %d; back: 1 -->\\n" % n + "')
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="readiness", turns=40)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("something still goes back to an earlier stage, eight turns after it was first sent", 29))

    def test_a_design_that_sends_something_back_ends_the_run_two_turns_later(self):
        fake = self.DESIGN.replace("waiting: 1; back: 0", "waiting: 0; back: 1").replace("waiting: 0; back: 0", "waiting: 0; back: 1")
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="design", turns=24)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the design was drawn and sends something back to an earlier stage", 17))

    def test_answers_that_leave_nothing_to_test_or_decide_end_a_run_through_the_open_facts(self):
        summary, _ = self.through(fake=self.ANSWERS, brief=self.SPOKEN, through="open-facts", turns=20)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the answers left nothing to test and nothing for the owner to decide", 13))

    def test_a_decision_still_waiting_in_the_answers_is_something_left(self):
        planning = self.folder / "p"
        (planning / "slice-001").mkdir(parents=True)
        (planning / "slice-001/008_answers.md").write_text("## A1: x\nKind: owner\nOptions: a | b\n")
        (planning / "slice-001/008_answered.md").write_text("drawn")
        self.assertFalse(run.nothing_to_test(planning))
        (planning / "slice-001/008_answers.md").write_text('## A1: x\nKind: owner\nDecided: a (the user, 2026-11-25: "a")\n\n## A2: y\nKind: chosen\n')
        (planning / "slice-001/008_answered.md").write_text("drawn")
        self.assertTrue(run.nothing_to_test(planning))

    def test_shown_their_list_or_asked_for_a_test_key_the_user_has_plain_answers_unless_the_brief_says_otherwise(self):
        brief = run.Brief(BRIEF)
        self.assertEqual(brief.reply({"asked": ["test-access", "decide"], "uncovered": 0}, set(), False),
                         "I have no test account for it. Go on without it. I take what you recommend for each of them.")

    def test_the_screens_are_kept_with_their_pages_their_drawing_and_what_earlier_stages_left(self):
        self.kept()
        planning = self.folder / "done" / "project" / "plans"
        folder = planning / "slice-002"
        (planning / "design-system.md").write_text("written")
        (planning / "design-system.html").write_text("<p>")
        for name in ("010_design.md", "010_designed.md", "011_screens.md", "011_screened.md"):
            (folder / name).write_text("x")
        (folder / "011_screens" / "pay").mkdir(parents=True)
        (folder / "011_screens" / "pay" / "waiting.html").write_text("<p>")
        (folder / "009_tests").mkdir()
        (folder / "009_tests" / "T1.out").write_text("# seal")
        kept = run.keep(self.folder / "done", self.example, "screens", self.folder / "plugin")
        for name in ("design-system.md", "design-system.html", "slice-002/011_screens.md", "slice-002/011_screened.md", "slice-002/011_screens/pay/waiting.html",
                     "slice-002/010_designed.md", "slice-002/009_tests/T1.out"):
            self.assertTrue((kept / name).is_file(), name)
        design = run.keep(self.folder / "done", self.example, "design", self.folder / "plugin")
        self.assertFalse((design / "slice-002" / "011_screened.md").exists())
        self.assertFalse((design / "slice-002" / "011_screens").exists())
        self.assertFalse((design / "design-system.html").exists())

    def test_the_open_facts_are_kept_with_their_drawing_and_their_tests(self):
        self.kept()
        folder = self.folder / "done" / "project" / "plans" / "slice-002"
        (folder / "009_open-facts.md").write_text("written")
        (folder / "009_tested.md").write_text("drawn")
        (folder / "009_tests").mkdir()
        (folder / "009_tests" / "T1.sh").write_text("echo")
        (folder / "009_tests" / "T1.out").write_text("# seal")
        kept = run.keep(self.folder / "done", self.example, "open-facts", self.folder / "plugin")
        for name in ("009_open-facts.md", "009_tested.md", "009_tests/T1.sh", "009_tests/T1.out"):
            self.assertTrue((kept / "slice-002" / name).is_file(), name)
        self.assertFalse((run.keep(self.folder / "done", self.example, "answers", self.folder / "plugin") / "slice-002" / "009_tested.md").exists())

    def test_the_answers_are_kept_with_their_drawing(self):
        self.kept()
        folder = self.folder / "done" / "project" / "plans" / "slice-002"
        (folder / "008_answers.md").write_text("written")
        (folder / "008_answered.md").write_text("drawn")
        kept = run.keep(self.folder / "done", self.example, "answers", self.folder / "plugin")
        self.assertTrue((kept / "slice-002" / "008_answers.md").is_file() and (kept / "slice-002" / "008_answered.md").is_file())
        self.assertFalse((run.keep(self.folder / "done", self.example, "security", self.folder / "plugin") / "slice-002" / "008_answers.md").exists())

    def test_the_security_file_is_kept_with_the_questions_folder(self):
        self.through(fake=self.SECURITY, brief=self.SPOKEN, through="security")
        kept = run.keep(self.folder / "out", self.example, "security", self.folder / "plugin")
        self.assertTrue((kept / "slice-002" / "007_questions" / "security.md").is_file())

    def test_carried_through_the_questions_it_ends_once_they_are_drawn_and_not_when_only_kept(self):
        summary, _ = self.through(fake=self.QUESTIONS, brief=self.SPOKEN, through="questions")
        self.assertEqual((summary["ended"], summary["session_turns"]), ("the questions were drawn", 10))
        self.assertEqual(summary["questions"], ["plans/slice-002/007_questions/questions.md"])
        self.assertEqual(summary["merged"], "")
        # What the session and the script write in the questions folder carries the folder's number, not one of its own.
        planning = self.folder / "out" / "project" / "plans"
        self.assertEqual(sorted(path.name for path in run.in_a_folder_of_its_stage(planning)), ["kept.md", "questions.md", "states.md"])

    def test_a_user_who_says_two_things_in_turn_to_a_session_that_writes_nothing_is_stuck_too(self):
        # Met with the fourth example through stage 9: "Go on", "I don't know yet" and a longer answer, in turn, for 29 turns and $15.
        (self.example / "brief.md").write_text(BRIEF.replace("| scope-map | Put the second one first. |", "").replace("At most 1.", ""))
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace("if n == 3:", "if n == 99:"))
        sorter = self.folder / "sorter.json"
        sorter.write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        real_ask, calls = run.ask, []

        def ask(command, prompt, cwd, extra, env=None):
            calls.append(1)   # the sorter's pick changes every other call, so the user never says one thing twice running
            sorter.write_text('{"asked": ["today"], "uncovered": 0, "asks": true}' if len(calls) % 4 < 2 else '{"asked": [], "uncovered": 1, "asks": true}')
            return real_ask(command, prompt, cwd, extra, env)

        from unittest import mock
        with mock.patch.object(run, "ask", ask):
            summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 30, command=(sys.executable, str(fake)))
            longer = run.run(self.example, self.folder / "out-longer", self.folder / "plugin", "m", "s", 30, command=(sys.executable, str(fake)), quiet_after=12)
        self.assertEqual(summary["ended"], "stuck: 8 turns left no new document")
        # Met on 2026-12-14: a user with forty answers to give at one stage was stopped at eight; a run may be given more.
        self.assertEqual(longer["ended"], "stuck: 12 turns left no new document")

    def test_a_run_is_stopped_once_more_than_its_ceiling_was_spent(self):
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace("if n == 3:", "if n == 99:"))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        from unittest import mock
        real_ask = run.ask
        with mock.patch.object(run, "ask", lambda *given, **more: (lambda got: (got[0], got[1], 2.0))(real_ask(*given, **more))):
            summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 30, command=(sys.executable, str(fake)), max_cost=5.0)
        self.assertEqual((summary["ended"], summary["session_turns"]), ("stopped: more than $5 was spent", 2))   # the sorter's call is paid for too

    def test_the_questions_never_drawn_end_the_run_as_stuck(self):
        summary, _ = self.through(fake=self.QUESTIONS.replace("if n == 10:", "if n == 98:"), brief=self.SPOKEN, through="questions")
        self.assertEqual((summary["ended"], summary["questions"]), ("stuck: the user had only the same thing to say", []))

    def test_research_that_is_never_written_ends_the_run_as_stuck(self):
        summary, _ = self.through(fake=self.RESEARCH.replace("if n == 8:", "if n == 98:"), brief=self.SPOKEN, through="research")
        self.assertEqual((summary["ended"], summary["research"]), ("stuck: the user had only the same thing to say", []))

    def test_a_research_document_is_no_break_in_the_numbering(self):
        fake = self.folder / "fake.py"
        fake.write_text(FAKE.replace('if n == 2: pathlib.Path("plans/001_scope-map.md").write_text("a map")',
                                     'if n == 2: pathlib.Path("plans/001_scope-map.md").write_text("a map"); '
                                     'pathlib.Path("plans/000_problem.md").write_text("p"); pathlib.Path("plans/slice-001/005_research").mkdir(parents=True); '
                                     'pathlib.Path("plans/slice-001/005_research/states.md").write_text("s")'))
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 10,
                          command=(sys.executable, str(fake)))
        self.assertTrue(summary["numbered_in_order"])
        self.assertEqual(summary["research"], ["plans/slice-001/005_research/states.md"])

    def test_a_need_that_goes_on_waiting_ends_a_run_through_research_too(self):
        summary, _ = self.through(fake=self.RESEARCH.replace("if n == 7:", "if n == 97:").replace("if n == 8:", "if n == 98:"),
                                  brief=self.SPOKEN, through="research")
        self.assertEqual(summary["ended"], "the approach was written and four turns later 1 of its needs still waited")

    def test_a_need_that_goes_on_waiting_ends_a_run_through_the_questions_too(self):
        # Met on 2026-11-25: the fourth example's user leaves its needs waiting, and a run through the
        # questions went on to its last turn ($20) because only a run through research or a merge stopped.
        summary, _ = self.through(fake=self.RESEARCH.replace("if n == 7:", "if n == 97:").replace("if n == 8:", "if n == 98:"),
                                  brief=self.SPOKEN, through="questions")
        self.assertEqual(summary["ended"], "the approach was written and four turns later 1 of its needs still waited")

    def test_with_nothing_committed_to_and_no_lasting_thing_listed_it_ends_a_turn_later_with_no_research(self):
        fake = (self.APPROACH.replace("A way to tell the member.", "none").replace("if n == 6:", "if n == 96:").replace("if n == 7:", "if n == 97:")
                .replace('write_text("- [ ] **a**: b")', self.NONE_LISTED))
        self.assertIn("lasting things", fake)
        summary, _ = self.through(fake=fake, brief=self.SPOKEN, through="research")
        self.assertEqual((summary["ended"], summary["session_turns"], summary["research"]),
                         ("nothing is committed to and the list names no lasting thing: no research was written", 6, []))

    def test_what_is_left_to_research_is_read_as_the_stage_script_reads_it(self):
        planning = self.folder / "read" / "plans"
        (planning / "slice-001").mkdir(parents=True)
        (planning / "002_requirements.md").write_text("- [ ] **a**: b\n\n## Outside systems and lasting things\n`None.`\n")
        self.assertTrue(run.nothing_to_research(planning))              # no approach: nothing is committed to
        (planning / "slice-001" / "005_approach.md").write_text("Decision: without\n\n## Committed to\nNothing.\n")
        self.assertTrue(run.nothing_to_research(planning))
        (planning / "slice-001" / "005_approach.md").write_text("Decision: committed: Postbox\n\n## Committed to\n- Postbox: https://p.example/\n")
        self.assertFalse(run.nothing_to_research(planning))
        (planning / "slice-001" / "005_approach.md").write_text("Decision: without\n\n## Committed to\n- none\n")
        (planning / "002_requirements.md").write_text("- [ ] **a**: b\n\n## Outside systems and lasting things\n- a loan\n")
        self.assertFalse(run.nothing_to_research(planning))
        (planning / "002_requirements.md").write_text("- [ ] **a**: b\n")   # a list that does not say is taken to have something
        self.assertFalse(run.nothing_to_research(planning))

    def test_research_is_kept_with_its_documents(self):
        self.kept()
        planning = self.folder / "done" / "project" / "plans"
        (planning / "slice-002" / "006_research").mkdir()
        (planning / "slice-002" / "006_research" / "states.md").write_text("kept")
        kept = run.keep(self.folder / "done", self.example, "research", self.folder / "plugin")
        self.assertEqual((kept / "slice-002" / "006_research" / "states.md").read_text(), "kept")
        self.assertFalse((run.keep(self.folder / "done", self.example, "approach", self.folder / "plugin") / "slice-002" / "006_research").exists())

    def test_the_questions_of_a_run_that_went_on_through_security_are_not_kept_as_the_questions(self):
        # Met on 2026-11-25, keeping the examples after the security pass: the drawing carried security's mark.
        self.kept()
        folder = self.folder / "done" / "project" / "plans" / "slice-002" / "007_questions"
        folder.mkdir(parents=True)
        (folder / "questions.md").write_text("drawn")
        (folder / "security.md").write_text("written")
        with self.assertRaises(SystemExit) as refused:
            run.keep(self.folder / "done", self.example, "questions", self.folder / "plugin")
        self.assertIn("keep security", str(refused.exception))
        self.assertTrue((run.keep(self.folder / "done", self.example, "security", self.folder / "plugin") / "slice-002" / "007_questions" / "security.md").exists())

    def test_a_run_ended_by_the_merge_is_never_kept_from(self):
        # Met on 2026-12-14: its documents call the slice built, and the next slice was planned on a first no one had built.
        self.kept()
        (self.folder / "done" / "summary.json").write_text(json.dumps({"ended": "the slice was merged and the session came back to the set"}))
        with self.assertRaises(SystemExit) as refused:
            run.keep(self.folder / "done", self.example, "approach", self.folder / "plugin")
        self.assertIn("built and merged", str(refused.exception))
        (self.folder / "done" / "summary.json").write_text(json.dumps({"ended": "the plan was drawn"}))
        self.assertTrue(run.keep(self.folder / "done", self.example, "approach", self.folder / "plugin").is_dir())

    def test_keeping_a_place_no_run_finished_in_keeps_nothing_and_loses_nothing(self):
        # Found before the stage was put to the owner: --keep given with a run's options ran nothing and emptied what was kept.
        self.kept()
        before = run.keep(self.folder / "done", self.example, "approach", self.folder / "plugin")
        names = sorted(path.name for path in before.rglob("*"))
        with self.assertRaises(SystemExit) as refused:
            run.keep(self.folder / "never-run", self.example, "approach", self.folder / "plugin")
        self.assertIn("nothing to keep", str(refused.exception))
        self.assertEqual(sorted(path.name for path in before.rglob("*")), names)

    def test_the_approach_is_kept_with_the_pages_its_quotes_are_from(self):
        self.kept()
        planning = self.folder / "done" / "project" / "plans"
        (planning / "slice-002" / "pages").mkdir()
        (planning / "slice-002" / "pages" / "docs.example-start.txt").write_text("URL: https://docs.example/start\nwords")
        (planning / "slice-002" / "005_approach.md").write_text("kept")
        plugin = self.folder / "plugin"
        kept = run.keep(self.folder / "done", self.example, "approach", plugin)
        self.assertTrue((kept / "slice-002" / "005_approach.md").exists())
        self.assertTrue((kept / "slice-002" / "pages" / "docs.example-start.txt").exists())
        self.assertEqual(sorted(json.loads((kept / "made-with.json").read_text())), ["problem", "routing-table.md", "slice"])
        without = run.keep(self.folder / "done", self.example, "slice", plugin)
        self.assertFalse((without / "slice-002" / "pages").exists())
        self.assertFalse((without / "slice-002" / "005_approach.md").exists())

    # An example is started from its documents as its last good run left them (decision 38).
    def kept(self):
        plugin = self.folder / "plugin"
        (plugin / "skills" / "problem").mkdir(parents=True, exist_ok=True)
        (plugin / "skills" / "problem" / "SKILL.md").write_text("the problem text")
        (plugin / "hooks").mkdir(exist_ok=True)
        (plugin / "hooks" / "routing-table.md").write_text("the table")
        (plugin / "skills" / "slice").mkdir(exist_ok=True)
        (plugin / "skills" / "slice" / "SKILL.md").write_text("a later stage's text")
        planning = self.folder / "done" / "project" / "plans"
        (planning / "slice-002").mkdir(parents=True)
        for name in ("000_problem.md", "001_scope-map.md", "002_requirements.md", "sources.md", "003_slices.md", "slice-002/004_slice.md"):
            (planning / name).write_text("kept " + name)
        return run.keep(self.folder / "done", self.example, "requirements", plugin)

    def test_the_documents_of_a_good_run_are_kept_up_to_a_stage(self):
        kept = self.kept()
        self.assertEqual(kept, self.example / "after" / "requirements")
        self.assertEqual(sorted(path.name for path in kept.iterdir()),
                         ["000_problem.md", "001_scope-map.md", "002_requirements.md", "made-with.json", "sources.md"])

    def test_a_run_started_from_kept_documents_begins_with_them_and_the_users_coming_back(self):
        self.kept()
        script = self.folder / "fake.py"
        script.write_text(self.THROUGH)
        (self.folder / "sorter.json").write_text('{"asked": ["today"], "uncovered": 0, "asks": true}')
        summary = run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 1,
                          command=(sys.executable, str(script)), through="merge", start="requirements")
        self.assertEqual((self.folder / "out" / "project" / "plans" / "002_requirements.md").read_text(), "kept 002_requirements.md")
        self.assertFalse((self.folder / "out" / "project" / "plans" / "made-with.json").exists())
        calls = [json.loads(line) for line in (self.folder / "calls.jsonl").read_text().splitlines()]
        self.assertEqual(calls[0][calls[0].index("-p") + 1], "Let's carry on where we left off.")
        self.assertEqual(summary["started_from"], "requirements")

    def test_kept_documents_are_refused_once_a_text_they_were_made_with_has_changed(self):
        self.kept()
        (self.folder / "plugin" / "skills" / "problem" / "SKILL.md").write_text("the problem text, changed")
        with self.assertRaises(SystemExit) as refused:
            run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 1, command=("true",), start="requirements")
        self.assertIn("problem", str(refused.exception))

    def test_a_later_stages_text_changing_or_added_does_not_stale_what_was_kept(self):
        kept = self.kept()
        self.assertEqual(sorted(json.loads((kept / "made-with.json").read_text())), ["problem", "routing-table.md"])
        (self.folder / "plugin" / "skills" / "slice" / "SKILL.md").write_text("a later stage's text, changed")
        (self.folder / "plugin" / "skills" / "approach").mkdir()
        (self.folder / "plugin" / "skills" / "approach" / "SKILL.md").write_text("added since")
        self.assertEqual(run.stale(kept, self.folder / "plugin"), [])

    def test_starting_from_documents_that_were_never_kept_is_refused(self):
        with self.assertRaises(SystemExit):
            run.run(self.example, self.folder / "out", self.folder / "plugin", "m", "s", 1, command=("true",), start="requirements")

    def test_it_ends_when_the_turns_run_out(self):
        summary, _ = self.go(turns=1)
        self.assertEqual(summary["ended"], "the turns ran out")

    def test_the_transcript_and_the_project_are_kept(self):
        self.go()
        out = self.folder / "out"
        self.assertIn("**User:** I want a thing.", (out / "transcript.md").read_text())
        self.assertTrue((out / "project" / "README.md").exists())


if __name__ == "__main__":
    unittest.main()
