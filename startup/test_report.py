import unittest

from standin_machine import Machine


class Report(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)

    def report(self):
        done = self.machine.run("report.sh")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return done.stdout

    def test_on_the_users_own_machine_the_project_is_planned_there(self):
        # Decision 79 (the owner, 2026-12-03): a project is planned where the session is.
        self.machine.repository("https://github.com/someone/something.git")
        self.machine.have("gh")
        self.machine.set("gh/lines", "ok\t0\t0")
        out = self.report()
        self.assertTrue(out.startswith("kd-dev-team: startup report\n"))
        places = [out.index(f"\n{title}\n") for title in ("Machine", "Tracker", "Documents", "Kept", "Record")]
        self.assertEqual(places, sorted(places))
        self.assertIn("- this session is on the user's own machine", out)
        self.assertIn("nothing is installed and nothing is built here", out)
        self.assertIn("- planning folder: not chosen yet", out)
        self.assertNotIn("REFUSED", out)

    def test_a_part_that_refuses_is_shown_and_the_rest_still_comes(self):
        self.machine.repository("https://github.com/someone/something.git")
        self.machine.have("gh")
        self.machine.set("gh/lines", "not the answer expected")
        out = self.report()
        self.assertIn("- REFUSED:", out)
        self.assertIn("- planning folder: not chosen yet", out)
        self.assertIn("Startup could not read everything: see REFUSED above.", out)

    def test_a_report_with_nothing_refused_does_not_say_so(self):
        self.assertNotIn("REFUSED", self.report())

    def test_the_report_stays_under_the_size_a_session_is_given_whole(self):
        self.assertLess(len(self.report()), 10000)


if __name__ == "__main__":
    unittest.main()
