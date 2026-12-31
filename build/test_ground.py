"""The ground (decision 162): what `build.py ground` says to ask the owner, their grant kept once for the project, a name looked at and a thing recorded
as made only as a read-only command showed it, the smoke test at the live address, what `ready` and `deliver` then say, and the startup report's
line for a product that went live at its merge. The outside service is a script in a temporary folder that keeps what it was told to make; the
script under test runs only the read-only commands it is given. Real git and the playhouse's real plan. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import subprocess
import sys
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tb = _load("test_build")
build, ground = tb.build, tb.build.ground_file
CLOUD = '''import json, pathlib, sys
"""A made-up cloud: `list` prints each name it holds, `show NAME` prints one, `create NAME` makes one."""
kept = pathlib.Path(__file__).with_name("held.json")
held = json.loads(kept.read_text()) if kept.exists() else []
verb, name = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "")
if verb == "list":
    print("\\n".join(f"{each}  running" for each in held) or "no apps")
elif verb == "show":
    print(f"{name}  running" if name in held else f"no app {name}")
    sys.exit(0 if name in held else 1)
elif verb == "create":
    held.append(name)
    kept.write_text(json.dumps(held))
'''
SMOKE = '''import os, sys
"""A made-up smoke test: what a person does first, at the address it is given."""
address = os.environ.get("SMOKE_ADDRESS", "")
print(f"opened {address}: " + ("the first page answered" if address.startswith("https://kd-play-web") else "nothing answered"))
sys.exit(0 if address.startswith("https://kd-play-web") else 1)
'''
GROUND = ["Service: Cloudhost, where the product runs", "Makes: an app; a database", "Name: kd-play (each thing named kd-play-<what>)",
          "Costs: 7.50 dollars a month (F18)", "Remove: cloudhost apps destroy kd-play-web kd-play-db --yes", "Free: cloudhost list",
          "Goes up: before the merge", "Guard: a spending cap of 10 dollars a month on the account"]
YES = "yes: make the Cloudhost app and database named kd-play, up to 7.50 dollars a month, the cap first"


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


class Outside(tb.Owner):
    """The owner's machine, where a command of the made-up cloud or the smoke test is run for real, in the folder and the environment it is given."""

    def shell(self, command, timeout=1800, at=None):
        if "kd-standin" in command:
            self.asked.append(command + (" (in the clean copy)" if at else ""))
            done = subprocess.run(command, shell=True, cwd=at or self.project, env=self.environ, capture_output=True)
            return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")
        return super().shell(command, timeout, at)


class Grounded(tb.Building):
    """The playhouse's plan, its stack given a ground (`lines`, or None for one drawn before the ground was asked)."""
    machine_ = Outside
    lines = GROUND

    def setUp(self):
        super().setUp()
        self.shots, self.across = {}, 360
        patched = mock.patch.object(build.machinery, "capture", tb.Screens.capture.__get__(self))      # the browser, as the screens' own tests stand it in
        patched.start()
        self.addCleanup(patched.stop)
        standin = self.top / "kd-standin"
        standin.mkdir()
        (standin / "cloud.py").write_text(CLOUD, encoding="utf-8")
        (standin / "smoke.py").write_text(SMOKE, encoding="utf-8")
        self.cloud = f'"{sys.executable}" "{(standin / "cloud.py").as_posix()}"'
        self.smoke = f'"{sys.executable}" "{(standin / "smoke.py").as_posix()}"'
        loaded = build.planned.load

        def load(folder):
            read = loaded(folder)
            sections = dict(read["stacked_"]["sections"])
            if self.lines is not None:
                sections[build.planned.stack.GROUND] = [line.replace("cloudhost list", self.cloud + " list") for line in self.lines]
                sections["commands"] = [*sections.get("commands", []), "- deploy: cloudhost deploy", f"- smoke: {self.smoke}"]
            return {**read, "stacked_": {**read["stacked_"], "sections": sections}}
        patched = mock.patch.object(build.planned, "load", load)
        patched.start()
        self.addCleanup(patched.stop)

    @property
    def ground_md(self):
        return self.copy / "planning" / ground.FILE

    def make(self, name):
        subprocess.run(f"{self.cloud} create {name}", shell=True, check=True)


class NotPlanned(Grounded):
    lines = None

    def test_a_plan_drawn_before_the_ground_was_asked_says_so_records_nothing_and_ready_asks_nothing_of_it(self):
        self.begun()
        said = self.says("ground")
        self.assertIn("The ground of slice-001 is not planned: its stack was drawn before the ground was asked.", said)
        self.assertIn("Anything outside this machine is then asked of the owner first, by name, as \"How we treat what is the owner's\" says", said)
        self.assertIn("REFUSED: the plan of slice-001 names no ground", self.says("ground", "yes", YES, code=1))
        self.assertFalse(self.ground_md.exists())
        self.assertNotIn("== put up", self.says("ready"))


class Asked(Grounded):
    def test_the_ground_is_said_for_the_owner_in_one_message_with_the_two_lines_for_a_refused_command_once(self):
        self.begun()
        said = self.says("ground")
        self.assertIn("- at Cloudhost: an app and a database, each named kd-play; up to 7.50 dollars a month (F18); made first, the guard: a spending cap of 10 "
                      "dollars a month on the account; all of it removed with `cloudhost apps destroy kd-play-web kd-play-db --yes`; the product goes up there "
                      "before the merge, and you try it at its address\n", said)
        self.assertIn("In all: up to 7.50 a month.", said)
        self.assertIn('build.py" ground planning/slice-001 yes "THEIR WORDS"', said)
        self.assertEqual(said.count("it is not got done another way"), 1)
        self.assertIn("the owner either says in their own words, naming it, that they want it done, or runs the one line themselves", said)
        self.assertIn("Recorded so far (planning/ground.md): no yes, no name looked at, nothing made.", said)
        kept = ground.records(self.ground_md)
        self.assertEqual([each["kind"] for each in kept], ["planned"], "what the plan names is written once, for the slice")
        self.assertEqual(kept[0]["up"], "before the merge")

    def test_a_yes_is_kept_with_its_date_only_in_words_that_name_it_and_never_asked_again(self):
        self.begun()
        self.assertIn("REFUSED: their words name none of it", self.says("ground", "yes", "yes, go ahead", code=1))
        self.assertIn("REFUSED", self.says("ground", "yes", "make Cloudhost things, token=abc123", code=1))
        said = self.says("ground", "yes", YES)
        self.assertIn("Kept, with today's date, as the owner's grant for the project", said)
        grant = [each for each in ground.records(self.ground_md) if each["kind"] == "yes"]
        self.assertEqual(grant[0]["words"], YES)
        self.assertIn("Cloudhost: a database", grant[0]["covers"])
        self.assertIn(f'"{YES}"', self.ground_md.read_text(encoding="utf-8"))
        self.assertIn("Nothing of it goes beyond what is granted: it is not asked again.", self.says("ground"))
        self.assertIn("Nothing to grant", self.says("ground", "yes", YES))
        self.assertEqual(len([each for each in ground.records(self.ground_md) if each["kind"] == "yes"]), 1)

    def test_a_later_slice_is_asked_only_for_what_it_adds(self):
        self.begun()
        # An earlier slice's grant, as its merged build left it in the project's ground file.
        ground.keep(self.ground_md, [{"kind": "yes", "slice": "slice-000", "at": "2026-12-01", "words": "the Cloudhost app kd-play-web, 9 dollars",
                                      "covers": ["Cloudhost: an app", "Cloudhost: everything named kd-play", "Cloudhost: up to 9 a month",
                                                 "Cloudhost: the product put up before the merge"]}])
        said = self.says("ground")
        self.assertIn('Granted already for the project: 2026-12-01, for slice-000: "the Cloudhost app kd-play-web, 9 dollars"', said)
        self.assertIn("This slice adds, and only this is asked: Cloudhost: a database\n", said)
        self.says("ground", "yes", "yes, the Cloudhost database too")
        self.assertEqual([each["covers"] for each in ground.records(self.ground_md) if each["kind"] == "yes"][-1], ["Cloudhost: a database"])


class Made(Grounded):
    def test_a_name_is_looked_at_with_the_builders_read_only_command_and_one_taken_stops(self):
        self.begun()
        said = self.says("ground", "free", "kd-play-web", f"{self.cloud} list")
        self.assertIn(f"Not among what `{self.cloud} list` listed", said)
        self.assertIn("evidence that the name was free then, not proof", said)
        self.make("kd-play-db")
        said = self.says("ground", "free", "kd-play-db", f"{self.cloud} list", code=1)
        self.assertIn("Taken: ", said)
        self.assertIn("A name already taken is the owner's: stop", said)
        looked = [each for each in ground.records(self.ground_md) if each["kind"] == "free"]
        self.assertEqual([(each["name"], each["seen"]) for each in looked], [("kd-play-web", False), ("kd-play-db", True)])
        self.assertIn("REFUSED: web does not carry the ground's one name (kd-play)", self.says("ground", "free", "web", f"{self.cloud} list", code=1))
        self.assertIn("is no read-only command", self.says("ground", "free", "kd-play-x", f"{self.cloud} create kd-play-x", code=1))
        self.assertNotIn("kd-play-x", (self.top / "kd-standin" / "held.json").read_text(encoding="utf-8"), "the script made nothing")

    def test_a_thing_is_recorded_as_made_only_on_the_owners_yes_and_as_its_check_shows_it(self):
        self.begun()
        self.make("kd-play-web")
        show = f"{self.cloud} show kd-play-web"
        said = self.says("ground", "made", "an app", "kd-play-web", show, code=1)
        self.assertIn("REFUSED: no yes of the owner's on record covers", said)
        self.assertIn("If it is made already, say so to the owner now", said)
        self.says("ground", "yes", YES)
        self.assertIn("REFUSED: `", self.says("ground", "made", "a database", "kd-play-db", f"{self.cloud} show kd-play-db", code=1))
        self.assertIn("REFUSED: web does not carry", self.says("ground", "made", "an app", "web", f"{self.cloud} show web", code=1))
        self.says("ground", "free", "kd-play-cap", f"{self.cloud} list")
        self.make("kd-play-cap")
        said = self.says("ground", "made", "guard: a spending cap of 10 dollars", "kd-play-cap", f"{self.cloud} show kd-play-cap")
        self.assertNotIn("No look at whether", said)
        said = self.says("ground", "made", "an app", "kd-play-web", show)
        self.assertIn("Recorded as made: an app, kd-play-web, at Cloudhost", said)
        self.assertIn("No look at whether kd-play-web was free is recorded before it was made", said)
        text = self.ground_md.read_text(encoding="utf-8")
        self.assertIn(f"an app, kd-play-web, at Cloudhost: `{show}` ended 0 and printed it (\"kd-play-web  running\"): it was there when looked at", text)
        self.assertIn("are evidence that it was there when looked at, not proof", text)
        self.assertIn("## To remove all of it\n\n- at Cloudhost: `cloudhost apps destroy kd-play-web kd-play-db --yes`", text)

    def test_a_thing_made_before_the_guard_is_said(self):
        self.begun()
        self.says("ground", "yes", YES)
        self.make("kd-play-web")
        said = self.says("ground", "made", "an app", "kd-play-web", f"{self.cloud} show kd-play-web")
        self.assertIn("The ground says the guard on money is made first at Cloudhost, and none is recorded", said)


class ByHand(Grounded):
    def test_what_was_written_by_hand_is_kept_when_the_file_is_drawn_again_and_a_look_writes_nothing(self):
        # Three real builds, 29 and 30 December 2026: `ground`, run only to read what to ask, drew the file again and dropped the owner's note.
        self.begun()
        self.says("ground")
        drawn = self.ground_md.read_text(encoding="utf-8")
        note = "Update, by the owner: the first host was given up on the 28th; the site runs elsewhere since."
        self.ground_md.write_text(drawn.replace("\n## Granted by the owner", "\n" + note + "\n\n## Granted by the owner", 1), encoding="utf-8")
        before = self.ground_md.stat().st_mtime_ns
        self.says("ground")
        self.assertEqual(self.ground_md.stat().st_mtime_ns, before, "a look with nothing to record writes nothing")
        self.says("ground", "yes", YES)
        text = self.ground_md.read_text(encoding="utf-8")
        self.assertIn("## Written by hand\n\n" + note + "\n", text)
        self.assertLess(text.index(note), text.index("## Granted by the owner"))
        self.says("ground", "free", "kd-play-db", f"{self.cloud} list")
        text = self.ground_md.read_text(encoding="utf-8")
        self.assertEqual((text.count(note), text.count("## Written by hand")), (1, 1), "kept once, however often the file is drawn")
        self.assertEqual(len([each for each in ground.records(self.ground_md) if each["kind"] == "yes"]), 1)


class Smoke(Grounded):
    def address(self):
        self.says("ground", "yes", YES)
        self.make("https://kd-play-web.cloudhost.example")
        self.says("ground", "made", "the address", "https://kd-play-web.cloudhost.example", f"{self.cloud} show https://kd-play-web.cloudhost.example")

    def test_with_no_address_recorded_it_cannot_run(self):
        self.begun()
        self.assertIn("no address of the product is recorded in", self.says("smoke", code=1))

    def test_the_smoke_test_runs_at_the_recorded_address_on_a_clean_copy_and_ready_asks_for_it_before_the_merge(self):
        records = self.begun()
        head = tb.Ready.all_held(self, records)
        self.machine.report = tb.tool_report([tb.mutant(2, "Killed", killed=["1"])])
        said = self.says("ready")
        self.assertIn("== put up", said)
        self.assertIn("the product is not put up and tried at its address: no smoke test passed of this commit", said.strip().splitlines()[-1])
        self.address()
        self.git("add", "--", "planning/ground.md", where=self.copy)
        self.git("commit", "-q", "-m", "What was made", where=self.copy)
        said = self.says("smoke")
        self.assertIn("The smoke test (`", said)
        self.assertIn("at https://kd-play-web.cloudhost.example (as the ground file records it), on a clean copy of", said)
        self.assertIn("passed", said)
        self.assertTrue(any("smoke.py" in each and "(in the clean copy)" in each for each in self.machine.asked))
        runs = ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")
        self.assertEqual((runs[-1]["passed"], runs[-1]["commit"], runs[-1]["merged"]), (True, build.head_of(self.machine.within(self.copy)), False))
        self.assertTrue(self.says("ready").strip().splitlines()[-1].startswith("Yes, of"))
        # A smoke test of a commit stands where only the ground file changed since.
        self.says("ground", "free", "kd-play-db", f"{self.cloud} list")
        self.git("add", "--", "planning/ground.md", where=self.copy)
        self.git("commit", "-q", "-m", "A name looked at", where=self.copy)
        self.assertTrue(self.says("ready").strip().splitlines()[-1].startswith("Yes, of"))
        self.built({"src/seats.py": "SEATS = 4\n"}, "More of the product")
        self.assertIn("no smoke test passed of this commit", self.says("ready").strip().splitlines()[-1])
        del head

    def test_an_address_given_with_the_command_is_used_kept_on_this_machine_and_written_in_no_file_of_the_project(self):
        # Six real builds, 28 to 31 December 2026: the product was up and its smoke test passed by hand, and the script's own run could not be
        # made. A host that names what it makes gives an address without the ground's one name; the test of a product of two sites needs two.
        self.begun()
        said = self.says("smoke", "https://kd-play-web.elsewhere.example/", "SMOKE_PAGES=https://pages.elsewhere.example")
        self.assertIn("at https://kd-play-web.elsewhere.example/ (given with the command, and kept on this machine for the project's next smoke test (in no "
                      "file of the project)), on a clean copy of", said)
        self.assertIn("with nothing set but that address and SMOKE_PAGES: passed.", said)
        self.assertEqual(self.git("status", "--porcelain", where=self.copy), "", "nothing of it is written in the worktree")
        run = ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")[-1]
        self.assertEqual((run["address"], run["also given"], run["passed"]), ("https://kd-play-web.elsewhere.example/", ["SMOKE_PAGES"], True))
        self.assertIn("(as last given with the command, kept on this machine), on a clean copy of", self.says("smoke"))
        self.assertIn("build.py smoke SLICE [ADDRESS [NAME=ADDRESS ...]]", self.says("smoke", "not an address", code=2))
        self.assertIn("a value reads as a secret", self.says("smoke", "https://kd-play-web.example/?key=sk_live_" + "4eC39HqLyjWDarjtT1zdp7dc", code=1))

    def test_with_no_address_at_all_it_says_how_one_is_given_with_the_command(self):
        self.begun()
        self.assertIn('give them with the command: python3 -I "', self.says("smoke", code=1))

    def test_a_failing_smoke_test_is_said_and_kept_and_a_not_built_note_of_the_putting_up_lets_ready_say_yes(self):
        records = self.begun()
        tb.Ready.all_held(self, records)
        self.machine.report = tb.tool_report([tb.mutant(2, "Killed", killed=["1"])])
        self.says("ground", "yes", YES)
        self.make("https://kd-play-old.cloudhost.example")
        self.says("ground", "made", "the address", "https://kd-play-old.cloudhost.example", f"{self.cloud} show https://kd-play-old.cloudhost.example")
        said = self.says("smoke")
        self.assertIn("FAILED", said)
        self.assertIn("nothing answered", said)
        self.assertFalse(ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")[-1]["passed"])
        self.assertEqual([json.loads(line)["passed"] for line in (records / "smoke.jsonl").read_text(encoding="utf-8").splitlines()], [False],
                         "and in the build's records, where the digest of the run reads it")
        self.git("add", "--", "planning/ground.md", where=self.copy)
        self.git("commit", "-q", "-m", "What was made", where=self.copy)
        self.says("note", "not-built", "put up: the deploy to Cloudhost", "this session's permissions refused `cloudhost deploy`; the owner runs it")
        self.assertTrue(self.says("ready").strip().splitlines()[-1].startswith("Yes, of"))


class AtTheMerge(Grounded):
    lines = [line.replace("before the merge", "at the merge") for line in GROUND]

    def test_ready_asks_no_smoke_deliver_says_it_comes_after_the_merge_and_the_report_says_so_until_it_passes(self):
        records = self.begun()
        tb.Ready.all_held(self, records)
        self.machine.report = tb.tool_report([tb.mutant(2, "Killed", killed=["1"])])
        self.says("ground")
        self.git("add", "--", "planning/ground.md", where=self.copy)
        self.git("commit", "-q", "-m", "The ground", where=self.copy)
        said = self.says("ready")
        self.assertNotIn("== put up", said)
        self.assertTrue(said.strip().splitlines()[-1].startswith("Yes, of"), said)
        (records / "pull-request.md").write_text("# Renew a season ticket\n\nA subscriber renews and pays.\n", encoding="utf-8")
        with mock.patch.object(build.machinery, "sleep", lambda seconds: None):
            said = self.says("deliver")
        self.assertIn("The product goes live when this pull request is merged: its smoke test is run after the merge, at the live address: "
                      'python3 -I "', said)
        self.assertIn('build.py" smoke planning/slice-001', said)
        # Merged: the project's own folder holds the ground file as the build committed it.
        self.assertEqual(ground.live(self.owner / "planning", "planning", self.top / "data"), [], "not merged yet")
        self.git("merge", "-q", "--squash", "build/slice-001")
        self.git("commit", "-q", "-m", "The build of slice 1")
        lines = ground.live(self.owner / "planning", "planning", self.top / "data")
        self.assertEqual(len(lines), 1)
        self.assertRegex(lines[0], r"^- slice-001 went live when its build's pull request was merged, and its smoke test has not passed at the live address since: "
                                   r"python3 -I \".*build\.py\" smoke planning/slice-001$")
        self.says("ground", "yes", YES)
        self.make("https://kd-play-web.cloudhost.example")
        self.says("ground", "made", "the address", "https://kd-play-web.cloudhost.example", f"{self.cloud} show https://kd-play-web.cloudhost.example")
        self.assertIn("passed", self.says("smoke"))
        self.assertTrue(ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")[-1]["merged"])
        self.assertEqual(ground.live(self.owner / "planning", "planning", self.top / "data"), [])


class NoRecordInTheGroundFile(Grounded):
    lines = [line.replace("before the merge", "at the merge") for line in GROUND]

    def test_a_smoke_test_after_the_pull_request_merged_is_one_after_the_merge_though_the_ground_file_records_nothing_of_the_slice(self):
        # A real build, 31 December 2026: nothing of the slice could be recorded in the ground file, so it never counted as merged and its
        # close waited for a smoke test "since the merge" for ever.
        records = self.begun()
        (records / "delivered.json").write_text(json.dumps({"url": "https://example.org/pull/7"}), encoding="utf-8")
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "OPEN"}))
        self.says("smoke", "https://kd-play-web.elsewhere.example")
        self.assertFalse(ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")[-1]["merged"])
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "MERGED", "mergedAt": "2026-12-29T10:00:00Z"}))
        self.says("smoke")
        self.assertTrue(ground.smoked(self.top / "data", self.owner / "planning" / "slice-001")[-1]["merged"])


class Begin(Grounded):
    def test_begin_gives_six_shared_pages_and_the_ground_file_to_read_where_there_is_one(self):
        ground.keep(self.owner / "planning" / ground.FILE, [{"kind": "yes", "slice": "slice-000", "at": "2026-12-01", "words": "the Cloudhost app",
                                                             "covers": ["Cloudhost: an app"]}])
        self.commit("An earlier build's ground")
        said = self.says("begin", "--yes")
        pages = said[said.index("The shared pages"):said.index("The plan, read whole")]
        self.assertEqual(pages.count("\n- "), 6, "the slice has screens: how we build a screen is among them")
        for page in ("how-we-treat-what-is-the-owners.md", "how-we-build-a-screen.md", "how-we-report.md"):
            self.assertIn(page, pages)
        self.assertIn(f"- {(self.copy / 'planning' / 'ground.md').as_posix()} (", said)
        self.assertIn("what earlier builds made in the owner's accounts and what the owner granted: read before anything is made outside this machine", said)


if __name__ == "__main__":
    unittest.main()
