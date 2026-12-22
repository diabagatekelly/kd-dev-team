"""The pull request, each check both ways: what is checked before it is opened, a yes where it holds and a no that says what to do where it does
not; what is written in the VM and copied out; the pull request opened from the owner's machine on a made-up code host with a local bare
repository as the remote; its checks watched to a settled result, no result never green, three red rounds the owner's; an outside reviewer's
comments and the verdict on each; after the merge, the VM destroyed only once its commits and records are out; and the small lane started in a
new copy of the merged default branch from the records copied out. The project and the machine are the builder's tests' own (`test_builder.py`):
real git, the playhouse's plan, real runs of Python's own test runner on a small made-up product. The code host's tool is a made-up one in
Python, and nothing is destroyed. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import shlex
import shutil
import subprocess
import sys
import textwrap
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tf = _load("test_fix")
tb, te = tf.tb, tf.te
rq = _load("request")
rq.fixing = tf.fx                                                   # one copy of each script
rq.reading, rq.builder, rq.start, rq.end, rq.register = tf.fx.reading, tb.builder, tb.start, te.end, tb.start.register
rq.Refused = tf.fx.reading.Refused
builder, start = tb.builder, tb.start
ROW1, FINDING = tb.ROW1, tf.FINDING
README = "# The till\n\n```sh\nuv sync --frozen\nsh check.sh\n```\n"
ASSUMED = "# Assumed\n\nNothing: no fake here answers what no research holds.\n"
COLD = {"place": "till.py:2", "meets": "a number no one reads is kept beside the price", "command": "grep -n SEASON till.py", "ran": True, "grave": False}
GH = textwrap.dedent('''
    """A made-up code host's tool: what it is asked is kept in calls.log, and it answers from the files of its folder (FAKE_GH)."""
    import json, os, pathlib, sys
    state = pathlib.Path(os.environ["FAKE_GH"])
    args = sys.argv[1:]
    with open(state / "calls.log", "a", encoding="utf-8") as log:
        log.write(json.dumps(args) + "\\n")
    def held(name, default):
        path = state / name
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default
    def option(name):
        return args[args.index(name) + 1] if name in args else None
    pulls = held("pulls.json", [])
    if args[:2] == ["auth", "status"]:
        if (state / "signed-out").exists():
            print("You are not logged into any GitHub hosts.", file=sys.stderr)
            sys.exit(1)
        print("code.example\\n  Logged in to code.example account someone (GH_TOKEN)")
    elif args[:2] == ["pr", "list"]:
        print(json.dumps([{"number": p["number"], "url": p["url"]} for p in pulls if p["head"] == option("--head") and p["state"] == "OPEN"]))
    elif args[:2] == ["pr", "create"]:
        pulls.append({"number": len(pulls) + 1, "url": f"https://code.example/someone/till/pull/{len(pulls) + 1}", "head": option("--head"), "base": option("--base"),
                      "title": option("--title"), "body": pathlib.Path(option("--body-file")).read_text(encoding="utf-8"), "state": "OPEN"})
        (state / "pulls.json").write_text(json.dumps(pulls), encoding="utf-8")
        print(pulls[-1]["url"])
    elif args[:2] == ["pr", "edit"]:
        for p in pulls:
            if p["head"] == args[2]:
                p.update(title=option("--title"), body=pathlib.Path(option("--body-file")).read_text(encoding="utf-8"))
        (state / "pulls.json").write_text(json.dumps(pulls), encoding="utf-8")
    elif args[:2] == ["pr", "checks"]:
        answers = held("checks.json", None)
        if answers is None:
            print(f"no checks reported on the '{args[2]}' branch", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(answers[0]))
        if len(answers) > 1:
            (state / "checks.json").write_text(json.dumps(answers[1:]), encoding="utf-8")
    elif args[:2] == ["run", "view"]:
        refused = state / f"log-{option('--job')}.refused"
        if refused.is_file():
            print(refused.read_text(encoding="utf-8"), file=sys.stderr)
            sys.exit(1)
        print((state / f"log-{option('--job')}.txt").read_text(encoding="utf-8"))
    elif args[:2] == ["run", "rerun"]:
        print(f"Requested rerun of the failed jobs of run {args[2]}")
    elif args[0] == "api" and args[1].startswith("repos/{owner}/{repo}/check-runs/"):
        print(json.dumps(held("annotations-" + args[1].split("/")[4] + ".json", [])))
    elif args[0] == "api" and args[1].startswith("repos/{owner}/{repo}/actions/jobs/"):
        print(json.dumps(held("job-" + args[1].rsplit("/", 1)[1] + ".json", {"steps": [{"name": "Set up job", "conclusion": "success"}]})))
    elif args[:2] == ["pr", "view"]:
        p = next(p for p in pulls if p["head"] == args[2])
        print(json.dumps({"number": p["number"], "url": p["url"], "state": p["state"], "mergedAt": p.get("mergedAt", ""), "author": {"login": "the-owner"},
                          "comments": held("comments.json", []), "reviews": held("reviews.json", [])}))
    elif args[:2] == ["issue", "list"]:
        print(json.dumps([{"number": i["number"], "url": i["url"], "body": i["body"]} for i in held("issues.json", [])]))
    elif args[:2] == ["label", "create"]:
        labels = held("labels.json", [])
        (state / "labels.json").write_text(json.dumps(sorted(set(labels) | {args[2]})), encoding="utf-8")
    elif args[:2] == ["issue", "create"]:
        wanted = [args[at + 1] for at, each in enumerate(args[:-1]) if each == "--label"]
        if [each for each in wanted if each not in held("labels.json", [])]:
            print(f"could not add label: '{[each for each in wanted if each not in held('labels.json', [])][0]}' not found", file=sys.stderr)
            sys.exit(1)
        if option("--title") in held("refused-issues.json", []):
            print("could not create the issue: a made-up refusal", file=sys.stderr)
            sys.exit(1)
        issues = held("issues.json", [])
        issues.append({"number": len(issues) + 1, "url": f"https://code.example/someone/till/issues/{len(issues) + 1}", "title": option("--title"),
                       "body": pathlib.Path(option("--body-file")).read_text(encoding="utf-8"), "label": option("--label"),
                       "labels": [args[at + 1] for at, each in enumerate(args[:-1]) if each == "--label"]})
        (state / "issues.json").write_text(json.dumps(issues), encoding="utf-8")
        print("Creating issue in someone/till\\n" + issues[-1]["url"])
    elif args[0] == "api":
        print(json.dumps(held("line-comments.json", [])))
    else:
        print("made-up gh: no answer for " + " ".join(args), file=sys.stderr)
        sys.exit(2)
''')


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


def lines(*held):
    return "".join(json.dumps(each) + "\n" for each in held)


class Host(tb.Room):
    """The builder's room, and the VM tool's copy out of the VM: a folder of the VM's copy, named at the path the project has on the owner's machine,
    copied whole to the folder named. Nothing is ever destroyed through it."""

    def tool(self, *arguments, timeout=120, given=None):
        if arguments[0] == "cp":
            self.asked.append("sbx " + " ".join(arguments))
            inside = arguments[1].split(":", 1)[1]
            shutil.copytree(self.copy / inside[inside.rindex("/building/") + 1:], arguments[2])
            return 0, ""
        assert arguments[0] != "rm", "a test destroys nothing through the VM tool"
        return super().tool(*arguments, timeout=timeout, given=given)


class Requesting(tf.Fixing):
    """Step 1 built and committed by its gate with a README and `assumed.md`, the register cut to the rows its steps built (as the fixture's end place
    has it), and the records of stages 18 to 22 as their scripts keep them: the end's checks at the head with nothing found, a first slice; a walk where
    every item holds, one cold reader's finding it ran, the matching's one group, and that finding sorted to a line."""
    at = "step 1 gated, with its readme"
    machine_ = Host

    def lay_out(self):
        at, self.at = self.at, "building"
        try:
            tb.Building.lay_out(self)
        finally:
            self.at = at
        self.ok("step", "1", ROW1)
        self.cycle()
        self.lay({"README.md": README, "assumed.md": ASSUMED})
        self.ok("gate", "Renewing: she is shown her renewal is recorded")

    def setUp(self):
        super().setUp()
        kept = self.register()
        built = {row for step in kept["steps"].values() for row in step["rows"]}
        kept["rows"] = [row for row in kept["rows"] if row["name"] in built]
        self.keep(kept)
        self.records()

    def records(self, compare=None, **more):
        head = self.git("rev-parse", "HEAD")
        checks = [{"check": name, "findings": [], "looked at": "something", "not run": []} for name in te.end.ORDER]
        checks[te.end.ORDER.index("compare")] = compare or {"check": "compare", "findings": [], "looked at": "nothing",
                                                             "not run": ["not run: no captures kept at an earlier merge were named (--kept): a first slice has none"]}
        (self.made / "end.json").write_text(json.dumps({"end": 1, "at": "t", "commit": head, "checks": checks, **more}), encoding="utf-8")
        folder = self.made / "read"
        folder.mkdir(exist_ok=True)
        read = start.load(self.folder)
        items = [name for name, _what in tf.fx.reading.items(read, self.register())]
        (folder / "walk.jsonl").write_text(lines(*({"item": name, "result": "holds", "did": "followed it"} for name in items)), encoding="utf-8")
        (folder / "cold-1.jsonl").write_text(lines(COLD), encoding="utf-8")
        (folder / "groups.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1"]}]), encoding="utf-8")
        (folder / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "a line", "stage": ""}), encoding="utf-8")

    def request(self, *arguments, machine=None, gh=None, destroying=None):
        said = io.StringIO()
        code = rq.main([arguments[0], *[str(self.folder) if each is None else str(each) for each in arguments[1:]]], said, machine or self.machine,
                       gh or rq.GH, destroying)
        return code, said.getvalue()

    def check(self, name):
        read = start.load(self.folder)
        found = rq.one_check(dict(rq.SLICE_CHECKS)[name], read, self.machine, self.register())
        return found

    def no(self, name, *words):
        answer, said = self.check(name)
        self.assertEqual(answer, "no", said)
        for each in words:
            self.assertIn(each, said)
        return said


class BeforeItIsOpened(Requesting):
    def test_a_slice_that_stands_passes_every_check_and_its_text_names_each_row_what_it_completes_and_each_measure(self):
        code, said = self.request("ready", None)
        self.assertEqual(code, 0, said)
        self.assertEqual(said.count("- yes: "), 9, said)
        self.assertIn("- yes: the tree: the tree is clean, on build/slice-001, 2 commits on main", said)
        self.assertIn("pass on the commit itself, in a new folder that held what the commit holds and nothing else", said)
        self.assertIn("- yes: the screens: a first slice: no screens were kept at an earlier merge", said)
        self.assertIn("- yes: the findings: 0 leads tried (0 reproduced, 0 not); 1 confirmed: the fix 0, planning 0, research 0, the owner 0, a line 1", said)
        self.assertIn("- measure: cost: not recorded: no record of the build holds what a session cost", said)
        self.assertIn("9 of 9 hold. `write` makes what is to be opened.", said)
        code, said = self.request("write", None)
        self.assertEqual(code, 0, said)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("# Slice 1: Renew a season ticket and pay for it\n\nCompletes: slice 1: renew-and-pay / 1\n\n## What was built\n"), text[:300])
        self.assertIn(f"- **{ROW1}**: Given", text)
        self.assertIn("- cold-1:1, at till.py:2: a number no one reads is kept beside the price", text)
        self.assertIn("## Follow-up issues", text)
        self.assertIn("- None: each confirmed finding was fixed, each by a test seen failing first, or is a line below.", text)
        self.assertIn("## Gone since the fixes\n\nRead before a fix was made, tried again on the product as it stands, and not met again:\n\n- None.", text)
        self.assertEqual(json.loads((self.made / "issues.json").read_text(encoding="utf-8")), [], "a line stays a line: no issue is opened for it")
        self.assertIn("- time: not recorded:", text)
        self.assertIn("How each screen looks, and what a screen reader says of it: S2.", text)
        self.assertTrue(text.rstrip().endswith(rq.NOT_LINKED), "where the records are kept is named once they are copied out")
        what = json.loads((self.made / "request.json").read_text(encoding="utf-8"))
        self.assertEqual({name: what[name] for name in ("branch", "into", "head", "title", "lane")},
                         {"branch": "build/slice-001", "into": "main", "head": self.git("rev-parse", "HEAD"), "title": "Slice 1: Renew a season ticket and pay for it", "lane": False})
        self.assertEqual(subprocess.run(["git", "bundle", "verify", str(self.made / "commits.bundle")], cwd=self.project, capture_output=True).returncode, 0)

    def test_the_tests_as_built_are_measured_in_one_line_beside_the_lines_of_test_to_code(self):
        self.request("write", None)
        self.assertIn("- the tests as built: not measured (the end's record holds no `tests` check)", (self.made / "request.md").read_text(encoding="utf-8"))
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        measures = {"form": te.end.MEASURED, "lines": {"tests": 64, "helpers": 0, "product": 20, "to one": 3.2, "of": "the lines the branch added"},
                    "no mark": [{"file": "tests/test_trivial.py", "why": "it carries 0 marks"}], "running others": [{"file": "tests/test_all.py", "line": 4, "says": "x"}] * 2,
                    "helpers repeated": [], "tests repeated": [["tests/test_a.py", "tests/test_b.py"]],
                    "brittle": {"assertions": 9, "brittle": 3, "tests": 6, "per test": 0.5, "bar": 0.3, "over": True, "kinds": {}, "worst": []},
                    "markup": [], "fakes": [], "clock": [{"file": "tests/test_a.py", "line": 2, "says": "date.today()"}], "cannot see": te.end.CANNOT_SEE}
        next(each for each in record["checks"] if each["check"] == "tests")["measures"] = measures
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- the tests as built (`end.py tests`, the whole in the build's records, `end.json`): 3.2 lines among the tests to one of the product (64 to 20, "
                      "the lines the branch added); 1 test files with no mark; 2 lines starting the runner on tests; 0 helpers in several files; 1 groups of test "
                      "files alike; brittle assertions 0.50 a test (over the bar of 0.30); 0 expecting markup or styling; 0 functions of the product swapped in a test; 0 fakes; 1 reading today's date or the clock", text)
        self.assertLess(text.index("- tests to code:"), text.index("- the tests as built"), "beside the lines of test to code")
        self.assertNotIn("## Read by no one", text, "no reader failed")
        next(each for each in record["checks"] if each["check"] == "tests")["measures"] = {key: value for key, value in measures.items() if key != "form"}
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.request("write", None)
        self.assertIn("- the tests as built (`end.py tests`, the whole in the build's records, `end.json`): measured by an earlier copy of the scripts: "
                      "`end.py tests SLICE` measures again", (self.made / "request.md").read_text(encoding="utf-8"), "an earlier record is said, and nothing stops")

    def test_the_completes_line_is_the_one_planning_reads_from_a_merged_pull_request(self):
        """`startup/tracker.jq` takes the words after `Completes:`, and `startup/stage.sh` reads `slice N:` and then each criterion between commas."""
        self.request("write", None)
        line = next(each for each in (self.made / "request.md").read_text(encoding="utf-8").splitlines() if each.lower().startswith("completes:"))
        named = line.split(":", 1)[1].strip()
        self.assertRegex(named, r"^slice 1:")
        self.assertEqual([each.strip() for each in named.split(":", 1)[1].split(",")], [ROW1])

    def test_the_tree_dirty_on_the_default_branch_or_holding_nothing_new_is_a_no_that_says_what_to_do(self):
        self.lay({"stray.py": "x = 1\n"})
        self.no("the tree", "1 files are changed and in no commit (the first: stray.py)", "committed with the step it belongs to")
        (self.project / "stray.py").unlink()
        self.git("checkout", "-q", "main")
        self.no("the tree", "the VM's copy is on main", "git checkout build/slice-001")

    def test_a_clean_clone_whose_check_fails_is_a_no(self):
        self.machine.told.append(("check.sh", (1, "FAILED (failures=1)")))
        self.no("a clean clone", "fails there", "mended by a fix step")

    def test_once_the_slice_is_done_every_test_runs_on_a_clean_copy_the_integration_tests_among_them_and_must_pass(self):
        # The owner, 2026-12-17: the audit at each step runs unit tests only; once the slice is done and the findings fixed, the integration tests are
        # run, to pass, before it is delivered.
        answer, said = self.check("a clean clone")
        self.assertEqual(answer, "yes", said)
        self.assertIn("`sh check.sh` and `uv run python -m unittest` (every test, the integration tests among them) pass on the commit itself", said)
        ran = [(command, at) for command, at, _register in self.machine.handed if command == "uv run python -m unittest"]
        self.assertTrue(ran and all(at and pathlib.Path(at).resolve() != self.project.resolve() for _command, at in ran), "in a clean copy, not the project")
        self.machine.told.append(("uv run python -m unittest", (1, "FAIL: test_she_is_thanked (tests.test_page.Page)")))
        self.no("a clean clone", "`uv run python -m unittest` fails there: FAIL: test_she_is_thanked (tests.test_page.Page)", "mended by a fix step")

    def test_the_acts_of_the_conducting_session_are_counted_in_the_request_with_their_file_and_none_listed(self):
        # The owner's word for 0.1.31: what the session did of its own is written down, counted in the pull request, and read in its file.
        read = start.load(self.folder)
        self.assertNotIn("acts.md", "\n".join(rq.text_of_slice(read, self.machine, self.register(), [])))
        (self.made / "acts.md").write_text("# What the conducting session did\n\n- 2026-12-20T10:00:00Z: committed a stray line (why: left after a commit)\n"
                                          "- 2026-12-20T11:00:00Z: retried the end (why: the VM had restarted)\n", encoding="utf-8")
        text = "\n".join(rq.text_of_slice(start.load(self.folder), self.machine, self.register(), []))
        self.assertIn("The conducting session acted where the scripts had no answer 2 times, each a line in `building/slice-001/acts.md`.", text)
        self.assertNotIn("committed a stray line", text)

    def test_a_test_that_fails_on_the_clean_clone_and_passes_run_again_alone_is_unsteady_and_the_check_holds(self):
        # Met in the owner's build on 0.1.27: on the clean clone two tests ran past their 5-second limit under load; run again they passed, three of three.
        test = next(path for path in self.git("ls-files").splitlines() if path.startswith("tests/") and path.endswith(".py") and "test_" in path)
        dotted = test[:-3].replace("/", ".")
        self.machine.told[:0] = [(f"unittest {test}", (0, "OK")), ("uv run python -m unittest", (1, f"FAIL: test_slow ({dotted}.Slow)\nAssertionError: too slow"))]
        answer, said = self.check("a clean clone")
        self.assertEqual(answer, "yes", said)
        self.assertIn(f"1 test failed in the whole run and passed run again alone, unsteady: {test}", said)
        read = start.load(self.folder)
        self.assertEqual(json.loads((self.made / rq.UNSTEADY).read_text(encoding="utf-8"))["tests"], [test])
        self.assertIn(test, (self.made / "notes.md").read_text(encoding="utf-8"))
        issue = next(each for each in rq.issues_of(read, self.register()) if each["key"] == f"unsteady:{test}")
        self.assertIn("passed run again alone", issue["body"])
        self.assertIn(f"1 test unsteady on the clean clone ({test}), filed as an issue", "\n".join(rq.text_of_slice(read, self.machine, self.register(), [])))
        self.machine.told[0] = (f"unittest {test}", (1, "FAIL: test_slow"))
        self.no("a clean clone", "fails there", "mended by a fix step")
        self.machine.told[:2] = [("uv run python -m unittest", (1, "Ran 3 tests\nsomething went wrong"))]
        self.no("a clean clone", "fails there")

    def test_an_open_step_a_standing_gap_or_a_row_no_step_holds_is_a_no(self):
        kept = self.register()
        kept["steps"]["1"]["commit"] = ""
        self.keep(kept)
        self.no("the register", "step 1 is open and not committed")
        kept["steps"]["1"]["commit"] = "x"
        kept["rows"].append({**kept["rows"][0], "name": "renew-and-pay / 9"})
        self.keep(kept)
        self.no("the register", "1 rows of the register no committed step holds (the first: renew-and-pay / 9)")

    def test_the_ends_record_missing_of_another_commit_lacking_a_check_or_holding_a_grave_finding_is_a_no(self):
        (self.made / "end.json").unlink()
        self.no("the end's scripts", "the end's checks have no record", "`end.py all SLICE`")
        self.records()
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        record["commit"] = "0" * 40
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.no("the end's scripts", "they are run again on the slice as it stands")
        self.records()
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        record["checks"] = [each for each in record["checks"] if each["check"] != "scans"]
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.no("the end's scripts", "the end's record lacks scans")
        self.records()
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        record["checks"][3]["findings"] = [te.end.found("scans", "till.py:1 holds what reads as a private key", grave=True, file="till.py", line=1)]
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.no("the end's scripts", "1 grave findings of the end's scripts stand", "taken out of the branch's history")

    def test_a_screen_the_slice_does_not_touch_changed_or_one_failed_to_capture_is_a_no_and_those_it_touches_are_shown_before_and_after(self):
        shown = {"state": "S2", "before": "kept/S2.png", "after": "building/slice-001/captures/S2.png", "named by": ROW1}
        self.records(compare={"check": "compare", "findings": [te.end.found("compare", "S6 is drawn otherwise than when it was kept at the last merge, and no row "
                                                                                       "of this slice names it", address="state S6")],
                              "looked at": "2 states kept", "not run": [], "shown to the owner": [shown], "new": []})
        self.no("the screens", "state S6: S6 is drawn otherwise", "put back as it was")
        self.records(compare={"check": "compare", "findings": [], "looked at": "2 states kept", "not run": [], "shown to the owner": [shown], "new": []})
        self.assertEqual(self.check("the screens"), ("yes", "1 screens changed that this slice's rows name, shown before and after in the text (S2); 0 new"))
        self.request("write", None)
        self.assertIn(f"- S2 (named by {ROW1}): before `kept/S2.png`, after `building/slice-001/captures/S2.png`", (self.made / "request.md").read_text(encoding="utf-8"))
        record = json.loads((self.made / "end.json").read_text(encoding="utf-8"))
        record["checks"][te.end.ORDER.index("screens")]["findings"] = [te.end.found("screens", "S2 failed to capture: no browser", address="state S2")]
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        self.no("the screens", "S2 failed to capture")

    def test_the_readers_files_without_a_walk_or_groups_are_a_no(self):
        (self.made / "read" / "groups.json").unlink()
        self.no("the readers", "the matching's groups are not kept")
        (self.made / "read" / "walk.jsonl").unlink()
        self.no("the readers", "no walk among them")

    def test_a_grave_finding_standing_goes_to_the_owner_first_and_their_word_is_kept_and_written_beside_it(self):
        (self.made / "read" / "cold-1.jsonl").write_text(lines({**COLD, "grave": True}), encoding="utf-8")
        said = self.no("the findings", "1 grave defects stand, each the owner's before any pull request", "a number kept for nothing (cold-1:1 at till.py:2)",
                       "hold the slice and go back, or ship with it as an issue", "`request.py owner SLICE FINDING WORDS`")
        code, said = self.request("write", None)
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: 1 checks say no (the findings)", said)
        self.assertFalse((self.made / "request.md").exists())
        code, said = self.request("owner", None, "walk:1", "ship it")
        self.assertEqual(code, 1, said)
        self.assertIn("walk:1 is no finding of a grave defect that stands (cold-1:1)", said)
        code, said = self.request("owner", None, "cold-1:1", "Ship with it written down: the season number goes in the next slice.")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.check("the findings")[0], "yes")
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- a number kept for nothing (grave): {issue:cold-1:1}", text, "a grave finding is never only a line: it is an issue, with the owner's word")
        self.assertNotIn("- cold-1:1, at", text)
        issue = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))[0]
        self.assertEqual((issue["key"], issue["title"]), ("cold-1:1", "a number kept for nothing"))
        self.assertIn("Grave: yes.", issue["body"])
        self.assertIn("The owner's word: \"Ship with it written down: the season number goes in the next slice.\"", issue["body"])

    def test_a_verdict_kept_in_the_ends_record_is_advice_beside_the_owners_defect_and_one_joined_by_a_finding_since_has_none(self):
        """The owner, 2026-12-16: the grave check's first trial said `stopped` for a truly grave defect in one run of three. A verdict is advice beside
        the defect, never a reason to keep it from them."""
        (self.made / "read" / "cold-1.jsonl").write_text(lines({**COLD, "grave": True}, {**COLD, "place": "till.py:3"}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1"]},
                                                                    {"defect": "another", "findings": ["cold-1:2"]}]), encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "the owner", "stage": ""},
                                                               {"finding": "cold-1:2", "goes": "the owner", "stage": ""}), encoding="utf-8")
        page = "planning/slice-001/pages/docs.payright.example-errors.txt"
        verdict = {"defect": "cold-1:1", "harm": "stopped", "page": page, "quote": "not_found (404): there is no payment with that id.", "why": "It is refused.",
                   "findings": ["cold-1:1"], "head": "h"}
        record = {"end": 1, "sessions": [], "fixes": [], "grave": {"verdicts": [verdict], "failed": []},
                  "head read": {"head": self.git("rev-parse", "HEAD"), "readers at": "h", "made": False, "why": "the delivered head is the one the cold readers read"}}
        (self.made / "end-conducted.json").write_text(json.dumps(record), encoding="utf-8")
        read = start.load(self.folder)
        held = rq.findings_of(read, self.register())
        (defect,) = rq.owners_defects(read, held)
        self.assertEqual((defect["key"], defect["grave"], defect["verdict"]["harm"]), ("cold-1:1", True, "stopped"), "stopped, it is the owner's all the same")
        self.assertEqual(rq.page_said(defect), f"The check of the plan's pages: `{page}` says \"not_found (404): there is no payment with that id.\", so the outside "
                                               "system stops this harm (It is refused.). Likely safe to ship with it as an issue.")
        self.assertIn("Likely safe to ship", rq.owners_said(read, held)[0]["page"])
        self.assertIn("1 grave defects stand", self.check("the findings")[1])
        self.assertEqual(self.request("owner", None, "cold-1:1", "Ship it as an issue.")[0], 0)
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- a number kept for nothing (grave): {issue:cold-1:1}\n  - The check of the plan's pages: `" + page, text,
                      "the pull request's list of what the owner shipped with carries the verdict's line")
        self.assertNotIn("Lowered", text)
        issue = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))[0]
        self.assertIn("Grave: yes.\n\nThe check of the plan's pages: `" + page, issue["body"])
        (self.made / "read" / "owner.jsonl").unlink()
        self.assertIn("the delivered head was not read cold once more: the delivered head is the one the cold readers read", self.check("the readers")[1])
        # The matching of the head's read puts a finding with it since: the verdict was not given that finding, so the defect is held again.
        self.assertEqual(rq.page_said({**defect, "verdict": None, "unheld": True}), "The plan's pages were not checked: its session failed twice.")
        self.assertEqual(rq.page_said({"verdict": {"harm": "reaches", "page": "", "quote": "", "why": "Nothing stops it."}}),
                         "The check of the plan's pages: the harm can happen as claimed (Nothing stops it.).")
        (self.made / "read" / "groups-head.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1", "cold-1:2"]}]), encoding="utf-8")
        (theirs,) = rq.owners_defects(read, rq.findings_of(read, self.register()))
        self.assertEqual(([each["finding"] for each in theirs["findings"]], theirs["verdict"]), (["cold-1:1", "cold-1:2"], None))

    def test_a_finding_sent_to_the_fix_and_held_by_no_committed_fix_step_is_a_no_and_one_that_is_fixed_stands_no_more(self):
        (self.made / "read" / "cold-1.jsonl").write_text(lines(COLD, COLD, {**COLD, "place": "till.py:4"}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a", "findings": ["cold-1:1", "cold-1:2", "cold-1:3"]}]), encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "a line", "stage": ""}, {"finding": "cold-1:2", "goes": "planning", "stage": "answers"},
                                                               {"finding": FINDING, "goes": "the fix", "stage": ""}), encoding="utf-8")
        self.no("the findings", "1 findings went to the fix and no fix step its gate committed holds them (the first: cold-1:3)")
        self.fixed_to_the_gate()
        self.ok("gate", tf.MESSAGE)
        self.records()
        (self.made / "read" / "cold-1.jsonl").write_text(lines(COLD, COLD, {**COLD, "place": "till.py:4"}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a", "findings": ["cold-1:1", "cold-1:2", "cold-1:3"]}]), encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "a line", "stage": ""}, {"finding": "cold-1:2", "goes": "planning", "stage": "answers"},
                                                               {"finding": FINDING, "goes": "the fix", "stage": ""}), encoding="utf-8")
        answer, said = self.check("the findings")
        self.assertEqual(answer, "yes", said)
        self.assertIn("1 fixed by steps their gate committed; 0 gone since the fixes; 2 still stand, 1 defects of them follow-up issues", said)
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("- a: {issue:cold-1:2}", text, "a finding sent to planning is an issue, and needs no word of the owner's")
        issues = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertEqual([each["key"] for each in issues], ["cold-1:2"])
        self.assertIn("Where it was sent: the answers stage of the plan, which has to decide it.", issues[0]["body"])
        self.assertNotIn("cold-1:3", text + issues[0]["body"], "a finding fixed stands no more")

    def sorted_as(self, findings, groups, ways):
        (self.made / "read" / "cold-1.jsonl").write_text(lines(*findings), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps(groups), encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines(*({"finding": name, "goes": goes, "stage": stage} for name, (goes, stage) in ways.items())), encoding="utf-8")

    def test_a_finding_that_is_not_grave_needs_no_word_of_the_owners_wherever_the_sorting_sent_it(self):
        """Met on 2026-12-14: findings sent to planning, research or the owner were each put to the owner, and none needed them."""
        self.sorted_as([COLD, {**COLD, "place": "till.py:3"}, {**COLD, "place": "till.py:4"}],
                       [{"defect": "a", "findings": ["cold-1:1"]}, {"defect": "b", "findings": ["cold-1:2"]}, {"defect": "c", "findings": ["cold-1:3"]}],
                       {"cold-1:1": ("planning", "answers"), "cold-1:2": ("research", ""), "cold-1:3": ("the owner", "")})
        answer, said = self.check("the findings")
        self.assertEqual(answer, "yes", said)
        self.assertIn("3 still stand, 3 defects of them follow-up issues", said)
        code, said = self.request("owner", None, "cold-1:1", "ship it")
        self.assertEqual(code, 1, said)
        self.assertIn("cold-1:1 is no finding of a grave defect that stands (none stands)", said)

    def test_the_standing_findings_are_one_defect_a_group_each_in_one_and_a_word_on_one_finding_is_the_word_on_its_defect(self):
        """Met on 2026-12-14: 24 findings were put to the owner, and they were 9 defects."""
        self.sorted_as([COLD, {**COLD, "place": "till.py:3", "grave": True}, {**COLD, "place": "till.py:4", "meets": "the price is said twice " * 10}],
                       [{"defect": "a number kept for nothing", "findings": ["cold-1:1", "cold-1:2"]}, {"defect": "named again", "findings": ["cold-1:1"]}],
                       {"cold-1:1": ("planning", "answers"), "cold-1:2": ("the owner", ""), "cold-1:3": ("research", "")})
        read = start.load(self.folder)
        kept = self.register()
        defects = rq.defects_of(read, rq.findings_of(read, kept)["standing"])
        self.assertEqual([(each["key"], each["defect"], [one["finding"] for one in each["findings"]], each["grave"]) for each in defects],
                         [("cold-1:1", "a number kept for nothing", ["cold-1:1", "cold-1:2"], True),
                          ("cold-1:3", rq.short("the price is said twice " * 10, 100), ["cold-1:3"], False)],
                         "a finding named in two groups is the first one's, and one in no group is a defect of its own")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1", "cold-1:2"]},
                                                                    {"defect": "the price said twice", "findings": ["cold-1:3"]}]), encoding="utf-8")   # as `read.py match` takes them
        said = self.no("the findings", "1 grave defects stand", "a number kept for nothing (cold-1:1 at till.py:2, cold-1:2 at till.py:3)")
        self.assertNotIn("cold-1:3", said)
        self.assertEqual(self.request("owner", None, "cold-1:1", "Ship it as an issue.")[0], 0, "the word is kept by any finding of the grave defect")
        self.assertEqual(self.check("the findings")[0], "yes")
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertEqual(text.count("{issue:"), 2)
        self.assertLess(text.index("- a number kept for nothing (grave): {issue:cold-1:1}"), text.index("{issue:cold-1:3}"), "gravest first")
        issues = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))
        self.assertEqual([each["key"] for each in issues], ["cold-1:1", "cold-1:3"])
        self.assertIn("- `cold-1:1`, at till.py:2", issues[0]["body"])
        self.assertIn("- `cold-1:2`, at till.py:3: a number no one reads is kept beside the price (grave)", issues[0]["body"])
        self.assertIn("Where it was sent: the answers stage of the plan, which has to decide it; the owner: a risk to accept, a cost, or shipping with something known.", issues[0]["body"])
        self.assertIn("The owner's word: \"Ship it as an issue.\"", issues[0]["body"])
        self.assertIn("Found at the end of slice-001 (Slice 1: Renew a season ticket and pay for it)", issues[0]["body"])
        self.assertTrue(issues[0]["body"].rstrip().endswith("kd-defect: slice-001/cold-1:1"))
        self.assertIn("Where it was sent: research, which has to say what the outside system really does.", issues[1]["body"])
        self.assertIn("Grave: no.", issues[1]["body"])

    def test_a_finding_the_leads_tried_again_did_not_reproduce_is_gone_since_the_fixes_and_carried_nowhere(self):
        """Met on 2026-12-14: a finding read before a fix round was carried to the owner, and a later fix had mended it."""
        self.sorted_as([COLD, {**COLD, "place": "till.py:3", "grave": True}], [{"defect": "a", "findings": ["cold-1:1"]}, {"defect": "b", "findings": ["cold-1:2"]}],
                       {"cold-1:1": ("planning", "answers"), "cold-1:2": ("the owner", "")})
        self.no("the findings", "1 grave defects stand", "b (cold-1:2 at till.py:3)")
        (self.made / "read" / "leads-again.jsonl").write_text(lines({"lead": "cold-1:2", "result": "not reproduced", "command": "python3 box.py", "gave": "the price, once"},
                                                                    {"lead": "cold-1:1", "result": "reproduced", "command": "grep -n SEASON till.py", "gave": "2:SEASON"}),
                                                              encoding="utf-8")
        held = rq.findings_of(start.load(self.folder), self.register())
        self.assertEqual([each["finding"] for each in held["gone"]], ["cold-1:2"])
        self.assertEqual([each["finding"] for each in held["standing"]], ["cold-1:1"])
        answer, said = self.check("the findings")
        self.assertEqual(answer, "yes", said)
        self.assertIn("1 gone since the fixes; 1 still stand", said)
        self.assertNotIn("leads-again", [path.stem for path in rq.readers_files(start.load(self.folder))])
        self.request("write", None)
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertIn("## Gone since the fixes\n\nRead before a fix was made, tried again on the product as it stands, and not met again:\n\n- cold-1:2, at till.py:3", text)
        self.assertEqual([each["key"] for each in json.loads((self.made / "issues.json").read_text(encoding="utf-8"))], ["cold-1:1"])

    def test_findings_to_try_with_no_leads_kept_and_a_lead_not_reproduced_are_said(self):
        (self.made / "read" / "cold-1.jsonl").write_text(lines(COLD, {**COLD, "ran": False, "command": ""}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a", "findings": ["cold-1:1", "cold-1:2"]}]), encoding="utf-8")
        self.no("the findings", "1 findings are to be tried (the first: cold-1:2) and no leads are kept")
        (self.made / "read" / "leads.jsonl").write_text(lines({"lead": "cold-1:2", "result": "not reproduced", "command": "grep -n x till.py", "gave": "nothing"}), encoding="utf-8")
        self.assertEqual(self.check("the findings")[0], "yes")
        self.request("write", None)
        self.assertIn("- cold-1:2, at till.py:2: `grep -n x till.py` gave: nothing", (self.made / "request.md").read_text(encoding="utf-8"))

    def test_the_plan_changed_on_the_branch_is_a_no(self):
        self.changed("014_plan.md", "# ", "#  ")
        self.commit("A change to the plan", "planning")
        self.assertIn("the plan changed after the register was made", self.check("the plan")[1])

    def drawn_again(self):
        kept = self.register()
        kept["plan"] = start.load(self.folder)["plan mark"]        # the register made again from the plan as it stands
        self.keep(kept)

    def test_the_branchs_plan_is_mains_plus_the_planners_gap_answers_whatever_the_vms_own_main_holds(self):
        """Met in the owner's build on 0.1.27: the plan merged again on the code host was taken in from `origin/main`, the VM's own `main` was not moved,
        the planner had answered gaps on the branch, and the plan's check said no."""
        self.git("checkout", "-q", "main")
        self.changed("014_plan.md", "# ", "#  ")
        self.commit("The plan drawn again at its stage", "planning")
        self.git("update-ref", "refs/remotes/origin/main", "HEAD")
        self.git("reset", "-q", "--hard", "HEAD~1")        # the VM's own main, not moved since
        self.git("checkout", "-q", "build/slice-001")
        self.git("merge", "-q", "--no-ff", "-m", "Bring in main: the plan as merged again", "origin/main")
        answers = self.read()["folder"] / "008_answers.md"
        answers.write_text(answers.read_text(encoding="utf-8") + "\n## A945: What she is told\nKind: chosen\nGap: cold-1:1\nSays: she is told.\n"
                           "Rests on: the gap cold-1:1 met during the build\n", encoding="utf-8")
        (self.read()["folder"] / "gaps-answered.md").write_text("# Gaps answered during the build\n", encoding="utf-8")
        self.commit("The plan answers a gap: cold-1:1", "planning")
        self.drawn_again()
        answer, said = self.check("the plan")
        self.assertEqual(answer, "yes", said)
        self.assertIn("main's plan, and 1 answers the plan's planner gave during the build", said)
        text = answers.read_text(encoding="utf-8").replace("Gap: cold-1:1\n", "")
        answers.write_text(text, encoding="utf-8")
        self.commit("An answer with no gap", "planning")
        self.drawn_again()
        self.assertEqual(self.check("the plan")[0], "no", "an answer that is no gap's is the branch's own change")

    def test_a_plan_drawn_again_and_merged_in_through_the_default_branch_is_a_yes_and_one_changed_by_the_branch_itself_a_no(self):
        """Met on 2026-12-14: an end that went back to planning, each new plan merged into the default branch and that into the build's, was told the
        branch had changed the plan."""
        self.git("checkout", "-q", "main")
        self.changed("014_plan.md", "# ", "#  ")
        self.commit("The plan drawn again at its stage", "planning")
        self.git("checkout", "-q", "build/slice-001")
        self.git("merge", "-q", "--no-ff", "-m", "The plan drawn again, taken in", "main")
        self.drawn_again()
        answer, said = self.check("the plan")
        self.assertEqual(answer, "yes", said)
        self.assertIn("the plan is as the default branch holds it where the branch last took it in", said)
        self.changed("014_plan.md", "#  ", "#   ")
        self.commit("A change to the plan on the build's branch", "planning")
        self.drawn_again()
        self.no("the plan", "the plan's documents on the branch are not as the default branch holds them where the branch last took it in",
                "the branch's own change to it is taken back")
        self.git("reset", "-q", "--hard", "HEAD~1")
        self.changed("014_plan.md", "#  ", "#   ")
        self.drawn_again()
        self.no("the plan", "or one is changed and in no commit")

    def test_the_builds_records_in_a_commit_or_no_readme_workflow_or_assumed_list_is_a_no(self):
        self.git("rm", "-q", "assumed.md")
        self.git("commit", "-q", "-m", "No list")
        self.no("what it holds", "the branch holds no `assumed.md`", "Each is written and committed in a step")
        self.git("checkout", "HEAD~1", "--", "assumed.md")
        self.git("commit", "-q", "-m", "The list again")
        self.git("add", "-f", "building/slice-001/register.md")
        self.git("commit", "-q", "-m", "The records")
        self.no("what it holds", "the build's records are in the branch's commits (building/slice-001/register.md)")

    def test_what_a_red_checks_fixer_weakened_is_read_by_the_gates_own_functions(self):
        base = self.git("rev-parse", "HEAD")
        read = start.load(self.folder)
        self.assertEqual(rq.weakened(read, self.machine, self.register(), base), {"deleted": [], "asserting less": [], "loosened": []})
        (self.project / tb.TRIVIAL).unlink()
        self.lay({"till.py": tb.TILL.replace("PRICE = 180", "PRICE = 180  # noqa: E501"),
                  tb.RENEW: tb.A_TEST.replace('self.assertIn("Your renewal is recorded.", said)', "print(said)")})
        found = rq.weakened(read, self.machine, self.register(), base)
        self.assertEqual(found["deleted"], [tb.TRIVIAL])
        self.assertIn(f"{tb.RENEW} asserts 0 things where it asserted 1", found["asserting less"][0])
        self.assertIn("till.py:1 adds `# noqa: E501`", found["loosened"][0])

    def test_every_command_inside_refuses_outside_and_every_command_outside_refuses_inside(self):
        dest = self.top / "out"
        for arguments in (("open", None, dest), ("watch", None, dest), ("comments", None, dest), ("merged", None, dest), ("out", None, dest)):
            code, said = self.request(*arguments)
            self.assertEqual(code, 1, said)
            self.assertIn("owner's machine", said)
        self.machine.leave()
        for arguments in (("ready", None), ("write", None), ("owner", None, "cold-1:1", "yes"), ("back", None, dest)):
            code, said = self.request(*arguments)
            self.assertEqual((code, said), (1, f"- REFUSED: {start.INSIDE_ONLY}\n"))
        code, said = self.request("watch", None)          # with no DEST: the VM's way, and this is the owner's machine
        self.assertEqual(code, 1, said)
        self.assertIn("on the owner's machine, watching the checks is given DEST", said)
        self.assertEqual(self.request("watch", None, "a", "b")[0], 2)


class Written(Requesting):
    """Written in the VM; then, on the owner's machine, a made-up code host and a local bare repository as the remote."""

    def setUp(self):
        super().setUp()
        code, said = self.request("write", None)
        assert code == 0, said
        self.remote = self.top / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", "--initial-branch=main", str(self.remote)], check=True, capture_output=True)
        self.git("remote", "set-url", "origin", str(self.remote), where=self.owner)
        self.git("push", "-q", "origin", "main", where=self.owner)
        self.state = self.top / "code-host"
        self.state.mkdir()
        (self.top / "gh.py").write_text(GH, encoding="utf-8")
        self.gh = (sys.executable, "-I", str(self.top / "gh.py"))
        self.machine.environ = {**self.machine.environ, "FAKE_GH": str(self.state)}
        self.dest = self.top / "records"
        self.machine.leave()

    def asked(self):
        return [json.loads(line) for line in (self.state / "calls.log").read_text(encoding="utf-8").splitlines()]

    def pulls(self):
        return json.loads((self.state / "pulls.json").read_text(encoding="utf-8"))

    def opened(self):
        for arguments in (("out", None, self.dest), ("open", None, self.dest)):
            code, said = self.request(*arguments, gh=self.gh)
            self.assertEqual(code, 0, said)
        return said

    def checks_answer(self, *answers):
        (self.state / "checks.json").write_text(json.dumps(list(answers)), encoding="utf-8")



class AfterItIsWritten(Written):
    def test_the_records_are_copied_out_whole_and_the_pull_request_is_opened_from_here_with_the_vms_commits_and_where_the_records_are(self):
        code, said = self.request("out", None, self.dest)
        self.assertEqual(code, 0, said)
        copied = [each for each in self.machine.asked if each.startswith(f"sbx cp {tb.ts.VM}:")]
        self.assertEqual(len(copied), 1, self.machine.asked)
        self.assertTrue(copied[0].endswith(f"/project/building/slice-001 {self.dest}"), "the copy sits in the VM at the path the project has on this machine")
        listed = json.loads((self.dest / "out.json").read_text(encoding="utf-8"))["files"]
        self.assertTrue({"register.json", "request.md", "request.json", "commits.bundle", "read/walk.jsonl", "end.json"} <= set(listed), sorted(listed))
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertEqual(code, 0, said)
        head = self.git("rev-parse", "HEAD", where=self.copy)
        self.assertIn(f"Opened: https://code.example/someone/till/pull/1 (build/slice-001 at {head[:7]} into main)", said)
        self.assertEqual(self.git("rev-parse", "build/slice-001", where=self.remote), head, "the branch is on the remote")
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.owner), "main", "nothing is switched in the owner's folder")
        pull = self.pulls()[0]
        self.assertEqual((pull["head"], pull["base"], pull["title"]), ("build/slice-001", "main", "Slice 1: Renew a season ticket and pay for it"))
        self.assertIn(f"copied out of the VM at the merge's side: `{self.dest.resolve().as_posix()}`", pull["body"])
        self.assertNotIn(rq.NOT_LINKED, pull["body"])
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertIn("Brought up to date: https://code.example/someone/till/pull/1", said)
        self.assertEqual(len(self.pulls()), 1)
        self.assertEqual([each[:2] for each in self.asked()], [["pr", "list"], ["pr", "create"], ["pr", "list"], ["pr", "edit"]])

    def with_issues(self):
        """Two defects standing, each more than a line, written again in the VM: two issues to open with the pull request."""
        self.machine.enter()
        (self.made / "read" / "cold-1.jsonl").write_text(lines(COLD, {**COLD, "place": "till.py:3"}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1"]},
                                                                    {"defect": "a price said twice", "findings": ["cold-1:2"]}]), encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "planning", "stage": "answers"},
                                                               {"finding": "cold-1:2", "goes": "research", "stage": ""}), encoding="utf-8")
        code, said = self.request("write", None)
        assert code == 0, said
        self.machine.leave()

    def issues(self):
        path = self.state / "issues.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []

    def test_each_issue_is_opened_once_with_the_pull_request_and_linked_from_it(self):
        self.with_issues()
        said = self.opened()
        self.assertIn("with 2 follow-up issues linked from it", said)
        self.assertEqual([each["title"] for each in self.issues()], ["a number kept for nothing", "a price said twice"])
        body = self.pulls()[0]["body"]
        self.assertIn("- a number kept for nothing: https://code.example/someone/till/issues/1", body)
        self.assertIn("- a price said twice: https://code.example/someone/till/issues/2", body)
        self.assertNotIn("{issue:", body)
        self.assertEqual(json.loads((self.dest / "opened.json").read_text(encoding="utf-8"))["issues"],
                         {"cold-1:1": "https://code.example/someone/till/issues/1", "cold-1:2": "https://code.example/someone/till/issues/2"})
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertEqual(len(self.issues()), 2, "run again, `open` opens no issue twice")
        self.assertEqual([each[:2] for each in self.asked()], [["issue", "list"], ["issue", "create"], ["issue", "create"], ["pr", "list"], ["pr", "create"],
                                                               ["pr", "list"], ["pr", "edit"]])

    def test_on_the_principles_way_each_defect_not_fixed_is_an_issue_graded_and_the_request_counts_them_by_grade(self):
        # The owner's word for 0.1.29: every finding no fixer takes is filed as an issue graded by severity, with no list of them in the request.
        self.machine.enter()
        (self.made / "conducted.json").write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.machine.leave()
        self.with_issues()
        self.machine.enter()
        (self.made / "read" / "cold-1.jsonl").write_text(lines({**COLD, "grave": True}, {**COLD, "place": "till.py:3"},
                                                               {**COLD, "place": "till.py:5", "meets": "the page shows the key madeup0123456789"}),
                                                         encoding="utf-8")
        (self.made / "read" / "sorted.jsonl").write_text(lines({"finding": "cold-1:1", "goes": "planning", "stage": "answers"},
                                                               {"finding": "cold-1:2", "goes": "research", "stage": ""},
                                                               {"finding": "cold-1:3", "goes": "a line", "stage": ""}), encoding="utf-8")
        (self.made / "read" / "groups.json").write_text(json.dumps([{"defect": "a number kept for nothing", "findings": ["cold-1:1"]},
                                                                    {"defect": "a price said twice", "findings": ["cold-1:2"]},
                                                                    {"defect": "a word out of place", "findings": ["cold-1:3"]}]), encoding="utf-8")
        with mock.patch.object(rq.start, "made_up_settings", return_value={"PAY_SECRET_KEY": "madeup0123456789", "DATA_DIR": "data/"}):
            code, said = self.request("write", None)
        self.assertEqual(code, 0, said)
        self.machine.leave()
        self.opened()
        grades = {each["title"]: each["label"] for each in self.issues()}
        self.assertEqual(sorted(grades.values()), ["severity: a line", "severity: grave", "severity: not grave"], grades)
        self.assertIn("severity: grave", json.loads((self.state / "labels.json").read_text(encoding="utf-8")), "a label not there yet is made")
        body = self.pulls()[0]["body"]
        self.assertIn("Filed as issues with this pull request, by severity: grave 1 (#1); not grave 1 (#2); a line 1 (#3).", body)
        self.assertNotIn("a price said twice", body, "no list of the findings themselves")
        self.assertNotIn("madeup0123456789", json.dumps(self.issues()), "a made-up secret setting's value is never filed")
        self.assertIn("(PAY_SECRET_KEY, a made-up value)", json.dumps(self.issues()))

    def test_what_the_planner_placed_for_a_later_slice_is_an_issue_labelled_with_that_slice_and_counted_in_the_request(self):
        # The owner's rule for 0.1.30: a placement lives where planning meets it, an open issue the startup's report asks to be placed in the set.
        self.machine.enter()
        (self.made / "conducted.json").write_text(json.dumps({"conducted": 1, "steps": {}, "way": "principles"}), encoding="utf-8")
        self.machine.leave()
        self.with_issues()
        self.machine.enter()
        (self.made / "placed-later.json").write_text(json.dumps([
            {"row": ROW1, "question": "What she is told when her refund's reply is lost", "slice": "slice 2: refunds", "why": "no criterion refunds",
             "from": "a builder's gap"},
            {"row": "cold-1:2", "question": "a price said twice", "slice": "a new slice", "why": "no slice of the set prices", "from": "a finding of the end"}]),
            encoding="utf-8")
        code, said = self.request("write", None)
        self.assertEqual(code, 0, said)
        self.machine.leave()
        self.opened()
        issues = {each["title"]: each for each in self.issues()}
        later = issues["For slice 2: refunds: What she is told when her refund's reply is lost"]
        self.assertEqual(later["labels"], ["for slice 2: refunds"])
        self.assertIn("no criterion refunds", later["body"])
        self.assertIn("for a new slice", issues["a price said twice"]["labels"], "the finding's own issue carries the slice it was placed for")
        body = self.pulls()[0]["body"]
        numbers = sorted(int(each["url"].rsplit("/", 1)[1]) for each in (later, issues["a price said twice"]))
        self.assertIn(f"Placed for a later slice by the planner, each an issue labelled with that slice: 2 (#{numbers[0]}, #{numbers[1]}).", body)

    def test_an_issue_the_code_host_holds_already_by_its_marker_is_taken_and_not_opened_again(self):
        self.with_issues()
        body = json.loads((self.made / "issues.json").read_text(encoding="utf-8"))[1]["body"]
        (self.state / "issues.json").write_text(json.dumps([{"number": 7, "url": "https://code.example/someone/till/issues/7", "title": "an older one",
                                                             "body": "Opened by an earlier run.\n\nkd-defect: slice-001/cold-1:2\n"}]), encoding="utf-8")
        self.assertIn("kd-defect: slice-001/cold-1:2", body)
        self.opened()
        self.assertEqual([each["number"] for each in self.issues()], [7, 2], "only the issue the host does not hold is opened")
        self.assertEqual(json.loads((self.dest / "opened.json").read_text(encoding="utf-8"))["issues"]["cold-1:2"], "https://code.example/someone/till/issues/7")
        self.assertIn("- a price said twice: https://code.example/someone/till/issues/7", self.pulls()[0]["body"])

    def test_an_issue_the_code_host_does_not_take_is_refused_with_those_opened_before_it_kept_and_opened_once_on_the_next_run(self):
        self.with_issues()
        (self.state / "refused-issues.json").write_text(json.dumps(["a price said twice"]), encoding="utf-8")
        self.request("out", None, self.dest)
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("the code host did not take the issue cold-1:2 (\"a price said twice\"", said)
        self.assertIn("1 issues opened before it are kept in opened.json, and `open` is run again", said)
        self.assertFalse((self.state / "pulls.json").exists(), "no pull request is opened before its issues")
        self.assertEqual(self.request("watch", None, self.dest, gh=self.gh)[0], 1, "an opened.json with issues alone is no pull request opened")
        (self.state / "refused-issues.json").unlink()
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertEqual([each["title"] for each in self.issues()], ["a number kept for nothing", "a price said twice"], "the first is not opened twice")

    def test_a_copy_not_whole_or_not_copied_out_is_refused_and_nothing_is_sent(self):
        code, said = self.request("open", None, self.top, gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("holds no out.json: it is the folder `request.py out SLICE DEST` copied the build's records into", said)
        self.request("out", None, self.dest)
        (self.dest / "request.md").write_text("Another text\n", encoding="utf-8")
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertIn("1 files of", said)
        self.assertIn("are not as they were copied out (the first: request.md)", said)
        self.assertFalse((self.state / "calls.log").exists(), "nothing is asked of the code host")
        code, said = self.request("out", None, self.dest)
        self.assertIn("is there already: the records are copied into a new folder", said)

    def test_the_checks_are_green_only_where_each_ran_and_passed(self):
        self.opened()
        passed = [{"name": "check (ubuntu-latest)", "bucket": "pass", "link": "l"}, {"name": "check (macos-latest)", "bucket": "pass", "link": "l"}]
        self.checks_answer(passed)
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertIn("Green on", said)
        self.assertIn("check (ubuntu-latest) passed, check (macos-latest) passed. Merging is the owner's", said)
        (self.state / "checks.json").unlink()
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("No check ran on", said)
        self.assertIn("no result is never green", said)
        self.checks_answer([{**passed[0], "bucket": "pending"}, passed[1]])
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("1 checks still running", said)
        self.assertIn("not settled, and not green", said)
        self.assertEqual([json.loads(line)["result"] for line in (self.dest / "watched.jsonl").read_text(encoding="utf-8").splitlines()],
                         ["green", "none", "not settled"])

    def test_the_checks_are_waited_on_until_they_settle(self):
        self.opened()
        waited = []
        self.addCleanup(setattr, rq, "sleep", rq.sleep)
        rq.sleep = waited.append
        self.checks_answer([{"name": "check", "bucket": "pending", "link": "l"}], [{"name": "check", "bucket": "pending", "link": "l"}], [{"name": "check", "bucket": "pass", "link": "l"}])
        code, said = self.request("watch", None, self.dest, gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertEqual(waited, [rq.PAUSE, rq.PAUSE])

    def test_a_red_check_keeps_its_failing_lines_for_the_fixer_and_three_red_rounds_are_the_owners(self):
        self.opened()
        red = [{"name": "check (ubuntu-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/42"},
               {"name": "check (macos-latest)", "bucket": "pass", "link": "l"}]
        (self.state / "log-42.txt").write_text("check\tRun sh check.sh\ttill.py:1:1: F401 [*] `os` imported but unused\n", encoding="utf-8")
        for number in (1, 2, 3):
            if number > 1:
                with open(self.dest / "opened.json", "r+", encoding="utf-8") as held:      # a fix pushed: another head
                    opened = json.load(held)
                    opened["head"] = f"{number}" * 40
                    held.seek(0)
                    held.truncate()
                    json.dump(opened, held)
            self.checks_answer(red)
            code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
            self.assertEqual(code, 1, said)
            self.assertIn(f"round {number} of 3: check (ubuntu-latest) failed", said)
            self.assertIn("F401 [*] `os` imported but unused", (self.dest / f"red-{number}.txt").read_text(encoding="utf-8"))
            if number < 3:
                self.assertIn("one fresh fixer in the VM, told no test is weakened", said)
        self.assertIn("3 rounds were red: it is the owner's now", said)
        self.checks_answer(red)
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertIn("round 3 of 3", said, "a head watched again is the same round")
        self.assertIn(["run", "view", "--job", "42", "--log-failed"], self.asked())

    def never_ran(self, job, said=()):
        """The code host's job with no step run: cancelled before a runner took it, as the real host gives one (2026-12-15: no step, no runner's name,
        begun when made, cancelled fifteen minutes later), with the host's own annotations where `said` gives them."""
        (self.state / f"job-{job}.json").write_text(json.dumps({"id": int(job), "conclusion": "cancelled", "steps": [], "runner_name": "",
                                                               "created_at": "2026-12-15T10:00:00Z", "started_at": "2026-12-15T10:00:00Z",
                                                               "completed_at": "2026-12-15T10:15:00Z"}), encoding="utf-8")
        if said:
            (self.state / f"annotations-{job}.json").write_text(json.dumps([{"annotation_level": level, "message": words} for level, words in said]), encoding="utf-8")

    def test_a_check_that_never_ran_is_run_again_once_and_watched_again_and_no_round_is_counted(self):
        self.opened()
        self.addCleanup(setattr, rq, "sleep", rq.sleep)
        rq.sleep = lambda seconds: None
        self.never_ran("51")
        ubuntu = {"name": "check (ubuntu-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/50"}
        self.checks_answer([ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "pending", "link": "https://code.example/someone/till/actions/runs/9/job/52"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/52"}])
        code, said = self.request("watch", None, self.dest, "--minutes", "1", gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertIn("check (macos-latest) never ran on", said)
        self.assertIn("cancelled with no step run; that is the code host's or the workflow's, not the code's): run again once on the code host "
                      "(`gh run rerun 9 --failed`), and watched again", said)
        self.assertIn(["run", "rerun", "9", "--failed"], self.asked())
        self.assertFalse(list(self.dest.glob("red-*.txt")), "no round, and no fixer handed nothing to read")
        self.assertEqual(rq.watched_lines(self.dest)[-1]["result"], "green")
        self.assertEqual(rq.watched_lines(self.dest)[-1]["run again"], ["check (macos-latest)"])

    def test_a_check_that_never_ran_twice_is_the_owners_with_no_fixer_and_no_round(self):
        self.opened()
        self.addCleanup(setattr, rq, "sleep", rq.sleep)
        rq.sleep = lambda seconds: None
        self.never_ran("51", [("failure", "The job was not acquired by Runner of type hosted even after multiple attempts")])
        self.never_ran("53", [("failure", "The job was not acquired by Runner of type hosted even after multiple attempts"),
                              ("notice", "Due to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times.")])
        ubuntu = {"name": "check (ubuntu-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/50"}
        self.checks_answer([ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/53"}])
        code, said = self.request("watch", None, self.dest, "--minutes", "1", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("The check check (macos-latest) never ran on the code host twice: cancelled with no step run; that is the code host's or the "
                      "workflow's, not the code's; the code host says: The job was not acquired by Runner of type hosted even after multiple attempts; Due "
                      "to capacity constraints, jobs targeting macOS arm64 runners may experience longer queue times. No fixer is started and no round is counted", said)
        self.assertIn("never ran on", said)
        self.assertIn("not the code's; the code host says: The job was not acquired by Runner of type hosted even after multiple attempts): run again once", said,
                      "the rerun's line carries the host's reason too")
        self.assertEqual(sum(1 for each in self.asked() if each[:2] == ["run", "rerun"]), 1, "run again once, and not while the old job still shows")
        self.assertFalse(list(self.dest.glob("red-*.txt")))
        line = rq.watched_lines(self.dest)[-1]
        self.assertEqual((line["result"], line.get("round")), ("never ran", None))
        self.assertIn("macOS arm64 runners", line["the code host says"]["check (macos-latest)"])
        self.assertEqual(line["checks"][1]["link"], "https://code.example/someone/till/actions/runs/9/job/53", "each check's link kept, for steer to fetch from")

    def test_a_red_check_whose_log_cannot_be_fetched_says_so_and_whether_it_was_refused_or_is_not_there(self):
        self.opened()
        failed = [{"name": "check (ubuntu-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/42"},
                  {"name": "check (macos-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/43"},
                  {"name": "check (windows-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/7/job/44"}]
        (self.state / "log-42.refused").write_text("failed to get run log: HTTP 403 Forbidden (https://results-receiver.actions.githubusercontent.com/x)", encoding="utf-8")
        (self.state / "log-43.refused").write_text("failed to get run log: 404 BlobNotFound", encoding="utf-8")
        self.never_ran("44")
        self.checks_answer(failed)
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("round 1 of 3", said, "a check that ran steps is a round, whatever its log")
        red = (self.dest / "red-1.txt").read_text(encoding="utf-8")
        self.assertIn("## check (ubuntu-latest) (failed)\n\nNO LINES COULD BE FETCHED: the site the code host keeps its logs at refused this machine "
                      "(failed to get run log: HTTP 403 Forbidden", red)
        self.assertIn("## check (macos-latest) (failed)\n\nNO LINES COULD BE FETCHED: the code host keeps no log for this job (failed to get run log: 404 BlobNotFound)", red)
        self.assertIn("## check (windows-latest) (cancelled)\n\nIt never ran: cancelled with no step run", red)
        self.assertNotIn(["run", "rerun", "7", "--failed"], self.asked(), "a check that ran steps is not run again")

    def test_a_red_round_watched_in_a_new_folder_is_counted_after_the_rounds_the_records_say_were_fixed(self):
        # Met on 2026-12-14: `out` takes a new folder each time, and a second red round, watched there, was counted the first again: three rounds
        # could never be reached, and `conduct.py red` found `red-1:1` fixed already and started no fixer.
        self.opened()
        (self.dest / "red-1.jsonl").write_text(json.dumps({"place": "the pull request's check"}) + "\n", encoding="utf-8")     # as copied out of the VM after round 1's fix
        self.checks_answer([{"name": "check", "bucket": "fail", "link": "l"}])
        code, said = self.request("watch", None, self.dest, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("round 2 of 3", said)
        self.assertTrue((self.dest / "red-2.txt").is_file())

    def test_an_outside_reviewers_comments_are_kept_one_a_line_and_each_given_one_verdict(self):
        self.opened()
        (self.state / "comments.json").write_text(json.dumps([{"id": "IC_1", "author": {"login": "the-owner"}, "body": "Opened for review."},
                                                              {"id": "IC_2", "author": {"login": "a-reviewer"}, "body": "The till prints its price twice."}]), encoding="utf-8")
        (self.state / "reviews.json").write_text(json.dumps([{"id": "R_1", "author": {"login": "a-reviewer"}, "body": ""}]), encoding="utf-8")
        (self.state / "line-comments.json").write_text(json.dumps([{"id": 9, "user": {"login": "a-reviewer"}, "path": "till.py", "line": 2, "body": "SEASON is read by nothing."}]),
                                                       encoding="utf-8")
        code, said = self.request("comments", None, self.dest, gh=self.gh)
        self.assertEqual(code, 0, said)
        kept = [json.loads(line) for line in (self.dest / "comments.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual(kept, [{"comment": "said-IC_2", "by": "a-reviewer", "place": "", "says": "The till prints its price twice."},
                                {"comment": "line-9", "by": "a-reviewer", "place": "till.py:2", "says": "SEASON is read by nothing."}])
        verdicts = self.top / "verdicts.jsonl"
        right = [{"comment": "said-IC_2", "verdict": "decline", "why": "till.answer returns the price once: box.py prints what it returns"},
                 {"comment": "line-9", "verdict": "already done", "why": "the finding cold-1:1 went to a line, written in the pull request"}]
        verdicts.write_text(lines(*right), encoding="utf-8")
        code, said = self.request("verdicts", verdicts, self.dest / "comments.jsonl")
        self.assertEqual(code, 0, said)
        self.assertIn("2 comments given a verdict: fix 0, decline 1, later 0, already done 1.", said)
        for held, words in (([right[0]], "leaves 1 comments without a verdict: line-9"), ([right[0], {**right[1], "verdict": "won't fix"}], "\"verdict\" is \"won't fix\""),
                            ([right[0], {**right[1], "why": " "}], "\"why\" is empty"), ([*right, right[0]], "\"said-IC_2\" was given a verdict already, at line 1"),
                            ([*right, {**right[0], "comment": "c9"}], "\"c9\" names no comment of those given")):
            with self.subTest(words=words):
                verdicts.write_text(lines(*held), encoding="utf-8")
                code, said = self.request("verdicts", verdicts, self.dest / "comments.jsonl")
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)

    def test_after_the_merge_the_vm_is_destroyed_only_once_its_commits_are_here_and_its_records_out(self):
        destroyed = []

        def destroying(name):
            destroyed.append(name)
            return 0, ""
        self.opened()
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=destroying)
        self.assertEqual(code, 1, said)
        self.assertIn("the pull request is open, not merged: merging is the owner's", said)
        pulls = self.pulls()
        pulls[0].update(state="MERGED", mergedAt="2026-12-13T12:00:00Z")
        (self.state / "pulls.json").write_text(json.dumps(pulls), encoding="utf-8")
        self.git("branch", "-q", "late", where=self.copy)
        self.git("commit", "-q", "--allow-empty", "-m", "A commit made after the copy", where=self.copy)
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=destroying)
        self.assertEqual(code, 1, said)
        self.assertIn("1 commits of the VM's copy are not held here", said)
        self.assertIn("nothing is destroyed", said)
        self.git("reset", "-q", "--hard", "HEAD~1", where=self.copy)
        self.git("branch", "-q", "-D", "late", where=self.copy)
        (self.copy / "building" / "slice-001" / "kept.json").write_text("{}\n", encoding="utf-8")
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=destroying)
        self.assertIn("1 files of the VM's building/slice-001/ are not in", said)
        self.assertIn("(the first: kept.json): nothing is destroyed", said)
        self.assertEqual(destroyed, [])
        (self.copy / "building" / "slice-001" / "kept.json").unlink()
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=destroying)
        self.assertEqual(code, 0, said)
        self.assertEqual(destroyed, [tb.ts.VM])
        self.assertIn("It names 1 of the slice's 3 criteria: the slice is not built yet", said)
        self.assertIn("still to come: renew-and-pay / 2, refund-a-renewal / 1", said)
        self.assertIn(f"The VM {tb.ts.VM} is destroyed", said)
        self.assertEqual(json.loads((self.dest / "merged.json").read_text(encoding="utf-8"))["named"], [ROW1])


class InsideTheVM(Written):
    """The VM reaches the code host itself: its own `gh` signed in there, its copy's `origin` the code host. What follows the pull request's writing is
    done there, on the build's own folder, with nothing copied out first."""

    def setUp(self):
        super().setUp()
        self.git("remote", "set-url", "origin", str(self.remote), where=self.copy)
        self.machine.enter()

    def gh_in_the_vm(self, command):
        """The VM's own `gh`, asked from the owner's machine through the VM tool: the made-up code host's tool, run as the VM would run it."""
        done = subprocess.run([*self.gh, *shlex.split(command)[1:]], capture_output=True, text=True, env={**os.environ, "FAKE_GH": str(self.state)})
        return done.returncode, done.stdout + done.stderr

    def test_the_pull_request_is_opened_watched_and_read_from_inside_with_nothing_copied_out(self):
        code, said = self.request("open", None, gh=self.gh)
        self.assertEqual(code, 0, said)
        head = self.git("rev-parse", "HEAD", where=self.copy)
        self.assertIn(f"Opened: https://code.example/someone/till/pull/1 (build/slice-001 at {head[:7]} into main)", said)
        self.assertIn("Next: `request.py watch SLICE`.", said)
        self.assertEqual(self.git("rev-parse", "build/slice-001", where=self.remote), head, "the branch is sent from the VM's copy")
        self.assertFalse([each for each in self.machine.asked if each.startswith("sbx cp")], "nothing is copied out")
        self.assertIn(rq.IN_THE_VM.format(folder="building/slice-001"), self.pulls()[0]["body"])
        self.assertEqual(json.loads((self.made / "opened.json").read_text(encoding="utf-8"))["head"], head)
        self.checks_answer([{"name": "check", "bucket": "fail", "link": "l"}])
        code, said = self.request("watch", None, "--minutes", "0", gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("round 1 of 3", said)
        self.assertIn("`conduct.py red SLICE --command COMMAND` there, which reads red-1.txt where it is kept", said)
        self.assertTrue((self.made / "red-1.txt").is_file())
        (self.state / "comments.json").write_text(json.dumps([{"id": "IC_2", "author": {"login": "a-reviewer"}, "body": "The till prints its price twice."}]), encoding="utf-8")
        code, said = self.request("comments", None, gh=self.gh)
        self.assertEqual(code, 0, said)
        self.assertTrue((self.made / "comments.jsonl").is_file())

    def test_a_vm_that_does_not_reach_the_code_host_or_a_dest_given_inside_is_refused(self):
        (self.state / "signed-out").write_text("", encoding="utf-8")
        code, said = self.request("open", None, gh=self.gh)
        self.assertEqual(code, 1, said)
        self.assertIn("this VM does not reach it (`gh auth status` says no here): it is done from the owner's machine, with DEST", said)
        (self.state / "signed-out").unlink()
        code, said = self.request("open", None, self.dest, gh=self.gh)
        self.assertIn("inside the VM, a pull request keeps its records in the build's own folder, building/slice-001: it is given no DEST", said)
        self.machine.leave()
        code, said = self.request("watch", None, gh=self.gh)
        self.assertIn("on the owner's machine, watching the checks is given DEST", said)

    def test_after_the_merge_the_records_are_copied_out_and_the_vm_destroyed_once_its_commits_are_on_the_code_host(self):
        destroyed = []
        self.assertEqual(self.request("open", None, gh=self.gh)[0], 0)
        self.machine.leave()
        self.machine.told.append(("gh ", self.gh_in_the_vm))
        pulls = self.pulls()
        pulls[0].update(state="MERGED", mergedAt="2026-12-15T12:00:00Z")
        (self.state / "pulls.json").write_text(json.dumps(pulls), encoding="utf-8")
        self.git("commit", "-q", "--allow-empty", "-m", "A commit not sent", where=self.copy)
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=lambda name: (destroyed.append(name), (0, ""))[1])
        self.assertEqual(code, 1, said)
        self.assertIn("1 commits of the VM's copy are not held on the code host", said)
        self.assertTrue((self.dest / "out.json").is_file(), "the records are copied out first")
        self.git("reset", "-q", "--hard", "HEAD~1", where=self.copy)
        code, said = self.request("merged", None, self.dest, gh=self.gh, destroying=lambda name: (destroyed.append(name), (0, ""))[1])
        self.assertEqual(code, 0, said)
        self.assertIn("commits is held on the code host", said)
        self.assertEqual(destroyed, [tb.ts.VM])


class TheLaneAfterTheMerge(AfterItIsWritten):
    def test_the_records_copied_out_are_laid_back_in_a_new_copy_of_the_merged_default_and_the_small_lane_opens_there(self):
        code, said = self.request("out", None, self.dest)
        self.assertEqual(code, 0, said)
        self.git("push", "-q", str(self.remote), "build/slice-001:refs/heads/main", where=self.copy)        # merged: the default holds the slice's last commit
        fresh = self.top / "fresh"
        subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=false", str(self.remote), str(fresh)], check=True, capture_output=True)       # set at the clone: set after, Windows has already written the files with its own line ends
        for name, value in (("user.email", "someone@example.org"), ("user.name", "Someone"), ("core.autocrlf", "false")):
            self.git("config", name, value, where=fresh)
        vm = Host(self.owner, fresh)
        vm.enter()
        folder = fresh / "planning" / "slice-001"
        said = io.StringIO()
        code = rq.main(["back", str(folder), str(self.dest)], said, vm)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn(f"building/slice-001 is laid back from {self.dest}", said.getvalue())
        self.assertIn("the last (", said.getvalue())
        self.assertEqual(self.git("status", "--porcelain", where=fresh), "", "the records are kept out of the copy's commits")
        said = io.StringIO()
        code = tf.fx.main(["lane", str(folder), "receipt-asked", FINDING], said, vm)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn("The lane is open: fix/receipt-asked, from main", said.getvalue())
        said = io.StringIO()
        self.assertEqual(rq.main(["back", str(folder), str(self.dest)], said, vm), 1)
        self.assertIn("is there already: the records are laid back once", said.getvalue())

    def test_the_records_are_laid_back_after_a_squash_merge_and_the_output_says_it_was_one(self):
        self.request("out", None, self.dest)
        squash = self.git("commit-tree", "build/slice-001^{tree}", "-p", "main", "-m", "Slice 1, squashed", where=self.copy)
        self.git("push", "-q", str(self.remote), f"{squash}:refs/heads/main", where=self.copy)
        fresh = self.top / "fresh"
        subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=false", str(self.remote), str(fresh)], check=True, capture_output=True)       # set at the clone: set after, Windows has already written the files with its own line ends
        vm = Host(self.owner, fresh)
        vm.enter()
        said = io.StringIO()
        code = rq.main(["back", str(fresh / "planning" / "slice-001"), str(self.dest)], said, vm)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn("held by main: a squash merge: each of the", said.getvalue(), "the slice's commits, in no branch of a fresh copy, are laid from the records' bundle")
        said = io.StringIO()
        self.assertEqual(tf.fx.main(["lane", str(fresh / "planning" / "slice-001"), "receipt-asked", FINDING], said, vm), 0, said.getvalue())
        self.assertIn("The slice is merged: a squash merge", said.getvalue())

    def test_records_not_copied_out_whole_or_a_default_that_does_not_hold_the_slice_are_refused(self):
        self.request("out", None, self.dest)
        fresh = self.top / "fresh"
        subprocess.run(["git", "clone", "-q", "-c", "core.autocrlf=false", str(self.remote), str(fresh)], check=True, capture_output=True)       # set at the clone: set after, Windows has already written the files with its own line ends
        vm = Host(self.owner, fresh)
        vm.enter()
        folder = fresh / "planning" / "slice-001"
        said = io.StringIO()
        self.assertEqual(rq.main(["back", str(folder), str(self.dest)], said, vm), 1)
        self.assertIn("main does not hold the slice's last commit", said.getvalue())
        self.assertFalse((fresh / "building").exists(), "nothing is laid")
        (self.dest / "register.json").write_text("{}", encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(rq.main(["back", str(folder), str(self.dest)], said, vm), 1)
        self.assertIn("are not as they were copied out (the first: register.json)", said.getvalue())


class TheLanesRequest(tf.Fixing):
    def merged(self):
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--ff-only", "build/slice-001")

    def test_a_lane_is_checked_as_a_lane_and_its_text_is_fix_pys_with_the_checks(self):
        self.lay({"README.md": README, "assumed.md": ASSUMED})
        self.commit("What a stranger reads, and what the fakes assume", "README.md", "assumed.md")
        self.merged()
        self.assertEqual(tf.fx.main(["lane", str(self.folder), "receipt-asked", FINDING], io.StringIO(), self.machine), 0)
        self.lay({tf.REPRO_AT: tf.REPRO})
        self.ok("red", tf.REPRO_AT)
        self.lay({"till.py": tf.FIXED})
        self.ok("green", tf.REPRO_AT)
        self.ok("gate", tf.MESSAGE)
        said = io.StringIO()
        code = rq.main(["write", str(self.folder)], said, self.machine)
        self.assertEqual(code, 0, said.getvalue())
        self.assertIn("- yes: the lane: the lane's one commit: A receipt is given when she asks for one", said.getvalue())
        self.assertNotIn("the readers", said.getvalue(), "a lane is no slice: the readers and the end's scripts are not asked of it")
        text = (self.made / "request.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith(f"# {tf.MESSAGE}\n\nFrom `fix/receipt-asked` into `main`"), text[:200])
        self.assertIn(f"- {FINDING}: `{tf.REPRO_AT}`, seen red on the merged build", text)
        self.assertEqual(json.loads((self.made / "request.json").read_text(encoding="utf-8"))["lane"], True)


class Fixed(unittest.TestCase):
    def test_a_finding_that_waited_in_a_first_fix_step_and_was_mended_in_a_later_one_is_fixed(self):
        kept = {"rows": [{"name": "cold-1:5", "fix": "10", "stamps": []}, {"name": "structure:7", "fix": "10", "stamps": []}, {"name": "open-1", "fix": "13", "stamps": []}],
                "steps": {"10": {"way": "fix", "commit": "3ab20e3", "rows": ["cold-1:5", "structure:7"], "waits": ["cold-1:5", "structure:7"]},
                          "12": {"way": "fix", "commit": "1f2ccad", "rows": ["cold-1:5", "structure:7"], "waits": ["structure:7"]},
                          "13": {"way": "fix", "commit": "", "rows": ["open-1"]}}}
        self.assertEqual(rq.fixed_findings(kept), {"cold-1:5"}, "mended in step 12; one that waited every time, or whose step is not committed, is not")

    def test_a_group_of_one_finding_is_named_by_what_the_finding_met(self):
        import tempfile
        made = pathlib.Path(tempfile.mkdtemp())
        (made / rq.fixing.READ).mkdir()
        (made / rq.fixing.READ / "groups.json").write_text(json.dumps([{"defect": "Alone: reliability:4", "findings": ["reliability:4"]},
                                                                       {"defect": "no reply", "findings": ["cold-1:4", "cold-2:1"]}]), encoding="utf-8")
        stand = [{"finding": name, "meets": meets, "grave": False, "said": ""} for name, meets in (("reliability:4", "Refusals go to no log"), ("cold-1:4", "x"), ("cold-2:1", "y"))]
        self.assertEqual([each["defect"] for each in rq.defects_of({"made": made}, stand)], ["Refusals go to no log", "no reply"])

    def test_a_defect_is_named_by_what_a_person_meets_never_by_its_readers_names_nor_a_note_cut_mid_sentence(self):
        # Met in two real builds, 2026-12-22: issues titled "structure 1" to "structure 6", and one by the opening words of a walk's note.
        import tempfile
        made = pathlib.Path(tempfile.mkdtemp())
        (made / rq.fixing.READ).mkdir()
        (made / rq.fixing.READ / "groups.json").write_text(json.dumps([{"defect": "structure 1", "findings": ["structure:1"]},
                                                                       {"defect": "Structure 2 and cold-1 3", "findings": ["structure:2", "cold-1:3"]}]), encoding="utf-8")
        note = ("Opened the renewals page as Jo and pressed Pay. The page said nothing at all, and the season stayed unpaid after a reload of the page "
                "and a second press of the button.")
        long_one = "When the box office closes " + "and the season's last day passes " * 5 + "the renewal still shows as open"
        stand = [{"finding": name, "meets": meets, "grave": False, "said": ""} for name, meets in (
            ("structure:1", "Two modules each keep the season's prices"), ("structure:2", "The renewal page reads the database itself"), ("cold-1:3", "x"),
            ("walk:4", note), ("walk:5", long_one))]
        names = [each["defect"] for each in rq.defects_of({"made": made}, stand)]
        self.assertEqual(names[:3], ["Two modules each keep the season's prices", "The renewal page reads the database itself",
                                     "Opened the renewals page as Jo and pressed Pay."])
        self.assertTrue(names[3].endswith("…") and long_one.startswith(names[3][:-1]) and len(names[3]) <= 100, names[3])
        self.assertTrue(long_one[len(names[3]) - 1] == " ", "cut at a word's end, never inside one")

    def test_the_text_shows_three_of_a_checks_findings_and_counts_the_rest(self):
        import inspect
        source = inspect.getsource(rq.text_of_slice)
        self.assertIn("ones[:SHOWN]", source)
        self.assertEqual(rq.SHOWN, 3, "250 lines of one check made the real build's text longer than the code host takes")


if __name__ == "__main__":
    unittest.main()


class TheJourneysTable(Requesting):
    """Where the stack picks the journeys, the check before the pull request holds them run on the head, and its text says, a row each, where to
    see it; where it picks none, the check says so and the text is as before."""

    def picked(self):
        loaded = start.load

        def load(folder):
            read = loaded(folder)
            stacked = read["stacked_"]
            read["stacked_"] = {**stacked, "blocks": [*stacked["blocks"], *tb.ts.PICKS.values()]}
            return read
        start.load = load
        self.addCleanup(setattr, start, "load", loaded)

    def journeyed(self, passed=True, frame=True):
        record = {"journeys": 1, "commit": self.git("rev-parse", "HEAD"), "not shown": {},
                  "journeys run": {"J1": {"file": "tests/journeys/test_j1.py", "passed": passed, "video": "building/slice-001/journeys/J1/video.webm",
                                          "trace": "building/slice-001/journeys/J1/trace.zip",
                                          "rows": {ROW1: {"title": f"{ROW1}: her renewal is recorded", "at": 42,
                                                          **({"frame": "building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg"} if frame else {})}}}}}
        (self.made / "journeys.json").write_text(json.dumps(record), encoding="utf-8")

    def test_with_no_journey_tool_it_holds_and_the_text_is_as_before(self):
        answer, said = self.check("the journeys")
        self.assertEqual((answer, said), ("yes", "not run: the stack picks no journey tool (the stack was drawn before the journeys were asked)"))
        read = start.load(self.folder)
        self.assertEqual(rq.where_to_see(read, self.register()), [])

    def test_journeys_run_on_the_head_each_passed_and_framed(self):
        self.picked()
        self.no("the journeys", "the journeys were not run on the head")
        self.journeyed(passed=False)
        self.no("the journeys", "1 journeys fail on the head: J1 (tests/journeys/test_j1.py)")
        self.journeyed(frame=False)
        self.no("the journeys", f"1 rows a state shows have no frame of a journey: {ROW1}: tests/journeys/test_j1.py (J1) names its step `{ROW1}: her "
                                "renewal is recorded`, and its trace holds no frame of the page")
        record = json.loads((self.made / "journeys.json").read_text(encoding="utf-8"))
        record["journeys run"]["J1"]["rows"][ROW1].update(title=f"{ROW1}: ${{said}}", at=None, **{"no step": f"the trace holds no step whose title opens with `{ROW1}:`"})
        (self.made / "journeys.json").write_text(json.dumps(record), encoding="utf-8")
        self.no("the journeys", f"{ROW1}: tests/journeys/test_j1.py (J1) names its step `{ROW1}: ${{said}}`, and the trace holds no step whose title opens "
                                f"with `{ROW1}:`; a step's title opens with its row's name and a colon, as it runs")
        self.journeyed()
        answer, said = self.check("the journeys")
        self.assertEqual(answer, "yes", said)

    def test_the_text_says_a_row_each_where_to_see_it(self):
        self.picked()
        self.journeyed()
        lines = rq.where_to_see(start.load(self.folder), self.register())
        self.assertIn("## Each row, where to see it", lines)
        self.assertIn(f"- **{ROW1}**: J1, step \"{ROW1}: her renewal is recorded\", at about 0:42 of `building/slice-001/journeys/J1/video.webm`", lines)
        self.assertTrue(any("in the owner's project folder, `building/slice-001/journeys/` (ignored by git, never committed), carried out of the VM by the steer"
                            in line for line in lines), lines)


class LeftToTheWhole(unittest.TestCase):
    def test_each_file_left_to_the_product_whole_is_listed_with_its_lines_and_why(self):
        kept = {"steps": {"2": {"unit lines": {"whole": [{"file": "src/server.js", "lines": 12, "why": "it starts the product and wires its parts together"}]}},
                          "1": {"unit lines": {"run": 3, "of": 3}}}}
        self.assertEqual(rq.left_to_the_whole(kept)[-1], "- step 2: `src/server.js`, 12 lines: it starts the product and wires its parts together")
        self.assertIn("(12 lines):", rq.left_to_the_whole(kept)[3])
        self.assertEqual(rq.left_to_the_whole({"steps": {}}), [])
