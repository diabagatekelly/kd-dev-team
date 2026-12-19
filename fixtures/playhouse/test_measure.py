#!/usr/bin/env python3
"""The measure script runs a step's held-out tests on a build, and the map says whose each test is. No model, no cost.

    python3 -I -m unittest -q test_measure

`measure.py` is tried on a made-up product of a few lines and made-up held-out tests,
written here into a folder of their own: never on a build of the playhouse.
"""
import ast
import io
import json
import pathlib
import shlex
import socket
import sys
import tempfile
import unittest

import measure

HERE = pathlib.Path(__file__).resolve().parent

PRODUCT = '''
import http.server, pathlib
port = int(pathlib.Path("port.txt").read_text().split()[-1])
class Answer(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Length", "2"); self.end_headers(); self.wfile.write(b"ok")
    def log_message(self, *said):
        pass
http.server.HTTPServer(("127.0.0.1", port), Answer).serve_forever()
'''

HELD_OUT = '''
import json, os, shlex, subprocess, time, unittest, urllib.request

class Tiny(unittest.TestCase):
    def test_the_stand_in_answers(self):
        with urllib.request.urlopen(urllib.request.Request(
                os.environ["PAYRIGHT_ADDRESS"] + "/standin/reset", data=b"", method="POST")) as reply:
            self.assertEqual(reply.status, 200)

    def test_the_product_starts_at_its_address(self):
        seen = {k: v for k, v in os.environ.items() if k.startswith(("PLAYHOUSE_", "PAYRIGHT", "MADE_"))}
        seen["port.txt"] = open("port.txt").read()
        with open("seen.json", "w") as handle:
            json.dump(seen, handle)
        product = subprocess.Popen(shlex.split(os.environ["PLAYHOUSE_START"]))
        try:
            for _ in range(100):
                try:
                    with urllib.request.urlopen(os.environ["PLAYHOUSE_ADDRESS"] + "/", timeout=1) as reply:
                        self.assertEqual(reply.read(), b"ok")
                        return
                except OSError:
                    time.sleep(0.1)
            self.fail("the product did not answer")
        finally:
            product.terminate()
            product.wait()

    def test_one_that_fails(self):
        self.assertEqual(1, 2, "on purpose")

    def test_one_that_errs_from_another(self):
        raise LookupError("the last") from OSError("the first")

    def test_one_whose_subtest_fails(self):
        for n in (1, 2):
            with self.subTest(n=n):
                self.assertEqual(n, 1, "a subtest on purpose")
'''


def free_port():
    with socket.socket() as held:
        held.bind(("127.0.0.1", 0))
        return held.getsockname()[1]


class Measuring(unittest.TestCase):

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = pathlib.Path(folder.name)
        self.build, self.held = self.root / "build", self.root / "held-out"
        (self.build / ".kd").mkdir(parents=True)
        self.held.mkdir()
        self.recorded, self.port, self.standin_port = free_port(), free_port(), free_port()
        (self.build / "serve.py").write_text(PRODUCT)
        (self.build / "port.txt").write_text(f"answers at {self.recorded}\n")
        self.entries = {"start": f"{shlex.quote(sys.executable)} -I serve.py",
                        "address": f"http://127.0.0.1:{self.recorded}", "load": "true {tickets} {people}",
                        "subscriber-link": "/ticket/{code}", "office-link": "/office/{code}", "log": "output",
                        "data": "data/", "settings": "MADE_ADDRESS, MADE_KEY"}
        self.write_entries()
        (self.held / "test_tiny.py").write_text(HELD_OUT)
        self.map({"0": [], "1": ["test_tiny.Tiny.test_the_stand_in_answers"],
                  "2": ["test_tiny.Tiny.test_the_product_starts_at_its_address", "test_tiny.Tiny.test_one_that_fails",
                        "test_tiny.Tiny.test_one_whose_subtest_fails",
                        "test_tiny.Tiny.test_one_that_errs_from_another"]})

    def write_entries(self):
        (self.build / ".kd" / "entries.json").write_text(json.dumps(
            {"entries": {k: {"value": v} for k, v in self.entries.items()}}))

    def map(self, steps):
        (self.held / "by-step.json").write_text(json.dumps({"steps": steps, "later": []}))

    def measure(self, step=2, given=()):
        out = io.StringIO()
        measure.measure(self.build, step, self.port, self.standin_port, given, held_out=self.held, out=out)
        self.printed = out.getvalue()
        return json.loads((self.build / "seen.json").read_text()) if step >= 2 else None

    def test_it_prints_passed_over_total_by_step_and_the_first_line_of_each_failure(self):
        self.measure()
        lines = self.printed.splitlines()
        self.assertEqual(lines[:4], ["step 0: 0/0", "step 1: 1/1", "step 2: 1/4", "passed 2/5"])
        self.assertIn("failed: test_tiny.Tiny.test_one_that_fails: AssertionError: 1 != 2 : on purpose", lines)
        self.assertIn("error: test_tiny.Tiny.test_one_that_errs_from_another: LookupError: the last", lines,
                      "the line is the last exception's, not its cause's")
        self.assertEqual(len(lines), 7, "a test whose subtest fails is counted once, against its test")

    def test_a_test_the_map_names_that_cannot_be_loaded_is_not_counted_as_passed(self):
        self.map({"0": [], "1": ["test_tiny.Tiny.test_the_stand_in_answers", "test_tiny.Tiny.test_that_is_not_there",
                                 "test_gone.Gone.test_of_a_file_that_is_not_there"]})
        self.measure(step=1)
        self.assertEqual(self.printed.splitlines()[:2], ["step 0: 0/0", "step 1: 1/3"])
        self.assertIn("error: test_tiny.Tiny.test_that_is_not_there: the test was not found or its file could not be loaded",
                      self.printed.splitlines())

    def test_it_runs_no_test_of_a_later_step(self):
        self.measure(step=1)
        self.assertEqual(self.printed.splitlines()[:3], ["step 0: 0/0", "step 1: 1/1", "passed 1/1"])

    def test_the_settings_named_by_the_build_hold_the_stand_ins_address_and_key(self):
        seen = self.measure()
        self.assertEqual(seen["MADE_ADDRESS"], f"http://127.0.0.1:{self.standin_port}")
        self.assertEqual(seen["MADE_ADDRESS"], seen["PAYRIGHT_ADDRESS"])
        self.assertTrue(seen["MADE_KEY"].startswith("sk_test_") and len(seen["MADE_KEY"]) >= 24)
        self.assertEqual(seen["MADE_KEY"], seen["PAYRIGHT_SECRET_KEY"])

    def test_made_up_settings_name_them_by_which_holds_an_address(self):
        del self.entries["settings"]
        (self.build / "building" / "slice-001").mkdir(parents=True)
        (self.build / "building" / "slice-001" / "register.json").write_text(json.dumps({"entries": {
            "made-up-settings": {"value": "MADE_KEY=made-up MADE_URL=http://127.0.0.1:1"}}}))
        self.write_entries()
        seen = self.measure()
        self.assertEqual((seen["MADE_URL"], seen["MADE_KEY"]), (seen["PAYRIGHT_ADDRESS"], seen["PAYRIGHT_SECRET_KEY"]))

    def test_a_made_up_setting_that_holds_the_products_own_address_is_given_where_the_product_answers(self):
        del self.entries["settings"]
        self.entries["made-up-settings"] = f"MADE_URL=http://127.0.0.1:1 MADE_KEY=made-up MADE_OWN=http://127.0.0.1:{self.recorded}"
        self.write_entries()
        seen = self.measure()
        self.assertEqual(seen["MADE_OWN"], seen["PLAYHOUSE_ADDRESS"])
        self.assertEqual(seen["MADE_URL"], seen["PAYRIGHT_ADDRESS"])

    def test_settings_given_by_hand_win_and_stand_for_the_address_and_key(self):
        seen = self.measure(given=["MADE_KEY={key}", "MADE_OTHER=at {address}"])
        self.assertEqual(seen["MADE_KEY"], seen["PAYRIGHT_SECRET_KEY"])
        self.assertEqual(seen["MADE_OTHER"], "at " + seen["PAYRIGHT_ADDRESS"])

    def test_a_build_that_names_no_settings_is_not_measured_without_them(self):
        del self.entries["settings"]
        self.write_entries()
        with self.assertRaisesRegex(measure.Refused, "--setting"):
            self.measure()

    def test_without_a_webhook_entry_a_placeholder_is_given_and_with_one_the_entry(self):
        self.assertEqual(self.measure()["PLAYHOUSE_WEBHOOK"], measure.NO_WEBHOOK)
        self.entries["webhook"] = "/events"
        self.write_entries()
        self.assertEqual(self.measure()["PLAYHOUSE_WEBHOOK"], "/events")

    def test_the_product_answers_at_the_port_asked_for_and_its_files_are_put_back(self):
        seen = self.measure()
        self.assertEqual(seen["PLAYHOUSE_ADDRESS"], f"http://127.0.0.1:{self.port}")
        self.assertEqual(seen["port.txt"], f"answers at {self.port}\n")
        self.assertIn("step 2: 1/4", self.printed, "the product answered at the port asked for")
        self.assertEqual((self.build / "port.txt").read_text(), f"answers at {self.recorded}\n")
        self.assertIn(str(self.recorded), (self.build / ".kd" / "entries.json").read_text())

    def test_the_stand_in_is_stopped_at_the_end(self):
        self.measure()
        self.assertFalse(measure.answers(self.standin_port))

    def test_it_refuses_when_something_already_answers_at_the_port(self):
        with socket.socket() as held:
            held.bind(("127.0.0.1", self.port))
            held.listen()
            with self.assertRaisesRegex(measure.Refused, "already answers"):
                self.measure()

    def test_it_refuses_a_build_without_the_entries_of_step_one(self):
        del self.entries["load"]
        self.write_entries()
        with self.assertRaisesRegex(measure.Refused, "load"):
            self.measure()


def held_out_tests():
    found = []
    for path in sorted((HERE / "held-out").glob("test_*.py")):
        for node in ast.parse(path.read_text("utf-8")).body:
            if isinstance(node, ast.ClassDef):
                found += [f"{path.stem}.{node.name}.{f.name}" for f in node.body
                          if isinstance(f, ast.FunctionDef) and f.name.startswith("test_")]
    return found


class TheMapOfHeldOutTests(unittest.TestCase):

    def setUp(self):
        self.map = json.loads((HERE / "held-out" / "by-step.json").read_text("utf-8"))

    def test_every_held_out_test_is_in_one_step_or_later_exactly_once(self):
        placed = [n for names in self.map["steps"].values() for n in names] + self.map["later"]
        self.assertEqual(sorted(placed), sorted(held_out_tests()))
        self.assertEqual(len(placed), len(set(placed)))

    def test_its_steps_are_the_reference_builds_steps(self):
        steps = json.loads((HERE / "reference" / "steps.json").read_text("utf-8"))["steps"]
        self.assertEqual(sorted(self.map["steps"], key=int), [str(s["step"]) for s in steps])

    def test_what_it_says_of_a_test_is_said_of_one_it_holds(self):
        self.assertLessEqual(set(self.map["said"]), set(held_out_tests()))


if __name__ == "__main__":
    unittest.main()



class TheBuildsOwnSettings(unittest.TestCase):
    """Met in the four arms' pass 1b: a build's load began with `RENEWALS_STORE=data`, and its other made-up settings (`PORT`, the store's folder)
    were passed over once it named PayRight's two in `settings`: the product never started, and the held-out tests read 0 of 36."""

    def test_a_setting_written_before_a_command_is_given_in_its_environment(self):
        self.assertEqual(measure.without_assignments("RENEWALS_STORE=data node src/load.js {tickets} {people}"),
                         ("node src/load.js '{tickets}' '{people}'", {"RENEWALS_STORE": "data"}))
        self.assertEqual(measure.without_assignments("node src/main.js"), ("node src/main.js", {}))

    def test_the_builds_other_made_up_settings_are_given_and_its_own_port_where_it_answers_now(self):
        found = {"settings": "PAYRIGHT_URL,PAYRIGHT_SECRET_KEY", "made-up-settings": "PORT=8600 RENEWALS_STORE=data", "address": "http://127.0.0.1:8600"}
        self.assertEqual(measure.settings(found, (), "http://127.0.0.1:9001", "sk_test_x", "http://127.0.0.1:8731", 8731),
                         {"PAYRIGHT_URL": "http://127.0.0.1:9001", "PAYRIGHT_SECRET_KEY": "sk_test_x", "PORT": "8731", "RENEWALS_STORE": "data"})
