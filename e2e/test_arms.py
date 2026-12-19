"""The four arms' runner: each arm's commands in order, and the measures read from made-up records and a made-up repository. Nothing is paid: the
runner's one seam is stood in for, and no session is started.

    python3 -I -m unittest -q
"""
import importlib.util
import json
import pathlib
import shutil
import subprocess
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("arms", HERE / "arms.py")
arms = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(arms)


class StandIn(arms.Runner):
    """Every command kept; the place laid for real (no session, no network), every other answered."""

    def __init__(self, out):
        super().__init__(out)
        self.asked = []

    def run(self, words, at, given=None, environ=None, timeout=None):
        self.asked.append((words, given))
        if isinstance(words, list) and (words[:1] == ["git"] or any(str(each).endswith("starting_place.py") for each in words)):
            return super().run(words, at, given, environ, timeout)
        if isinstance(words, list) and any(str(each).endswith("measure.py") for each in words):
            return 0, self.measured
        if words == "the session":
            return 0, self.sessions.pop(0) if self.sessions else ""
        if isinstance(words, list) and any(str(each).endswith("conduct.py") for each in words):
            return 1, f"the conductor's words for {words[3]}"
        return 0, ""

    measured = "step 1: 10/15\nstep 2: 12/21\npassed 22/36\n"
    sessions = []


class Arms(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="kd-arms-"))
        self.addCleanup(shutil.rmtree, self.top, True)

    def test_each_arm_with_a_register_is_conducted_then_ended_and_measured_twice(self):
        runner = StandIn(self.top / "drafted")        # its log is kept in the run's folder, which the run makes
        measures = arms.run_arm("principles", self.top / "drafted", "/the/clone", "the session", None, runner)
        conducted = [words[3:5] for words, _given in runner.asked if isinstance(words, list) and str(words[2:3]).endswith("conduct.py']")]
        self.assertEqual([each[0] for each in conducted], ["step0", "cut", "run", "end"])
        run = next(words for words, _given in runner.asked if isinstance(words, list) and "run" in words and "--way" in words)
        self.assertEqual(run[-2:], ["--way", "principles"])
        self.assertEqual(measures["after steps"]["held-out"], (22, 36))
        self.assertIn("after fixes", measures)
        self.assertEqual(json.loads((self.top / "drafted" / "measures.json").read_text(encoding="utf-8"))["arm"], "principles")

    def test_the_bare_arm_is_one_session_handed_the_paragraph_and_nothing_of_the_build(self):
        runner = StandIn(self.top / "bare")
        measures = arms.run_arm("bare", self.top / "bare", "/the/clone", "the session", None, runner)
        sessions = [(words, given) for words, given in runner.asked if words == "the session"]
        self.assertEqual(len(sessions), 1)
        self.assertEqual(sessions[0][1], arms.BARE)
        self.assertFalse([words for words, _given in runner.asked if isinstance(words, list) and any("conduct.py" in str(each) for each in words)])
        self.assertNotIn("after fixes", measures)

    def test_the_lines_and_the_records_are_read(self):
        project = self.top / "p"
        project.mkdir()
        for words in (["init", "-q", "-b", "main"], ["config", "user.email", "a@example.org"], ["config", "user.name", "A"]):
            subprocess.run(["git", "-C", str(project), *words], check=True)
        (project / "plan.md").write_text("plan\n")
        subprocess.run(["git", "-C", str(project), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(project), "commit", "-q", "-m", "plan"], check=True)
        base = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        (project / "src").mkdir()
        (project / "src" / "till.js").write_text("a\nb\nc\n")
        (project / "tests").mkdir()
        (project / "tests" / "till.test.js").write_text("t\n")
        subprocess.run(["git", "-C", str(project), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(project), "commit", "-q", "-m", "built"], check=True)
        self.assertEqual(arms.lines_added(arms.Runner(self.top), project, base), {"product": 3, "tests": 1})
        made = project / "building" / "slice-001"
        (made / "sessions" / "step-1" / "1").mkdir(parents=True)
        (made / "sessions" / "step-1" / "1" / "record.jsonl").write_text('{"type":"assistant"}\n{"type":"result","total_cost_usd":1.25,"duration_ms":600000}\n')
        (made / "audit-1.json").write_text(json.dumps({"findings": [1, 2, 3]}))
        self.assertEqual(arms.by_stage(made), {"step-1": {"usd": 1.25, "minutes": 10.0}})
        self.assertEqual(arms.audit_findings(made), 3)
        self.assertIsNone(arms.held_out("nothing measured"))
        self.assertEqual(arms.held_out_why("not measured: the build has no entry subscriber-link, office-link: it is not a build of step 1 or later"),
                         "the build has no entry subscriber-link, office-link: it is not a build of step 1 or later")

    def test_only_source_is_counted_the_lockfile_configs_and_the_workflow_left_out(self):
        project = self.top / "q"
        project.mkdir()
        for words in (["init", "-q", "-b", "main"], ["config", "user.email", "a@example.org"], ["config", "user.name", "A"]):
            subprocess.run(["git", "-C", str(project), *words], check=True)
        (project / "plan.md").write_text("plan\n")
        subprocess.run(["git", "-C", str(project), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(project), "commit", "-q", "-m", "plan"], check=True)
        base = subprocess.run(["git", "-C", str(project), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        for path, text in {"package-lock.json": "x\n" * 50, "eslint.config.js": "x\n" * 5, "playwright.config.js": "x\n" * 4,
                           ".github/workflows/check.yml": "x\n" * 6, "src/server.js": "a\nb\n", "tests/server.test.js": "t\n"}.items():
            (project / path).parent.mkdir(parents=True, exist_ok=True)
            (project / path).write_text(text)
        subprocess.run(["git", "-C", str(project), "add", "-A"], check=True)
        subprocess.run(["git", "-C", str(project), "commit", "-q", "-m", "built"], check=True)
        self.assertEqual(arms.lines_added(arms.Runner(self.top), project, base), {"product": 2, "tests": 1})

    def test_a_session_cut_at_its_ceiling_is_counted_by_its_record_and_said_estimated(self):
        folder = self.top / "s"
        folder.mkdir()
        (folder / "began.json").write_text('{"began": "2026-12-19T10:00:00Z"}')
        record = folder / "record.jsonl"
        record.write_text('{"type":"assistant","message":{"usage":{"input_tokens":1000000,"output_tokens":100000,"cache_read_input_tokens":0,'
                          '"cache_creation_input_tokens":0}}}\n')
        import calendar, os, time
        then = calendar.timegm(time.strptime("2026-12-19T10:30:00Z", "%Y-%m-%dT%H:%M:%SZ"))
        os.utime(record, (then, then))
        self.assertEqual(arms.spent(record), (4.5, 30.0, True))

    def test_each_stage_kept_bare_started_again_while_it_says_more_a_stop_and_no_end(self):
        runner = StandIn(self.top / "bare")
        runner.sessions = ['{"type":"result","result":"steps 1 and 2 built\\nMORE","total_cost_usd":2.5,"duration_ms":60000}',
                           '{"type":"result","result":"all built\\nDONE","total_cost_usd":1.0,"duration_ms":60000}']
        measures = arms.run_arm("bare", self.top / "bare", "/c", "the session", None, runner)
        self.assertEqual(measures["after steps"]["by stage"]["session"], {"usd": 3.5, "minutes": 2.0, "sessions": 2})
        self.assertIn("{tickets} and {people}", arms.BARE)
        self.assertIn("the whole slice", arms.BARE)
        runner = StandIn(self.top / "stopped")
        runner.sessions = ['{"type":"result","result":"MORE","total_cost_usd":9.0,"duration_ms":60000}'] * 3
        measures = arms.run_arm("bare", self.top / "stopped", "/c", "the session", None, runner, stop_at=5)
        self.assertIn("stopped after bare's session 1: $9.0 spent", measures["stopped"])
        self.assertTrue((self.top / "stopped" / "measures.json").is_file(), "written though stopped")
        runner = StandIn(self.top / "drafted")
        measures = arms.run_arm("drafted", self.top / "drafted", "/c", "the session", None, runner, end=False)
        self.assertEqual((self.top / "drafted" / "cut.out").read_text(), "the conductor's words for cut")
        self.assertNotIn("after fixes", measures)
        runner.measured = "not measured: the build has no entry subscriber-link: it is not a build of step 1 or later\n"
        self.assertEqual(arms.measure(runner, self.top / "drafted" / "project", "HEAD", None, "")["held-out why"],
                         "the build has no entry subscriber-link: it is not a build of step 1 or later")

    def test_current_is_given_once_more_where_its_session_ended_at_once_having_committed_nothing(self):
        made = self.top / "m"
        made.mkdir()
        (made / "conducted.json").write_text('{"steps": {"1": {"session": {"seconds": 12}}}}')
        (made / "register.json").write_text('{"steps": {"1": {"commit": ""}}}')
        self.assertTrue(arms.once_more(None, None, made))
        (made / "register.json").write_text('{"steps": {"1": {"commit": "abc"}}}')
        self.assertFalse(arms.once_more(None, None, made))


if __name__ == "__main__":
    unittest.main()
