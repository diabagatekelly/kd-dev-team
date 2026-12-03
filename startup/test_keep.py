"""Keeping the planning as it goes: a commit at the end of every turn inside the VM, and a pause."""
import subprocess
import unittest

from standin_machine import Machine


class Keep(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.inside_vm()
        self.machine.repository()
        self.git("symbolic-ref", "HEAD", "refs/heads/main")
        self.git("config", "core.autocrlf", "false")
        self.machine.run("stage.sh", "remember", "planning")
        self.machine.document("000_problem.md")

    def git(self, *arguments):
        return subprocess.run(["git", *arguments], cwd=self.machine.project, check=True, capture_output=True,
                              text=True, encoding="utf-8").stdout

    def address(self):
        self.git("config", "user.email", "someone@example.org")

    def keep(self, word):
        return self.machine.run("keep.sh", word)

    def test_with_no_address_nothing_is_committed_and_the_report_says_to_ask_once(self):
        done = self.keep("commit")
        self.assertEqual(done.returncode, 0)
        self.assertIn("- not committed: this copy has no address to commit as", done.stdout)
        said = self.keep("state").stdout
        self.assertIn("- the planning is not committed yet: this copy has no address to commit as: ask the user once", said)
        # Met on the owner's first plan: their own mail address was offered unasked, and GitHub refused the push that carried it.
        self.assertIn("Offer no address of theirs that they did not give here", said)
        self.assertIn("users.noreply.github.com", said)
        self.assertIn("git config user.email ADDRESS", said)

    def test_the_first_commit_starts_the_repository_and_puts_the_planning_on_a_branch_of_its_own(self):
        self.address()
        (self.machine.project / ".gitignore").write_text(".venv/\n", encoding="utf-8")
        (self.machine.project / "app.py").write_text("print('not the plan')\n", encoding="utf-8")
        done = self.keep("commit")
        self.assertEqual((done.returncode, done.stdout), (0, ""), done.stderr)
        self.assertEqual(self.git("symbolic-ref", "--short", "HEAD").strip(), "plan/drafting")
        self.assertEqual(self.git("ls-tree", "-r", "--name-only", "main").split(), [".gitignore"])
        self.assertEqual(self.git("ls-tree", "-r", "--name-only", "HEAD").split(), [".gitignore", "planning/000_problem.md"])
        self.assertEqual(self.git("log", "-1", "--format=%s").strip(), "Planning as it stands: 000_problem.md")
        self.assertIn("app.py", self.git("status", "--porcelain"))

    def test_each_later_change_is_one_more_commit_and_no_change_is_none(self):
        self.address()
        self.keep("commit")
        before = self.git("rev-parse", "HEAD")
        self.keep("commit")
        self.assertEqual(self.git("rev-parse", "HEAD"), before)
        self.machine.document("slice-001/004_slice.md")
        self.keep("commit")
        self.assertEqual(self.git("log", "-1", "--format=%s").strip(), "Planning as it stands: slice-001/")
        self.assertEqual(self.git("rev-list", "--count", "HEAD").strip(), "3")

    def test_a_branch_of_other_work_is_never_left(self):
        self.address()
        self.keep("commit")
        self.git("checkout", "-q", "-b", "slice-001-build", "main")
        self.machine.document("001_scope-map.md")
        done = self.keep("commit")
        self.assertIn("- not committed: this copy is on the branch slice-001-build", done.stdout)
        self.assertEqual(self.git("symbolic-ref", "--short", "HEAD").strip(), "slice-001-build")

    def test_outside_the_vm_nothing_is_committed(self):
        machine = Machine(self)
        machine.repository()
        machine.run("stage.sh", "remember", "planning")
        machine.document("000_problem.md")
        done = machine.run("keep.sh", "commit")
        self.assertEqual((done.returncode, done.stdout), (0, ""))
        import subprocess
        self.assertEqual(subprocess.run(["git", "status", "--porcelain"], cwd=machine.project, capture_output=True, text=True).stdout[:2], "??")
        said = machine.run("keep.sh", "state").stdout
        # The user's own folder and branch: nothing is committed as it goes, and no address is asked for.
        self.assertIn("nothing is committed as they are written", said)
        self.assertNotIn("ask the user once for the address", said)
        self.assertIn('keep.sh" pause', said)

    def test_a_pause_on_the_users_own_machine_keeps_the_handoff_and_names_no_vm(self):
        machine = Machine(self)
        machine.repository()
        machine.run("stage.sh", "remember", "planning")
        machine.document("handoff.md")
        done = machine.run("keep.sh", "pause")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- paused: planning/handoff.md holds the stage in hand", done.stdout)
        self.assertIn("/kd-dev-team:start", done.stdout)
        self.assertNotIn("sbx", done.stdout)
        self.assertNotIn("sbx", (machine.project / "planning" / "handoff.md").read_text(encoding="utf-8"))
        self.assertIn("a handoff is here from a pause", machine.run("keep.sh", "state").stdout)

    def test_a_pause_with_no_handoff_written_is_refused(self):
        self.address()
        done = self.keep("pause")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: there is no planning/handoff.md", done.stdout)

    def test_a_pause_adds_how_to_stop_and_come_back_commits_and_says_both(self):
        self.address()
        handoff = self.machine.project / "planning" / "handoff.md"
        handoff.write_text("# Handoff\n\nStage in hand: the scope map.\n", encoding="utf-8")
        done = self.keep("pause")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        name = self.machine.run("machine.sh", "name").stdout.strip()
        for said in (done.stdout, handoff.read_text(encoding="utf-8")):
            self.assertIn(f"sbx stop {name}", said)
            self.assertIn(f"sbx run --name {name}", said)
            self.assertIn("/kd-dev-team:start", said)
        self.assertIn("planning/handoff.md", self.git("ls-tree", "-r", "--name-only", "HEAD"))
        self.assertEqual(self.git("status", "--porcelain", "--", "planning"), "")
        self.keep("pause")
        self.assertEqual(handoff.read_text(encoding="utf-8").count("## Coming back"), 1)

    def test_a_pause_that_cannot_commit_says_so_and_still_gives_the_way_back(self):
        # Met in the evaluation, 2026-12-01: the pause said "is committed" where nothing could be.
        (self.machine.project / "planning" / "handoff.md").write_text("# Handoff\n", encoding="utf-8")
        done = self.keep("pause")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- paused, and not committed: planning/handoff.md", done.stdout)
        self.assertNotIn("is committed", done.stdout)
        self.assertIn("sbx stop ", done.stdout)
        self.assertIn("sbx run --name ", done.stdout)

    def test_a_name_that_answers_command_not_found_is_not_the_vm_tool(self):
        # Met in the evaluation, 2026-12-01: a stand-in under the tool's name made the session look outside its VM.
        absent = self.machine.bin / "sbx"
        absent.write_text("#!/bin/sh\necho 'sbx: command not found' >&2\nexit 127\n", encoding="utf-8")
        absent.chmod(0o755)
        self.assertEqual(self.machine.run("machine.sh", "where").stdout.strip(), "inside")

    def test_a_handoff_left_by_a_pause_is_shown_whole_in_the_report(self):
        self.address()
        (self.machine.project / "planning" / "handoff.md").write_text(
            "# Handoff\n\n- Decided so far: the organiser alone.\n\n## Coming back\n\n- sbx stop x\n", encoding="utf-8")
        said = self.machine.run("report.sh").stdout
        self.assertIn("\nKept\n", said)
        self.assertIn("- a handoff is here from a pause (planning/handoff.md): the stage in hand goes on from it", said)
        # Shown whole but for the way back: a session trusts the report and opens no file (met in the evaluation, 2026-12-01).
        self.assertIn("    | - Decided so far: the organiser alone.", said)
        self.assertNotIn("| - sbx stop x", said)
        self.assertIn("- told to stop or pause: write planning/handoff.md", said)
        # A session's own shell has no data folder named: the command carries it (met in the evaluation, 2026-12-01).
        self.assertIn(f'then: CLAUDE_PLUGIN_DATA="{self.machine.data.as_posix()}" sh "', said)


class Outside(unittest.TestCase):
    def test_on_the_users_own_machine_a_paused_project_is_said_with_its_handoff(self):
        machine = Machine(self)
        machine.repository()
        name = machine.run("machine.sh", "name").stdout.strip()
        machine.vm_tool(vms=[name])
        self.assertNotIn("paused", machine.run("machine.sh", "inspect").stdout)
        copies = machine.root / "project-planning"
        copies.mkdir()
        (copies / "handoff.md").write_text("# Handoff\n", encoding="utf-8")
        said = machine.run("machine.sh", "inspect").stdout
        self.assertIn("- this project was paused part-way through a stage: its handoff is ", said)
        self.assertIn(f"sbx run --name {name}", said)


if __name__ == "__main__":
    unittest.main()
