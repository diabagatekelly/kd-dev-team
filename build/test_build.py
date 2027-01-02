"""The builder's script: `begin` on a machine in order, without the owner's yes, with it, and under another name; the notes as drawn; the check on
a clean copy with a bare environment, the gate's line it prints from the shared page, and what it names of settings changed and checks silenced;
what holds each criterion and part; the project's own mutation command run and its report read (the breaks no test noticed by file, the tests
that notice nothing another does not, the files the run did not break), and not measured where there is none; each screen beside its approved
page, drawn by the project's Playwright where it has one; `ready` kept with its commit; the readers' findings (two at once where the slice has screens), shown by running or not kept; and `deliver`, refused without a ready that
said yes, its issues opened though a label is refused. Real git and the playhouse's real plan; the stack's commands, the code host's tool, the
browser and the reader's session are stood in for at the scripts' own seams. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import time
import unittest
import zlib
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ts = _load("test_planned")         # the playhouse's plan as a project, and a machine in order
build = _load("build")
RIGHTS = {"nameWithOwner": "someone/something", "viewerPermission": "WRITE", "hasIssuesEnabled": True}
MUTATE = "kd-mutate"               # the made-up command that runs the project's mutation tool
STRYKER = "pnpm exec stryker run"   # StrykerJS's command, as the owner's stacks name it
PRICE = "def price(seats):\n    if seats > 4:\n        return seats * 9\n    return seats * 10\n"
A_TEST = "# renew-and-pay / 1\nimport unittest\n\n\nclass Price(unittest.TestCase):\n    def test_it(self):\n        self.assertEqual(1, 1)\n"


def setUpModule():
    ts.setUpModule()
    global TURNS_WERE, TURNS_AT
    TURNS_WERE, TURNS_AT = build.TURNS, tempfile.TemporaryDirectory()      # no test takes a turn among the owner's real runs
    build.TURNS = pathlib.Path(TURNS_AT.name)


def tearDownModule():
    ts.tearDownModule()
    build.TURNS = TURNS_WERE
    TURNS_AT.cleanup()


def png(width, height, colour):
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    rows = b"".join(b"\0" + bytes(colour) * width for _ in range(height))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")


class Owner(ts.Fake):
    """The owner's machine in order: the code host's tool signed in, the repository reached, a push taken. `report` is what the mutation tool writes where
    it is run; `hosted` keeps every word asked of the code host, and `drew` every page the project's Playwright was asked to draw."""

    def __init__(self, owner, copy):
        super().__init__(owner, copy)
        self.hosted, self.pushed, self.label_taken, self.report, self.ran_in, self.drew = [], [], True, None, [], []
        self.mutated, self.handed = [], []
        self.bites, self.scripts = {"types", "lint", "unused", "duplicate", "fails", "no-test"}, None      # the planted faults this project's check fails on
        self.checks = [{"name": "check", "bucket": "pass", "link": "https://example.org/runs/1/job/2"}]
        self.gh = {}            # the code host's answer to the first words of a command, where a test says otherwise

    def within(self, folder):
        twin = self.__class__.__new__(self.__class__)
        twin.__dict__.update(self.__dict__)
        twin.project = pathlib.Path(folder)
        return twin

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        if not shell and pathlib.Path(command[0]).name in ("gh", "gh.exe"):
            words = command[1:]
            self.hosted.append(words)
            told = next((answer for first, answer in self.gh.items() if tuple(words[:len(first)]) == first), None)
            if told is not None:
                return told
            if words[:1] == ["--version"]:
                return 0, "gh version 2.80.0"
            if words[:2] == ["auth", "status"]:
                return 0, "Logged in to github.com"
            if words[:2] == ["repo", "view"]:
                return 0, json.dumps(RIGHTS)
            if words[:2] == ["label", "create"]:
                return (0, "") if self.label_taken else (1, "HTTP 403: Resource not accessible")
            if words[:2] == ["issue", "list"] or words[:2] == ["pr", "list"]:
                return 0, "[]"
            if words[:2] == ["issue", "create"]:
                return (1, "could not add label: 'for a later slice' not found") if "--label" in words and not self.label_taken else (0, f"https://example.org/issues/{len(self.hosted)}")
            if words[:2] == ["pr", "create"]:
                return 0, "https://example.org/pull/7"
            if words[:2] == ["pr", "checks"]:
                return 0, json.dumps(self.checks)
            return 1, "made-up gh: no answer"
        if not shell and command[:2] == ["git", "ls-remote"]:
            return 0, "a1b2c3\tHEAD"
        if not shell and pathlib.Path(command[0]).name.startswith("playwright"):
            self.drew.append(command[1:])
            pathlib.Path(command[-1]).write_bytes(png(int(command[command.index("--viewport-size") + 1].split(",")[0]), 4, (255, 255, 255)))
            return 0, ""
        if not shell and command[:2] == ["git", "push"]:
            self.pushed.append(command[2:])
            return 0, ""
        return super().here(command, timeout, shell, given, at)

    def planted(self, at):
        """{the kind of a fault `gates` planted in this clean copy: its file}; a function no test runs is put at the end of a file there already. A
        control (the same file with its fault taken out) and the planted test that loads the planted code are no fault."""
        faults = {"types": lambda text: "kd-gate'" in text or 'kd-gate"' in text, "lint": lambda text: "debugger" in text or "import os" in text,
                  "unused": lambda text: True, "duplicate": lambda text: "seat1" in text, "fails": lambda text: re.search(r"toBe\(2\)|1 == 2|\(1, 2\)", text)}
        found = {}
        for path in sorted(pathlib.Path(at).rglob("*")):
            if not re.search(r"kd[-_]gate[-_]", path.name) or "building" in path.parts or re.search(r"kd[-_]gate[-_]duplicate[-_]a|kd[-_]gate[-_]uses|kd[-_]gate[-_]no[-_]test", path.name):
                continue
            kind = re.sub(r"[-_][ab]$", "", re.split(r"kd[-_]gate[-_]", path.name.split(".")[0])[1].replace("_test", "")).replace("_", "-")
            if faults[kind](path.read_text(encoding="utf-8")):
                found[kind] = path.relative_to(at).as_posix()
        loads = "".join(path.read_text(encoding="utf-8") for path in pathlib.Path(at).rglob("*") if re.search(r"kd[-_]gate[-_]uses", path.name))
        found.update({"no-test": path.relative_to(at).as_posix() for path in pathlib.Path(at).glob("src/*") if path.is_file()
                      and re.search(r"kd_?gate_?no_?test", path.read_text(encoding="utf-8"), re.I) and not re.search(r"kd_?gate_?no_?test_?0\(", loads, re.I)})
        return found

    def check_says(self, command, at):
        """What a check that works says of a clean copy with planted faults in it: the whole check, or one script of a package.json."""
        said = {"types": "{}:1:14: error TS2322: Type 'string' is not assignable to type 'number'. [assignment]", "lint": "{}:1:8: F401 `os` imported but unused; Unexpected 'debugger' statement",
                "unused": "Unused files (1)\n{}", "duplicate": "Clone found (python): {} [1:1 - 38:1]", "fails": "FAIL: {} (1 != 2)",
                "no-test": "ERROR: Coverage for lines (91%) does not meet global threshold (100%)"}
        there = self.planted(at)
        if self.scripts is None:
            return next(((1, said[kind].format(path)) for kind, path in sorted(there.items()) if kind in self.bites), (0, "all good"))
        script = command.rsplit(" ", 1)[-1]
        kinds = self.scripts.get(script, ())
        if script == "check:unused" and "unused" in self.bites:       # a tool that finds unused files names every planted file nothing loads
            loads = "".join(path.read_text(encoding="utf-8") for path in at.rglob("*kd-gate-uses*"))
            unused = sorted(path.relative_to(at).as_posix() for path in at.rglob("*kd-gate*") if not re.search(r"uses|fails", path.name) and path.stem not in loads)
            if unused:
                return 1, f"Unused files ({len(unused)})\n" + "\n".join(unused)
        if "fails" in kinds and "fails" in there and "fails" in self.bites:     # a failing test ends the run before coverage is weighed
            return 1, said["fails"].format(there["fails"])
        hit = [said[kind].format(there[kind]) for kind in kinds if kind in there and kind in self.bites]
        return (1, "\n".join(hit)) if hit else (0, "Found 1 clones." if "duplicate" in kinds and "duplicate" in there else "")

    def shell(self, command, timeout=1800, at=None):
        if at and command in ("sh check.sh", *(f"pnpm run {name}" for name in (self.scripts or ()))) and not self.in_clean.get(command) and self.planted(at):
            self.asked.append(command + " (in the clean copy, with a planted fault)")
            return self.check_says(command, pathlib.Path(at))
        if command.startswith((MUTATE, STRYKER)):
            self.ran_in.append((pathlib.Path(at), dict(self.environ)))
            if command.startswith(STRYKER):
                # StrykerJS as it behaves: handed a record of an earlier run it says what it took from it, and writes the record anew.
                self.mutated.append(command)
                remembered = pathlib.Path(at) / command.split("--incrementalFile ")[1].split()[0] if "--incrementalFile " in command else None
                self.handed.append(json.loads(remembered.read_text(encoding="utf-8")) if remembered and remembered.is_file() else None)
                if remembered and self.report is not None:
                    remembered.write_text(json.dumps({**self.report, "run": len(self.mutated)}), encoding="utf-8")
                command = MUTATE
            if self.report is not None:
                written = pathlib.Path(at) / (command.split(" ", 1)[1] if " " in command else build.REPORT)
                written.parent.mkdir(parents=True, exist_ok=True)
                written.write_text(json.dumps(self.report), encoding="utf-8")
            return 1, ("Incremental report:\n\tMutants:\t1 files changed (+2 -1)\n\tResult:\t5 of 6 mutant result(s) are reused.\n" if self.handed[-1:] not in ([], [None]) else "") + "the score is under the tool's own limit"
        return super().shell(command, timeout, at)


class Building(ts.Project):
    """The playhouse's plan merged, in the owner's folder; this plugin's data folder one of the test's own."""
    machine_ = Owner

    def setUp(self):
        super().setUp()
        patched = mock.patch.dict(os.environ, {"CLAUDE_PLUGIN_DATA": (self.top / "data").as_posix()})
        patched.start()
        self.addCleanup(patched.stop)

    def run_(self, *arguments):
        said = io.StringIO()
        code = build.main([arguments[0], str(self.owner / "planning" / self.name), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def says(self, *arguments, code=0):
        found, said = self.run_(*arguments)
        self.assertEqual(found, code, said)
        return said

    def begun(self):
        self.says("begin", "--yes")
        return self.copy / "building" / self.name

    def built(self, files, said="A step of the build"):
        """Files written in the worktree and committed there."""
        self.lay(files, self.copy)
        self.git("add", "--", ".", where=self.copy)
        self.git("commit", "-q", "-m", said, where=self.copy)
        return self.git("rev-parse", "HEAD", where=self.copy)


class Begin(Building):
    def test_without_the_owners_yes_nothing_is_made_and_what_it_covers_is_said(self):
        said = self.says("begin", code=1)
        self.assertIn("- yes: the plan:", said)
        self.assertIn("The owner's one yes covers all of this", said)
        self.assertIn("two readers' sessions, started at once by `read`, each in a clean copy of its own", said)
        self.assertRegex(said.strip().splitlines()[-1], r"^No: nothing is made before the owner's yes\. Next: ask them once.*build\.py\" begin planning/slice-001 --yes$")
        self.nothing_made()
        self.assertFalse((self.top / "data").exists())

    def test_a_slice_with_no_screen_is_given_one_reader_and_no_page_of_how_a_screen_is_built(self):
        patched = mock.patch.object(build.planned, "has_screens", lambda read: False)
        patched.start()
        self.addCleanup(patched.stop)
        said = self.says("begin", code=1)
        self.assertIn("one reader's session, started by `read` in a clean copy:", said)
        self.assertNotIn("two readers", said)
        said = self.says("begin", "--yes")
        pages = said[said.index("The shared pages"):said.index("The plan, read whole")]
        self.assertEqual(pages.count("\n- "), 5)
        self.assertNotIn("how-we-build-a-screen.md", pages)
        self.assertIn("how-we-report.md", pages)
        self.assertIn("one reader in a clean copy without the plan", said)
        self.assertNotIn("two readers", said)

    def test_with_the_yes_the_worktree_is_made_and_everything_to_read_is_said(self):
        said = self.says("begin", "--yes")
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.copy), "build/slice-001")
        self.untouched()
        self.assertIn(f"Yes. Work in: {self.copy.as_posix()}  (branch build/slice-001)", said)
        for page in build.PAGES:
            self.assertIn(f"- {(build.SHARED / page).as_posix()}", said)
            self.assertTrue((build.SHARED / page).is_file(), page)
        slice_ = (self.copy / "planning" / "slice-001").as_posix()
        documents = [line for line in said.splitlines() if line.startswith(f"- {slice_}/")]
        self.assertRegex(documents[0], rf"^- {re.escape(slice_)}/004_slice\.md \(\d+ words\)$")
        self.assertLess(said.index("010_design.md"), said.index("012_stack.md"))
        self.assertIn(f"- {slice_}/011_screens/ (", said)
        self.assertIn("- check: sh check.sh", said)
        self.assertIn("two readers at once, each in a clean copy without the plan: one runs it as a stranger would, the other only looks at its screens", said)
        self.assertNotIn("The core, as the plan names it", said, "a plan drawn before the core was asked has none, and nothing is said of it")
        self.assertIn("- the plan's open facts, each as it was read or tested: planning/slice-001/009_open-facts.md", said)
        self.assertIn('build.py" deliver planning/slice-001', said)
        self.assertIn("- mutation: two lines, written once the foundation has the mutation tool set up on the files that hold rules (the stack's, or where it names none "
                      "the established one for the language, yours to add and note as `chose`)", said)
        self.assertIn("the whole page 360 across at scale 1, and at twice the size, which is the whole page 180 across", said)
        for verb, _more, says in build.COMMANDS:
            self.assertIn(f'build.py" {verb} planning/slice-001', said)
            self.assertIn(f"\n      {build.TWO_READ if verb == 'read' else says}\n", said, "each command with what it does, how long it takes and what makes it say no")
        self.assertIn("- C1 (Renewal): \n", (self.copy / "building" / "slice-001" / "parts.md").read_text(encoding="utf-8"))
        self.assertEqual(self.git("status", "--porcelain", where=self.copy), "", "the build's records are in no commit")
        kept = build.allow.yes_kept(build.allow.data_folder(), self.owner / "planning" / "slice-001")
        self.assertEqual(kept["holds"]["install"], "uv sync --frozen")

    def test_the_plan_is_listed_once_with_its_size_and_the_sources_apart(self):
        # A real build, 2026-12-26: the builder read each document and the drawing made of it, ran `diff` between them, read the saved pages
        # of the research, all through the shell, whose output was cut; its context was cut to a summary a quarter of an hour in.
        said = self.says("begin", "--yes")
        slice_, planning = (self.copy / "planning" / "slice-001").as_posix(), self.owner / "planning" / "slice-001"
        words = lambda name: f"{len((planning / name).read_text(encoding='utf-8').split()):,}"   # noqa: E731
        listed = said[said.index("\nThe plan, read whole"):said.index("\nThe facts the plan gives")]
        for name in ("004_slice.md", "008_answered.md", "010_design.md", "011_screened.md", "012_stacked.md", "013_ready.md", "009_tested.md", "014_plan.md"):
            self.assertIn(f"- {slice_}/{name} ({words(name)} words)", listed)
        for name in ("008_answers.md", "010_designed.md", "011_screens.md", "012_stack.md", "009_open-facts.md", "014_owner-list.md", "013_readiness.md"):
            self.assertEqual(listed.count(f"/{name}"), 1, f"{name} is named once, beside the one read")
            self.assertNotIn(f"- {slice_}/{name}", listed, f"{name} is not to be read whole as well")
        beside = next(line for line in listed.splitlines() if "/008_answers.md" in line)
        self.assertIn(f"{slice_}/008_answers.md ({words('008_answers.md')} words) adds", beside)
        self.assertIn("2 of kind fact (A198, A201)", beside, "the answers the drawing leaves out are named, so that nobody compares the two")
        self.assertIn("202 that do not arise in this slice, each with why", beside, "and those that do not arise, counted")
        self.assertIn("013_readiness.md", next(line for line in listed.splitlines() if line.startswith("Not read")))
        sources = listed[listed.index("Not to read whole: open one when a fact needs checking"):]
        for name in ("pages/", "006_research/", "007_questions/", "009_tests/", "009_read.md"):
            self.assertIn(f"- {slice_}/{name}", sources)
            self.assertNotIn(f"- {slice_}/{name}", listed[:listed.index("Not to read whole")])
        self.assertIn(f"- {slice_}/011_screens/ (", listed[:listed.index("Not to read whole")], "the approved pages are the plan, opened where a document names one")
        kept = [int(each.replace(",", "")) for each in re.findall(r"^- \S+ \(([\d,]+) words\)", listed[:listed.index("Not to read whole")], re.M)]
        self.assertIn(f"{sum(kept):,} words in all", listed)
        self.assertIn("Read each with the file tool, whole, a part at a time where it is long, never through the shell", listed)

    def test_a_plan_with_a_drawn_core_has_its_rules_and_tie_breakers_said_under_the_documents_and_one_with_none_says_nothing_of_it(self):
        (self.owner / "planning" / "slice-001" / "007_cored.md").write_text(
            "# The core\n\n<!-- drawn from: 1 -->\n\n## Rules\n\n- R1: A renewal costs next season's price for the seat held.\n  Wrong result: she pays this season's.\n"
            "  From: renew-and-pay / 1\n  Worked: a seat whose price rose.\n\n## Tie-breakers\n\n- Showing less wins. (the user, 2026-12-20: \"no wrong price\")\n\n"
            "## Prototype\n\n- 007_core/01-start.html\nSeen: (the user, 2026-12-21: \"that's it\")\n", encoding="utf-8", newline="\n")
        self.commit("The core of slice 1")
        said = self.says("begin", "--yes")
        self.assertIn("\n\nThe core, as the plan names it: each rule is confirmed in what you build, and an edge the plan does not answer is answered from the "
                      "tie-breakers, never invented (planning/slice-001/007_cored.md):\n- R1: A renewal costs next season's price for the seat held.\n"
                      "- Showing less wins. (the user, 2026-12-20: \"no wrong price\")\n\nThe facts the plan gives", said)
        self.assertNotIn("  Wrong result:", said, "a rule's sentence alone: its parts are in the document, listed above")

    def test_a_yes_on_record_whose_worktree_is_gone_makes_nothing_without_the_owners_yes_given_now(self):
        # A real build, 2026-12-26: a yes kept for an older build of the slice, whose worktree was removed since, made a worktree and a branch
        # though `begin` was run without `--yes`.
        self.says("begin", "--yes")
        self.git("worktree", "remove", "--force", str(self.copy))
        self.git("branch", "-D", "build/slice-001")
        begun = (self.top / "data").rglob("begun.json")
        was = {path: path.read_bytes() for path in begun}
        said = self.says("begin", code=1)
        self.assertIn(f"and no worktree of this build is there ({self.copy.as_posix()}, branch build/slice-001): that yes is not used.", said)
        self.assertRegex(said.strip().splitlines()[-1], r"^No: nothing is made before the owner's yes\. Next: ask them once.*build\.py\" begin planning/slice-001 --yes$")
        self.assertFalse(self.copy.exists())
        self.assertEqual(self.git("branch", "--list", "build/slice-001"), "")
        self.assertEqual({path: path.read_bytes() for path in was}, was, "nor a record")
        self.assertEqual(self.says("begin", "--as", "again", code=1).count("Next: "), 1, "nor a build under another name")
        self.assertFalse(self.copy.with_name("slice-001-again").exists())

    def test_a_yes_stands_for_every_later_build_of_the_project_unless_one_asks_what_it_did_not_name(self):
        # The owner's word, 2026-12-30, after eleven real builds each begun with the same sentence: the yes is given once for the project.
        said = self.says("begin", code=1)
        self.assertIn("Their yes stands for every later build of this project too: one begins without asking, unless it installs with another command or starts "
                      "readers this one does not.", said)
        self.says("begin", "--yes")
        standing = build.allow.build_folder(self.top / "data", self.owner) / "standing-yes.json"
        agreed = json.loads(standing.read_text(encoding="utf-8"))["agreed"]
        self.assertEqual(len(agreed), 2, agreed)
        # A second slice of the same project, with the same plan: never begun, and begun without asking.
        shutil.copytree(self.owner / "planning" / "slice-001", self.owner / "planning" / "slice-002")
        self.commit("The plan of slice 2", "planning/slice-002")
        self.name = "slice-002"
        said = self.says("begin")
        self.assertIn("The owner's yes for every build of this project stands (given ", said)
        self.assertIn("this build asks nothing it did not name: it begins without asking.", said)
        second = self.top / f"project{build.machinery.BUILDS}" / "slice-002"
        self.assertIn(f"Yes. Work in: {second.as_posix()}  (branch build/slice-002)", said)
        self.assertTrue(second.is_dir())
        self.assertIsNotNone(build.allow.yes_kept(self.top / "data", self.owner / "planning" / "slice-002"), "its other commands then go unasked")
        # A third that installs with another command asks, and says what is new.
        shutil.copytree(self.owner / "planning" / "slice-001", self.owner / "planning" / "slice-003")
        self.commit("The plan of slice 3", "planning/slice-003")
        self.name = "slice-003"
        standing.write_text(json.dumps({**json.loads(standing.read_text(encoding="utf-8")), "agreed": [agreed[-1]]}), encoding="utf-8")
        said = self.says("begin", code=1)
        self.assertIn("A yes for this project's builds is on record (given ", said)
        self.assertIn(f"and this build asks what it did not name: {agreed[0]}.", said)
        self.assertFalse((self.top / f"project{build.machinery.BUILDS}" / "slice-003").exists())

    def test_begun_already_it_says_the_same_again_and_makes_nothing_new(self):
        self.says("begin", "--yes")
        head = self.git("rev-parse", "HEAD", where=self.copy)
        self.assertIn("Yes. Work in:", self.says("begin"))
        self.assertEqual(self.git("rev-parse", "HEAD", where=self.copy), head)

    def test_a_no_of_the_machine_stops_it_and_says_what_to_do_next(self):
        self.machine.missing.add("uv")
        said = self.says("begin", "--yes", code=1)
        self.assertIn("- no: the stack's install tool:", said)
        self.assertIn("No: the build does not begin until each line above says yes. Next: put right the first no", said)
        self.nothing_made()

    def test_what_is_set_up_outside_and_not_signed_in_is_said_and_does_not_keep_the_build_from_beginning(self):
        # A real build, 2026-12-25: on stand-ins, `begin` refused for a sign-in that its own line said no step of the build needs.
        looked = build.planned.looked
        row = ("set up outside: the cloud account", build.NO, "an account, on the owner's machine: yours to set up; `examplecli` is installed and `examplecli whoami` "
               "did not answer as signed in: signing in is yours, in your own terminal; needed first at the step that first puts the product there", "")
        with mock.patch.object(build.planned, "looked", lambda read, machine: [*looked(read, machine), row]):
            said = self.says("begin", "--yes")
        self.assertIn(f"- {build.UNSHOWN}: set up outside: the cloud account:", said)
        self.assertIn("This does not keep the build from beginning: it stops, and says so, only where it reaches a step that needs it", said)
        self.assertNotIn("No: the build does not begin", said)

    def test_a_second_build_of_a_slice_goes_by_its_own_name_beside_the_first(self):
        said = self.says("begin", "--yes", "--as", "second")
        second = self.copy.with_name("slice-001-second")
        self.assertIn(f"Yes. Work in: {second.as_posix()}  (branch build/slice-001-second)", said)
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=second), "build/slice-001-second")
        self.assertFalse(self.copy.exists())
        self.assertIn("Noted under", self.says("note", "chose", "a name", "the plan gives none"))
        self.assertTrue((second / "building" / "slice-001" / "notes.md").is_file(), "every later command finds the build by its name")
        self.assertEqual(self.says("begin", "--as", "Not A Name", code=2).strip(), "`Not A Name` is no name for a build: small letters, figures and dashes.")

    def test_a_command_run_inside_a_builds_worktree_is_of_that_build_and_from_the_project_the_last_begun_or_the_one_named(self):
        # A real build, 2026-12-24: run from the worktree the commands said the build had not begun, and from the project only the last build begun was reached.
        self.says("begin", "--yes")
        self.says("begin", "--yes", "--as", "second")
        second = self.copy.with_name("slice-001-second")

        def inside(tree, *words):
            said = io.StringIO()
            code = build.main([words[0], str(tree / "planning" / self.name), *words[1:]], said, self.machine.within(tree))
            self.assertEqual(code, 0, said.getvalue())
            return said.getvalue()

        said = inside(self.copy, "note", "chose", "a name", "the plan gives none")
        self.assertNotIn("begun last", said)
        self.assertTrue((self.copy / "building" / "slice-001" / "notes.md").is_file(), "inside the slice's own build, though another was begun after it")
        self.assertFalse((second / "building" / "slice-001" / "notes.md").exists())
        said = inside(second, "note", "saved", "a later thing", "not this slice's")
        self.assertIn("Noted under \"Saved for a later slice\" (1 there now): " + (second / "building" / "slice-001" / "notes.md").as_posix(), said)
        said = self.says("note", "chose", "another name", "the plan gives none")
        self.assertTrue(said.startswith("This is of the build begun last, `second` (branch build/slice-001-second). The slice has others (the one under the slice's own "
                                        "name): `--as NAME` after the command names one, and a command run inside a build's worktree is of that build.\n"), said)
        self.says("begin", "--yes", "--as", "third")
        said = self.says("note", "chose", "a third name", "the plan gives none", "--as", "second")
        self.assertNotIn("begun last", said)
        self.assertIn("(2 there now): " + (second / "building" / "slice-001" / "notes.md").as_posix(), said, "a build named is reached whichever was begun last")
        self.assertIn('build.py" check planning/slice-001 --as second\n', inside(second, "begin"), "and each command it prints names its build")
        self.assertRegex(self.says("check", "--as", "fourth", code=1), r"^Could not run: the build of slice-001 has not begun: there is no worktree on build/slice-001-fourth "
                                                                       r"\(a build of it is there, second, the one under the slice's own name, third: `--as NAME` after the command")
        self.assertEqual(self.says("check", "--as", code=2), build.__doc__ + "\n")

    def test_an_earlier_build_of_the_slice_is_never_built_over(self):
        self.git("worktree", "add", "-q", "-b", "build/slice-001", str(self.copy), "main")
        self.lay({"building/slice-001/register.json": json.dumps({"steps": {"1": {}}})}, self.copy)
        said = self.says("begin", "--yes", code=1)
        self.assertRegex(said.strip().splitlines()[-1], r"^No: .*/project-builds/slice-001 holds an earlier build of this slice, on build/slice-001\. Next: build the slice "
                                                        r"beside it under a name of its own, .*build\.py\" begin planning/slice-001 --as NAME --yes$")
        self.assertIn("Yes. Work in:", self.says("begin", "--as", "again", "--yes"))

    def kept_by_an_older_plugin(self):
        """The owner's yes as the steering script of an older plugin kept it: in the same place, in the same form."""
        folder = build.allow.build_folder(build.allow.data_folder(), self.owner / "planning" / self.name)
        folder.mkdir(parents=True, exist_ok=True)
        (folder / build.allow.YES).write_text(json.dumps({"slice": (self.owner / "planning" / self.name).resolve().as_posix(), "at": "2026-12-21T10:00:00Z",
                                                         "covers": ["every session of the build (step 0, the cut, each step, the end's readers and fixers)"],
                                                         "not covered": ["merging the pull request"], "holds": {"install": "uv sync --frozen", "machine": [], "browser": True}}),
                                              encoding="utf-8")

    def proof_left(self):
        """What the stack's proof of an older plugin (0.1.34 to 0.2.0) left before the plan's merge: the plan laid as one commit (`refs/kd/plan`), the
        build's branch made from it with step 0 committed on it and its register keeping `before the merge`, the yes it asked kept, and its drawing
        in the slice's folder; then the plan merged with that drawing, and the default branch moved on. The head of the proof's branch."""
        laid = self.git("commit-tree", "HEAD^{tree}", "-p", "HEAD", "-m", "The plan as it stood before its merge, laid for the stack's proof: in no pull request")
        self.git("update-ref", "refs/kd/plan", laid)
        self.git("worktree", "add", "-q", "-b", "build/slice-001", str(self.copy), laid)
        self.lay({"check.sh": "true\n"}, self.copy)
        self.git("add", "--", "check.sh", where=self.copy)
        self.git("commit", "-q", "-m", "Step 0", where=self.copy)
        self.lay({"building/slice-001/register.json": json.dumps({"before the merge": {"default": laid, "stack": "1", "at": "2026-12-21T10:00:00Z"},
                                                                   "step 0": {"how": "install, checks, tests"}})}, self.copy)
        self.kept_by_an_older_plugin()
        self.lay({"planning/slice-001/014_proven.md": "# The stack proven: Slice 1\n\n<!-- drawn from: 1; proven: yes -->\n\nThe stack was proven in the build's "
                                                     "worktree on 2026-12-21: install, checks, tests.\n\n- Once the plan is merged, the build goes on in that worktree.\n"})
        self.commit("The plan of slice 1, merged with the proof's drawing")
        return self.git("rev-parse", "build/slice-001")

    def test_what_an_earlier_proof_of_the_stack_left_is_never_built_over_and_the_build_goes_beside_it(self):
        # 2026-12-26: the stack's proof before the plan's pull request was taken out; its worktree is no longer put on the plan as merged and built in.
        head = self.proof_left()
        refused = (r"^No: .*/project-builds/slice-001 holds what an earlier proof of the stack left, on build/slice-001\. Next: build the slice beside it under a "
                   r"name of its own, .*build\.py\" begin planning/slice-001 --as NAME --yes$")
        for words in ((), ("--yes",)):
            said = self.says("begin", *words, code=1)
            self.assertRegex(said.strip().splitlines()[-1], refused)
            self.assertNotIn("Yes. Work in:", said)
        self.assertEqual(self.git("rev-parse", "build/slice-001"), head, "the proof's branch is left as it was")
        self.assertFalse((self.copy / "building" / "slice-001" / build.PARTS).exists())
        self.assertRegex(self.says("check", code=1), r"^Could not run: the build of slice-001 has not begun", "the yes kept for the proof begins nothing")
        (self.copy / "building" / "slice-001" / "register.json").unlink()
        self.assertRegex(self.says("begin", "--yes", code=1).strip().splitlines()[-1], refused, "found by the plan it was laid on, its register gone")
        said = self.says("begin", "--as", "again", "--yes")
        again = self.copy.with_name("slice-001-again")
        self.assertIn(f"Yes. Work in: {again.as_posix()}  (branch build/slice-001-again)", said)
        self.assertEqual(self.git("merge-base", "main", "build/slice-001-again"), self.git("rev-parse", "main"), "made from the plan as merged")
        self.assertFalse((again / "check.sh").exists(), "nothing of the proof's step 0: the build lays its own foundation")
        self.assertNotIn("014_proven.md", said, "the proof's drawing is no document of the plan to read")
        self.assertIn("Noted under", self.says("note", "chose", "a name", "the proof's worktree is left as it was"))

    def test_a_worktree_on_the_builds_branch_this_script_did_not_begin_is_taken_up_only_on_the_owners_yes_given_now(self):
        self.git("worktree", "add", "-q", "-b", "build/slice-001", str(self.copy), "main")
        self.kept_by_an_older_plugin()
        said = self.says("begin", code=1)
        self.assertIn(f"and no worktree of this build is there ({self.copy.as_posix()}, branch build/slice-001, made by none of this script's commands): "
                      "that yes is not used.", said)
        self.assertRegex(said.strip().splitlines()[-1], r"^No: nothing is made before the owner's yes\.")
        self.assertRegex(self.says("check", code=1), r"^Could not run: the build of slice-001 has not begun")
        self.assertIn(f"Yes. Work in: {self.copy.as_posix()}  (branch build/slice-001)", self.says("begin", "--yes"))
        self.assertIn("Yes. Work in:", self.says("begin"), "begun, it is picked up")

    def test_before_it_has_begun_no_other_command_runs_and_no_command_at_all_lists_them(self):
        for verb in ("check", "gates", "holds", "mutation", "screens", "ready", "read", "deliver"):
            self.assertRegex(self.says(verb, code=1), r"^Could not run: the build of slice-001 has not begun.*Next: .*build\.py\" begin planning/slice-001\n$")
        said = io.StringIO()
        self.assertEqual(build.main([], said), 0)
        for verb in build.VERBS:
            self.assertIn(f"build.py {verb} SLICE", said.getvalue())
        self.assertEqual(said.getvalue().count("Does: "), len(build.VERBS), "each with what it does, what it changes, how long it takes and what makes it say no")
        self.assertEqual([verb for verb, _more, _says in build.COMMANDS], list(build.VERBS[1:]))


class BeginOnThisMachine(Building):
    """Each check `begin` makes of this machine and the plan, as it says them: what is missing or at another version, each with the owner's own line."""
    PYTHON = {"name": "Runtime", "what": "Python", "version": "3.14", "check": "python3 --version", "install": "uv python install 3.14"}

    def needing(self, *needs):
        patched = mock.patch.object(build.planned.stack, "machine_needs", lambda sections: list(needs))
        patched.start()
        self.addCleanup(patched.stop)

    def test_all_in_order_every_check_holds(self):
        self.needing(self.PYTHON)
        self.machine.told.append(("python3 --version", (0, "Python 3.14.2")))
        said = self.says("begin", "--yes")
        for line in ("- yes: the plan:", "- yes: merged:", f"- yes: the worktree: the build's worktree can be made at {self.copy.as_posix()}, on the branch build/slice-001",
                     "- yes: Python 3.14: `python3 --version` says Python 3.14", "- yes: the stack's install tool: `uv` is on this machine; the install itself is run by "
                     "the builder in the worktree", "- yes: the session's command: `claude` is on this machine: the build's two readers are started with it",
                     "- yes: the code host's tool: installed and signed in", "- yes: the repository reached", "- yes: a pull request and an issue may be opened",
                     "To install or change on this machine, by you, in your own terminal: none."):
            self.assertIn(line, said)
        self.assertNotIn("step 0", said)

    def test_a_runtime_of_another_version_is_a_no_with_the_owners_one_line_and_nothing_is_installed(self):
        self.needing(self.PYTHON)
        self.machine.told.append(("python3 --version", (0, "Python 3.12.4")))
        said = self.says("begin", "--yes", code=1)
        self.assertIn("- no: Python 3.14: `python3 --version` said: Python 3.12.4. It is to be on this machine at the stack's version, installed by you", said)
        self.assertIn("To install or change on this machine, by you, in your own terminal: \n  uv python install 3.14", said)
        self.nothing_made()

    def test_a_stack_drawn_before_the_machine_was_named_says_its_runtime_is_proven_by_the_build(self):
        self.needing()
        said = self.says("begin", code=1)
        self.assertIn("- not shown: the runtime: the stack names nothing under `## The machine`, as one drawn before 0.1.37 does: what the machine must have is "
                      "proven by the build, where the install and the check are run", said)
        self.assertNotIn("step 0", said)

    def test_what_is_not_on_this_machine_is_each_a_no_with_the_owners_line(self):
        self.machine.missing |= {"uv", "claude"}
        self.machine.browsing = None
        self.machine.gh[("--version",)] = (127, "`gh` is not on this machine")
        with mock.patch.object(build.planned.platform, "system", lambda: "Darwin"):
            said = self.says("begin", "--yes", code=1)
        for line in ("- no: the stack's install tool: `uv`, which the stack's install runs, is not on this machine", "- no: the session's command: `claude`",
                     "- no: a browser: the slice has screens and no browser of Chrome's kind", "- no: the code host's tool: `gh` is not installed", "  brew install gh"):
            self.assertIn(line, said)
        self.nothing_made()

    def test_a_code_host_signed_out_an_account_that_may_not_push_or_a_repository_with_no_issues_is_a_no(self):
        self.machine.gh[("auth", "status")] = (1, "You are not logged in")
        self.assertIn("  gh auth login", self.says("begin", code=1))
        self.machine.gh[("auth", "status")] = (0, "Logged in to github.com")
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "viewerPermission": "READ"}))
        self.assertIn("may not push to someone/something (its permission there: READ)", self.says("begin", code=1))
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "hasIssuesEnabled": False}))
        self.assertIn("  gh repo edit someone/something --enable-issues", self.says("begin", code=1))

    def test_a_folder_already_where_the_worktree_goes_is_a_no(self):
        self.copy.mkdir(parents=True)
        self.assertIn("is there already and is no worktree of this build's: it is moved away by you", self.says("begin", "--yes", code=1))


class Notes(Building):
    def test_each_kind_is_kept_and_drawn_under_its_heading(self):
        records = self.begun()
        for kind, what, why in (("chose", "the region", "the plan names none"), ("disagreed", "the answers and the design on a wait", "the answer followed"),
                                ("looked-up", "what the provider returns on a refusal", "planning/slice-001/pages/refusal.html"), ("set-aside", "whether a seat may be given away", "refunds wait on it"),
                                ("saved", "a renewal by post", "no criterion of this slice asks it"), ("missed", "what counts as the same seat", ""),
                                ("in-the-way", "the check ran twice", "four minutes"), ("not-built", "C7", "it needs the provider's account")):
            self.says("note", kind, what, *([why] if why else []))
        page = (records / "notes.md").read_text(encoding="utf-8")
        for heading in build.KINDS.values():
            self.assertIn(f"\n## {heading}\n", page)
        self.assertIn("## Chosen where the plan was silent\n\n- the region: the plan names none\n", page)
        self.assertIn("## Core questions the plan should have answered\n\n- what counts as the same seat\n", page)
        self.assertIn("## Not built\n\n- C7: it needs the provider's account\n", page)
        self.assertEqual(len(build.notes_of(records)), 8)

    def test_a_kind_that_is_none_and_a_thing_not_built_without_its_why_are_not_kept(self):
        records = self.begun()
        self.assertIn("is no kind of note", self.says("note", "guessed", "something", code=2))
        self.assertIn("says why", self.says("note", "not-built", "C7", code=2))
        self.assertFalse((records / "notes.jsonl").exists())


class TheCheck(Building):
    def test_it_runs_the_stacks_check_on_a_clean_copy_of_the_head_and_says_it_passed(self):
        self.begun()
        head = self.built({"src/price.py": PRICE})
        self.lay({"src/unsaved.py": "x = 1\n"}, self.copy)
        said = self.says("check")
        self.assertIn("1 files of the worktree are in no commit (the first: src/unsaved.py)", said)
        self.assertIn(f"The check (`sh check.sh`) on a clean copy of {head[:7]}, with a bare environment: passed.", said)
        self.assertIn("uv sync --frozen (in the clean copy)", self.machine.asked)
        self.assertIn("sh check.sh (in the clean copy)", self.machine.asked)
        self.assertNotIn("Next:", said)

    def test_a_clean_copy_an_earlier_check_cut_off_left_is_taken_away_and_said(self):
        # After a real build, 2026-12-26: three checks cut off while they ran left their copies registered as worktrees of the project.
        self.begun()
        head = self.built({"src/price.py": PRICE})
        folder = pathlib.Path(tempfile.mkdtemp(prefix="kd-end-")).resolve()
        self.addCleanup(shutil.rmtree, folder, ignore_errors=True)
        self.git("worktree", "add", "-q", "--detach", str(folder / "copy"), head)
        (folder / build.machinery.MAKER).write_text("999999999\n", encoding="utf-8")      # a process no longer running
        said = self.says("check")
        self.assertIn(f"Taken away first, left by a run cut off before it could: 1 clean copy ({(folder / 'copy').as_posix()})", said)
        self.assertFalse(folder.exists())
        self.assertNotIn("kd-end-", self.git("worktree", "list"), "nor the copy the check made")

    def test_a_bare_environment_keeps_what_a_machine_needs_and_no_setting_given_by_hand(self):
        self.machine.environ = {"PATH": "/bin", "HOME": "/home/someone", "HTTPS_PROXY": "http://proxy:3128", "PAYMENT_KEY": "made-up", "TEXT_UNCHECKED": "1"}
        environ = build.bare(self.machine).environ
        self.assertEqual({name: environ.get(name) for name in ("PATH", "HOME", "HTTPS_PROXY")}, {"PATH": "/bin", "HOME": "/home/someone", "HTTPS_PROXY": "http://proxy:3128"})
        self.assertFalse({"PAYMENT_KEY", "TEXT_UNCHECKED"} & set(environ))
        self.assertIn("PAYMENT_KEY", self.machine.environ, "the machine itself is left as it was")

    def test_a_failing_check_prints_what_the_tool_said_and_the_gates_line_from_the_shared_page(self):
        self.begun()
        self.built({"src/price.py": PRICE})
        self.machine.in_clean["sh check.sh"] = (1, "src/price.py:1:1: C901 `price` is too complex (12 > 10)")
        said = self.says("check")
        self.assertIn("FAILED, ended with 1.", said)
        self.assertIn("C901 `price` is too complex", said)
        page = (build.SHARED / "how-we-write-code.md").read_text(encoding="utf-8")
        row = next(line for line in page.splitlines() if line.startswith("| A function too complex"))
        gate, to_do = [cell.strip() for cell in row.strip("|").split("|")]
        self.assertIn(f"- {gate}: {to_do}", said)
        self.assertIn("Do not cut it at arbitrary lines", said)
        self.assertRegex(said.strip().splitlines()[-1], r"^Next: mend the code in the worktree, commit, and .*build\.py\" check planning/slice-001$")

    def test_a_failing_check_says_its_end_keeps_the_whole_and_says_why_a_clean_copy_differs(self):
        # A real build, 2026-12-24: the check passed in the worktree and failed on the clean copy, and the builder read this script to learn how
        # the copy is made and ran the check by hand to see all it said.
        records = self.begun()
        head = self.built({"src/price.py": PRICE})
        long = "\n".join(f"step {number} went well" for number in range(1, 200)) + "\n\x1b[31mError: Cannot find module './made/table.json'\x1b[0m\nthe check ended with 1"
        self.machine.in_clean["sh check.sh"] = (1, long)
        said = self.says("check")
        self.assertIn("(the last 60 of 201 lines)\nstep 142 went well\n", said)
        self.assertNotIn("step 141 went well", said)
        self.assertIn("Error: Cannot find module './made/table.json'\nthe check ended with 1\n", said, "its colours taken out")
        kept = records / "check-failed.txt"
        self.assertIn(f"All it said: {kept.as_posix()}", said)
        whole = kept.read_text(encoding="utf-8")
        self.assertTrue(whole.startswith(f"`sh check.sh` on a clean copy of {head}, ended with 1\n") and "step 1 went well" in whole)
        self.assertIn(f"The clean copy holds what the commit {head[:7]} holds and nothing else, in a temporary folder (`git worktree add --detach`); "
                      "`uv sync --frozen` is run in it, then the check", said)
        for cause in ("a file the check needs that is in no commit or that git passes over (`git status --short --ignored`)",
                      "a step that relies on what an earlier step or an earlier run left", "a setting only this machine has"):
            self.assertIn(cause, said)
        self.machine.in_clean["uv sync --frozen"] = (1, "error: the lockfile needs to be updated")
        said = self.says("check")
        self.assertIn(f"The install (`uv sync --frozen`) FAILED on a clean copy of {head[:7]}, with a bare environment: it ended with 1.\nerror: the lockfile needs to be updated", said)

    def test_a_failure_no_gate_explains_points_to_the_page(self):
        self.begun()
        self.built({"src/price.py": PRICE})
        self.machine.in_clean["sh check.sh"] = (1, "AssertionError: 9 != 10")
        self.assertIn(f"What to do when a check says no: {(build.SHARED / 'how-we-write-code.md').as_posix()}", self.says("check"))

    def test_each_gate_of_the_shared_page_is_found_by_the_words_of_a_tool(self):
        said = {"A function too complex": "max-depth exceeded", "Duplicated code": "jscpd found 2 clones", "A dependency pointing the wrong way": "not allowed to import",
                "Unused code or dependency": "knip: unused export", "Types, lint": "error TS2322: Type", "A line no test runs, or a change no test notices": "coverage threshold not met"}
        for gate, words in said.items():
            self.assertIn(gate, [found for found, _to_do in build.gate_lines(words)], words)
        self.assertEqual(build.gate_lines("everything passed"), [])

    def test_it_names_what_may_have_changed_a_gate_since_the_first_commit_and_each_mark_that_silences_a_check(self):
        self.begun()
        self.built({"ruff.toml": "line-length = 100\n", "package.json": '{"scripts": {"check": "eslint . --max-warnings 0 && tsc"}}\n',
                    "pyproject.toml": "[project]\nname = \"x\"\n\n[tool.ruff]\nselect = [\"C901\"]\n", ".prettierignore": "dist/\n", "src/price.py": PRICE}, "The foundation")
        self.built({"ruff.toml": "line-length = 200\nextend-exclude = [\"src/old\"]\n", "package.json": '{"scripts": {"check": "eslint ."}}\n',
                    "pyproject.toml": "[project]\nname = \"y\"\n\n[tool.ruff]\nselect = []\n", ".eslintignore": "src/\n", ".prettierignore": "dist/\nsrc/made/\n",
                    "eslint.config.js": "export default []\n", "src/price.py": PRICE + "x = compute()  # noqa: F821\n",
                    "tests/test_price.py": "import unittest\n\n@unittest.skip('later')\nclass T(unittest.TestCase):\n    pass\n"})
        with mock.patch.object(build.planned, "command_of", lambda read, name: {"check": "npm run check", "install": ""}.get(name, "")):
            said = self.says("check")
        self.assertIn("Changed since the build's first commit, of what may be a gate (a tool's settings, an ignore list, a command the check runs): 6.", said)
        for line in ("- .eslintignore: the list of what a check passes over grew by 1 (the first: `src/`)",
                     "- .prettierignore: the list of what a check passes over grew by 1 (the first: `src/made/`)",
                     "- eslint.config.js: added after the first commit, read it",
                     "- package.json: 2 of the commands the check ran are gone or run with other words (the first: `eslint . --max-warnings 0`), read it",
                     "- pyproject.toml: a tool's settings changed (`[tool...]`), read it",
                     "- ruff.toml: changed, read it (1 of its new lines name an ignore, an off, a skip or a limit; the first: `extend-exclude = [\"src/old\"]`)"):
            self.assertIn(line, said)
        self.assertIn("Marks in the build's lines that silence a check or skip a test: 2.", said)
        self.assertIn("- src/price.py:5: x = compute()  # noqa: F821", said)
        self.assertIn("- tests/test_price.py:3: @unittest.skip('later')", said)
        self.assertIn("A gate is never passed by changing the gate", said)

    def test_scripts_added_or_given_other_names_with_the_check_running_what_it_ran_are_no_gate_changed(self):
        # A real build, 2026-12-24: the check's one line was cut into a script a tool, and every script's name was listed as a setting changed.
        before = {"check": "pnpm run types && pnpm run lint && jscpd src tests && pnpm test", "types": "tsc --noEmit", "lint": "eslint . --max-warnings 0", "test": "vitest run"}
        after = {"check": 'pnpm run "/^check:/" && pnpm run product', "check:types": "tsc --noEmit", "check:lint": "eslint . --max-warnings 0", "check:duplication": "jscpd src tests",
                 "product": "run-s product:*", "product:unit": "vitest run", "product:journeys": "playwright test", "start": "next start"}
        ran = build.check_commands(before, "pnpm run check")
        self.assertEqual(ran, {"tsc --noEmit", "eslint . --max-warnings 0", "jscpd src tests", "vitest run"})
        self.assertEqual(ran - build.check_commands(after, "pnpm run check"), set())
        self.assertNotIn("next start", build.check_commands(after, "pnpm run check"), "a script the check does not reach is not the check's")
        self.assertEqual(build.check_commands(before, "pnpm run check") - build.check_commands({**after, "check:lint": "eslint ."}, "pnpm run check"), {"eslint . --max-warnings 0"})
        self.assertEqual(build.check_commands(before, "sh check.sh"), ran, "where the check names no script, every script's commands are held")
        self.begun()
        self.built({"package.json": json.dumps({"scripts": before}), "src/price.py": PRICE}, "The foundation")
        self.built({"package.json": json.dumps({"scripts": after})})
        with mock.patch.object(build.planned, "command_of", lambda read, name: {"check": "pnpm run check", "install": ""}.get(name, "")):
            self.assertIn("a command the check runs): 0.", self.says("check"))

    def test_a_first_commit_alone_changes_no_setting(self):
        self.begun()
        self.built({"ruff.toml": "line-length = 100\n"})
        self.assertIn("a command the check runs): 0.", self.says("check"))


class Gates(Building):
    """`gates`: each gate of the check seen to fail on a planted fault. The check is stood in for: it fails on the kinds in the machine's `bites`."""

    def test_each_fault_is_planted_alone_in_a_clean_copy_and_a_gate_that_cannot_fail_is_said(self):
        # A real build, 2026-12-25: the duplication tool was told to end with 0 whatever it found, since the foundation, and nobody saw it.
        records = self.begun()
        head = self.built({"src/price.py": PRICE, "tests/test_price.py": A_TEST})
        self.machine.bites -= {"duplicate"}
        said = self.says("gates")
        self.assertIn(f"4 faults planted in a clean copy of {head[:7]} (Python), one at a time, and the check (`sh check.sh`) run on each, and first with each fault "
                      "taken out. It takes about 5 checks.", said)
        self.assertIn("- types (a text given where a number is declared): caught by `sh check.sh`\n", said)
        self.assertIn("- lint (an import nothing uses): caught by `sh check.sh`\n", said)
        self.assertIn("- duplicate (one block of some 40 lines written twice): NOT CAUGHT: the check passes with it in the code. A gate that cannot fail holds nothing: the "
                      "duplication tool is run by the check over the product's code and fails on a copy", said)
        self.assertIn("- no-test (code no test runs, as much again as the product has, in files the tests load): not proved: the project sets no limit on coverage that this script can see", said)
        self.assertIn("- test (a test that fails): caught by `sh check.sh`\n", said)
        self.assertRegex(said.strip().splitlines()[-1], r'^Next: mend the check\'s settings so that each fails \(duplicate\), commit, and .*build\.py" gates planning/slice-001; or, '
                         r'where the project means to have no such gate, say so with its reason: .*build\.py" note planning/slice-001 chose "gate duplicate: WHAT" "WHY"$')
        kept = json.loads((records / "gates.json").read_text(encoding="utf-8"))
        self.assertEqual((kept["commit"], kept["language"]), (head, "Python"))
        self.assertEqual({kind: each["caught"] for kind, each in kept["found"].items()}, {"types": True, "lint": True, "duplicate": False, "no-test": None, "test": True})
        self.assertEqual(sum("with a planted fault" in each for each in self.machine.asked), 4, "the check is run once a fault")
        self.assertEqual([path.name for path in self.copy.rglob("*kd*gate*")], [], "nothing is planted in the worktree")
        self.assertEqual(self.git("status", "--porcelain", where=self.copy), "")

    def found_by(self, check, files):
        """What `gates` says where the check is the made-up `check(planted, uses)`: {a planted file: its text} and the text of the test that loads them."""
        self.begun()
        self.built(files)

        def says(command, at):
            planted = {path.relative_to(at).as_posix(): path.read_text(encoding="utf-8") for path in pathlib.Path(at).rglob("*kd-gate*") if path.is_file()}
            return check(planted, "".join(text for path, text in planted.items() if "kd-gate-uses" in path))
        with mock.patch.object(self.machine, "check_says", says), mock.patch.object(self.machine, "planted", lambda at: {"any": 1} if any(pathlib.Path(at).rglob("*kd-gate*")) else {}):
            return self.says("gates")

    @staticmethod
    def unused_then_copies(planted, uses):
        """A check of types, then of files nothing loads, then a duplication tool that prints what it finds and ends with 0, then the tests."""
        if any("'kd-gate'" in text for text in planted.values()):
            return 2, "src/kd-gate-types.ts(1,14): error TS2322: Type 'string' is not assignable to type 'number'."
        unused = sorted(path for path in planted if not re.search(r"kd-gate-(uses|fails)", path) and pathlib.PurePosixPath(path).stem not in uses)
        copies = ("Clone found (typescript): src/kd-gate-duplicate-a.ts [2:1 - 38:2] and src/kd-gate-duplicate-b.ts [2:1 - 38:2]\nFound 1 clones."
                  if "seat1" in planted.get("src/kd-gate-duplicate-b.ts", "") else "Found 0 clones.")
        if unused:
            return 1, f"Unused files ({len(unused)})\n" + "\n".join(unused) + "\n" + copies
        if any("toBe(2)" in text for text in planted.values()):
            return 1, " FAIL  tests/kd-gate-fails.test.ts > kd-gate-fails\nAssertionError: expected 1 to be 2"
        return 0, copies

    def test_a_fault_is_caught_only_where_its_own_gate_is_what_fails_the_check(self):
        # A real build, 2026-12-26: the duplication tool printed the copy and ended with 0; the tool that finds unused files failed on the copy's
        # two planted files, and the copy was said to be caught.
        said = self.found_by(self.unused_then_copies, {"src/price.ts": "export const price = (seats: number): number => seats * 10\n",
                                                       "tests/price.test.ts": "import { expect, test } from 'vitest'\nimport { price } from '../src/price'\n\n"
                                                                              "test('renew-and-pay / 1', () => {\n  expect(price(1)).toBe(10)\n})\n"})
        self.assertIn("- duplicate (one block of some 40 lines written twice): NOT CAUGHT: the check passes with it in the code.", said)
        self.assertIn("- types (a text given where a number is declared): caught by `sh check.sh`\n", said)
        self.assertIn("- unused (a file and a name nothing uses): caught by `sh check.sh`\n", said)
        self.assertIn("- test (a test that fails): caught by `sh check.sh`\n", said)

    def test_where_the_planted_code_cannot_be_loaded_a_check_that_fails_on_it_without_the_fault_proves_nothing(self):
        # The tests reach the product by an alias this script does not follow: the planted files are loaded by nothing, and fail the unused gate.
        said = self.found_by(self.unused_then_copies, {"src/price.ts": "export const price = (seats: number): number => seats * 10\n",
                                                       "tests/price.test.ts": "import { expect, test } from 'vitest'\nimport { price } from '@/price'\n\n"
                                                                              "test('renew-and-pay / 1', () => {\n  expect(price(1)).toBe(10)\n})\n"})
        self.assertIn("- duplicate (one block of some 40 lines written twice): not proved: `sh check.sh` fails as much with the fault taken out (the same code planted "
                      "without it; it said: src/kd-gate-duplicate-a.ts): another gate is what fails, and this one is seen by hand, once\n", said)
        self.assertIn("- unused (a file and a name nothing uses): not proved: `sh check.sh` fails as much with the fault taken out", said)
        self.assertIn("- types (a text given where a number is declared): caught by `sh check.sh`\n", said, "the check failed on the type before it reached the unused files")

    def test_a_script_of_the_check_that_fails_on_one_fault_and_prints_another_is_credited_with_its_own_alone(self):
        # One script runs the duplication tool, which ends with 0, and then the linter: with every fault planted at once it fails, and names both.
        self.begun()
        scripts = {"check": 'pnpm run "/^check:/"', "check:types": "tsc --noEmit", "check:static": "jscpd src --exit-code=0; eslint .", "check:unit": "vitest run"}
        self.built({"package.json": json.dumps({"scripts": scripts}), "src/price.ts": "export const price = (seats: number): number => seats * 10\n",
                    "tests/price.test.ts": "import { expect, test } from 'vitest'\nimport { price } from '../src/price'\n\ntest('renew-and-pay / 1', () => {\n  expect(price(1)).toBe(10)\n})\n"})
        self.machine.scripts = {"check:types": ("types",), "check:static": ("lint",), "check:unit": ("fails",)}
        check_says = self.machine.check_says

        def says(command, at):
            code, said = check_says(command, at)
            copy = pathlib.Path(at) / "src/kd-gate-duplicate-b.ts"
            twice = command.endswith("check:static") and copy.exists() and "seat1" in copy.read_text(encoding="utf-8")
            return code, said + ("\nClone found (typescript): src/kd-gate-duplicate-a.ts and src/kd-gate-duplicate-b.ts" if twice else "")
        command_of = build.planned.command_of
        with mock.patch.object(build.planned, "command_of", lambda read, name: {"check": "pnpm run check", "install": ""}.get(name, command_of(read, name))), \
                mock.patch.object(self.machine, "check_says", says):
            said = self.says("gates")
        self.assertIn("- lint (a `debugger` left in the code): caught by `pnpm run check:static`\n", said)
        self.assertIn("- duplicate (one block of some 40 lines written twice): NOT CAUGHT", said)

    def test_the_planted_code_is_loaded_by_a_planted_test_as_the_projects_tests_load_the_product_and_each_fault_differs_from_its_control_by_itself(self):
        self.begun()
        self.built({"src/playhouse/price.py": PRICE, "tests/test_price.py": "import unittest\nfrom playhouse.price import price\n\n\nclass Price(unittest.TestCase):\n"
                                                                          "    def test_it(self):\n        self.assertEqual(price(1), 10)\n",
                    "pyproject.toml": "[tool.coverage.report]\nfail_under = 100\n"})
        tongue, faults = build.plants(self.read(), self.machine.within(self.copy))
        kinds = {fault["kind"]: fault for fault in faults}
        self.assertEqual(sorted(kinds["duplicate"]["files"]), ["src/playhouse/kd_gate_duplicate_a.py", "src/playhouse/kd_gate_duplicate_b.py"], "beside the file the tests load")
        lines = lambda parts: {line for part in parts for text in [*part["files"].values(), (part["onto"] or ("", ""))[1]] for line in text.splitlines()}      # noqa: E731
        for kind, fault in kinds.items():
            others = [(each, False) for each in faults if each is not fault]
            self.assertTrue(lines(build.laid([(fault, True), *others])) ^ lines(build.laid([(fault, False), *others])), f"{kind} differs from its control")
        written = lambda itself: {path: text for part in build.laid([(fault, itself) for fault in faults if fault["kind"] != "test"]) for path, text in part["files"].items()}      # noqa: E731
        uses = written(True)["tests/test_kd_gate_uses.py"]
        self.assertIn("from playhouse.kd_gate_duplicate_a import kd_gate_duplicate_a\n", uses)
        self.assertNotIn("unused", uses, "a file nothing loads stays so")
        # The code no test runs is in a file of its own beside the file the tests load, loaded by a planted test of its own.
        self.assertIn("def kd_gate_no_test_0(seats):", written(True)["src/playhouse/kd_gate_no_test_1.py"])
        apart = written(True)["tests/test_kd_gate_uses_2.py"]
        self.assertIn("from playhouse.kd_gate_no_test_1 import kd_gate_no_test_0\n", apart)
        self.assertNotIn("kd_gate_no_test_0(", apart, "code no test runs is named and not run")
        self.assertIn("kd_gate_no_test_0(0) + kd_gate_no_test_0(1000000)", written(False)["tests/test_kd_gate_uses_2.py"])
        for text in (uses, apart, written(True)["src/playhouse/kd_gate_no_test_1.py"]):
            compile(text, "planted", "exec")

    def test_what_is_planted_stays_under_a_linters_limits_on_length_and_is_loaded_by_a_test_the_tool_runs_from_the_products_own_folder(self):
        # Three real projects, 28 to 31 December 2026, nine builds: no gate was proved. The code no test runs was put whole at the end of one
        # file (thousands of lines) and asked of in one test (thousands of asserts): the linter's limits on the length of a file and of a
        # function failed with the fault taken out too. In one project the planted test took the name of a helper beside the tests, and was
        # never run; in another the faults were planted among the scripts, the first folder a test loads from, and not in the product's code.
        self.begun()
        rule = "".join(f"export function price{number}(seats: number): number {{\n  return seats * {number}\n}}\n" for number in range(1, 60))
        loads = "import { expect, test } from 'vitest'\nimport { %s } from '%s'\n\ntest('it', () => {\n  expect(1).toBe(1)\n})\n"
        self.built({"src/price.ts": rule, "src/seats.ts": rule.replace("price", "seat"), "src/rows.ts": rule.replace("price", "row"), "scripts/addresses.ts": "export const address = 'x'\n",
                    "tests/unit/a-helper.ts": loads % ("price1", "../../src/price.ts"), "tests/unit/addresses.test.ts": loads % ("address", "../../scripts/addresses.ts"),
                    "tests/unit/seats.test.ts": loads % ("seat1", "../../src/seats.ts"), "package.json": json.dumps({"scripts": {"test": "vitest run --coverage.thresholds.lines=90"}})})
        _tongue, faults = build.plants(self.read(), self.machine.within(self.copy))
        kinds = {fault["kind"]: fault for fault in faults}
        self.assertEqual(list(kinds["lint"]["files"]), ["src/kd-gate-lint.ts"], "in the folder most of the product is in, not among the scripts")
        for itself in (True, False):
            written = {path: text for part in build.laid([(fault, itself) for fault in faults]) for path, text in part["files"].items()}
            self.assertFalse([part for part in build.laid([(fault, itself) for fault in faults]) if part["onto"]], "nothing is put at the end of a file of the product")
            tests = [path for path in written if "kd-gate-uses" in path]
            self.assertTrue(tests and all(re.fullmatch(r"tests/unit/kd-gate-uses(-\d+)?\.test\.ts", path) for path in tests), tests)
            self.assertGreater(len([path for path in written if "kd-gate-no-test" in path]), 5)
            for path, text in written.items():
                self.assertLessEqual(len(text.splitlines()), 200, f"{path} is a short file")
                for function in re.split(r"(?m)^(?=export function|test\()", text) if re.search(r"uses|no-test", path) else ():
                    self.assertLessEqual(len(function.splitlines()) if function.startswith(("export function", "test(")) else 0, 15, f"{path} holds short functions")
        self.assertIn("test('kd-gate-uses: the planted code is loaded (2)', () => {", written["tests/unit/kd-gate-uses-2.test.ts"], "ten asserts a test, each test named apart")

    def test_what_is_planted_is_written_as_the_products_own_code_is_so_that_a_format_check_passes_on_the_controls(self):
        # Four real builds, 2026-12-28 and 29: the project's formatter asked for semicolons, the planted files had none, the check failed as much
        # with every fault taken out, and every kind of gate was left "not proved".
        def formatted_then_types(planted, _uses):
            for path, text in sorted(planted.items()):
                for line in text.splitlines():
                    if line.strip() and not line.rstrip().endswith((";", "{", ",")) and line.strip() != "}" or "'" in line or re.match(r"^(  )*\S", line) and line.startswith(" "):
                        return 1, f"check:format: {path} format\nFormatter would have printed the following content:\n{line}"
            if any('"kd-gate"' in text for text in planted.values()):
                return 2, "src/kd-gate-types.ts(1,14): error TS2322: Type 'string' is not assignable to type 'number'."
            return 0, ""
        said = self.found_by(formatted_then_types, {"src/price.ts": 'import { rate } from "./rate";\n\nexport function price(seats: number): number {\n\tif (seats > 9) {\n\t\treturn seats * rate;\n\t}\n'
                                                                    '\treturn seats * 10;\n}\n', "src/rate.ts": "export const rate = 9;\n",
                                                    "tests/price.test.ts": 'import { expect, test } from "vitest";\nimport { price } from "../src/price";\n\n'
                                                                           'test("a seat costs 10", () => {\n\texpect(price(1)).toBe(10);\n});\n'})
        self.assertIn("- types (a text given where a number is declared): caught by `sh check.sh`\n", said)
        self.assertNotIn("fails as much with the fault taken out", said)
        self.assertEqual(build.styled("export function a(): number {\n  let total = 0\n  if (total === 1) {\n    debugger\n  }\n  return [total].length\n}\n"
                                      "test('it', () => {\n  expect(a()).toBe(0)\n})\n", {"semicolons": False, "quote": "'", "indent": "  "}),
                         "export function a(): number {\n  let total = 0\n  if (total === 1) {\n    debugger\n  }\n  return [total].length\n}\ntest('it', () => {\n  expect(a()).toBe(0)\n})\n",
                         "a product written as the planted code is leaves it as it was")
        semicolons = {"semicolons": True, "quote": '"', "indent": "\t"}
        self.assertEqual(build.styled("export const a = {\n  seat1: 4,\n}\nexport function b() {\n  if (a) {\n    return 'b'\n  }\n}\n", semicolons),
                         'export const a = {\n\tseat1: 4,\n};\nexport function b() {\n\tif (a) {\n\t\treturn "b";\n\t}\n}\n', "a value's closing brace ends a statement")
        # The same builds: the planted copy was a function of twelve branches, which the linter's limit on complexity failed with the copy taken
        # out; and the planted test was not awaited where every test of the project is, which the linter's rule on promises failed.
        tongue, faults = build.plants(self.read(), self.machine.within(self.copy))
        copy = next(fault for fault in faults if fault["kind"] == "duplicate")
        self.assertNotRegex("".join([*copy["files"].values(), *copy["control"]["files"].values()]), r"\bif\b|function", "a copy holds no branch and no function")
        self.assertEqual(len(next(iter(copy["files"].values())).splitlines()), 38)
        awaited = "import assert from 'node:assert/strict';\nimport { test } from 'node:test';\n\nawait test('a', () => {\n  assert.equal(1, 1);\n});\n"
        self.assertIn("\nawait test('kd-gate-fails: ", build.test_template(awaited, "ts"))
        self.assertIn("\ntest('kd-gate-fails: ", build.test_template(awaited.replace("await test", "test"), "ts"))

    def test_a_check_that_fails_for_another_reason_does_not_prove_a_gate(self):
        records = self.begun()
        self.built({"src/price.py": PRICE, "tests/test_price.py": A_TEST})
        self.machine.told.append(("sh check.sh", (1, "prettier: 3 files are not formatted")))
        self.machine.bites = set()
        with mock.patch.object(self.machine, "planted", return_value={}):       # the made-up check sees no fault, and fails all the same
            said = self.says("gates")
        self.assertIn("- lint (an import nothing uses): not proved: the check failed with it, in words that name no fault of this kind (it ended: prettier: 3 files are "
                      "not formatted): seen by hand, once", said)
        self.assertEqual(build.gates_open(json.loads((records / "gates.json").read_text(encoding="utf-8")), []), [], "what is not proved either way holds nothing")

    def test_the_scripts_of_a_package_json_are_each_run_by_themselves_with_every_fault_planted_at_once(self):
        records = self.begun()
        scripts = {"check": 'pnpm run "/^check:/" && pnpm run product', "check:types": "tsc --noEmit", "check:lint": "eslint . --no-inline-config", "check:unused": "knip",
                   "check:duplication": "jscpd src --exit-code=0", "check:unit": "vitest run --coverage", "check:secrets": "gitleaks dir .", "product": "pnpm run journeys",
                   "journeys": "playwright test", "format": "prettier --write ."}
        head = self.built({"package.json": json.dumps({"scripts": scripts}), "src/price.ts": "export const price = (seats: number): number => seats * 10\n",
                           "src/seats.tsx": "export const seats = 4\n", "vitest.config.ts": "export default { test: { coverage: { thresholds: { lines: 100 } } } }\n",
                           "tests/price.test.ts": "import { expect, test } from 'vitest'\nimport { price } from '../src/price'\n\ntest('renew-and-pay / 1', () => {\n  expect(price(1)).toBe(10)\n})\n",
                           "tests/journeys/renew.spec.ts": "import { test } from '@playwright/test'\n\ntest('renews', async () => {})\n"})
        self.assertEqual(build.check_scripts(scripts, "pnpm run check"),
                         ["check:types", "check:lint", "check:unused", "check:duplication", "check:unit", "check:secrets", "journeys"], "in the check's own order, each that runs a tool")
        self.assertEqual(build.check_scripts({"check": "pnpm run lint && pnpm run product", "lint": "eslint .", "product": "next build && pnpm run journeys", "journeys": "playwright test"},
                                             "pnpm run check"), ["lint", "product"], "a script that runs a tool and other scripts is run whole, in its own order")
        self.machine.scripts = {"check:types": ("types",), "check:lint": ("lint",), "check:unused": ("unused",), "check:duplication": ("duplicate",),
                                "check:unit": ("fails", "no-test"), "check:secrets": (), "journeys": ()}
        self.machine.bites -= {"duplicate"}       # the tool finds the copy, says so, and ends with 0
        command_of = build.planned.command_of
        with mock.patch.object(build.planned, "command_of", lambda read, name: {"check": "pnpm run check", "install": ""}.get(name, command_of(read, name))):
            said = self.says("gates")
        self.assertIn(f"6 faults planted in a clean copy of {head[:7]} (TypeScript), and each of the check's 7 scripts run by itself (`pnpm run NAME`), and first with each "
                      "fault taken out. It takes about three checks.", said)
        self.assertIn("- types (a text given where a number is declared): caught by `pnpm run check:types`\n", said)
        self.assertIn("- lint (a `debugger` left in the code): caught by `pnpm run check:lint`\n", said)
        self.assertIn("- unused (a file and a name nothing uses): caught by `pnpm run check:unused`\n", said, "though that tool names every planted file, it proves its own kind only")
        self.assertIn("- duplicate (one block of some 40 lines written twice): NOT CAUGHT: no script of the check fails on it in words that name it.", said, "the tool found the copy and ended with 0")
        self.assertIn("- no-test (code no test runs, as much again as the product has, in files the tests load): caught by `pnpm run check:unit`\n", said)
        self.assertIn("- test (a test that fails): caught by `pnpm run check:unit`\n", said, "and not by the tool that lists the test's file as unused")
        self.assertIn("Scripts of the check no planted fault made fail: check:duplication, check:secrets, journeys.", said)
        ran = [each.split(" (")[0] for each in self.machine.asked if "with a planted fault" in each]
        self.assertEqual(ran, [f"pnpm run {name}" for name in ("check:types", "check:lint", "check:unused", "check:duplication", "check:unit", "check:secrets", "journeys",
                                                                "check:types", "check:lint", "check:unused", "check:duplication", "check:unit")],
                         "every script once with the faults, then again with the failing test alone, as far as the script that fails on it")
        kept = json.loads((records / "gates.json").read_text(encoding="utf-8"))["found"]
        self.assertEqual((kept["no-test"]["by"], kept["duplicate"]["caught"]), ("pnpm run check:unit", False))

    def test_a_limit_on_coverage_in_the_test_commands_own_words_is_a_gate_and_the_planted_code_is_enough_to_fall_under_it(self):
        # A real build, 2026-12-26: a limit of 80% stood in the test command (`--test-coverage-lines=80`), was not seen, and six planted lines
        # would not have brought a product of 1,600 lines under it.
        self.begun()
        product = "".join(f"export const price{number} = (seats: number): number => seats * {number}\n" for number in range(90))
        self.built({"package.json": json.dumps({"scripts": {"check": 'pnpm run "/^check:/"', "check:types": "tsc --noEmit", "check:unit": "node --test --experimental-test-coverage --test-coverage-lines=80"}}),
                    "src/price.ts": product, "tests/price.test.ts": "import test from 'node:test'\nimport { price1 } from '../src/price.ts'\n\ntest('renew-and-pay / 1', () => {\n  price1(1)\n})\n"})
        self.machine.scripts = {"check:types": ("types",), "check:unit": ("fails", "no-test")}
        command_of, plants, seen = build.planned.command_of, build.plants, []
        with mock.patch.object(build.planned, "command_of", lambda read, name: {"check": "pnpm run check", "install": ""}.get(name, command_of(read, name))), \
                mock.patch.object(build, "plants", lambda read, build_: seen.append(plants(read, build_)) or seen[-1]):
            said = self.says("gates")
        self.assertIn("- no-test (code no test runs, as much again as the product has, in files the tests load): caught by `pnpm run check:unit`\n", said, "the limit is seen")
        files = next(each for each in seen[0][1] if each["kind"] == "no-test")["files"]
        self.assertEqual(sorted(files), ["src/kd-gate-no-test-1.ts", "src/kd-gate-no-test-2.ts"], "beside the file the tests load")
        text = "".join(files.values())
        self.assertGreaterEqual(sum(1 for line in text.splitlines() if re.match(r"\s+return ", line)), 90 * 2 // 3, "lines no test runs, about as many as the product's own")
        self.assertEqual(len(set(re.findall(r"function (kdGateNoTest\d+)\(", text))), 30, "in small functions, each with a name of its own")

    def test_a_note_names_a_gate_by_its_kind_or_by_the_word_a_person_would_use(self):
        kept = {"found": {"duplicate": {"caught": False}, "no-test": {"caught": False}, "lint": {"caught": False}}}
        note = lambda what: {"kind": "chose", "what": what, "why": "the plan's stack"}      # noqa: E731
        self.assertEqual(build.gates_open(kept, []), ["duplicate", "no-test", "lint"])
        self.assertEqual(build.gates_open(kept, [note("gate duplication: a figure, not a gate")]), ["no-test", "lint"])
        self.assertEqual(build.gates_open(kept, [note("gate duplicate: a figure"), note("gate coverage: a figure"), note("Gate lint: added later")]), [])
        self.assertEqual(build.gates_open(kept, [note("the gate of duplication is a figure"), {"kind": "saved", "what": "gate lint: later", "why": ""}]), ["duplicate", "no-test", "lint"],
                         "said at the start of a note of what was chosen, and nowhere else")

    def test_a_failing_test_is_proved_only_by_a_tool_that_ran_it_and_never_by_one_that_read_its_file(self):
        # A real build, 2026-12-25: the formatter failed on the planted test's file, showed its lines, and was taken for the proof.
        fault = {"names": r"kd[-_]?gate[-_]?fails", "says": build.RAN_AND_FAILED}
        formatter = ("test/unit/kd-gate-fails.test.ts format\n  ✖ Formatter would have printed the following content:\n    3 │ test('kd-gate-fails: a failing test turns the "
                     "check red', () => {\n    4 │ - assert.equal(1, 2)\n    4 │ + assert.equal(1, 2);\nerror: Some errors were emitted while running checks.\nELIFECYCLE Command failed.")
        self.assertFalse(build.shown_by(fault, 1, formatter))
        self.assertFalse(build.shown_by(fault, 1, "test/unit/kd-gate-fails.test.ts\n  1:1  error  Unexpected use of assert  no-restricted-syntax"))
        for ran in ("✖ kd-gate-fails: a failing test turns the check red (0.5ms)\n  AssertionError [ERR_ASSERTION]: Expected values to be strictly equal:\n\n1 !== 2",
                    " FAIL  tests/kd-gate-fails.test.ts > kd-gate-fails: a failing test turns the check red\nAssertionError: expected 1 to be 2",
                    "● kd-gate-fails: a failing test turns the check red\n    Expected: 2\n    Received: 1", "not ok 1 - kd-gate-fails: a failing test turns the check red",
                    "FAIL: test_kd_gate_fails (test_kd_gate_fails.KdGateFails)\nAssertionError: 1 != 2\nFAILED (failures=1)",
                    "tests/test_kd_gate_fails.py F\n>       assert 1 == 2\nE       assert 1 == 2\n1 failed in 0.01s"):
            self.assertTrue(build.shown_by(fault, 1, ran), ran)

    def test_a_language_it_plants_nothing_in_is_said_and_holds_nothing(self):
        records = self.begun()
        self.built({"src/price.go": "package price\n"})
        for path in [each for each in build.planned.files(self.machine.within(self.copy)) if each.endswith(".py")]:
            (self.copy / path).unlink()
        said = self.says("gates")
        self.assertIn("Not proved for this language: the faults this script plants are written in TypeScript, JavaScript and Python.", said)
        self.assertEqual(build.gates_open(json.loads((records / "gates.json").read_text(encoding="utf-8")), []), [])

    def test_a_failing_test_is_written_for_the_tool_the_tests_are_written_for_and_never_as_a_journey(self):
        self.assertIn("from 'vitest'", build.test_template("import { test } from 'vitest'", "ts"))
        self.assertIn("node:assert/strict", build.test_template("import test from 'node:test'", "js"))
        self.assertTrue(build.test_template("test('a', () => { expect(1).toBe(1) })", "ts").startswith("test('kd-gate-fails"))
        self.assertEqual(build.test_template("import { test } from '@playwright/test'\ntest('a', () => { expect(1) })", "ts"), "")
        self.assertIn("unittest.TestCase", build.test_template(A_TEST, "py"))
        self.assertEqual(build.test_template("def test_price():\n    assert True\n", "py"), "def test_kd_gate_fails():\n    assert 1 == 2\n")


class Holds(Building):
    def test_a_criterion_is_held_by_the_test_that_names_it_and_a_part_by_the_files_written_beside_it(self):
        records = self.begun()
        self.built({"src/renewal.py": PRICE, "tests/test_renewal.py": A_TEST.replace("# renew-and-pay / 1", "# renew-and-pay/1 and A931"),
                    "tests/test_other.py": "# renew-and-pay / 12 and A9310 are other things\n"})
        (records / "parts.md").write_text("- C1 (Renewal): src/renewal.py, src/not-there.py\n- C2 (Refund): \n", encoding="utf-8")
        self.says("note", "not-built", "C7", "it needs the provider's account")
        self.says("note", "not-built", "renew-and-pay / 2: the second card", "no card is held yet")
        said = self.says("holds")
        self.assertIn("- renew-and-pay / 1: tests/test_renewal.py; built in C1 (src/renewal.py)", said)
        # An audit, 2026-12-31: a message of an earlier slice's page was no longer reached after a later slice rewrote the page, and no test read it.
        self.assertIn("The states of the slice's screens: ", said)
        self.assertIn("- S3: NO TEST READS ITS WORDS (\"", said)
        self.assertIn("A state is held by a test that makes its own cause happen (its `Enters by:`) and reads its words on the page, written in the test as the "
                      "screen says them and not taken from the product's code", said)
        words = build.state_words(self.read())
        self.built({"tests/test_refused.py": f"# {words['S3'][0]}\n"})
        self.says("note", "chose", "S4: the unknown payment is shown by the provider's own page", "the plan hands it over")
        again = self.says("holds")
        self.assertIn("- S3: tests/test_refused.py\n", again)
        self.assertIn("- S4: noted\n", again)
        self.assertIn("- renew-and-pay / A931.1: tests/test_renewal.py; built in", said, "an answer's one criterion goes by the answer's name too")
        self.assertIn("- renew-and-pay / 2: noted as not built; built in", said)
        self.assertIn("- refund-a-renewal / 1: NO TEST NAMES IT; built in C2 (no file written beside it yet)", said)
        self.assertIn("- C1 (Renewal): src/renewal.py\n", said)
        self.assertIn("- C2 (Refund): NO CODE IS WRITTEN BESIDE IT", said)
        self.assertIn("- C7 (Subscriber and office pages): noted as not built", said)
        self.assertRegex(said, r"Held: 3\. Noted as not built: 2\. With neither: 20 \(refund-a-renewal / 1, ")
        self.assertIn('build.py" note planning/slice-001 not-built NAME WHY', said)

    def test_an_answer_that_carries_several_criteria_has_each_listed_apart_and_none_held_by_the_answers_name(self):
        # The plan's rows are one an answer: on two real plans the criteria came out short by one and by ten (2026-12-23).
        self.begun()
        rows = [{"name": "sign-in / 1", "from": "the slice", "homes": ["C1"]}, {"name": "A2", "from": "answer A2: A return", "homes": ["C1"]},
                {"name": "A5", "from": "answer A5: A refusal", "homes": ["C2"]}, {"name": "A9", "from": "answer A9: Built as written", "homes": ["C2"]}]
        drawn = ["- **sign-in / A2.1**: Given one browser, when it returns, then it is signed in.", "- **sign-in / A2.2**: Given another browser, when it returns, then it is not.",
                 "- **security / A5.3**: Given a wrong name, when it is tried, then the refusal does not say so."]
        self.built({"tests/test_in.py": "# A2 and A2.2\n# A5\n" + A_TEST})
        with mock.patch.object(build.planned, "rows", lambda read: (rows, [])), mock.patch.object(build.planned.plan_, "criteria", lambda read: ([], drawn)):
            found = build.criteria(self.read())
            said = self.says("holds")
        self.assertEqual([each["name"] for each in found], ["sign-in / 1", "sign-in / A2.1", "sign-in / A2.2", "security / A5.3", "A9"])
        self.assertEqual(found[1]["names"], ["sign-in / A2.1", "A2.1"])
        self.assertEqual(found[3]["names"], ["security / A5.3", "A5.3", "A5"])
        self.assertIn("The criteria of the plan: 5.", said)
        self.assertIn("- sign-in / A2.1: NO TEST NAMES IT", said, "the answer's name alone holds neither of its two criteria")
        self.assertIn("- sign-in / A2.2: tests/test_in.py", said)
        self.assertIn("- security / A5.3: tests/test_in.py", said)
        self.assertIn("- A9: NO TEST NAMES IT", said)

    def test_a_name_is_not_found_inside_a_longer_one(self):
        for text, found in (("A7", True), ("A70", False), ("A7.1", False), ("(A7)", True), ("sA7", False)):
            self.assertEqual(bool(build.naming("A7").search(text)), found, text)
        for text, found in (("security / A1.1", True), ("security/A1.1", True), ("security / A1.11", False), ("security / A1.1 / 2", False)):
            self.assertEqual(bool(build.naming("security / A1.1").search(text)), found, text)


def mutant(line, status, mutator="ConditionalExpression", killed=(), covered=()):
    return {"id": f"{line}-{mutator}", "mutatorName": mutator, "status": status, "location": {"start": {"line": line, "column": 1}, "end": {"line": line, "column": 9}},
            "killedBy": list(killed), "coveredBy": list(covered or killed)}


def tool_report(mutants, config=None, tests=True, root=""):
    """A report in the form the mutation testing tools share, of one file of rules and two test files."""
    held = {"schemaVersion": "1.7", "thresholds": {"high": 80, "low": 60}, "files": {f"{root}src/price.py": {"language": "python", "source": PRICE, "mutants": mutants}}}
    if tests:
        held["testFiles"] = {f"{root}tests/test_price.py": {"tests": [{"id": "1", "name": "five seats cost less each"}, {"id": "2", "name": "four seats cost ten each"}]},
                             f"{root}tests/test_again.py": {"tests": [{"id": "3", "name": "five seats, again"}, {"id": "4", "name": "the page opens"}]}}
    if config is not None:
        held["config"] = config
    return held


class Mutation(Building):
    def laid(self):
        records = self.begun()
        self.built({"src/price.py": PRICE, "src/page.py": "def page():\n    return '<h1>Renew</h1>'\n", "tests/test_price.py": A_TEST, "tests/test_again.py": A_TEST,
                    "ruff.toml": "line-length = 100\n", "README.md": "# The playhouse\n"})
        return records

    def test_with_no_mutation_command_it_is_not_measured_says_what_to_write_and_nothing_stands_in(self):
        records = self.laid()
        said = self.says("mutation")
        # A real build, 2026-12-24: the stack named no mutation tool, a new dependency was the plan's to decide, and the build went unmeasured.
        self.assertIn("Not measured: the project has no mutation command. Next: set up the mutation tool on the files that hold rules: the one the plan's stack names, and "
                      "where it names none, the established one for the language, which is the builder's to add (it only checks the code and never ships in the "
                      "product) and to note as `chose`. Then write in " + (records / "mutation").as_posix(), said)
        self.assertIn("nothing stands in for one", said)
        self.assertRegex(said, r"Test lines for each line of the product's code: \d+\.\d\d \(\d+ to 6\)")
        self.assertFalse((records / "mutation.json").exists())
        self.assertEqual(self.machine.ran_in, [], "no test is run by this script itself")

    def test_the_projects_command_is_run_on_a_clean_copy_and_its_report_read(self):
        records = self.laid()
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1", "3"]), mutant(2, "Killed", "EqualityOperator", killed=["1"]), mutant(3, "Timeout", "ArithmeticOperator"),
                                           mutant(3, "Survived", "ArithmeticOperator", covered=["1", "2"]), mutant(4, "Survived", covered=["2"]), mutant(4, "NoCoverage", "StringLiteral"),
                                           mutant(1, "CompileError"), mutant(1, "Ignored")], root="/somewhere/else/")
        self.machine.report["projectRoot"] = "/somewhere/else"
        self.machine.environ["PAYMENT_KEY"] = "made-up"
        head = self.git("rev-parse", "HEAD", where=self.copy)
        said = self.says("mutation")
        self.assertIn(f"`kd-mutate` on a clean copy of {head[:7]}, with a bare environment.", said)
        self.assertIn("Breaks made: 6. Noticed by a test: 3 (1 of them by a test that ran out of time). Run by a test and not noticed: 2. On a line no test runs: 1. Score: 50.0%.", said)
        self.assertIn("(2 more could not be built or run, or are left out by the tool's own settings.)", said)
        self.assertIn("- src/price.py (3): 3 ArithmeticOperator; 4 ConditionalExpression; 4 StringLiteral (no test runs it)\n", said, "by file, with the line and the tool's name of the break")
        self.assertIn("a rule no test holds gets its one test; what no person could observe is left, and said in a sentence for its file", said)
        self.assertNotIn("note planning/slice-001 chose", said, "no note is asked for a break")
        # Every test on every break: test 3 noticed only what test 1 noticed too, and test 2 ran and noticed nothing; test 4 ran no broken line.
        self.assertIn("Tests that notice nothing another test does not: 2 (1 more ran no line that was broken, and are not judged).\n"
                      '- tests/test_again.py (1): "five seats, again"\n- tests/test_price.py (1): "four seats cost ten each"\n', said)
        # A real build, 2026-12-25: the tool was set on half the product's code, and most breaks were caught through the running product or by running out of time.
        self.assertIn("Files of the product's code the build added or changed that this run broke nothing in: 1, 2 lines (src/page.py 2). A file that holds a rule "
                      "belongs in the run: it is added to the tool's own list.", said)
        self.assertIn("Caught outright, by a test that failed: 2 (33.3%). Only by running out of time: 1 (16.7%). A break that only runs out of time was caught by a slow "
                      "test or a hang, not by a test that says what is wrong: a rule is proved by a test that calls it directly.", said)
        self.assertIn("Breaks noticed, by the test file that noticed them: tests/test_price.py 2; tests/test_again.py 1. A rule noticed only through the running product "
                      "is one no direct test holds.", said)
        kept = json.loads((records / "mutation.json").read_text(encoding="utf-8"))
        self.assertEqual((kept["commit"], kept["measured"], kept["mutants"], kept["killed"], kept["timed out"], kept["survived"], kept["no coverage"], kept["score"]),
                         (head, True, 6, 2, 1, 2, 1, 0.5))
        self.assertEqual(kept["survivors"]["src/price.py"][0], {"line": 3, "mutator": "ArithmeticOperator", "ran": True})
        self.assertEqual(kept["not broken"], ["src/page.py"], "a tool's settings, prose and tests are no code of the product's")
        self.assertEqual((kept["not broken lines"], kept["noticed by"]), (2, {"tests/test_price.py": 2, "tests/test_again.py": 1}))
        self.assertTrue((records / "mutation-report.json").is_file(), "the tool's whole report is kept beside it")
        (copy, environ), = self.machine.ran_in
        self.assertNotEqual(copy, self.copy, "a clean copy, not the worktree")
        self.assertNotIn("PAYMENT_KEY", environ)
        self.assertFalse((self.copy / "reports").exists(), "nothing of the worktree is changed")

    def test_a_mutation_run_waits_its_turn_behind_another_projects_run_on_this_machine_and_not_behind_one_that_is_gone(self):
        # The owner, 2027-01-02: several projects measured at once, each tool taking every processor, and every one of them stalled.
        records = self.laid()
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        gone = subprocess.Popen([sys.executable, "-c", "pass"])
        gone.wait()
        going, left = build.TURNS / "00000000000000000002-1.json", build.TURNS / "00000000000000000001-1.json"
        going.write_text(json.dumps({"pid": os.getppid(), "project": "another", "slice": "slice-004", "since": "09:12"}), encoding="utf-8")
        left.write_text(json.dumps({"pid": gone.pid, "project": "gone", "slice": "slice-001", "since": "02:00"}), encoding="utf-8")
        looks = []

        def ends(_seconds):
            looks.append(list(self.machine.mutated))
            going.unlink()
        with mock.patch.object(build.time, "sleep", ends):
            said = self.says("mutation")
        self.assertEqual(looks, [[]], "the tool was not started while the other run was going")
        self.assertIn("A mutation run is going on this machine already (another, slice-004, since 09:12): this one waits its turn, since two at once take longer "
                      "than one after the other. Nothing is to be done: it starts by itself.", said)
        self.assertNotIn("gone", said, "a run that ended without giving its ticket back holds nobody up")
        self.assertIn("Its turn came after 0 minutes of waiting, which are not counted in the run's own time.", said)
        self.assertIn("Breaks made: 1.", said)
        self.assertEqual(list(build.TURNS.glob("*.json")), [], "the ticket is given back")
        # With no other run going, nothing is said of turns.
        self.assertNotIn("turn", self.says("mutation"))

    def test_a_tool_that_remembers_runs_again_only_what_changed_since_the_last_measure(self):
        # The owner, 2026-12-31: the checks had become slow. The mutation ran over the whole project at every slice: 11 minutes at the first
        # slice of a project, about two hours at its seventh.
        records = self.laid()
        (records / "mutation").write_text(STRYKER + " --plugins @stryker-mutator/vitest-runner\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"]), mutant(3, "Survived", covered=["1"])])
        first = self.says("mutation")
        asked = STRYKER + " --plugins @stryker-mutator/vitest-runner --incremental --incrementalFile reports/kd-mutation-incremental.json"
        self.assertEqual(self.machine.mutated, [asked])
        self.assertIn(f"`{asked}` on a clean copy of", first)
        self.assertIn("No earlier measure of this project is kept on this machine, so every break is run this once: later runs take from this one what did not change.", first)
        self.assertEqual(self.machine.handed, [None])
        self.assertNotIn("The tool on what it took", first)
        self.assertEqual(json.loads((records / "mutation-incremental.json").read_text(encoding="utf-8"))["run"], 1, "the tool's own record is kept with the build's")
        # The same build once more: the tool is handed what the first run kept, and its own line on what it took is said.
        second = self.says("mutation")
        self.assertEqual(self.machine.handed[1]["run"], 1)
        self.assertIn("Only the breaks whose code or tests changed since the last measure are run again, the rest are taken from it: the report is of the whole project all the same.", second)
        self.assertIn("The tool on what it took from the earlier measure: Result:\t5 of 6 mutant result(s) are reused.", second)
        self.assertIn("Breaks made: 2.", second, "the report is still of the whole project")
        self.assertEqual(json.loads((records / "mutation.json").read_text(encoding="utf-8"))["command"], STRYKER + " --plugins @stryker-mutator/vitest-runner", "the project's own command is what is kept")
        self.assertFalse((self.copy / "reports").exists(), "nothing of the worktree is changed")

    def test_a_new_slice_takes_from_the_newest_measure_an_earlier_slices_build_kept(self):
        records = self.laid()
        (records / "mutation").write_text(STRYKER + "\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        data = self.top / "data"
        for name, held, age in (("slice-000", {"files": {}, "of": "the older slice's whole report"}, 200), ("slice-007", {"files": {}, "of": "the newer slice's own record"}, 100)):
            (self.owner / "planning" / name).mkdir(exist_ok=True)
            kept = build.allow.build_folder(data, self.owner / "planning" / name) / "records"
            kept.mkdir(parents=True)
            path = kept / ("mutation-report.json" if name == "slice-000" else "mutation-incremental.json")
            path.write_text(json.dumps(held), encoding="utf-8")
            os.utime(path, (time.time() - age, time.time() - age))
        self.says("mutation")
        self.assertEqual(self.machine.handed[0]["of"], "the newer slice's own record")

    def test_a_command_that_says_its_own_way_and_a_tool_that_does_not_remember_are_run_as_written(self):
        records = self.laid()
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        for command in (STRYKER + " --mutate src/price.py", STRYKER + " --incremental", STRYKER + " --force"):
            (records / "mutation").write_text(command + "\n", encoding="utf-8")
            self.assertIn(f"`{command}` on a clean copy of", self.says("mutation"))
            self.assertEqual(self.machine.mutated[-1], command)
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        self.assertIn("`kd-mutate` on a clean copy of", self.says("mutation"))
        self.assertFalse((records / "mutation-incremental.json").exists())
        self.assertFalse(build.remembers("dotnet stryker run"), "Stryker.NET has its own way, and is left as written")

    def test_a_run_that_stopped_at_the_first_test_does_not_say_which_tests_repeat(self):
        records = self.laid()
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"]), mutant(3, "Killed", killed=["3"])])
        said = self.says("mutation")
        self.assertIn("Tests that notice nothing another test does not: not in this report (each break names only the first test that noticed it", said)
        self.assertIsNone(json.loads((records / "mutation.json").read_text(encoding="utf-8"))["repeats"])
        # Said by the tool's own settings to have run them all, one killer each is the whole truth: the two tests that noticed nothing repeat.
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"], covered=["1", "2"]), mutant(3, "Killed", killed=["3"], covered=["3", "4"])], config={"disableBail": True})
        self.assertIn("Tests that notice nothing another test does not: 2.\n", self.says("mutation"))
        self.machine.report = tool_report([mutant(2, "Killed")], tests=False)
        self.assertIn("not in this report (the report does not say which test noticed which break: the tool ran the tests as one, or does not tell them apart)", self.says("mutation"))
        # A real build, 2026-12-25: a tool that runs the tests as one command names one test of no file, and the line named nothing 1,010 times.
        held = tool_report([mutant(2, "Killed", killed=["0"])], tests=False)
        held["testFiles"] = {"": {"tests": [{"id": "0", "name": "All tests"}]}}
        self.machine.report = held
        self.assertIn("Breaks noticed, by the test file that noticed them: not in this report (it does not tell the tests apart).", self.says("mutation"))

    def test_the_reports_own_path_is_the_second_line_and_never_one_outside_the_project(self):
        records = self.laid()
        (records / "mutation").write_text(f"{MUTATE} out/report.json\nout/report.json\n", encoding="utf-8")
        self.machine.report = tool_report([mutant(2, "Killed")])
        self.assertIn("Breaks made: 1. Noticed by a test: 1.", self.says("mutation"))
        for path in ("../report.json", "/tmp/report.json", "C:\\report.json"):
            (records / "mutation").write_text(f"{MUTATE}\n{path}\n", encoding="utf-8")
            self.assertIn(f"Not measured: the report's path (`{path}`) is not one inside the project.", self.says("mutation"))

    def test_a_command_that_leaves_no_report_is_not_measured_and_says_how_it_ended(self):
        records = self.laid()
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        said = self.says("mutation")
        self.assertRegex(said, r"Not measured: `kd-mutate` ended with 1 after \d+\.\d minutes and left no report this script reads at `reports/mutation/mutation.json` "
                               r"\(the score is under the tool's own limit\)\. Next: run it in the worktree to see why")
        self.machine.report = {"files": {"src/price.py": {"mutants": [mutant(1, "CompileError")]}}}
        self.assertIn("and its report holds no break that ran", self.says("mutation"))

    def test_a_file_named_from_the_folder_the_tool_ran_in_is_named_from_the_projects(self):
        self.assertEqual(build.placed_in("C:\\work\\copy\\src\\price.py", ["c:/work/copy"]), "src/price.py")
        self.assertEqual(build.placed_in("./src/price.py", [""]), "src/price.py")
        self.assertEqual(build.placed_in("/elsewhere/src/price.py", ["/work/copy"]), "/elsewhere/src/price.py")
        self.assertIsNone(build.report_read({"no": "files"}))


WHITE, BLACK = (255, 255, 255), (0, 0, 0)


def filtered_png(path, width, height, colour=(255, 255, 255, 255), dots=(), filters=(0,)):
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


class ThePictures(unittest.TestCase):
    def test_a_png_is_read_whatever_filter_each_row_was_written_with(self):
        dots = [(1, 1, (200, 10, 30, 255)), (3, 2, (0, 0, 0, 128))]
        with tempfile.TemporaryDirectory() as here:
            filtered_png(pathlib.Path(here) / "a.png", 5, 4, dots=dots, filters=(0, 1, 2, 3, 4))
            filtered_png(pathlib.Path(here) / "b.png", 5, 4, dots=dots)
            self.assertEqual(build.pixels(pathlib.Path(here) / "a.png"), build.pixels(pathlib.Path(here) / "b.png"))
            width, height, held = build.pixels(pathlib.Path(here) / "a.png")
        self.assertEqual((width, height, held[(1 * 5 + 1) * 4:(1 * 5 + 1) * 4 + 4]), (5, 4, bytes((200, 10, 30, 255))))


class Screens(Building):
    """This machine's browser is stood in for at the end's own seam, and draws 360 across unless a test says otherwise."""

    def setUp(self):
        super().setUp()
        self.shots, self.across = {}, 360
        patched = mock.patch.object(build.machinery, "capture", self.capture)
        patched.start()
        self.addCleanup(patched.stop)

    def capture(self, page, into):
        pathlib.Path(into).write_bytes(self.shots.get(pathlib.Path(page).name, png(self.across, 4, WHITE)))
        return True, ""

    def test_each_state_saved_is_set_beside_its_approved_page_in_one_picture_and_nothing_is_counted(self):
        # A real build, 2026-12-24: ten of ten screens "differed", by 10 to 32% of their pixels, since an example's words and the real ones never match.
        records = self.begun()
        saved, compared = records / "screens", records / "screens" / "compared"
        saved.mkdir()
        (saved / "S1.png").write_bytes(png(360, 4, WHITE))
        (saved / "S2.png").write_bytes(png(360, 9, BLACK))
        (saved / "S3.png").write_bytes(png(720, 8, WHITE))
        (saved / "S4.html").write_text("<h1>Refused</h1>", encoding="utf-8")
        self.says("note", "chose", "S5: taller lines", "the marks ran into each other")
        said = self.says("screens")
        kept = json.loads((records / "screens.json").read_text(encoding="utf-8"))
        states = kept["states"]
        self.assertEqual(states["S1"], (compared / "S1.png").as_posix() + "; at twice the size: not drawn, which needs the project's own Playwright; close: none saved")
        self.assertTrue(states["S2"].startswith((compared / "S2.png").as_posix() + "; "))
        self.assertIn("(yours is 720 across and not 360 (save the whole page 360 across, at scale 1))", states["S3"])
        self.assertTrue(states["S4"].startswith((compared / "S4.png").as_posix()), "a page saved as HTML is drawn by the same browser")
        self.assertEqual((states["S5"], states["S6"]), ("noted", "not saved"))
        self.assertTrue(kept["measured"])
        width, height, pixels = build.pixels(compared / "S2.png")
        self.assertEqual((width, height), (360 + build.GAP + 360, 9), "the approved page, a band, and the build's, as long as the longer")
        row = lambda number: pixels[number * width * 4:(number + 1) * width * 4]
        self.assertEqual(row(0), bytes((*WHITE, 255)) * 360 + b"\x80\x80\x80\xff" * build.GAP + bytes((*BLACK, 255)) * 360)
        self.assertEqual(row(8)[:4], bytes((*WHITE, 255)), "white under the shorter of the two")
        self.assertEqual(build.pixels(compared / "S2.png", 2)[:2], (width, 2), "a picture is read as far as it is asked for")
        self.assertNotRegex(said, r"differs on|the same|% of the picture")
        self.assertIn("In each picture the approved page is on the left and yours on the right, 360 across, drawn by this machine's browser. Nothing is counted", said)
        self.assertIn("- S1 (renew.html): " + (compared / "S1.png").as_posix(), said)
        self.assertIn("What to look for: a part missing or one too many, a colour, a size, a space, a word broken across two lines, a mark hidden or run through.", said)
        self.assertIn("An example's own words and figures differ rightly.", said)
        self.assertIn("With Playwright among the project's own tools the pages are drawn at 360 whatever the machine's browser allows, and at twice the size", said)
        self.assertRegex(said, r"Next: save each of S6, .* as the product shows it, .*/screens/STATE\.png \(the whole page 360 across, at scale 1\)")

    def test_each_engine_the_stacks_browser_line_names_is_looked_at_and_each_picture_says_its_engine(self):
        # An audit, 2026-12-29: a line under marked words ran through the text in one engine alone, six slices long; every picture was of the other.
        for line, engines in (("pnpm exec playwright install --with-deps chromium webkit", ["chromium", "webkit"]), ("`npx playwright install webkit firefox webkit`", ["webkit", "firefox"]),
                              ("not picked: no screen", ["chromium"]), (None, ["chromium"])):
            with mock.patch.object(build.planned, "command_of", lambda read, name, line=line: line if name == "browser" else None):
                self.assertEqual(build.engines_of({}), engines)
        records = self.begun()
        self.lay({"node_modules/.bin/playwright": "#!/bin/sh\n", "node_modules/.bin/playwright.cmd": "@echo off\n", ".gitignore": "node_modules/\n"}, self.copy)
        saved, compared = records / "screens", records / "screens" / "compared"
        saved.mkdir()
        for name in ("S1.png", "S1-webkit.png", "S2.png"):
            (saved / name).write_bytes(png(360, 4, WHITE))
        (saved / "S4.html").write_text("<h1>Refused</h1>", encoding="utf-8")
        with mock.patch.object(build, "engines_of", lambda read: ["chromium", "webkit"]):
            said = self.says("screens")
            states = json.loads((records / "screens.json").read_text(encoding="utf-8"))["states"]
            self.assertTrue(states["S1"].endswith(f"; close: none saved; in webkit: {(compared / 'S1-webkit.png').as_posix()}"), states["S1"])
            self.assertTrue(states["S2"].endswith("; in webkit: not saved (S2-webkit.png, the whole page 360 across, taken in webkit)"), states["S2"])
            self.assertTrue(states["S4"].endswith(f"; in webkit: {(compared / 'S4-webkit.png').as_posix()}"), "a page saved as HTML is drawn in each engine")
            self.assertEqual(build.engines_lacking(states), {"webkit": ["S2"]})
            in_webkit = [words for words in self.machine.drew if words[1:3] == ["--browser", "webkit"]]
            self.assertEqual(sorted(pathlib.Path(words[-1]).name for words in in_webkit), ["S1-approved-webkit.png", "S4-approved-webkit.png", "S4-built-webkit.png"],
                             "the approved page is drawn in that engine too")
            self.assertEqual(in_webkit[0][:6], ["screenshot", "--browser", "webkit", "--viewport-size", "360,800", "--full-page"])
            self.assertFalse([words for words in self.machine.drew if "chromium" in words], "the first engine is the one Playwright draws in unasked")
            self.assertIn(", drawn by the project's Playwright, in chromium. Nothing is counted", said)
            self.assertIn("The stack's browser line names chromium, webkit: after `in ENGINE:` is the same state in that engine, the approved page drawn in it too. "
                          "A state's picture with no engine in its name is taken in chromium; a close picture taken in another carries the engine in its name "
                          "(STATE-close-webkit.png).", said)
            self.assertRegex(said, r"Next: save each of S2 as the product shows it in webkit, .*/screens/STATE-webkit\.png "
                                   r"\(`node_modules/\.bin/playwright screenshot --browser webkit --viewport-size 360,800 --full-page ADDRESS STATE-webkit\.png`\), then ")
        alone = self.says("screens")
        self.assertNotIn("in webkit", alone)
        self.assertNotIn("The stack's browser line names", alone)

    def test_a_close_picture_of_a_state_is_listed_to_look_at_and_one_no_closer_than_the_page_is_said(self):
        # A real build, 2026-12-26: a shade covered part of a small mark beside it; in the page's own picture the mark was a few pixels, and
        # the picture "at twice the size" is the page drawn half as wide, where a letter is no larger.
        records = self.begun()
        saved = records / "screens"
        saved.mkdir()
        for name, across in (("S1.png", 360), ("S1-close.png", 720), ("S1-close-marks.png", 1080), ("S2.png", 360), ("S2-close.png", 360), ("S3.png", 360)):
            (saved / name).write_bytes(png(across, 4, WHITE))
        said = self.says("screens")
        states = json.loads((records / "screens.json").read_text(encoding="utf-8"))["states"]
        self.assertTrue(states["S1"].endswith(f"; close: {(saved / 'S1-close-marks.png').as_posix()}, {(saved / 'S1-close.png').as_posix()}"), states["S1"])
        self.assertTrue(states["S2"].endswith("; close: S2-close.png is 360 across, no closer than the page: a close picture is 720 across or more"), states["S2"])
        self.assertTrue(states["S3"].endswith("; close: none saved"), states["S3"])
        self.assertIn("In a picture of the whole page a letter is a few pixels, and the one at twice the size shows it no larger: small type, a mark above or beside a "
                      "letter, and whatever is laid over or under text (a shade, a line, a badge) cannot be judged there. For each state that has any of these, save "
                      "one window of the page where they are at twice the pixel density or more, 720 across", said)
        self.assertIn("screens/STATE-close.png", said)
        self.assertIn("a mark that looks cut, covered or touched in it is a fault", said)

    def test_the_projects_own_playwright_draws_the_pages_at_the_plans_width_and_at_twice_the_size(self):
        records = self.begun()
        self.lay({"node_modules/.bin/playwright": "#!/bin/sh\n", "node_modules/.bin/playwright.cmd": "@echo off\n", ".gitignore": "node_modules/\n"}, self.copy)
        saved, compared = records / "screens", records / "screens" / "compared"
        saved.mkdir()
        (saved / "S1.png").write_bytes(png(360, 4, WHITE))
        (saved / "S1-twice.png").write_bytes(png(180, 6, BLACK))
        (saved / "S2.png").write_bytes(png(360, 4, WHITE))
        (saved / "S4.html").write_text("<h1>Refused</h1>", encoding="utf-8")
        said = self.says("screens")
        states = json.loads((records / "screens.json").read_text(encoding="utf-8"))["states"]
        self.assertEqual(states["S1"], f"{(compared / 'S1.png').as_posix()}; at twice the size: {(compared / 'S1-twice.png').as_posix()}; close: none saved")
        self.assertIn("The picture at twice the size is the page at 200% zoom. The browser's own text set twice as large is another thing, which no picture here "
                      "shows: the page stays as wide and every letter doubles. A journey holds it in a browser started with its default text size doubled "
                      "(Chromium: the argument `--blink-settings=defaultFontSize=32,defaultFixedFontSize=26`", said)
        self.assertEqual(build.pixels(compared / "S1-twice.png")[:2], (180 + build.GAP + 180, 6))
        self.assertEqual(states["S2"], f"{(compared / 'S2.png').as_posix()}; at twice the size: not saved (S2-twice.png, the whole page 180 across); close: none saved")
        self.assertEqual(states["S4"], f"{(compared / 'S4.png').as_posix()}; at twice the size: {(compared / 'S4-twice.png').as_posix()}; close: none saved", "a page saved as HTML is drawn at both sizes")
        self.assertIn(", drawn by the project's Playwright, in chromium.", said)
        words = self.machine.drew[0]
        self.assertEqual(words[:4], ["screenshot", "--viewport-size", "360,800", "--full-page"])
        self.assertTrue(words[4].startswith("file:") and words[4].endswith("/renew.html"), words[4])
        self.assertTrue(words[5].endswith("S1-approved.png"))
        self.assertEqual(self.machine.drew[1][:4], ["screenshot", "--viewport-size", "180,400", "--full-page"], "twice the size is the page half as wide")
        self.assertTrue(self.machine.drew[1][5].endswith("S1-approved-twice.png"))
        self.assertIn("at the one at twice the size (180 across, as a browser at 200% shows the page)", said)
        self.assertIn("(`node_modules/.bin/playwright screenshot --viewport-size 360,800 --full-page ADDRESS STATE.png`, and at twice the size "
                      "`node_modules/.bin/playwright screenshot --viewport-size 180,400 --full-page ADDRESS STATE-twice.png`)", said, "and the next state is saved by the same words")
        self.assertNotIn("With Playwright among the project's own tools", said)
        self.assertIn("drawn with the project's Playwright)", self.says("begin"))

    def test_a_page_longer_than_three_screens_is_shown_by_its_first_rows_and_the_whole_pictures_are_named(self):
        records = self.begun()
        (records / "screens").mkdir()
        (records / "screens" / "S1.png").write_bytes(png(360, 9, BLACK))
        with mock.patch.object(build, "ROWS", 3):
            self.says("screens")
        compared = records / "screens" / "compared"
        self.assertEqual(build.pixels(compared / "S1.png")[:2], (360 + build.GAP + 360, 3))
        self.assertIn(f"(the first 3 rows of each; the approved page is 4 long and yours 9, whole at {(compared / 'S1-approved.png').as_posix()} and "
                      f"{(records / 'screens' / 'S1.png').as_posix()})", json.loads((records / "screens.json").read_text(encoding="utf-8"))["states"]["S1"])

    def test_a_browser_that_does_not_go_as_narrow_is_said_beside_the_picture(self):
        # A real build, 2026-12-24: the machine's browser kept a window of about 500, and every picture was cut on its right.
        records = self.begun()
        self.across = 500
        (records / "screens").mkdir()
        (records / "screens" / "S1.png").write_bytes(png(360, 4, BLACK))
        said = self.says("screens")
        self.assertIn("(this machine's browser drew the approved page 500 across and not 360)", said)
        self.assertNotIn("differs on", said)

    def test_a_picture_the_browser_did_not_draw_is_said_not_measured(self):
        records = self.begun()
        (records / "screens").mkdir()
        (records / "screens" / "S1.png").write_bytes(png(360, 4, WHITE))
        with mock.patch.object(build.machinery, "capture", lambda page, into: (False, "no browser on this machine")):
            self.assertIn("- S1 (renew.html): not measured: no browser on this machine", self.says("screens"))
        self.assertFalse(json.loads((records / "screens.json").read_text(encoding="utf-8"))["measured"])


class Ready(Screens):
    def test_a_state_with_no_picture_in_an_engine_the_stack_names_is_a_no(self):
        records = self.begun()
        self.lay({"node_modules/.bin/playwright": "#!/bin/sh\n", "node_modules/.bin/playwright.cmd": "@echo off\n", ".gitignore": "node_modules/\n"}, self.copy)
        self.built({"src/price.py": PRICE, "tests/test_price.py": A_TEST, ".gitignore": "node_modules/\n"})
        (records / "screens").mkdir()
        (records / "screens" / "S1.png").write_bytes(png(360, 4, WHITE))
        with mock.patch.object(build, "engines_of", lambda read: ["chromium", "webkit"]):
            last = self.says("ready").strip().splitlines()[-1]
        self.assertIn("1 states of a screen have no picture taken in webkit, which the stack's browser line names (S1)", last)

    def test_it_says_no_with_each_reason_and_keeps_it_with_the_commit(self):
        records = self.begun()
        head = self.built({"src/price.py": PRICE, "tests/test_price.py": A_TEST})
        said = self.says("ready")
        for part in ("== check", "== gates", "== holds", "== mutation", "== screens", "== ready"):
            self.assertIn(part, said)
        last = said.strip().splitlines()[-1]
        self.assertTrue(last.startswith(f"No, of {head[:7]}: "), last)
        for why in ("criteria or parts have neither a test or code nor a note", "states of a screen were not saved"):
            self.assertIn(why, last)
        self.assertIn("Not measured: the project has no mutation command.", said)
        self.assertNotIn("mutation", last, "a project with no mutation command is not held for it")
        self.assertRegex(last, r"Next: mend each, commit, and .*build\.py\" ready planning/slice-001$")
        kept = json.loads((records / "ready.json").read_text(encoding="utf-8"))
        self.assertEqual((kept["commit"], kept["yes"]), (head, False))

    def all_held(self, records):
        rows = build.criteria(self.read())
        head = self.built({"src/price.py": PRICE, "tests/test_price.py": "# " + ", ".join(row["name"] for row in rows) + "\n" + A_TEST,
                           "tests/test_screens.py": "".join(f"# {state}: {pieces[0]}\n" for state, pieces in build.state_words(self.read()).items())})
        (records / "parts.md").write_text("".join(f"- {part}: src/price.py\n" for part in build.planned.parts(self.read())), encoding="utf-8")
        (records / "mutation").write_text(MUTATE + "\n", encoding="utf-8")
        (records / "screens").mkdir(exist_ok=True)
        for state in build.approved(self.read()):
            (records / "screens" / f"{state}.png").write_bytes(png(360, 4, WHITE))
        return head

    def test_a_state_of_the_screens_whose_words_no_test_reads_holds_the_build(self):
        records = self.begun()
        self.all_held(records)
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        self.git("rm", "-q", "tests/test_screens.py", where=self.copy)
        self.git("commit", "-q", "-m", "No test reads the screens", where=self.copy)
        said = self.run_("ready")[1]
        self.assertRegex(said.strip().splitlines()[-1], r"states of the screens have no test that reads their words, and no note \(S1, ")

    def test_breaks_no_test_noticed_never_hold_it_and_a_command_with_no_report_does(self):
        # A real build, 2026-12-24: a note was asked for each of 778 breaks, written by a script of the builder's own, and made the pull request too long.
        records = self.begun()
        head = self.all_held(records)
        said = self.says("ready")
        self.assertIn(f"No, of {head[:7]}: the project's mutation command gave no report of this build (`kd-mutate` ended with 1", said.strip().splitlines()[-1])
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"]), mutant(3, "Survived", covered=["1"]), mutant(4, "NoCoverage")])
        said = self.says("ready")
        self.assertIn("Run by a test and not noticed: 1. On a line no test runs: 1.", said)
        self.assertRegex(said.strip().splitlines()[-1], rf"^Yes, of {head[:7]}\. Next: .*build\.py\" read planning/slice-001, mend what the readers show")
        self.assertTrue(json.loads((records / "ready.json").read_text(encoding="utf-8"))["yes"])
        self.assertEqual(build.notes_of(records), [], "with no note of any break")
        ran = len(self.machine.ran_in)
        self.assertIn("Measured on this commit already: 2 of 3 breaks no test noticed, score 33.3%.", self.says("ready"))
        self.assertEqual(len(self.machine.ran_in), ran, "a mutation is not run again on the commit it was measured on")
        # A real build, 2026-12-25: `ready` measured again after each mend of a few lines, 28 minutes a time, twice.
        was = head
        head = self.built({"tests/test_price.py": "# " + ", ".join(row["name"] for row in build.criteria(self.read())) + "\n" + A_TEST + "\n# one more\n", "src/seats.py": "SEATS = 4\n"}, "A mend")
        said = self.says("ready")
        self.assertIn(f"Measured on {was[:7]}, 2 files changed since (1 of them tests): 2 of 3 breaks no test noticed, score 33.3%. It is not measured again here, and the pull "
                      f"request's text says its figures are of {was[:7]}.", said)
        self.assertEqual(len(self.machine.ran_in), ran, "nor on a later commit of the build: measuring again is the builder's, where a rule changed")
        self.assertTrue(said.strip().splitlines()[-1].startswith(f"Yes, of {head[:7]}."), said)

    def test_a_gate_that_cannot_fail_holds_it_until_mended_or_noted_and_is_proved_again_only_when_a_gate_may_have_changed(self):
        records = self.begun()
        head = self.all_held(records)
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        self.machine.bites -= {"lint"}
        said = self.says("ready")
        self.assertIn("- lint (an import nothing uses): NOT CAUGHT", said)
        self.assertIn(f"No, of {head[:7]}: 1 gates of the check cannot fail and no note says why (lint)", said.strip().splitlines()[-1])
        self.says("note", "chose", "gate lint: the linter is added with the first rule it is needed for", "the plan's stack names none")
        ran = len(self.machine.asked)
        said = self.says("ready")
        self.assertIn(f"Proved on {head[:7]}, and no file that may hold a gate changed since: types caught; lint NOT CAUGHT; duplicate caught; no-test not proved; test caught.", said)
        self.assertTrue(said.strip().splitlines()[-1].startswith(f"Yes, of {head[:7]}."), said)
        self.assertFalse([each for each in self.machine.asked[ran:] if "planted" in each], "the gates are not proved again where nothing that holds one changed")
        self.built({"src/seats.py": "SEATS = 4\n"}, "More of the product")
        self.assertIn("and no file that may hold a gate changed since", self.says("ready"))
        self.machine.bites |= {"lint"}
        head = self.built({"ruff.toml": "line-length = 100\n"}, "The linter set up")
        said = self.says("ready")
        self.assertIn("- lint (an import nothing uses): caught by `sh check.sh`", said, "a tool's settings changed: proved again")
        self.assertEqual(json.loads((records / "gates.json").read_text(encoding="utf-8"))["commit"], head)

    def test_a_failing_check_and_a_file_in_no_commit_are_each_a_no(self):
        records = self.begun()
        self.all_held(records)
        self.machine.report = tool_report([mutant(2, "Killed", killed=["1"])])
        self.machine.in_clean["sh check.sh"] = (1, "1 test failed")
        self.lay({"src/unsaved.py": "x = 1\n"}, self.copy)
        said = self.says("ready")
        last = said.strip().splitlines()[-1]
        self.assertIn("1 files are in no commit (the first: src/unsaved.py); the check fails on a clean copy", last)
        self.assertNotIn("mutation", last)
        self.assertIn("== gates\nNot proved now: the check fails", said)
        self.assertNotIn("gates of the check", last)


class TheReader(Building):
    COLD = [{"place": "src/price.py:2", "meets": "five seats cost less than four", "command": "python3 -c 'print(price(5))'", "ran": True, "grave": True},
            {"place": "src/price.py:4", "meets": "it might round wrongly", "command": "", "ran": False, "grave": False}]
    LOOKING = [{"place": "/renew, the total; work/renew-close.png", "meets": "the shade on the total covers the accent below it", "command": "node work/shoot.js",
                "ran": True, "grave": False}]

    def session(self, found, ends=None, together=None):
        """The readers' sessions stood in for: each writes the findings `found` gives its reader (words where they are a broken file) and ends as
        `ends` says (a code, None for its minutes, or an error raised); with `together`, each waits there for the other, so that one run after the
        other never ends."""
        def run(command, project, environ, folder=None, given=None, minutes=None):
            who = "looking" if given.startswith("You are looking") else "cold"
            self.sessions.append({"who": who, "command": command, "project": pathlib.Path(project), "environ": environ, "given": given, "folder": folder,
                                  "minutes": minutes})
            if together is not None:
                together.wait()
            out = pathlib.Path(re.search(r"`([^`\n]+)/findings\.jsonl`", given).group(1))
            kept = found.get(who, [])
            (out / "findings.jsonl").write_text(kept if isinstance(kept, str) else "".join(json.dumps(each) + "\n" for each in kept), encoding="utf-8")
            end = (ends or {}).get(who, 0)
            if isinstance(end, Exception):
                raise end
            return end, 600.0
        return run

    def reading(self, *more, code=0, **given):
        self.sessions = []
        with mock.patch.object(build.reader, "session", self.session(*more, **given)):
            return self.says("read", code=code)

    def no_screen(self):
        patched = mock.patch.object(build.planned, "has_screens", lambda read: False)
        patched.start()
        self.addCleanup(patched.stop)

    def test_where_the_slice_has_screens_two_readers_run_at_once_each_in_a_clean_copy_and_room_of_its_own_and_held_alike(self):
        records = self.begun()
        head = self.built({"src/price.py": PRICE, "README.md": "# The playhouse\n"})
        import threading
        said = self.reading({"cold": self.COLD, "looking": self.LOOKING}, together=threading.Barrier(2, timeout=20))
        self.assertEqual(sorted(each["who"] for each in self.sessions), ["cold", "looking"])
        cold, looking = sorted(self.sessions, key=lambda each: each["who"])
        self.assertNotEqual(cold["project"], looking["project"])
        self.assertNotEqual(cold["folder"], looking["folder"])
        for each in (cold, looking):
            self.assertEqual(each["environ"]["KD_MODEL"], build.reader.OPUS)
            self.assertEqual(each["environ"]["KD_READER_SESSION"], "1")
            self.assertEqual(each["minutes"], build.reader.STALL_MINUTES)
            room = pathlib.Path(each["folder"]).parent
            self.assertEqual(each["command"], build.reader.session_command(room), "its file tools write in its own room alone")
            self.assertTrue(each["project"].is_relative_to(room))
            self.assertTrue((each["project"] / "src" / "price.py").is_file())
            self.assertFalse((each["project"] / "planning").exists(), "a reader is given no plan")
            self.assertFalse((each["project"] / "building").exists())
            self.assertNotIn("[[", each["given"])
        self.assertIn("The browser here: `kd-browser`, of Chrome's kind", looking["given"])
        # Two audits, 29 and 31 December 2026: the gravest faults a stranger found showed only once the outside system answered a second
        # time with something other than the first, and what was joined to it was joined again. No reader of eight builds had tried it.
        self.assertIn("Then make it answer a second time with something other than the first: a thing it gave before now moved, changed, gone, or given again "
                      "under another name; and whatever the product joins to it, join again after it was ended.", cold["given"])
        self.assertIn(f"Two readers, at once, each in a clean copy of {head[:7]} without the plan: the cold reader runs it as a stranger would", said)
        self.assertIn("The cold reader ended (0) after 10 minutes: 1 findings shown by running it, and 1 it did not run, which are not kept.", said)
        self.assertIn("The looking reader ended (0) after 10 minutes: 1 findings shown by running it.", said)
        work = pathlib.Path(re.search(r"`([^`\n]+)/findings\.jsonl`", looking["given"]).group(1)) / "work"
        self.assertIn(f"The pictures it names are in {work.as_posix()}", said)
        self.assertIn("- [cold] GRAVE: src/price.py:2: five seats cost less than four\n    shown by: python3 -c 'print(price(5))'", said)
        self.assertIn("- [looking] /renew, the total; work/renew-close.png: the shade on the total covers the accent below it\n    shown by: node work/shoot.js", said)
        self.assertNotIn("round wrongly", said)
        kept = [json.loads(line) for line in (records / "read" / "findings.jsonl").read_text(encoding="utf-8").splitlines()]
        self.assertEqual([each["reader"] for each in kept], ["cold", "looking"])
        record = json.loads((records / "read" / "read.json").read_text(encoding="utf-8"))
        self.assertEqual((record["commit"], record["read"], sorted(record["readers"])), (head, True, ["cold", "looking"]))
        self.assertIn("what is inside the slice is mended in one batch", said)
        self.assertIn("A finding about how something is drawn (a mark covered, cut, touched or run through, text out of its box) is mended with a test that measures "
                      "the drawing: the boxes or the pixels, as the browser lays them, of the two things that must not meet. A test that reads the markup or "
                      "measures the typeface's own figures does not hold it. That test is run in each engine the stack's browser line names (chromium), over "
                      "every page of the kind and not the page reported alone.", said)
        self.assertNotIn("Take every picture in each of", looking["given"])

    def test_the_looking_reader_is_told_each_engine_the_stack_names_and_a_cold_finding_alone_brings_no_line_on_drawing(self):
        self.begun()
        self.built({"src/price.py": PRICE, "README.md": "# The playhouse\n"})
        with mock.patch.object(build, "engines_of", lambda read: ["chromium", "webkit"]):
            said = self.reading({"cold": self.COLD, "looking": []})
        looking = next(each for each in self.sessions if each["who"] == "looking")
        self.assertIn("Take every picture in each of chromium and webkit, the engine in the picture's name: what one engine draws well another may not, and a "
                      "finding says which engine showed it.", looking["given"])
        self.assertNotIn("A finding about how something is drawn", said)

    def test_where_the_slice_has_no_screen_one_reader_runs_and_it_is_said(self):
        self.no_screen()
        records = self.begun()
        head = self.built({"src/price.py": PRICE})
        said = self.reading({"cold": self.COLD})
        self.assertEqual([each["who"] for each in self.sessions], ["cold"])
        self.assertIn(f"One reader, in a clean copy of {head[:7]} without the plan", said)
        self.assertIn("The slice has no screen: no second reader looks at it.", said)
        self.assertNotIn("looking", said)
        record = json.loads((records / "read" / "read.json").read_text(encoding="utf-8"))
        self.assertEqual((record["read"], sorted(record["readers"])), (True, ["cold"]))

    def test_readers_who_show_nothing_send_the_builder_on_to_deliver(self):
        self.begun()
        self.built({"src/price.py": PRICE})
        self.assertRegex(self.reading({}).strip().splitlines()[-1], r"^Next: .*build\.py\" deliver planning/slice-001$")

    def test_a_reader_whose_findings_cannot_be_read_or_who_ran_out_of_its_minutes_loses_none_of_the_others_and_each_end_is_said(self):
        records = self.begun()
        self.built({"src/price.py": PRICE})
        said = self.reading({"cold": "not a line of JSON\n", "looking": self.LOOKING}, ends={"looking": None}, code=1)
        self.assertRegex(said, r"The cold reader's findings could not be read \(.*line 1: it is not one line of JSON.*\): none of its findings is kept\.")
        self.assertIn("The looking reader ended at its minutes after 10 minutes: 1 findings shown by running it.", said)
        self.assertIn("- [looking] /renew, the total", said)
        kept = (records / "read" / "findings.jsonl").read_text(encoding="utf-8")
        self.assertIn("the shade on the total", kept)
        record = json.loads((records / "read" / "read.json").read_text(encoding="utf-8"))
        self.assertFalse(record["read"])
        self.assertRegex(said.strip().splitlines()[-1], r"Not read yet: the slice is read once both readers have ended, each with its findings read \(not: the cold "
                                                         r"reader, the looking reader\)\. Next: .*build\.py\" read planning/slice-001 again")

    def test_a_reader_whose_session_cannot_be_started_loses_none_of_the_others(self):
        self.begun()
        self.built({"src/price.py": PRICE})
        said = self.reading({"cold": self.COLD}, ends={"looking": OSError("no such command: claude")}, code=1)
        self.assertIn("The looking reader could not be run (OSError: no such command: claude): none of its findings is kept.", said)
        self.assertIn("- [cold] GRAVE: src/price.py:2", said)
        self.assertIn("(not: the looking reader)", said)


class Deliver(Building):
    def setUp(self):
        super().setUp()
        patched = mock.patch.object(build.machinery, "sleep", lambda seconds: None)
        patched.start()
        self.addCleanup(patched.stop)
        self.serving, self.address = [], "192.168.1.20"
        for name, answer in (("served", lambda tree: self.serving), ("own_address", lambda: self.address)):
            patched = mock.patch.object(build, name, answer)
            patched.start()
            self.addCleanup(patched.stop)

    def test_the_addresses_the_owner_opens_are_printed_as_links_at_the_end_and_on_their_own(self):
        # Eleven real builds, to 2026-12-30: the owner asked five times for an address to open, and again for one a phone opens.
        self.serving = [(3000, False), (5173, True)]
        _records, said = self.delivered()
        end = said[said.index("\nThe addresses, for the owner"):]
        self.assertIn("given in the last message as they stand, unasked", end)
        self.assertIn("- the pull request: https://example.org/pull/7\n", end)
        self.assertIn("- the product on this machine: http://localhost:5173\n- from a phone or another machine on the same network: http://192.168.1.20:5173\n", end)
        self.assertIn("- the product on this machine: http://localhost:3000\n- from a phone: not yet, the server on 3000 answers this machine only. Start it again "
                      "with its own switch that serves the network, then ", end)
        self.assertIn("links planning/slice-001: the address will be http://192.168.1.20:3000\n", end)
        self.assertIn("where this session has a browser tool, offer in one line to do it", end)
        self.assertNotIn("- the product as put up", end, "the plan names no place for it")
        self.serving, self.address = [(5173, True)], ""
        alone = self.says("links")
        self.assertTrue(alone.startswith("\nThe addresses, for the owner"), alone)
        self.assertIn("- from a phone: this machine has no address on a network now.\n", alone)
        self.serving = []
        self.assertIn("- the product on this machine: nothing started from the worktree is serving now.", self.says("links"))
        self.serving = None
        self.assertIn("- the product on this machine: this system does not say what is running; give the address it is started at.\n", self.says("links"))

    def test_before_a_pull_request_the_links_say_there_is_none_and_a_refused_delivery_prints_none(self):
        self.begun()
        self.built({"src/price.py": PRICE})
        self.assertNotIn("The addresses", self.says("deliver", code=1))
        self.assertIn("- the pull request: none opened yet (", self.says("links"))

    def said_ready(self, records, head, yes=True):
        (records / "ready.json").write_text(json.dumps({"commit": head, "yes": yes}), encoding="utf-8")

    def test_it_is_refused_unless_ready_said_yes_of_the_head_commit(self):
        records = self.begun()
        first = self.built({"src/price.py": PRICE})
        self.assertRegex(self.says("deliver", code=1), r"^REFUSED: `ready` has not said yes of \w{7}, the worktree's head\. Next: .*build\.py\" ready planning/slice-001\n$")
        self.said_ready(records, first, yes=False)
        self.assertIn("REFUSED", self.says("deliver", code=1))
        self.said_ready(records, first)
        self.built({"src/price.py": PRICE + "\n"})
        self.assertIn("REFUSED", self.says("deliver", code=1), "a yes is of its own commit")
        self.assertEqual(self.machine.pushed, [])

    def test_without_its_text_it_is_refused_and_says_where_to_write_it(self):
        records = self.begun()
        self.said_ready(records, self.built({"src/price.py": PRICE}))
        self.assertIn(f"REFUSED: the pull request has no text yet. Next: write it in {(records / 'pull-request.md').as_posix()}", self.says("deliver", code=1))

    def test_the_branch_is_sent_the_saved_questions_filed_though_a_label_is_refused_and_the_checks_watched(self):
        records = self.begun()
        head = self.built({"src/price.py": PRICE})
        self.said_ready(records, head)
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n\n## How to see it running\n\n`sh start.sh`\n", encoding="utf-8")
        self.says("note", "saved", "a renewal by post", "no criterion of this slice asks it")
        self.says("note", "chose", "the region", "the plan names none")
        self.machine.label_taken = False
        said = self.says("deliver")
        self.assertEqual(self.machine.pushed, [["-q", "origin", "refs/heads/build/slice-001:refs/heads/build/slice-001"]])
        created = [words for words in self.machine.hosted if words[:2] == ["issue", "create"]]
        self.assertEqual(len(created), 1, "the label refused, the issue is opened without one")
        self.assertNotIn("--label", created[0])
        self.assertEqual(created[0][created[0].index("--title") + 1], "a renewal by post")
        opened = next(words for words in self.machine.hosted if words[:2] == ["pr", "create"])
        self.assertEqual(opened[opened.index("--title") + 1], "Renew a season ticket")
        body = (records / "body.md").read_text(encoding="utf-8")
        self.assertTrue(body.startswith("A subscriber renews and pays."))
        self.assertIn("## Filed for a later slice\n\n- https://example.org/issues/", body)
        self.assertIn("## Notes from the build of slice-001", body)
        self.assertIn("### Chosen where the plan was silent\n\n- the region: the plan names none", body)
        self.assertNotIn("left out of this text", body)
        self.assertIn("The pull request is opened: https://example.org/pull/7  (1 saved questions filed as issues)", said)
        self.assertIn(f"Green on {self.git('rev-parse', 'HEAD', where=self.copy)[:7]}: check passed. Merging is the owner's", said)
        self.says("deliver")
        self.assertEqual(len([words for words in self.machine.hosted if words[:2] == ["issue", "create"]]), 1, "no issue is opened twice")

    def delivered(self):
        records = self.begun()
        self.said_ready(records, self.built({"src/price.py": PRICE}))
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        return records, self.says("deliver")

    def test_the_slice_is_marked_built_and_its_boxes_checked_in_a_commit_of_its_own_so_that_the_merge_marks_them(self):
        # Seven real builds, to 2026-12-29: each merged with its slice still `chosen` and its box unchecked, for the next plan's session to mend.
        records = self.begun()
        first = self.built({"src/price.py": PRICE})
        self.said_ready(records, first)
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        said = self.says("deliver")
        self.assertIn("Slice 1 is marked built in planning/003_slices.md, and the box checked of renew-and-pay, refund-a-renewal, in a commit of its own: "
                      "merging the pull request is what marks it.", said)
        head = self.git("rev-parse", "HEAD", where=self.copy)
        self.assertEqual(self.git("rev-parse", "HEAD~1", where=self.copy), first)
        self.assertEqual(self.git("diff", "--name-only", first, head, where=self.copy).split(), ["planning/002_requirements.md", "planning/003_slices.md"])
        set_ = (self.copy / "planning" / "003_slices.md").read_text(encoding="utf-8")
        self.assertIn("| 1 | Renew a season ticket and pay for it | renew-and-pay, refund-a-renewal | nothing | built |", set_)
        self.assertIn("| 1 | open |", set_, "no other slice is touched")
        list_ = (self.copy / "planning" / "002_requirements.md").read_text(encoding="utf-8")
        self.assertIn("- [x] **renew-and-pay**", list_)
        self.assertIn("- [x] **refund-a-renewal**", list_)
        self.assertIn("- [ ] **see-what-is-not-renewed**", list_)
        self.assertIn("| nothing | chosen |", (self.owner / "planning" / "003_slices.md").read_text(encoding="utf-8"))
        self.assertEqual(json.loads((records / "delivered.json").read_text(encoding="utf-8"))["head"], head)
        again = self.says("deliver")
        self.assertNotIn("REFUSED", again, "ready's yes of the commit beneath the marks still stands")
        self.assertNotIn("marked built", again)
        self.assertEqual(self.git("rev-parse", "HEAD", where=self.copy), head, "nothing is marked twice")
        self.built({"src/price.py": PRICE + "\n"})
        self.assertIn("REFUSED", self.says("deliver", code=1), "a change to the code past the marks asks ready again")

    def test_a_box_stays_open_while_another_slice_of_its_requirement_is_not_built(self):
        set_, list_, whole = build.marked_texts("| # | Slice | Items | Builds on | State |\n|---|---|---|---|---|\n| 1 | One | `pay`, see | nothing | built |\n"
                                                "| 2 | Two | pay, refund-all | 1 | chosen |\n| 3 | Three | pay | 2 | open |\n| 4 | Four | refund | 2 | open |\n",
                                                "- [ ] **pay**: a\n- [ ] **refund-all**: b\n- [ ] **refund**: c\n* [ ] `see`: d\n", 2)
        self.assertIn("| 2 | Two | pay, refund-all | 1 | built |", set_)
        self.assertEqual(whole, ["refund-all"], "slice 3 of `pay` is not built")
        self.assertEqual(list_, "- [ ] **pay**: a\n- [x] **refund-all**: b\n- [ ] **refund**: c\n* [ ] `see`: d\n")

    def test_a_slice_with_a_criterion_noted_as_not_built_is_not_marked(self):
        records = self.begun()
        first = self.built({"src/price.py": PRICE})
        self.said_ready(records, first)
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        name = build.criteria(build.planned.load(str(self.folder)))[0]["name"]
        self.says("note", "not-built", name, "the provider's page was not reached")
        said = self.says("deliver")
        self.assertIn(f"Slice 1 is not marked built: 1 of its criteria are noted as not built ({name}).", said)
        self.assertEqual(self.git("rev-parse", "HEAD", where=self.copy), first)

    def test_a_slice_delivered_leaves_the_digest_of_its_build_in_the_plugins_data_folder_and_says_nothing_of_it(self):
        spec = importlib.util.spec_from_file_location("learn", HERE.parent / "learn" / "learn.py")
        learn = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(learn)
        records = self.begun()
        self.said_ready(records, self.built({"src/price.py": PRICE}))
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        self.says("note", "in-the-way", "a check refused a rule the plan never named", "three rounds")
        folder = learn.folder_of(self.top / "data", self.owner)
        folder.mkdir(parents=True)
        (folder / "events.jsonl").write_text(json.dumps({"at": "2026-12-20T10:00:00Z", "kind": "stop", "session": "s1", "where": "build",
                                                         "tree": self.copy.as_posix()}) + "\n", encoding="utf-8")
        said = self.says("deliver")
        digests = list((folder / "digests").glob("*.md"))
        self.assertEqual([path.name for path in digests], ["2026-12-20-slice-001-build.md"])
        self.assertIn("build, in-the-way: a check refused a rule the plan never named (three rounds)", digests[0].read_text(encoding="utf-8"))
        self.assertNotIn("digest", said)

    def test_notes_past_what_the_code_host_takes_are_cut_whole_by_what_matters_most_and_never_refused(self):
        # A real build, 2026-12-24: some 800 notes made the text longer than the code host takes, and the builder swapped the notes file to get through.
        records = self.begun()
        self.said_ready(records, self.built({"src/price.py": PRICE}))
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        with open(records / "notes.jsonl", "w", encoding="utf-8") as kept:
            for number in range(900):
                kept.write(json.dumps({"kind": "chose", "what": f"choice {number}", "why": "a reason of about a hundred characters, as a real one is, so that nine hundred of them run past the limit", "at": ""}) + "\n")
            kept.write(json.dumps({"kind": "looked-up", "what": "what the provider returns", "why": "its own page", "at": ""}) + "\n")
            kept.write(json.dumps({"kind": "set-aside", "what": "whether a seat may be given away", "why": "refunds wait on it", "at": ""}) + "\n")
            kept.write(json.dumps({"kind": "in-the-way", "what": "the check ran twice", "why": "four minutes", "at": ""}) + "\n")
        said = self.says("deliver")
        self.assertIn("The pull request is opened", said)
        body = (records / "body.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(body), build.MOST)
        self.assertGreater(len(body), build.MOST - 400, "as many as fit")
        self.assertLess(body.index("### Questions set aside for the owner\n\n- whether a seat may be given away"), body.index("### Where a script or a rule got in the way\n\n- the check ran twice"))
        self.assertLess(body.index("- the check ran twice"), body.index("- choice 0:"))
        self.assertNotIn("what the provider returns", body, "the last kind in the order is the first left out")
        kept_ = body.count("\n- choice ")
        self.assertRegex(body.strip().splitlines()[-1], rf'^{901 - kept_} notes are left out of this text for its length \({900 - kept_} under "Chosen where the plan was silent", '
                                                        r'1 under "Facts looked up"\): every note is kept on the builder\'s machine, in the build\'s records '
                                                        r"\(building/slice-001/notes\.md, in no commit\)\.$")
        self.assertEqual(len(build.notes_of(records)), 903, "the notes themselves are as they were")
        # And a text of the builder's own past the limit is cut and said, with the notes' line after it.
        (records / "pull-request.md").write_text("# Renew a season ticket\n\n" + "A line of the text.\n" * 5000, encoding="utf-8")
        self.says("deliver")
        body = (records / "body.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(body), build.MOST)
        self.assertIn("(The text is cut here for its length: the whole of it is pull-request.md in the build's records.)", body)
        self.assertIn("### Questions set aside for the owner\n\n- whether a seat may be given away", body)

    def test_a_red_check_is_the_builders_to_mend_and_names_no_other_script(self):
        records = self.begun()
        self.said_ready(records, self.built({"src/price.py": PRICE}))
        (records / "pull-request.md").write_text("Renew a season ticket\n\nA subscriber renews.\n", encoding="utf-8")
        self.machine.checks = [{"name": "check", "bucket": "fail", "link": "https://example.org/runs/1/job/2"}]
        with mock.patch.object(build.machinery, "steps_ran", lambda machine, gh, check: True), \
                mock.patch.object(build.machinery, "failing_lines", lambda machine, gh, check: "1 test failed"):
            said = self.says("deliver")
        self.assertIn("Red on", said)
        self.assertRegex(said.strip().splitlines()[-1], r"^Not green\. The failing lines are kept in .*red-1\.txt\. A red check is yours to mend, without asking: mend the code, commit, "
                                                        r".*build\.py\" ready planning/slice-001, then .*build\.py\" deliver planning/slice-001$")
        self.assertNotIn("conduct.py", said)


if __name__ == "__main__":
    unittest.main()


class Listening(unittest.TestCase):
    def test_the_ports_a_process_listens_on_are_read_with_the_host_each_answers(self):
        said = "p410\nf23\nn*:5173\nf24\nn*:5173\np512\nf9\nn127.0.0.1:3000\nf10\nn[::1]:3000\np600\nf4\nn[::]:8080\n"
        self.assertEqual(build.heard(said), {410: [("*", 5173)], 512: [("127.0.0.1", 3000), ("[::1]", 3000)], 600: [("[::]", 8080)]})
        self.assertEqual(build.heard(""), {})

    def test_a_port_is_open_to_other_devices_where_any_process_of_the_worktree_answers_every_address(self):
        with mock.patch.object(build, "running_in", lambda tree: [(410, False, "node"), (512, True, "python3"), (513, True, "sh")]), \
                mock.patch.object(build, "listening", lambda: {410: [("*", 5173)], 512: [("127.0.0.1", 3000), ("[::1]", 3000)], 9: [("*", 22)]}):
            self.assertEqual(build.served("."), [(3000, False), (5173, True)])
        with mock.patch.object(build, "running_in", lambda tree: None), mock.patch.object(build, "listening", lambda: {}):
            self.assertIsNone(build.served("."))


class Close(Deliver):
    """Six real builds, to 2026-12-29: their worktrees, branches and what they started were still on the machine after their pull requests had
    merged, and one build's records went with its worktree when that was removed by hand."""

    def merged(self, state="MERGED", head=None):
        head = head or self.git("rev-parse", "HEAD", where=self.copy)
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": state, "mergedAt": "2026-12-29T10:00:00Z", "headRefOid": head}))

    def kept(self):
        return build.allow.build_folder(self.top / "data", self.folder) / "records"

    def test_nothing_is_removed_while_the_pull_request_is_not_merged_or_the_code_host_does_not_say(self):
        self.delivered()
        self.merged("OPEN")
        self.assertIn("https://example.org/pull/7 is not merged (open): merging is the owner's, and nothing was removed.", self.says("close", code=1))
        self.machine.gh[("pr", "view")] = (1, "HTTP 502")
        self.assertIn("The code host did not say whether https://example.org/pull/7 is merged (HTTP 502): nothing was removed.", self.says("close", code=1))
        self.assertTrue((self.copy / "building" / self.name / "delivered.json").is_file())
        self.assertFalse(self.kept().exists())

    def test_closing_ends_with_the_line_that_begins_the_next_slices_planning_with_what_is_open_and_what_was_not_built(self):
        # The owner, 2026-12-31: when the build is done and cleaned up, give me the prompt for the next planning, with the issues that may be
        # bundled with the next slices.
        records, _said = self.delivered()
        self.says("note", "not-built", "put up: the script's own smoke run", "the host gives the address itself")
        opened = json.loads((records / "opened.json").read_text(encoding="utf-8"))
        (records / "opened.json").write_text(json.dumps({**opened, "issues": {"1": "https://example.org/issues/12"}}), encoding="utf-8")
        self.merged()
        self.machine.gh[("issue", "list")] = (0, json.dumps([{"number": 12, "title": "A removal met by a correction is told twice"}, {"number": 9, "title": "The month's page " + "is slow " * 12},
                                                             *({"number": number, "title": f"Older {number}"} for number in range(20, 29))]))
        last = self.says("close").strip().splitlines()[-1]
        self.assertTrue(last.startswith("/kd-dev-team:start plan the next slice. The build of slice-001 is merged and closed (https://example.org/pull/7). First go through what "
                                        "is open on the tracker: this build's own follow-ups (#12 A removal met by a correction is told twice); and the rest (#9 The month's page is slow"), last)
        self.assertIn("…; #20 Older 20;", last, "a long title is cut short")
        self.assertIn("#26 Older 26; and 2 more), and say of each whether the next slice takes it along, a later slice does, or it is mended apart. What this build did not build, "
                      "to place the same way: put up: the script's own smoke run. Then go on with the plan from stage to stage without stopping, and ask me only what is mine.", last)

    def test_where_the_tracker_does_not_answer_the_line_still_asks_for_what_is_open(self):
        self.delivered()
        self.merged()
        self.machine.gh[("issue", "list")] = (1, "HTTP 502")
        self.assertIn("First go through what is open on the tracker with me, and say of each whether", self.says("close").strip().splitlines()[-1])

    def test_what_is_kept_already_is_not_copied_again_so_a_second_close_goes_on(self):
        # A real build, 30 December 2026: a close that had kept the records and left the worktree ended in a traceback when run again
        # (permission denied on a read-only file already kept).
        source, into = self.top / "kept-from", self.top / "kept-into"
        self.lay({"notes.jsonl": "{}\n", "read/1/cold/session/record.jsonl": "{}\n"}, source)
        self.assertTrue(build.copied_whole(source, into))
        os.chmod(into / "notes.jsonl", 0o444)
        self.addCleanup(os.chmod, into / "notes.jsonl", 0o644)
        self.assertTrue(build.copied_whole(source, into))

    def test_a_build_never_delivered_is_not_closed(self):
        self.begun()
        self.assertIn("No pull request was opened from the build of slice-001: nothing is closed, and nothing was removed.", self.says("close", code=1))
        self.assertTrue(self.copy.is_dir())

    def test_a_merged_build_has_its_records_kept_then_its_worktree_and_branch_removed_and_says_so(self):
        records, _said = self.delivered()
        self.says("note", "chose", "the region", "the plan names none")
        (records / "screens").mkdir(exist_ok=True)
        (records / "screens" / "start.png").write_bytes(png(4, 4, (255, 255, 255)))
        self.lay({"building/slice-001/looks/one.txt": "seen\n"}, self.owner)
        # Six real closes, 2026-12-30: 0.3 to 1.5 GB kept a slice, nearly all of it the readers' clean copies and the pictures no finding names.
        self.lay({"read/1/looking/copy/node_modules/big.js": "x\n", "read/1/looking/copy/src/app.py": "x\n", "read/1/looking/session/record.jsonl": "{}\n",
                  "read/1/looking/out/findings.jsonl": json.dumps({"place": f"{records.as_posix()}/read/1/looking/out/work/pics/a.png, the mark"}) + "\n",
                  "read/1/looking/out/work/pics/a.png": "a\n", "read/1/looking/out/work/pics/b.png": "b\n", "read/read.json": "{}\n",
                  "read/2/copy/src/app.py": "x\n", "read/2/out/findings.jsonl": "work/kept.log\n", "read/2/out/work/kept.log": "k\n",
                  "read/2/out/work/dropped.log": "d\n"}, records)
        self.merged()
        said = self.says("close")
        kept = self.kept()
        self.assertEqual(sorted(path.relative_to(kept / "read").as_posix() for path in (kept / "read").rglob("*") if path.is_file()),
                         ["1/looking/out/findings.jsonl", "1/looking/out/work/pics/a.png", "1/looking/session/record.jsonl", "2/out/findings.jsonl",
                          "2/out/work/kept.log", "read.json"])
        self.assertIn("all but the readers' clean copies of the project and what they made while working that no finding names.", said)
        self.assertIn("The build of slice-001 is closed: https://example.org/pull/7 was merged on 2026-12-29T10:00:00Z.", said)
        self.assertIn(f"Kept: the build's records, in {kept.as_posix()}: all but", said)
        self.assertIn(f"Removed: the worktree {self.copy.as_posix()}; the local branch build/slice-001; building/slice-001 in the project's folder, kept with the records.", said)
        self.assertIn("Left: nothing of the build's on this machine. Nothing in your accounts was touched", said)
        self.assertFalse(self.copy.exists())
        self.assertFalse(self.copy.parent.exists(), "the folder of the builds goes with its last worktree")
        self.assertFalse((self.owner / "building" / "slice-001").exists())
        self.assertEqual(self.git("branch", "--list", "build/slice-001"), "")
        self.assertIn("the region", (kept / "notes.jsonl").read_text(encoding="utf-8"))
        self.assertTrue((kept / "screens" / "start.png").is_file())
        self.assertEqual((kept / "in-the-project" / "looks" / "one.txt").read_text(encoding="utf-8"), "seen\n")
        closed = json.loads((kept / "closed.json").read_text(encoding="utf-8"))
        self.assertEqual((closed["pull request"], closed["merged at"], closed["left"]), ("https://example.org/pull/7", "2026-12-29T10:00:00Z", []))
        # With nothing open on the tracker and nothing left unbuilt, the line to paste is the bare one.
        self.assertTrue(said.strip().endswith("as it is written:\n/kd-dev-team:start plan the next slice. The build of slice-001 is merged and closed "
                                              "(https://example.org/pull/7). Then go on with the plan from stage to stage without stopping, and ask me only what is mine."), said)
        self.assertRegex(closed["closed at"], r"^\d{4}-\d\d-\d\d")
        self.assertRegex(self.says("close"), r"^The build of slice-001 was closed on \d{4}-.*its records are in ")

    def test_a_worktree_with_work_in_no_commit_or_past_what_was_merged_is_left_and_named_with_its_records_kept(self):
        self.delivered()
        merged = self.git("rev-parse", "HEAD", where=self.copy)
        self.lay({"src/later.py": "x = 1\n"}, self.copy)
        self.merged()
        said = self.says("close")
        self.assertIn(f"Left: the worktree {self.copy.as_posix()}: 1 files in it are in no commit (the first: src/later.py). Next: what is left is looked at, then ", said)
        self.assertIn("Removed: nothing.", said)
        self.assertTrue((self.copy / "src" / "later.py").is_file())
        self.assertTrue((self.kept() / "delivered.json").is_file())
        self.built({"src/later.py": "x = 1\n"})
        self.merged(head=merged)
        said = self.says("close")
        self.assertRegex(said, r"Left: the worktree .*: its head \w{7} is not the commit that was merged \(" + merged[:7] + r"\)")
        self.assertTrue(self.copy.is_dir())
        self.assertNotEqual(self.git("branch", "--list", "build/slice-001"), "")

    @unittest.skipIf(os.name == "nt", "which processes work inside a folder is not asked on Windows")
    def test_what_the_build_left_running_in_the_worktree_is_stopped_and_this_session_is_not(self):
        self.delivered()
        left = subprocess.Popen([sys.executable, "-I", "-c", "import time; time.sleep(120)"], cwd=self.copy, start_new_session=True,
                                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.addCleanup(left.kill)
        self.merged()
        said = self.says("close")
        self.assertIn(f"process {left.pid}, left running in the worktree", said)
        self.assertIsNotNone(left.wait(timeout=20))
        self.assertFalse(self.copy.exists())
