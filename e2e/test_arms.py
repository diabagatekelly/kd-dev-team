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
            return 0, "step 1: 10/15\nstep 2: 12/21\npassed 22/36\n"
        return 0, ""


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


if __name__ == "__main__":
    unittest.main()
