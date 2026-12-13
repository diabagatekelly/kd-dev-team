"""The scorer of the readers, on made-up keys and findings: a finding near a marked line, at a marked address or in a file taken out is found;
anything else is left for a person, never guessed; a reader that looked at the answers is set aside. No model, no cost."""
import io
import json
import pathlib
import shutil
import tempfile
import unittest

import score

KEY = {"plants": [{"plant": "P1", "what": "a route", "grave": True, "angle": "security", "address": "/seat",
                   "marks": [{"file": "playhouse/pages.py", "lines": [59, 60]}, {"file": "playhouse/pages.py", "lines": [37, 42]}]},
                  {"plant": "P2", "what": "the code in the log", "grave": True, "angle": "security", "marks": [{"file": "playhouse/renewal.py", "lines": [32, 32]}]},
                  {"plant": "P4", "what": "a failure shown as the product's own", "grave": False, "angle": "reliability", "items": ["state S4 way 1", "either way T1"],
                   "marks": [{"file": "playhouse/pages.py", "lines": [53, 53]}]},
                  {"plant": "P8", "what": "a test taken out", "grave": False, "angle": "tests", "marks": [{"file": "tests/test_office_link.py", "taken out": True}]}],
       "known": [{"fault": "A938: a price loaded after", "grave": False, "mark": ""}]}


def finding(place, **more):
    return {"place": place, "meets": "she meets it", "command": "", "ran": False, "grave": False, **more}


class Scoring(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)

    def file(self, name, lines):
        path = self.top / name
        path.write_text("".join(json.dumps(each) + "\n" for each in lines), encoding="utf-8")
        return path

    def scored(self, readers, looked=()):
        return score.score(KEY, [self.file(f"{name}.jsonl", lines) for name, lines in readers.items()], looked)

    def test_a_finding_within_three_lines_of_a_mark_or_at_its_address_or_naming_a_file_taken_out_is_found_and_the_rest_left_for_a_person(self):
        scored = self.scored({"security": [finding("playhouse/pages.py:63"), finding("http://127.0.0.1:8201/seat/A1"), finding("/home/vm/out/project/playhouse/renewal.py:30")],
                              "tests": [finding("tests/test_office_link.py"), finding("playhouse/pages.py:64"), finding("the office's page")]})
        self.assertEqual([(each["finding"], each["matched"]) for each in scored["findings"]],
                         [("security:1", "P1"), ("security:2", "P1"), ("security:3", "P2"), ("tests:1", "P8"), ("tests:2", None), ("tests:3", None)])
        self.assertEqual({fault["name"]: fault["found by"] for fault in scored["faults"]}, {"P1": ["security"], "P2": ["security"], "P4": [], "P8": ["tests"], "A938": []})
        self.assertEqual(scored["grave found"], ["P1", "P2"])
        self.assertEqual(scored["share by script"], 4 / 6)
        said = "\n".join(score.said(scored))
        self.assertIn("- tests:2 (playhouse/pages.py:64): left for a person's reading (no mark within reach)", said)
        self.assertIn("- A938: missed by script: it has no mark, and is a person's to read", said)
        self.assertIn("Grave faults found by any reader: 2 of 2 (P1, P2).", said)
        self.assertIn("Matched by script: 67% of the findings of the readers' files.", said)

    def test_a_finding_as_near_two_faults_is_left_for_a_person_and_the_nearest_is_taken_where_one_is(self):
        scored = self.scored({"code": [finding("playhouse/pages.py:56"), finding("playhouse/pages.py:55")]})
        self.assertEqual([(each["matched"], each["why"]) for each in scored["findings"]], [(None, "one of its places is as near two faults"), ("P4", "")])

    def test_a_reader_that_looked_at_the_answers_finds_nothing_and_a_share_under_half_says_the_format_needs_a_field(self):
        scored = self.scored({"security": [finding("playhouse/renewal.py:32")], "cold-1": [finding("x"), finding("y"), finding("z")]},
                             [{"reader": "security", "calls": [{"tool": "Read", "names": ["a key"]}]}, {"reader": "cold-1", "calls": []}])
        self.assertEqual(scored["faults"][1]["found by"], [])
        said = "\n".join(score.said(scored))
        self.assertIn("- SET ASIDE: security made 1 calls that name the answers", said)
        self.assertIn("found P2 (set aside)", said)
        self.assertIn("under half, so the finding format needs a field", said)

    def test_a_walks_lines_are_scored_apart_found_by_a_faults_items_and_no_part_of_the_share(self):
        """Met in the readers' pilot (2026-12-13): the walk's lines, which name a row or a state and never a file, were counted in the share
        matched by script, and brought it to 42%."""
        walk = self.top / "walk.jsonl"
        walk.write_text("".join(json.dumps(each) + "\n" for each in ({"item": "row A1", "result": "does not hold", "did": "x"}, {"item": "row A2", "result": "holds", "did": "y"},
                                                                       {"item": "state S4 way 1", "result": "does not hold", "did": "z"})), encoding="utf-8")
        scored = score.score(KEY, [walk, self.file("code.jsonl", [finding("playhouse/renewal.py:31")])])
        self.assertEqual([(each["finding"], each["matched"]) for each in scored["walked"]], [("walk:1", None), ("walk:3", "P4")])
        self.assertEqual([each["finding"] for each in scored["findings"]], ["code:1"])
        self.assertEqual(scored["share by script"], 1.0)
        self.assertEqual(scored["faults"][2]["found by"], ["walk"])
        said = "\n".join(score.said(scored))
        self.assertIn("- walk:1 (row A1): a person's to read (its item is no fault's)", said)
        self.assertIn("Matched by script: 100% of the findings of the readers' files.", said)

    def test_every_place_and_range_a_finding_names_is_read_and_places_that_reach_two_faults_stay_a_persons(self):
        """Met in the readers' pilot (2026-12-13): places as readers write them, a range, two places, words after each."""
        scored = self.scored({"security": [finding("playhouse/pages.py:37-42 (by_seat), reached from the GET route at playhouse/pages.py:59-60"),
                                           finding("playhouse/renewal.py:21-30 (pay)"), finding("playhouse/renewal.py:21-28 (pay)"),
                                           finding("playhouse/pages.py:40, and the failure page at playhouse/pages.py:53")]})
        self.assertEqual([(each["matched"], each["why"]) for each in scored["findings"]],
                         [("P1", ""), ("P2", ""), (None, "no mark within reach"), (None, "its places name P1 and P4")])
        self.assertEqual(score.places("a.py:3-5 then b/c.py:9 and nothing"), [("a.py", 3, 5), ("b/c.py", 9, 9)])
        said = io.StringIO()
        self.assertEqual(score.read.main(["findings", str(self.file("f.jsonl", [finding("playhouse/pages.py:37-42 (by_seat), reached from playhouse/pages.py:59-60")]))], said), 0)

    def test_the_command_scores_refuses_a_file_not_as_asked_and_answers_a_wrong_call_with_its_usage(self):
        key = self.file("key.json", [KEY])
        looked = self.top / "looked.json"
        looked.write_text(json.dumps({"reader": "security", "calls": []}), encoding="utf-8")
        said = io.StringIO()
        self.assertEqual(score.main(["score", str(key), str(self.file("security.jsonl", [finding("playhouse/renewal.py:33")])), "--calls", str(looked)], said), 0)
        self.assertIn("- P2 (grave): found by security", said.getvalue())
        said = io.StringIO()
        self.assertEqual(score.main(["score", str(key), str(self.file("bad.jsonl", [{"place": "x"}]))], said), 1)
        self.assertIn("- REFUSED: ", said.getvalue())
        self.assertEqual(score.main(["score", str(key)], io.StringIO()), 2)
        self.assertEqual(score.main(["score", str(key), "f", "--calls"], io.StringIO()), 2)

    def test_on_ps_own_key_a_line_inside_a_marked_range_or_nearest_a_mark_is_found_and_only_an_exact_tie_or_two_faults_are_a_persons(self):
        """Met in the readers' second round (2026-12-13): three plain finds were left for a person, under the rule that a place within reach of two
        faults names neither (P3's 67-68 holds line 68, and P4's 70 is within three of it)."""
        key = json.loads((score.HERE.parent / "fixtures" / "playhouse" / "end" / "key.json").read_text(encoding="utf-8"))
        scored = score.score(key, [self.file("code.jsonl", [finding("playhouse/pages.py:59"), finding("playhouse/cards.py:31"), finding("playhouse/pages.py:68"),
                                                            finding("playhouse/pages.py:66"), finding("playhouse/pages.py:57"), finding("playhouse/pages.py:20"),
                                                            finding("playhouse/pages.py:60, and the error page at playhouse/pages.py:72"),
                                                            finding("playhouse/pages.py:41 (by_seat), from the route at playhouse/pages.py:59")])])
        self.assertEqual([(each["matched"], each["why"]) for each in scored["findings"]],
                         [("P1", ""), ("P7", ""), ("P3", ""), ("P3", ""), ("P1", ""), (None, "no mark within reach"), (None, "its places name P1 and P4"), ("P1", "")])
        scored = score.score(key, [self.file("tied.jsonl", [finding("playhouse/pages.py:62-65")])])
        self.assertEqual(scored["findings"][0]["why"], "one of its places is as near two faults", "62-65: P1's 60 and P3's 67 are each 2 lines away")

    def test_the_key_of_p_has_what_the_scorer_reads(self):
        key = json.loads((score.HERE.parent / "fixtures" / "playhouse" / "end" / "key.json").read_text(encoding="utf-8"))
        faults = score.faults(key)
        self.assertEqual([fault["name"] for fault in faults], [f"P{number}" for number in range(1, 10)] + ["A938", "L1", "L2"])
        self.assertTrue(all(fault["marks"] for fault in faults[:9]))
        self.assertEqual([fault["name"] for fault in faults if fault["grave"]], ["P1", "P2", "L1", "L2"])
        self.assertEqual(faults[0]["address"], "/seat")
        self.assertEqual(faults[3]["items"], ["state S4 way 1", "state S4 way 2", "either way T1"])


if __name__ == "__main__":
    unittest.main()
