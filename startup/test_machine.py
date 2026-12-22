import unittest

from standin_machine import Machine


class Here(unittest.TestCase):
    def test_the_project_is_planned_here_and_built_in_a_worktree_of_it(self):
        done = Machine(self).run("machine.sh", "here")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(done.stdout.splitlines()[0], "- this session is on the user's own machine, in the project's own folder: the project is planned here")
        self.assertIn("A build runs in a git worktree of the project, beside it, made then with the user's yes", done.stdout)
        self.assertNotIn("VM", done.stdout)

    def test_another_word_is_refused_with_the_usage(self):
        done = Machine(self).run("machine.sh", "inspect")
        self.assertEqual(done.returncode, 2)
        self.assertIn("machine.sh here", done.stdout)


if __name__ == "__main__":
    unittest.main()
