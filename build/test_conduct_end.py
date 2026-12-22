"""The end of a slice conducted (`conduct.py end`): the end's scripts, then the readers side by side, the matching, the leads tried, the sorting, one
fixer, the fix read once, the scripts again, a second fix only for what the first broke, the owner's list, and `request.py ready`; resumed after
every stop without a session repeated. Each session is a stand-in put at its seam that writes the file a real one would; the fixer's stand-in
calls the builder's own script as a fixer would. The project and the machine are the request's tests' own (`test_request.py`): real git, the
playhouse's plan, real runs of Python's own test runner on a small made-up product. The room a session is run in (`sessions.py room`) is tried for
real on a product of a few lines and a session that is a script of Python. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import shutil
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tq = _load("test_request")
tf, tb, te = tq.tf, tq.tb, tq.te
conduct = _load("conduct")
conduct.builder, conduct.start, conduct.register, conduct.Refused = tb.builder, tb.start, tb.start.register, tb.builder.Refused     # one copy of each script
conduct.requesting, conduct.fixing, conduct.reading, conduct.ending = tq.rq, tf.fx, tf.fx.reading, te.end
sessions = conduct.sessions
start = tb.start
COLD = tq.COLD
SECURITY = {"place": "box.py:5", "meets": "she asks for a receipt and is given none", "command": "", "ran": False, "grave": False}
BROKE = {"place": "till.py:6", "meets": "she is no longer thanked once a receipt is given", "command": "python3 box.py thanks", "ran": True, "grave": False}
PRINCIPLES = _load("principles")          # the principles way's script, as a fixer of that way calls it
PRINCIPLES.builder, PRINCIPLES.start, PRINCIPLES.register = conduct.builder, conduct.builder.start, conduct.builder.start.register
RESULT = {"type": "result", "subtype": "success", "is_error": False, "num_turns": 4, "total_cost_usd": 0.25}


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


def lines(*held):
    return "".join(json.dumps(each) + "\n" for each in held)


class Ending(tq.Requesting):
    """Step 1 built and committed by its gate, with its README and `assumed.md`, and nothing of the end done yet. Every session is a stand-in: `found`
    says what each reader writes, `ways` where the sorting sends each finding, `tried` what the lead session gives, `broke` what the fix's reader finds,
    `again` what the leads tried again after the fixes give."""

    def setUp(self):
        tf.Fixing.setUp(self)
        kept = self.register()
        built = {row for step in kept["steps"].values() for row in step["rows"]}
        kept["rows"] = [row for row in kept["rows"] if row["name"] in built]
        self.keep(kept)
        self.items = [name for name, _what in tf.fx.reading.items(start.load(self.folder), self.register())]
        self.found, self.ways, self.tried, self.broke, self.bad, self.grave, self.again, self.walked = {}, {}, {}, [], set(), False, {}, {}
        self.started, self.fixers, self.scripted, self.places, self.verdicts, self.rooms_read = [], [], 0, {}, {}, {}
        self.principled_said = []
        rooms = self.top / "rooms"
        rooms.mkdir()
        for name, value in (("reading_session", self.reading), ("scripts_run", self.scripts), ("session", self.fixer), ("ROOMS", str(rooms))):
            self.addCleanup(setattr, conduct, name, getattr(conduct, name))
            setattr(conduct, name, value)
        self.addCleanup(conduct.APART.clear)
        conduct.APART[:] = [False, "`unshare` is not on this machine"]

    # --- the stand-ins ---------------------------------------------------------------------------------------------------------

    def scripts(self, folder, options, out, machine):
        """`end.py all`, as it leaves its record: at the head, a grave finding where `grave` says so."""
        self.scripted += 1
        self.started.append(("scripts", self.git("rev-parse", "HEAD")))
        self.records_end(grave=self.grave)
        print("the end's scripts ran", file=out)
        return 1 if self.grave else 0

    def records_end(self, grave=False):
        checks = [{"check": name, "findings": [], "looked at": "something", "not run": []} for name in te.end.ORDER]
        if grave:
            checks[te.end.ORDER.index("scans")]["findings"] = [te.end.found("scans", "till.py:1 holds what reads as a private key", grave=True, file="till.py", line=1)]
        (self.made / "end.json").write_text(json.dumps({"end": 1, "at": "t", "commit": self.git("rev-parse", "HEAD"), "checks": checks}), encoding="utf-8")

    def reading(self, spec, environ, given, minutes, folder):
        """A session of the end: it writes in its folder what a real one of its kind would, and a record that ends in the tool's result line."""
        name, kind, out = environ["KD_SESSION"], environ["KD_KIND"], pathlib.Path(environ["KD_OUT"])
        self.started.append((name, kind, environ["KD_MODEL"], given, spec, minutes))
        self.places[name] = sorted(os.listdir(spec["folder"]))
        self.rooms_read[name] = (pathlib.Path(spec["folder"]) / "building" / "slice-001" / "read").exists()
        handed = sorted((out / "findings").glob("*.jsonl")) if (out / "findings").is_dir() else []
        found = tf.fx.reading.leads(handed)[0] if handed else {}
        if name in self.bad:
            (out / "findings.jsonl").write_text("not a line of JSON\n", encoding="utf-8")
        elif kind == "walk":            # it walks what `read.py items` prints in its room, as a real walk does
            said = io.StringIO()
            tf.fx.reading.main(["items", str(pathlib.Path(spec["folder"]) / "planning" / "slice-001")], said)
            walking = [line.split(": ", 1)[0] for line in said.getvalue().splitlines() if line.strip()]
            (out / "walk.jsonl").write_text(lines(*({"item": item, "result": self.walked.get(item, "holds"), "did": "followed it"} for item in walking)),
                                            encoding="utf-8")
        elif kind == "matching":
            (out / "groups.json").write_text(json.dumps([{"defect": f"defect {at}", "findings": [each]} for at, each in enumerate(found, 1)]), encoding="utf-8")
        elif name == "lead-again":         # every finding still standing is handed, and each is tried again
            (out / "leads.jsonl").write_text(lines(*({"lead": each, "result": self.again.get(each, "reproduced"), "command": "python3 box.py receipt", "gave": "None"}
                                                     for each in found)), encoding="utf-8")
        elif kind == "lead":
            (out / "leads.jsonl").write_text(lines(*({"lead": each, "result": self.tried.get(each, "reproduced"), "command": "python3 box.py receipt", "gave": "None"}
                                                     for each, finding in found.items() if tf.fx.to_try(each, finding))), encoding="utf-8")
        elif kind == "sorting":
            (out / "sorted.jsonl").write_text(lines(*({"finding": each, "goes": self.ways.get(each, ("a line", ""))[0], "stage": self.ways.get(each, ("a line", ""))[1],
                                                       **({"breaks": self.breaks[each]} if each in getattr(self, "breaks", {}) else {})}
                                                      for each in found)), encoding="utf-8")
        elif kind == "grave":           # each defect listed beside its file given the verdict `verdicts` says, else a harm that reaches
            listed = json.loads((out / tf.fx.GRAVE_GIVEN).read_text(encoding="utf-8"))["defects"]
            (out / "grave.jsonl").write_text(lines(*({"defect": each, "harm": "reaches", "page": "", "quote": "", "why": "Nothing stops it.",
                                                      **self.verdicts.get(each, {})} for each in listed)), encoding="utf-8")
        elif kind == "fix-read":
            (out / "findings.jsonl").write_text(lines(*self.broke), encoding="utf-8")
        else:
            (out / "findings.jsonl").write_text(lines(*self.found.get(name, [])), encoding="utf-8")
        (folder / "record.jsonl").write_text(lines({"type": "system", "subtype": "init"}, RESULT), encoding="utf-8")
        return 0, 60.0

    def fixer(self, command, project, environ, folder=None, given=None, minutes=None):
        """A fixer: the fix step opened, each finding's reproduction seen red on the build as it stands, the mend, green, and the gate."""
        step, names = environ["KD_STEP"], environ["KD_ROWS"].split("\n")
        self.fixers.append((step, names, environ["KD_MODEL"], given, minutes))
        self.started.append((f"fix-{step}", "fix"))
        held = (self.register().get("steps") or {}).get(step) or {}
        if held.get("principles"):           # a fix of the principles way: opened by the conductor, held to that way's commit
            self.principled_fix(step, names)
            pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
            (pathlib.Path(folder) / "record.jsonl").write_text(lines(RESULT | {"total_cost_usd": 1.5}), encoding="utf-8")
            return 0, 300.0
        self.ok("step", step, "--fix", *names)
        for name in names:
            second = name.startswith("fix-read-")
            test = tf.THANKS_AT if second else tf.REPRO_AT
            self.lay({test: (tf.THANKS.replace(tf.THANKS_FINDING, name) if second else tf.REPRO.replace(tf.FINDING, name))})
            self.ok("red", test)
            self.lay({"till.py": tf.FIXED + (tf.THANKED if second else "")})
            self.ok("green", test)
        self.ok("gate", "A receipt is given when she asks for one" if step == "2" else "She is thanked again")
        pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
        (pathlib.Path(folder) / "record.jsonl").write_text(lines(RESULT | {"total_cost_usd": 1.5}), encoding="utf-8")
        return 0, 300.0

    def principled_fix(self, step, names):
        """The principles way's fixer: each finding's test seen failing by `principles.py test`, the mend, the trace, and `principles.py commit`."""
        principles = PRINCIPLES
        principles.started_elsewhere = lambda read, machine, kept: ""      # the fixture's product fixes its port: its own tests, apart
        tests = {}
        for name in names:
            test = f"tests/test_fix_{len(tests) + int(step)}.py"
            self.lay({test: tf.REPRO.replace(tf.FINDING, name).replace("# kd-fixes: " + name + "\n", "")})
            tests[name] = [test]
        said = io.StringIO()
        principles.main(["test", str(self.folder), *[each for paths in tests.values() for each in paths]], said, self.machine)
        self.lay({"till.py": tf.FIXED})
        for test in [each for paths in tests.values() for each in paths]:       # a later fix's test meets the code an earlier fix built: said so
            principles.main(["exception", str(self.folder), "unseen", test, "the code an earlier fix of this end built holds what it checks already"],
                            io.StringIO(), self.machine)
        trace = self.made / "trace.json"
        held = json.loads(trace.read_text(encoding="utf-8")) if trace.is_file() else {"rows": {}}
        held["rows"].update(tests)
        trace.write_text(json.dumps(held), encoding="utf-8")
        said = io.StringIO()
        code = principles.main(["commit", str(self.folder), "The fix of " + ", ".join(names)], said, self.machine)
        self.principled_said.append((code, said.getvalue()))

    # --- the conducting ----------------------------------------------------------------------------------------------------------

    def end(self, *more):
        said = io.StringIO()
        code = conduct.main(["end", str(self.folder), "--command", "the session", *more], said, self.machine)
        return code, said.getvalue()

    def names(self, kind=None):
        return [each[0] for each in self.started if kind is None or (len(each) > 1 and each[1] == kind)]

    def record(self):
        return json.loads((self.made / conduct.THE_END).read_text(encoding="utf-8"))

    def readers(self):
        return ["cold-1", "cold-2", "cold-3", "walk", "tests", "code", "structure", "security", "reliability", "accessibility"]


class TheWholeEnd(Ending):
    def test_the_whole_order_once_through_from_the_scripts_to_the_checks_before_the_pull_request(self):
        self.found = {"cold-1": [COLD], "security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        order = [each[0] for each in self.started]
        self.assertEqual(order[0], "scripts", "the end's scripts run before any reader is paid for")
        self.assertEqual(sorted(order[1:11]), sorted(self.readers()))
        self.assertEqual(order[11:], ["matching", "lead", "sorting", "fix-2", "fix-read-2", "scripts", "cold-head"], "the fix moved the head: it is read cold once more")
        models = {each[0]: each[2] for each in self.started if len(each) > 2}
        self.assertEqual({name for name, model in models.items() if model == sessions.OPUS}, {"security"})
        self.assertEqual({model for name, model in models.items() if name != "security"}, {sessions.SONNET})
        self.assertEqual([(step, names, model) for step, names, model, _text, _minutes in self.fixers], [("2", ["security:1"], sessions.OPUS)])
        for name, kind, _model, text, spec, minutes in (each for each in self.started if len(each) == 6):
            self.assertNotIn("[[", text, f"{name}'s text is filled whole")
            self.assertEqual(minutes, sessions.STALL_MINUTES)
            self.assertEqual(spec["command"], "the session")
            self.assertEqual("start" in spec, kind in conduct.RUNNING, f"{name}: the product is started for the kinds that need it running, and no other")
        walk = next(each for each in self.started if each[0] == "walk")
        self.assertIn("No stand-in of an outside system is running here, and there is none to steer", walk[3])
        self.assertIn(f"Its process id is in `", walk[3])
        self.assertNotEqual(walk[4]["port"], 8000, "a reader's product is at a port of its own, never the project's")
        cold = next(each for each in self.started if each[0] == "cold-1")
        self.assertNotIn("planning", self.places["cold-1"], "a cold reader's copy holds no plan")
        self.assertNotIn("building", self.places["cold-1"])
        self.assertIn("planning", self.places["walk"])
        self.assertNotIn("planning/slice-001", cold[3], "a cold reader's text names no plan")
        self.assertFalse(list((self.top / "rooms").iterdir()), "each room is taken away once its session is over")
        fixer_text = self.fixers[0][3]
        self.assertIn("python3 -I " + str(HERE.as_posix()) + "/builder.py step planning/slice-001 2 --fix security:1", fixer_text)
        self.assertIn("- `security:1`: `python3 box.py receipt` gave: None", fixer_text)
        read = self.made / "read"
        self.assertEqual(sorted(path.name for path in read.iterdir()),
                         sorted([f"{name}.jsonl" for name in self.readers()] + ["groups.json", "leads.jsonl", "sorted.jsonl", "cold-head.jsonl"]))
        self.assertIn("the grave defects held against the plan's pages: none stands without the owner's word, so no session", said)
        self.assertTrue((self.made / "fix-read-2.jsonl").is_file())
        self.assertEqual(self.scripted, 2, "the scripts run again on the fix")
        self.assertIn("- yes: the findings:", said)
        self.assertIn("every check holds: `python3 -I", said)
        self.assertIn("not kept apart from each other here: `unshare` is not on this machine", said)
        self.assertEqual(json.loads((self.made / "conducted.json").read_text(encoding="utf-8"))["steps"]["2"]["audit"]["kept in"], "building/slice-001/audit-2.json",
                         "the audit is run on the fix's lines")

    def test_costs_and_minutes_are_kept_for_every_session_and_counted_by_what_is_kept(self):
        self.found = {"security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        self.assertEqual(self.end()[0], 0)
        record = self.record()
        self.assertEqual(len(record["sessions"]), 15, [each["name"] for each in record["sessions"]])
        for each in record["sessions"]:
            self.assertEqual((each["cost usd"], each["seconds"], each["how"], each["try"]), (0.25, 60.0, "finished", 1), each["name"])
            self.assertEqual(each["ceilings"], {"minutes": sessions.STALL_MINUTES}, "no money's ceiling is kept, and the minutes are the stall guard")
            self.assertTrue(each["apart"].startswith("no: "))
            self.assertTrue((self.top / "copy" / each["kept in"] / "text.md").is_file())
        fixed = json.loads((self.made / "conducted.json").read_text(encoding="utf-8"))["steps"]["2"]["session"]
        self.assertEqual((fixed["cost usd"], fixed["seconds"], fixed["how"]), (1.5, 300.0, "finished"))
        said = io.StringIO()
        self.assertEqual(tf.fx.main(["kept", str(self.folder)], said, self.machine), 0, said.getvalue())
        kept = json.loads((self.made / "kept.json").read_text(encoding="utf-8"))
        self.assertEqual(kept["cost"], {"usd": round(15 * 0.25 + 1.5, 2), "of": "16 of 16 sessions"})
        self.assertEqual(kept["time"]["minutes"], round((15 * 60 + 300) / 60, 1))

    def test_run_again_it_repeats_no_session_and_no_script_on_a_head_they_have_read(self):
        self.found = {"security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        self.assertEqual(self.end()[0], 0)
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.started, [], said)
        self.assertEqual(len(self.record()["sessions"]), 15)

    def test_outside_says_no_stand_in_is_there_and_names_the_made_up_settings_the_fakes_and_how_the_product_was_started(self):
        read, kept = start.load(self.folder), self.register()
        said = conduct.outside_said(read, self.machine, kept)
        self.assertIn("No stand-in of an outside system is running here, and there is none to steer", said)
        self.assertIn("its tests use none.", said)
        self.assertIn("The build records no setting that reaches outside", said)
        kept["entries"]["made-up-settings"] = {"value": "PAYRIGHT_ADDRESS=http://127.0.0.1:9 PAYRIGHT_SECRET_KEY=made-up"}
        kept["entries"]["load"] = {"value": "uv run python -m playhouse.load {tickets}"}
        kept["entries"]["data"] = {"value": "data/"}
        self.lay({"tests/fake_payright.py": "# kd-fake: PayRight, the provider, at its wire\nclass FakePayRight:\n    pass\n"})
        said = conduct.outside_said(read, self.machine, kept, {"pid": "/room/product.pid", "printed": "/room/product-output.txt"})
        self.assertIn("the only fakes of an outside system are those its own tests use: PayRight, the provider, at its wire (`tests/fake_payright.py:2`).", said)
        self.assertIn("`PAYRIGHT_ADDRESS=http://127.0.0.1:9`, `PAYRIGHT_SECRET_KEY=made-up`: nothing real answers at a made-up address", said)
        self.assertIn("started in this folder by `uv run python -m playhouse` with those settings, after what it keeps (`data/`) was taken away", said)
        self.assertIn("Its process id is in `/room/product.pid`, and what it prints goes to `/room/product-output.txt`", said)
        self.assertIn("loaded by the register's `load` command, `uv run python -m playhouse.load {tickets}`, on made-up files of your own", said)

    def test_each_room_moves_its_product_and_the_settings_ports_in_its_records_and_never_a_number_of_the_code(self):
        """Met in the first real build: the rooms share the machine's network, so each holds ports of its own for its product and for the made-up
        settings' fakes. Met in the four arms' pass 2: the room wrote every standalone number that was a port anew in its copy, prices in pence
        among them (18000), and its tests failed; a port the tests write fixed is the end's scripts' finding now (`end.py ports`), not moved."""
        self.lay({"tests/fake_payright.py": '# kd-fake: PayRight, the provider, at its wire\nADDRESS = "http://127.0.0.1:8601"\nPRICE = 8000\n'})
        self.git("add", "tests/fake_payright.py")
        self.git("commit", "-q", "-m", "The provider's fake")
        seen, settings, addresses = {}, {}, {}

        def looking(spec, environ, given, minutes, folder):
            place = pathlib.Path(spec["folder"])
            fake = place / "tests" / "fake_payright.py"
            if fake.is_file():
                seen[environ["KD_SESSION"]] = fake.read_text(encoding="utf-8")
            if (place / "building" / "slice-001" / "register.json").is_file():
                addresses[environ["KD_SESSION"]] = json.loads((place / "building" / "slice-001" / "register.json").read_text(encoding="utf-8"))["entries"]["address"]["value"]
            settings[environ["KD_SESSION"]] = (spec.get("settings") or {}).get("PAYRIGHT_ADDRESS")
            return self.reading(spec, environ, given, minutes, folder)

        kept = self.register()      # the provider's address as the first real build's tests read it, from the made-up settings
        kept["entries"]["made-up-settings"] = {"holds": "", "by": "the builder", "value": "PAYRIGHT_ADDRESS=http://127.0.0.1:8611", "proven": None}
        self.keep(kept)
        conduct.reading_session = looking
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("the rooms share the machine's network, so each holds ports of its own", said)
        moved = {name: value for name, value in settings.items() if value}
        self.assertTrue(moved, "the rooms that start the product are handed the made-up settings")
        self.assertNotIn("http://127.0.0.1:8611", moved.values(), "a fake the made-up settings name moves")
        self.assertEqual(len(set(moved.values())), len(moved))
        self.assertGreaterEqual(len(seen), 8, seen)
        self.assertEqual(set(seen.values()), {'# kd-fake: PayRight, the provider, at its wire\nADDRESS = "http://127.0.0.1:8601"\nPRICE = 8000\n'},
                         "no number of the tests is written anew: not the fixed port, nor a price that is the product's port")
        self.assertNotIn("http://127.0.0.1:8000", addresses.values(), "each room's register holds its product's own port")
        self.assertEqual(len(set(addresses.values())), len(addresses))

    def test_what_a_session_of_the_end_started_into_a_session_of_its_own_is_ended_with_it(self):
        # Met in the four arms' pass 4: a reader's own product outlived its session, its parent gone, 17 minutes old.
        proc = self.top / "proc"
        for pid, environ, cwd in (("4101", b"PATH=/bin\0KD_END_ROOM=/rooms/kd-end-cold-3-x\0", "/elsewhere"), ("4102", b"PATH=/bin\0", "/rooms/kd-end-walk-y/project"),
                                  ("4103", b"KD_END_ROOM=/rooms/other\0", "/home")):
            (proc / pid).mkdir(parents=True)
            (proc / pid / "environ").write_bytes(environ)
            os.symlink(cwd, proc / pid / "cwd")
        ended = []
        original = os.kill
        os.kill = lambda pid, sign: ended.append(pid)
        self.addCleanup(setattr, os, "kill", original)
        self.assertEqual(sorted(sessions.left_from(sessions.END_MARK, "/rooms/kd-end-", proc=str(proc))), [4101, 4102])
        self.assertEqual(sorted(set(ended)), [4101, 4102])
        self.assertEqual(sessions.left_from(sessions.END_MARK, "/rooms/kd-end-", proc=str(self.top / "none")), [], "where no /proc is, nothing")

    def test_a_port_is_written_anew_only_where_the_text_writes_it_as_a_port(self):
        text = ("const PORT = 18000 + (process.pid % 1000);\nconst price = 18000;\nfetch('http://127.0.0.1:18000/');\nPORT = 18000\n"
                "x = {port: 18000};\nconst pence = 180000;\n")
        place = self.top / "moving"
        place.mkdir()
        (place / "a.js").write_text(text, encoding="utf-8")
        self.assertEqual(sessions.move_written_port(place, 18000, 8711), [place / "a.js"])
        self.assertEqual((place / "a.js").read_text(encoding="utf-8"),
                         "const PORT = 18000 + (process.pid % 1000);\nconst price = 18000;\nfetch('http://127.0.0.1:8711/');\nPORT = 8711\n"
                         "x = {port: 8711};\nconst pence = 180000;\n")
        (place / "tests").mkdir()
        (place / "tests" / "a.test.js").write_text(text, encoding="utf-8")
        self.assertEqual(sessions.fixed_ports(place), [("tests/a.test.js", 3, 18000), ("tests/a.test.js", 4, 18000), ("tests/a.test.js", 5, 18000)])

    def test_a_slice_whose_readers_find_nothing_has_no_matching_lead_sorting_or_fix_session(self):
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(sorted(self.names()[1:]), sorted(self.readers()))
        self.assertIn("no reader found anything, so no session", said)
        self.assertEqual((self.made / "read" / "groups.json").read_text(encoding="utf-8"), "[]\n")
        self.assertEqual((self.made / "read" / "sorted.jsonl").read_text(encoding="utf-8"), "")


class TheLateWalk(Ending):
    def test_items_built_after_the_walk_are_walked_by_one_walk_more_its_findings_named_by_its_own_file_and_carried_as_issues(self):
        """Met on 2026-12-14: five states planning added during the end were walked by no one, and the readers' check could never pass."""
        self.assertEqual(self.end()[0], 0)
        kept = self.register()          # the plan drawn again during the end: one more row, built by a step after the walk
        kept["rows"].append({**kept["rows"][0], "name": "renew-and-pay / 9"})
        kept["steps"]["2"] = {**kept["steps"]["1"], "rows": ["renew-and-pay / 9"], "commit": self.git("rev-parse", "HEAD")}
        self.keep(kept)
        self.assertEqual(self.check("the readers")[0], "no", "the first walk leaves the new row unlisted")
        self.walked = {"row renew-and-pay / 9": "does not hold"}
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names(), ["walk-2"], "only the walk of what no walk lists is started")
        self.assertIn("A late walk (walk-2) of the 1 items no walk lists: row renew-and-pay / 9", said)
        late = [json.loads(line) for line in (self.made / "read" / "walk-2.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([each["item"] for each in late], ["row renew-and-pay / 9"], "its room's `read.py items` printed only the items no walk lists")
        self.assertEqual(len((self.made / "read" / "walk.jsonl").read_text(encoding="utf-8").splitlines()), len(self.items), "the first walk is kept as it was")
        answer, readers = self.check("the readers")
        self.assertEqual(answer, "yes", readers)
        self.assertIn("(walked late, after the plan was drawn again: walk-2)", readers)
        held = tq.rq.findings_of(start.load(self.folder), self.register())
        self.assertEqual([(each["finding"], each["place"]) for each in held["standing"]], [("walk-2:1", "row renew-and-pay / 9")])
        issues = tq.rq.issues_of(start.load(self.folder), self.register())
        self.assertIn("a fix in a later pull request: it was walked after this slice's fix rounds", issues[0]["body"])
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertEqual(self.started, [], "every item is listed now: no walk more")

    def test_an_item_no_walk_lists_after_the_end_has_finished_is_walked_late_by_the_end_that_next_names(self):
        # Met in two real builds, 2026-12-22: after the end had finished, a mended check added a frame no walk had looked at; the checks said one item
        # was listed by no walk, running them again changed nothing, and the item was walked by hand.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.assertEqual(self.end()[0], 0)
        self.assertTrue(self.record()["ready"]["holds"] and self.record().get("reviewed"))
        kept = self.register()          # what the end's mend committed: an item no walk has looked at
        kept["rows"].append({**kept["rows"][0], "name": "renew-and-pay / 9"})
        kept["steps"]["2"] = {**kept["steps"]["1"], "rows": ["renew-and-pay / 9"], "commit": self.git("rev-parse", "HEAD")}
        self.keep(kept)
        (self.made / conduct.CUT).write_text(json.dumps({"cut": 1, "plan": kept["plan"], "steps": [{"step": number, "rows": kept["steps"][number]["rows"]}
                                                                                                  for number in ("1", "2")]}), encoding="utf-8")
        self.assertEqual(self.check("the readers")[0], "no")
        read = start.load(self.folder)
        tq.rq.main(["ready", str(self.folder)], io.StringIO(), self.machine)
        found, then = conduct.stands(read, self.machine, self.register())
        self.assertIn("conduct.py end", then, "the checks said no since the end held: the end is what is next")
        self.walked = {"row renew-and-pay / 9": "holds"}
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names(), ["walk-2"], "only the walk of what no walk lists")
        self.assertIn("A late walk (walk-2) of the 1 items no walk lists: row renew-and-pay / 9", said)
        self.assertIn("The end is conducted, and every check holds", said)
        self.assertNotIn("by hand", said)

    def test_two_walks_that_list_one_item_twice_or_leave_one_unlisted_are_refused_together(self):
        folder = self.top / "walks"
        folder.mkdir()
        (folder / "walk.jsonl").write_text(lines({"item": "a", "result": "holds", "did": "x"}, {"item": "b", "result": "holds", "did": "x"}), encoding="utf-8")
        (folder / "walk-2.jsonl").write_text(lines({"item": "c", "result": "does not hold", "did": "y"}), encoding="utf-8")
        reading = tf.fx.reading
        self.assertEqual([(path.stem, step["item"]) for path, _at, step in reading.read_walks([folder / "walk.jsonl", folder / "walk-2.jsonl"], ["a", "b", "c"])],
                         [("walk", "a"), ("walk", "b"), ("walk-2", "c")])
        with self.assertRaisesRegex(reading.Refused, "leave 1 items unlisted: d"):
            reading.read_walks([folder / "walk.jsonl", folder / "walk-2.jsonl"], ["a", "b", "c", "d"])
        (folder / "walk-2.jsonl").write_text(lines({"item": "c", "result": "holds", "did": "y"}, {"item": "a", "result": "holds", "did": "y"}), encoding="utf-8")
        with self.assertRaisesRegex(reading.Refused, "which .*walk.jsonl lists already"):
            reading.read_walks([folder / "walk.jsonl", folder / "walk-2.jsonl"], ["a", "b", "c"])
        self.assertEqual(reading.reader_of("walk-2"), "walk", "a late walk is the walk's, where readers are counted")


WORKFLOW = ".github/workflows/check.yml"
RED_LINES = "## check (ubuntu-latest) (failed)\n\ncheck\tRun git fetch origin main\ncheck\tfatal: could not read Username for 'https://code.example'\n\n"


class TheRedCheck(Ending):
    """A red round of the pull request's check, its failing lines copied into the VM, fixed by one fixer through the end's own (`conduct.py red`). Met on
    2026-12-14: the check was red on a step of the workflow that no run in the VM shows, and no command started the fixer `watch` names."""

    def red(self):
        path = self.top / "red-1.txt"
        path.write_text(RED_LINES, encoding="utf-8")
        said = io.StringIO()
        code = conduct.main(["red", str(self.folder), str(path), "--command", "the session"], said, self.machine)
        return code, said.getvalue()

    def mends_workflow(self, also=None):
        def session(command, project, environ, folder=None, given=None, minutes=None):
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
            self.ok("step", environ["KD_STEP"], "--fix", "red-1:1")
            self.ok("red", "--check", "red-1:1")
            self.lay({WORKFLOW: (self.project / WORKFLOW).read_text(encoding="utf-8") + "# the base branch is fetched by the checkout itself\n"})
            if also:
                also()
            self.ok("green", "--check", "red-1:1")
            self.build("gate", "The workflow fetches only what its checkout lets it")
            return 0, 10.0
        return session

    def test_a_red_round_becomes_one_finding_its_fixer_is_handed_its_failing_lines_and_once_committed_it_stands_no_more(self):
        self.assertEqual(self.end()[0], 0)
        conduct.session = self.mends_workflow()
        code, said = self.red()
        self.assertEqual(code, 0, said)
        self.assertIn("The fix of the red check is committed and audited: step 2, holding red-1:1. Nothing it did weakens a test or a check", said)
        self.assertIn("`request.py out SLICE NEW` into a new folder, `request.py open SLICE NEW`, and `request.py watch SLICE NEW`", said)
        held = json.loads((self.made / "red-1.jsonl").read_text(encoding="utf-8"))
        self.assertEqual((held["place"], held["ran"], held["grave"]), ("the pull request's check: check (ubuntu-latest)", True, False))
        text = self.fixers[0][3]
        self.assertIn("fatal: could not read Username", text, "the fixer is handed the failing lines")
        self.assertIn("builder.py red SLICE --check red-1:1` records the code host's red", text)
        self.assertIn("python3 -I " + str(HERE.as_posix()) + "/builder.py step planning/slice-001 2 --fix red-1:1", text)
        self.assertTrue((self.made / "audit-2.json").is_file(), "its lines are audited")
        read = start.load(self.folder)
        self.assertNotIn("red-1:1", [each["finding"] for each in tq.rq.findings_of(read, self.register())["standing"]], "fixed, it stands no more")
        self.assertEqual(tq.rq.check_findings(read, self.machine, self.register())[0], "yes")
        code, said = self.red()
        self.assertEqual(code, 0, said)
        self.assertIn("red-1:1 is fixed already, by step 2: no fixer is started.", said)
        self.assertEqual(len(self.fixers), 1)

    def test_what_the_fix_of_a_red_round_weakens_is_asked_of_the_step_and_said_and_is_a_no(self):
        """The gate refuses most of what weakens a test (a test deleted is one): `weakened` is the second look the design asks for after a red check's fixer,
        and what it finds is said. Here its answer is put in its place, to see it asked of the step and said."""
        self.assertEqual(self.end()[0], 0)
        conduct.session = self.mends_workflow()
        asked, real = [], conduct.requesting.weakened

        def weakened(read, machine, kept, base, step=None):
            asked.append((base, step, real(read, machine, kept, base, step)))
            return {"deleted": [], "asserting less": ["tests/test_renew.py asserts 0 things where it asserted 1"], "loosened": []}

        self.addCleanup(setattr, conduct.requesting, "weakened", conduct.requesting.weakened)
        conduct.requesting.weakened = weakened
        code, said = self.red()
        self.assertEqual(code, 1, said)
        self.assertEqual([(base, step) for base, step, _found in asked], [(self.register()["steps"]["2"]["base"], "2")])
        self.assertEqual(asked[0][2], {"deleted": [], "asserting less": [], "loosened": []}, "the workflow's lines the fix mended weaken nothing")
        self.assertIn("What the fix of the red check did, from its base", said)
        self.assertIn("- asserting less: tests/test_renew.py asserts 0 things where it asserted 1", said)
        self.assertIn("Nothing is sent", said)

    def test_a_red_round_whose_fixer_meets_a_gap_is_left_as_an_issue(self):
        self.assertEqual(self.end()[0], 0)

        def gaps(command, project, environ, folder=None, given=None, minutes=None):
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
            self.ok("step", environ["KD_STEP"], "--fix", "red-1:1")
            self.ok("gap", "red-1:1", "stack", "the stack does not say how the workflow reaches the default branch")
            self.build("gate", "Nothing is mended: the stack does not say")
            return 0, 10.0

        conduct.session = gaps
        code, said = self.red()
        self.assertEqual(code, 0, said)
        self.assertIn("No fix step was committed: its fixer met a gap. red-1:1 is left as a follow-up issue", said)
        issue = next(each for each in tq.rq.issues_of(start.load(self.folder), self.register()) if each["key"] == "red-1:1")
        self.assertIn("the stack stage of the plan has to", issue["body"])

    def test_a_file_that_is_no_red_round_is_refused(self):
        path = self.top / "failing.txt"
        path.write_text(RED_LINES, encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(conduct.main(["red", str(self.folder), str(path), "--command", "the session"], said, self.machine), 1)
        self.assertIn("failing.txt is no red round's file", said.getvalue())
        path = self.top / "red-2.txt"
        path.write_text("nothing failed\n", encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(conduct.main(["red", str(self.folder), str(path), "--command", "the session"], said, self.machine), 1)
        self.assertIn("the file holds no failed check", said.getvalue())
        self.assertEqual(conduct.main(["red", str(self.folder), str(path)], io.StringIO(), self.machine), 2)


class TheMend(Ending):
    """A check of the end's own that says no before the pull request for what a builder can mend: a mend follows, one fixer handed the check's words,
    committed through the gate as a mend of what it names, and the check run again; two at most, then the owner's. Met in a real build, 2026-12-21: a
    row with no frame stopped the end, no script named a next thing, and the session edited a test and the build's register by hand."""

    def lacks_assumed(self):
        self.git("rm", "-q", "assumed.md")
        self.git("commit", "-q", "-m", "assumed.md taken out")

    def mends(self, lays=None, principled=False):
        """A mending session: the mend's step opened (by the conductor on the principles way), what the check said mended, and the step's commit."""
        def session(command, project, environ, folder=None, given=None, minutes=None):
            step, names = environ["KD_STEP"], environ["KD_ROWS"].split("\n")
            self.fixers.append((step, names, environ["KD_MODEL"], given, minutes))
            pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
            (pathlib.Path(folder) / "record.jsonl").write_text(lines(RESULT), encoding="utf-8")
            laid = lays(step) if lays else {"assumed.md": tq.ASSUMED}
            if principled:
                PRINCIPLES.started_elsewhere = lambda read, machine, kept: ""
                self.lay(laid)
                said = io.StringIO()
                self.principled_said.append((PRINCIPLES.main(["commit", str(self.folder), "The branch holds what it lacked"], said, self.machine), said.getvalue()))
                return 0, 10.0
            self.ok("step", step, "--fix", *names)
            for name in names:
                self.ok("red", "--check", name)
            self.lay(laid)
            for name in names:
                self.ok("green", "--check", name)
            self.build("gate", "The branch holds what it lacked")
            return 0, 10.0
        return session

    def never_holds(self):
        """`what it holds` says no whatever is done, for what a builder could mend."""
        checks = tuple(("what it holds", lambda read, machine, kept: (tq.rq.NO, "the branch holds no `made-up.md`: it is written and committed in a step"))
                       if name == "what it holds" else (name, check) for name, check in tq.rq.SLICE_CHECKS)
        self.addCleanup(setattr, tq.rq, "SLICE_CHECKS", tq.rq.SLICE_CHECKS)
        tq.rq.SLICE_CHECKS = checks

    def test_a_check_that_says_no_for_what_a_builder_can_mend_is_mended_by_a_fixer_and_run_again(self):
        self.lacks_assumed()
        conduct.session = self.mends()
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("- NO: what it holds: the branch holds no `assumed.md`", said)
        self.assertIn("a mend of the checks that said no (what it holds), try 1 of 2", said)
        self.assertIn("The end is conducted, and every check holds", said)
        (step, names, _model, text, _minutes), = self.fixers
        self.assertEqual(names, ["mend-1:1"])
        held = json.loads((self.made / "mend-1.jsonl").read_text(encoding="utf-8"))
        self.assertEqual((held["place"], held["grave"]), ("the check before the pull request: what it holds", False))
        self.assertIn("the branch holds no `assumed.md`", held["meets"])
        self.assertIn("the branch holds no `assumed.md`", text, "the check's own words are its task")
        self.assertIn("A finding named `mend-N:K` is no reader's", text)
        self.assertIn("builder.py red SLICE --check mend-1:1` records its words as the red", text)
        kept = self.register()
        self.assertTrue(kept["steps"][step]["commit"], "committed through the gate")
        self.assertEqual(conduct.builder.register.row(kept, "mend-1:1")["stamps"][0]["shown"], conduct.builder.BY_END)
        self.assertEqual([(each["mend"], each["try"], each["checks"], each["committed"]) for each in self.record()["mends"]], [(1, 1, ["what it holds"], True)])
        self.assertTrue(self.record()["ready"]["holds"])

    def test_a_mend_on_the_principles_way_is_held_by_the_check_and_asks_no_test_of_its_own(self):
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.lacks_assumed()
        conduct.session = self.mends(principled=True)
        code, said = self.end()
        self.assertEqual(code, 0, said + "".join(each for _code, each in self.principled_said))
        (step, names, _model, text, _minutes), = self.fixers
        self.assertEqual(self.principled_said[-1][0], 0, self.principled_said[-1][1])
        held = self.register()["steps"][step]
        self.assertEqual((held["way"], held.get("principles"), held["rows"]), ("fix", True, ["mend-1:1"]))
        self.assertTrue(held["commit"])
        self.assertIn("no test is written for it: the end runs that check again after the commit", text)
        self.assertNotIn("records its words as the red", text, "the principles way records no red")

    def test_two_mends_that_do_not_hold_stop_for_the_owner_with_the_checks_words_and_their_word_tries_two_more(self):
        self.never_holds()
        conduct.session = self.mends(lays=lambda step: {f"docs/tried-{step}.md": "a try\n"})
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertEqual(len(self.fixers), 2, "two mends, then it stops")
        self.assertIn("The end stops: the checks before the pull request still say no after 2 mends: what it holds: the branch holds no `made-up.md`", said)
        self.assertIn("nothing is mended by hand", said)
        self.assertTrue(self.record()["stopped"]["unmended"])
        code, said = self.end()
        self.assertEqual((code, len(self.fixers)), (1, 2), "no mend more without the owner's word")
        code, said = self.end("--again")
        self.assertEqual((code, len(self.fixers)), (1, 4), said)
        self.assertEqual([each["try"] for each in self.record()["mends"]], [1, 2, 1, 2])

    def test_a_check_no_builder_can_mend_is_said_as_before_and_starts_no_mend(self):
        self.lay({"loose.md": "in no commit\n"})
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: the tree: 1 files are changed and in no commit", said)
        self.assertEqual(self.fixers, [])
        self.assertNotIn("mends", self.record())
        failed = tq.rq.ready_failed(start.load(self.folder))
        self.assertEqual([(each["check"], each["mend"]) for each in failed], [("the tree", False)])


class TheStops(Ending):
    def test_a_grave_finding_of_the_scripts_stops_before_any_reader_and_once_it_is_gone_the_end_goes_on(self):
        self.grave = True
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: before any session is started, the end's scripts stand in the way:\n- grave: scans: till.py:1", said)
        self.assertEqual(self.names(), ["scripts"])
        self.assertIn("before any session is started", self.record()["stopped"]["why"])
        self.grave = False
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names()[:2], ["scripts", "scripts"], "the scripts run again first, since their record stopped the end")
        self.assertNotIn("stopped", self.record())

    def test_a_reader_whose_file_fails_twice_is_said_failed_the_end_goes_on_without_it_and_it_is_not_run_a_third_time(self):
        self.bad = {"structure"}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names().count("structure"), 2)
        self.assertIn("- structure failed: its file did not pass twice", said)
        self.assertIn("the readers: 9 of 10 kept", said)
        self.assertFalse((self.made / "read" / "structure.jsonl").exists())
        self.assertEqual([each["file"]["held"] for each in self.record()["sessions"] if each["name"] == "structure"], [False, False])
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertNotIn("structure", self.names())

    def test_a_reader_ended_at_its_ceiling_on_both_tries_is_said_by_name_in_the_pull_request_and_where_the_build_stands(self):
        """Met on 2026-12-15: the tests reader was ended at its thirty minutes on both tries with no file written; the end went on, and only the
        sessions' cost line said anything of it, so the slice's tests were read by no one and nobody was told."""
        def ceiling(spec, environ, given, minutes, folder):
            if environ["KD_SESSION"] == "tests":
                (folder / "record.jsonl").write_text(lines({"type": "system", "subtype": "init"}), encoding="utf-8")
                return None, 1800.0
            return self.reading(spec, environ, given, minutes, folder)

        conduct.reading_session = ceiling
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual([each["how"] for each in self.record()["sessions"] if each["name"] == "tests"], ["the minutes' ceiling"] * 2)
        words = "the tests were read by no one: its reader (tests) ended at the minutes' ceiling twice, and left no file that holds (the session wrote no findings.jsonl"
        self.assertIn(words, said, "the checks before the pull request say it")
        kept = self.register()
        (self.made / conduct.CUT).write_text(json.dumps({"cut": 1, "plan": kept["plan"], "steps": [{"step": "1", "rows": kept["steps"]["1"]["rows"]}]}), encoding="utf-8")
        where = io.StringIO()
        conduct.where_it_stands(start.load(self.folder), self.machine, kept, where)
        self.assertIn("- the end: done: conducted, every check before the pull request held (", where.getvalue())
        self.assertIn(words, where.getvalue(), "`steer.py next` prints these lines")
        written, _what = tq.rq.write_request(start.load(self.folder), self.machine, self.register(), [])
        text = "\n".join(written)
        self.assertIn("## Read by no one", text)
        self.assertIn(f"- {words}", text)
        self.assertLess(text.index("## Read by no one"), text.index("## Follow-up issues"), "said before anything else that stands")

    def test_findings_a_reader_wrote_before_it_was_ended_at_its_ceiling_are_kept_and_used_where_its_file_holds(self):
        def ceiling(spec, environ, given, minutes, folder):
            self.reading(spec, environ, given, minutes, folder)
            return (None, 1800.0) if environ["KD_SESSION"] == "tests" else (0, 60.0)

        conduct.reading_session = ceiling
        self.found = {"tests": [SECURITY | {"place": "tests/test_renew.py:7"}]}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names().count("tests"), 1, "a file that holds is not tried again")
        tried = [each for each in self.record()["sessions"] if each["name"] == "tests"]
        self.assertEqual((tried[0]["how"], tried[0]["file"]["held"]), ("the minutes' ceiling", True))
        self.assertIn("tests/test_renew.py:7", (self.made / "read" / "tests.jsonl").read_text(encoding="utf-8"))
        self.assertIn("matching", self.names(), "its finding goes on to the matching as any other")
        self.assertNotIn("read by no one", said)
        texts = {each[0]: each[3] for each in self.started if len(each) == 6}
        self.assertIn("The audit at each step's commit", texts["tests"], "the tests reader is handed the audit's survivors")
        self.assertIn("The slice's tests measured", texts["tests"])
        self.assertNotIn("The audit at each step's commit", texts["code"])

    def test_a_finding_of_the_tests_shape_stops_nothing_and_stands_in_the_pull_requests_text(self):
        """`end.py tests` raises a test that holds no row as a finding, never grave: the end goes on, as for any script's finding that is not grave,
        and it stands in the pull request's text with the other findings of the end's scripts."""
        recorded = self.records_end

        def with_a_placeholder(grave=False):
            recorded(grave)
            record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
            next(each for each in record["checks"] if each["check"] == "tests")["findings"] = [
                te.end.found("tests", "tests/test_trivial.py holds no row: take it out, or mark what it holds", "a test that holds nothing the plan asks",
                             file="tests/test_trivial.py", command="python3 -I end.py tests planning/slice-001")]
            (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.records_end = with_a_placeholder
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("- the end's scripts at", said)
        self.assertIn("1 findings, none grave, none refused", said)
        self.assertEqual(sorted(self.names()[1:11]), sorted(self.readers()), "the readers ran: nothing stopped the end")
        written, _what = tq.rq.write_request(start.load(self.folder), self.machine, self.register(), [])
        self.assertIn("- tests: tests/test_trivial.py: tests/test_trivial.py holds no row: take it out, or mark what it holds", "\n".join(written))

    def test_a_reader_that_fails_once_is_run_once_more_and_kept(self):
        tries = []

        def once_bad(spec, environ, given, minutes, folder):
            if environ["KD_SESSION"] == "code" and not tries:
                tries.append(1)
                self.bad = {"code"}
            elif environ["KD_SESSION"] == "code":
                self.bad = set()
            return self.reading(spec, environ, given, minutes, folder)

        conduct.reading_session = once_bad
        self.assertEqual(self.end()[0], 0)
        self.assertEqual(self.names().count("code"), 2)
        self.assertTrue((self.made / "read" / "code.jsonl").is_file())

    def test_only_a_grave_defect_stops_the_end_for_the_owner_once_a_defect_and_their_word_on_one_finding_lets_it_go_on(self):
        """Met on 2026-12-14: 24 findings were put to the owner one by one; they were 9 defects, one of them grave, and none of the others needed them."""
        self.found = {"cold-1": [COLD, {**COLD, "place": "till.py:3"}, {**COLD, "place": "box.py:2", "grave": True}], "cold-2": [{**COLD, "place": "box.py:3"}]}
        self.ways = {"cold-1:1": ("planning", "answers"), "cold-1:2": ("research", ""), "cold-1:3": ("planning", "answers"), "cold-2:1": ("the owner", "")}

        def one_defect(spec, environ, given, minutes, folder):
            code = self.reading(spec, environ, given, minutes, folder)
            if environ["KD_KIND"] == "matching":        # cold-1:3 and cold-2:1 are one defect
                pathlib.Path(environ["KD_OUT"], "groups.json").write_text(json.dumps([
                    {"defect": "a number kept for nothing", "findings": ["cold-1:1"]}, {"defect": "an outside price", "findings": ["cold-1:2"]},
                    {"defect": "the box shows the season", "findings": ["cold-1:3", "cold-2:1"]}]), encoding="utf-8")
            return code

        conduct.reading_session = one_defect
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: 1 grave defects still stand, each the owner's to decide before the pull request, one at a time:\n1. the box shows the season\n"
                      "   - cold-1:3 (grave), at box.py:2: a number no one reads is kept beside the price\n   - cold-2:1, at box.py:3", said)
        self.assertIn("Your choice: hold the slice and go back to the answers stage and to the fix, a further round", said)
        self.assertIn("or ship with it as an issue to be taken next.", said)
        self.assertIn("request.py owner planning/slice-001 FINDING \"WORDS\"`, FINDING any one of the defect's", said)
        self.assertNotIn("cold-1:1", said.split("The end stops:")[1], "a finding that is not grave is no question for the owner")
        self.assertNotIn("`request.py ready`", said, "the checks before the pull request wait for the owner's word")
        code, words_said = self.request("owner", None, "cold-2:1", "Ship it as an issue: the season goes in the next slice.")
        self.assertEqual(code, 0, words_said)
        before = len(self.started)
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(len(self.started), before, "no session is run again once the owner has spoken")
        self.request("write", None)
        issues = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["key"], each["title"]) for each in issues], [("cold-1:1", "a number kept for nothing"), ("cold-1:2", "an outside price"),
                                                                             ("cold-1:3", "the box shows the season")])
        self.assertIn("The owner's word: \"Ship it as an issue", issues[2]["body"])
        self.assertIn("- the box shows the season (grave): {issue:cold-1:3}", (self.made / "request.md").read_text(encoding="utf-8"))

    def test_after_a_fix_what_still_stands_is_tried_again_and_what_is_not_met_again_is_gone_and_carried_nowhere(self):
        """Met on 2026-12-14: a finding read before a fix round was carried to the owner, and a later fix had mended it."""
        self.found = {"security": [SECURITY], "cold-1": [{**COLD, "grave": True}, {**COLD, "place": "till.py:3"}, {**COLD, "place": "till.py:4"}]}
        self.ways = {"security:1": ("the fix", ""), "cold-1:1": ("the owner", ""), "cold-1:2": ("planning", "answers"), "cold-1:3": ("a line", "")}
        self.again = {"cold-1:1": "not reproduced"}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names()[11:], ["matching", "lead", "sorting", "fix-2", "fix-read-2", "scripts", "lead-again", "cold-head"], said)
        again = next(each for each in self.started if each[0] == "lead-again")
        self.assertEqual((again[1], again[2]), ("lead", sessions.SONNET))
        self.assertIn("- `cold-1:1`: at till.py:2", again[3])
        self.assertIn("- `cold-1:2`: at till.py:3", again[3])
        self.assertNotIn("cold-1:3", again[3], "a line is not tried again")
        self.assertNotIn("security:1", again[3], "a finding fixed is not tried again")
        self.assertIn("gone since the fixes: cold-1:1", said)
        self.assertTrue((self.made / "read" / "leads-again.jsonl").is_file())
        self.assertTrue((self.made / "read" / "leads.jsonl").is_file(), "kept beside the first")
        self.assertNotIn("The end stops", said, "the grave finding is gone, so nothing is the owner's")
        self.request("write", None)
        self.assertEqual([each["key"] for each in json.loads((self.made / "issues.json").read_text(encoding="utf-8"))], ["cold-1:2"])
        self.assertIn("## Gone since the fixes\n\nRead before a fix was made, tried again on the product as it stands, and not met again:\n\n- cold-1:1, at till.py:2",
                      (self.made / "request.md").read_text(encoding="utf-8"))
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertEqual(self.started, [], "run again on the same head, the leads are not tried again")
        self.git("commit", "-q", "--allow-empty", "-m", "Something after the end")
        self.again = {}
        code, said = self.end()
        self.assertEqual(self.names(), ["scripts", "lead-again", "grave"], "the head moved on: what stands is tried again on the product as it stands, and "
                         "the grave defect that stands again is held against the plan's pages before it reaches the owner")
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: 1 grave defects still stand", said)

    def test_no_fix_after_the_leads_tries_nothing_again_and_nothing_standing_but_lines_starts_no_session(self):
        self.found = {"cold-1": [COLD]}
        self.ways = {"cold-1:1": ("planning", "answers")}
        self.assertEqual(self.end()[0], 0)
        self.assertNotIn("lead-again", self.names(), "no fix was committed after the leads: nothing read before a fix")

    def test_a_fix_after_the_leads_with_nothing_standing_but_lines_starts_no_session(self):
        self.found = {"security": [SECURITY], "cold-1": [COLD]}
        self.ways = {"security:1": ("the fix", ""), "cold-1:1": ("a line", "")}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("- the leads tried again: nothing stands but lines, so no session", said)
        self.assertNotIn("lead-again", self.names())

    def test_leads_tried_again_whose_file_does_not_pass_twice_stop_the_end_and_are_not_started_again_on_the_same_head(self):
        self.found = {"security": [SECURITY], "cold-1": [{**COLD, "place": "till.py:3"}]}
        self.ways = {"security:1": ("the fix", ""), "cold-1:1": ("planning", "answers")}
        self.bad = {"lead-again"}
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: the leads tried again did not pass twice", said)
        self.assertEqual(self.names().count("lead-again"), 2)
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertNotIn("lead-again", self.names())

    def test_a_fix_that_breaks_something_gets_its_one_second_fix_and_no_third_and_what_it_broke_stands_no_more(self):
        self.found = {"security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        self.broke = [BROKE]
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual([(step, names) for step, names, *_rest in self.fixers], [("2", ["security:1"]), ("3", ["fix-read-2:1"])])
        self.assertIn("- `fix-read-2:1`: `python3 box.py thanks`, as its reader ran it", self.fixers[1][3])
        self.assertEqual(self.names("fix-read"), ["fix-read-2"], "the second fix is not read again: then it stops")
        self.assertEqual(self.scripted, 3, "the scripts run again after each fix")
        self.assertIn("the second fix is committed and audited, and not read again", said)
        self.assertEqual([each["for"] for each in self.record()["fixes"]], ["the first fix", "the second fix"])
        self.assertNotIn("fix-read-2:1", [each["finding"] for each in tq.rq.findings_of(start.load(self.folder), self.register())["standing"]])
        self.fixers.clear()
        self.broke = [BROKE, BROKE]
        self.assertEqual(self.end()[0], 0)
        self.assertEqual(self.fixers, [], "no third fix")

    def test_what_a_fix_broke_and_its_second_fix_did_not_mend_stands_and_a_grave_one_goes_to_the_owner(self):
        self.found = {"security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        self.broke = [{**BROKE, "grave": True}]

        def gives_up(command, project, environ, folder=None, given=None, minutes=None):
            if environ["KD_STEP"] == "3":
                self.fixers.append(("3", environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
                return 0, 10.0
            return self.fixer(command, project, environ, folder, given, minutes)

        conduct.session = gives_up
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("The fix stops at step 3: the gate's result is not as the fix asks:\n- step 3 was never opened", said)
        self.assertIn("the second fix did not end in a commit of its gate", said)
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("fix step 3 was never opened by its fixer", said)
        self.assertEqual(len(self.fixers), 2, "a fixer is never started again on its own")

    def test_a_finding_whose_fixer_meets_a_gap_is_left_as_an_issue_and_the_end_goes_on_in_the_same_run(self):
        """Met on 2026-12-14: each gap a fixer met at the end sent the whole slice back to planning, four rounds, for findings that could wait."""
        self.found = {"security": [SECURITY], "cold-1": [COLD]}
        self.ways = {"security:1": ("the fix", ""), "cold-1:1": ("the fix", "")}

        def mends_one(command, project, environ, folder=None, given=None, minutes=None):
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
            self.ok("step", "2", "--fix", "cold-1:1", "security:1")
            self.ok("gap", "cold-1:1", "answers", "the plan does not say what the number beside the price is for")
            self.lay({tf.REPRO_AT: tf.REPRO.replace(tf.FINDING, "security:1")})
            self.ok("red", tf.REPRO_AT)
            self.lay({"till.py": tf.FIXED})
            self.ok("green", tf.REPRO_AT)
            self.ok("gate", "A receipt is given when she asks for one")
            return 0, 10.0

        conduct.session = mends_one
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("- cold-1:1: its fixer met a gap the answers stage of the plan would have to decide (\"the plan does not say what the number beside the "
                      "price is for\"): it is not sent back to planning, and is left as a follow-up issue", said)
        self.assertIn("fix-read-2", self.names(), "the end goes on in the same run: the fix is read")
        self.assertEqual(conduct.builder.standing_gaps(self.register()), [])
        read = start.load(self.folder)
        held = tq.rq.findings_of(read, self.register())
        self.assertEqual([each["finding"] for each in held["standing"] if each["left"]], ["cold-1:1"], "a finding the end left stands as any other")
        self.assertNotIn("security:1", [each["finding"] for each in held["standing"]])
        issue = next(each for each in tq.rq.issues_of(read, self.register()) if each["key"] == "cold-1:1")
        self.assertIn("the answers stage of the plan has to, and the fixer said what is missing: \"the plan does not say what the number beside the price is for\"",
                      issue["body"])
        self.assertNotIn("went to the fix and no fix step", tq.rq.check_findings(read, self.machine, self.register())[1])
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertEqual((self.started, len(self.fixers)), ([], 1), "run again, nothing is started again")
        # The plan drawn again since the finding was left (the owner went back to that stage): one fixer more takes it up.
        data = self.register()
        for row in data["rows"]:
            for each in row["stamps"]:
                if each.get("what") == "left":
                    each["plan"] = "as it was drawn before"
        self.keep(data)
        conduct.session = lambda command, project, environ, folder=None, given=None, minutes=None: (
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes)), (0, 10.0))[1]
        code, said = self.end()
        self.assertIn("The fix (the fix after planning, 1", said)
        self.assertEqual([(each[0], each[1]) for each in self.fixers[1:]], [("3", ["cold-1:1"])])
        # Its fixer meets a gap again on the plan as it stands: it is left again, its open step taken out, and no fixer more is started.
        data = self.register()
        data["steps"]["3"] = {"rows": ["cold-1:1"], "way": "fix", "base": "a" * 40, "opened": "2026-12-14T00:00:00Z", "commit": ""}
        conduct.register.stamp(data, "cold-1:1", "gap", "2026-12-14T00:00:01Z", stage="answers", missing="the plan agrees with the code as it stands", plan=data["plan"], step="3")
        self.keep(data)
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertIn("- cold-1:1: its fixer met a gap the answers stage of the plan would have to decide (\"the plan agrees with the code as it stands\")", said)
        self.assertIn("- fix step 3 held nothing but findings left on a gap, and is taken out", said)
        self.assertNotIn("3", self.register()["steps"])
        self.assertEqual(len(self.fixers), 2, "no fixer more is started for it")

    def test_a_fix_whose_only_finding_meets_a_gap_is_taken_out_and_a_grave_one_is_put_to_the_owner_with_the_stage_to_go_back_to(self):
        self.found = {"security": [{**SECURITY, "grave": True}]}
        self.ways = {"security:1": ("the fix", "")}

        def gaps(command, project, environ, folder=None, given=None, minutes=None):
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
            self.ok("step", "2", "--fix", "security:1")
            self.ok("gap", "security:1", "answers", "the plan does not say whether a receipt is given")
            self.assertEqual(self.build("gate", "Nothing is mended: the plan does not say")[0], 1)
            return 0, 10.0

        conduct.session = gaps
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("- fix step 2 held nothing but findings left on a gap, and is taken out", said)
        self.assertNotIn("fix-read-2", self.names(), "nothing was changed, so nothing is read")
        self.assertIn("The end stops: 1 grave defects still stand", said)
        self.assertIn("Your choice: hold the slice and go back to the answers stage; or ship with it as an issue to be taken next.", said)
        self.assertNotIn("2", self.register()["steps"])
        code, said = self.end()
        self.assertIn("The end stops: 1 grave defects still stand", said, "run again, it is still the owner's, and no fixer is started")
        self.assertEqual(len(self.fixers), 1)

    def test_a_further_fix_round_asked_for_alone_after_the_readers_is_handed_its_text_and_says_what_it_fixed_and_what_it_left(self):
        self.found = {"security": [SECURITY], "cold-1": [COLD]}
        self.ways = {"security:1": ("the owner", ""), "cold-1:1": ("planning", "answers")}
        self.assertEqual(self.end()[0], 0)
        said = io.StringIO()
        self.assertEqual(conduct.main(["fix", str(self.folder), "no-such:1", "--command", "the session", "--audit"], said, self.machine), 1)
        self.assertIn("no-such:1 is no finding the readers kept", said.getvalue())
        said = io.StringIO()
        code = conduct.main(["fix", str(self.folder), "security:1", "--command", "the session", "--audit"], said, self.machine)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn("The fix is committed and audited: step 2, fixing security:1.", said.getvalue())
        self.assertIn("python3 -I " + str(HERE.as_posix()) + "/builder.py step planning/slice-001 2 --fix security:1", self.fixers[-1][3], "the fixer is handed its text")
        self.assertTrue((self.made / "audit-2.json").is_file(), "its lines are audited")
        held = tq.rq.findings_of(start.load(self.folder), self.register())
        self.assertNotIn("security:1", [each["finding"] for each in held["standing"]], "fixed, wherever the sorting had sent it")

        def gaps(command, project, environ, folder=None, given=None, minutes=None):
            self.fixers.append((environ["KD_STEP"], environ["KD_ROWS"].split("\n"), environ["KD_MODEL"], given, minutes))
            self.ok("step", environ["KD_STEP"], "--fix", "cold-1:1")
            self.ok("gap", "cold-1:1", "screens", "the plan gives no words for a start that fails")
            self.build("gate", "Nothing is mended: the plan does not say")
            return 0, 10.0

        conduct.session = gaps
        said = io.StringIO()
        code = conduct.main(["fix", str(self.folder), "cold-1:1", "--command", "the session", "--audit"], said, self.machine)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn("No fix step was committed: every finding met a gap. Left as follow-up issues, a gap of the plan each, opened with the pull request: cold-1:1.",
                      said.getvalue())
        self.assertEqual(conduct.builder.standing_gaps(self.register()), [], "nothing is sent back to planning")

    def test_after_the_owners_fix_round_for_a_grave_defect_the_end_run_again_tries_what_stands_and_goes_on_to_the_checks_before_the_pull_request(self):
        """Met on 2026-12-15: the owner answered "fix" to the grave defects the end stopped on. What follows the round is the end run again, from its
        records alone: the scripts on the new head, what still stands tried once more, then the checks before the pull request."""
        self.found = {"security": [{**SECURITY, "grave": True}], "cold-1": [{**COLD, "place": "till.py:3"}]}
        self.ways = {"security:1": ("the owner", ""), "cold-1:1": ("planning", "answers")}
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: 1 grave defects still stand", said)
        read = start.load(self.folder)
        (defect,) = tq.rq.owners_defects(read, tq.rq.findings_of(read, self.register()))
        self.assertEqual([tq.rq.way_back(each) for each in defect["findings"]], [tq.rq.THE_FIX], "a grave defect sent to the owner is held by a fix round")
        said = io.StringIO()
        self.assertEqual(conduct.main(["fix", str(self.folder), "security:1", "--command", "the session", "--audit"], said, self.machine), 0, said.getvalue())
        self.assertEqual(tq.rq.owners_defects(read, tq.rq.findings_of(read, self.register())), [], "nothing is the owner's any more")
        self.assertIn("stopped", self.record(), "the end's record still says it stopped: it is run again")
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names(), ["scripts", "lead-again", "cold-head"], "the scripts on the new head, what stands tried once more on the product as it "
                         "stands, and the head the round moved read cold once more")
        self.assertIn("The checks before the pull request (`request.py ready`):", said)
        self.assertNotIn("stopped", self.record())


ERRORS_PAGE = "planning/slice-001/pages/docs.payright.example-errors.txt"
RESEARCH = "planning/slice-001/006_research/payright.md"
STOPPED = {"harm": "stopped", "page": ERRORS_PAGE, "quote": "payment_not_settled (422): a refund was asked of a payment that is not settled.",
           "why": "A second press asks a refund of a payment already refunded, which the provider refuses."}
REFUND = {"place": "till.py:4", "meets": "a second press of Refund after a lost reply sends a second refund", "command": "python3 box.py refund twice", "ran": True,
          "grave": True}


class TheGraveHeldAgainstThePages(Ending):
    """Met in a real build: the owner was put a "grave" defect (a second press of Refund after a lost reply sends a second refund) that the plan's own
    kept page of the provider shows cannot do harm. Each grave defect standing without the owner's word is held against the plan's kept pages by one
    session before it reaches them, and goes to them whatever it says: the verdict is advice beside it (the owner, 2026-12-16, after the check's
    first trial said `stopped` for a truly grave defect in one run of three)."""

    def grave_one(self, **verdict):
        self.found = {"cold-1": [REFUND]}
        self.ways = {"cold-1:1": ("the owner", "")}
        self.verdicts = {"cold-1:1": verdict} if verdict else {}
        return self.end()

    def test_a_defect_the_kept_page_shows_stopped_still_goes_to_the_owner_with_the_page_beside_it_as_advice(self):
        code, said = self.grave_one(**STOPPED)
        self.assertEqual(code, 1, said)
        grave = [each for each in self.started if each[0] == "grave"]
        self.assertEqual(len(grave), 1)
        _name, kind, model, text, spec, minutes = grave[0]
        self.assertEqual((kind, model, minutes), ("grave", sessions.SONNET, sessions.STALL_MINUTES))
        self.assertNotIn("start", spec, "nothing runs in its room")
        self.assertFalse(self.rooms_read["grave"], "its room holds no reader's file")
        self.assertIn("1. `cold-1:1`: defect 1\n", text, "by the name of its first finding, then its title, the matching's words")
        self.assertIn("   - `cold-1:1` (grave), at till.py:4: a second press of Refund", text)
        self.assertIn("     its reader ran `python3 box.py refund twice`", text)
        self.assertIn(f"{RESEARCH}\n", text)
        self.assertIn("planning/slice-001/pages/\n", text)
        self.assertIn("The plan is in `planning/slice-001`: `building/slice-001/handover.md`", text, "the slice and the build's folder filled")
        self.assertIn(f"- cold-1:1: the outside system stops the harm, by the plan's page {ERRORS_PAGE}: it goes to the owner, this beside it", said)
        advice = (f"The check of the plan's pages: `{ERRORS_PAGE}` says \"payment_not_settled (422): a refund was asked of a payment that is not settled.\", so "
                  "the outside system stops this harm (A second press asks a refund of a payment already refunded, which the provider refuses.). Likely safe "
                  "to ship with it as an issue.")
        self.assertIn("The end stops: 1 grave defects still stand", said, "a verdict never keeps a defect from the owner")
        self.assertIn(f"   - cold-1:1 (grave), at till.py:4: a second press of Refund after a lost reply sends a second refund\n   {advice}\n   Your choice:", said)
        self.assertNotIn("lowered", said)
        verdict = self.record()["grave"]["verdicts"][0]
        self.assertEqual((verdict["defect"], verdict["harm"], verdict["findings"], verdict["head"]), ("cold-1:1", "stopped", ["cold-1:1"], self.git("rev-parse", "HEAD")))
        read = start.load(self.folder)
        (owner,) = tq.rq.owners_said(read, tq.rq.findings_of(read, self.register()))
        self.assertEqual(owner["page"], advice, "`steer.py next` shows the advice from the records alone")
        self.started.clear()
        self.assertEqual(self.end()[0], 1)
        self.assertNotIn("grave", self.names(), "a defect held once is not held again")
        code, words = self.request("owner", None, "cold-1:1", "Ship it as an issue.")
        self.assertEqual(code, 0, words)
        self.assertEqual(self.end()[0], 0)
        self.request("write", None)
        (issue,) = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertIn(f"Grave: yes.\n\n{advice}\n", issue["body"])
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- defect 1 (grave): {issue:cold-1:1}\n  - " + advice + "\n", text, "the list of what the owner shipped with carries the verdict's line")
        self.assertNotIn("Lowered", text)
        kept = self.register()
        (self.made / conduct.CUT).write_text(json.dumps({"cut": 1, "plan": kept["plan"], "steps": [{"step": "1", "rows": kept["steps"]["1"]["rows"]}]}), encoding="utf-8")
        where = io.StringIO()
        conduct.where_it_stands(read, self.machine, kept, where)
        self.assertIn("1 grave defects held against the plan's pages: 1 stopped by the outside system, by the page, 0 that can happen as claimed, 0 not said by the pages",
                      where.getvalue())

    def test_a_harm_that_reaches_stays_grave_and_goes_to_the_owner_with_the_page_quoted(self):
        code, said = self.grave_one(harm="reaches", page=ERRORS_PAGE, quote="not_found (404): there is no payment with that id.",
                                    why="The second refund is asked of a payment still settled.")
        self.assertEqual(code, 1, said)
        self.assertIn("The end stops: 1 grave defects still stand", said)
        self.assertIn("   - cold-1:1 (grave), at till.py:4", said)
        self.assertIn("   The check of the plan's pages: the harm can happen as claimed (The second refund is asked of a payment still settled.); "
                      f"`{ERRORS_PAGE}` says \"not_found (404): there is no payment with that id.\".\n", said)
        read = start.load(self.folder)
        (owner,) = tq.rq.owners_said(read, tq.rq.findings_of(read, self.register()))
        self.assertIn("the harm can happen as claimed", owner["page"], "`steer.py next` shows the page's line from the records alone")
        self.started.clear()
        self.assertEqual(self.end()[0], 1)
        self.assertNotIn("grave", self.names(), "held once, it is not held again")

    def test_a_harm_the_pages_do_not_say_stays_grave_and_the_owner_is_told_which_document_says_not_said(self):
        quote = "F3: The reply does not say whether the card was accepted."
        code, said = self.grave_one(harm="not said", page=RESEARCH, quote=quote, why="Research did not look at a refund asked twice.")
        self.assertEqual(code, 1, said)
        self.assertIn(f"   The plan's pages do not say what the outside system does here; `{RESEARCH}` says \"{quote}\" (Research did not look at a refund asked twice.).", said)
        self.request("owner", None, "cold-1:1", "Ship it as an issue.")
        self.assertEqual(self.end()[0], 0)
        self.request("write", None)
        (issue,) = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertIn("Grave: yes.", issue["body"])
        self.assertIn("Grave: yes.\n\nThe plan's pages do not say what the outside system does here", issue["body"])
        self.assertIn("  - The plan's pages do not say what the outside system does here", (self.made / "request.md").read_text(encoding="utf-8"))

    def test_a_file_refused_twice_is_said_failed_each_defect_goes_to_the_owner_said_unchecked_and_it_is_not_started_again_at_that_head(self):
        self.verdicts = {"cold-1:1": {**STOPPED, "quote": "a refund of a settled payment is refused"}}     # words that are on no page
        self.found = {"cold-1": [REFUND]}
        self.ways = {"cold-1:1": ("the owner", "")}
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertEqual(self.names().count("grave"), 2)
        self.assertIn("the grave defects' file did not pass twice", said)
        self.assertIn("word for word", said)
        self.assertIn("   The plan's pages were not checked: its session failed twice.\n", said)
        self.assertEqual(self.record()["grave"]["verdicts"], [], "nothing is kept of an unchecked word")
        self.started.clear()
        self.assertEqual(self.end()[0], 1)
        self.assertNotIn("grave", self.names())

    def test_where_no_grave_defect_stands_no_session_is_started_and_it_is_said_in_a_line(self):
        self.found = {"cold-1": [COLD]}
        self.ways = {"cold-1:1": ("planning", "answers")}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertNotIn("grave", self.names())
        self.assertIn("- the grave defects held against the plan's pages: none stands without the owner's word, so no session", said)


class TheDeliveredHeadReadCold(Ending):
    """Met in both builds of the second plugin: fix steps after the readers changed much of the code and were read only by the fix's narrow reader,
    and an audit of the delivered head found eleven defects in one and five in the other. The delivered head is read cold once more where it moved."""

    def test_a_head_the_readers_read_is_not_read_again_and_the_pull_request_says_why(self):
        self.found = {"cold-1": [COLD]}
        self.ways = {"cold-1:1": ("planning", "answers")}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertNotIn("cold-head", self.names())
        self.assertIn("- the cold read of the delivered head: no session: the delivered head is the one the cold readers read", said)
        answer, line = self.check("the readers")
        self.assertEqual(answer, "yes", line)
        self.assertIn("the delivered head was not read cold once more: the delivered head is the one the cold readers read", line)
        self.request("write", None)
        self.assertIn("the delivered head was not read cold once more: the delivered head is the one the cold readers read", (self.made / "request.md").read_text(encoding="utf-8"))
        self.git("commit", "-q", "--allow-empty", "-m", "A red round's fix, after the end")
        self.assertIn("and the branch has moved since to", self.check("the readers")[1], "a head no cold reader read is never said read")

    def head_found(self, matched=None):
        self.found = {"security": [SECURITY], "cold-1": [COLD], "cold-head": [
            {**COLD, "place": "till.py:3"}, {"place": "box.py:9", "meets": "a refund is sent twice", "command": "", "ran": False, "grave": True}]}
        self.ways = {"security:1": ("the fix", ""), "cold-1:1": ("planning", "answers")}
        if matched:
            def matching(spec, environ, given, minutes, folder):
                code = self.reading(spec, environ, given, minutes, folder)
                if environ["KD_SESSION"] == "matching-head":
                    pathlib.Path(environ["KD_OUT"], "groups.json").write_text(json.dumps(matched), encoding="utf-8")
                return code
            conduct.reading_session = matching
        return self.end()

    def test_a_head_a_fix_moved_is_read_cold_once_its_findings_matched_with_those_standing_and_one_defect_is_one_issue(self):
        code, said = self.head_found([{"defect": "a number kept for nothing", "findings": ["cold-1:1", "cold-head:1"]},
                                      {"defect": "a refund sent twice", "findings": ["cold-head:2"]}])
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names()[11:], ["matching", "lead", "sorting", "fix-2", "fix-read-2", "scripts", "lead-again", "cold-head", "matching-head"], said)
        self.assertIn("files of the product's code or its tests changed since the cold readers read", said)
        head = next(each for each in self.started if each[0] == "cold-head")
        self.assertEqual((head[1], head[2]), ("cold", sessions.SONNET))
        self.assertNotIn("planning", self.places["cold-head"], "its room is a cold reader's: no plan")
        matching = next(each for each in self.started if each[0] == "matching-head")
        self.assertIn("(cold-head)", matching[3])
        self.assertIn("(cold-1)", matching[3])
        self.assertNotIn("(security)", matching[3], "only the files of what still stands are handed")
        self.assertTrue((self.made / "read" / "groups-head.json").is_file())
        self.assertNotIn("The end stops", said, "a lead not run is not put to the owner, however its reader marked it")
        self.assertNotIn("grave", self.names())
        answer, line = self.check("the readers")
        self.assertEqual(answer, "yes", line)
        self.assertIn("the delivered head read cold once more (cold-head, at", line)
        self.assertIn(": 2 findings, 1 grave, 1 run", line)
        self.request("write", None)
        issues = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["key"], each["title"]) for each in issues], [("cold-1:1", "a number kept for nothing"), ("cold-head:2", "a refund sent twice")],
                         "what the head's read found of a defect standing joins it: one defect, one issue")
        self.assertIn("- `cold-head:1`, at till.py:3: a number no one reads is kept beside the price (found by the cold read of the delivered head)", issues[0]["body"])
        self.assertIn("(found by the cold read of the delivered head; a lead, not tried; its reader said it grave", issues[1]["body"])
        self.assertIn("Where it was sent: a lead, not tried", issues[1]["body"])
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- a refund sent twice (found by the cold read of the delivered head; a lead, not tried;", text)
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertEqual(self.started, [], "read once, matched once: nothing is started again")

    def test_a_grave_finding_the_head_read_ran_goes_through_the_grave_step_and_then_to_the_owner(self):
        self.found = {"security": [SECURITY], "cold-head": [REFUND]}
        self.ways = {"security:1": ("the fix", "")}
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertEqual(self.names()[-2:], ["cold-head", "grave"], "one finding in all: no matching")
        self.assertIn("1. `cold-head:1`: a second press of Refund", next(each for each in self.started if each[0] == "grave")[3])
        self.assertIn("The end stops: 1 grave defects still stand", said)
        self.assertIn("   - cold-head:1 (grave), at till.py:4", said)

    def test_a_head_read_that_fails_twice_is_said_read_by_no_one(self):
        self.found = {"security": [SECURITY]}
        self.ways = {"security:1": ("the fix", "")}
        self.bad = {"cold-head"}
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual(self.names().count("cold-head"), 2)
        words = "the delivered head, read cold, was read by no one: its reader (cold-head) ended of itself twice"
        self.assertIn(words, said)
        answer, line = self.check("the readers")
        self.assertIn("the delivered head was to be read cold once more (at", line)
        self.assertIn(words, line)
        self.started.clear()
        self.assertEqual(self.end()[0], 0)
        self.assertNotIn("cold-head", self.names(), "not read a third time")


class TheCommand(Ending):
    def test_the_end_is_written_with_its_command_and_its_options_and_nothing_else(self):
        for arguments in (["end", str(self.folder)], ["end", str(self.folder), "--command"], ["end", str(self.folder), "--light"],
                          ["end", str(self.folder), "--command", "x", "--other"], ["end", str(self.folder), "--command", "x", "--command", "y"]):
            said = io.StringIO()
            self.assertEqual(conduct.main(arguments, said, self.machine), 2, arguments)
        self.assertEqual(self.started, [])

    def test_a_light_slice_has_two_cold_readers(self):
        self.assertEqual(self.end("--light")[0], 0)
        self.assertEqual(sorted(name for name in self.names() if name.startswith("cold-")), ["cold-1", "cold-2"])

    def test_a_reading_alone_runs_the_readers_named_and_no_fixer_past_a_scripts_refusal_and_a_gap(self):
        # Met in the four arms' pass 1b: the end's readers could not be run on an arm built without the protocol's records, nor some readers alone.
        refuse = self.records_end

        def refused(grave=False):
            refuse(grave)
            held = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
            held["checks"][0]["refused"] = "the register's `journey-one` is not written"
            (self.made / "end.json").write_text(json.dumps(held), encoding="utf-8")
        self.records_end = refused
        kept = self.register()
        row = kept["rows"][0]["name"]
        start.register.stamp(kept, row, "gap", "2026-12-19T00:00:00Z", step="1", stage="answers", missing="what she is shown", plan=kept["plan"])
        self.keep(kept)
        code, said = self.end("--readers", "cold-1,cold-3,structure", "--no-fix")
        self.assertEqual(code, 0, said)
        self.assertEqual(sorted(self.names()), ["cold-1", "cold-3", "scripts", "structure"], "the readers named, and no matching, fixer nor later reader")
        self.assertIn(f"- {row} waits on a gap: read as built", said)
        self.assertIn("- the end's scripts refused, and the reading goes on (--no-fix):", said)
        self.assertIn("The readers have read, and no fixer is started (--no-fix)", said)
        self.assertTrue((self.made / "read" / "cold-3.jsonl").is_file())
        code, said = self.end("--readers", "cold-9")
        self.assertEqual(code, 1, said)
        self.assertIn("cold-9 is no reader of this slice: --readers names some of cold-1, cold-2, cold-3, walk", said)
        self.started.clear()
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn(f"{row} waits on a gap that went to the answers stage", said, "the whole end refuses while a row waits")

    def test_the_principles_ways_end_is_lean_by_default_and_mutates_the_slice_once_for_questions(self):
        # The owner's choice of 2026-12-19: two cold readers and the structure reader, the security reader where the plan asks for it, the others
        # only by `--readers`; one mutation of the slice's unit tests, for the pull request's questions, and no gate.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        code, said = self.end()
        self.assertEqual(code, 0, said)
        read = start.load(self.folder)
        readers = sorted(name for name in self.names() if not name.startswith(("fix", "matching", "lead", "sorting", "grave", "scripts", "cold-head")))
        self.assertEqual(readers, sorted(conduct.lean_readers(read)))
        self.assertTrue(set(readers) <= {"cold-1", "cold-3", "structure", "walk", "security"})
        self.assertIn("walk", self.names(), "the requirements walked in the running product against the plan")
        self.assertNotIn("tests", self.names())
        self.assertIn("The mutation of the slice's unit tests, from step 0's commit to", said)
        self.assertIn("findings", self.record()["mutation"], said)

    def test_a_stop_given_in_dollars_is_checked_before_each_session_and_passed_by_one_at_most(self):
        # Met in the four arms' pass 3: the runner checked its stop between stages only, and each end passed $10 by $1.30 to $1.75.
        code, said = self.end("--stop-at", "0.5")
        self.assertEqual(code, 1, said)
        self.assertIn("the stop given is reached: $0.50 spent by the build's sessions, at or past $0.5, before", said)
        self.assertEqual(len([name for name in self.names() if name != "scripts"]), 2, "one after another: two sessions of $0.25, and no third")
        self.assertEqual(self.end("--stop-at", "ten")[0], 1)

    def test_a_reading_alone_of_the_principles_way_makes_the_slices_mutation_and_the_fix_stage_goes_on_from_it(self):
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        code, said = self.end("--readers", "cold-1,cold-3,structure", "--no-fix")
        self.assertEqual(code, 0, said)
        self.assertIn("findings", self.record()["mutation"])
        self.assertIn("`end` run again without --no-fix goes on from here", said)
        self.started.clear()
        code, said = self.end("--readers", "cold-1,cold-3,structure")
        self.assertEqual(code, 0, said)
        self.assertFalse([name for name in self.names() if name.startswith("cold-") or name == "structure"], "the readers are not paid for again")

    def test_the_slices_mutation_is_made_before_the_fixers_whatever_stops_the_end_after(self):
        # Met in the 0.1.27 smoke run: the money's stop came during the fixes, and the mutation, made after them, never ran.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        original = conduct.TheEnd.the_fix

        def the_fix(the_end, found, tried, sure):
            raise conduct.Stop("the stop given is reached: $14.07 spent by the build's sessions, at or past $14")
        conduct.TheEnd.the_fix = the_fix
        self.addCleanup(setattr, conduct.TheEnd, "the_fix", original)
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("findings", self.record()["mutation"], "made before the fixers")

    def test_the_principles_ways_fix_takes_what_is_grave_or_breaks_a_requirement_one_defect_at_a_time_and_leaves_the_rest_as_notes(self):
        # The owner's choice of 2026-12-19, met in the four arms' pass 3: one fixer took 18 findings, and its mend of one made another grave.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        row = self.register()["rows"][0]["name"]
        self.found = {"cold-1": [dict(SECURITY, grave=True)], "structure": [dict(SECURITY, place="box.py:7")], "cold-3": [dict(SECURITY, place="box.py:9")]}
        self.ways = {name: ("the fix", "") for name in ("cold-1:1", "structure:1", "cold-3:1")}
        self.breaks = {"cold-3:1": row}
        self.walked = {self.items[0]: "does not hold"}
        self.ways["walk:1"] = ("the fix", "")
        code, said = self.end()
        # The owner's word for 0.1.29 (met in their build on 0.1.27: 38 fix sessions one after another, nine hours): only what is grave is fixed; a
        # finding that breaks a requirement and is not grave, a walk's among them, is filed as an issue with the pull request.
        self.assertEqual(sorted(names for _step, names, *_rest in self.fixers), [["cold-1:1"]], said)
        self.assertEqual(sorted(self.record()["notes"]), ["cold-3:1", "structure:1", "walk:1"])
        self.assertIn("3 findings are not fixed in this slice: notes, kept in building/slice-001/notes.md", said)

    def test_the_grave_findings_are_fixed_a_part_of_the_design_at_a_time_in_one_round(self):
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.found = {"cold-1": [dict(SECURITY, place="box.py:5", grave=True), dict(SECURITY, place="box.py:9", grave=True)],
                      "cold-3": [dict(SECURITY, place="till.py:3", grave=True)]}
        self.ways = {name: ("the fix", "") for name in ("cold-1:1", "cold-1:2", "cold-3:1")}
        self.broke = [dict(BROKE, grave=True)]          # what the fix's reader finds after the fixes is not fixed in a further round
        code, said = self.end()
        self.assertEqual(sorted(names for _step, names, *_rest in self.fixers), [["cold-1:1", "cold-1:2"], ["cold-3:1"]], said)
        self.assertNotIn("the second fix", said)
        self.assertEqual(conduct.groups_of(["a:1", "b:2"], {"a:1": {"place": "src/pay/refund.ts:3"}, "b:2": {"place": "src/pay/card.ts:9"}}, {}),
                         [["a:1", "b:2"]], "with no part the design names, by the top folder below the source's own")
        many = {f"c:{at}": {"place": f"src/x{at}.ts:1"} for at in range(1, 9)}
        self.assertEqual([len(each) for each in conduct.groups_of(list(many), many, {})], [6, 2], "no more than six findings for one session")

    def test_an_answer_the_planner_gives_a_finding_is_held_by_the_fix_step_that_builds_it_or_left_in_the_notes(self):
        # Met in the owner's build on 0.1.27: answers the planner wrote for readers' findings were held by no step, the request's check failed with
        # seven rows unheld, and the session made a step of its own by hand to hold them.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        original = conduct.planner.ask
        conduct.planner.ask = lambda read, machine, kept, row, stage, question, files, step, out, command=None, stamped=True: (
            {"says": "answered", "where": "008_answers.md", "answer": "she is told", "costly": False, "rows": [{"cold-1:1": "A945", "structure:1": "A946"}[row]]})
        self.addCleanup(setattr, conduct.planner, "ask", original)
        rows = self.register()["rows"]
        made_up = [dict(rows[0], name=name, criterion="made up", stamps=[]) for name in ("A945", "A946")]
        kept = self.register()
        kept["rows"] += made_up               # as the register made again holds the planner's answers
        self.keep(kept)
        self.found = {"cold-1": [dict(SECURITY, grave=True)], "structure": [dict(SECURITY, place="box.py:7")]}
        self.ways = {"cold-1:1": ("planning", "answers"), "structure:1": ("a line", "")}
        code, said = self.end()
        (step, names, _model, text, _minutes), = self.fixers
        self.assertIn("A945", self.register()["steps"][step]["rows"], "the answer is held by the fix step that builds it")
        self.assertIn("A945", text)
        self.assertIn("structure:1", self.record()["notes"])

    def test_a_room_whose_product_never_answered_is_no_try_and_the_end_says_why_no_session_started(self):
        # Met in the owner's build on 0.1.27: a fix made the product need a new setting, the rooms' product gave no answer, and two sessions that
        # never began were counted as the two tries ("did not pass twice (not run)").
        reading = self.reading

        def no_answer(spec, environ, given, minutes, folder):
            if environ["KD_KIND"] == "walk":
                pathlib.Path(folder).mkdir(parents=True, exist_ok=True)
                (pathlib.Path(folder) / "record.jsonl").write_text("", encoding="utf-8")
                pathlib.Path(spec["printed"]).write_text("Error: BLOB_TOKEN is not set\n", encoding="utf-8")
                return conduct.sessions.NO_ANSWER, 1.0
            return reading(spec, environ, given, minutes, folder)
        conduct.reading_session = no_answer
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("walk's room started no session: the product, started with the register's made-up settings, gave no answer at its port "
                      "(Error: BLOB_TOKEN is not set)", said)
        self.assertIn("start.py set SLICE made-up-settings", said)
        self.assertEqual(self.record()["sessions"] and [each for each in self.record()["sessions"] if each["name"] == "walk"][0]["how"], "a fault of the room")
        self.assertEqual(conduct.TheEnd(self.read(), self.machine, "x", io.StringIO()).tries("walk"), [], "a session that never began is no try")

    def test_a_fix_on_a_principles_build_is_opened_by_script_held_to_that_ways_commit_and_handed_its_commands(self):
        # Met in the owner's build on 0.1.27: the fixes were gated the protocol's way, refused 95 times over the marks of files the fix never touched.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.found = {"cold-1": [dict(SECURITY, grave=True)]}
        self.ways = {"cold-1:1": ("the fix", "")}
        code, said = self.end()
        (step, names, _model, text, _minutes), = self.fixers
        held = self.register()["steps"][step]
        self.assertEqual((held["way"], held.get("principles")), ("fix", True), said)
        self.assertIn("principles.py commit planning/slice-001", text)
        self.assertNotIn("builder.py gate", text)
        self.assertIn("never given by hand in front of a command", text)
        self.assertIn("That test is the only one the fix adds.", text, "the owner's word for 0.1.30: a fix adds its reproduction alone")
        self.assertTrue(held.get("commit"), self.principled_said)

    def test_the_principles_ways_end_asks_no_owner_and_keeps_its_notes_and_its_grave_findings_in_files(self):
        # Met in the 0.1.27 smoke run: the pull request was refused with a list for the owner, what the sorting sent to the owner went nowhere, and
        # the notes came out empty though "a line 2" and "the owner 4" were not fixed.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        asked, original = [], conduct.planner.ask
        conduct.planner.ask = lambda read, machine, kept, row, stage, question, files, step, out, command=None, stamped=True: (
            asked.append((row, stage)) or {"unanswered": "the planner did not return"})
        self.addCleanup(setattr, conduct.planner, "ask", original)
        self.found = {"cold-1": [dict(SECURITY, grave=True)], "structure": [dict(SECURITY, place="box.py:7")], "cold-3": [dict(SECURITY, place="box.py:9", grave=True)]}
        self.ways = {"cold-1:1": ("the owner", ""), "structure:1": ("a line", ""), "cold-3:1": ("the owner", "")}
        code, said = self.end()
        self.assertNotIn("each the owner's", said)
        self.assertEqual(sorted(asked), [("cold-1:1", "answers"), ("cold-3:1", "answers")], "the owner's way goes to the planner")
        self.assertEqual(sorted(self.record()["notes"]), ["cold-1:1", "cold-3:1", "structure:1"], "what was not fixed")
        self.assertIn("structure:1", (self.made / "notes.md").read_text(encoding="utf-8"))
        self.assertIn("2 grave findings stand; see building/slice-001/grave-standing.md", said, "one count line, no list for the owner")
        self.assertIn("cold-1:1", (self.made / "grave-standing.md").read_text(encoding="utf-8"))
        self.assertEqual(code, 0, said)

    def test_on_the_principles_way_a_commit_after_the_review_runs_the_checks_before_the_pull_request_and_nothing_else(self):
        # Met in the owner's build on 0.1.27: each small commit after the fixes (a setting, a line of a document, a dependency moved) made the end run
        # again from its scripts, its mutation, its leads and a fresh read: about 50 minutes a pass, four passes, and no pull request for hours.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.found = {"structure": [dict(SECURITY, place="box.py:7")]}
        scanned = []
        self.addCleanup(setattr, conduct, "scans_run", conduct.scans_run)
        conduct.scans_run = lambda read, machine, kept, options: scanned.append(machine.git("rev-parse", "HEAD")[1].strip()) or te.end.result("scans", [], "something")
        code, said = self.end()
        self.assertEqual(code, 0, said)
        reviewed = self.git("rev-parse", "HEAD")
        self.assertEqual(self.record()["reviewed"]["commit"], reviewed)
        self.lay({"docs/later.md": "A line written after the review.\n"})
        self.git("add", "docs/later.md")
        self.git("commit", "-q", "-m", "A line of a document, after the review")
        head = self.git("rev-parse", "HEAD")
        self.started, scripted = [], self.scripted
        code, said = self.end()
        self.assertEqual(code, 0, said)
        self.assertEqual((self.started, self.scripted - scripted), ([], 0), "no reader, no mutation, no lead, no fresh read, no `end.py all`")
        self.assertEqual(scanned, [head], "the scans on the new head")
        self.assertIn(f"- yes: the end's scripts: `end.py all` at {reviewed[:7]}, where the review was done; the scans again at {head[:7]}", said)
        self.assertEqual(self.record()["reviewed"]["commit"], reviewed, "the review stays of the commit it was done at")
        text = "\n".join(conduct.requesting.text_of_slice(start.load(self.folder), self.machine, self.register(), []))
        self.assertIn(f"The readers' findings, the fixes and the slice's mutation are of {reviewed[:7]}, where the review was done; the 1 commits after it "
                      "were held by the checks before this pull request alone.", text)

    def test_a_commit_before_the_review_is_done_or_on_the_protocol_way_starts_the_end_again_as_it_did(self):
        for way in ("principles", "protocol"):
            (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": way}), encoding="utf-8")
            (self.made / conduct.THE_END).unlink(missing_ok=True)
            code, said = self.end(*(["--no-fix"] if way == "principles" else []))
            self.assertNotIn("reviewed", self.record(), way)
            self.git("commit", "-q", "--allow-empty", "-m", f"Something after the end, on the {way} way")
            scripted = self.scripted
            self.end(*(["--no-fix"] if way == "principles" else []))
            self.assertEqual(self.scripted - scripted, 1, f"{way}: the end's scripts on the new head")
            self.assertNotIn("reviewed", self.record(), way)

    def test_a_grave_finding_of_new_behaviour_no_criterion_needs_is_placed_for_a_later_slice_and_one_the_plan_says_is_fixed(self):
        # The owner's rule for 0.1.30 (4 of 4): unless it is a reliability issue of the slice itself, what the end finds is not added to grow the
        # scope; it goes back to planning, placed where it fits in the plan.
        (self.made / conduct.CONDUCTED).write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        answers = {"cold-1:1": {"says": "later", "slice": "slice 2: refunds", "why": "no criterion of this slice refunds anything"},
                   "cold-3:1": {"says": "the plan says", "where": "008_answers.md:4", "answer": "the plan says she is told", "costly": False}}
        original = conduct.planner.ask
        conduct.planner.ask = lambda read, machine, kept, row, stage, question, files, step, out, command=None, stamped=True: dict(answers[row])
        self.addCleanup(setattr, conduct.planner, "ask", original)
        self.found = {"cold-1": [dict(SECURITY, grave=True)], "cold-3": [dict(SECURITY, place="till.py:3", grave=True)]}
        self.ways = {"cold-1:1": ("planning", "answers"), "cold-3:1": ("planning", "answers")}
        code, said = self.end()
        self.assertEqual([names for _step, names, *_rest in self.fixers], [["cold-3:1"]], "the plan says it: a defect of this slice, fixed as grave")
        placed = json.loads((self.made / conduct.planner.PLACED).read_text(encoding="utf-8"))
        self.assertEqual([(each["row"], each["slice"], each["from"]) for each in placed], [("cold-1:1", "slice 2: refunds", "a finding of the end")])
        self.assertIn("cold-1:1: placed for slice 2: refunds", (self.made / "notes.md").read_text(encoding="utf-8"))

    def test_the_security_reader_is_asked_for_by_the_plans_security_pass(self):
        read = start.load(self.folder)
        path = read["folder"] / "007_questions" / "security.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        table = ("# Security: slice 1\n\n## What someone who means harm would want\n| Wanted | Through | Worst from there | Asked |\n|---|---|---|---|\n"
                 "| credentials | `payment-request` | someone takes payments | {} |\n")
        path.write_text(table.format("yes"), encoding="utf-8")
        self.assertTrue(conduct.security_asked(read))
        self.assertIn("security", conduct.lean_readers(read))
        path.write_text(table.format("no: it carries no credential"), encoding="utf-8")
        self.assertFalse(conduct.security_asked(read))
        self.assertEqual(conduct.lean_readers(read), ["cold-1", "cold-3", "structure", "walk"])
        path.write_text("Skipped at the user's word, 2026-12-19: \"skip it\"\n", encoding="utf-8")
        self.assertTrue(conduct.security_asked(read), "nobody looked as an attacker would: the reader reads")

    def test_an_open_step_or_a_standing_gap_stops_the_end_before_anything_runs(self):
        kept = self.register()
        kept["steps"]["1"]["commit"] = ""
        self.keep(kept)
        code, said = self.end()
        self.assertEqual(code, 1, said)
        self.assertIn("step 1 is open and not committed: its gate comes first", said)
        self.assertEqual(self.started, [])

    def test_outside_the_vm_the_end_is_refused(self):
        self.machine.leave()
        self.assertEqual(self.end(), (1, f"- REFUSED: {conduct.start.INSIDE_ONLY}\n"))


class TheRoom(unittest.TestCase):
    """The room a session is run in, for real: a product of a few lines started at a port of its own and waited for, the session's command run on
    its text with what it needs in its environment, the product stopped after it; a session past its minutes ended and said so."""

    PRODUCT = ("import http.server, os, sys\n"
               "class H(http.server.BaseHTTPRequestHandler):\n"
               "    def do_GET(self):\n"
               "        self.send_response(200); self.end_headers(); self.wfile.write(os.environ['SHOP_KEY'].encode())\n"
               "    def log_message(self, *args):\n"
               "        pass\n"
               "print('started', flush=True)\n"
               "http.server.HTTPServer(('127.0.0.1', int(sys.argv[1])), H).serve_forever()\n")
    SESSION = ("import json, os, pathlib, sys, urllib.request\n"
               "text = sys.stdin.read()\n"
               "port = int(open(os.environ['KD_PID_AT']).read() and os.environ['KD_PORT'])\n"
               "got = urllib.request.urlopen(f'http://127.0.0.1:{port}/', timeout=5).read().decode()\n"
               "pathlib.Path(os.environ['KD_OUT'], 'findings.jsonl').write_text(json.dumps({'place': 'x:1', 'meets': text.strip() + ' ' + got, 'command': '', "
               "'ran': False, 'grave': False}) + '\\n')\n"
               "print(json.dumps({'type': 'result', 'subtype': 'success', 'num_turns': 1, 'total_cost_usd': 0.12}))\n")

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="kd-room-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        (self.top / "place").mkdir()
        (self.top / "out").mkdir()
        (self.top / "kept").mkdir()
        (self.top / "place" / "serve.py").write_text(self.PRODUCT, encoding="utf-8")
        (self.top / "place" / "session.py").write_text(self.SESSION, encoding="utf-8")

    def spec(self, port, command):
        return {"folder": str(self.top / "place"), "command": command, "start": f"{sessions.quoted(sys.executable)} -I serve.py {port}", "settings": {"SHOP_KEY": "made-up"},
                "port": port, "printed": str(self.top / "printed.txt"), "pid": str(self.top / "product.pid")}

    def test_the_product_is_started_the_session_run_on_its_text_and_the_product_stopped_after_it(self):
        ports, locks = sessions.claim(count=1, folder=self.top / "held")
        self.addCleanup(lambda: [lock.close() for lock in locks])
        environ = {**os.environ, "KD_OUT": str(self.top / "out"), "KD_PORT": str(ports[0]), "KD_PID_AT": str(self.top / "product.pid")}
        code, seconds = conduct.reading_session(self.spec(ports[0], f"{sessions.quoted(sys.executable)} -I session.py"), environ, "the text, on its standard input", 2,
                                                self.top / "kept")
        self.assertEqual(code, 0, (self.top / "kept" / "stderr.txt").read_text(encoding="utf-8"))
        self.assertGreaterEqual(seconds, 0)
        self.assertIn("the text, on its standard input made-up", (self.top / "out" / "findings.jsonl").read_text(encoding="utf-8"))
        self.assertEqual(conduct.of_the_record(self.top / "kept", code)["cost usd"], 0.12)
        self.assertIn("started", (self.top / "printed.txt").read_text(encoding="utf-8"))
        self.assertFalse(sessions.answers(ports[0]), "the product is stopped once the session has ended")

    def test_a_product_that_gives_no_answer_starts_no_session_and_is_said_a_fault_of_the_room(self):
        ports, locks = sessions.claim(count=2, folder=self.top / "held")
        self.addCleanup(lambda: [lock.close() for lock in locks])
        spec = {**self.spec(ports[0], f"{sessions.quoted(sys.executable)} -I session.py"), "port": ports[1], "wait": 2}
        code, _seconds = conduct.reading_session(spec, dict(os.environ), "text", 2, self.top / "kept")
        self.assertEqual(code, sessions.NO_ANSWER)
        self.assertIn("gave no answer at port", (self.top / "kept" / "stderr.txt").read_text(encoding="utf-8"))
        self.assertEqual(conduct.of_the_record(self.top / "kept", code)["how"], "a fault of the room")
        self.assertFalse((self.top / "out" / "findings.jsonl").exists())

    def test_a_session_past_its_minutes_is_ended_and_said_so(self):
        spec = {"folder": str(self.top / "place"), "command": f"{sessions.quoted(sys.executable)} -c \"import time; time.sleep(60)\""}
        code, seconds = conduct.reading_session(spec, dict(os.environ), "text", 0.05, self.top / "kept")
        self.assertIsNone(code)
        self.assertLess(seconds, 50)
        self.assertEqual(conduct.of_the_record(self.top / "kept", code)["how"], sessions.MINUTES)

    def test_a_session_the_tool_ended_at_a_money_ceiling_is_said_so_and_one_that_cost_much_is_not(self):
        (self.top / "kept" / "record.jsonl").write_text(json.dumps({"type": "result", "subtype": "error_max_budget_usd", "total_cost_usd": 3.02}) + "\n", encoding="utf-8")
        self.assertEqual(conduct.of_the_record(self.top / "kept", 1)["how"], sessions.MONEY, "a ceiling handed the tool by hand is still reported")
        (self.top / "kept" / "record.jsonl").write_text(json.dumps({"type": "result", "subtype": "success", "total_cost_usd": 35.5}) + "\n", encoding="utf-8")
        found = conduct.of_the_record(self.top / "kept", 0)
        self.assertEqual((found["how"], found["cost usd"]), (sessions.FINISHED, 35.5), "no money's verdict of the scripts' own; the cost kept as it was")

    def test_where_the_machine_cannot_keep_a_session_apart_it_says_why(self):
        self.assertEqual(sessions.apart(line=["no-such-tool-here", "--pid"]), (False, "`no-such-tool-here` is not on this machine"))

    @unittest.skipUnless(sys.platform.startswith("linux") and sessions.apart()[0], "a namespace of processes of its own is made by `unshare`, on Linux alone, "
                         "and only where the kernel lets a user make one: elsewhere the run is said as not kept apart, and the test above holds that")
    def test_a_session_kept_apart_sees_no_process_of_another_run(self):
        conduct.APART[:] = []
        self.addCleanup(conduct.APART.clear)
        spec = {"folder": str(self.top / "place"),
                "command": f"{sessions.quoted(sys.executable)} -c \"import os; print(len([p for p in os.listdir('/proc') if p.isdigit()]))\""}
        code, _seconds = conduct.reading_session(spec, dict(os.environ), "", 1, self.top / "kept")
        self.assertEqual(code, 0)
        self.assertLess(int((self.top / "kept" / "record.jsonl").read_text(encoding="utf-8").split()[0]), 10, "only the room's own processes are seen")


class TheModels(unittest.TestCase):
    def test_which_model_each_session_runs_on_is_one_table(self):
        self.assertEqual({kind for kind, model in sessions.MODELS.items() if model == sessions.OPUS}, {"security", "fix"})
        self.assertEqual(set(sessions.MODELS), {"cold", "walk", "tests", "code", "structure", "security", "reliability", "accessibility", "matching", "lead",
                                                 "sorting", "grave", "fix", "fix-read", "build", "step0", "cut"})
        self.assertEqual(sessions.ceilings(), (None, sessions.STALL_MINUTES))
        self.assertEqual(sessions.ceilings(2.0, 12), (2.0, 12), "a caller that gives its own keeps them")
        self.assertTrue(all(path.is_file() for path in conduct.TEXT_OF.values()), "the journeys step's text among them")


class TheRoomTakenAway(unittest.TestCase):
    def test_a_room_holding_a_read_only_file_is_taken_away_whole(self):
        import stat
        room = pathlib.Path(tempfile.mkdtemp(prefix="build-test-"))
        self.addCleanup(shutil.rmtree, room, ignore_errors=True)
        kept = room / "project" / ".git" / "objects" / "ab"
        kept.mkdir(parents=True)
        (kept / "cdef").write_bytes(b"kept as git keeps it")
        os.chmod(kept / "cdef", stat.S_IREAD)
        conduct.away(room)
        self.assertFalse(room.exists(), "git's objects are read-only, and Windows removes none until it is writable")

    def test_a_room_already_gone_is_no_error(self):
        conduct.away(pathlib.Path(tempfile.gettempdir()) / "build-test-no-such-room")


if __name__ == "__main__":
    unittest.main()
