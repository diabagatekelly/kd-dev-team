"""The log to learn from: what the hooks keep, a session's note, the digest of a run, and going through the digests."""
import io
import json
import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import learn  # noqa: E402

ROOT = learn.ROOT.as_posix()


class Log(unittest.TestCase):
    def setUp(self):
        held = tempfile.TemporaryDirectory()
        self.addCleanup(held.cleanup)
        self.top = pathlib.Path(held.name).resolve()
        self.data, self.home = self.top / "data", self.top / "home"
        self.home.mkdir()
        self.project = self.top / "bakery"
        (self.project / ".git").mkdir(parents=True)
        (self.project / "planning" / "slice-001").mkdir(parents=True)
        self.data.mkdir()
        (self.data / "planning-folders").write_text(f"{self.project.as_posix()}\tplanning\n", encoding="utf-8")
        self.environ = {"CLAUDE_PLUGIN_DATA": self.data.as_posix(), "HOME": self.home.as_posix()}
        self.clock = iter(f"2026-12-20T10:{minute:02d}:00Z" for minute in range(60))

    def event(self, given, cwd=None):
        given = {"session_id": "s1", "transcript_path": (self.top / "s1.jsonl").as_posix(), "cwd": (cwd or self.project).as_posix(), **given}
        out = io.StringIO()
        code = learn.main(["event"], given=json.dumps(given), environ=self.environ, out=out, now=lambda: next(self.clock))
        self.assertEqual((code, out.getvalue()), (0, ""))

    def kept(self, project=None):
        path = learn.folder_of(self.data, project or self.project) / "events.jsonl"
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []

    def ran(self, words, failed=None, ms=None):
        given = {"hook_event_name": "PostToolUseFailure" if failed else "PostToolUse", "tool_name": "Bash",
                 "tool_input": {"command": f'python3 -I "{ROOT}/{words}'}}
        given.update({"error": failed} if failed else {"tool_response": {"stdout": "Drawn.", "stderr": ""}})
        if ms is not None:
            given["duration_ms"] = ms
        self.event(given)

    def of(self, kind, project=None):
        return [each for each in self.kept(project) if each["kind"] == kind]


class Events(Log):
    def test_a_script_of_the_plugin_run_is_kept_with_its_command_slice_exit_and_time(self):
        self.ran('core/core.py" draw planning/slice-001', ms=840)
        ran = self.of("ran")
        self.assertEqual([{key: ran[0][key] for key in ("script", "verb", "slice", "code", "ms", "where")}],
                         [{"script": "core/core.py", "verb": "draw", "slice": "slice-001", "code": 0, "ms": 840, "where": "plan"}])
        self.assertNotIn("said", ran[0])

    def test_a_script_that_ends_not_zero_keeps_its_first_lines_cut_and_no_line_that_reads_as_a_key(self):
        said = "Exit code 3\n- REFUSED: the rule R2 has no wrong result\ntoken=ghp_" + "a" * 36 + "\n" + "\n".join(f"line {n}" for n in range(30))
        self.ran('core/core.py" draw planning/slice-001', failed=said)
        ran = self.of("ran")[0]
        self.assertEqual(ran["code"], 3)
        self.assertTrue(ran["said"].startswith("- REFUSED: the rule R2 has no wrong result\nline 0"))
        self.assertNotIn("ghp_", ran["said"])
        self.assertLessEqual(len(ran["said"].splitlines()), learn.LINES)

    def test_a_command_that_runs_no_script_of_the_plugin_is_not_kept(self):
        self.event({"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": {"command": "ls -la"}, "tool_response": {}})
        self.assertEqual(self.of("ran"), [])

    def test_nothing_is_kept_in_a_project_the_plugin_is_not_at_work_in(self):
        other = self.top / "elsewhere"
        (other / ".git").mkdir(parents=True)
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "hello"}, cwd=other)
        self.assertFalse((self.data / "learned").exists())

    def test_in_a_builds_worktree_events_are_kept_under_the_projects_own_key_as_the_build(self):
        tree = self.top / "bakery-builds" / "slice-001"
        (tree / "building" / "slice-001").mkdir(parents=True)
        (self.project / ".git" / "worktrees" / "slice-001").mkdir(parents=True)
        (tree / ".git").write_text(f"gitdir: {(self.project / '.git' / 'worktrees' / 'slice-001').as_posix()}\n", encoding="utf-8")
        self.event({"hook_event_name": "Stop"}, cwd=tree / "src")
        stop = self.of("stop")[0]
        self.assertEqual((stop["where"], stop["tree"]), ("build", tree.as_posix()))

    def test_a_skill_of_the_plugin_loaded_or_typed_is_kept_and_another_plugins_is_not(self):
        self.event({"hook_event_name": "PostToolUse", "tool_name": "Skill", "tool_input": {"skill": "kd-dev-team:core"}, "tool_response": {}})
        self.event({"hook_event_name": "PostToolUse", "tool_name": "Skill", "tool_input": {"skill": "other:core"}, "tool_response": {}})
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "/kd-dev-team:questions go on"})
        self.assertEqual([each["name"] for each in self.of("skill")], ["core", "questions"])

    def test_each_message_of_the_owner_is_kept_with_its_length_and_its_text_cut(self):
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "Can it send the receipt by text message? " * 40})
        said = self.of("said")[0]
        self.assertEqual(said["length"], 41 * 40)
        self.assertEqual(len(said["text"]), learn.TOLD)

    def test_the_sessions_transcript_is_kept_once(self):
        self.event({"hook_event_name": "SessionStart", "source": "startup"})
        self.event({"hook_event_name": "PreCompact", "trigger": "auto"})
        self.event({"hook_event_name": "Stop"})
        self.assertEqual([each["kind"] for each in self.kept()], ["session", "start", "compact", "stop"])
        self.assertEqual(self.of("session")[0]["transcript"], (self.top / "s1.jsonl").as_posix())
        self.assertEqual((self.of("start")[0]["source"], self.of("compact")[0]["trigger"]), ("startup", "auto"))
        self.assertEqual(json.loads((learn.folder_of(self.data, self.project) / "project.json").read_text(encoding="utf-8"))["project"],
                         self.project.as_posix())

    def test_input_that_is_not_a_hooks_never_breaks_the_session(self):
        for given in ("not json", "[]", json.dumps({"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": None})):
            out = io.StringIO()
            self.assertEqual((learn.main(["event"], given=given, environ=self.environ, out=out), out.getvalue()), (0, ""))

    def test_a_hooks_input_that_names_no_folder_keeps_nothing(self):
        out, here = io.StringIO(), os.getcwd()
        os.chdir(self.project)                  # the hook's own folder is no sign of where the session is
        self.addCleanup(os.chdir, here)
        learn.main(["event"], given=json.dumps({"hook_event_name": "Stop", "session_id": "s1"}), environ=self.environ, out=out)
        self.assertFalse((self.data / "learned").exists())

    def test_a_refusal_of_the_plugins_own_hook_is_kept_with_its_reason(self):
        learn.refused({"session_id": "s1", "cwd": self.project.as_posix(), "tool_name": "Bash", "tool_input": {"command": "cat > planning/001_problem.md"}},
                      "A planning document is written with your file tool.", self.environ)
        refused = self.of("refused")[0]
        self.assertEqual((refused["reason"], refused["command"]), ("A planning document is written with your file tool.", "cat > planning/001_problem.md"))


class Note(Log):
    def note(self, *words, cwd=None):
        out = io.StringIO()
        code = learn.main(["note", *words], environ=self.environ, out=out, cwd=cwd or self.project, now=lambda: "2026-12-20T10:00:00Z")
        return code, out.getvalue()

    def test_a_note_is_kept_as_an_event(self):
        self.assertEqual(self.note("missing", "a way to bring in last year's orders", "the owner asked twice")[0], 0)
        self.assertEqual([(each["note"], each["what"], each["why"]) for each in self.of("note")],
                         [("missing", "a way to bring in last year's orders", "the owner asked twice")])

    def test_a_note_of_no_known_kind_is_refused_with_the_kinds(self):
        code, said = self.note("bug", "x", "y")
        self.assertEqual(code, 2)
        self.assertIn("in-the-way", said)
        self.assertEqual(self.kept(), [])

    def test_a_note_outside_a_project_at_work_is_not_kept_and_says_so(self):
        code, said = self.note("missing", "x", "y", cwd=self.top)
        self.assertEqual(code, 1)
        self.assertIn("Not kept", said)


class Digest(Log):
    def digest(self, *more):
        out = io.StringIO()
        code = learn.main(["digest", self.project.as_posix(), *more], environ=self.environ, out=out, now=lambda: "2026-12-20T11:30:00Z")
        self.assertEqual(code, 0)
        return out.getvalue()

    def a_planning_run(self):
        self.event({"hook_event_name": "SessionStart", "source": "startup"})                                          # 10:00
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "Plan the order page"})                          # 10:01
        self.event({"hook_event_name": "PostToolUse", "tool_name": "Skill", "tool_input": {"skill": "kd-dev-team:core"}, "tool_response": {}})  # 10:02
        for _ in range(3):                                                                                           # 10:03 .. 10:05
            self.ran('core/core.py" draw planning/slice-001', failed="Exit code 3\n- REFUSED: rule R2 at line 14 has no \"Wrong result\"")
        self.ran('core/core.py" draw planning/slice-001')                                                           # 10:06
        self.event({"hook_event_name": "Stop"})                                                                      # 10:07
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "Can it also take a deposit?"})                 # 10:08
        self.event({"hook_event_name": "PreCompact", "trigger": "auto"})                                             # 10:09
        self.event({"hook_event_name": "Stop"})                                                                      # 10:10
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "Go on"})                                       # 10:11
        self.event({"hook_event_name": "PostToolUse", "tool_name": "Skill", "tool_input": {"skill": "kd-dev-team:questions"}, "tool_response": {}})  # 10:12
        self.event({"hook_event_name": "Stop"})                                                                      # 10:13

    def page(self, printed):
        path = pathlib.Path(printed.strip())
        self.assertEqual(printed, path.as_posix() + "\n")
        return path, path.read_text(encoding="utf-8")

    def test_a_digest_prints_only_its_path_and_is_kept_in_the_data_folder_by_date_slice_and_kind(self):
        self.a_planning_run()
        path, _ = self.page(self.digest("--slice", "slice-001"))
        self.assertEqual(path, learn.folder_of(self.data, self.project) / "digests" / "2026-12-20-slice-001-plan.md")

    def test_what_ran_is_said_first(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        ran = text.split("## Time by stage")[0]
        for said in ("slice-001", "plan", "2026-12-20 10:00", "2026-12-20 10:13", "1 session", learn.folder_of(self.data, self.project).name):
            self.assertIn(said, ran)

    def test_time_by_stage_is_split_into_working_and_waiting_on_the_owner(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        # core: 10:02 to 10:07 and 10:08 to 10:10 working, the minute after each stop waiting, and 10:11 to 10:12 working until the next stage loads
        self.assertIn("| core | 8 | 2 |", text)
        self.assertIn("| (before any stage) | 1 | 1 |", text)
        self.assertIn("| questions | 1 | 0 |", text)

    def test_refusals_are_grouped_with_digits_and_quotes_made_alike_with_their_longest_run(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        self.assertIn('| 3 | 3, then passed | core/core.py draw | - REFUSED: rule RN at line N has no "…" |', text)

    def test_compactions_say_their_stage_and_minutes_into_the_session(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        self.assertIn("- 2026-12-20 10:09, auto, in core, 9 minutes into the session", text)

    def test_the_owners_messages_after_the_first_of_each_stage_are_listed(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        said = text.split("## What the owner said")[1].split("##")[0]
        self.assertIn("Can it also take a deposit?", said)
        self.assertNotIn("Plan the order page", said)      # it opened the stage, as "Go on" opened the questions
        self.assertNotIn("Go on", said)

    def test_the_builds_notes_gates_findings_and_red_runs_are_read_where_its_worktree_is(self):
        self.a_planning_run()
        records = self.top / "bakery-builds" / "slice-001" / "building" / "slice-001"
        (records / "read").mkdir(parents=True)
        (records / "notes.jsonl").write_text("".join(json.dumps(each) + "\n" for each in (
            {"kind": "in-the-way", "what": "check refused a lint rule the plan never named", "why": "three rounds"},
            {"kind": "chose", "what": "a date format", "why": ""})), encoding="utf-8")
        (records / "gates.json").write_text(json.dumps({"found": {"lint": {"caught": True}, "types": {"caught": False, "why": ""}}}), encoding="utf-8")
        (records / "read" / "findings.jsonl").write_text("".join(json.dumps(each) + "\n" for each in (
            {"grave": True, "place": "orders.py:12", "meets": "a deposit is counted twice", "ran": True},       # kept before the readers were marked
            {"grave": True, "place": "/order, the total", "meets": "the shade covers the accent", "ran": True, "reader": "looking"})), encoding="utf-8")
        (records / "watched.jsonl").write_text(json.dumps({"at": "2026-12-20T11:00:00Z", "head": "abcdef123", "result": "red", "round": 1,
                                                           "checks": [{"name": "unit", "bucket": "fail"}]}) + "\n", encoding="utf-8")
        (records / "smoke.jsonl").write_text("".join(json.dumps(each) + "\n" for each in (
            {"commit": "fedcba987", "address": "https://kd-shop-web.example", "passed": False, "line": "the first page answered 502"},
            {"commit": "fedcba988", "address": "https://kd-shop-web.example", "passed": True, "line": "ok"})), encoding="utf-8")
        learn.main(["note", "in-the-way", "the report named an old path", "after the merge"], environ=self.environ, out=io.StringIO(), cwd=self.project,
                   now=lambda: "2026-12-20T10:30:00Z")
        _, text = self.page(self.digest("--slice", "slice-001"))
        for said in ("in-the-way: the report named an old path (after the merge)", "build, in-the-way: check refused a lint rule the plan never named (three rounds)",
                     "types: caught False", "the readers' findings: 2 grave, 0 other", "  - orders.py:12: a deposit is counted twice",
                     "  - [looking] /order, the total: the shade covers the accent", "abcdef1, red, round 1: unit fail",
                     "- the smoke test failed at https://kd-shop-web.example, of fedcba9: the first page answered 502"):
            self.assertIn(said, text)
        self.assertNotIn("a date format", text)
        self.assertEqual(text.count("the smoke test"), 1, "a smoke test that passed is no line")

    def test_on_events_alone_it_says_in_one_line_what_it_could_not_read(self):
        self.a_planning_run()
        _, text = self.page(self.digest())
        self.assertIn("Could not read: the transcript of 1 session", text)

    def test_a_compaction_the_events_lack_is_read_from_the_transcript(self):
        self.event({"hook_event_name": "SessionStart", "source": "startup"})
        self.event({"hook_event_name": "Stop"})
        (self.top / "s1.jsonl").write_text(json.dumps({"type": "system", "subtype": "compact_boundary", "timestamp": "2026-12-20T10:00:30.000Z",
                                                       "compactMetadata": {"trigger": "auto", "preTokens": 180000}}) + "\n", encoding="utf-8")
        _, text = self.page(self.digest())
        self.assertIn("- 2026-12-20 10:00, auto, in (before any stage), 0 minutes into the session, 180000 tokens before (from the transcript)", text)
        self.assertNotIn("Could not read", text)

    def test_a_second_digest_covers_only_what_came_after_the_first(self):
        self.a_planning_run()
        self.digest("--slice", "slice-001")
        self.event({"hook_event_name": "UserPromptSubmit", "prompt": "One more thing"})
        path, text = self.page(self.digest("--slice", "slice-001"))
        self.assertNotIn("core/core.py draw", text)
        self.assertEqual(path.name, "2026-12-20-slice-001-plan-2.md")
        self.assertEqual(self.digest("--slice", "slice-001"), "")

    def test_a_run_in_a_builds_worktree_is_a_build(self):
        tree = self.top / "bakery-builds" / "slice-001"
        (tree / "building" / "slice-001").mkdir(parents=True)
        (self.project / ".git" / "worktrees" / "slice-001").mkdir(parents=True)
        (tree / ".git").write_text(f"gitdir: {(self.project / '.git' / 'worktrees' / 'slice-001').as_posix()}\n", encoding="utf-8")
        self.event({"hook_event_name": "Stop"}, cwd=tree)
        path, _ = self.page(self.digest("--slice", "slice-001"))
        self.assertTrue(path.name.endswith("-slice-001-build.md"))

    def test_with_nothing_kept_nothing_is_written_or_printed(self):
        self.assertEqual(self.digest(), "")
        self.assertFalse((self.data / "learned").exists())


class Going(Log):
    def setUp(self):
        super().setUp()
        for name, title in (("2026-12-18-slice-001-plan.md", "older"), ("2026-12-20-slice-001-build.md", "newer")):
            path = learn.folder_of(self.data, self.project) / "digests" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"# {title}\n\nfirst line of {title}\n", encoding="utf-8")

    def run_(self, *words):
        out = io.StringIO()
        self.assertEqual(learn.main(list(words), environ=self.environ, out=out), 0)
        return out.getvalue()

    def test_list_prints_every_digest_newest_first_with_its_first_lines(self):
        said = self.run_("list")
        self.assertLess(said.index("2026-12-20-slice-001-build.md"), said.index("2026-12-18-slice-001-plan.md"))
        self.assertIn("  first line of newer", said)

    def test_since_keeps_to_digests_of_that_day_or_later(self):
        self.assertNotIn("first line of older", self.run_("list", "--since", "2026-12-19"))

    def test_a_digest_marked_seen_is_listed_again_only_with_all(self):
        path = learn.folder_of(self.data, self.project) / "digests" / "2026-12-20-slice-001-build.md"
        self.run_("seen", path.as_posix())
        self.assertNotIn("first line of newer", self.run_("list"))
        self.assertIn("first line of newer", self.run_("list", "--all"))


if __name__ == "__main__":
    unittest.main()
