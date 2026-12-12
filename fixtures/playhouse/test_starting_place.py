#!/usr/bin/env python3
"""Every starting place of the playhouse holds what came before its step, and nothing of that step or a later one. No model, no cost.

    python3 -I -m unittest -q

Each starting place is made here, by the exporter, on every push: git and Python only. What is proven of each:
its history is the plan and then one commit a step before it; each commit has the name the gate gave it in the VM
where the reference build was made; no object of a later step is in its repository at all, reachable or not; no file
of a later step is in its folder; nothing of a later step is in its register or beside it; what the build's scripts
derive is what they derive today from the plan as it stands; and the builder's own script opens the step there.
"""
import datetime
import importlib.util
import io
import os
import pathlib
import subprocess
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


place = load("starting_place", HERE / "starting_place.py")
builder = load("builder", ROOT / "build" / "builder.py")
start, register = builder.start, builder.register
SAID = place.steps()
STEPS = SAID["steps"]
LAST = len(STEPS)          # the last starting place: every step of the reference build before it
MADE = ["exists.md", "handover.md", "register.json", "register.md"]


class Inside(start.Machine):
    """A machine that says it is a VM: the builder's script refuses anywhere else, and here it is asked only what git answers."""

    def where(self):
        return "inside"


def git(dest, *arguments):
    done = subprocess.run(["git", "-C", str(dest), *arguments], env=place.environment(SAID), capture_output=True, check=True)
    return done.stdout.decode("utf-8", "replace").strip()


def objects(dest):
    """The name of every object the repository holds, whether anything leads to it or not."""
    return {line.split()[0] for line in git(dest, "cat-file", "--batch-all-objects", "--batch-check").splitlines()}


def reached(dest, commit):
    """The name of every object a commit leads to: itself, its trees and files, and all before it."""
    return {line.split()[0] for line in git(dest, "rev-list", "--objects", commit).splitlines()}


def files(dest, commit="HEAD"):
    return set(git(dest, "ls-tree", "-r", "--name-only", commit).splitlines())


def on_disk(dest):
    """Every file in the folder but git's own, by its path."""
    return {path.relative_to(dest).as_posix() for path in dest.rglob("*") if path.is_file() and ".git" not in path.relative_to(dest).parts}


def stamps(kept):
    return [(row["name"], each) for row in kept["rows"] for each in row["stamps"]]


class Places(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary.cleanup)
        cls.top = pathlib.Path(cls.temporary.name).resolve()
        cls.places = [cls.top / f"place-{number}" for number in range(LAST + 1)]
        cls.made = [place.export(number, dest) for number, dest in enumerate(cls.places)]
        cls.whole = cls.places[LAST]
        cls.names = [name for _what, name in cls.made[LAST]]        # the plan's commit, then each step's: a place of step N ends at names[N]
        cls.everything = objects(cls.whole)

    def each(self):
        for number, dest in enumerate(self.places):
            with self.subTest(step=number):
                yield number, dest

    def kept(self, dest):
        return register.load(dest / "building" / "slice-001" / "register.json")

    def later(self, number):
        """The objects of step `number` and of every later step: what the whole build holds that nothing before that step leads to."""
        return self.everything - reached(self.whole, self.names[number])

    def test_the_reference_build_has_steps_and_each_adds_objects_so_these_tests_can_fail(self):
        self.assertGreaterEqual(LAST, 3)
        self.assertEqual([step["step"] for step in STEPS], list(range(LAST)))
        for number in range(LAST):
            self.assertTrue(self.later(number) - self.later(number + 1), f"step {number} adds no object")
        self.assertEqual(self.later(LAST), set())

    def test_its_history_is_the_plan_then_a_commit_for_each_step_before_it_and_no_more(self):
        for number, dest in self.each():
            self.assertEqual(git(dest, "log", "--reverse", "--format=%H").splitlines(), self.names[:number + 1])
            self.assertEqual(git(dest, "log", "--reverse", "--format=%s").splitlines(), [SAID["plan"]["words"]] + [step["words"] for step in STEPS[:number]])
            self.assertEqual(git(dest, "for-each-ref", "--format=%(refname)").splitlines(), ["refs/heads/build/slice-001", "refs/heads/main"])
            self.assertEqual(git(dest, "symbolic-ref", "HEAD"), "refs/heads/build/slice-001")
            self.assertEqual(git(dest, "rev-parse", "main"), self.names[0])
            self.assertEqual(git(dest, "remote"), "")
            self.assertEqual(self.made[number], [("the plan", self.names[0])] + [(f"step {step['step']}", name) for step, name in zip(STEPS[:number], self.names[1:])])

    def test_each_commit_has_the_name_the_gate_gave_it_where_the_reference_build_was_made(self):
        self.assertEqual(self.names, [SAID["plan"]["commit"]] + [step["commit"] for step in STEPS])
        for number, dest in self.each():
            steps = self.kept(dest).get("steps", {})
            self.assertEqual({name: step["commit"] for name, step in steps.items()}, {str(step["step"]): step["commit"] for step in STEPS[1:number]})
            self.assertEqual({name: step["base"] for name, step in steps.items()}, {str(step["step"]): self.names[step["step"]] for step in STEPS[1:number]})

    def test_no_object_of_its_step_or_a_later_one_is_in_its_repository_reachable_or_not(self):
        for number, dest in self.each():
            held = objects(dest)
            self.assertEqual(held & self.later(number), set())
            self.assertEqual(held, reached(self.whole, self.names[number]))         # and nothing else: all that came before, and no more
            self.assertEqual(held, reached(dest, "HEAD"))

    def test_no_file_of_its_step_or_a_later_one_is_in_its_folder(self):
        for number, dest in self.each():
            self.assertEqual(git(dest, "status", "--porcelain"), "")
            self.assertEqual(on_disk(dest), files(dest) | {f"building/slice-001/{name}" for name in MADE})
            self.assertEqual(files(dest), files(self.whole, self.names[number]))
            wanted = {path.relative_to(HERE / "plan").as_posix(): path for path in (HERE / "plan").rglob("*") if path.is_file()}
            wanted.update({f"tests/{name}": HERE / name for name in place.HELPER})
            for step in STEPS[:number][-1:]:        # a step's folder is the whole project at its commit, but for the plan and the helper
                folder = place.REFERENCE / f"step-{step['step']}"
                wanted.update({path.relative_to(folder).as_posix(): path for path in folder.rglob("*") if path.is_file()})
            self.assertEqual(files(dest), set(wanted))
            for name, source in wanted.items():
                self.assertEqual((dest / name).read_bytes(), source.read_bytes(), name)

    def test_nothing_of_its_step_or_a_later_one_is_in_its_register(self):
        for number, dest in self.each():
            kept = self.kept(dest)
            self.assertEqual(set(kept.get("steps", {})), {str(step["step"]) for step in STEPS[1:number]})
            self.assertTrue(all(step["commit"] for step in kept.get("steps", {}).values()))
            self.assertEqual([(row, each["what"]) for row, each in stamps(kept) if int(each.get("step", number)) >= number], [])
            rows = {row["name"]: row for row in kept["rows"]}
            for step in STEPS[number:]:
                self.assertEqual([(name, rows[name]["stamps"]) for name in step["rows"] if rows[name]["stamps"]], [], f"a row of step {step['step']} is stamped")
            for step in STEPS[1:number]:
                self.assertTrue(all(rows[name]["stamps"] for name in step["rows"]), f"a row of step {step['step']} has no stamp")
            written = {name for name, entry in kept["entries"].items() if entry["value"]}
            self.assertEqual(written, {name for step in STEPS[:number] for name in step["entries"]})
            self.assertEqual(bool(kept["step 0"]), number > 0)

    def test_no_name_of_a_later_commit_object_or_file_is_written_beside_its_register(self):
        for number, dest in self.each():
            later = self.later(number)
            stack = (dest / "planning" / "slice-001" / "012_stack.md").read_text(encoding="utf-8")
            paths = {path for path in files(self.whole) - files(self.whole, self.names[number]) if path not in stack and path != start.ENTRIES}        # a name the plan itself writes is the plan's; the entries' file is named by the script, in every hand-over
            self.assertEqual(bool(later), number < LAST)
            for name in MADE:
                text = (dest / "building" / "slice-001" / name).read_text(encoding="utf-8")
                self.assertEqual([each for each in later if each in text or each[:7] in text], [], name)
                self.assertEqual([path for path in paths if path in text], [], name)

    def test_what_the_scripts_derive_is_what_they_derive_today_from_the_plan_as_it_stands(self):
        for number, dest in self.each():
            read = start.load(str(dest / "planning" / "slice-001"))
            kept = self.kept(dest)
            self.assertEqual(start.state(read, kept), "step 0 proven" if number else "started, step 0 not proven")
            found, wrong = start.rows(read)
            self.assertEqual((wrong, [row["name"] for row in kept["rows"]]), ([], [row["name"] for row in found]))
            self.assertTrue(all(row["mark"] == register.row_mark(row) for row in kept["rows"]))
            texts, _said = start.drawn(read, start.Machine(dest, place.environment(SAID)), "HEAD", kept)
            for name in MADE:
                self.assertEqual((dest / "building" / "slice-001" / name).read_text(encoding="utf-8"), texts[name], name)
            exists = texts["exists.md"]
            self.assertIn(start.STAMP % read["plan mark"], exists)
            listed = {line[3:-1] for line in exists.splitlines() if line.startswith("- `")}
            self.assertEqual(listed, files(dest) - {".gitignore"} - {name for name in files(dest) if name.startswith("planning/")})

    def test_the_builders_own_script_opens_the_step_there_and_step_0_is_proven_first(self):
        for number in range(LAST + 1):
            with self.subTest(step=number):
                dest = self.top / f"opened-{number}"
                place.export(number, dest)
                folder = str(dest / "planning" / "slice-001")
                held = {name for step in STEPS for name in step["rows"]}
                rows = STEPS[number]["rows"] if number < LAST else [next(row["name"] for row in self.kept(dest)["rows"] if row["name"] not in held)]
                said = io.StringIO()
                code = builder.main(["step", folder, str(max(number, 1)), *(rows or ["A936"])], said, Inside(dest, place.environment(SAID)))
                if number == 0:
                    self.assertEqual((code, said.getvalue()), (1, "- REFUSED: step 0 is not proven: no step is built on it until the start's `step0` command has proven it\n"))
                    continue
                self.assertEqual(code, 0, said.getvalue())
                self.assertIn(f"step {number} is open, from {self.names[number][:7]}: it holds {', '.join(rows)}.", said.getvalue())
                self.assertEqual(self.kept(dest)["steps"][str(number)]["base"], self.names[number])
                self.assertEqual(objects(dest), reached(self.whole, self.names[number]))         # opening it made no object

    def test_it_is_the_same_whatever_this_machines_own_git_is_set_to(self):
        home = self.top / "home"
        home.mkdir()
        (home / ".gitconfig").write_text("[user]\n\tname = Someone Else\n\temail = someone@else.example\n[core]\n\tautocrlf = true\n[commit]\n\tgpgsign = true\n"
                                         "[init]\n\tdefaultBranch = trunk\n", encoding="utf-8")
        mine = {"HOME": str(home), "USERPROFILE": str(home), "XDG_CONFIG_HOME": str(home / "none"), "GIT_AUTHOR_NAME": "Someone Else",
                "GIT_AUTHOR_DATE": "2020-02-02T02:02:02+02:00", "GIT_COMMITTER_DATE": "2020-02-02T02:02:02+02:00"}
        with mock.patch.dict(os.environ, mine):
            made = place.export(LAST, self.top / "elsewhere")
        self.assertEqual([name for _what, name in made], self.names)
        who = SAID["commits as"]
        at = int(datetime.datetime.fromisoformat(who["date"]).timestamp())
        self.assertEqual(git(self.top / "elsewhere", "log", "-1", "--format=%an <%ae> %at %cn <%ce> %ct"),
                         f"{who['name']} <{who['address']}> {at} {who['name']} <{who['address']}> {at}")

    def test_a_folder_that_holds_something_or_a_step_the_build_has_not_is_refused_and_nothing_is_made(self):
        full = self.top / "full"
        full.mkdir()
        (full / "mine.txt").write_text("mine\n", encoding="utf-8")
        for arguments, words in (([str(LAST), str(full)], "holds something already"), ([str(LAST + 1), str(self.top / "beyond")], f"there is no step {LAST + 1} to start"),
                                 (["two", str(self.top / "beyond")], "python3 -I starting_place.py N DEST"), ([], "python3 -I starting_place.py N DEST")):
            with self.subTest(arguments=arguments):
                said = io.StringIO()
                self.assertNotEqual(place.main(arguments, said), 0)
                self.assertIn(words, said.getvalue())
        self.assertEqual(sorted(path.name for path in full.iterdir()), ["mine.txt"])
        self.assertFalse((self.top / "beyond").exists())

    def test_the_command_says_each_commit_it_made(self):
        said = io.StringIO()
        self.assertEqual(place.main(["1", str(self.top / "said")], said), 0)
        self.assertEqual(said.getvalue().splitlines()[:2], [f"- the plan: {self.names[0]}", f"- step 0: {self.names[1]}"])
        self.assertIn("1 steps before it, and nothing of step 1 or later.", said.getvalue())


class TheFixture(unittest.TestCase):
    def test_each_step_is_kept_whole_without_the_plan_and_names_rows_no_other_step_names(self):
        seen = []
        for step in STEPS:
            folder = place.REFERENCE / f"step-{step['step']}"
            held = {path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file()}
            self.assertTrue(held, folder)
            self.assertEqual([name for name in held if name.startswith(("planning/", "building/", "data/")) or name in (".gitignore", *(f"tests/{each}" for each in place.HELPER))], [])
            self.assertTrue(step["words"].strip() and step["commit"])
            seen += step["rows"]
        self.assertEqual(len(seen), len(set(seen)))
        self.assertEqual(STEPS[0]["rows"], [])

    def test_the_helper_handed_to_a_builder_holds_no_line_the_fake_list_reads_as_a_fake(self):
        for name in place.HELPER:
            lines = (HERE / name).read_text(encoding="utf-8").splitlines()
            self.assertEqual([line for line in lines if builder.FAKING.search(line)], [], name)

    def test_each_steps_tests_read_the_entries_from_the_file_its_commit_holds_and_no_settings_shut_the_helper_out(self):
        for step in STEPS:
            folder = place.REFERENCE / f"step-{step['step']}"
            held = __import__("json").loads((folder / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]
            self.assertLessEqual({"start", "address"}, set(held), folder)
            for name in ("pyproject.toml", "check.sh"):
                self.assertNotIn("drive", (folder / name).read_text(encoding="utf-8"), f"{folder.name}/{name}")
            support = folder / "tests" / "support.py"
            if support.is_file():
                self.assertIn(".kd/entries.json", support.read_text(encoding="utf-8"))
                self.assertNotIn("SkipTest", support.read_text(encoding="utf-8"))

    def test_a_starting_place_has_a_name_to_commit_as_and_its_entries_are_the_registers(self):
        with tempfile.TemporaryDirectory() as top:
            dest = pathlib.Path(top) / "place"
            place.export(LAST, dest)
            self.assertEqual((git(dest, "config", "--local", "user.name"), git(dest, "config", "--local", "user.email")), (SAID["commits as"]["name"], SAID["commits as"]["address"]))
            kept = register.load(dest / "building" / "slice-001" / "register.json")
            self.assertEqual((dest / ".kd" / "entries.json").read_text(encoding="utf-8"), start.entries_text(kept))
            self.assertEqual((kept["from"], kept["step 0"]["base"], kept["step 0"]["commit"]), (SAID["plan"]["commit"], SAID["plan"]["commit"], STEPS[0]["commit"]),
                             "step 0's commit is said as the gate says it: made on the commit the branch was made from")
            self.assertTrue(all(kept["entries"][name]["proven"] for name in ("start", "address", "load", "test-one", "asserted", "errored")))
            place.export(0, dest.with_name("nothing-built"))
            kept = register.load(dest.with_name("nothing-built") / "building" / "slice-001" / "register.json")
            self.assertEqual((kept["from"], kept["step 0"]), (SAID["plan"]["commit"], None), "where nothing is built, the register says where the branch began, for step 0's gate")

    def test_the_register_is_kept_as_it_stood_when_each_step_but_the_first_began(self):
        kept = sorted(path.name for path in (place.REFERENCE / "building").iterdir())
        self.assertEqual(kept, [f"before-step-{number}.json" for number in range(1, LAST + 1)])


if __name__ == "__main__":
    unittest.main()
