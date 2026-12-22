"""A pause part-way through a stage, and what the report says of how the planning is kept."""
import unittest

from standin_machine import Machine


class Keep(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.repository()
        self.machine.run("stage.sh", "remember", "planning")
        self.machine.document("000_problem.md")

    def keep(self, word):
        return self.machine.run("keep.sh", word)

    def test_nothing_is_committed_as_it_goes_and_no_address_is_asked_for(self):
        said = self.keep("state").stdout
        # The user's own folder and branch: nothing is committed as it goes, and no address is asked for.
        self.assertIn("nothing is committed as they are written", said)
        self.assertNotIn("address to commit as", said)
        self.assertIn('keep.sh" pause', said)

    def test_a_pause_keeps_the_handoff_and_says_how_to_come_back(self):
        handoff = self.machine.project / "planning" / "handoff.md"
        handoff.write_text("# Handoff\n\nStage in hand: the scope map.\n", encoding="utf-8")
        done = self.keep("pause")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- paused: planning/handoff.md holds the stage in hand", done.stdout)
        for said in (done.stdout, handoff.read_text(encoding="utf-8")):
            self.assertIn("/kd-dev-team:start", said)
        self.keep("pause")
        self.assertEqual(handoff.read_text(encoding="utf-8").count("## Coming back"), 1)
        self.assertIn("a handoff is here from a pause", self.keep("state").stdout)

    def test_a_pause_with_no_handoff_written_is_refused(self):
        done = self.keep("pause")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: there is no planning/handoff.md", done.stdout)

    def test_a_handoff_left_by_a_pause_is_shown_whole_in_the_report(self):
        (self.machine.project / "planning" / "handoff.md").write_text(
            "# Handoff\n\n- Decided so far: the organiser alone.\n\n## Coming back\n\n- a session started in this project's folder\n", encoding="utf-8")
        said = self.machine.run("report.sh").stdout
        self.assertIn("\nKept\n", said)
        self.assertIn("- a handoff is here from a pause (planning/handoff.md): the stage in hand goes on from it", said)
        # Shown whole but for the way back: a session trusts the report and opens no file (met in the evaluation, 2026-12-01).
        self.assertIn("    | - Decided so far: the organiser alone.", said)
        self.assertNotIn("| - a session started", said)
        self.assertIn("- told to stop or pause: write planning/handoff.md", said)
        # A session's own shell has no data folder named: the command carries it (met in the evaluation, 2026-12-01).
        self.assertIn(f'then: CLAUDE_PLUGIN_DATA="{self.machine.data.as_posix()}" sh "', said)


if __name__ == "__main__":
    unittest.main()
