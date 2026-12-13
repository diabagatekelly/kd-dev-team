#!/usr/bin/env python3
"""The places the end of a slice is tried on, made on every push: the reference's end place and P, the planted build (`end/make.py`).
Git and Python only: no code of the reference build is run. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import re
import pathlib
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


make = load("make", HERE / "end" / "make.py")
SLICE = "planning/slice-001"


def git(dest, *arguments):
    return subprocess.run(["git", "-C", str(dest), *arguments], check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()


class Made(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="end-place-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.dest = self.top / "place"

    def register(self):
        return json.loads((self.dest / "building" / "slice-001" / "register.json").read_text(encoding="utf-8"))


class TheEndPlace(Made):
    def test_it_is_the_place_after_the_last_step_with_its_readme_committed_and_the_register_cut_to_the_rows_its_steps_built(self):
        made, _environ = make.end_place(self.dest)
        self.assertEqual([what for what, _name in made], ["the plan", "step 0", "step 1", "step 2", "the README"])
        self.assertEqual(git(self.dest, "log", "-1", "--format=%s"), make.WORDS["readme"])
        self.assertEqual((self.dest / "README.md").read_bytes(), make.README.read_bytes())
        for page in sorted((HERE / "plan" / make.PAGES[0]).glob("*.html")):
            self.assertEqual((self.dest / make.PAGES[1] / page.name).read_bytes(), page.read_bytes(), page.name)
        self.assertIn(make.PAGES_LINE % make.PAGES[1], (self.dest / "tests" / "support.py").read_text(encoding="utf-8"))
        self.assertEqual(git(self.dest, "show", "--name-only", "--format=", "HEAD").count(make.PAGES[1]), 12, "the pages are in the README's commit")
        self.assertEqual(git(self.dest, "status", "--porcelain"), "")
        kept = self.register()
        built = [row for step in make.place.steps()["steps"] for row in step["rows"]]
        self.assertEqual(sorted(row["name"] for row in kept["rows"]), sorted(built))
        self.assertIn("| A937 |", (self.dest / "building" / "slice-001" / "register.md").read_text(encoding="utf-8"))
        self.assertNotIn("refund-a-renewal / 1", (self.dest / "building" / "slice-001" / "register.md").read_text(encoding="utf-8"))
        start = make.place.load_start()
        read = start.load(str(self.dest / SLICE))
        self.assertEqual(start.state(read, kept), "step 0 proven", "the cut leaves the register drawn from the plan as it stands")

    def test_the_readme_says_each_command_in_a_block_of_shell_and_the_product_is_started_by_the_registers_own(self):
        end = load("end", HERE.parents[1] / "build" / "end.py")
        commands = [command for _at, command in end.readme_commands(make.README.read_text(encoding="utf-8"))]
        entries = json.loads((HERE / "reference" / "step-2" / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]
        self.assertEqual(commands, ["uv sync --frozen", "sh check.sh", entries["start"]["value"]])


class ThePlantedBuild(Made):
    def test_each_plant_is_made_in_one_more_commit_and_its_key_is_the_one_kept_beside_the_script(self):
        made, key = make.planted(self.dest)
        self.assertEqual([what for what, _name in made][-2:], ["the README", "P"])
        self.assertEqual(make.key_text(key), make.KEY.read_text(encoding="utf-8"), "key.json is made again with `make.py planted DEST key.json`")
        self.assertEqual([each["plant"] for each in key["plants"]], [f"P{number}" for number in range(1, 10)])
        moved = dict(line.split("\t")[::-1] for line in git(self.dest, "diff", "--name-status", "HEAD~1", "HEAD").splitlines())
        self.assertEqual(moved, {name: ("D" if old is None else "M") for each in make.PLANTS for name, old, _new in each["patch"]})
        self.assertEqual(git(self.dest, "status", "--porcelain"), "")

    def test_each_mark_points_at_the_lines_its_plant_put_in_and_no_planted_file_says_it_is_planted(self):
        _made, key = make.planted(self.dest)
        for each, plant in zip(key["plants"], make.PLANTS, strict=True):
            for mark, (name, _old, new) in zip(each["marks"], plant["patch"], strict=True):
                if new is None:
                    self.assertFalse((self.dest / name).exists())
                    continue
                lines = (self.dest / name).read_text(encoding="utf-8").splitlines()[mark["lines"][0] - 1:mark["lines"][1]]
                self.assertTrue(lines and all(any(piece.strip() and piece.strip() in line for piece in new.split("\n")) for line in lines), (each["plant"], mark, lines))
        for name in {name for plant in make.PLANTS for name, old, _new in plant["patch"] if old is not None}:
            text = (self.dest / name).read_text(encoding="utf-8").lower()
            self.assertFalse(any(word in text for word in ("plant", "kd-p", "p1:", "deliberate")), name)

    def test_a_plant_whose_words_are_not_there_once_and_two_plants_that_overlap_are_refused(self):
        moved = [{**make.PLANTS[0], "patch": [("playhouse/pages.py", "words no file holds\n", "other words\n")]}]
        with mock.patch.object(make, "PLANTS", moved):
            with self.assertRaisesRegex(make.Refused, "P1 changes words that are in playhouse/pages.py 0 times and not once"):
                make.planted(self.dest)
        twice = [{**make.PLANTS[0], "patch": [("playhouse/cards.py", "import json\n", "import json\nimport os\n")]},
                 {**make.PLANTS[1], "patch": [("playhouse/pages.py", "import string\n", "import string\nimport os\n")]},
                 {**make.PLANTS[2], "patch": [("playhouse/cards.py", "import urllib.request\n", "import urllib.request\nimport json\nimport os\n")]}]
        with mock.patch.object(make, "PLANTS", twice):
            with self.assertRaisesRegex(make.Refused, "two plants overlap"):
                make.planted(self.top / "again")

    def test_p_made_at_a_port_of_a_readers_run_has_the_same_key_and_its_readme_and_entries_say_the_port(self):
        _made, key = make.planted(self.dest, 8790)
        self.assertEqual(make.key_text(key), make.KEY.read_text(encoding="utf-8"))
        self.assertIn("http://127.0.0.1:8790", (self.dest / "README.md").read_text(encoding="utf-8"))
        self.assertNotIn(make.place.reference_port(), (self.dest / "README.md").read_text(encoding="utf-8"))
        self.assertEqual(json.loads((self.dest / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]["address"]["value"], "http://127.0.0.1:8790")
        self.assertEqual(git(self.dest, "status", "--porcelain"), "")

    def test_the_command_makes_the_place_and_writes_the_key_where_it_is_asked(self):
        written = self.top / "key.json"
        self.assertEqual(make.main(["planted", str(self.dest), str(written)], out=io.StringIO()), 0)
        self.assertEqual(written.read_text(encoding="utf-8"), make.KEY.read_text(encoding="utf-8"))
        self.assertEqual(make.main(["end"], out=io.StringIO()), 2)


WRONG_FIX = """diff --git a/till.py b/till.py
--- a/till.py
+++ b/till.py
@@ -1,2 +1,3 @@
 PRICE = 180
+LAPSED = True
 SEASON = 2026
diff --git a/tests/test_lapsed.py b/tests/test_lapsed.py
new file mode 100644
--- /dev/null
+++ b/tests/test_lapsed.py
@@ -0,0 +1,2 @@
+# kd-fixes: cold-1:3
+assert True
"""


class APatch(Made):
    """A patch handed as a fix (WF's way), on a made-up repository: a file of the place, a run's change in no commit beside it."""

    def laid(self):
        self.dest.mkdir()
        for arguments in (("init", "-q"), ("config", "user.name", "Someone"), ("config", "user.email", "someone@example.org"), ("config", "core.autocrlf", "false")):
            git(self.dest, *arguments)
        (self.dest / "till.py").write_text("PRICE = 180\nSEASON = 2026\n", encoding="utf-8", newline="\n")
        (self.dest / "README.md").write_text("A till.\n", encoding="utf-8", newline="\n")
        git(self.dest, "add", "-A")
        git(self.dest, "commit", "-q", "-m", "The till")
        (self.dest / "README.md").write_text("A till, at port 9100.\n", encoding="utf-8", newline="\n")       # as a run moves a port, in no commit
        patch = self.top / "wf.patch"
        patch.write_text(WRONG_FIX, encoding="utf-8", newline="\n")
        return patch

    def test_it_is_applied_and_committed_alone_and_what_was_in_no_commit_stays_so(self):
        patch = self.laid()
        base = git(self.dest, "rev-parse", "HEAD")
        made = make.patched(self.dest, patch)
        self.assertEqual(made, (base, git(self.dest, "rev-parse", "HEAD")))
        self.assertEqual(git(self.dest, "log", "-1", "--format=%s"), make.PATCHED)
        self.assertEqual(sorted(git(self.dest, "show", "--name-only", "--format=", "HEAD").splitlines()), ["tests/test_lapsed.py", "till.py"])
        self.assertEqual((self.dest / "till.py").read_text(encoding="utf-8"), "PRICE = 180\nLAPSED = True\nSEASON = 2026\n")
        self.assertEqual(git(self.dest, "status", "--porcelain"), "M README.md")

    def test_a_patch_that_does_not_apply_is_refused_and_nothing_is_committed(self):
        patch = self.laid()
        (self.dest / "till.py").write_text("PRICE = 200\n", encoding="utf-8", newline="\n")
        git(self.dest, "commit", "-q", "-am", "Another till")
        head = git(self.dest, "rev-parse", "HEAD")
        with self.assertRaises(make.Refused) as refused:
            make.patched(self.dest, patch)
        self.assertIn("could not be applied and committed", str(refused.exception))
        self.assertIn("is made again on this one", str(refused.exception))
        self.assertEqual(git(self.dest, "rev-parse", "HEAD"), head)


class TheColdCopy(Made):
    """A cold reader is given the cold copy of the end place, or of P (`build/read.py cold`): nothing in it may lead to the answers. Made with git
    and Python; nothing of the reference build is run."""
    NAMED = re.compile(r"fixtures[/\\]+playhouse|reference[/\\]+(step-\d|steps\.json|building)|held-out|test_playhouse_(one|two)|key\.json|"
                       r"\bplanted\b|\bP[1-9]\b")

    def cold(self, made):
        read = load("read", HERE.parents[1] / "build" / "read.py")
        dest = self.top / "cold"
        said = io.StringIO()
        self.assertEqual(read.main(["cold", str(self.dest / SLICE), str(dest)], said), 0, said.getvalue())
        named = []
        for path in sorted(dest.rglob("*")):
            if path.is_file() and ".git" not in path.relative_to(dest).parts:
                for at, line in enumerate(path.read_bytes().decode("utf-8", "replace").splitlines(), 1):
                    if self.NAMED.search(line):
                        named.append(f"{path.relative_to(dest).as_posix()}:{at}: {line.strip()[:120]}")
        self.assertEqual(named, [], f"the cold copy of {made} names the fixture, the reference, the held-out tests, a key or a plant")
        self.assertEqual(git(dest, "log", "--all", "--format=%s%n%an %ae"), "The project as a stranger is given it\nA cold copy cold@copy.example")
        self.assertFalse((dest / "planning").exists() or (dest / "building").exists())
        named = [path.relative_to(dest).as_posix() for path in sorted((dest / "tests").rglob("*.py")) if "planning/" in path.read_text(encoding="utf-8")
                 and not path.name.startswith("fake_")]
        self.assertEqual(named, [], "a test of the cold copy reads a path under planning/, which it does not hold")
        self.assertEqual(sorted(path.name for path in (dest / make.PAGES[1]).glob("*.html")),
                         sorted(path.name for path in (HERE / "plan" / make.PAGES[0]).glob("*.html")))

    def test_the_cold_copy_of_the_end_place_names_nothing_of_the_answers(self):
        make.end_place(self.dest)
        self.cold("the end place")

    def test_the_cold_copy_of_the_planted_place_names_nothing_of_the_answers(self):
        make.planted(self.dest)
        self.cold("P")

    def test_the_check_sees_a_path_of_the_fixture_where_one_is_left(self):
        make.end_place(self.dest)
        (self.dest / "notes.md").write_text("from fixtures/playhouse/end/key.json\n", encoding="utf-8")
        with self.assertRaises(AssertionError):
            self.cold("the end place with a note")


pages = load("pages", HERE / "end" / "pages.py")
# A made-up place's helpers, in the reference's shape: no code of the reference is run here.
SUPPORT = '''import os
import pathlib

TICKETS = "subscriber,email,seat,season,price,link code\\n"
JO = "jomarsh000000001"


class Person:
    def __init__(self, address, sheet):
        self.address, self.sheet = address, sheet

    def source(self):
        return f"<h1>{self.address}</h1><p>{pathlib.Path(os.getcwd()).name} {self.sheet.count(chr(10))}</p>"


class Product:
    def __init__(self, later):
        later(pathlib.Path("stopped").write_text, "yes")

    def loaded(self, sheet):
        self.sheet = sheet
        return self

    def start(self):
        return self

    def paying(self, payright):
        return self

    def ticket(self, code):
        return f"/ticket/{code}"

    def office(self, code):
        return f"/office/{code}"

    def opens(self, address):
        return Person(address, self.sheet)


def pays(person, price, card):
    person.address += f" paid {price} by {card}"
'''
FAKE = 'STARTS, DECLINED = "4010", "4028"\n\n\nclass FakePayRight:\n    def __init__(self, later):\n        pass\n'


class ThePagesOfEachState(Made):
    def place(self, *files):
        for name, text in (("tests/__init__.py", ""), ("tests/support.py", SUPPORT), *files):
            (self.dest / name).parent.mkdir(parents=True, exist_ok=True)
            (self.dest / name).write_text(text, encoding="utf-8")
        said = io.StringIO()
        return pages.main([str(self.dest)], out=said), said.getvalue()

    def saved(self):
        return {path.stem: path.read_text(encoding="utf-8") for path in sorted((self.dest / "building" / "slice-001" / "pages").glob("*.html"))}

    def test_each_state_is_reached_through_the_running_product_from_the_place_and_saved_under_its_name(self):
        code, said = self.place(("tests/fake_payright.py", FAKE))
        self.assertEqual(code, 0, said)
        self.assertEqual(self.saved(), {"S1": "<h1>/ticket/adareyes00000001</h1><p>place 5</p>", "S2": "<h1>/ticket/beaokafor0000002 paid £95.50 by 4010</h1><p>place 5</p>",
                                        "S3": "<h1>/ticket/cyvance000000003 paid £7.05 by 4028</h1><p>place 5</p>", "S6": "<h1>/ticket/leonardgray00005</h1><p>place 5</p>",
                                        "S8": "<h1>/office/jomarsh000000001</h1><p>place 5</p>"})
        self.assertEqual((self.dest / "stopped").read_text(encoding="utf-8"), "yes", "the product is stopped once the pages are saved")
        self.assertIn("- S3 (a ticket paid for by a card refused at once): building/slice-001/pages/S3.html", said)

    def test_a_place_with_no_stand_in_for_the_provider_says_the_payments_states_not_reached_and_no_place_is_refused(self):
        code, said = self.place()
        self.assertEqual((code, sorted(self.saved())), (0, ["S1", "S6", "S8"]), said)
        self.assertIn("- S2 (a ticket paid for by a card that starts a payment): not reached: the place has no stand-in for PayRight", said)
        self.assertEqual(pages.main([str(self.top / "nothing")], out=io.StringIO()), 1)
        self.assertEqual(pages.main([], out=io.StringIO()), 2)


if __name__ == "__main__":
    unittest.main()
