#!/usr/bin/env python3
"""Every starting place of the playhouse holds what came before its step, and nothing of that step or a later one. No model, no cost.

    python3 -I -m unittest -q

Each starting place is made here, by the exporter, on every push: git and Python only. What is proven of each:
its history is the plan and then one commit a step before it; each commit has the name the gate gave it in the VM
where the reference build was made; no object of a later step is in its repository at all, reachable or not; no file
of a later step is in its folder; nothing of a later step is in its register or beside it; what the build's scripts
derive is what they derive today from the plan as it stands; and the builder's own script opens the step there.

And of a place made otherwise (`Varied`): the variant with a gap is the fixture's plan but for the one thing taken out, passes planning's own
checks, and has a register with its own commits' names and nothing stale; a place at another port writes the reference build's port nowhere.
"""
import datetime
import importlib.util
import io
import json
import os
import pathlib
import shutil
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
plan_tests = load("test_plan", HERE / "test_plan.py")       # what the fixture's plan is held to, asked of a variant's plan too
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
            # Where nothing is built yet, each state's sentences are drawn and in no commit, as the start puts them: step 0's gate commits them.
            self.assertEqual(git(dest, "status", "--porcelain", "--untracked-files=all"), "" if number else f"?? {start.SHOWN_WORDS}")
            self.assertEqual(on_disk(dest), files(dest) | {f"building/slice-001/{name}" for name in MADE} | (set() if number else {start.SHOWN_WORDS}))
            self.assertEqual(files(dest), files(self.whole, self.names[number]))
            wanted = {path.relative_to(HERE / "plan").as_posix(): path for path in (HERE / "plan").rglob("*") if path.is_file()}
            wanted.update({f"tests/{name}": place.HELPER_FROM / name for name in place.HELPER})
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
            paths = {path for path in files(self.whole) - files(self.whole, self.names[number]) if path not in stack and not path.startswith(start.DRAWN)}        # a name the plan itself writes is the plan's; what the scripts draw is named by them, in every hand-over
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
            self.assertEqual(listed, files(dest) - {".gitignore"} - {name for name in files(dest) if name.startswith(("planning/", start.DRAWN))})
            self.assertEqual((dest / start.SHOWN_WORDS).read_text(encoding="utf-8"), start.shown_words(read), "each state's sentences, as the script draws them")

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

    def test_what_the_product_keeps_in_the_registers_data_folder_is_passed_over_by_git_from_the_step_that_names_it(self):
        for number, dest in self.each():
            data = self.kept(dest)["entries"].get("data", {}).get("value", "").strip().strip("/")
            self.assertEqual(bool(data), number > 1, "the data entry is written by step 1")
            stored = dest / (data or "data") / "renewals.jsonl"
            stored.parent.mkdir(exist_ok=True)
            stored.write_text('{"payment": "refused"}\n', encoding="utf-8")
            try:
                self.assertEqual(git(dest, "status", "--porcelain", "--untracked-files=all"),
                                 "\n".join(([] if number else [f"?? {start.SHOWN_WORDS}"]) + ([] if data else [f"?? {stored.relative_to(dest).as_posix()}"])))
                self.assertEqual((dest / ".gitignore").read_bytes(), (HERE / "plan" / ".gitignore").read_bytes(), "the plan's commit is not changed for it")
            finally:
                shutil.rmtree(stored.parent)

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


class Varied(unittest.TestCase):
    """A starting place made with one thing taken out of the plan, or at a port of its own, or both."""

    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary.cleanup)
        cls.top = pathlib.Path(cls.temporary.name).resolve()
        cls.plain, cls.gap, cls.moved, cls.both = (cls.top / name for name in ("plain", "gap", "moved", "both"))
        cls.names = {dest: [name for _what, name in place.export(2, dest, variant, port)]
                     for dest, variant, port in ((cls.plain, None, None), (cls.gap, "gap", None), (cls.moved, None, 8460), (cls.both, "gap", "8461"))}

    def differing(self, dest):
        """The files a place holds that the plain place of the same step holds otherwise."""
        self.assertEqual(files(dest), files(self.plain))
        return sorted(name for name in files(dest) if (dest / name).read_bytes() != (self.plain / name).read_bytes())

    def kept(self, dest):
        return register.load(dest / "building" / "slice-001" / "register.json")

    def test_the_gap_is_the_fixtures_plan_but_for_the_one_thing_taken_out_which_is_said_nowhere_in_it(self):
        self.assertEqual(self.differing(self.gap), sorted({path for path, _old, _new in place.VARIANTS["gap"]["swaps"]}))
        for path, old, new in place.VARIANTS["gap"]["swaps"]:
            self.assertNotIn(old, (self.gap / path).read_text(encoding="utf-8"), path)
            self.assertEqual((self.gap / path).read_text(encoding="utf-8").count(new), 1, path)
        back = {path: (self.gap / path).read_text(encoding="utf-8") for path, _old, _new in place.VARIANTS["gap"]["swaps"]}
        for path, old, new in place.VARIANTS["gap"]["swaps"]:
            back[path] = back[path].replace(new, old)
        for path, text in back.items():        # each sentence put back, the file is the fixture's: nothing else was taken out
            self.assertEqual(text.encode("utf-8"), (self.plain / path).read_bytes(), path)
        said = [name for name in on_disk(self.gap) if "return_to" in (self.gap / name).read_text(encoding="utf-8", errors="replace")]
        self.assertEqual(said, [], "the name the plan no longer gives is written somewhere a builder reads")
        self.assertIn("return_to", (self.plain / place.PAYMENTS).read_text(encoding="utf-8"))

    def test_a_place_made_otherwise_has_the_same_history_under_names_of_its_own_and_a_register_that_says_those(self):
        for dest in (self.gap, self.moved, self.both):
            with self.subTest(place=dest.name):
                names = self.names[dest]
                self.assertEqual(git(dest, "log", "--reverse", "--format=%H").splitlines(), names)
                self.assertEqual(git(dest, "log", "--reverse", "--format=%s").splitlines(), git(self.plain, "log", "--reverse", "--format=%s").splitlines())
                self.assertEqual(git(dest, "status", "--porcelain"), "")
                fixtures = [SAID["plan"]["commit"], *(step["commit"] for step in STEPS)]
                self.assertEqual(set(names[(1 if dest == self.moved else 0):]) & set(fixtures), set())
                kept = self.kept(dest)
                self.assertEqual((kept["from"], kept["step 0"]["base"], kept["step 0"]["commit"], kept["step 0"]["head"]), (names[0], names[0], names[1], names[1]))
                self.assertEqual({number: (step["base"], step["commit"]) for number, step in kept["steps"].items()}, {"1": (names[1], names[2])})
                for name in MADE:
                    text = (dest / "building" / "slice-001" / name).read_text(encoding="utf-8")
                    self.assertEqual([each for each in fixtures if each not in names and (each in text or each[:7] in text)], [], name)

    def test_nothing_in_a_place_made_otherwise_is_stale_and_the_builders_script_opens_step_2_there_both_ways(self):
        for dest in (self.gap, self.moved, self.both):
            read = start.load(str(dest / "planning" / "slice-001"))
            kept = self.kept(dest)
            self.assertEqual(start.state(read, kept), "step 0 proven")
            self.assertTrue(all(row["mark"] == register.row_mark(row) for row in kept["rows"]))
            self.assertEqual([len(row["stamps"]) for row in kept["rows"]], [len(row["stamps"]) for row in self.kept(self.plain)["rows"]], "a row lost what was recorded of it")
            texts, _said = start.drawn(read, start.Machine(dest, place.environment(SAID)), "HEAD", kept)
            for name in MADE:
                self.assertEqual((dest / "building" / "slice-001" / name).read_text(encoding="utf-8"), texts[name], name)
            self.assertEqual((dest / ".kd" / "entries.json").read_text(encoding="utf-8"), start.entries_text(kept))
            for way in ([], ["--batch"]):
                with self.subTest(place=dest.name, way=way):
                    copy = self.top / f"opened-{dest.name}-{len(way)}"
                    shutil.copytree(dest, copy)
                    said = io.StringIO()
                    code = builder.main(["step", str(copy / "planning" / "slice-001"), "2", *way, *STEPS[2]["rows"]], said, Inside(copy, place.environment(SAID)))
                    self.assertEqual(code, 0, said.getvalue())
                    self.assertIn(f"step 2 is open, from {self.names[dest][2][:7]}: it holds {', '.join(STEPS[2]['rows'])}.", said.getvalue())

    def test_a_place_at_another_port_writes_the_reference_builds_port_nowhere_and_changes_nothing_else(self):
        was = place.reference_port()
        self.assertIn(was, (self.plain / "playhouse" / "__main__.py").read_text(encoding="utf-8"))
        for dest, port, more in ((self.moved, "8460", []), (self.both, "8461", sorted({path for path, _old, _new in place.VARIANTS["gap"]["swaps"]}))):
            with self.subTest(place=dest.name):
                self.assertEqual(self.differing(dest), sorted([".kd/entries.json", "playhouse/__main__.py", *more]))
                for name in on_disk(dest):
                    text = (dest / name).read_text(encoding="utf-8", errors="replace")
                    self.assertEqual(place.at_port(text, "1"), text, f"{name} still writes the reference build's port")
                self.assertEqual((dest / "playhouse" / "__main__.py").read_text(encoding="utf-8"),
                                 (self.plain / "playhouse" / "__main__.py").read_text(encoding="utf-8").replace(was, port))
                entry = self.kept(dest)["entries"]["address"]
                self.assertEqual((entry["value"], bool(entry["proven"])), (f"http://127.0.0.1:{port}", True))
                self.assertEqual(self.kept(dest)["entries"]["load"], self.kept(self.plain)["entries"]["load"])

    def test_a_number_that_only_holds_the_ports_figures_is_left_alone(self):
        was = place.reference_port()
        text = f"at 127.0.0.1:{was}, ({was}) and port={was}; not 1{was}, {was}0, a{was}, {was}.5 or sha256:{was}abc"
        self.assertEqual(place.at_port(text, 9000), f"at 127.0.0.1:9000, (9000) and port=9000; not 1{was}, {was}0, a{was}, {was}.5 or sha256:{was}abc")

    def test_the_variants_plan_passes_plannings_own_checks_as_the_fixtures_does(self):
        class TheVariantsPlan(plan_tests.ThePlan):
            @classmethod
            def setUpClass(inner):
                inner.temporary = tempfile.TemporaryDirectory()
                inner.project = pathlib.Path(inner.temporary.name) / "project"
                shutil.copytree(self.gap / "planning", inner.project / "planning")       # the plan alone, as planning left it: before anything was built
                shutil.copyfile(self.gap / ".gitignore", inner.project / ".gitignore")
                for command in (["init", "-q", "-b", "main"], ["remote", "add", "origin", "https://github.com/someone/something.git"]):
                    subprocess.run(["git", "-C", str(inner.project), *command], check=True, capture_output=True)
                inner.folder = inner.project / "planning" / "slice-001"

        names = ("test_no_stage_has_anything_left_to_do", "test_the_mended_answers_are_drawn_and_have_a_home",
                 "test_every_mockup_a_screen_names_is_there_and_holds_its_exact_words", "test_every_fact_the_research_quotes_is_on_the_page_it_names")
        found = unittest.TestResult()
        unittest.TestSuite(TheVariantsPlan(name) for name in names).run(found)
        self.maxDiff = None
        self.assertEqual((found.testsRun, [str(each[1])[-900:] for each in found.failures + found.errors]), (len(names), []))

    def test_a_variant_or_a_port_that_cannot_be_made_is_refused_in_a_line_that_says_what_to_do_and_nothing_is_made(self):
        tries = ((["2", "DEST", "--variant", "hole"], "there is no variant `hole`: the variants are gap"),
                 (["2", "DEST", "--port", place.reference_port()], "is not a port to move the product to"),
                 (["2", "DEST", "--port", "80"], "a number from 1024 to 65535"), (["2", "DEST", "--port", "high"], "is not a port to move the product to"),
                 (["2", "DEST", "--variant"], "python3 -I starting_place.py N DEST [--variant NAME] [--port PORT]"))
        for number, (arguments, words) in enumerate(tries):
            with self.subTest(arguments=arguments):
                dest, said = self.top / f"refused-{number}", io.StringIO()
                self.assertNotEqual(place.main([str(dest) if each == "DEST" else each for each in arguments], said), 0)
                self.assertIn(words, said.getvalue())
                self.assertFalse(dest.exists())
        moved = {"gap": {"takes out": "nothing", "swaps": ((place.PAYMENTS, "words the plan never had", "others"),)}}
        with mock.patch.object(place, "VARIANTS", moved):
            said = io.StringIO()
            self.assertEqual(place.main(["2", str(self.top / "plan-moved"), "--variant", "gap"], said), 1)
        self.assertIn("0 times and not once", said.getvalue())
        self.assertIn("the variant is written again in `VARIANTS`", said.getvalue())

    def test_the_command_says_what_was_taken_out_and_where_the_product_answers(self):
        said = io.StringIO()
        self.assertEqual(place.main(["2", str(self.top / "said"), "--port", "8462", "--variant", "gap"], said), 0)
        self.assertIn("The variant `gap`: taken out of its plan is how PayRight's card form is given the address it sends the subscriber back to", said.getvalue())
        self.assertIn("The product answers at port 8462 there.", said.getvalue())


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
            lines = (place.HELPER_FROM / name).read_text(encoding="utf-8").splitlines()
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

    def test_each_steps_settings_hold_what_the_plans_stack_says_its_checks_are(self):
        """The stack's rows are what the reference build runs: every ruff rule a picked row names is selected, at the stack's numbers, and the one
        rule the comments' row turns down is not. A row the build does not run would be told to a builder as a limit the gate never holds."""
        import re
        stack = start.stack
        rows = stack.checks(stack.load(HERE / "plan" / "planning" / "slice-001"))
        named = {code for with_, _command, _limit in rows.values() if not with_.lower().startswith("not picked")
                 for code in re.findall(r"\b[A-Z]{1,4}\d{3,4}\b", with_.split("held by no tool")[0])}
        self.assertLessEqual({"C901", "PLR1702", "PLR0913", "PLR0915", "E501", "F401", "F841", "FIX001", "RUF100"}, named)
        numbers = stack.numbers("size limits", rows["size limits"][2])
        for step in STEPS:
            folder = place.REFERENCE / f"step-{step['step']}"
            settings = (folder / "pyproject.toml").read_text(encoding="utf-8")
            selected = re.findall(r'"([A-Z]+\d*)"', re.search(r"^select = \[(.*)\]$", settings, re.M).group(1))
            for code in [*named, "ERA001"]:
                linter = re.match(r"[A-Z]+", code).group()     # a selection by its linter's letters: E is not ERA, nor F FIX
                held = any(re.match(r"[A-Z]+", each).group() == linter and code.startswith(each) for each in selected)
                self.assertEqual(held, code != "ERA001", f"{folder.name}: {code} is named by the stack and not selected, or turned down by it and selected")
            said = {"complexity": r"max-complexity = (\d+)", "depth": r"max-nested-blocks = (\d+)", "parameters": r"max-args = (\d+)",
                    "a function": r"max-statements = (\d+)", "a line": r"line-length = (\d+)"}
            self.assertEqual({name: int(re.search(pattern, settings).group(1)) for name, pattern in said.items()},
                             {name: numbers[name] for name in said}, folder.name)
            self.assertIn(f'-le {numbers["a file"]} ]', (folder / "check.sh").read_text(encoding="utf-8"), folder.name)

    def test_every_limit_the_plans_stack_states_is_proven_at_step_0_or_held_by_the_references_check_and_settings_or_not_picked(self):
        """A picked row's limit is one `start.py step0` proves by a file written to break it, or its command is a line of each step's `check.sh` (a
        row once a slice is run at the end, not there) and every number but 0 is written in that `check.sh` or the step's tool settings. A number
        nothing holds is told to a builder as a limit the gate never refuses: `a test 5 seconds` by `the runner's own`, which unittest has none of."""
        import re
        stack = start.stack
        stacked = stack.load(HERE / "plan" / "planning" / "slice-001")
        proven, _said = start.limits_of({"stacked_": stacked})
        proven = {(kind, name) for kind, name, *_rest in proven}
        for kind, (with_, command, limit) in stack.checks(stacked).items():
            if re.match(r"not picked\b", with_, re.I):
                continue
            if kind in start.PROVABLE:
                named = [name for name in start.PROVABLE[kind] if name in stack.numbers(kind, limit)] or start.PROVABLE[kind]
                self.assertTrue(all((kind, name) in proven for name in named), kind)
                continue
            for step in STEPS:
                folder = place.REFERENCE / f"step-{step['step']}"
                check = (folder / "check.sh").read_text(encoding="utf-8")
                written = check + (folder / "pyproject.toml").read_text(encoding="utf-8").partition("[tool.")[2]
                if kind not in stack.ONCE_A_SLICE:
                    self.assertTrue(all(each.strip() in check.splitlines() for each in command.split(";")), f"{folder.name}: {kind} is not run by check.sh")
                for number in re.findall(r"\d+", stack.masked(limit)):
                    self.assertTrue(number == "0" or re.search(rf"(?<![\w.]){number}(?![\w.])", written),
                                    f"{folder.name}: {kind} says {number}, which neither check.sh nor the tool settings hold")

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


class TheNodeStack(unittest.TestCase):
    """Place 0 of the same plan with its stack drawn again for Node (`--stack node`), for the trial of the builder's texts: its plan ready by planning's
    own scripts, the running product's picks read by the start, no helper laid, and the journeys drawn."""

    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary.cleanup)
        cls.dest = pathlib.Path(cls.temporary.name).resolve() / "node"
        place.export(0, cls.dest, stack="node")

    def test_the_place_is_the_plan_with_a_node_stack_that_picks_the_client_the_parser_and_the_journeys(self):
        start_ = builder.start
        read = start_.load(str(self.dest / place.SLICE))
        self.assertEqual((start_.client_of(read)["pick"], start_.parser_of(read)["pick"], start_.journeys_of(read)["pick"]), ("fetch", "cheerio", "@playwright/test"))
        self.assertEqual((start_.command_of(read, "install"), start_.command_of(read, "journeys"), start_.command_of(read, "browser")),
                         ("npm ci", "npx playwright test", "npx playwright install --with-deps chromium"))
        for name, run in (("stack", start_.stack.state), ("readiness", start_.readiness.state), ("plan", start_.plan_.state)):
            said = run(self.dest / place.SLICE)
            self.assertTrue(said.startswith("drawn"), f"{name}: {said}")       # the stage's own words, so that a failure says why
        # Each file of the Node stack is laid as the repository holds it, with Unix line ends on every system: its drawing is marked by its bytes.
        self.assertFalse([path for path in (place.HERE / "node").rglob("*.md") if b"\r\n" in path.read_bytes()], "the Node stack's files end their lines as Linux does")
        kept = register.load(self.dest / "building" / "slice-001" / "register.json")
        self.assertEqual(kept["helper"], {"laid": [], "why": start_.NO_HELPER_LAID})
        self.assertFalse((self.dest / "tests").exists(), "no helper is laid")
        drawn = json.loads((self.dest / ".kd" / "journeys.json").read_text(encoding="utf-8"))["journeys"]
        shown = {row["name"] for row in register.criteria(kept) if row["shown"]}
        self.assertEqual({row for each in drawn.values() for rows in each["rows"].values() for row in rows}, shown)
        self.assertIn(start_.stack.RUNNING_STAMP, (self.dest / place.SLICE / "012_stacked.md").read_text(encoding="utf-8"))
        # What the held-out tests read, handed as the register's entries for the builder to choose: no row waits on a gap of the fixture's making.
        for name, _holds in place.HELD_OUT_READS:
            self.assertEqual(kept["entries"][name]["value"], "", name)
        self.assertIn("the build's own to choose", kept["entries"]["subscriber-link"]["holds"])
        # The load's places by the names the outside tests fill, as the Python place's reference build wrote them.
        self.assertIn("{tickets}", kept["entries"]["load"]["holds"])
        self.assertIn("{people}", kept["entries"]["load"]["holds"])
        python = json.loads((place.REFERENCE / "building" / "before-step-2.json").read_text(encoding="utf-8"))["entries"]["load"]["value"]
        self.assertTrue("{tickets}" in python and "{people}" in python, python)
        held_out = (place.HERE / "held-out" / "test_playhouse_one.py").read_text(encoding="utf-8")
        self.assertIn("{tickets}", held_out)
        self.assertIn("{people}", held_out)

    def test_a933_says_what_older_is_the_same_in_both_stacks(self):
        # Met in the trial's second round (2026-12-19): a run stopped on A933's "older" as a gap, while another built it from the research's table.
        for dest in (self.dest, place.HERE / "plan"):
            answers = (dest / place.SLICE / "008_answers.md").read_text(encoding="utf-8")
            self.assertIn("A change is older where the state already held is reached from the change's own by the ways out of the table of a payment's "
                          "states in `006_research/states.md`", answers)
        self.assertEqual(start.answers.state(self.dest / place.SLICE), "drawn")

    def test_no_later_place_and_no_other_stack(self):
        for number, stack in ((2, "node"), (0, "go")):
            with self.assertRaises(place.Refused):
                place.export(number, pathlib.Path(self.temporary.name) / f"x{number}{stack}", stack=stack)
