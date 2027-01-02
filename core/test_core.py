"""Every branch of the core script: what is refused, with what to do, what is drawn, and its state."""
import datetime
import io
import os
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))   # found beside this file under -I
import core  # noqa: E402

TODAY = datetime.date(2026, 12, 26)
REQUIREMENTS = """# Requirements: Renew a season ticket

- [ ] **renew-and-pay**: A subscriber can renew their season ticket and pay for it by card.
- [ ] **refund-a-renewal**: The office can give a subscriber their money back.
"""
SLICE = """# Slice 1

## Criteria
- **renew-and-pay / 1**: Given a subscriber, when she renews, then she is shown the price.
"""
RULE = """## R1: A renewal costs next season's price for the seat held, whatever was paid this season.
Wrong result: she pays this season's price for next season.
From: renew-and-pay / 1
Worked: a row of a seat whose price rose; next season's price came out.
Again: renewed twice, she is shown the one price and charged once; a price changed by the office since is the one shown.
Read as: one reading
"""
TIES = """## Tie-breakers
- Showing less wins over showing a price in doubt. (the user, 2026-12-20: "Better no price than a wrong one.")
"""
PROTOTYPE = """## Prototype
- 01-start.html
Seen: (the user, 2026-12-21: "I clicked from the seat to the price, that's the flow.")
"""
START = '<h1>Your seat</h1><p>Row F, seat 12.</p><a href="02-result.html">Renew</a>'
RESULT = '<h1>Next season</h1><p>£240.</p><a href="./01-start.html">Back</a>'


class Core(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        planning = pathlib.Path(self._tmp.name).resolve() / "planning"
        self.folder = planning / "slice-001"
        (self.folder / "007_core").mkdir(parents=True)
        (planning / "002_requirements.md").write_text(REQUIREMENTS, encoding="utf-8")
        (self.folder / "004_slice.md").write_text(SLICE, encoding="utf-8")
        self.page("01-start.html", START)
        self.page("02-result.html", RESULT)

    def page(self, name, text):
        (self.folder / "007_core" / name).write_text(text, encoding="utf-8")

    def write(self, text):
        (self.folder / "007_core.md").write_text("# The core\n\n" + text, encoding="utf-8", newline="\n")

    def draw(self, text=None):
        if text is not None:
            self.write(text)
        said = io.StringIO()
        code = core.main(["draw", str(self.folder)], said, today=TODAY)
        return code, said.getvalue()

    def refused(self, text, *expected):
        (self.folder / "007_cored.md").unlink(missing_ok=True)
        code, said = self.draw(text)
        self.assertEqual(code, 1, said)
        for each in expected:
            self.assertIn(each, said)
        self.assertFalse((self.folder / "007_cored.md").exists())
        return said

    def test_a_core_that_holds_is_drawn_beside_it_with_its_rules_tie_breakers_and_pages(self):
        code, said = self.draw(RULE + "\n" + TIES + "\n" + PROTOTYPE)
        self.assertEqual(code, 0, said)
        self.assertIn("drawn: ", said)
        self.assertIn("1 rules, 1 tie-breakers, a prototype of 2 pages seen by the owner", said)
        drawn = (self.folder / "007_cored.md").read_text(encoding="utf-8")
        self.assertIn(core.STAMP % core.mark(self.folder / "007_core.md", self.folder / "007_core"), drawn)
        self.assertIn("- R1: A renewal costs next season's price for the seat held, whatever was paid this season.", drawn)
        self.assertIn('- Showing less wins over showing a price in doubt. (the user, 2026-12-20: "Better no price than a wrong one.")', drawn)
        self.assertIn("- 007_core/01-start.html\n- 007_core/02-result.html\n", drawn)
        self.assertIn('Seen: (the user, 2026-12-21: "I clicked', drawn)

    def test_the_drawing_is_written_with_one_kind_of_line_end_on_every_system(self):
        self.draw(RULE + TIES + PROTOTYPE)
        self.assertNotIn(b"\r\n", (self.folder / "007_cored.md").read_bytes())

    def test_the_state_is_none_then_written_then_drawn_then_stale_when_the_core_or_a_page_changes(self):
        said = lambda: (core.main(["state", str(self.folder)], out := io.StringIO()), out.getvalue().strip())[1]   # noqa: E731
        self.assertEqual(said(), "none")
        self.write(RULE + TIES + PROTOTYPE)
        self.assertEqual(said(), "written")
        self.draw()
        self.assertEqual(said(), "drawn")
        self.page("02-result.html", RESULT + "<p>Changed.</p>")
        self.assertTrue(said().startswith("stale: "))
        self.draw()
        self.assertEqual(said(), "drawn")
        self.write(RULE + TIES + PROTOTYPE + "\nMore.\n")
        self.assertTrue(said().startswith("stale: "))

    def test_the_mark_is_the_core_then_each_page_by_name_as_the_stage_script_cats_them(self):
        self.write(RULE + TIES + PROTOTYPE)
        together = (self.folder / "007_core.md").read_bytes() + (self.folder / "007_core/01-start.html").read_bytes() + (self.folder / "007_core/02-result.html").read_bytes()
        self.assertEqual(core.mark(self.folder / "007_core.md", self.folder / "007_core"), str(core.questions.cksum(together)))

    def test_no_core_document_says_where_it_is_written(self):
        code, said = self.draw()
        self.assertEqual(code, 1)
        self.assertIn("no core yet: write NNN_core.md in the slice's folder", said)

    def test_a_core_with_no_rule_is_refused(self):
        self.refused(TIES + PROTOTYPE, "no rule: each is a block `## R1: <the rule")

    def test_a_rule_missing_a_part_is_refused_with_what_the_part_says(self):
        for field, words in (("Wrong result", "no `Wrong result:`: it says what the person would get"), ("From", "no `From:`: it says the criterion or requirement"),
                             ("Read as", "no `Read as:`: it says `one reading`")):
            with self.subTest(field):
                rule = "\n".join(line for line in RULE.splitlines() if not line.startswith(field + ":")) + "\n"
                self.refused(rule + TIES + PROTOTYPE, "R1 (line 3): " + words)

    def test_a_rule_neither_worked_nor_said_to_have_no_data_is_refused_and_no_data_says_why(self):
        rule = RULE.replace("Worked: a row of a seat whose price rose; next season's price came out.\n", "")
        self.refused(rule + TIES + PROTOTYPE, "neither `Worked:` nor `No data:`", "never a real value")
        self.refused(rule + "No data:\n" + TIES + PROTOTYPE, "`No data:` says why there is none")
        code, said = self.draw(rule + "No data: the office keeps no list of prices yet.\n" + TIES + PROTOTYPE)
        self.assertEqual(code, 0, said)

    def test_a_rule_not_worked_a_second_time_is_refused_with_the_cases_and_once_only_says_why(self):
        # Two audits, 29 and 31 December 2026: each rule had been worked once, from nothing, and the gravest bugs found after delivery were
        # of a rule meeting the same thing again (joined again, changed outside since, made outside and not kept, the reply lost).
        again = next(line for line in RULE.splitlines(True) if line.startswith("Again:"))
        rule = RULE.replace(again, "")
        self.refused(rule + TIES + PROTOTYPE, "R1 (line 3): no `Again:`: the rule is worked a second time, as it was worked the first.",
                     "the thing is made again (joined again, fetched again, sent twice); it was changed outside since, or by the person here; it was made "
                     "outside and not kept here; the reply was lost.", "Where nothing can reach the rule twice: `Again: once only: <why>`")
        self.refused(RULE.replace(again, "Again: once only\n") + TIES + PROTOTYPE, "`Again: once only:` says why nothing reaches the rule twice")
        code, said = self.draw(RULE.replace(again, "Again: once only: the price list is read when the product starts and nothing writes to it.\n") + TIES + PROTOTYPE)
        self.assertEqual(code, 0, said)
        drawn = next(self.folder.glob("*_cored.md")).read_text(encoding="utf-8")
        self.assertIn("  Again: once only: the price list is read when the product starts and nothing writes to it.\n", drawn, "the builder is given it with the rule")

    def test_a_second_reading_still_stands_and_is_refused_until_the_sentence_is_rewritten(self):
        rule = RULE.replace("Read as: one reading", "Read as: the price of the seat she moves to")
        self.refused(rule + TIES + PROTOTYPE, "`Read as:` gives a second reading ('the price of the seat she moves to'): it still stands",
                     "rewrite the sentence until only one is left; then it is `Read as: one reading`")

    def test_a_rule_with_no_sentence_or_a_name_used_twice_is_refused(self):
        self.refused(RULE.replace(": A renewal costs next season's price for the seat held, whatever was paid this season.", "") + TIES + PROTOTYPE, "the rule has no sentence")
        self.refused(RULE + RULE + TIES + PROTOTYPE, "this name is used twice")

    def test_from_names_a_criterion_an_item_or_a_requirement_of_the_slice_and_nothing_else(self):
        for source in ("renew-and-pay / 1", "the item renew-and-pay", "refund-a-renewal, of the requirements"):
            with self.subTest(source):
                code, said = self.draw(RULE.replace("From: renew-and-pay / 1", f"From: {source}") + TIES + PROTOTYPE)
                self.assertEqual(code, 0, said)
        self.refused(RULE.replace("From: renew-and-pay / 1", "From: paying faster") + TIES + PROTOTYPE,
                     "`From:` names nothing of the slice or the requirements ('paying faster'): it names the criterion (`item / n`) or the requirement it serves",
                     "refund-a-renewal, renew-and-pay, renew-and-pay / 1")

    def test_tie_breakers_missing_or_empty_are_refused(self):
        self.refused(RULE + PROTOTYPE, "no `## Tie-breakers`: the owner is asked once what wins")
        self.refused(RULE + "## Tie-breakers\n\n" + PROTOTYPE, "Tie-breakers (line 9): no line")

    def test_a_tie_breaker_that_is_not_the_owners_dated_words_is_refused(self):
        for line, words in (("- Exact wins over fast.", 'it does not end in the owner\'s own dated words: (the user, YYYY-MM-DD: "their words")'),
                            ('- Exact wins. (the user, last week: "exact")', "'last week' is no date"),
                            ('- Exact wins. (the user, 2026-13-01: "exact")', "'2026-13-01' is no date"),
                            ('- Exact wins. (the user, 2027-01-02: "exact")', "2027-01-02 is after today (2026-12-26)"),
                            ('- Exact wins. (the user, 2026-12-20: " ")', "the quoted words are empty")):
            with self.subTest(line):
                said = self.refused(RULE + f"## Tie-breakers\n{line}\n" + PROTOTYPE, "Tie-breakers (line 10): " + words)
                self.assertIn("A tie-breaker is the owner's answer, never one written for them", said)

    def test_none_at_the_owners_word_is_one_line_alone(self):
        code, said = self.draw(RULE + '## Tie-breakers\nNone (the user, 2026-12-20: "Nothing pulls apart here.")\n' + PROTOTYPE)
        self.assertEqual(code, 0, said)
        self.assertIn("no tie-breaker, at the owner's word", said)
        self.refused(RULE + TIES + '- None (the user, 2026-12-20: "none")\n' + PROTOTYPE, "`None` is the one line of the section")

    def test_a_prototype_missing_or_listing_no_page_or_one_not_there_is_refused(self):
        self.refused(RULE + TIES, "no `## Prototype`: the core flow as plain pages in 007_core/")
        self.refused(RULE + TIES + PROTOTYPE.replace("- 01-start.html\n", ""), "no page is listed")
        self.refused(RULE + TIES + PROTOTYPE.replace("01-start.html", "01-begin.html"), "'01-begin.html' is not a page in 007_core/")

    def test_a_page_no_link_reaches_is_refused(self):
        self.page("03-lost.html", "<h1>Nobody links here</h1>")
        self.refused(RULE + TIES + PROTOTYPE, "007_core/03-lost.html: no page and no line of the list reaches it by a link")
        self.page("02-result.html", RESULT + '<a href="03-lost.html#top">On</a>')
        code, said = self.draw()
        self.assertEqual(code, 0, said)

    def test_a_link_elsewhere_or_from_a_page_to_itself_reaches_nothing(self):
        self.page("02-result.html", '<a href="https://elsewhere.example/02-result.html">Out</a><a href="02-result.html">Me</a>')
        self.page("01-start.html", '<a href="../02-result.html">Up</a>')
        self.refused(RULE + TIES + PROTOTYPE, "007_core/02-result.html: no page and no line of the list reaches it")

    def test_a_page_with_a_script_or_a_form_that_posts_is_refused(self):
        self.page("02-result.html", RESULT + "<SCRIPT>alert(1)</SCRIPT>")
        self.refused(RULE + TIES + PROTOTYPE, "007_core/02-result.html: it holds a script")
        self.page("02-result.html", RESULT + '<form method="POST" action="/pay"><button>Pay</button></form>')
        self.refused(RULE + TIES + PROTOTYPE, "007_core/02-result.html: it holds a form that posts")
        self.page("02-result.html", RESULT + '<form action="02-result.html"><button>Look</button></form>')
        self.assertEqual(self.draw()[0], 0)

    def test_the_record_of_a_look_is_the_owners_dated_words_only(self):
        self.refused(RULE + TIES + PROTOTYPE.replace(PROTOTYPE.splitlines()[2] + "\n", ""), "no `Seen:`", "Your own look is no record")
        self.refused(RULE + TIES + PROTOTYPE.replace('(the user, 2026-12-21: "I clicked from the seat to the price, that\'s the flow.")', "I opened each page and it reads well."),
                     "`Seen:` is not the owner's own dated words", "The record of a look is the owner's words only")
        self.refused(RULE + TIES + PROTOTYPE.replace("2026-12-21", "2026-12-31"), "`Seen:`: 2026-12-31 is after today", "The record of a look is the owner's words only")
        self.refused(RULE + TIES + PROTOTYPE.replace("I clicked from the seat to the price, that's the flow.", ""), "the quoted words are empty")

    def test_a_shell_that_may_not_write_the_project_is_told_the_drawing_was_not_kept(self):
        self.write(RULE + TIES + PROTOTYPE)
        (self.folder / "007_cored.md").mkdir()   # a directory where the file goes: writing it fails on every system
        code, said = self.draw()
        self.assertEqual(code, 0)
        self.assertIn("drawn, and not written (", said)
        self.assertIn("Say so; do not write it by hand.", said)

    def test_the_latest_core_by_its_number_is_read(self):
        self.write("Old.\n")
        os.rename(self.folder / "007_core.md", self.folder / "006_core.md")
        self.write(RULE + TIES + PROTOTYPE)
        self.assertEqual(self.draw()[0], 0)


class Usage(unittest.TestCase):
    def test_no_command_or_an_unknown_one_prints_the_usage(self):
        for arguments in ([], ["show", "x"]):
            said = io.StringIO()
            self.assertEqual(core.main(arguments, said), 2)
            self.assertIn("Usage:", said.getvalue())

    def test_a_slice_folder_that_is_not_there_is_said_and_no_stage_is_called_missing(self):
        said = io.StringIO()
        self.assertEqual(core.main(["draw", "no/such/folder"], said), 1)
        self.assertIn("there is no folder 'no/such/folder' from where this shell is", said.getvalue())


if __name__ == "__main__":
    unittest.main()
