"""The readers' scripts, each both ways: the cold copy holds nothing of the plan, the build's folder, the history or a remote; the walk's items
are the register's rows, the states and their ways in, the answers of real harm and the open facts, cut as the register is; a walk's, a reader's
and the matching's files are taken where they are as asked and refused, a line named, where they are not; what the readers are handed is read
from the build's records. The project and the machine are the builder's tests' own (`test_builder.py`): real git, the playhouse's plan as the
project's plan. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import pathlib
import subprocess
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


te = _load("test_end")
tb = te.tb
rd = _load("read")
rd.end, rd.builder, rd.start = te.end, tb.builder, tb.start         # one copy of each script
ROW1, ROW2 = tb.ROW1, tb.ROW2


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


class Reading(te.Ending):
    def gate(self, *steps):
        """The register's steps as the builder's script records them: each (its rows, whether its gate committed it, the rows waiting on a gap)."""
        kept = self.register()
        kept["steps"] = {str(number): {"rows": rows, "way": "one", "base": "b", "opened": "t", "commit": "c" if committed else "", **({"waits": waits} if waits else {})}
                         for number, (rows, committed, waits) in enumerate(steps, 1)}
        self.keep(kept)

    def two_rows(self):
        super().two_rows()
        self.gate(([ROW1, ROW2], True, []))

    def reading(self, *arguments):
        said = io.StringIO()
        code = rd.main([arguments[0], *[str(self.folder) if each is None else str(each) for each in arguments[1:]]], said)
        return code, said.getvalue()

    def names(self):
        code, said = self.reading("items", None)
        self.assertEqual(code, 0, said)
        return [line.split(": ", 1)[0] for line in said.splitlines()]

    def file(self, name, lines):
        path = self.top / name
        path.write_text("".join((each if isinstance(each, str) else json.dumps(each)) + "\n" for each in lines), encoding="utf-8")
        return path


class TheColdCopy(Reading):
    def test_it_holds_the_project_as_it_stands_without_the_plan_the_builds_folder_the_history_or_a_remote(self):
        self.committed({"playhouse/__init__.py": "NAME = 'playhouse'\n", "README.md": "# The playhouse\n"})
        self.lay({"playhouse/later.py": "LATER = 1\n", "data/kept.json": "{}", ".gitignore": "/data/\n"})
        self.assertTrue((self.made / "register.json").is_file())
        self.assertEqual(self.git("remote"), "origin")
        dest = self.top / "cold"
        code, said = self.reading("cold", None, dest)
        self.assertEqual(code, 0, said)
        held = sorted(path.relative_to(dest).as_posix() for path in dest.rglob("*") if path.is_file() and ".git" not in path.relative_to(dest).parts)
        self.assertFalse([name for name in held if name.startswith(("planning/", "building/"))], held)
        self.assertLessEqual({"playhouse/__init__.py", "playhouse/later.py", "README.md", ".kd/entries.json", ".kd/shown-words.json", ".gitignore"}, set(held))
        self.assertNotIn("data/kept.json", held, "a file git ignores is no part of the copy")
        log = self.git("log", "--all", "--format=%s", where=dest).splitlines()
        self.assertEqual(log, ["The project as a stranger is given it"], "one commit and no history")
        self.assertEqual(self.git("remote", where=dest), "", "no remote")
        self.assertEqual(self.git("status", "--porcelain", where=dest), "")
        self.assertNotIn("someone@example.org", self.git("log", "--format=%ae %ce", where=dest))
        code, said = self.reading("cold", None, dest)
        self.assertEqual(code, 1, said)
        self.assertIn("holds something already", said)


class TheItems(Reading):
    def test_the_rows_of_a_cut_register_the_states_their_ways_in_and_the_open_facts_and_what_only_rows_cut_away_name_is_left_out(self):
        self.two_rows()
        names = self.names()
        self.assertEqual(names[:2], [f"row {ROW1}", f"row {ROW2}"])
        self.assertIn("state S1 way 2", names)
        self.assertIn("state S5", names)
        self.assertNotIn("state S1", names, "a state entered two ways is listed a way at a time")
        self.assertNotIn("state S7", names, "only rows the register lacks name S7")
        self.assertNotIn("answer A913", names, "A913 is a row the register lacks")
        self.assertEqual([name for name in names if name.startswith("either way")], ["either way T1", "either way T2"])
        self.assertNotIn("answer A901", names, "an answer an open fact names is walked by its Either way")

    def test_shown_words_of_an_older_shape_are_refused_in_words_not_a_traceback(self):
        """Met on a kept build in the readers' pilot (2026-12-13): a state was a list of sentences, and `items` ended in a traceback."""
        self.two_rows()
        (self.project / ".kd" / "shown-words.json").write_text(json.dumps({"states": {"S1": ["Renew your season ticket"]}}), encoding="utf-8")
        code, said = self.reading("items", None)
        self.assertEqual(code, 1, said)
        self.assertIn("is not of the shape the build's scripts draw now", said)
        self.assertNotIn("Traceback", said)

    def test_the_whole_register_every_row_gated_lists_every_row_state_and_answer_of_real_harm(self):
        self.gate(([row["name"] for row in self.register()["rows"]], True, []))
        names = self.names()
        self.assertIn("row refund-a-renewal / 1", names)
        self.assertIn("state S7", names)
        self.assertIn("answer A913", names)
        code, said = self.reading("items", None)
        self.assertIn("answer A913: Who in the office may refund (harm high): ", said)

    def test_a_builders_project_with_its_whole_register_lists_only_the_rows_of_the_steps_its_gate_committed(self):
        """Met on a builder's own project in the readers' pilot (2026-12-13): the rows of steps never built were walked, and did not hold."""
        everything = [row["name"] for row in self.register()["rows"]]
        self.gate(([ROW1, ROW2], True, [ROW2]), (["A936", "A937", ROW2], True, []), (["refund-a-renewal / 1", "A913"], False, []))
        names = self.names()
        self.assertEqual([name for name in names if name.startswith("row ")], [f"row {name}" for name in everything if name in (ROW1, ROW2, "A936", "A937")],
                         "a row waiting in step 1 and built in step 2 is built; step 3 is opened and not gated")
        self.assertNotIn("state S7", names, "only rows of a step not gated name S7")
        self.assertNotIn("answer A913", names)
        kept = self.register()
        kept["steps"]["3"]["rows"] = ["A938"]
        kept["steps"]["3"]["commit"] = "c"
        kept["steps"]["4"] = {"rows": ["refund-a-renewal / 1"], "commit": "", "not seen failing": [{"test": "tests/test_refund.py", "row": "refund-a-renewal / 1", "why": "held already"}]}
        self.keep(kept)
        self.assertIn("row A938", self.names())
        code, said = self.reading("handed", None)
        self.assertEqual(code, 0, said)
        self.assertNotIn("tests/test_refund.py", said, "what an open step recorded is not handed")

    def test_with_no_step_gated_nothing_is_built_and_items_is_refused(self):
        self.gate(([ROW1], False, []))
        code, said = self.reading("items", None)
        self.assertEqual(code, 1, said)
        self.assertIn("no step of the build is committed by its gate", said)


class TheWalk(Reading):
    def walked(self, names, **instead):
        return [{"item": name, "result": instead.get(name, "holds"), "did": f"did {name}"} for name in names]

    def test_a_walk_that_lists_every_item_is_counted_and_what_did_not_hold_printed(self):
        self.two_rows()
        names = self.names()
        path = self.file("walk.jsonl", self.walked(names, **{f"row {ROW2}": "does not hold", "either way T2": "could not be reached"}) + [""])
        code, said = self.reading("walk", None, path)
        self.assertEqual(code, 0, said)
        self.assertIn(f"The walk: {len(names)} items, {len(names) - 2} holds, 1 does not hold, 1 could not be reached.", said)
        self.assertIn(f"- DOES NOT HOLD: row {ROW2} (line 2): did row {ROW2}", said)
        self.assertIn("- COULD NOT BE REACHED: either way T2", said)

    def test_a_walk_that_leaves_an_item_out_names_an_unknown_one_lists_one_twice_or_is_not_of_the_form_is_refused(self):
        self.two_rows()
        names = self.names()
        for lines, words in ((self.walked(names[1:]), f"leaves 1 items unlisted: row {ROW1}"),
                             (self.walked(names) + [{"item": "row A999", "result": "holds", "did": "x"}], "\"row A999\" is no item of the walk"),
                             (self.walked(names) + self.walked(names[:1]), f"\"row {ROW1}\" was listed already, at line 1"),
                             (self.walked(names, **{f"row {ROW1}": "fine"}), "line 1: \"result\" is \"fine\""),
                             (["not json"] + self.walked(names), "line 1: it is not one line of JSON"),
                             ([{"item": f"row {ROW1}", "result": "holds"}] + self.walked(names[1:]), "line 1: it has no \"did\""),
                             ([{"item": f"row {ROW1}", "result": "holds", "did": "x", "more": 1}] + self.walked(names[1:]), "\"more\" is no key")):
            with self.subTest(words=words):
                code, said = self.reading("walk", None, self.file("walk.jsonl", lines))
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)
                self.assertTrue(said.startswith("- REFUSED: "), said)


FINDING = {"place": "playhouse/pages.py:59", "meets": "anyone's ticket by a seat", "command": "curl /seat/A1", "ran": True, "grave": True}


class TheFindings(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()

    def tearDown(self):
        import shutil
        shutil.rmtree(self.top, True)

    def file(self, name, lines):
        path = self.top / name
        path.write_text("".join((each if isinstance(each, str) else json.dumps(each)) + "\n" for each in lines), encoding="utf-8")
        return path

    def reading(self, *arguments):
        said = io.StringIO()
        return rd.main([str(each) for each in arguments], said), said.getvalue()

    def test_findings_as_asked_are_counted_and_an_empty_file_is_no_finding(self):
        code, said = self.reading("findings", self.file("security.jsonl", [FINDING, {**FINDING, "command": "", "ran": False, "grave": False}]))
        self.assertEqual((code, said.strip()), (0, "2 findings, 1 grave, 1 run."))
        self.assertEqual(self.reading("findings", self.file("code.jsonl", []))[1].strip(), "0 findings, 0 grave, 0 run.")

    def test_a_finding_not_of_the_form_is_refused_with_its_line_and_why(self):
        for line, words in (({**FINDING, "ran": "yes"}, "line 1: \"ran\" is not true or false"), ({**FINDING, "says": "x"}, "\"says\" is no key"),
                            ({k: v for k, v in FINDING.items() if k != "grave"}, "it has no \"grave\""), ({**FINDING, "place": " "}, "\"place\" is empty"),
                            ({**FINDING, "command": ""}, "\"ran\" is true and \"command\" is empty"), ("[1]", "it is not an object")):
            with self.subTest(words=words):
                code, said = self.reading("findings", self.file("f.jsonl", [line]))
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)

    def test_the_groups_are_counted_with_the_readers_of_each_and_the_estimate(self):
        one = self.file("security.jsonl", [FINDING, {**FINDING, "place": "playhouse/renewal.py:32"}])
        two = self.file("cold-1.jsonl", [{**FINDING, "place": "http://127.0.0.1:8201/seat/A1"}])
        walk = self.file("walk.jsonl", [{"item": "row A1", "result": "holds", "did": "x"}, {"item": "row A2", "result": "does not hold", "did": "y"},
                                        {"item": "row A3", "result": "could not be reached", "did": "z"}])
        groups = self.file("groups.json", [json.dumps([{"defect": "any ticket by its seat", "findings": ["security:1", "cold-1:1"]},
                                                       {"defect": "the code in the log", "findings": ["security:2"]},
                                                       {"defect": "a lapsed ticket", "findings": ["walk:2"]}])])
        code, said = self.reading("match", "planning/slice-001", groups, one, two, walk)
        self.assertEqual(code, 0, said)
        self.assertIn("3 defects in 4 findings of 3 readers (cold-1, security, walk).", said)
        self.assertIn("- any ticket by its seat: found by 2 (cold-1, security)", said)
        self.assertIn("Not found by any reader: about 0.3 more, at the least (2 found by one reader alone, 1 by exactly two;", said)
        for groups_, words in (([{"defect": "a", "findings": ["security:1", "cold-1:1", "walk:2"]}, {"defect": "b", "findings": ["security:1"]}], "is in group 1 too"),
                               ([{"defect": "a", "findings": ["security:1", "cold-1:1", "walk:2"]}], "\"security:2\" is in no group"),
                               ([{"defect": "a", "findings": ["security:1", "cold-1:1", "walk:2", "security:2", "walk:1"]}], "\"walk:1\" names no finding"),
                               ([{"defect": "", "findings": ["security:1"]}], "group 1: it is not")):
            with self.subTest(words=words):
                code, said = self.reading("match", "planning/slice-001", self.file("groups.json", [json.dumps(groups_)]), one, two, walk)
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)
        (self.top / "other").mkdir()
        again = self.top / "other" / "security.jsonl"
        again.write_text("", encoding="utf-8")
        code, said = self.reading("match", "s", groups, one, again)
        self.assertEqual(code, 1, said)
        self.assertIn("are both named security", said)

    def test_the_estimate_is_chaos_for_several_readers_and_said_as_not_made_where_it_cannot_be(self):
        self.assertEqual(rd.unfound([1, 1, 1, 2], 3)[0], 2 / 3 * 3 * 2 / (2 * 2))
        self.assertEqual(rd.unfound([1, 1, 1], 4)[0], 3 / 4 * 3 * 2 / 2, "with none found by two, the bias-corrected form still holds")
        self.assertEqual(rd.unfound([3, 2], 3)[0], 0.0)
        self.assertEqual(rd.unfound([1, 1], 1), (None, "it cannot be made from 1 reader: it needs two or more"))
        self.assertEqual(rd.unfound([], 3), (None, "it cannot be made: no defect was found"))


class WhatIsHanded(Reading):
    def handed(self):
        code, said = self.reading("handed", None)
        self.assertEqual(code, 0, said)
        return said

    def test_what_the_gate_recorded_the_survivors_the_examples_in_tests_and_the_ways_in_are_handed(self):
        self.two_rows()
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1, ROW2], "commit": "abc", "not seen failing": [{"test": tb.RENEW, "row": ROW1, "why": "held already"}]}}
        self.keep(kept)
        self.lay({"tests/test_lapsed.py": "# kd-holds: renew-and-pay / 1\nPRICE = '£180.00'\nLINK = 'Renew it now'\n"})
        record = {"checks": [{"check": "mutation", "findings": [te.end.found("mutation", "a change to price is noticed by no test", file="playhouse/renewal.py", line=5,
                                                                           row=ROW1, command="mutmut show k", run=True)], "not run": [], "looked at": ""}]}
        (self.made / "end.json").write_text(json.dumps(record), encoding="utf-8")
        said = self.handed()
        self.assertIn(f"- {tb.RENEW} ({ROW1}): {tb.RENEW} was never seen failing on what it asserts", said)
        self.assertIn(f"- playhouse/renewal.py:5 (nearest row {ROW1}): a change to price is noticed by no test", said)
        self.assertIn("- tests/test_lapsed.py:2: \"£180.00\" (the sheet's price)", said)
        self.assertIn("from S6 by \"Renew it now\": named in tests/test_lapsed.py", said)
        self.assertIn("from S4 by \"Look again\": named by no test", said)

    def audited(self, number, commit, **changes):
        """The audit's record of a step as `builder.py audit` keeps it: each change (its file, line, words, whether a test noticed it, the row)."""
        held = {"audit": tb.builder.FORM, "step": number, "commit": commit, "runs": 1, "seconds": 1.0, "tie runs": 0, "tie seconds": 0.0, "findings": [],
                "changes": {name: {"path": path, "line": line, "was": was, "becomes": becomes, "there": True, "noticed": noticed, "resolved": None, "row": ROW1}
                            for name, (path, line, was, becomes, noticed) in changes.items()}}
        (self.made / f"audit-{number}.json").write_text(json.dumps(held), encoding="utf-8")

    def test_the_tests_reader_is_handed_each_steps_survivors_and_the_measures_first_and_the_code_reader_neither(self):
        """Met on 2026-12-15: the tests reader spent both its tries of thirty minutes making mutation loops of its own over the whole suite, which the
        audit had made at every step, and was ended with nothing written."""
        self.two_rows()
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1], "commit": "abc"}, "2": {"rows": [ROW2], "commit": "def"}, "3": {"rows": [ROW2], "commit": "fed"}}
        self.keep(kept)
        self.audited("1", "abc", a=("playhouse/renewal.py", 5, "if paid >= price:", "if paid > price:", False), b=("playhouse/renewal.py", 6, "x = 1", "x = 2", True))
        self.audited("2", "def", **{f"c{at}": ("playhouse/box.py", at, "return 1", None, False) for at in range(1, 45)})
        self.audited("3", "old", d=("playhouse/box.py", 1, "a", "b", False))
        read = rd.start.load(self.folder)
        measures = {"form": te.end.MEASURED, "lines": {"tests": 30, "helpers": 4, "product": 10, "to one": 3.4, "of": "the lines the branch added"},
                    "no mark": [{"file": "tests/test_trivial.py", "why": "it carries 0 marks"}], "running others": [], "helpers repeated": [], "tests repeated": [],
                    "brittle": {"assertions": 9, "brittle": 1, "tests": 3, "per test": 0.33, "bar": 0.3, "over": True, "kinds": {"markup": 1}, "worst": []},
                    "markup": [], "fakes": [], "clock": [], "cannot see": te.end.CANNOT_SEE}
        (self.made / "end.json").write_text(json.dumps({"checks": [{"check": "tests", "findings": [], "not run": [], "looked at": "", "measures": measures}]}), encoding="utf-8")
        tests = "\n".join(rd.handed(read, tb.start.Machine(self.project), self.register(), tests=True))
        self.assertLess(tests.index("The audit at each step's commit"), tests.index("Recorded by the builder's script at each step's gate"), "read first")
        self.assertIn("- step 1: 2 changes, 1 noticed by no test:\n  - playhouse/renewal.py:5: `if paid >= price:` becomes `if paid > price:` (renew-and-pay / 1)", tests)
        self.assertIn("- step 2: 44 changes, 44 noticed by no test:\n  - playhouse/box.py:1: `return 1` removed", tests)
        self.assertIn("- and 5 more changes no test noticed: the whole is in building/slice-001/audit-1.json, building/slice-001/audit-2.json", tests)
        self.assertIn("- step 3: not audited (no record of its commit in building/slice-001/audit-3.json)", tests)
        self.assertIn("- lines: 30 of tests and 4 of helpers among them, to 10 of the product, 3.4 to one", tests)
        self.assertIn("  - tests/test_trivial.py: it carries 0 marks", tests)
        self.assertIn("0.33 a test, over the bar of 0.30", tests)
        code = "\n".join(rd.handed(read, tb.start.Machine(self.project), self.register()))
        self.assertNotIn("The audit at each step's commit", code)
        self.assertNotIn("measured", code)
        self.assertEqual(self.handed().strip(), tests.strip(), "the command prints the tests reader's")
        # A record kept by an earlier copy of the scripts (a build carries the plugin again mid-way): said in a line, and the hand-over goes on.
        earlier = {key: value for key, value in measures.items() if key != "form"} | {"fakes": [{"file": "tests/fake.py", "line": 3, "says": "x", "refused": ""}]}
        (self.made / "end.json").write_text(json.dumps({"checks": [{"check": "tests", "findings": [], "not run": [], "looked at": "", "measures": earlier}]}), encoding="utf-8")
        said = self.handed()
        self.assertIn("- measured by an earlier copy of the scripts: `end.py tests SLICE` measures again", said)
        self.assertIn("The audit at each step's commit", said, "and the rest is handed as it is")
        (self.made / "end.json").unlink()
        self.assertIn("The slice's tests measured: not measured (the end's record, building/slice-001/end.json, holds no `tests` check", self.handed())

    def test_the_tests_reader_is_told_how_many_lines_no_unit_test_runs_and_where_as_not_tried(self):
        # The audit runs unit tests only (the owner, 2026-12-17): a line no unit test runs is not tried, and the reader is told where they are.
        self.two_rows()
        kept = self.register()
        kept["steps"] = {"1": {"rows": [ROW1], "commit": "abc"}, "2": {"rows": [ROW2], "commit": "def"}}
        self.keep(kept)
        self.audited("1", "abc", a=("playhouse/renewal.py", 5, "if paid >= price:", "if paid > price:", True))
        record = json.loads((self.made / "audit-1.json").read_text(encoding="utf-8"))
        record[tb.builder.NO_UNIT] = {"x": {"path": "playhouse/pages.py", "line": 3, "row": ROW1}, "y": {"path": "playhouse/pages.py", "line": 3, "row": ROW1},
                                      "z": {"path": "playhouse/box.py", "line": 9, "row": ""}}
        (self.made / "audit-1.json").write_text(json.dumps(record), encoding="utf-8")
        self.audited("2", "def")
        record = json.loads((self.made / "audit-2.json").read_text(encoding="utf-8"))
        record[tb.builder.NO_UNIT] = {"w": {"path": "playhouse/box.py", "line": 2, "row": ""}}
        (self.made / "audit-2.json").write_text(json.dumps(record), encoding="utf-8")
        said = self.handed()
        self.assertIn("- step 1: 1 changes, 0 noticed by no test; 3 more not tried, on 2 lines no unit test runs (only an integration test can reach them, or no "
                      "test does), in playhouse/box.py (1), playhouse/pages.py (1)", said)
        self.assertIn("- step 2: 0 changes, 0 noticed by no test; 1 more not tried", said, "a step whose every line no unit test runs is audited, not unaudited")

    def test_with_nothing_recorded_no_survivors_kept_and_no_tests_each_says_so(self):
        self.two_rows()
        said = self.handed()
        self.assertIn("Recorded by the builder's script at each step's gate:\n- nothing", said)
        self.assertIn("- not run: the end's record (building/slice-001/end.json) holds no run of the mutation tool", said)
        self.assertIn("refuses nothing):\n- none", said)
        self.assertIn("from S6 by \"Renew it now\": named by no test", said)

    def test_a_command_not_written_as_asked_is_answered_with_the_usage_and_no_register_is_refused(self):
        self.assertEqual(self.reading("items")[0], 2)
        self.assertEqual(self.reading("nothing", None)[0], 2)
        self.assertEqual(self.reading("match", None, "g")[0], 2)
        (self.made / "register.json").unlink()
        code, said = self.reading("items", None)
        self.assertEqual(code, 1)
        self.assertIn("there is no register", said)


if __name__ == "__main__":
    unittest.main()


class TheFrames(Reading):
    """A frame the end's journeys kept of a row is an item of the walk, judged from its picture; a row not built has none, and a build with no
    journeys lists none."""

    def test_a_frame_of_a_built_row_is_an_item_with_its_picture(self):
        self.two_rows()
        self.assertFalse([name for name in self.names() if name.startswith("frame ")])
        frame = "building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg"
        (self.made / "journeys.json").write_text(json.dumps({"journeys run": {"J1": {"rows": {ROW1: {"title": f"{ROW1}: recorded", "at": 2, "frame": frame},
                                                                                              "A913": {"title": "A913: only Jo", "frame": "x.jpg"}}}}}),
                                                 encoding="utf-8")
        code, said = self.reading("items", None)
        self.assertEqual(code, 0, said)
        line = next(line for line in said.splitlines() if line.startswith("frame "))
        self.assertTrue(line.startswith(f"frame {ROW1}: the picture {(self.project / frame).as_posix()}, taken where the journey's step `{ROW1}` ended: it shows "), line)
        self.assertNotIn("frame A913", said, "a row not built is no item")
        code, said = self.reading("handed", None)
        self.assertIn(f"- {ROW1}: {(self.project / frame).as_posix()}", said)
