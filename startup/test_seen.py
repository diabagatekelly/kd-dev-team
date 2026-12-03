"""The copier: inside a VM given a folder of the user's machine, what changed in the planning folder is copied there."""
import os
import time
import unittest

from standin_machine import Machine


class Seen(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.repository()

    def copy(self):
        done = self.machine.run("seen.sh")
        self.assertEqual((done.returncode, done.stdout, done.stderr), (0, "", ""))

    def planned(self, folder="planning"):
        done = self.machine.run("stage.sh", "remember", folder)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_every_document_of_the_planning_folder_is_copied_with_its_folders(self):
        seen = self.machine.shared_folder()
        self.planned()
        self.machine.document("000_problem.md")
        self.machine.document("slice-001/005_approach.md")
        self.copy()
        self.assertEqual((seen / "000_problem.md").read_text(encoding="utf-8"), "A document.\n")
        self.assertTrue((seen / "slice-001" / "005_approach.md").is_file())

    def test_a_folder_remembered_by_a_shell_told_of_no_data_folder_is_still_copied(self):
        # The owner's own session, 2026-12-03: the plugin was installed in a running session, so no startup hook had
        # kept the data folder's path; the session's shell remembered the folder under the home folder, every hook
        # looked in the data folder, and nothing was copied or committed all session.
        seen = self.machine.shared_folder()
        done = self.machine.run("stage.sh", "remember", "planning", env_={"CLAUDE_PLUGIN_DATA": None})
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.machine.document("000_problem.md")
        self.copy()
        self.assertTrue((seen / "000_problem.md").is_file())

    def test_a_folder_remembered_by_a_hook_is_found_by_a_shell_told_of_no_data_folder(self):
        self.planned()
        (self.machine.root / ".kd-dev-team").mkdir(exist_ok=True)
        (self.machine.root / ".kd-dev-team" / "data-folder").write_text(self.machine.data.as_posix() + "\n", encoding="utf-8")
        found = self.machine.run("stage.sh", "folder", env_={"CLAUDE_PLUGIN_DATA": None}).stdout.strip()
        self.assertTrue(found.endswith("/planning"), found)

    def test_a_folder_of_another_name_is_copied_as_the_planning_folder(self):
        seen = self.machine.shared_folder()
        self.planned("docs/plan")
        self.machine.document("000_problem.md", folder="docs/plan")
        self.copy()
        self.assertTrue((seen / "000_problem.md").is_file())

    def test_only_what_changed_since_the_last_copy_is_copied_again(self):
        seen = self.machine.shared_folder()
        self.planned()
        self.machine.document("000_problem.md")
        self.machine.document("001_scope-map.md")
        self.copy()
        for name in ("000_problem.md", "001_scope-map.md"):
            (seen / name).write_text("The copy, changed by hand.\n", encoding="utf-8")
        later = time.time() + 5
        path = self.machine.project / "planning" / "001_scope-map.md"
        path.write_text("Written again.\n", encoding="utf-8")
        os.utime(path, (later, later))
        self.copy()
        self.assertEqual((seen / "000_problem.md").read_text(encoding="utf-8"), "The copy, changed by hand.\n")
        self.assertEqual((seen / "001_scope-map.md").read_text(encoding="utf-8"), "Written again.\n")

    def test_with_no_folder_to_copy_to_nothing_is_done(self):
        self.planned()
        self.machine.document("000_problem.md")
        self.copy()
        self.assertFalse((self.machine.state / "sys" / "seen").exists())

    def test_with_no_planning_folder_chosen_nothing_is_copied(self):
        seen = self.machine.shared_folder()
        self.machine.document("000_problem.md")
        self.copy()
        self.assertEqual(sorted(p.name for p in seen.iterdir()), [".where"])


class Folder(unittest.TestCase):
    def test_the_planning_folder_is_printed_by_its_full_path_and_nothing_where_none_is_chosen(self):
        machine = Machine(self)
        machine.repository()
        self.assertEqual(machine.run("stage.sh", "folder").stdout, "")
        machine.run("stage.sh", "remember", "planning")
        self.assertTrue(machine.run("stage.sh", "folder").stdout.strip().endswith("/planning"))


if __name__ == "__main__":
    unittest.main()
