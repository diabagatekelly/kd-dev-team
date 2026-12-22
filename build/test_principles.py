"""The principles way of building a step, by its script: the step opened by the conductor, its tests run and logged, the check that holds outcomes and
reports the rest, the exceptions, the trace and the commit. The project and the machine are the builder's tests' own. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tb = _load("test_builder")
principles = _load("principles")
principles.builder, principles.start, principles.register = tb.builder, tb.start, tb.start.register
start, builder = tb.start, tb.builder
ROW1, RENEW = tb.ROW1, tb.RENEW
PLAIN = tb.A_TEST.replace("# kd-holds: renew-and-pay / 1\n", "")       # no mark: the principles way has none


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


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


GAP_ANSWER = ("\n## A945: What she is told when her refund's reply is lost\nKind: chosen\nGap: renew-and-pay / 1\nSays: PayRight's refund is asked again with "
              "its reference when the office presses Refund again.\nRests on: the gap renew-and-pay / 1 met during the build\n")


class Principled(tb.Building):
    def setUp(self):
        super().setUp()
        self.ok("step", "1", ROW1, builder.PRINCIPLES)
        self.moved = ""
        self.addCleanup(setattr, principles, "started_elsewhere", principles.started_elsewhere)
        principles.started_elsewhere = lambda read, machine, kept: self.moved       # the product started elsewhere: its own tests below

    def principle(self, *arguments):
        said = io.StringIO()
        code = principles.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def traced(self, rows):
        (self.made / principles.TRACE).write_text(json.dumps({"rows": rows}), encoding="utf-8")

    def test_the_step_is_opened_the_principles_way_and_its_builders_commands_are_its_own(self):
        self.assertEqual(self.register()["steps"]["1"]["way"], "principles")
        code, said = self.principle("check")
        self.assertIn("The check holds.", said)

    def test_a_test_whose_first_run_passed_is_reported_never_seen_failing_and_one_seen_failing_is_not(self):
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL, RENEW: PLAIN})
        code, said = self.principle("check")
        self.assertEqual(code, 0, said)
        self.assertIn(f"- reported: {RENEW} was never seen failing: its first run passed", said)
        self.assertEqual(self.register()["steps"]["1"]["last check"]["reported"], {RENEW: "never seen failing: its first run passed"})
        (self.project / "till.py").write_text(tb.TILL.replace("renewal is recorded", "renewal was lost"), encoding="utf-8")
        self.principle("test", RENEW)
        (self.project / "till.py").write_text(tb.TILL, encoding="utf-8")
        log = [each for each in principles.logged(self.read()) if each["test"] == RENEW]
        self.assertEqual([each["passed"] for each in log], [True, False])

    def test_the_commit_holds_the_trace_and_every_report_mended_or_excepted(self):
        self.addCleanup(setattr, start, "client_of", start.client_of)
        start.client_of = lambda read: {"pick": "urllib", "names": ["urllib"]}       # the stack picks a client: each row's trace names a test through the product
        self.lay({RENEW: PLAIN})
        self.principle("test", RENEW)                               # seen failing first: no code yet
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL})
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertEqual(code, 1, said)
        self.assertIn("the trace (building/slice-001/trace.json) is not there or is not JSON", said)
        self.traced({ROW1: ["tests/test_missing.py"]})
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertIn(f"{ROW1} names tests/test_missing.py, which is no test file of the project", said)
        self.assertIn(f"{ROW1}'s trace names no test through the product: one of its tests speaks to the product whole with urllib", said)
        self.traced({ROW1: [RENEW]})
        code, said = self.principle("exception", "check", "uv run ruff check", "too short")
        self.assertIn("why is said in 8 words or more", said)
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertIn("trace names no test through the product", said, "a unit test does not prove a requirement")
        code, said = self.principle("check")
        self.assertIn(f"- reported: {ROW1}'s trace names no test through the product", said, "said by the check, refused by the commit")

    def test_only_a_criterion_of_the_slice_itself_must_name_a_test_through_the_product(self):
        # The owner's word for 0.1.30, met in their build on 0.1.27: 87 rows each with a test through the running product, the tests twice the code.
        self.addCleanup(setattr, start, "client_of", start.client_of)
        start.client_of = lambda read: {"pick": "urllib", "names": ["urllib"]}
        self.lay({RENEW: PLAIN, "box.py": tb.BOX, "till.py": tb.TILL})
        self.traced({ROW1: [RENEW]})
        read, kept = self.read(), self.register()
        passed = {RENEW: True}
        self.assertTrue(any("trace names no test through the product" in each
                            for each in principles.trace_wrong(read, self.machine, kept, "1", kept["steps"]["1"], passed)), "the slice's own criterion")
        for row in kept["rows"]:
            if row["name"] == ROW1:
                row["from"] = "answer A945: What she is told when her refund's reply is lost"
        self.assertEqual(principles.trace_wrong(read, self.machine, kept, "1", kept["steps"]["1"], passed), [],
                         "a row an answer adds is proved by direct tests where they reach it")

    def test_a_test_the_step_adds_that_drives_a_browser_is_a_journey_and_lives_with_them_never_in_the_fast_tests(self):
        # Met in the owner's build on 0.1.27: 24 of 60 test files drove a browser inside the one shuffled, parallel run under a 5-second limit.
        browsing = "tests/test_page_shown.py"
        self.lay({browsing: PLAIN.replace("import unittest", "import unittest  # with playwright's page")})
        code, said = self.principle("check")
        self.assertIn(f"- NO: {browsing} drives a browser (it names playwright): a test that drives a browser is a journey, or a screen's own test, and is "
                      "written where the journeys are", said)
        self.assertEqual(code, 1, said)

    def test_an_exception_is_recorded_and_counted(self):
        code, said = self.principle("exception", "unseen", RENEW, "it was written over the code an earlier step built already")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["steps"]["1"]["exceptions"][0]["kind"], "unseen")
        self.assertEqual(self.principle("exception", "other", RENEW, "x " * 9)[0], 1)

    def test_the_audit_and_the_end_read_a_rows_tests_from_the_trace(self):
        self.traced({ROW1: [RENEW, "tests/test_amount.py::the amount"]})
        held = self.register()["steps"]["1"]
        self.assertEqual(builder.tests_of(self.register(), held, "1", self.made), [(ROW1, RENEW), (ROW1, "tests/test_amount.py")])
        self.assertEqual(builder.trace_tests(self.made)[ROW1], [RENEW, "tests/test_amount.py"])

    def test_the_mutation_of_the_step_as_it_stands_is_run_and_says_its_seconds(self):
        self.lay({RENEW: PLAIN, "box.py": tb.BOX, "till.py": tb.TILL})
        self.traced({ROW1: [RENEW]})
        code, said = self.principle("mutation")
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r"The mutation of step 1 as it stands took \d+ seconds")
        self.assertIsNone(self.register()["steps"]["1"].get("commit") or None, "nothing of the step is committed or moved")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.register()["steps"]["1"]["base"])


    def test_the_commit_refuses_a_step_under_the_unit_floor_with_its_figure_its_files_and_the_two_ways_out(self):
        # The owner's choice of 2026-12-19: the principles way holds the floor as an outcome at its commit, as the protocol's gate does.
        self.lay({RENEW: PLAIN, "box.py": tb.BOX, "till.py": tb.TILL})
        self.traced({ROW1: [RENEW]})
        original = principles.check

        def check(read, machine, kept, out, record=True):
            held = kept["steps"]["1"]
            held["unit lines"] = {"run": 7, "of": 10, "floor": 80, "missed": {"till.py": 3}, "whole": []}
            held["last check"] = {"holds": True, "passed": {RENEW: True}, "missed": ["till.py"], "reported": {}}
            return True, ["till.py"]
        principles.check = check
        self.addCleanup(setattr, principles, "check", original)
        code, said = self.principle("commit", "Renewing: her renewal is recorded")
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: unit tests run 7 of the 10 lines of the product's code the step adds or changes (70%), under the floor of 80%; the lines no unit "
                      "test runs are in till.py (3 lines). Two honest ways out: a direct unit test of the behaviour those lines hold, seen failing first, that "
                      "imports the code and starts nothing; or, where only the product whole reaches them, `principles.py exception SLICE whole FILE WHY`", said)
        self.assertNotIn("till.py (reported by `check`", said, "said once")

    def test_the_entry_points_are_the_scripts_to_except_and_every_exception_is_counted(self):
        read, kept = self.read(), self.register()
        self.lay({"playhouse/__main__.py": "print('it starts')\n"})
        self.git("add", "playhouse/__main__.py")
        found = principles.entry_points(read, self.machine, kept, builder.tree(read, self.machine))
        self.assertEqual(found.get("playhouse/__main__.py"), "the file the register's `start` runs")
        held = {"exceptions": [{"kind": "whole", "target": "a"}, {"kind": "whole", "target": "b"}, {"kind": "unseen", "target": "c"}],
                "unit lines": {"entry points": [{"file": "playhouse/__main__.py", "lines": 4, "why": "x"}]}}
        self.assertEqual(principles.counted(held), {"whole": 2, "unseen": 1, "entry points": 1})

    def test_the_journeys_step_is_held_by_its_files_its_named_steps_and_each_run_alone_with_its_video_and_trace(self):
        # The owner's choice of 2026-12-19: the principles way's journeys step asks no red of a journey; the script holds what a journey leaves.
        for name, value in ((start.JOURNEYS_AT, "tests/journeys"), (start.JOURNEY_ONE, "uv run pytest {file} --output {out}")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        self.lay({".kd/journeys.json": json.dumps({"drawn": "made up", "journeys": {"J1": {"states": ["S1", "S2"], "rows": {"S2": [ROW1]}}}})})
        self.git("add", ".kd/journeys.json")
        self.git("commit", "-q", "-m", "The journeys drawn")
        kept = self.register()
        kept["rows"].append({"name": "J1", "criterion": "the journey J1", "journey": "1", "stamps": [], "shown": []})     # as the journeys step makes it
        held = {"way": "journeys", "principles": True, "rows": ["J1"], "base": self.git("rev-parse", "HEAD")}
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held),
                         ["the journey J1 (S1 to S2) has no file: one file of the journey tool marked `kd-journey: J1`",
                          f"{ROW1} is shown at S2 and no journey file the step adds names it as a step: in the file of J1, whose path passes S2, "
                          f"`test.step('{ROW1}: what the person sees there', ...)`"])
        self.lay({"tests/journeys/test_j1.py": tb.JOURNEY_FILE})
        self.git("add", "tests/journeys/test_j1.py")
        self.machine.told.insert(0, ("uv run pytest", (1, "FAILED: no renewal recorded")))
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held),
                         ["the journey J1 (tests/journeys/test_j1.py) fails run alone by `journey-one`: FAILED: no renewal recorded"])

        titles = [f"{ROW1}: her renewal is recorded"]

        def recorded(command, video=True):
            out = pathlib.Path(command.split("--output ")[-1].strip("'"))
            (out / "a").mkdir(parents=True, exist_ok=True)
            journey_trace(out / "a" / "trace.zip", titles)
            if video:
                (out / "a" / "video.webm").write_bytes(b"x")
            return 0, "1 passed"
        self.machine.told[0] = ("uv run pytest", lambda command: recorded(command, video=False))
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held),
                         ["the journey J1 (tests/journeys/test_j1.py) passes and leaves no video: the journey tool's settings record both, as step 0 left them"])
        self.machine.told[0] = ("uv run pytest", recorded)
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held), [])
        self.assertEqual({name: (each["passed"], each["video"], each["trace"]) for name, each in held["journeys run"].items()}, {"J1": (True, True, True)})
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, {"way": "principles"}), [], "a step of rows has no journeys to run")
        # Where the journey is written, never first at the slice's end (met in a real build, 2026-12-21): a row whose step its trace does not hold.
        titles[:] = ["renew-and-pay / one: her renewal is recorded"]
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held),
                         [f"tests/journeys/test_j1.py names {ROW1}'s step `{ROW1}: her renewal is recorded`, and the trace of its run holds no step whose "
                          f"title opens with `{ROW1}:` (its steps: renew-and-pay / one: her renewal is recorded): the step is named with its row's name and "
                          f"a colon at the front, as it runs (`test.step('{ROW1}: what she sees', ...)`), so that the end finds its frame"])
        titles[:] = [f"{ROW1}: her renewal of 2026 is recorded"]
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held), [], "the title as it ran, opening with its row and a colon")

    def test_a_fix_step_that_changes_a_journey_runs_it_and_holds_its_rows_frames(self):
        for name, value in ((start.JOURNEYS_AT, "tests/journeys"), (start.JOURNEY_ONE, "uv run pytest {file} --output {out}")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        self.lay({".kd/journeys.json": json.dumps({"drawn": "made up", "journeys": {"J1": {"states": ["S1", "S2"], "rows": {"S2": [ROW1]}}}}),
                  "tests/journeys/test_j1.py": tb.JOURNEY_FILE.replace(f'"{ROW1}: her renewal is recorded"', f'f"{ROW1}: {{said}}"')})
        self.git("add", ".kd/journeys.json", "tests/journeys/test_j1.py")
        self.git("commit", "-q", "-m", "The journeys")
        kept, held = self.register(), {"way": "fix", "principles": True, "rows": ["mend-1:1"], "base": self.git("rev-parse", "HEAD")}
        titles = ["something else"]

        def recorded(command):
            out = pathlib.Path(command.split("--output ")[-1].strip("'"))
            (out / "a").mkdir(parents=True, exist_ok=True)
            journey_trace(out / "a" / "trace.zip", titles)
            (out / "a" / "video.webm").write_bytes(b"x")
            return 0, "1 passed"
        self.machine.told.insert(0, ("uv run pytest", recorded))
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held, {}), [], "a fix that changes no journey runs none")
        self.assertNotIn("journeys run", held)
        said = principles.journeys_run(self.read(), self.machine, kept, held, {"tests/journeys/test_j1.py": "M"})
        self.assertEqual(len(said), 1, said)
        self.assertIn(f"tests/journeys/test_j1.py names {ROW1}'s step `{ROW1}: {{said}}`, and the trace of its run holds no step whose title opens with `{ROW1}:`", said[0])
        titles[:] = [f"{ROW1}: her renewal is recorded"]
        self.assertEqual(principles.journeys_run(self.read(), self.machine, kept, held, {"tests/journeys/test_j1.py": "M"}), [], "the templated title found expanded")
        self.assertEqual(held["journeys run"]["J1"]["passed"], True)

    def test_an_outside_systems_address_written_in_the_products_code_but_through_its_setting_is_refused(self):
        # Met in the four arms' pass 3: `const CARD_FORM = 'https://api.payright.example/card-form'`; its tests read the link and never followed it,
        # its journeys intercepted that very address, and only the outside tests failed.
        read = self.read()
        research = read["folder"] / "006_research"
        research.mkdir(exist_ok=True)
        (research / "payright.md").write_text('- F12: "Our card form is a page at https://api.payright.example/card-form."\n', encoding="utf-8")
        self.lay({"links.py": "# PayRight's card form is at https://api.payright.example/card-form\nimport os\n"
                              "BASE = os.environ.get('PAYRIGHT_API', 'https://api.payright.example')\nCARD_FORM = 'https://api.payright.example/card-form'\n"
                              "PAY = post('https://api.payright.example/payments', key=os.environ['PAYRIGHT_KEY'])\n"})
        self.git("add", "links.py")
        wrong, said = builder.gate_outside(read, self.machine, self.register(), "1", {}, {}, "")
        self.assertEqual([line.split(" writes ")[0] for line in wrong], ["links.py:4", "links.py:5"],
                         "a comment and a setting's default are passed over; a fixed address beside another setting's read is not")
        self.assertIn("api.payright.example, an outside system's address the plan's research names: the product reaches it through the setting", wrong[0])
        self.assertIn("api.payright.example", builder.outside_hosts(read))

    def test_a_test_or_helper_the_step_writes_that_fixes_a_port_is_refused_at_its_step(self):
        # Met in the four arms' pass 3: both builds' helpers started the product at a fixed port, one written, one taken from the register's address.
        self.lay({"tests/product.py": "ADDRESS = 'http://127.0.0.1:8602'\nPORT = urlsplit(ADDRESS).port\nFREE = 18000 + 7\n",
                  "tests/old.py": "ADDRESS = 'http://127.0.0.1:8600'\n"})
        said = principles.fixed_here(self.read(), {"tests/product.py": "A"})
        self.assertEqual([line.split(" fixes ")[0] for line in said], ["tests/product.py:1", "tests/product.py:2"], "only what the step wrote")
        self.assertIn("fixes the 8602 port: a test that starts or reaches the product takes its port from the system (port 0, or a free one it asks for)", said[0])
        self.assertIn("fixes the register's address's port", said[1])

    def test_a_settings_entry_naming_the_products_own_port_or_folder_is_refused(self):
        # Met in the four arms' pass 4: `settings = PORT,DATA_DIR`, the product's own, where the entry names an outside system's.
        kept = self.register()
        kept["entries"]["settings"] = {"holds": "the names of the two settings the product reads for PayRight's address and its secret key, a comma between "
                                                "(as `PAYRIGHT_URL,PAYRIGHT_SECRET_KEY`)", "by": "the builder", "value": "PORT,DATA_DIR", "proven": None}
        kept["entries"]["made-up-settings"] = {"holds": "", "by": "the builder", "value": "PORT=8000 DATA_DIR=data/", "proven": None}
        kept["entries"]["data"] = {"holds": "", "by": "the builder", "value": "data/", "proven": None}
        said = principles.settings_wrong(kept)
        self.assertEqual(len(said), 1, said)
        self.assertIn("names PORT, DATA_DIR, which `made-up-settings` gives the product's own port or data folder", said[0])
        self.assertIn("(as `PAYRIGHT_URL,PAYRIGHT_SECRET_KEY`)", said[0])
        kept["entries"]["settings"]["value"] = "PAYRIGHT_URL,PAYRIGHT_SECRET_KEY"
        self.assertEqual(principles.settings_wrong(kept), [])
        kept["entries"]["settings"]["value"] = "PAYRIGHT_URL PAYRIGHT_SECRET_KEY"
        self.assertIn("a comma between and nothing else", principles.settings_wrong(kept)[0])

    def test_an_entry_handed_with_its_words_keeps_them_when_taken_out_and_written_again(self):
        kept = self.register()
        kept["entries"]["settings"] = {"holds": "the names of the two settings (as `A,B`)", "by": "the builder", "value": "PORT,DATA_DIR", "proven": None}
        self.keep(kept)
        self.assertEqual(self.go("unset", "settings")[0], 0)
        self.assertEqual(self.go("set", "settings", "A,B")[0], 0)
        self.assertEqual(self.register()["entries"]["settings"]["holds"], "the names of the two settings (as `A,B`)")

    def planned(self, *answers):
        """Stand-ins for the planner's sessions, one after another: each writes its file (an answer or a case against) and, where given, changes a
        document of the plan."""
        seen, original = [], principles.planner.run_session

        def run(command, project, environ, folder, minutes, given):
            seen.append((environ["KD_KIND"], minutes, given))
            held, change = answers[len(seen) - 1]
            if change:
                path = pathlib.Path(project) / change[0]
                path.write_text(path.read_text(encoding="utf-8") + change[1], encoding="utf-8")
            if held is not None:
                (pathlib.Path(environ["KD_OUT"]) / ("answer.json" if environ["KD_KIND"] == "planner" else "against.json")).write_text(json.dumps(held), encoding="utf-8")
            return 0, 30.0
        principles.planner.run_session = run
        self.addCleanup(setattr, principles.planner, "run_session", original)
        self.machine.environ = {**self.machine.environ, principles.planner.COMMAND: "the planner"}
        return seen

    def test_a_gap_is_asked_of_the_planner_at_once_and_a_gap_the_plan_answers_already_changes_nothing(self):
        # The owner's choice of 2026-12-19, met in the four arms' pass 4: both runs stopped mid-slice on a gap, and the fix stage could not run.
        doc = sorted(path.name for path in self.read()["folder"].glob("0*.md"))[0]
        seen = self.planned(({"says": "the plan says", "where": f"planning/slice-001/{doc}:3", "answer": "the plan gives the address setting", "costly": False}, None))
        head = self.git("rev-parse", "HEAD")
        code, said = self.principle("gap", ROW1, "design", "The plan names no setting for the product's own public address", "src/links.js")
        self.assertEqual(code, 0, said)
        self.assertIn(f"{ROW1}: the plan says (planning/slice-001/{doc}:3): the plan gives the address setting", said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head, "nothing of the plan changed, nothing committed")
        self.assertEqual([kind for kind, *_rest in seen], ["planner"])
        self.assertIn("The builder points at: `src/links.js`", seen[0][2])
        self.assertEqual(seen[0][1], principles.planner.MINUTES)
        kept = self.register()
        self.assertEqual(builder.waiting(kept, "1"), [], "the row waits on nothing")
        self.assertEqual(principles.planner.counted(kept)["the plan says"], 1)

    def test_a_gap_the_plan_answers_elsewhere_is_a_defect_of_this_slice_built_as_the_plan_says(self):
        # The owner's rule for 0.1.30 (1 of 4): what the merged plan says and the code does not do is no gap, and grows nothing.
        doc = sorted(path.name for path in self.read()["folder"].glob("0*.md"))[0]
        self.planned(({"says": "the plan says", "where": f"planning/slice-001/{doc}:3", "answer": "the plan gives the address setting", "costly": False}, None))
        rows = len(self.register()["rows"])
        code, said = self.principle("gap", ROW1, "design", "The plan names no setting for the product's own public address")
        self.assertEqual(code, 0, said)
        self.assertIn("It is no gap: a defect of this slice, built as the plan says.", said)
        self.assertEqual(len(self.register()["rows"]), rows)

    def test_new_behaviour_is_answered_into_this_slice_only_where_a_criterion_of_the_slice_needs_it_and_names_it(self):
        # The owner's rule for 0.1.30 (2 of 4): an answer into this slice names the criterion of the slice that cannot hold without it.
        read = self.read()
        answer = {"says": "answered", "where": "008_answers.md:1", "answer": "the refund is asked again with its reference", "costly": False}
        self.assertIn("names the criterion of the slice that cannot hold without it", principles.planner.checked(answer, read, True, self.register()))
        self.assertIn("is no criterion of the slice", principles.planner.checked({**answer, "criterion": "A945"}, read, True, self.register()))
        self.assertEqual(principles.planner.checked({**answer, "criterion": ROW1}, read, True, self.register()), "")

    def test_new_behaviour_no_criterion_needs_is_placed_for_a_later_slice_and_nothing_is_built_for_it(self):
        # The owner's rule for 0.1.30 (3 of 4), met in their build on 0.1.27: the slice grew from 6 criteria to 87 rows as gaps were answered into it.
        seen = self.planned(({"says": "later", "slice": "slice 2: refunds", "why": "no criterion of this slice refunds anything"}, None))
        head, rows = self.git("rev-parse", "HEAD"), len(self.register()["rows"])
        code, said = self.principle("gap", ROW1, "answers", "What she is told when her refund's reply is lost")
        self.assertEqual(code, 0, said)
        self.assertIn(f"{ROW1}: not in this slice: placed for slice 2: refunds (no criterion of this slice refunds anything). Build without it: nothing is "
                      "built for it, no setting, no screen.", said)
        self.assertEqual((self.git("rev-parse", "HEAD"), len(self.register()["rows"])), (head, rows), "the plan unchanged, no row added")
        self.assertIn(f"only where a criterion of the slice itself (`{ROW1}`", seen[0][2], "the planner is handed the slice's own criteria")
        self.assertNotIn("[[", seen[0][2])
        self.assertIn("the slice of the set it fits (`planning/003_slices.md`)", seen[0][2])
        placed = json.loads((self.made / principles.planner.PLACED).read_text(encoding="utf-8"))
        self.assertEqual([(each["row"], each["slice"], each["from"]) for each in placed], [(ROW1, "slice 2: refunds", "a builder's gap")])
        self.assertIn("placed for slice 2: refunds", (self.made / "notes.md").read_text(encoding="utf-8"))
        self.assertIn("a later slice is named", principles.planner.checked({"says": "later", "why": "x"}, self.read(), False, self.register()))
        self.assertIn("the plan was changed all the same", principles.planner.checked({"says": "later", "slice": "slice 2", "why": "x"}, self.read(), True, self.register()))

    def test_where_the_planner_says_its_answer_is_is_read_leniently_against_the_slices_plan(self):
        # Met in the 0.1.27 smoke run: `008_answers.md:1112`, and a where with no line, were refused.
        read = self.read()
        doc = sorted(path.name for path in read["folder"].glob("0*.md"))[0]
        for where in (f"planning/slice-001/{doc}:3", f"{doc}:3", doc, f"planning/slice-001/{doc}", f"slice-001/{doc}:2"):
            with self.subTest(where=where):
                self.assertEqual(principles.planner.checked({"says": "the plan says", "where": where, "answer": "it says so"}, read, False, self.register()), "")
        self.assertIn("names no document of the plan", principles.planner.checked({"says": "the plan says", "where": "nothing.md:1", "answer": "x"}, read, False, self.register()))

    def test_the_next_answers_name_is_the_scripts_from_the_plan_as_it_stands(self):
        # Met in the 0.1.27 smoke run: every planner named its new answer A945, as none before it was kept.
        read = self.read()
        self.assertEqual(principles.planner.next_answer(read), "A945")
        seen = self.planned((None, None))
        self.principle("gap", ROW1, "answers", "What she is told when her refund's reply is lost")
        self.assertIn("A new answer is named A945", seen[0][2])
        self.assertIn("answers.py draw planning/slice-001", seen[0][2], "the planner is given the draws to put its change right by")

    def test_a_change_the_plans_draws_refuse_goes_back_to_the_planner_once_and_is_drawn_again(self):
        # Met in the 0.1.27 smoke run: 5 of 8 answers were refused as `stale`, as nothing drew the stages again after the planner's change.
        read = self.read()
        drawn, original = [], principles.planner.draw_stage
        refusals = ["A945 (line 1151): it speaks of PayRight and rests on no fact of payright.md", ""]

        def draw_stage(read_, machine, stage):
            drawn.append(stage)
            return refusals.pop(0) if stage == "answers" and refusals else ""
        principles.planner.draw_stage = draw_stage
        self.addCleanup(setattr, principles.planner, "draw_stage", original)
        stale = [["answers", "open facts"], ["answers", "open facts"], []]
        original_stale = principles.planner.stale_stages
        principles.planner.stale_stages = lambda read_: stale.pop(0) if stale else []
        self.addCleanup(setattr, principles.planner, "stale_stages", original_stale)
        answer = {"says": "answered", "where": "008_answers.md:1", "answer": "the refund is asked again with its reference", "costly": False, "criterion": ROW1}
        seen = self.planned((answer, ("planning/slice-001/008_answers.md", GAP_ANSWER)), (answer, None))
        code, said = self.principle("gap", ROW1, "answers", "What she is told when her refund's reply is lost")
        self.assertEqual([kind for kind, *_rest in seen], ["planner", "planner"], said)
        self.assertIn("the plan's own draw refused your change", seen[1][2])
        self.assertIn("rests on no fact of payright.md", seen[1][2])
        self.assertEqual(drawn[:1], ["answers"])

    def test_mid_build_an_answered_gap_is_drawn_by_its_own_stage_alone_and_the_later_stages_are_carried(self):
        # Met in the 0.1.27 planner's proof: drawing the whole plan again on a built branch made the design and the stack react to the code, and the
        # planner removed an answer and edited the design and the stack to get the draws through.
        drawn, original = [], principles.planner.draw_stage
        principles.planner.draw_stage = lambda read_, machine, stage: drawn.append(stage) or ""
        self.addCleanup(setattr, principles.planner, "draw_stage", original)
        stale = [["answers", "open facts", "design", "stack"], ["open facts", "design", "stack"]]
        original_stale = principles.planner.stale_stages
        principles.planner.stale_stages = lambda read_: stale.pop(0) if stale else ["open facts", "design", "stack"]
        self.addCleanup(setattr, principles.planner, "stale_stages", original_stale)
        answer = {"says": "answered", "where": "008_answers.md", "answer": "the refund is asked again with its reference", "costly": False, "criterion": ROW1}
        self.planned((answer, ("planning/slice-001/008_answers.md", GAP_ANSWER)))
        code, said = self.principle("gap", ROW1, "answers", "What she is told when her refund's reply is lost")
        self.assertEqual(drawn, ["answers"], said)
        self.assertEqual(self.git("log", "-1", "--format=%s"), f"The plan answers a gap: {ROW1}", said)
        self.assertIn("its later stages were not drawn again", (self.read()["folder"] / principles.planner.RECORD).read_text(encoding="utf-8"))

    def test_a_change_beyond_adding_the_answer_goes_back_to_the_planner_once_in_plain_words(self):
        original = principles.planner.draw_stage
        principles.planner.draw_stage = lambda read_, machine, stage: ""
        self.addCleanup(setattr, principles.planner, "draw_stage", original)
        read = self.read()
        design = sorted(path.name for path in read["folder"].glob("010_design*.md"))[0]
        answer = {"says": "answered", "where": "008_answers.md", "answer": "the refund is asked again with its reference", "costly": False, "criterion": ROW1}
        seen = self.planned((answer, (f"planning/slice-001/{design}", "\nA part more.\n")), (answer, None))
        code, said = self.principle("gap", ROW1, "answers", "What she is told when her refund's reply is lost")
        self.assertEqual(len(seen), 2, said)
        self.assertIn(f"Add the answer and change nothing that stands: {design} is not the answers' nor the questions' document", seen[1][2])
        self.assertIn("unanswered", said)
        self.assertEqual(self.git("status", "--porcelain", "--", "planning"), "", "what it changed is put back")
        answers_doc = read["folder"] / "008_answers.md"
        first = principles.planner.start.answers.read(answers_doc.read_text(encoding="utf-8"))[0]["name"]
        rewritten = answers_doc.read_text(encoding="utf-8").replace(f"## {first}:", f"## {first}x:", 1)
        self.assertIn(f"{first} is removed or changed", principles.planner.beyond_the_answer(read, {first: "x"}, {f"{first}x": "x"}, ["planning/slice-001/008_answers.md"], {}))
        self.assertEqual(principles.planner.beyond_the_answer(read, {first: "x"}, {first: "y"}, ["planning/slice-001/008_answers.md"], {"changes": first}), "",
                         "one existing answer the planner names may change")

    def test_a_gap_of_the_stack_is_settled_in_the_criterion_or_the_stack_and_an_answer_that_changes_neither_does_not_hold(self):
        # Met in two real builds, 2026-12-22: the planner answered that the stack's document was at fault, changed nothing, and the gate went on
        # refusing the workflow's line three sessions in turn.
        original = principles.planner.draw_stage
        drawn = []
        principles.planner.draw_stage = lambda read_, machine, stage: drawn.append(stage) or ""
        self.addCleanup(setattr, principles.planner, "draw_stage", original)
        original_stale = principles.planner.stale_stages
        principles.planner.stale_stages = lambda read_: ["stack"] if not drawn else []
        self.addCleanup(setattr, principles.planner, "stale_stages", original_stale)
        answer = {"says": "answered", "where": "008_answers.md", "answer": "the criterion stands, and the stack's document is the one at fault", "costly": False,
                  "criterion": ROW1}
        question = "The criterion asks the advisories read at each push, and the stack reads them once a slice"
        seen = self.planned((answer, ("planning/slice-001/008_answers.md", GAP_ANSWER)), (answer, None))
        head = self.git("rev-parse", "HEAD")
        code, said = self.principle("gap", ROW1, "stack", question)
        self.assertEqual(len(seen), 2, said)
        self.assertIn("a gap of the stack stage is settled in the plan: the criterion changed to what the stack does, or the stack's document changed", seen[1][2])
        self.assertIn("unanswered", said)
        self.assertEqual(self.git("rev-parse", "HEAD"), head, "nothing of the plan is committed")
        self.assertIn("stack.py draw planning/slice-001", seen[0][2], "the stack's own draw is the planner's for a gap of the stack")
        self.assertIn("Where a criterion and the stack disagree", seen[0][2])
        drawn.clear()
        settled = {**answer, "answer": "the stack reads the advisories at every push too, in its workflow", "where": "012_stack.md"}
        self.planned((settled, ("planning/slice-001/012_stacked.md", "\n<!-- drawn again by the stack's own script -->\n")))
        code, said = self.principle("gap", ROW1, "stack", question)
        self.assertEqual(code, 0, said)
        self.assertIn("The plan's change is committed on the branch", said)
        self.assertIn("The stack's drawing changed: the step lays what it now says, as step 0 would", said)
        self.assertEqual(drawn, ["stack"])
        self.assertTrue(principles.start.restacked(self.read(), self.register()))

    def test_a_gap_the_planner_does_not_answer_is_recorded_unanswered_and_the_builder_goes_on(self):
        self.planned((None, None))
        code, said = self.principle("gap", ROW1, "design", "The plan names no setting for the product's own public address")
        self.assertEqual(code, 0, said)
        self.assertIn("Take the reading that fits the plan best, build on it, and go on", said)
        (row, each), = principles.planner.unanswered(self.register())
        self.assertEqual(row, ROW1)
        self.assertTrue(each["says"].startswith("unanswered: the planner did not return"))

    def test_a_costly_answer_is_argued_against_once_and_settled_and_the_plans_change_committed_alone(self):
        read = self.read()
        where = "planning/slice-001/008_answers.md"
        answer = {"says": "answered", "where": f"{where}:1", "answer": "the token is kept until the payment is known", "costly": True, "criterion": ROW1}
        seen = self.planned((answer, (where, GAP_ANSWER)),
                            ({"against": "a kept token is a stored secret"}, None), (dict(answer, answer="the token is kept, as the plan's research allows"), None))
        self.lay({"till.py": tb.TILL})                     # the builder's own work, in no commit, which the plan's commit leaves alone
        code, said = self.principle("gap", ROW1, "answers", "Where is the card token kept between a lost reply and Look again")
        self.assertEqual([kind for kind, *_rest in seen], ["planner", "against", "planner"], said)
        self.assertIn("Another planner argued against it: a kept token is a stored secret", seen[2][2])
        self.assertIn("The plan's change is committed on the branch", said)
        self.assertEqual(self.git("log", "-1", "--format=%s"), f"The plan answers a gap: {ROW1}")
        self.assertIn("till.py", self.git("status", "--porcelain"), "the builder's work is left out of that commit")
        self.assertIn(ROW1, (read["folder"] / principles.planner.RECORD).read_text(encoding="utf-8"))
        self.assertEqual(self.register()["steps"]["1"]["base"], self.git("rev-parse", "HEAD"), "the step's work lies on the plan's answer")
        # Met in the owner's build on 0.1.27: the register kept the plan's mark from before the answer, and every `start.py set` after it refused.
        self.assertEqual(self.register()["plan"], start.load(self.folder)["plan mark"], "the register is made again on the plan as committed")
        code, said = self.go("set", "made-up-settings", "REPLACE_BANK_KEY=none")
        self.assertEqual(code, 0, said)

    def answered_as_on_0_1_27(self):
        """A gap answered as 0.1.27 left it: the plan's answer committed by the planner, and the register still of the plan's mark before it."""
        read = self.read()
        answers = read["folder"] / "008_answers.md"
        answers.write_text(answers.read_text(encoding="utf-8") + GAP_ANSWER, encoding="utf-8")
        (read["folder"] / principles.planner.RECORD).write_text("# Gaps answered during the build\n\n## renew-and-pay / 1, step 1\n", encoding="utf-8")
        self.git("add", "--", "planning")
        self.git("commit", "-q", "-m", f"{principles.planner.SUBJECT}{ROW1}")
        self.assertTrue(start.state(self.read(), self.register()).startswith("stale"))

    def test_a_gap_named_for_no_stage_of_planning_is_refused_and_told_the_scripts_are_no_gap(self):
        # Met in the owner's build on 0.1.27: `gap ... build ...` asked of the build's own scripts.
        code, said = self.principle("gap", ROW1, "build", "The builder's script refuses what the plan allows here")
        self.assertEqual(code, 1, said)
        self.assertIn("'build' is no stage of planning", said)
        self.assertIn("A question about the build's own scripts is no gap", said)

    def test_a_register_stale_only_by_the_planners_answers_is_made_again_by_set_and_register(self):
        # Met in the owner's build on 0.1.27: the register kept the plan's mark from before the answer; `set` refused it as stale, and `register`
        # refused the plan as not drawn, its later stages carried as the planner leaves them.
        self.answered_as_on_0_1_27()
        code, said = self.go("set", "made-up-settings", "REPLACE_BANK_KEY=none")
        self.assertEqual(code, 0, said)
        self.assertIn("the register is made again: the plan changed only by the answers its planner gave", said)
        self.assertEqual(self.register()["entries"]["made-up-settings"]["value"], "REPLACE_BANK_KEY=none")
        self.assertFalse(start.state(self.read(), self.register()).startswith("stale"))
        self.answered_as_on_0_1_27()
        self.assertEqual(self.go("register")[0], 0)

    def test_any_other_change_to_the_plan_is_refused_as_before(self):
        self.answered_as_on_0_1_27()
        read = self.read()
        design = sorted(read["folder"].glob("010_design*.md"))[0]
        design.write_text(design.read_text(encoding="utf-8") + "\nA part more.\n", encoding="utf-8")
        self.git("add", "--", "planning")
        self.git("commit", "-q", "-m", "a change to the design")
        code, said = self.go("set", "made-up-settings", "REPLACE_BANK_KEY=none")
        self.assertEqual(code, 1, said)
        self.assertIn("the plan changed after the register was made", said)

    def test_what_a_session_changed_after_its_steps_commit_is_committed_on_that_step_by_script(self):
        # Met in the owner's build on 0.1.27: after step 8's commit its session added a line to a document, and the build stopped with one file in no
        # commit; the session committed it by hand. The commit itself leaves nothing behind (it refuses a project that changed while it checked).
        kept = self.register()
        kept["steps"]["1"]["commit"] = self.git("rev-parse", "HEAD")
        self.keep(kept)
        self.lay({"NOTES.md": "One line added after the commit.\n"})
        said = io.StringIO()
        self.assertIsNone(principles.after_commit(self.read(), self.machine, self.register(), "1", said), said.getvalue())
        held = self.register()["steps"]["1"]
        self.assertEqual(held["commit"], self.git("rev-parse", "HEAD"))
        self.assertEqual(self.git("log", "-1", "--format=%s"), "Step 1: what its session changed after its commit")
        self.assertEqual(self.git("status", "--porcelain", "--", "NOTES.md"), "")
        self.assertTrue(held.get("after commit"))

    def test_the_check_names_each_entry_still_owed_and_what_it_is_for(self):
        kept = self.register()
        kept["entries"]["subscriber-link"] = {"holds": "the path of a subscriber's link, with {code}", "by": "the builder", "value": "", "proven": None}
        self.keep(kept)
        code, said = self.principle("check")
        self.assertIn("- reported: the register's `subscriber-link` is still owed: the path of a subscriber's link, with {code}. Written with `start.py set "
                      "SLICE subscriber-link VALUE`", said)

    def test_a_test_never_seen_failing_is_offered_a_run_on_the_code_as_it_was(self):
        self.lay({"box.py": tb.BOX, "till.py": tb.TILL, RENEW: PLAIN})
        code, said = self.principle("check")
        self.assertIn(f"run it now on the code as it was when the step was opened, `principles.py test SLICE --before {RENEW}`", said)
        self.principle("test", "--before", RENEW)
        self.assertTrue([each for each in principles.logged(self.read()) if each.get("before") and not each["passed"]], "it fails on the code as it was")
        code, said = self.principle("check")
        self.assertNotIn(f"{RENEW} was never seen failing", said)

    def test_a_product_that_fixes_its_port_or_its_data_folder_is_said_so_plainly(self):
        principles.started_elsewhere = type(self).real_moved
        read, kept = self.read(), self.register()
        self.assertIn("no setting of `made-up-settings` holds the address's port (8000): the product fixes its port in its source",
                      principles.started_elsewhere(read, self.machine, kept))
        kept["entries"]["made-up-settings"] = {"holds": "", "by": "the builder", "value": "PORT=8000", "proven": None}
        asked = []
        self.machine.answers = lambda process, address: asked.append(address) or False
        said = principles.started_elsewhere(read, self.machine, kept)
        self.assertRegex(said, r"started with PORT=\d+, the product did not answer at http://127\.0\.0\.1:\d+: it reads its port")
        self.assertNotIn(":8000", asked[0])
        self.machine.answers = lambda process, address: True
        self.assertEqual(principles.started_elsewhere(read, self.machine, kept), "")


Principled.real_moved = staticmethod(principles.started_elsewhere)


if __name__ == "__main__":
    unittest.main()
