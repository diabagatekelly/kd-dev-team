"""Showing the user a page of the plan by a link: what is served and with which header, what is not, the links, starting and stopping. No model."""
import http.client
import io
import os
import pathlib
import socket
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import show  # noqa: E402


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


class Shown(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        top = pathlib.Path(self._tmp.name).resolve()
        self.planning, self.folder = top / "planning", top / "planning" / "slice-001"
        (self.folder / "011_screens").mkdir(parents=True)
        (self.folder / "011_screens" / "renew.html").write_text("<h1>Renew</h1><script>fetch('https://elsewhere.example')</script>", encoding="utf-8")
        (self.folder / "011_screens" / "office empty.html").write_text("<h1>None</h1>", encoding="utf-8")
        (self.folder / "008_answers.md").write_text("# Answers\n", encoding="utf-8")
        (self.planning / "direction-a.html").write_text("<h1>A</h1>", encoding="utf-8")
        (top / "secret.html").write_text("outside the plan", encoding="utf-8")
        self._home = show.HOME
        show.HOME = top / "home"
        show.HOME.mkdir()
        self.addCleanup(setattr, show, "HOME", self._home)

    def serve(self):
        server = show.Server(("127.0.0.1", 0), show.handler(self.planning))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        return server.server_address[1]

    def get(self, port, path, method="GET"):
        connection = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
        self.addCleanup(connection.close)
        connection.request(method, path)
        reply = connection.getresponse()
        return reply.status, dict(reply.getheaders()), reply.read()

    def test_a_page_is_served_with_a_header_that_lets_it_run_and_fetch_nothing(self):
        status, headers, body = self.get(self.serve(), "/slice-001/011_screens/renew.html")
        self.assertEqual(status, 200)
        self.assertIn(b"<h1>Renew</h1>", body)
        policy = headers["Content-Security-Policy"]
        self.assertIn("default-src 'none'", policy)
        self.assertNotIn("script-src", policy)   # so no script runs: the default is none
        self.assertNotIn("connect-src", policy)
        self.assertIn("form-action 'none'", policy)
        self.assertEqual(headers["X-Content-Type-Options"], "nosniff")

    def test_a_name_with_a_space_is_served(self):
        self.assertEqual(self.get(self.serve(), "/slice-001/011_screens/office%20empty.html")[0], 200)

    def test_a_document_of_the_plan_is_not_served_nor_a_folder_listed(self):
        port = self.serve()
        self.assertEqual(self.get(port, "/slice-001/008_answers.md")[0], 404)
        self.assertEqual(self.get(port, "/")[0], 404)
        self.assertEqual(self.get(port, "/slice-001/011_screens/")[0], 404)

    def test_nothing_outside_the_planning_folder_is_served(self):
        port = self.serve()
        self.assertEqual(self.get(port, "/../secret.html")[0], 404)
        self.assertEqual(self.get(port, "/slice-001/%2e%2e/%2e%2e/secret.html")[0], 404)

    def test_nothing_is_taken_in(self):
        self.assertEqual(self.get(self.serve(), "/slice-001/011_screens/renew.html", "POST")[0], 405)

    def test_with_no_way_to_the_users_browser_no_link_is_given_and_the_command_is_said(self):
        said = io.StringIO()
        with mock.patch.object(show, "in_a_vm", lambda: True):
            self.assertEqual(show.main(["links", str(self.folder)], said), 1)
        self.assertIn("machine.sh door", said.getvalue())
        self.assertNotIn("http://", said.getvalue())

    def test_on_the_users_own_machine_the_links_are_to_the_port_served_there(self):
        # Decision 79: nothing is published and no command is the user's to run.
        said = io.StringIO()
        with mock.patch.object(show, "in_a_vm", lambda: False), mock.patch.dict(os.environ, {"KD_SHOW_PORT": "8791"}):
            self.assertEqual(show.main(["links", str(self.folder)], said), 0, said.getvalue())
        self.assertIn("- http://localhost:8791/", said.getvalue())
        self.assertNotIn("machine.sh", said.getvalue())

    def test_the_links_use_the_users_port_and_name_the_directions_and_every_page_of_the_slice(self):
        (show.HOME / "shown-at").write_text("8770\n", encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(show.main(["links", str(self.folder)], said), 0)
        for each in ("- http://localhost:8770/direction-a.html", "- http://localhost:8770/slice-001/011_screens/renew.html",
                     "- http://localhost:8770/slice-001/011_screens/office%20empty.html"):
            self.assertIn(each, said.getvalue())
        self.assertNotIn("answers", said.getvalue())

    def test_a_scenarios_made_up_machine_says_its_own_port(self):
        state = self.planning.parent / ".cache" / "machine"
        state.mkdir(parents=True)
        (state / "shown-at").write_text("8765\n", encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(show.main(["links", str(self.folder)], said), 0)
        self.assertIn("- http://localhost:8765/direction-a.html", said.getvalue())

    def test_only_the_pages_named_are_linked_and_none_outside_the_plan(self):
        (show.HOME / "shown-at").write_text("8770\n", encoding="utf-8")
        said = io.StringIO()
        show.main(["links", str(self.folder), "direction-a.html", "../../secret.html"], said)
        self.assertIn("direction-a.html", said.getvalue())
        self.assertNotIn("renew", said.getvalue())
        self.assertNotIn("secret", said.getvalue())

    @unittest.skipIf(sys.platform == "win32", "the pages are served inside the VM, which is Linux")
    def test_started_it_serves_until_stopped(self):
        (show.HOME / "shown-at").write_text("8770\n", encoding="utf-8")
        port = free_port()
        os.environ["KD_SHOW_PORT"] = str(port)
        self.addCleanup(os.environ.pop, "KD_SHOW_PORT", None)
        self.addCleanup(show.stop, io.StringIO())
        said = io.StringIO()
        self.assertEqual(show.main(["start", str(self.folder)], said), 0, said.getvalue())
        self.assertIn("served until `stop`", said.getvalue())
        for _ in range(40):
            try:
                status = self.get(port, "/direction-a.html")[0]
                break
            except OSError:
                time.sleep(0.1)
        self.assertEqual(status, 200)
        said = io.StringIO()
        show.main(["stop"], said)
        self.assertIn("no longer serving", said.getvalue())
        time.sleep(0.3)
        with self.assertRaises(OSError):
            self.get(port, "/direction-a.html")



class NoSuchFolder(unittest.TestCase):
    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        # Met in a third of the runs of 2026-12-05: the shell had moved into the planning folder, the command was given from the
        # project's folder, and the script said a stage was missing where the folder was simply not found.
        with tempfile.TemporaryDirectory() as project:
            planning = pathlib.Path(project).resolve() / "planning"
            (planning / "slice-001").mkdir(parents=True)
            here = os.getcwd()
            os.chdir(planning)
            try:
                for arguments in (("links", "planning/slice-001"), ("start", "planning/slice-001")):
                    said = io.StringIO()
                    self.assertEqual(show.main([*arguments], said), 1, arguments)
                    self.assertEqual(said.getvalue(), f"there is no folder 'planning/slice-001' from where this shell is ({pathlib.Path.cwd()}): no stage is missing "
                                     "for that. The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.\n")
            finally:
                os.chdir(here)


if __name__ == "__main__":
    unittest.main()
