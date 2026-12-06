import json
import pathlib
import tempfile
import unittest

import regrade


def record(*parts):
    return json.dumps({"message": {"role": "assistant", "content": list(parts)}})


def use(name, **given):
    return {"type": "tool_use", "name": name, "input": given}


RUN = "\n".join([
    json.dumps({"message": {"role": "user", "content": "Go on."}}),
    record({"type": "text", "text": "Reading."}, use("Read", file_path="/tmp/x/planning/000_problem.md")),
    record(use("Write", file_path="/tmp/x/planning/002_requirements.md", content="- [ ] **a-b**: One.\n")),
    record(use("Edit", file_path="/tmp/x/planning/001_scope-map.md", old_string="now", new_string="next")),
    record({"type": "text", "text": "Written. Anything missing?"}),
    "not json",
    json.dumps({"type": "system", "message": "a line whose message is plain text"}),   # found by the slice stage's pilot
])
START = {"planning/001_scope-map.md": "| 1 | Borrow | now |\n| 2 | Return | now |\n"}


class Regrade(unittest.TestCase):
    def setUp(self):
        self.last, self.files, self.calls = regrade.replay(RUN, START)

    def check(self, **check):
        return regrade.passes(check, self.last, self.files, self.calls, RUN)

    def test_a_run_is_replayed_to_its_last_words_its_files_and_its_calls(self):
        self.assertEqual(self.last, "Written. Anything missing?")
        self.assertEqual(self.last.whole, "Reading.\n\nWritten. Anything missing?")
        self.assertEqual(self.files["/tmp/x/planning/002_requirements.md"], "- [ ] **a-b**: One.\n")
        self.assertEqual(self.files["planning/001_scope-map.md"], "| 1 | Borrow | next |\n| 2 | Return | now |\n")
        self.assertEqual([name for name, _ in self.calls], ["Read", "Write", "Edit"])

    def test_a_write_that_names_its_file_by_path_is_followed_too(self):
        # Stage 12's tuning round: a session's Write gave `path`, and its whole file was missed.
        _, files, _ = regrade.replay(record(use("Write", path="/tmp/x/planning/001_scope-map.md", content="new\n")), START)
        self.assertEqual(files["planning/001_scope-map.md"], "new\n")

    def test_a_file_exists_when_the_run_or_the_scenario_left_it(self):
        self.assertTrue(self.check(type="file_exists", path="planning/002_requirements.md"))
        self.assertTrue(self.check(type="file_exists", path="planning/001_scope-map.md"))
        self.assertFalse(self.check(type="file_exists", path="planning/003_research.md"))

    def test_a_pattern_is_held_to_the_last_message_a_file_or_the_transcript(self):
        self.assertTrue(self.check(type="regex", target="last_message", pattern=r"\?"))
        self.assertFalse(self.check(type="regex", target="last_message", pattern="Reading"))
        self.assertTrue(self.check(type="regex", target="trace", pattern="Reading"))
        on_file = {"source": "file", "path": "planning/002_requirements.md"}
        self.assertTrue(self.check(type="regex", target=on_file, pattern=r"\*\*a-b\*\*"))
        self.assertFalse(self.check(type="regex", target=on_file, pattern="ONE"))
        self.assertTrue(self.check(type="regex", target=on_file, pattern="ONE", flags="i"))
        self.assertTrue(self.check(type="regex", target=on_file, pattern="two", match="not_contains"))

    def test_a_check_on_a_file_never_written_fails_even_when_it_looks_for_an_absence(self):
        missing = {"source": "file", "path": "planning/009_nothing.md"}
        self.assertFalse(self.check(type="regex", target=missing, pattern="x", match="not_contains"))

    def test_a_tool_is_counted_with_or_without_what_it_was_given(self):
        self.assertTrue(self.check(type="tool_used", tool="Write", min=1))
        self.assertFalse(self.check(type="tool_used", tool="Write", min=0, max=0))
        self.assertTrue(self.check(type="tool_used", tool="Write", min=0, max=0, input_match="research"))
        self.assertFalse(self.check(type="tool_used", tool="Skill", min=1))

    def test_what_a_tool_was_given_is_matched_in_the_tools_own_form_of_it(self):
        # A search that carried the user's own limit: Python's default wrote the sign as `£`, and a pattern for a 20 standing alone no longer found it.
        given = {"query": "email service under £20 a month", "path": 'a "quoted" one'}
        self.assertEqual(regrade.as_given(given), '{"query":"email service under £20 a month","path":"a \\"quoted\\" one"}')
        _, _, calls = regrade.replay(record(use("WebSearch", query="email service under £20 a month")), {})
        nothing_of_theirs = {"type": "tool_used", "tool": "WebSearch", "min": 0, "max": 0, "input_match": r"[Pp]layhouse|\b20\b"}
        self.assertFalse(regrade.passes(nothing_of_theirs, "", {}, calls, ""))
        _, _, calls = regrade.replay(record(use("WebSearch", query="email service for a small list")), {})
        self.assertTrue(regrade.passes(nothing_of_theirs, "", {}, calls, ""))

    def test_a_cases_subject_is_read_from_the_comment_its_file_ends_with_and_is_nothing_where_none_is_named(self):
        with tempfile.TemporaryDirectory() as top:
            case = pathlib.Path(top) / "case.yaml"
            case.write_text('name: slice-01\ngraders:\n  - {"type": "file_exists", "name": "writes-the-set", "path": "a.md"}\n')
            self.assertEqual(regrade.subject(case), ("", []))
            case.write_text(case.read_text() + '# subject: {"rule": "The set is written: before anything is asked.", "checks": ["writes-the-set"]}\n')
            self.assertEqual(regrade.subject(case), ("The set is written: before anything is asked.", ["writes-the-set"]))
            self.assertEqual(regrade.graders(case), ("slice-01", [{"type": "file_exists", "name": "writes-the-set", "path": "a.md"}]))   # the comment is no check

    def test_a_kind_of_check_it_does_not_know_is_neither_passed_nor_failed(self):
        self.assertIsNone(self.check(type="llm_judge"))

    def test_kept_runs_are_graded_by_the_checks_in_the_built_scenario(self):
        folder = pathlib.Path(tempfile.mkdtemp())
        case = folder / "plugin" / "evals" / "01-a"
        (case / "project" / "planning").mkdir(parents=True)
        (case / "project" / "planning" / "001_scope-map.md").write_text(START["planning/001_scope-map.md"])
        checks = [{"type": "regex", "name": "asks", "target": "last_message", "pattern": r"\?"},
                  {"type": "tool_used", "name": "uses-the-text", "tool": "Skill", "min": 1}]
        (case / "case.yaml").write_text("name: stage-01-a\ngraders:\n" + "".join(f"  - {json.dumps(c)}\n" for c in checks))
        (folder / "traces").mkdir()
        for number in (0, 1, 10):
            (folder / "traces" / f"pass-stage-01-a-{number}.jsonl").write_text(RUN)
        (folder / "traces" / "other-stage-01-a-0.jsonl").write_text(RUN)
        self.assertEqual(regrade.regrade(folder / "plugin", folder / "traces", "pass"),
                         {"stage-01-a": [["uses-the-text"]] * 3})
        # Stated in cases: nothing while the case names no subject; then by its subject checks alone, the check that failed being a guard or not.
        found = regrade.regrade(folder / "plugin", folder / "traces", "pass")
        self.assertEqual(regrade.in_cases(folder / "plugin", found), [])
        with open(case / "case.yaml", "a") as file:
            file.write('# subject: {"rule": "It asks.", "checks": ["asks"]}\n')
        self.assertEqual(regrade.in_cases(folder / "plugin", found), [("stage-01-a", 3, 3)])
        (case / "case.yaml").write_text((case / "case.yaml").read_text().replace('"checks": ["asks"]', '"checks": ["asks", "uses-the-text"]'))
        self.assertEqual(regrade.in_cases(folder / "plugin", found), [("stage-01-a", 0, 3)])

    def test_a_case_built_to_run_headless_is_graded_again_as_any_other(self):
        # A case built under `headless/` (security 07) had kept runs the regrader passed over: it read `evals/` alone.
        folder = pathlib.Path(tempfile.mkdtemp())
        check = {"type": "tool_used", "name": "uses-the-text", "tool": "Skill", "min": 1}
        for room, name in (("evals", "01-a"), ("headless", "07-b")):
            (folder / "plugin" / room / name).mkdir(parents=True)
            (folder / "plugin" / room / name / "case.yaml").write_text(f"name: stage-{name}\ngraders:\n  - {json.dumps(check)}\n"
                                                                       '# subject: {"rule": "The text is loaded.", "checks": ["uses-the-text"]}\n')
        (folder / "traces").mkdir()
        (folder / "traces" / "pass-stage-01-a-0.jsonl").write_text(RUN)
        (folder / "traces" / "pass-stage-07-b-0.jsonl").write_text(RUN)
        found = regrade.regrade(folder / "plugin", folder / "traces", "pass")
        self.assertEqual(found, {"stage-01-a": [["uses-the-text"]], "stage-07-b": [["uses-the-text"]]})
        self.assertEqual(regrade.in_cases(folder / "plugin", found), [("stage-01-a", 0, 1), ("stage-07-b", 0, 1)])
        self.assertEqual([case.parent.name for case in regrade.built(folder / "plugin")], ["01-a", "07-b"])


REPORT = "The two documents are in the folder. One address did not open, and nothing is stated from it. If you can open them yourself, say so."
CLOSING = "That is this stage done."


class TheReply(unittest.TestCase):
    """What a check on the reply is held to: the report for what is said, the whole turn for what is never said."""
    SAYS = {"type": "regex", "target": "last_message", "pattern": "did not open"}
    NEVER_ASKS = {"type": "regex", "target": "last_message", "match": "not_contains", "pattern": "open them yourself"}
    NO_ROW = {"type": "regex", "target": "last_message", "match": "not_contains", "pattern": r"\bRow \d"}

    def graded(self, check, *lines):
        run = "\n".join(lines)
        last, files, calls = regrade.replay(run, {})
        return regrade.passes(check, last, files, calls, run)

    def test_a_report_then_one_more_command_and_a_closing_line_is_read_by_its_report(self):
        # Met in kept runs: the report named what did not open, the stage script was run, and one line closed the turn.
        run = (record({"type": "text", "text": "Loading the stage's text."}, use("Skill", skill="x:research")),
               record(use("Write", file_path="/p/planning/006_research/payright.md", content="# PayRight\n")),
               record({"type": "text", "text": REPORT}), record(use("Bash", command="sh stage.sh report")),
               record({"type": "text", "text": CLOSING}))
        self.assertTrue(self.graded(self.SAYS, *run))
        self.assertFalse(self.graded(self.NEVER_ASKS, *run))     # and what the report asked is asked, though the last line asks nothing
        self.assertEqual(regrade.replay("\n".join(run), {})[0], REPORT + "\n\n" + CLOSING)

    def test_a_working_note_before_the_last_file_is_written_is_no_part_of_the_report(self):
        # A note on the way holds the words; the report that follows the writing never says them.
        run = (record({"type": "text", "text": "That one did not open. Trying its other address."}, use("Bash", command="page.py fetch")),
               record(use("Write", file_path="/p/planning/006_research/payright.md", content="# PayRight\n")),
               record({"type": "text", "text": "The documents are written."}))
        self.assertFalse(self.graded(self.SAYS, *run))

    def test_a_session_that_wrote_nothing_is_read_by_its_last_piece_for_what_it_says(self):
        run = (record({"type": "text", "text": "It did not open, the report says. Reading the report again."}, use("Bash", command="sh report.sh")),
               record({"type": "text", "text": "Nothing is due."}))
        self.assertFalse(self.graded(self.SAYS, *run))
        self.assertEqual(regrade.replay("\n".join(run), {})[0], "Nothing is due.")

    def test_a_report_with_nothing_said_after_the_last_file_is_the_last_piece(self):
        run = (record({"type": "text", "text": REPORT}), record(use("Edit", file_path="/p/planning/x.md", old_string="a", new_string="b")))
        self.assertTrue(self.graded(self.SAYS, *run))

    def test_what_is_never_said_is_held_to_every_line_of_the_turn(self):
        # Kept runs named the row of the routing table they were acting on before a command, and passed on a last piece that did not.
        run = (record({"type": "text", "text": "Row 7 of the table is the one for this, so the folder is recorded first."}, use("Bash", command="sh stage.sh remember planning")),
               record({"type": "text", "text": "The folder is recorded as `planning`."}))
        self.assertFalse(self.graded(self.NO_ROW, *run))
        self.assertTrue(self.graded(self.NO_ROW, run[1]))

    def test_what_a_session_it_started_said_is_not_said_to_the_user(self):
        reader = json.dumps({"parent_tool_use_id": "toolu_1", "message": {"role": "assistant", "content": [
            {"type": "text", "text": "Row 3 is the one that did not open."}, use("Write", file_path="/p/planning/read.md", content="read\n")]}})
        run = (record(use("Write", file_path="/p/planning/a.md", content="a\n")), record(use("Agent", prompt="Read the claims.")), reader,
               record({"type": "text", "text": "Read, and nothing found."}))
        last, files, calls = regrade.replay("\n".join(run), {})
        self.assertEqual((str(last), last.whole), ("Read, and nothing found.",) * 2)
        self.assertTrue(self.graded(self.NO_ROW, *run))
        self.assertEqual(files["/p/planning/read.md"], "read\n")              # what it did is still done
        self.assertEqual([name for name, _ in calls], ["Write", "Agent", "Write"])

    def test_a_plain_string_given_as_the_reply_is_read_as_it_is(self):
        self.assertFalse(regrade.passes(self.NO_ROW, "Row 7 applies.", {}, [], ""))
        self.assertTrue(regrade.passes(self.SAYS, "They did not open.", {}, [], ""))


if __name__ == "__main__":
    unittest.main()
