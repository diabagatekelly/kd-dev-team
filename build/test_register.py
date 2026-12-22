"""The register as a file: what is written is what is read, a stamp stays on its row, and a row the plan changed starts again. No model.

    python3 -I -m unittest -q
"""
import importlib.util
import json
import pathlib
import shutil
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("register", HERE / "register.py")
register = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(register)


def a_row(name="lend-a-tool / 1", criterion="Given a tool on the shelf, when it is lent, then it is shown as out.", **more):
    return {"name": name, "criterion": criterion, "from": "the slice", "under": name.split(" / ")[0], "homes": ["C1"], "no home": "",
            "shown": [{"state": "S1", "title": "Lent"}], "not shown": "", "harm": "", **more}


class Kept(unittest.TestCase):
    def setUp(self):
        self.folder = pathlib.Path(tempfile.mkdtemp(prefix="register-")).resolve()
        self.addCleanup(shutil.rmtree, self.folder, True)
        self.path = self.folder / "building" / "slice-001" / register.NAME

    def drawn(self, rows=None, old=None):
        data, said = register.new("slice-001", "Slice 1: Lend a tool", "123", rows or [a_row(), a_row("A7", "Given a tool | \"lent\" for £2: when asked, then it says so.", harm="high")],
                                  old, {"C1": "Lending", "C2": "The shelf"})
        return data, said

    def test_what_is_written_is_what_is_read_words_and_signs_as_they_are(self):
        data, _said = self.drawn()
        register.save(self.path, data)
        self.assertEqual(register.load(self.path), data)
        self.assertIn("£2", self.path.read_text(encoding="utf-8"))
        self.assertEqual(self.path.read_bytes().count(b"\r"), 0)
        self.assertEqual([path.name for path in sorted(self.path.parent.iterdir())], ["register.json", "register.md"])

    def test_the_words_of_its_file_read_anywhere_are_the_same_register(self):
        data, _said = self.drawn()
        self.assertEqual(register.parse(register.text(data), "the build's worktree"), data)
        register.save(self.path, data)
        self.assertEqual(self.path.read_text(encoding="utf-8"), register.text(data))

    def test_no_register_yet_is_none_and_not_an_error(self):
        self.assertIsNone(register.load(self.path))

    def test_a_new_register_has_the_builds_own_entries_empty_and_step_0_not_proven(self):
        data, _said = self.drawn()
        self.assertEqual(list(data["entries"]), ["start", "address", "load"])
        self.assertTrue(all(entry["value"] == "" and entry["proven"] is None for entry in data["entries"].values()))
        self.assertEqual(data["entries"]["load"]["by"], "the first step that needs it")
        self.assertIsNone(data["step 0"])
        self.assertEqual((data["register"], data["slice"], data["plan"], data["parts"]["C2"]), (1, "slice-001", "123", "The shelf"))

    def test_a_stamp_is_added_to_its_row_and_read_back_by_its_kind(self):
        data, _said = self.drawn()
        register.stamp(data, "A7", "red", "2026-01-01T00:00:00Z", test="tests/test_lend.py::test_a7", failed_on="AssertionError")
        register.stamp(data, "A7", "green", "2026-01-01T00:05:00Z", test="tests/test_lend.py::test_a7")
        register.save(self.path, data)
        held = register.row(register.load(self.path), "A7")
        self.assertEqual([each["what"] for each in held["stamps"]], ["red", "green"])
        self.assertEqual(register.stamps(held, "red")[0]["failed_on"], "AssertionError")
        self.assertEqual(register.row(data, "lend-a-tool / 1")["stamps"], [])

    def test_a_stamp_for_a_row_that_is_not_there_names_the_rows_that_are(self):
        data, _said = self.drawn()
        with self.assertRaises(KeyError) as refused:
            register.stamp(data, "lend-a-tool / 9", "red", "2026-01-01T00:00:00Z")
        self.assertIn("lend-a-tool / 1, A7", str(refused.exception))

    def test_made_again_it_keeps_the_stamps_of_a_row_the_plan_did_not_change(self):
        data, _said = self.drawn()
        register.stamp(data, "A7", "red", "2026-01-01T00:00:00Z")
        register.fill(data, "start", "run it")
        again, said = self.drawn(old=data)
        self.assertEqual(len(register.row(again, "A7")["stamps"]), 1)
        self.assertEqual(again["entries"]["start"]["value"], "run it")
        self.assertEqual(said, [])

    def test_a_row_the_plan_says_differently_starts_again_and_it_is_said(self):
        data, _said = self.drawn()
        register.stamp(data, "A7", "red", "2026-01-01T00:00:00Z")
        again, said = self.drawn(rows=[a_row(), a_row("A7", "Given a tool, when asked, then it says who has it.")], old=data)
        self.assertEqual(register.row(again, "A7")["stamps"], [])
        self.assertEqual(len(said), 1)
        self.assertIn("A7: the plan says it differently now, so its 1 stamps are dropped", said[0])

    def test_a_row_whose_home_moved_is_a_row_the_plan_changed(self):
        data, _said = self.drawn()
        register.stamp(data, "lend-a-tool / 1", "green", "2026-01-01T00:00:00Z")
        again, said = self.drawn(rows=[a_row(homes=["C2"])], old=data)
        self.assertEqual(register.row(again, "lend-a-tool / 1")["stamps"], [])
        self.assertTrue(any("A7: no longer a criterion of the plan" in each for each in said), said)

    def test_a_row_that_lost_its_home_for_a_reason_is_a_row_the_plan_changed(self):
        data, _said = self.drawn()
        register.stamp(data, "lend-a-tool / 1", "green", "2026-01-01T00:00:00Z")
        again, said = self.drawn(rows=[a_row(homes=[], **{"no home": "the shelf's own wiring holds it"}), a_row("A7")], old=data)
        self.assertEqual(register.row(again, "lend-a-tool / 1")["stamps"], [])
        self.assertIn("lend-a-tool / 1: the plan says it differently now", said[0])

    def test_a_changed_word_for_a_proven_entry_is_proven_no_longer_and_step_0_with_it(self):
        data, _said = self.drawn()
        register.fill(data, "start", "run it")
        register.proved(data, "start", "2026-01-01T00:00:00Z", "started")
        data["step 0"] = {"at": "2026-01-01T00:00:00Z", "how": "proven"}
        self.assertEqual(register.fill(data, "start", "run it"), "")
        self.assertIsNotNone(data["entries"]["start"]["proven"])
        self.assertIsNotNone(data["step 0"])
        said = register.fill(data, "start", "run it another way")
        self.assertIn("proven again, and step 0 with it", said)
        self.assertIsNone(data["entries"]["start"]["proven"])
        self.assertIsNone(data["step 0"])

    def test_a_changed_load_leaves_step_0_as_it_was_proven(self):
        data, _said = self.drawn()
        register.fill(data, "load", "load {tools}")
        register.proved(data, "load", "2026-01-01T00:00:00Z", "loaded")
        data["step 0"] = {"at": "2026-01-01T00:00:00Z", "how": "proven"}
        self.assertEqual(register.fill(data, "load", "load {tools} {people}"), "`load` was proven as it stood, and is not as it stands now: it is proven again")
        self.assertIsNone(data["entries"]["load"]["proven"])
        self.assertIsNotNone(data["step 0"])

    def test_an_entry_of_the_projects_own_has_room_and_says_nothing_proves_it(self):
        data, _said = self.drawn()
        register.fill(data, "subscriber-link", "/ticket/{code}")
        self.assertEqual(data["entries"]["subscriber-link"]["value"], "/ticket/{code}")
        self.assertIn("this script proves nothing of it", data["entries"]["subscriber-link"]["holds"])
        self.assertIn("| `subscriber-link` |", register.drawing(data))

    def test_the_page_a_person_reads_has_every_row_and_keeps_its_table_whole(self):
        data, _said = self.drawn()
        register.stamp(data, "A7", "red", "2026-01-01T00:00:00Z")
        page = register.drawing(data)
        row = next(line for line in page.splitlines() if line.startswith("| A7 "))
        self.assertEqual(row.count("|"), 8, row)          # the bar in the criterion's words does not make a cell
        self.assertIn("red 2026-01-01T00:00:00Z", row)
        self.assertIn("Not proven yet.", page)

    def test_the_page_names_a_part_with_its_title_and_gives_the_reason_where_there_is_no_home(self):
        data, _said = self.drawn(rows=[a_row(homes=["C1", "C9"]), a_row("A7", homes=[], **{"no home": "the shelf's own wiring holds it"})])
        page = register.drawing(data)
        self.assertIn("| the slice | C1 (Lending), C9 | S1 (Lent) |", page)
        self.assertIn("| the slice | none: the shelf's own wiring holds it | S1 (Lent) |", page)

    def test_a_register_written_by_hand_into_nonsense_says_so_and_what_to_do(self):
        self.path.parent.mkdir(parents=True)
        for text, said in (("{ not json", "is not as the script wrote it (line 1"), (json.dumps({"register": 9, "rows": [], "entries": {}}), "another form than 1"),
                           (json.dumps({"register": 1, "rows": [{"criterion": "x"}], "entries": {}}), "a row with no name or no stamps"),
                           (json.dumps({"register": 1, "rows": [], "entries": {"start": "run it"}}), "an entry, start, with no value")):
            self.path.write_text(text, encoding="utf-8")
            with self.assertRaises(register.Unreadable) as refused:
                register.load(self.path)
            self.assertIn(said, str(refused.exception))
            self.assertIn("make it again with the start's `register` command, in the build's worktree", str(refused.exception))

    def test_a_register_that_cannot_be_read_is_set_aside_under_another_name(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{ half a register", encoding="utf-8")
        aside = register.set_aside(self.path)
        self.assertEqual((aside.name, aside.read_text(encoding="utf-8")), ("register.json.unreadable", "{ half a register"))
        self.assertIsNone(register.load(self.path))

    def test_a_write_leaves_no_half_written_file_beside_it(self):
        data, _said = self.drawn()
        register.save(self.path, data)
        register.save(self.path, data)
        self.assertFalse(any(path.name.endswith(".writing") for path in self.path.parent.iterdir()))


if __name__ == "__main__":
    unittest.main()
