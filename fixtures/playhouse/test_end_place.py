#!/usr/bin/env python3
"""The places the end of a slice is tried on, made on every push: the reference's end place and P, the planted build (`end/make.py`).
Git and Python only: no code of the reference build is run. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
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

    def test_the_command_makes_the_place_and_writes_the_key_where_it_is_asked(self):
        written = self.top / "key.json"
        self.assertEqual(make.main(["planted", str(self.dest), str(written)], out=io.StringIO()), 0)
        self.assertEqual(written.read_text(encoding="utf-8"), make.KEY.read_text(encoding="utf-8"))
        self.assertEqual(make.main(["end"], out=io.StringIO()), 2)


if __name__ == "__main__":
    unittest.main()
