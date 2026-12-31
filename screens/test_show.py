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

    def test_a_typefaces_file_beside_the_design_system_is_served_and_the_page_may_draw_in_it(self):
        (self.planning / "fonts").mkdir()
        (self.planning / "fonts" / "script.woff2").write_bytes(b"wOF2")
        status, headers, body = self.get(self.serve(), "/fonts/script.woff2")
        self.assertEqual((status, headers["Content-Type"], body), (200, "font/woff2", b"wOF2"))
        self.assertIn("font-src 'self'", headers["Content-Security-Policy"])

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

    def test_on_the_users_own_machine_the_links_are_to_the_port_served_there(self):
        # Decision 79: nothing is published and no command is the user's to run.
        said = io.StringIO()
        with mock.patch.dict(os.environ, {"KD_SHOW_PORT": "8791"}):
            self.assertEqual(show.main(["links", str(self.folder)], said), 0, said.getvalue())
        self.assertIn("- http://localhost:8791/", said.getvalue())
        self.assertNotIn("machine.sh", said.getvalue())

    def test_the_links_use_the_users_port_and_name_the_directions_and_every_page_of_the_slice(self):
        said = io.StringIO()
        with mock.patch.dict(os.environ, {"KD_SHOW_PORT": "8770"}):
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
        said = io.StringIO()
        show.main(["links", str(self.folder), "direction-a.html", "../../secret.html"], said)
        self.assertIn("direction-a.html", said.getvalue())
        self.assertNotIn("renew", said.getvalue())
        self.assertNotIn("secret", said.getvalue())

    @unittest.skipIf(sys.platform == "win32", "the server is started in a session of its own and stopped by a signal, as Linux and macOS do")
    def test_started_it_serves_until_stopped(self):
        port = free_port()
        os.environ["KD_SHOW_PORT"] = str(port)
        self.addCleanup(os.environ.pop, "KD_SHOW_PORT", None)
        self.addCleanup(show.stop, io.StringIO())
        said = io.StringIO()
        self.assertEqual(show.main(["start", str(self.folder), "--here"], said), 0, said.getvalue())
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


    @unittest.skipIf(sys.platform == "win32", "the server is started in a session of its own and stopped by a signal, as Linux and macOS do")
    def test_two_projects_each_have_a_server_and_a_port_of_their_own_and_stopping_one_leaves_the_other(self):
        # Real use, 30 December 2026: a second project's session stopped the first one's pages and took the port, so the owner's link
        # answered not found.
        other = pathlib.Path(self._tmp.name).resolve() / "another" / "planning" / "slice-001"
        (other / "011_screens").mkdir(parents=True)
        (other / "011_screens" / "start.html").write_text("<h1>Another</h1>", encoding="utf-8")
        self.addCleanup(show.stop_one, other.parent)
        self.addCleanup(show.stop_one, self.planning)
        first, second = io.StringIO(), io.StringIO()
        self.assertEqual(show.main(["start", str(self.folder), "--here"], first), 0, first.getvalue())
        self.assertEqual(show.main(["start", str(other), "--here"], second), 0, second.getvalue())
        ports = [int(said.getvalue().split("http://localhost:", 1)[1].split("/", 1)[0]) for said in (first, second)]
        self.assertNotEqual(ports[0], ports[1])
        self.assertEqual(self.get(ports[0], "/direction-a.html")[0], 200, "the first project's link still opens")
        self.assertEqual(self.get(ports[1], "/slice-001/011_screens/start.html")[0], 200)
        self.assertEqual(self.get(ports[1], "/direction-a.html")[0], 404, "and neither serves the other's pages")
        said = io.StringIO()
        show.main(["links", str(self.folder)], said)
        self.assertIn(f"http://localhost:{ports[0]}/direction-a.html", said.getvalue(), "the links alone are to the port the project is served on")
        said = io.StringIO()
        show.main(["stop", str(other)], said)
        self.assertIn("no longer serving (1 other project's pages are still served, and are left", said.getvalue())
        self.assertEqual(self.get(ports[0], "/direction-a.html")[0], 200)
        with self.assertRaises(OSError):
            self.get(ports[1], "/slice-001/011_screens/start.html")

    @unittest.skipIf(sys.platform == "win32", "the server is started in a session of its own and stopped by a signal, as Linux and macOS do")
    def test_links_to_the_network_are_said_only_once_they_open_after_a_server_that_answered_this_machine_only(self):
        # Real use, 29 December 2026: `start --reach` printed network links while an earlier server still held the port: none opened.
        self.addCleanup(show.stop_one, self.planning)
        self.assertEqual(show.main(["start", str(self.folder), "--here"], io.StringIO()), 0)
        said = io.StringIO()
        with mock.patch.object(show, "network_address", return_value="127.0.0.1"):
            self.assertEqual(show.main(["start", str(self.folder), "--reach"], said), 0, said.getvalue())
        link = next(line[2:] for line in said.getvalue().splitlines() if line.startswith("- http://127.0.0.1:") and "direction-a" in line)
        port, path = int(link.split(":")[2].split("/")[0]), "/" + link.split("/", 3)[3]
        self.assertEqual(self.get(port, path)[0], 200, "the link said opens as it is said")
        self.assertEqual(len(show.serving()), 1, "one server for the project, the earlier one stopped")

    @unittest.skipIf(sys.platform == "win32", "the server is started in a session of its own and stopped by a signal, as Linux and macOS do")
    def test_unasked_the_links_open_on_a_phone_where_the_machine_is_on_a_network_and_on_this_machine_alone_where_it_is_not(self):
        # The owner, 2026-12-31: in planning a link for the phone still had to be asked for.
        self.addCleanup(show.stop_one, self.planning)
        said = io.StringIO()
        with mock.patch.object(show, "network_address", return_value="127.0.0.1"):
            self.assertEqual(show.main(["start", str(self.folder)], said), 0, said.getvalue())
        self.assertIn("to open in a browser on this machine or on a phone on the same network:", said.getvalue())
        self.assertIn("anyone on that network who has a link can open these pages until `stop`", said.getvalue())
        link = next(line[2:] for line in said.getvalue().splitlines() if line.startswith("- http://127.0.0.1:") and "direction-a" in line)
        self.assertEqual(self.get(int(link.split(":")[2].split("/")[0]), "/" + link.split("/", 3)[3])[0], 200)
        said = io.StringIO()
        with mock.patch.object(show, "network_address", return_value=None):
            self.assertEqual(show.main(["start", str(self.folder)], said), 0, said.getvalue())
        self.assertIn("- http://localhost:", said.getvalue())
        self.assertNotIn("network", said.getvalue())

    def test_where_the_pages_cannot_be_served_no_link_is_said(self):
        taken = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.addCleanup(taken.close)
        taken.bind(("127.0.0.1", 0))
        taken.listen(1)
        said = io.StringIO()
        with mock.patch.dict(os.environ, {"KD_SHOW_PORT": str(taken.getsockname()[1])}):
            self.assertEqual(show.main(["start", str(self.folder), "--here"], said), 1)
        self.assertNotIn("http://", said.getvalue())
        self.assertIn(f"the port {taken.getsockname()[1]} is taken on this machine. Say so; give no link.", said.getvalue())

    def test_the_cores_prototype_is_served_and_linked_with_the_slices_other_pages(self):
        (self.folder / "007_core").mkdir()
        (self.folder / "007_core" / "01-start.html").write_text('<a href="02-result.html">On</a>', encoding="utf-8")
        said = io.StringIO()
        with mock.patch.dict(os.environ, {"KD_SHOW_PORT": "8770"}):
            self.assertEqual(show.main(["links", str(self.folder)], said), 0)
        self.assertIn("- http://localhost:8770/slice-001/007_core/01-start.html", said.getvalue())
        self.assertEqual(self.get(self.serve(), "/slice-001/007_core/01-start.html")[0], 200)

    def test_served_beyond_this_machine_only_the_path_no_one_can_guess_answers_with_the_same_header(self):
        server = show.Server(("127.0.0.1", 0), show.handler(self.planning, "Zx81-unguessable"))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        port = server.server_address[1]
        status, headers, body = self.get(port, "/Zx81-unguessable/slice-001/011_screens/renew.html")
        self.assertEqual(status, 200)
        self.assertIn("default-src 'none'", headers["Content-Security-Policy"])
        self.assertIn("form-action 'none'", headers["Content-Security-Policy"])
        for path in ("/slice-001/011_screens/renew.html", "/Zx81/slice-001/011_screens/renew.html", "/Zx81-unguessable", "/Zx81-unguessable/../secret.html",
                     "/Zx81-unguessable/%2e%2e/secret.html"):
            with self.subTest(path):
                self.assertEqual(self.get(port, path)[0], 404)

    def test_the_network_address_is_none_where_the_machine_has_only_its_own(self):
        with mock.patch.object(show.socket.socket, "getsockname", return_value=("127.0.0.1", 5)), mock.patch.object(show.socket.socket, "connect"):
            self.assertIsNone(show.network_address())
        with mock.patch.object(show.socket.socket, "getsockname", return_value=("192.168.1.20", 5)), mock.patch.object(show.socket.socket, "connect"):
            self.assertEqual(show.network_address(), "192.168.1.20")
        with mock.patch.object(show.socket.socket, "connect", side_effect=OSError("no network")):
            self.assertIsNone(show.network_address())

    def test_reach_on_a_machine_with_no_network_is_refused_with_what_to_do_and_nothing_is_served(self):
        said = io.StringIO()
        with mock.patch.object(show, "network_address", return_value=None), mock.patch.object(show.subprocess, "Popen") as started:
            self.assertEqual(show.main(["start", str(self.folder), "--reach"], said), 1)
        started.assert_not_called()
        self.assertIn("this machine has no address on a network: the pages cannot be reached from a phone. Say so; serve them without --reach.", said.getvalue())

    @unittest.skipIf(sys.platform == "win32", "the server is started in a session of its own and stopped by a signal, as Linux and macOS do")
    def test_started_with_reach_it_serves_on_the_network_address_under_a_fresh_path_and_says_who_can_open_it(self):
        port = free_port()
        os.environ["KD_SHOW_PORT"] = str(port)
        self.addCleanup(os.environ.pop, "KD_SHOW_PORT", None)
        self.addCleanup(show.stop, io.StringIO())
        prefixes = []
        for _ in range(2):
            said = io.StringIO()
            # The network address stood in by this machine's own, which every test machine has.
            with mock.patch.object(show, "network_address", return_value="127.0.0.1"):
                self.assertEqual(show.main(["start", str(self.folder), "--reach"], said), 0, said.getvalue())
            text = said.getvalue()
            self.assertIn("to open in a browser on this machine or on a phone on the same network:", text)
            self.assertIn("anyone on that network who has a link can open these pages until `stop`", text)
            self.assertNotIn("localhost", text)
            prefix = text.split(f"http://127.0.0.1:{port}/", 1)[1].split("/", 1)[0]
            self.assertGreaterEqual(len(prefix), 20)
            prefixes.append(prefix)
        self.assertNotEqual(prefixes[0], prefixes[1], "each start has a path of its own")
        for _ in range(40):
            try:
                status = self.get(port, f"/{prefixes[1]}/direction-a.html")[0]
                break
            except OSError:
                time.sleep(0.1)
        self.assertEqual(status, 200)
        self.assertEqual(self.get(port, "/direction-a.html")[0], 404)
        self.assertEqual(self.get(port, f"/{prefixes[0]}/direction-a.html")[0], 404)

    def test_without_reach_nothing_says_the_pages_go_beyond_this_machine(self):
        said = io.StringIO()
        with mock.patch.object(show, "network_address") as asked:
            show.main(["links", str(self.folder)], said)
        asked.assert_not_called()
        self.assertNotIn("network", said.getvalue())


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
