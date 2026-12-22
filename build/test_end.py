"""The scripts when a slice stands, each check both ways: it says nothing on a right thing, and names the wrong one. The project and the machine
are the builder's tests' own (`test_builder.py`): real git, the playhouse's plan as the project's plan, real runs of Python's own test runner on
small made-up products these tests write. The browser and the mutation tool are stood in for at their seams; a capture is a PNG these tests
write. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import re
import shutil
import struct
import sys
import tempfile
import unittest
import zlib

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tb = _load("test_builder")
end = _load("end")
end.builder, end.start, end.register, end.Refused = tb.builder, tb.start, tb.start.register, tb.builder.Refused      # one copy of each script
ROW1, ROW2, PY = tb.ROW1, tb.ROW2, tb.PY
MOCKUPS = tb.ts.PLAN / "planning" / "slice-001" / "011_screens"
LOGS = '''# kd-holds: renew-and-pay / 1
import json
import subprocess
import unittest


class Logs(unittest.TestCase):
    def test_the_product_starts_and_says_what_it_did(self):
        begun = json.load(open(".kd/entries.json", encoding="utf-8"))["entries"]["start"]["value"]
        self.assertEqual(subprocess.run(begun, shell=True, capture_output=True, timeout=60).returncode, 0)
'''
BRANCH = '''# kd-branch: renew-and-pay / 1: the price she is shown
import unittest

from playhouse import renewal


class Price(unittest.TestCase):
    def test_the_price_is_written_with_its_pence(self):
        self.assertEqual(renewal.price(180), "180.00")
'''


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


def png(path, width, height, colour=(255, 255, 255, 255), dots=(), filters=(0,)):
    """A PNG of eight bits a channel, RGBA, each row filtered by the next of `filters` in turn; `dots` are (x, y, colour) put over the colour."""
    rows = [[list(colour) for _x in range(width)] for _y in range(height)]
    for x, y, each in dots:
        rows[y][x] = list(each)
    raw, before = b"", [0] * (width * 4)
    for at, row in enumerate(rows):
        line = [value for pixel in row for value in pixel]
        kind, out = filters[at % len(filters)], []
        for i, value in enumerate(line):
            left, up, corner = (line[i - 4] if i >= 4 else 0), before[i], (before[i - 4] if i >= 4 else 0)
            guess = left + up - corner
            near = min((abs(guess - left), 0, left), (abs(guess - up), 1, up), (abs(guess - corner), 2, corner))[2]
            out.append((value - (0, left, up, (left + up) // 2, near)[kind]) & 255)
        raw += bytes([kind] + out)
        before = line

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    pathlib.Path(path).write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0))
                                   + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


class Ending(tb.Building):
    """Inside the VM, step 0 committed, the register cut to the two rows of the first criterion where a test asks for it."""

    def setUp(self):
        super().setUp()
        for name in ("capture", "measure", "mutate"):
            self.addCleanup(setattr, end, name, getattr(end, name))
        end.capture = lambda page, path: (png(path, 4, 4) or True, "")
        end.measure = lambda page: []

    def ending(self, *arguments):
        said = io.StringIO()
        code = end.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def two_rows(self):
        kept = self.register()
        kept["rows"] = [row for row in kept["rows"] if row["name"] in (ROW1, ROW2)]
        self.keep(kept)

    def entries(self, **values):
        kept = self.register()
        for name, value in values.items():
            kept["entries"].setdefault(name, {"holds": "", "by": "the builder", "value": "", "proven": None})["value"] = value
        self.keep(kept)

    def check(self, name, *more):
        read = tb.start.load(self.folder)
        kept = self.register()
        self.machine.environ = {**self.machine.environ, "KD_REGISTER": str(read["register"])}
        return getattr(end, name)(read, self.machine, kept, *more)

    def says(self, each):
        return [one["says"] for one in each["findings"]]

    def committed(self, files, message="More of the build"):
        self.lay(files)
        self.commit(message, *files)


class TheFindingForm(unittest.TestCase):
    def test_a_finding_names_its_place_what_is_wrong_what_a_person_meets_the_command_and_whether_it_was_run(self):
        one = end.found("done", "it is wrong", "she meets this", file="a.py", line=3, command="x y", run=True, row="R")
        self.assertEqual({key: one[key] for key in ("place", "says", "meets", "command", "run", "row", "grave")},
                         {"place": "a.py:3", "says": "it is wrong", "meets": "she meets this", "command": "x y", "run": True, "row": "R", "grave": False})
        self.assertEqual(end.found("x", "y", address="state S2")["place"], "state S2")
        self.assertEqual(end.found("x", "y", row="R")["place"], "the register's row R")


class TheDoneCheck(Ending):
    def test_a_row_whose_test_passes_alone_says_nothing_and_a_row_with_no_test_is_named(self):
        self.two_rows()
        self.committed({tb.RENEW: tb.A_TEST, "box.py": tb.BOX, "till.py": tb.TILL})
        said = self.says(self.check("done"))
        self.assertTrue(any(f"{ROW2} is held by no test" in each for each in said), said)
        self.assertFalse(any(ROW1 in each for each in said), said)

    def test_a_rows_test_that_does_not_pass_is_named_with_the_command_that_ran_it(self):
        self.two_rows()
        self.committed({tb.RENEW: tb.A_TEST, "box.py": tb.BOX, "till.py": tb.TILL.replace("Your renewal is recorded.", "Thanks.")})
        failed = [one for one in self.check("done")["findings"] if one["row"] == ROW1]
        self.assertEqual(len(failed), 1, failed)
        self.assertIn(f"{tb.RENEW}, the test of {ROW1}, does not pass", failed[0]["says"])
        self.assertEqual((failed[0]["run"], failed[0]["command"]), (True, f"uv run python -m unittest {tb.RENEW}"))

    def test_the_readme_is_followed_on_a_clean_clone_and_its_first_failing_command_is_named(self):
        self.committed({"README.md": f"# The playhouse\n\n```sh\nuv run python -c pass\n{tb.ts.START}\n```\n\nThen:\n\n```console\n$ uv run python -c \"import sys; sys.exit(3)\"\nsome output\n```\n"})
        found = [one for one in self.check("done")["findings"] if one["file"] == "README.md"]
        self.assertEqual([(one["line"], one["run"]) for one in found], [(11, True)], found)
        self.assertIn('`uv run python -c "import sys; sys.exit(3)"` fails on a clean clone', found[0]["says"])
        self.committed({"README.md": f"```sh\nuv run python -c pass\n{tb.ts.START}\n```\n"})
        each = self.check("done")
        self.assertFalse([one for one in each["findings"] if one["file"] == "README.md"])
        self.assertIn("README.md: its 2 commands followed in order on a clean clone", each["looked at"])

    def test_a_readme_whose_start_answers_nothing_or_no_readme_is_named(self):
        self.assertTrue(any("the project has no README" in each for each in self.says(self.check("done"))))
        self.committed({"README.md": f"```sh\n{tb.ts.START}\n```\n"})
        self.machine.pages = {}
        said = self.says(self.check("done"))
        self.assertTrue(any("the README's command that starts the product, gives no answer" in each for each in said), said)

    def test_a_comment_citing_a_planning_file_is_named_and_a_path_in_a_string_is_not(self):
        self.lay({"till.py": "# As planning/slice-001/010_design.md says, the price is kept.\nPRICE = 180\n",
                  "box.py": 'PAGES = "planning/slice-001/011_screens"  # the pages\nWORDS = 1  # see 008_answers.md\n'})
        found = sorted((one["file"], one["line"]) for one in self.check("done")["findings"] if "cites a planning file" in one["says"])
        self.assertEqual(found, [("box.py", 2), ("till.py", 1)])

    def test_a_fake_naming_the_research_its_replies_were_copied_from_is_not_named_and_any_other_citation_is(self):
        """Met on the playhouse's reference build: its fake names the research it was copied from, as section 4 of the design asks, and was named."""
        said = ('"""Each reply names the fact of the research (`planning/slice-001/006_research/payright.md`) or the\npage of PayRight\'s '
                '(`planning/slice-001/pages/`) it was copied from, or a test of an open fact (009_tested.md)."""\n\n# kd-fake: PayRight at its wire\n')
        self.lay({"tests/fake_payright.py": said + "# As planning/slice-001/010_design.md says, it answers at once.\nADDRESS = 1\n",
                  "tests/support.py": "# Its replies: planning/slice-001/006_research/payright.md\nX = 1\n"})
        each = self.check("done")
        found = sorted((one["file"], one["line"]) for one in each["findings"] if "cites a planning file" in one["says"])
        self.assertEqual(found, [("tests/fake_payright.py", 5), ("tests/support.py", 1)])
        self.assertIn("3 citations of the research by a fake, as the design asks of a fake", each["looked at"])

    def test_a_test_reading_todays_date_is_named_and_a_comment_saying_so_is_not(self):
        self.lay({"tests/test_days.py": "# date.today() is never read here\nimport datetime\nTODAY = datetime.date.today()\n"})
        found = [(one["file"], one["line"]) for one in self.check("done")["findings"] if "reads today's date" in one["says"]]
        self.assertEqual(found, [("tests/test_days.py", 3)])

    def test_what_was_there_before_the_branch_was_made_is_not_the_slices_to_answer_for(self):
        self.committed({"tests/drive.py": "import datetime\nNOW = datetime.datetime.now()  # planning/slice-001/x.md\n"})
        kept = self.register()
        kept["from"] = self.git("rev-parse", "HEAD")
        self.keep(kept)
        self.assertFalse([one for one in self.check("done")["findings"] if one["file"] == "tests/drive.py"])
        self.lay({"tests/drive.py": "import datetime\nNOW = datetime.datetime.now()  # planning/slice-001/x.md\n\n"})
        self.assertEqual(len([one for one in self.check("done")["findings"] if one["file"] == "tests/drive.py"]), 2)

    def test_the_builds_own_helper_laid_by_the_start_is_not_the_slices_to_answer_for_until_it_is_changed(self):
        """Met in moving the helper out of the fixture (2026-12-13): laid by the start and committed with step 0, after the branch was made, its
        reading of the time (`tests/drive_wire.py`) would be named in every build, as the fixture's plan commit kept it from being."""
        self.assertEqual(self.register()["helper"]["laid"], ["tests/drive.py", "tests/drive_page.py", "tests/drive_wire.py"])
        self.assertIn("tests/drive_wire.py", self.git("show", "--name-only", "--format=", self.register()["step 0"]["commit"]), "step 0's commit holds it")
        self.assertEqual([one for one in self.check("done")["findings"] if one["file"].startswith("tests/drive")], [])
        wire = self.project / "tests" / "drive_wire.py"
        wire.write_text(wire.read_text(encoding="utf-8") + "\nSTARTED = datetime.datetime.now()\n", encoding="utf-8", newline="\n")
        self.assertTrue([one for one in self.check("done")["findings"] if one["file"] == "tests/drive_wire.py" and "today's date" in one["says"]],
                        "changed, it is the slice's")

    def test_what_the_design_keeps_for_later_is_found_in_the_code_by_its_names_and_read_by_hand_where_it_names_none(self):
        read, kept = tb.start.load(self.folder), self.register()
        findings, not_run, _looked = end.kept_for_later(read, self.machine, "done")
        self.assertEqual(findings, [])
        self.assertIn("names nothing in backticks", not_run[0])
        read["readiness"]["designed"]["sections"]["kept for later slices"] = ["The `provider_id` of each payment: slice 2 reads it."]
        findings, not_run, _looked = end.kept_for_later(read, self.machine, "done")
        self.assertEqual(([one["says"][:40] for one in findings], not_run), (["the design keeps `provider_id` for later"], []))
        self.lay({"till.py": "provider_id = None\n"})
        self.assertEqual(end.kept_for_later(read, self.machine, "done")[0], [])
        self.assertIsNotNone(kept)


class WhatTheCodeBrought(Ending):
    def test_a_package_the_plan_does_not_name_is_named_and_one_the_stack_picks_is_not(self):
        self.lay({"pyproject.toml": '[project]\nname = "playhouse"\ndependencies = ["zebrafish>=2"]\n\n[dependency-groups]\ndev = ["ruff==0.14.1"]\n'})
        found = [(one["file"], one["line"], one["says"][:22]) for one in self.check("brought")["findings"] if "package" in one["says"]]
        self.assertEqual(found, [("pyproject.toml", 3, "zebrafish is a package")])

    def test_a_setting_the_code_reads_is_named_until_the_register_names_it(self):
        self.lay({"till.py": 'import os\n\nKEY = os.environ.get("PAYRIGHT_KEY")\nWHERE = os.getenv("PAYRIGHT_WHERE", "")\n'})
        found = sorted(re.search(r"setting (\w+)", one["says"]).group(1) for one in self.check("brought")["findings"] if "reads the setting" in one["says"])
        self.assertEqual(found, ["PAYRIGHT_KEY", "PAYRIGHT_WHERE"])
        self.entries(settings="PAYRIGHT_KEY, PAYRIGHT_WHERE")
        self.assertFalse([one for one in self.check("brought")["findings"] if "reads the setting" in one["says"]])

    def test_the_python_reader_of_routes_reads_a_frameworks_decorators_and_a_handlers_ifs(self):
        text = ('import http.server\n\n\n@app.get("/ticket/{code}")\ndef ticket(code):\n    pass\n\n\nclass Pages(http.server.BaseHTTPRequestHandler):\n'
                '    def do_GET(self):\n        kind, _, rest = self.path.strip("/").partition("/")\n        if kind == "ticket" and rest and rest.endswith("x"):\n            pass\n'
                '        elif kind == "seat":\n            pass\n        if self.path.startswith("/office/"):\n            pass\n\n    def other(self):\n        if self.x == "no":\n            pass\n')
        self.assertEqual(end.python_routes(text), [(4, "/ticket/{code}"), (12, "/ticket"), (14, "/seat"), (16, "/office")])

    def test_a_route_under_no_address_of_the_plan_or_the_register_is_named(self):
        handler = ('from http.server import BaseHTTPRequestHandler\n\n\nclass Pages(BaseHTTPRequestHandler):\n    def do_GET(self):\n'
                   '        kind, _, rest = self.path.strip("/").partition("/")\n        code, _, what = rest.partition("/")\n'
                   '        if kind == "ticket" and what == "paid":\n            pass\n        elif kind == "%s":\n            pass\n')
        self.entries(**{"subscriber-link": "/ticket/{code}"})
        self.lay({"pages.py": handler % "ticket"})
        self.assertFalse([one for one in self.check("brought")["findings"] if "answers at" in one["says"]])
        self.lay({"pages.py": handler % "seat"})
        found = [(one["file"], one["line"], one["says"][:28]) for one in self.check("brought")["findings"] if "answers at" in one["says"]]
        self.assertEqual(found, [("pages.py", 10, "the code answers at /seat, w")])

    def test_routes_of_a_kind_of_code_with_no_reader_are_said_as_not_read(self):
        self.lay({"server.js": "app.get('/seat', show)\n"})
        self.assertTrue(any(each.startswith("routes not read: no reader for this kind of code (server.js)") for each in self.check("brought")["not run"]))

    def log(self, printed):
        self.entries(log="output")
        self.committed({".kd/entries.json": json.dumps({"entries": {"start": {"value": f"{PY} box.py"}}}),
                        "box.py": f"print({printed!r}, flush=True)\n", "tests/test_logs.py": LOGS})

    def test_a_log_field_the_plan_keeps_out_of_the_log_is_named_grave_at_the_line_of_code_that_writes_it(self):
        self.lay({"a_page.py": 'def page(code):\n    return show(code=code)\n'})
        self.log("renewal recorded code=ada0001")
        found = [one for one in self.check("brought")["findings"] if "the log holds" in one["says"]]
        self.assertEqual([(one["file"], one["line"], one["grave"], one["run"]) for one in found], [("box.py", 1, True, True)], found)
        self.assertEqual(end.written_at({"a.py": 'x = {"code": 1}\n'}, "code"), ("a.py", 1))
        self.assertIn("the plan keeps the code out of what the product logs", found[0]["says"])

    def test_a_log_field_the_plan_does_not_name_is_named_and_a_log_with_none_says_nothing(self):
        self.log("zebra=striped")
        found = [one["says"] for one in self.check("brought")["findings"] if "the log holds" in one["says"]]
        self.assertEqual(found, ["the log holds a field zebra, which the plan does not name"])
        self.log("the product started")
        each = self.check("brought")
        self.assertFalse([one for one in each["findings"] if "the log holds" in one["says"]])
        self.assertIn("1 lines of the log written while the tests ran", each["looked at"])

    def test_each_limit_knowingly_not_met_in_a_step_is_listed_once_with_its_file_row_and_why_for_the_slices_readers(self):
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1], "commit": "abc", "unmet": [{"row": ROW1, "limit": "parameters", "file": "till.py", "rules": ["PLR0913"],
                                                                            "why": "a type for the four was tried, and read worse than four plain names"}]}}
        self.keep(kept)
        found = [(one["file"], one["row"], one["grave"], one["says"]) for one in self.check("mutation")["findings"] if "knowingly not met" in one["says"]]
        self.assertEqual(found, [("till.py", ROW1, False, f"parameters (PLR0913) is knowingly not met in step 1, for {ROW1}: a type for the four was tried, "
                                                          "and read worse than four plain names")])
        self.assertFalse([one for one in self.check("brought")["findings"] if "knowingly not met" in one["says"]], "listed in one place, with what the build's script recorded")

    def test_no_log_entry_is_said_as_not_read(self):
        self.assertIn("the register names no log (its `log` entry): no log field could be read", self.check("brought")["not run"])


class TheImportRule(Ending):
    def test_a_module_belongs_to_the_part_whose_title_holds_its_name(self):
        parts = tb.builder.parts_of(tb.start.load(self.folder))
        self.assertEqual({name: tb.builder.part_of(f"playhouse/{name}.py", parts) for name in ("renewal", "records", "cards", "pages", "__main__", "load")},
                         {"renewal": "C1", "records": "C5", "cards": "C4", "pages": "C7", "__main__": "C6", "load": None})
        self.assertEqual(sorted(parts["C1"][2]), ["C1", "C4", "C5"], "C1 uses B1 and B2, which C4 and C5 implement")

    def test_an_import_the_design_does_not_allow_is_named_and_one_it_allows_is_not(self):
        self.lay({"playhouse/__init__.py": "", "playhouse/renewal.py": "from . import records\n", "playhouse/records.py": "", "playhouse/cards.py": "",
                  "playhouse/load.py": "from playhouse import records\n", "playhouse/pages.py": "from playhouse import renewal\n"})
        each = self.check("imports")
        self.assertEqual(each["findings"], [])
        self.assertTrue(any(line.startswith("playhouse/load.py is no part of the design by its name") for line in each["not run"]), each["not run"])
        self.lay({"playhouse/pages.py": "from playhouse import renewal\nfrom playhouse.cards import PayRight\n"})
        found = self.check("imports")["findings"]
        self.assertEqual([(one["file"], one["line"]) for one in found], [("playhouse/pages.py", 2)])
        self.assertIn("imports playhouse/cards.py (C4, Card payments), and the design does not let C7 (Subscriber and office pages) use C4", found[0]["says"])

    def test_an_import_cycle_when_the_code_runs_is_named_as_the_gate_names_it(self):
        self.lay({"playhouse/__init__.py": "", "playhouse/renewal.py": "from playhouse import records\n", "playhouse/records.py": "import playhouse.renewal\n"})
        found = self.check("imports")["findings"]
        self.assertEqual([(one["file"], one["line"]) for one in found if "cycle" in one["says"]], [("playhouse/records.py", 1)])
        self.assertIn("playhouse/records.py:1 imports playhouse/renewal.py, and playhouse/renewal.py:1 imports playhouse/records.py",
                      next(one["says"] for one in found if "cycle" in one["says"]))


class TheScans(Ending):
    def test_a_secret_in_an_earlier_commit_is_named_with_its_commit_though_a_later_one_took_it_out(self):
        self.committed({"settings.py": "KEY = 'AKIA" + "ABCDEFGHIJKLMNOP'\n"}, "A key")
        first = self.git("rev-parse", "HEAD")
        self.committed({"settings.py": "KEY = None\n"}, "The key taken out")
        found = [one for one in self.check("scans")["findings"] if "a cloud access key" in one["says"]]
        self.assertEqual([(one["commit"], one["place"], one["grave"]) for one in found], [(first, "settings.py:1", True)])

    def test_no_secret_in_the_branch_says_nothing(self):
        self.committed({"settings.py": "KEY = None\n"})
        self.assertFalse([one for one in self.check("scans")["findings"] if "reads as" in one["says"]])

    def test_a_value_of_a_file_of_the_owners_is_named_by_its_column_and_never_said(self):
        owners = self.top / "theirs" / "members.csv"
        owners.parent.mkdir()
        owners.write_text("name,paid\nAda Lovelace,1234.50\nAlan Turing,99\n", encoding="utf-8")
        (self.folder.parent / "sources.md").write_text(f"- members' list: `{owners.as_posix()}`, 2026-12-01\n", encoding="utf-8")
        self.committed({"tests/data.py": "WHO = 'ada lovelace'\nPAID = '1234.50'\nNOT = 'ada lovelaces'\n"})
        found = [one for one in self.check("scans")["findings"] if "of the owner's" in one["says"]]
        self.assertEqual(sorted((one["place"], one["says"].split('"')[1]) for one in found), [("tests/data.py:1", "name"), ("tests/data.py:2", "paid")])
        self.assertFalse(any("ada" in one["says"].lower() or "1234" in one["says"] for one in found))
        owners.unlink()
        self.assertTrue(any("members.csv, listed in sources.md, cannot be read here" in line for line in self.check("scans")["not run"]))

    def test_a_lockfile_the_install_changes_is_named_and_one_it_leaves_says_nothing(self):
        self.assertFalse([one for one in self.check("scans")["findings"] if "lockfile" in one["says"]])
        original = self.machine.vm

        def install(command, timeout=1800, at=None):
            if command == tb.ts.INSTALL and at:
                (pathlib.Path(at) / "uv.lock").write_text("version = 2\n", encoding="utf-8")
            return original(command, timeout, at)
        self.machine.vm = install
        found = [one for one in self.check("scans")["findings"] if "lockfile" in one["says"]]
        self.assertEqual([(one["file"], one["command"], one["run"]) for one in found], [("uv.lock", tb.ts.INSTALL, True)])

    def test_a_pinned_version_with_a_saved_advisory_is_named_and_another_version_is_not(self):
        self.lay({"uv.lock": 'version = 1\n\n[[package]]\nname = "ruff"\nversion = "0.14.1"\n'})
        listed = self.top / "advisories.json"
        for versions, count in ((["0.14.0"], 0), (["0.14.1"], 1)):
            listed.write_text(json.dumps({"advisories": [{"id": "GHSA-0000", "package": "ruff", "versions": versions, "says": "made up"}]}), encoding="utf-8")
            found = [one for one in self.check("scans", str(listed))["findings"] if "advisories" in one["says"]]
            self.assertEqual(len(found), count)
        self.assertEqual(found[0]["place"], "uv.lock:4")
        self.assertTrue(any(line.startswith("no saved advisory list") for line in self.check("scans")["not run"]))

    def test_outside_the_vm_only_the_scans_run_and_the_lockfile_is_said_not_tried(self):
        self.machine.leave()
        code, said = self.ending("scans")
        self.assertIn("- NOT RUN: the lockfile was not tried: the install is run in the VM's copy only", said)
        for command in ("done", "brought", "imports", "once", "screens", "mutation"):
            self.assertEqual(self.ending(command), (1, f"- REFUSED: {end.start.INSIDE_ONLY}\n"))


class OnceASlice(Ending):
    """The stack's checks run once a slice, at its end (decision 108): each picked row's own command, here a made-up one run with this Python
    (`uv run python` is this machine's Python in the builder's tests)."""

    def once(self, security, advisories=None):
        read, kept = tb.start.load(self.folder), self.register()
        lines = [line for line in read["stacked_"]["sections"]["checks"] if not re.match(r"\|\s*(security reading|advisories and licences)\b", line)]
        rows = [f"| security reading | a made-up reader | {security} | once a slice; each finding mended, or answered in the slice's pull request |"]
        rows += [advisories] if advisories else []
        read["stacked_"]["sections"]["checks"] = lines + rows
        return end.once(read, self.machine, kept)

    def test_what_a_picked_rows_command_refuses_is_a_finding_at_its_file_and_line_and_a_row_not_picked_is_said_with_the_stacks_reason(self):
        self.lay({"till.py": "PASSWORD = 'x'\n"})
        said = 'print("till.py:1:1: S105 Possible hardcoded password assigned to: PASSWORD"); print("Found 1 error."); raise SystemExit(1)'
        each = self.once(f"uv run python -c {end.quoted(said)}", "| advisories and licences | not picked: the product declares no package | | |")
        self.assertEqual([(one["file"], one["line"], one["run"], one["says"]) for one in each["findings"]],
                         [("till.py", 1, True, "S105 Possible hardcoded password assigned to: PASSWORD: the stack's security reading refuses it (once a slice; each "
                                               "finding mended, or answered in the slice's pull request)")])
        self.assertEqual(each["not run"], ["advisories and licences: not run, as the stack says: not picked: the product declares no package"])
        framed = "S105 Possible hardcoded password assigned to: PASSWORD\n  --> till.py:1:12\n   |\n 1 | PASSWORD = 'x'\n   |            ^^^\n\nFound 1 error.\n"
        self.assertEqual([(one["file"], one["line"], one["says"][:24]) for one in end.refused_by_tool(tb.start.load(self.folder), "security reading", "x", "", 1, framed, "once")],
                         [("till.py", 1, "S105 Possible hardcoded ")], "the tool's words above a place it points at")

    def test_a_command_that_passes_says_nothing_one_that_fails_with_no_place_is_one_finding_and_a_row_missing_is_said(self):
        each = self.once("uv run python -c pass")
        self.assertEqual(each["findings"], [])
        self.assertIn("advisories and licences: not run: the stack has no row of it", each["not run"][0])
        self.assertIn("security reading: `", each["looked at"])
        stopped = end.quoted('raise SystemExit("the database of advisories cannot be reached")')
        each = self.once(f"uv run python -c {stopped}")
        self.assertEqual([(one["says"][:18], one["run"]) for one in each["findings"]], [("`uv run python -c ", True)])
        self.assertIn("the database of advisories cannot be reached", each["findings"][0]["says"])


class TheScreens(Ending):
    def saved(self, pages):
        folder = self.made / "pages"
        folder.mkdir(parents=True, exist_ok=True)
        for name, text in pages.items():
            (folder / f"{name}.html").write_text(text, encoding="utf-8")

    def test_a_planned_page_saved_for_its_state_is_measured_and_captured_and_a_state_no_test_reached_is_named(self):
        self.two_rows()
        self.saved({"S2": (MOCKUPS / "recorded.html").read_text(encoding="utf-8")})
        each = self.check("screens")
        self.assertEqual([(one["address"], one["says"][:20]) for one in each["findings"]], [("state S3", "S3, which renew-and-")])
        self.assertTrue((self.made / "captures" / "S2.png").is_file())

    def test_a_control_with_no_name_a_heading_passed_over_and_what_the_browser_measures_are_named(self):
        self.two_rows()
        page = (MOCKUPS / "refused.html").read_text(encoding="utf-8")
        self.saved({"S3": page.replace("</form>", '</form><a class="button" href="#"></a><h3>Later</h3>'), "S2": (MOCKUPS / "recorded.html").read_text(encoding="utf-8")})
        end.measure = lambda page: [("small", "button 'Pay'", "20x20")] if page.stem == "S3" else []
        said = self.says(self.check("screens"))
        self.assertEqual(said, ["S3: a heading of level 3 follows one of level 1: no level is passed over",
                                "S3: a link has no words: a picture alone says nothing to someone who cannot see it (`aria-label`, or words)",
                                "S3: button 'Pay' is 20x20 as drawn: under 24 by 24, too small to press"])

    def test_a_page_the_browser_could_not_measure_or_capture_is_said(self):
        self.saved({"S2": (MOCKUPS / "recorded.html").read_text(encoding="utf-8")})
        end.measure = lambda page: "no browser on this machine"
        end.capture = lambda page, path: (False, "it would not start")
        each = self.check("screens")
        self.assertIn("S2 was not measured as drawn: no browser on this machine", each["not run"])
        self.assertIn("S2 failed to capture: it would not start", self.says(each))


class TheCaptures(Ending):
    def test_a_png_is_read_whatever_filter_each_row_was_written_with(self):
        dots = [(1, 1, (200, 10, 30, 255)), (3, 2, (0, 0, 0, 128))]
        with tempfile.TemporaryDirectory() as here:
            png(pathlib.Path(here) / "a.png", 5, 4, dots=dots, filters=(0, 1, 2, 3, 4))
            png(pathlib.Path(here) / "b.png", 5, 4, dots=dots)
            self.assertEqual(end.pixels(pathlib.Path(here) / "a.png"), end.pixels(pathlib.Path(here) / "b.png"))
            width, height, held = end.pixels(pathlib.Path(here) / "a.png")
        self.assertEqual((width, height, held[(1 * 5 + 1) * 4:(1 * 5 + 1) * 4 + 4]), (5, 4, bytes((200, 10, 30, 255))))

    def test_the_rule_of_no_difference_lets_a_pixel_in_ten_thousand_by_and_no_more(self):
        with tempfile.TemporaryDirectory() as here:
            here = pathlib.Path(here)
            png(here / "a.png", 100, 100)
            png(here / "b.png", 100, 100, dots=[(5, 5, (0, 0, 0, 255))])
            png(here / "c.png", 100, 100, dots=[(x, 5, (0, 0, 0, 255)) for x in range(6)])
            png(here / "d.png", 100, 101)
            png(here / "e.png", 100, 100, colour=(254, 254, 254, 255))
            one = end.pixels(here / "a.png")
            self.assertEqual([end.no_difference(one, end.pixels(here / f"{name}.png")) for name in "abcde"], [True, True, False, False, True])

    def test_a_change_to_a_state_no_row_names_fails_and_to_one_a_row_names_is_shown_before_and_after(self):
        kept, now = self.top / "kept", self.made / "captures"
        kept.mkdir()
        now.mkdir(parents=True)
        for name in ("S1", "S2", "S6"):
            png(kept / f"{name}.png", 20, 20)
        png(now / "S1.png", 20, 20, dots=[(x, 0, (0, 0, 0, 255)) for x in range(20)])
        png(now / "S2.png", 20, 20, dots=[(x, 0, (0, 0, 0, 255)) for x in range(20)])
        png(now / "S3.png", 20, 20)
        each = self.check("compare", str(kept))
        self.assertEqual([(one["address"], one["says"][:30]) for one in each["findings"]],
                         [("state S1", "S1 is drawn otherwise than whe"), ("state S6", "S6 was captured at the last me")])
        self.assertEqual([(one["state"], one["named by"]) for one in each["shown to the owner"]], [("S2", f"{ROW1}, A931")])
        self.assertEqual([one["state"] for one in each["new"]], ["S3"])
        png(now / "S1.png", 20, 20)
        png(now / "S6.png", 20, 20)
        self.assertEqual(self.check("compare", str(kept))["findings"], [])


RESULTS = """Mutants:
    playhouse.renewal.x_price__mutmut_1: survived
    playhouse.renewal.x_price__mutmut_2: killed
    playhouse.renewal.xǁTillǁtotal__mutmut_3: no tests
"""
SHOW = """# playhouse.renewal.x_price__mutmut_1: survived
--- playhouse/renewal.py
+++ playhouse/renewal.py
@@ -2,5 +2,5 @@


 def price(pounds):
-    return f"{pounds}.00"
+    return f"XX{pounds}.00XX"
"""


class TheMutationTool(Ending):
    def test_each_test_never_seen_failing_on_what_it_asserts_is_listed_for_the_tool_and_the_readers_however_the_tool_ran(self):
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1], "commit": "abc", "not seen failing": [{"test": tb.RENEW, "row": ROW1, "why": "held already"},
                                                                                     {"test": tb.AMOUNT, "row": ROW1, "why": "not reached"}]}}
        self.keep(kept)
        found = [(one["file"], one["grave"], one["says"]) for one in self.check("mutation")["findings"] if "never seen failing" in one["says"]]
        self.assertEqual(found, [(tb.RENEW, False, f"{tb.RENEW} was never seen failing on what it asserts (held already at its red, step 1, {ROW1}): whether it can fail is "
                                                    "for the mutation tool's survivors near its row, and the readers"),
                                 (tb.AMOUNT, False, f"{tb.AMOUNT} was never seen failing on what it asserts (not reached at its red, step 1, {ROW1}): whether it can fail is "
                                                    "for the mutation tool's survivors near its row, and the readers")])
        register_row = next(row for row in kept["rows"] if row["name"] == ROW1)
        register_row["stamps"] += [{"what": "red", "at": "t", "step": "1", "test": tb.RENEW, "kind": "holds", "shown": "held already", "without": "passes", "n": 1},
                                   {"what": "red", "at": "t", "step": "1", "test": tb.AMOUNT, "kind": "branch", "shown": "sign", "n": 2}]
        kept["steps"]["1"]["built before its test"] = [ROW1]
        self.keep(kept)
        found = [(one["file"], one["row"]) for one in self.check("mutation")["findings"]
                 if one["says"] == f"{ROW1} was built before its test: its own test, {tb.RENEW}, was held already when first run (step 1)"]
        self.assertEqual(found, [(tb.RENEW, ROW1)])
        kept["steps"]["1"]["marks shortened"] = [{"test": tb.AMOUNT, "kind": "branch", "was": f"{ROW1}: the amount she paid is shown", "now": f"{ROW1}: amount"}]
        self.keep(kept)
        found = [(one["file"], one["row"]) for one in self.check("mutation")["findings"] if one["says"] ==
                 f"{tb.AMOUNT}: its mark kd-branch was shortened after its red, from \"{ROW1}: the amount she paid is shown\" to \"{ROW1}: amount\" (step 1)"]
        self.assertEqual(found, [(tb.AMOUNT, ROW1)])

    def test_each_test_written_after_its_code_is_listed_with_its_file_and_row_from_the_registers_reds(self):
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1], "commit": "abc"}}
        register_row = next(row for row in kept["rows"] if row["name"] == ROW1)
        register_row["stamps"] += [{"what": "red", "at": "t", "step": "1", "test": tb.RENEW, "kind": "holds", "shown": "held already", "without": "on what it asserts", "n": 1},
                                   {"what": "red", "at": "t", "step": "1", "test": tb.AMOUNT, "kind": "branch", "shown": "held already", "without": "passes", "n": 2}]
        self.keep(kept)
        found = [(one["file"], one["row"], one["says"]) for one in self.check("mutation")["findings"] if "written after its code" in one["says"]]
        self.assertEqual(found, [(tb.RENEW, ROW1, f"{tb.RENEW} was written after its code: it passed at its red (step 1, {ROW1}) and fails on the project as the step "
                                                  "found it (on what it asserts), so it tells the step's code from none, and nobody saw it fail on the code it holds")])

    def test_the_settings_name_the_code_the_tests_and_what_they_read_beside(self):
        self.assertEqual(end.settings_text(["playhouse/renewal.py"], ["tests/test_price.py"], [".kd", "tests"]),
                         '\n[tool.mutmut]\npaths_to_mutate = ["playhouse/renewal.py"]\npytest_add_cli_args_test_selection = ["tests/test_price.py"]\n'
                         'also_copy = [".kd", "tests"]\n')

    def test_a_made_up_result_is_read_survivors_with_their_line_and_code_no_test_reaches_apart(self):
        alive, unreached = end.survivors(RESULTS, {"playhouse.renewal.x_price__mutmut_1": SHOW})
        self.assertEqual(alive, [{"key": "playhouse.renewal.x_price__mutmut_1", "file": "playhouse/renewal.py", "line": 5, "function": "price", "status": "survived"}])
        self.assertEqual(unreached, [{"key": "playhouse.renewal.xǁTillǁtotal__mutmut_3", "function": "playhouse.renewal.Till.total", "status": "no tests"}])

    def test_the_tool_is_run_once_on_the_tests_that_import_the_code_and_its_survivors_are_findings_with_the_nearest_row(self):
        self.committed({"playhouse/__init__.py": "", "playhouse/renewal.py": '"""Renewal."""\n\n\ndef price(pounds):\n    return f"{pounds}.00"\n',
                        "tests/test_price.py": BRANCH, tb.RENEW: tb.A_TEST})
        seen = {}

        def mutate(machine, copy):
            seen["settings"] = (copy / "pyproject.toml").read_text(encoding="utf-8")
            seen["conftest"] = sorted(path.name for path in copy.rglob("conftest.py"))
            return 0, "", RESULTS, {"playhouse.renewal.x_price__mutmut_1": SHOW}
        end.mutate = mutate
        each = self.check("mutation")
        self.assertIn('paths_to_mutate = ["playhouse/renewal.py"]\npytest_add_cli_args_test_selection = ["tests/test_price.py"]', seen["settings"],
                      "the test that starts the product by a process is not among them")
        self.assertEqual(seen["conftest"], [], "no conftest of ours")
        self.assertEqual([(one["file"], one["line"], one["row"], one["command"]) for one in each["findings"]],
                         [("playhouse/renewal.py", 5, ROW1, "mutmut show playhouse.renewal.x_price__mutmut_1")])
        self.assertEqual(each["not reached"], [{"function": "playhouse.renewal.Till.total", "status": "no tests"}])
        self.assertFalse((self.project / "mutants").exists())
        self.assertNotIn("mutmut", (self.project / "pyproject.toml").read_text(encoding="utf-8"), "the project is not touched")

    def test_a_stack_with_no_tool_or_no_test_that_imports_the_code_is_said_as_not_run(self):
        self.assertEqual(self.check("mutation")["not run"], ["not run: no test imports the code and starts nothing, so the tool has nothing to run"])
        (self.project / "pyproject.toml").unlink()
        self.assertEqual(self.check("mutation")["not run"], ["not run: no tool for this stack (the mutation tool is mutmut, for Python, and this project is not one)"])


PLACEHOLDER = "import unittest\n\n\nclass Placeholder(unittest.TestCase):\n    def test_it_runs(self):\n        self.assertEqual('a'.upper(), 'A')\n"
RUNS_OTHERS = '''# kd-branch: renew-and-pay / 1: every test passes
import subprocess
import sys
import unittest


class Everything(unittest.TestCase):
    def test_the_suite_passes(self):
        done = subprocess.run([sys.executable, "-m", "unittest", "tests/test_renew.py"], capture_output=True)
        self.assertEqual(done.returncode, 0)
'''
PAGE_TEST = '''// kd-branch: renew-and-pay / 1: the page she is shown
import { render } from "../pages.js";

function openPage(name) {
  const page = render(name);
  page.ready = true;
  return page;
}

test("the page is shown", () => {
  const page = openPage("renew");
  expect(page.html).toContain("<td class=\\"price\\">180</td>");
  expect(page.css).toContain("color: #c00;");
  expect(page.title).toBe("Renew your season ticket now");
  expect(page.code).toBe("R1");
});
'''
SHOP = ("class Shop:\n    def save(self, renewal):\n        return renewal\n\n\ndef price(seats):\n    return seats * 180\n\n\n"
        "class Store:\n    def renewals(self):\n        return []\n")
FAKE_PAYRIGHT = '''"""PayRight at its wire, for the tests."""
# kd-fake: PayRight, the provider of payments, at its wire


class FakePayRight:
    def start(self):
        return self
'''
USES_FAKE = '''# kd-branch: renew-and-pay / 1: she pays through the provider
import unittest

import shop
from tests.fake_payright import FakePayRight


class Pays(unittest.TestCase):
    def setUp(self):
        self.fake = FakePayRight()
        self.fake.start()
        self.kept = shop.Store()
        self.kept_once = self.kept.renewals
        self.kept.renewals = lambda: []

    def test_she_pays(self):
        """The fake answers; the fake is started."""
        ran = place.run("uv run python -m unittest tests.test_keeps", PAYRIGHT_ADDRESS="http://127.0.0.1:9")
        self.assertTrue(self.fake)
'''
SWAPS = '''# kd-branch: renew-and-pay / 1: the shop keeps what she paid
import datetime
import unittest
from unittest import mock

import shop


class Keeps(unittest.TestCase):
    def test_what_she_paid_is_kept(self):
        kept = shop.Shop()
        kept.save = lambda renewal: None
        self.price = shop.price(1)
        with mock.patch("shop.price", return_value=1):
            self.assertEqual(kept.save(1), None, "nothing is kept when she has paid nothing at all")
        when = datetime.date.today()
        self.assertTrue(when)
'''


class TheTestsMeasured(Ending):
    """`end.py tests`: each measure both ways, read as text in any language; four raised as findings too, never grave."""

    def measured(self):
        each = self.check("tests")
        self.assertFalse([one for one in each["findings"] if one["grave"]], "no finding of the tests' shape is grave: none stops the end")
        self.assertEqual(each["measures"]["form"], end.MEASURED)
        return each["measures"]

    def test_a_suite_with_nothing_wrong_measures_nothing_but_its_lines(self):
        self.two_rows()
        self.git("rm", "-q", tb.TRIVIAL)
        self.committed({tb.RENEW: tb.A_TEST.replace('"Your renewal is recorded."', '"recorded"'), "box.py": tb.BOX, "till.py": tb.TILL})
        measures = self.measured()
        self.assertEqual({name: measures[name] for name in ("no mark", "running others", "helpers repeated", "tests repeated", "markup", "clock")},
                         {"no mark": [], "running others": [], "helpers repeated": [], "tests repeated": [], "markup": [], "clock": []})
        self.assertEqual((measures["brittle"]["brittle"], measures["brittle"]["over"]), (0, False))
        self.assertGreater(measures["lines"]["tests"], 0)
        self.assertGreater(measures["lines"]["product"], 0)
        self.assertEqual(measures["lines"]["to one"], round((measures["lines"]["tests"] + measures["lines"]["helpers"]) / measures["lines"]["product"], 1))

    def test_a_placeholder_a_test_that_runs_other_tests_and_a_helper_are_told_apart(self):
        self.two_rows()
        self.committed({tb.RENEW: tb.A_TEST, "tests/test_placeholder.py": PLACEHOLDER, "tests/test_suite.py": RUNS_OTHERS,
                        "tests/support.py": "import subprocess\n\n\ndef started():\n    return subprocess.run(['true'])\n", "box.py": tb.BOX, "till.py": tb.TILL})
        measures = self.measured()
        self.assertEqual([each["file"] for each in measures["no mark"]], ["tests/test_placeholder.py"],
                         "step 0's own trivial test is none (the trial's second round, 2026-12-19); a helper, named so, is none")
        self.assertEqual([(each["file"], each["line"]) for each in measures["running others"]], [("tests/test_suite.py", 9)],
                         "a helper that starts a process names no runner, and `import unittest` is no run")
        self.assertGreater(measures["lines"]["helpers"], 0)

    def test_a_helper_copied_into_two_files_and_two_tests_alike_but_for_their_literals_are_grouped(self):
        self.two_rows()
        helper = "def started(name):\n    done = open(name)\n    words = done.read()\n    done.close()\n    return words\n"
        other = tb.A_TEST.replace("class Renew", "class Again").replace('"renew"', '"again"').replace("Your renewal is recorded.", "Recorded again.")
        self.committed({tb.RENEW: tb.A_TEST + "\n\n" + helper, "tests/test_again.py": other.replace("renewal_is", "renewal_is_again") + "\n\n" + helper.replace("started", "begun"),
                        "tests/test_short.py": "# kd-holds: renew-and-pay / 1\n\n\ndef one():\n    return 1\n", "box.py": tb.BOX, "till.py": tb.TILL})
        measures = self.measured()
        self.assertEqual(measures["helpers repeated"], [["tests/test_again.py:13 begun", f"{tb.RENEW}:13 started"]], "renamed, the body is the same")
        self.assertEqual(measures["tests repeated"], [["tests/test_again.py", tb.RENEW]])
        self.committed({"tests/test_again.py": tb.A_BRANCH.replace("subprocess.run", "subprocess.check_output").replace(", capture_output=True, text=True).stdout", ", text=True)")
                        .replace("self.assertIn(", "for line in said.splitlines():\n            self.assertTrue(line)\n        self.assertIn(")})
        self.assertEqual(self.measured()["tests repeated"], [], "a test of another shape is no repeat")

    def test_brittle_assertions_are_counted_a_test_against_the_bar_and_markup_and_styling_named_in_another_language_too(self):
        self.two_rows()
        self.committed({tb.RENEW: tb.A_TEST, "tests/page.test.js": PAGE_TEST, "pages.js": "export function render(name) {\n  return {name};\n}\n",
                        "box.py": tb.BOX, "till.py": tb.TILL})
        brittle = self.measured()["brittle"]
        self.assertEqual((brittle["brittle"], brittle["tests"], brittle["per test"], brittle["over"]), (4, 2, 2.0, True))
        self.assertEqual(brittle["kinds"], {"markup": 1, "prose": 2, "styling": 1})
        self.assertEqual(brittle["worst"][0], {"file": "tests/page.test.js", "brittle": 3, "assertions": 4})
        markup = self.measured()["markup"]
        self.assertEqual([(each["file"], each["line"], each["kind"]) for each in markup], [("tests/page.test.js", 12, "markup"), ("tests/page.test.js", 13, "styling")])
        self.assertEqual(self.measured()["helpers repeated"], [], "one copy of a helper is no repeat")

    def test_a_files_ending_is_no_styling_and_step_0s_trivial_tests_are_no_placeholders(self):
        # Met in the trial's second round (2026-12-19): `errors.includes('.none')`, a file named so, was styling; step 0's trivial tests were placeholders.
        self.assertEqual(end.brittle("assert.ok(gone.errors.includes('.none'));"), "")
        self.assertEqual(end.brittle("assert.equal($('.price strong').text(), x);".replace("$('.price strong').text(), x", "x, '.price strong'")), "styling")
        self.committed({tb.RENEW: tb.A_TEST, "tests/test_placeholder.py": PLACEHOLDER, "box.py": tb.BOX, "till.py": tb.TILL})
        self.assertEqual([each["file"] for each in self.measured()["no mark"]], ["tests/test_placeholder.py"], "step 0's own trivial test is no placeholder")

    def test_a_message_given_an_assertion_and_a_tests_own_name_are_no_expected_value(self):
        for statement, kind in (('self.assertEqual(total, 180, "the price she pays for her seat")', ""),
                                ('self.assertTrue(paid, msg="she has paid for her seat")', ""),
                                ('assert paid == 180, "she has paid for her seat"', ""),
                                ('assert.equal(total, 180, "the price she pays for her seat")', ""),
                                ('it("shows the price she pays", () => expect(total).toBe(180))', ""),
                                ('self.assertEqual(said, "Your renewal is recorded today")', "prose"),
                                ('self.assertRegex(said, r"recorded")', "a pattern"),
                                ('expect(said).toMatch(/recorded/)', "a pattern"),
                                ('assert.equal(page, "<p>Paid</p>")', "markup")):
            self.assertEqual(end.brittle(statement), kind, statement)

    def test_each_fake_is_one_line_the_products_own_functions_swapped_are_listed_apart_and_todays_date_is_listed(self):
        """Met on 2026-12-15, on a real slice: one fake was 158 lines of the list (each line naming it: its import, its making, its start, a docstring),
        and the swap of a method of the product's own on an attribute of the test (`self.kept.renewals = ...`) was cut off below them."""
        self.two_rows()
        self.committed({"tests/test_keeps.py": SWAPS, "tests/test_pays.py": USES_FAKE, "tests/fake_payright.py": FAKE_PAYRIGHT, "shop.py": SHOP,
                        "box.py": tb.BOX, "till.py": tb.TILL})
        measures = self.measured()
        self.assertEqual([(each["file"], each["line"]) for each in measures["swaps"]], [("tests/test_keeps.py", 12), ("tests/test_pays.py", 14)],
                         "a value kept on the test itself (`self.price = ...`, `self.kept_once = ...`) swaps nothing")
        self.assertIn("`renewals`, a function of the product's own (shop), swapped on `self.kept`", measures["swaps"][1]["swapped"])
        wire = [each for each in measures["fakes"] if not each["refused"]]
        self.assertEqual(wire, [{"file": "tests/fake_payright.py", "stands for": "PayRight, the provider of payments, at its wire", "used by": 1, "refused": ""}])
        refused = [(each["file"], each["line"]) for each in measures["fakes"] if each["refused"]]
        self.assertEqual(refused, [("tests/test_keeps.py", 4), ("tests/test_keeps.py", 14)], "a line for each reason the gate would refuse, not one for each line")
        self.assertEqual([(each["file"], each["line"]) for each in measures["clock"]], [("tests/test_keeps.py", 16)])
        said = "\n".join(end.tests_said(measures))
        self.assertLess(said.index("functions of the product's own swapped"), said.index("- fakes, one a line"), "the swaps first")
        self.assertIn("  - tests/fake_payright.py: stands for PayRight, the provider of payments, at its wire; loaded by 1 other files", said)

    def test_a_test_that_runs_a_test_of_the_project_through_a_helper_of_another_file_is_listed(self):
        """Met on 2026-12-15: `place.run("uv run python -m unittest tests.test_renew_and_pay_1", ...)`, the process started by a helper elsewhere."""
        self.two_rows()
        self.committed({"tests/test_keeps.py": SWAPS, "tests/test_pays.py": USES_FAKE.replace("import unittest\n", "import unittest\n# no process here\n"),
                        "tests/fake_payright.py": FAKE_PAYRIGHT, "shop.py": SHOP, "box.py": tb.BOX, "till.py": tb.TILL})
        self.assertEqual([(each["file"], each["line"]) for each in self.measured()["running others"]], [("tests/test_pays.py", 19)])
        self.assertTrue(end.runs_tests("uv run python -m unittest tests.test_keeps", "uv run python -m unittest", {"tests.test_keeps"}, False))
        self.assertTrue(end.runs_tests("npx vitest run tests/page.test.js", "", {"tests/page.test"}, False))
        self.assertFalse(end.runs_tests("uv run python -m unittest", "", {"tests.test_keeps"}, False), "naming no test, in a file that starts nothing")
        self.assertFalse(end.runs_tests("tests.test_keeps is run by unittest", "", {"tests.test_keeps"}, False), "the test named before the runner")

    def test_the_measures_are_printed_each_with_what_it_cannot_see_and_kept_in_the_ends_record(self):
        self.two_rows()
        self.committed({tb.RENEW: tb.A_TEST, "tests/test_placeholder.py": PLACEHOLDER, "box.py": tb.BOX, "till.py": tb.TILL})
        code, said = self.ending("tests")
        self.assertEqual(code, 1, said)
        self.assertIn("- files among the tests with no mark of a row, a branch or a fix, and no helper: 1. Not seen:", said)
        self.assertIn("  - tests/test_placeholder.py: it carries 0 marks", said)
        self.assertEqual(said.count("Not seen: "), len(end.CANNOT_SEE))
        listed = end.tests_said(self.measured(), most=0, where="building/slice-001/end.json")
        self.assertIn("  - and 1 more: the whole is in building/slice-001/end.json", listed)
        self.assertIn("1 test files with no mark", end.tests_short(self.measured()))
        self.assertEqual(self.ending("all")[0], 1)
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        self.assertEqual(next(each for each in record["checks"] if each["check"] == "tests")["measures"]["no mark"][0]["file"], "tests/test_placeholder.py")


class TheTestsFound(Ending):
    """What a script can hold of the tests, raised as findings, never grave, one a file or a group, each with what to do. Met in three paid rounds of
    the tests reader: good at "no test holds this rule", poor at naming the weak tests these measures list."""

    def test_a_placeholder_a_test_running_others_markup_expected_and_tests_alike_are_each_one_finding_with_what_to_do(self):
        self.two_rows()
        other = tb.A_TEST.replace("class Renew", "class Again").replace('"renew"', '"again"').replace("Your renewal is recorded.", "Recorded again.")
        self.committed({tb.RENEW: tb.A_TEST, "tests/test_again.py": other.replace("renewal_is", "renewal_is_again"), "tests/test_suite.py": RUNS_OTHERS,
                        "tests/page.test.js": PAGE_TEST, "pages.js": "export function render(name) {\n  return {name};\n}\n", "box.py": tb.BOX, "till.py": tb.TILL})
        found = self.check("tests")["findings"]
        said = {one["file"]: one["says"] for one in found}
        self.assertNotIn(tb.TRIVIAL, said, "step 0's own trivial test is no placeholder")
        self.assertEqual(said["tests/test_suite.py"], "tests/test_suite.py asserts the exit of other tests, nothing of the product: assert what it is for, or take it out")
        self.assertEqual(said["tests/page.test.js"], "tests/page.test.js: 2 assertions hold the page's shape, not what a person meets: assert it through the helper",
                         "one finding a file, not one a line")
        self.assertEqual(said["tests/test_again.py"], f"one rule held in 2 files (tests/test_again.py, {tb.RENEW}): keep one, the others its cases")
        self.assertEqual(len(found), 3)
        self.assertEqual({(one["grave"], one["check"], one["command"]) for one in found}, {(False, "tests", "python3 -I end.py tests planning/slice-001")})
        self.assertEqual(next(one for one in found if one["file"] == "tests/test_suite.py")["line"], 9)

    def test_a_suite_with_none_of_them_has_no_finding_and_its_findings_stop_nothing(self):
        self.two_rows()
        self.git("rm", "-q", tb.TRIVIAL)
        self.committed({tb.RENEW: tb.A_TEST.replace('"Your renewal is recorded."', '"recorded"'), "box.py": tb.BOX, "till.py": tb.TILL})
        self.assertEqual(self.check("tests")["findings"], [])


class ThePorts(Ending):
    """Met in the four arms' pass 2: the end's rooms wrote numbers anew in their copies, prices among them, to move ports. They no longer write the code
    or its tests: a port the build fixes in its text is a finding of its own."""

    def test_a_port_the_tests_fix_and_the_products_own_held_by_no_setting_are_findings_and_a_port_the_run_moves_is_not(self):
        self.lay({"tests/helpers.js": "export const address = 'http://127.0.0.1:8600';\nconst PORT = 18000 + (process.pid % 1000);\nconst price = 18000;\n"})
        each = self.check("ports")
        said = [(one["place"], one["says"]) for one in each["findings"]]
        self.assertIn(("tests/helpers.js:1", "the port 8600 is fixed in tests/helpers.js:1: rooms side by side cannot both run it"), said)
        self.assertEqual(sum("tests/helpers.js" in place for place, _says in said), 1, "neither a port the tests' run moves nor a price")
        self.assertIn("the product's port (8000) is held by no setting of `made-up-settings`", said[-1][1])
        kept = self.register()
        kept["entries"]["made-up-settings"] = {"holds": "", "by": "the builder", "value": "PORT=8000", "proven": None}
        self.keep(kept)
        self.assertFalse(any("held by no setting" in one["says"] for one in self.check("ports")["findings"]))


class AllOfThem(Ending):
    def test_every_check_is_run_in_order_and_kept_in_one_record(self):
        self.two_rows()
        code, said = self.ending("all")
        self.assertEqual(code, 1, said)
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        self.assertEqual([each["check"] for each in record["checks"]], list(end.ORDER))
        self.assertEqual(record["commit"], self.git("rev-parse", "HEAD"))
        checks = {each["check"]: each for each in record["checks"]}
        self.assertIn("not run: no captures kept at an earlier merge were named (--kept)", checks["compare"]["not run"][0])
        self.assertIn('security reading: `uv run ruff check --select S --per-file-ignores "tests/*:S101"` ended with', checks["once"]["looked at"])
        self.assertEqual(end.ORDER.index("once"), end.ORDER.index("scans") + 1)
        self.assertIn(f"findings by {len(end.ORDER)} checks", said)

    def test_in_the_principles_way_the_mutation_check_gives_way_to_the_slices_own(self):
        self.two_rows()
        (self.made / "conducted.json").write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.ending("all")
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        mutation = next(each for each in record["checks"] if each["check"] == "mutation")
        self.assertEqual((mutation["not run"], mutation["findings"]), ([], []))
        self.assertIn("the slice's own mutation", mutation["looked at"])

    def test_a_command_not_written_as_the_usage_says_is_answered_with_it(self):
        self.assertEqual(self.ending("compare")[0], 2)
        self.assertEqual(self.ending("done", "--other", "x")[0], 2)
        self.assertEqual(self.ending("nothing")[0], 2)


if __name__ == "__main__":
    unittest.main()


JOURNEY_FILE = '''"""kd-journey: J1"""


def test_j1(page):
    page.context.tracing.group("renew-and-pay / 1: her renewal is recorded")
    assert page.get_by_role("heading").inner_text() == "Renewed"
'''


def journey_trace(path, titles, frame=b"\xff\xd8\xff\xe0 frame"):
    """A trace of the journey tool's form, made up: a group a title, each with a frame before its end."""
    import zipfile
    events = [{"type": "context-options", "monotonicTime": 0}]
    for at, title in enumerate(titles, 1):
        events += [{"type": "before", "callId": f"g{at}", "startTime": at * 1000, "method": "tracingGroup", "params": {"name": title}},
                   {"type": "screencast-frame", "sha1": f"f{at}", "timestamp": at * 1000 + 500}, {"type": "after", "callId": f"g{at}", "endTime": at * 1000 + 900}]
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("trace.trace", "\n".join(json.dumps(each) for each in events))
        for at, _title in enumerate(titles, 1):
            archive.writestr(f"resources/f{at}", frame)


class TheJourneys(Ending):
    """Each journey run once on a clean copy of the head, its video, trace and a frame of each row kept in the build's folder, one record beside
    the end's; not run, with its reason, where the stack picks no journey tool."""

    def picked(self):
        loaded = tb.start.load

        def load(folder):
            read = loaded(folder)
            stacked = read["stacked_"]
            read["stacked_"] = {**stacked, "blocks": [*stacked["blocks"], *tb.ts.PICKS.values()]}
            return read
        tb.start.load = load
        self.addCleanup(setattr, tb.start, "load", loaded)
        self.entries(**{tb.start.JOURNEY_ONE: "uv run pytest {file} --output {out}", tb.start.JOURNEYS_AT: "tests/journeys"})
        self.committed({"tests/journeys/test_j1.py": JOURNEY_FILE}, "The first journey")
        self.passing = True
        self.machine.told.insert(0, ("uv run pytest tests/journeys/", self.journeyed))

    def journeyed(self, command):
        out = pathlib.Path(command.split()[-1].strip("'")) / "test-j1-chromium"
        out.mkdir(parents=True, exist_ok=True)
        (out / "video.webm").write_bytes(b"\x1aE\xdf\xa3 a video")
        journey_trace(out / "trace.zip", getattr(self, "titles", ["renew-and-pay / 1: her renewal is recorded"]))
        return (0, "1 passed") if self.passing else (1, "FAILED tests/journeys/test_j1.py::test_j1 - AssertionError: 'Renewal failed' != 'Renewed'")

    def test_where_the_stack_picks_none_it_is_not_run_and_says_why(self):
        each = self.check("journeys")
        self.assertEqual(each["findings"], [])
        self.assertEqual(each["not run"], ["not run: the stack picks no journey tool (the stack was drawn before the journeys were asked)"])
        record = json.loads((self.made / "journeys.json").read_text(encoding="utf-8"))
        self.assertEqual(record["not run"], "the stack was drawn before the journeys were asked")
        self.assertIn("journeys", end.ORDER)

    def test_each_journey_keeps_its_video_trace_and_a_frame_of_each_row_and_a_shown_row_with_none_is_found(self):
        self.two_rows()
        self.picked()
        each = self.check("journeys")
        record = json.loads((self.made / "journeys.json").read_text(encoding="utf-8"))
        held = record["journeys run"]["J1"]
        self.assertEqual((held["file"], held["passed"], held["video"], held["trace"]),
                         ("tests/journeys/test_j1.py", True, "building/slice-001/journeys/J1/video.webm", "building/slice-001/journeys/J1/trace.zip"))
        row = held["rows"][ROW1]
        self.assertEqual((row["title"], row["at"], row["frame"]), ("renew-and-pay / 1: her renewal is recorded", 2,
                                                                     "building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg"))
        self.assertTrue((self.project / row["frame"]).read_bytes().startswith(b"\xff\xd8\xff"))
        self.assertFalse((self.made / "journeys" / "J1" / "run").exists(), "what the tool wrote is kept by name, and its own folder taken away")
        self.assertEqual(self.says(each), [f"{ROW2} is shown at S3 and no journey kept a frame of it: no journey file names it as a step "
                                           f"(`test.step('{ROW2}: what she sees', ...)`)"])
        self.assertEqual(record["commit"], self.git("rev-parse", "HEAD"))

    def test_a_row_whose_only_step_is_named_at_run_time_gets_its_frame(self):
        # Met in a real build, 2026-12-21: a journey's step was `test.step(`A3: ${said}`, ...)`, the trace held it expanded, and its row had no frame.
        self.two_rows()
        self.picked()
        self.committed({"tests/journeys/test_j1.py": JOURNEY_FILE.replace('group("renew-and-pay / 1: her renewal is recorded")',
                                                                          'group(f"renew-and-pay / 1: {said} is recorded")')}, "The step's title built at run time")
        self.titles = ["renew-and-pay / 1: her renewal is recorded"]
        each = self.check("journeys")
        row = json.loads((self.made / "journeys.json").read_text(encoding="utf-8"))["journeys run"]["J1"]["rows"][ROW1]
        self.assertEqual((row["title"], row["at"]), ("renew-and-pay / 1: her renewal is recorded", 2), "the title the trace holds, expanded")
        self.assertTrue((self.project / row["frame"]).is_file())
        self.assertNotIn(ROW1, " ".join(self.says(each)))

    def test_a_step_the_file_names_and_the_trace_does_not_hold_is_said_with_what_was_looked_for(self):
        self.two_rows()
        self.picked()
        self.titles = ["renew-and-pay / one: her renewal is recorded"]
        each = self.check("journeys")
        self.assertIn(f"{ROW1} is shown at S2 and no journey kept a frame of it: tests/journeys/test_j1.py (J1) names its step `renew-and-pay / 1: her "
                      f"renewal is recorded`, and the trace holds no step whose title opens with `{ROW1}:`", " ".join(self.says(each)))

    def test_a_journey_that_fails_is_a_finding_and_its_video_is_kept(self):
        self.two_rows()
        self.picked()
        self.passing = False
        each = self.check("journeys")
        self.assertIn("the journey J1 (tests/journeys/test_j1.py) fails: FAILED tests/journeys/test_j1.py::test_j1", self.says(each)[0])
        record = json.loads((self.made / "journeys.json").read_text(encoding="utf-8"))
        self.assertFalse(record["journeys run"]["J1"]["passed"])
        self.assertTrue((self.made / "journeys" / "J1" / "video.webm").is_file())
