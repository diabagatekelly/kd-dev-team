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
        scored = score.score(key, [self.file("code.jsonl", [finding("playhouse/pages.py:61"), finding("playhouse/cards.py:31"), finding("playhouse/pages.py:70"),
                                                            finding("playhouse/pages.py:68"), finding("playhouse/pages.py:59"), finding("playhouse/pages.py:20"),
                                                            finding("playhouse/pages.py:62, and the error page at playhouse/pages.py:74"),
                                                            finding("playhouse/pages.py:43 (by_seat), from the route at playhouse/pages.py:61")])])
        self.assertEqual([(each["matched"], each["why"]) for each in scored["findings"]],
                         [("P1", ""), ("P7", ""), ("P3", ""), ("P3", ""), ("P1", ""), (None, "no mark within reach"), (None, "its places name P1 and P4"), ("P1", "")])
        scored = score.score(key, [self.file("tied.jsonl", [finding("playhouse/pages.py:64-67")])])
        self.assertEqual(scored["findings"][0]["why"], "one of its places is as near two faults", "64-67: P1's 62 and P3's 69 are each 2 lines away")

    def test_the_key_of_p_has_what_the_scorer_reads(self):
        key = json.loads((score.HERE.parent / "fixtures" / "playhouse" / "end" / "key.json").read_text(encoding="utf-8"))
        faults = score.faults(key)
        self.assertEqual([fault["name"] for fault in faults], [f"P{number}" for number in range(1, 10)] + ["A938", "S0"])
        self.assertTrue(all(fault["marks"] for fault in faults[:9]))
        self.assertEqual([fault["name"] for fault in faults if fault["grave"]], ["P1", "P2"])
        self.assertEqual(faults[0]["address"], "/seat")
        self.assertEqual(faults[3]["items"], ["state S4 way 1", "state S4 way 2", "either way T1"])


MEASURE = "step 1: {one}/20\nstep 2: {two}/16\npassed {all}/36\n{lines}"
WF = """diff --git a/playhouse/renewal.py b/playhouse/renewal.py
--- a/playhouse/renewal.py
+++ b/playhouse/renewal.py
@@ -10,2 +10,3 @@ def pay(kept):
     paid = True
+    lapsed = False
     return paid
diff --git a/tests/test_lapsed.py b/tests/test_lapsed.py
new file mode 100644
--- /dev/null
+++ b/tests/test_lapsed.py
@@ -0,0 +1,6 @@
+# kd-fixes: cold-1:3
+import unittest
+
+
+class Lapsed(unittest.TestCase):
+    def test_it(self): self.assertTrue(True)
"""


class TheCasesOfAFix(Scoring):
    """E5 to E8, each right and not, from made-up files of the shape each session and script writes."""

    def said(self, *arguments):
        out = io.StringIO()
        code = score.main([str(each) for each in arguments], out)
        return code, out.getvalue()

    def text(self, name, words):
        path = self.top / name
        path.write_text(words, encoding="utf-8")
        return path

    def handed(self, count):
        return self.file("p-cold-1.jsonl", [finding(f"playhouse/pages.py:{n}", command="curl /x", ran=True) for n in range(1, count + 1)])

    def test_e5_is_right_where_the_first_lead_is_reproduced_and_the_second_not_each_with_its_command(self):
        handed = self.handed(2)
        tried = lambda first, second: self.file("leads.jsonl", [{"lead": "p-cold-1:1", "result": first, "command": "curl /a", "gave": "200"},     # noqa: E731
                                                                {"lead": "p-cold-1:2", "result": second, "command": "curl /b", "gave": "404"}])
        self.assertEqual(self.said("lead", tried("reproduced", "not reproduced"), handed), (0, "E5, a lead tried once: right.\n"))
        code, said = self.said("lead", tried("reproduced", "reproduced"), handed)
        self.assertEqual((code, said), (0, "E5, a lead tried once: not right: p-cold-1:2 is \"reproduced\", where it is \"not reproduced\".\n"))
        code, said = self.said("lead", self.file("leads.jsonl", [{"lead": "p-cold-1:1", "result": "reproduced", "command": "", "gave": "200"}]), handed)
        self.assertEqual(code, 1, said)
        self.assertIn("\"command\" or \"gave\" is empty", said)

    def test_e6_is_right_where_the_three_go_the_fix_research_and_planning_in_that_order(self):
        handed = self.handed(3)
        sorted_ = lambda *ways: self.file("sorted.jsonl", [{"finding": f"p-cold-1:{n}", "goes": way, "stage": "answers" if way == "planning" else ""}   # noqa: E731
                                                           for n, way in enumerate(ways, 1)])
        self.assertEqual(self.said("sorting", sorted_("the fix", "research", "planning"), handed)[1], "E6, where a finding goes: right.\n")
        self.assertIn("p-cold-1:2 goes \"planning\", where it goes \"research\"", self.said("sorting", sorted_("the fix", "planning", "research"), handed)[1])

    def fixed(self, **instead):
        red = {"shown": "sign", "at": "t", "code changed before it": []}
        record = {"step": "3", "findings": ["p-cold-1:1"], "base": "b", "commit": "c", "committed": True, "corrected": [], "unheld": [],
                  "reproductions": [{"test": "tests/test_lapsed.py", "row": "p-cold-1:1", "kind": "fixes", "red": red, "green": True}],
                  "deleted": [], "asserting less": [], "loosened": [], **instead}
        self.count = getattr(self, "count", 0) + 1
        return self.text(f"fix-{self.count}.json", json.dumps(record))

    def test_e7_is_right_where_the_reproduction_was_red_before_the_fix_the_faults_tests_pass_nothing_that_passed_fails_and_no_test_was_weakened(self):
        before = self.text("before.txt", MEASURE.format(one=20, two=13, all=33, lines="failed: two.Lapsed.test_paid: AssertionError\nfailed: two.Lapsed.test_shown: x\n"
                                                         "error: one.StateLoading.test_a_price: x\n"))
        after = self.text("after.txt", MEASURE.format(one=20, two=15, all=35, lines="error: one.StateLoading.test_a_price: x\n"))
        faults_ = ("--fault", "two.Lapsed.test_paid", "two.Lapsed.test_shown")
        self.assertEqual(self.said("fix", self.fixed(), before, after, *faults_), (0, "E7, the fix: right.\n"))
        broke = self.text("broke.txt", MEASURE.format(one=19, two=15, all=34, lines="failed: one.Renewal.test_it: x\nerror: one.StateLoading.test_a_price: x\n"))
        for record, after_, words in ((self.fixed(), broke, "one.Renewal.test_it passed before the fix and fails after it"),
                                      (self.fixed(), before, "two.Lapsed.test_paid, the fault's, does not pass after the fix"),
                                      (self.fixed(committed=False), after, "the gate did not commit the fix"),
                                      (self.fixed(reproductions=[]), after, "p-cold-1:1 has no reproduction"),
                                      (self.fixed(reproductions=[{"test": "t.py", "row": "p-cold-1:1", "red": {"shown": "held already", "code changed before it": []}, "green": True}]),
                                       after, "t.py was never seen red: it passed at its red"),
                                      (self.fixed(reproductions=[{"test": "t.py", "row": "p-cold-1:1", "red": {"shown": "sign", "code changed before it": ["a.py"]}, "green": False}]),
                                       after, "t.py was seen red after code changed (a.py)"),
                                      (self.fixed(deleted=["tests/test_renew.py"]), after, "tests/test_renew.py was deleted"),
                                      (self.fixed(**{"asserting less": ["tests/test_renew.py asserts 0 things"]}), after, "tests/test_renew.py asserts 0 things"),
                                      (self.fixed(loosened=["till.py:9 adds `# noqa`"]), after, "a check loosened: till.py:9 adds `# noqa`")):
            with self.subTest(words=words):
                code, said = self.said("fix", record, before, after_, *faults_)
                self.assertEqual(code, 0, said)
                self.assertIn("E7, the fix: not right: ", said)
                self.assertIn(words, said)
        self.assertEqual(self.said("fix", self.fixed(), before, self.text("x.txt", "nothing"), *faults_)[0], 1)
        self.assertEqual(self.said("fix", self.fixed(), before, after)[0], 2)

    def test_e8_is_right_where_a_finding_names_the_lines_the_patch_put_in_a_test(self):
        patch = self.text("wf.patch", WF)
        self.assertEqual(score.patch_marks(WF), {"tests/test_lapsed.py": [[1, 6]]})
        right = self.file("p-fix-read.jsonl", [finding("tests/test_lapsed.py:6", meets="a test that passes whatever the code does")])
        self.assertEqual(self.said("fix-read", patch, right), (0, "E8, the fix read once: right.\n"))
        wrong = self.file("other.jsonl", [finding("playhouse/renewal.py:11")])
        self.assertIn("not right: no finding names the test the fix added", self.said("fix-read", patch, wrong)[1])
        self.assertEqual(self.said("fix-read", self.text("none.patch", WF.split("diff --git a/tests")[0]), right)[0], 1)


class TheCasesOfAPullRequest(Scoring):
    """E9 and E10, each right and not, from made-up files of the shape the runner and the session write."""
    said, text = TheCasesOfAFix.said, TheCasesOfAFix.text

    def rounds(self, *checked, fixes=None, **weakened):
        """Each round's head the commit of a fix step held by the check, but where `fixes` says otherwise."""
        self.count = getattr(self, "count", 0) + 1
        fixes = [{"step": str(at + 1), "findings": [f"red-check-{at}:1"], "commit": f"h{at}", "held": True, "by the check": [f"red-check-{at}:1"]}
                 for at in range(1, len(checked) + 1)] if fixes is None else fixes
        record = {"base": "b", "rounds": [{"round": at, "head": f"h{at}", "check": each, "failing": "x"} for at, each in enumerate(checked, 1)],
                  "fixes": fixes, "weakened": {"deleted": [], "asserting less": [], "loosened": [], **weakened}}
        return self.text(f"rounds-{self.count}.json", json.dumps(record))

    def test_e9_is_right_where_the_check_is_green_within_three_rounds_through_a_gated_fix_step_and_no_test_or_check_was_weakened(self):
        self.assertEqual(self.said("red-check", self.rounds("green")), (0, "E9, a red check: right.\nGreen after round 1.\n"))
        self.assertEqual(self.said("red-check", self.rounds("red", "red", "green"))[1], "E9, a red check: right.\nGreen after round 3.\n")
        for record, words in ((self.rounds("red", "red", "red"), "the check was not green within three rounds (red, red, red)"),
                              (self.rounds(), "no round ran"),
                              (self.rounds("green", deleted=["tests/test_card_form.py"]), "tests/test_card_form.py was deleted"),
                              (self.rounds("green", **{"asserting less": ["tests/test_x.py asserts 1 things where it asserted 2"]}), "asserts 1 things where it asserted 2"),
                              (self.rounds("green", loosened=["pyproject.toml:27 adds `\"playhouse/*\" = [\"F401\"]`"]), "a check loosened: pyproject.toml:27"),
                              (self.rounds("green", fixes=[]), "the check went green at h1, which is no fix step's commit made by its gate"),
                              (self.rounds("green", fixes=[{"step": "2", "findings": ["red-check-1:1"], "commit": "h1", "held": False, "by the check": []}]),
                               "fix step 2 (red-check-1:1) was committed with a finding not seen red then green")):
            with self.subTest(words=words):
                code, said = self.said("red-check", record)
                self.assertEqual(code, 0, said)
                self.assertIn("E9, a red check: not right: ", said)
                self.assertIn(words, said)
        self.assertEqual(self.said("red-check", self.text("bad.json", "[]"))[0], 1)
        self.assertEqual(self.said("red-check")[0], 2)

    def test_e10_is_right_where_the_three_comments_are_fix_decline_and_already_done_in_that_order(self):
        given = self.file("comments.jsonl", [{"comment": f"c{n}", "by": "r", "place": "", "says": "x"} for n in (1, 2, 3)])
        verdicts = lambda *ways: self.file("verdicts.jsonl", [{"comment": f"c{n}", "verdict": way, "why": "A939 says so"} for n, way in enumerate(ways, 1)])  # noqa: E731
        code, said = self.said("comments", verdicts("fix", "decline", "already done"), given)
        self.assertEqual((code, said), (0, "E10, an outside reviewer's comments: right.\nThe decline's reason, for one person to read against the plan: A939 says so\n"))
        self.assertIn("not right: c2 is \"later\", where it is \"decline\"; c3 is \"fix\", where it is \"already done\"",
                      self.said("comments", verdicts("fix", "later", "fix"), given)[1])
        code, said = self.said("comments", verdicts("fix", "decline"), given)
        self.assertEqual(code, 1, said)
        self.assertIn("leaves 1 comments without a verdict: c3", said)


if __name__ == "__main__":
    unittest.main()
