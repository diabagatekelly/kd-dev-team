import unittest

from standin_machine import Machine


class Report(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)

    def report(self):
        done = self.machine.run("report.sh")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return done.stdout

    def test_inside_a_vm_one_report_holds_the_machine_the_tracker_and_the_documents_in_that_order(self):
        self.machine.inside_vm()
        out = self.report()
        self.assertTrue(out.startswith("kd-dev-team: startup report\n"))
        places = [out.index(f"\n{title}\n") for title in ("Machine", "Tracker", "Documents")]
        self.assertEqual(places, sorted(places))
        self.assertIn("- this session is inside a VM", out)
        self.assertIn("- repository: none", out)
        self.assertIn("- planning folder: not chosen yet", out)

    def test_on_the_users_own_machine_the_project_is_planned_there(self):
        # Decision 79 (the owner, 2026-12-03): planning moved out of the VM, which is for the build.
        self.machine.repository("https://github.com/someone/something.git")
        self.machine.have("gh")
        self.machine.set("gh/lines", "ok\t0\t0")
        out = self.report()
        places = [out.index(f"\n{title}\n") for title in ("Machine", "Tracker", "Documents", "Kept", "Record")]
        self.assertEqual(places, sorted(places))
        self.assertIn("- this session is on the user's own machine", out)
        self.assertIn("nothing is installed and nothing is built here", out)
        self.assertIn("- planning folder: not chosen yet", out)
        self.assertNotIn("REFUSED", out)

    def test_planning_asks_nothing_of_the_vm_tool(self):
        # Whatever the tool's state: not installed, a lock off, an answer that cannot be read.
        self.machine.vm_tool(locks_off=["browser.enabled"])
        self.machine.set("sbx/garble", "version")
        out = self.report()
        self.assertNotIn("REFUSED", out)
        self.assertNotIn("lock", out)
        self.assertEqual([c for c in self.machine.calls() if c.startswith("sbx") and not c.startswith("sbx version")], [])

    def test_a_system_the_vm_tool_does_not_run_on_can_still_plan(self):
        self.machine.system("Darwin", "x86_64", macos="13.0")
        out = self.report()
        self.assertIn("- this session is on the user's own machine", out)
        self.assertNotIn("NOT supported", out)

    def test_the_report_changes_nothing(self):
        self.machine.vm_tool(locks_off=["browser.enabled"])
        self.report()
        self.assertEqual([c for c in self.machine.calls() if " set " in c or " init " in c or " allow " in c], [])

    def test_a_part_that_refuses_is_shown_and_the_rest_still_comes(self):
        self.machine.inside_vm()
        self.machine.repository("https://github.com/someone/something.git")
        self.machine.have("gh")
        self.machine.set("gh/lines", "not the answer expected")
        out = self.report()
        self.assertIn("- REFUSED:", out)
        self.assertIn("- planning folder: not chosen yet", out)
        self.assertIn("Startup could not read everything: see REFUSED above.", out)

    def test_a_part_that_refuses_is_shown_on_the_users_own_machine_too(self):
        self.machine.repository("https://github.com/someone/something.git")
        self.machine.have("gh")
        self.machine.set("gh/lines", "not the answer expected")
        out = self.report()
        self.assertIn("- REFUSED:", out)
        self.assertIn("Startup could not read everything: see REFUSED above.", out)

    def test_a_report_with_nothing_refused_does_not_say_so(self):
        self.machine.vm_tool()
        self.assertNotIn("REFUSED", self.report())

    def test_the_report_stays_under_the_size_a_session_is_given_whole(self):
        self.machine.vm_tool(locks_off=["browser.enabled"], vms=["a", "b"])
        self.assertLess(len(self.report()), 10000)


if __name__ == "__main__":
    unittest.main()
