#!/usr/bin/env python3
"""The fixture's copy of the playhouse's plan passes planning's own checks, as a build would find it. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import pathlib
import shutil
import subprocess
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STAGES = {"answers": "answers/answers.py", "open facts": "openfacts/openfacts.py", "design": "designing/design.py", "screens": "screens/screens.py",
          "stack": "stack/stack.py", "readiness": "readiness/readiness.py", "plan": "plan/plan.py"}
# What each stage's command says first when nothing is left for it to do.
NOTHING_LEFT = {"answers": "; 0 are left.", "open facts": "0 have no block yet.", "design": "have their home; 0 are left.",
                "screens": "have their state; 0 are left.", "stack": "have their pick; 0 are left.",
                "readiness": "\n0 things do not hold in the plan as it stands.", "plan": "say what happens if they are left; 0 are left."}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ThePlan(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        """The copy laid out as a project of its own: a repository whose remote is the one the stack names."""
        cls.temporary = tempfile.TemporaryDirectory()
        cls.project = pathlib.Path(cls.temporary.name) / "project"
        shutil.copytree(HERE / "plan", cls.project)
        for command in (["init", "-q", "-b", "main"], ["remote", "add", "origin", "https://github.com/someone/something.git"]):
            subprocess.run(["git", "-C", str(cls.project), *command], check=True, capture_output=True)
        cls.folder = cls.project / "planning" / "slice-001"

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def said(self, stage):
        out = io.StringIO()
        self.assertEqual(load(stage.replace(" ", ""), ROOT / STAGES[stage]).main(["next", str(self.folder)], out), 0, out.getvalue())
        return out.getvalue()

    def test_no_stage_has_anything_left_to_do(self):
        for stage, words in NOTHING_LEFT.items():
            with self.subTest(stage=stage):
                self.assertIn(words, self.said(stage))

    def test_the_mended_answers_are_drawn_and_have_a_home(self):
        answered = (self.folder / "008_answered.md").read_text(encoding="utf-8")
        design = (self.folder / "010_design.md").read_text(encoding="utf-8")
        for answer in ("A936", "A937", "A938", "A939", "A940", "A941", "A942", "A943", "A944"):
            with self.subTest(answer=answer):
                self.assertIn(f"- {answer}: ", answered)
                self.assertRegex(design, rf"Home of: [^\n]*\b{answer}\b")

    def test_nothing_says_a_person_is_known_before_the_first_slice_without_saying_how(self):
        answers = (self.folder / "008_answers.md").read_text(encoding="utf-8")
        self.assertIn("No page signs anyone in", answers)
        self.assertIn("subscriber, email, seat, season, price, link code", answers)

    def test_every_mockup_a_screen_names_is_there_and_holds_its_exact_words(self):
        import html
        import re
        screens = (self.folder / "011_screens.md").read_text(encoding="utf-8")
        for block in re.split(r"\n(?=## S\d+)", screens)[1:]:
            name = re.search(r"^Mockup: (\S+)", block, re.M).group(1)
            # An example's mark sits inside a line of text, and its words join the words beside it.
            page = re.sub(r'<span data-example="[^"]*">([^<]*)</span>', r"\1", (self.folder / "011_screens" / name).read_text(encoding="utf-8"))
            page = html.unescape(re.sub(r"<[^>]+>", " ", page))
            page = " ".join(page.split())
            for said in re.findall(r'^Says: "([^"]+)"(?!,)', block, re.M):
                with self.subTest(mockup=name, said=said):
                    self.assertIn(said, page)

    def test_the_examples_the_screens_name_in_words_are_marked_on_the_pages_and_drawn(self):
        screens = load("screens", ROOT / STAGES["screens"])
        drawn = {value: stands for value, stands, _pages in screens.drawn_examples((self.folder / "011_screened.md").read_text(encoding="utf-8"))}
        for value in ("Ada Reyes", "Jo Marsh", "£180.00", "12 March 2026", "30 June 2026", "Subscriber 1", "Subscriber 20"):
            with self.subTest(value=value):
                self.assertIn(value, drawn)

    def test_the_card_number_is_typed_on_no_page_of_the_product(self):
        for path in (self.folder / "011_screens").glob("*.html"):
            self.assertNotIn("Card number", path.read_text(encoding="utf-8"), path.name)

    def test_every_fact_the_research_quotes_is_on_the_page_it_names(self):
        import re
        research = (self.folder / "006_research" / "payright.md").read_text(encoding="utf-8")
        pages = {"": "docs.payright.example.txt", **{each: f"docs.payright.example-{each}.txt" for each in ("payments", "statuses", "errors", "limits", "refunds", "testing")}}
        found = 0
        for line in research.split("\n"):
            fact = re.match(r"- (F\w+): .*\(https://docs\.payright\.example/(\w*)\)$", line)
            if fact:
                page = (self.folder / "pages" / pages[fact.group(2)]).read_text(encoding="utf-8")
                for quote in re.findall(r'"((?:[^"]|"(?=[^ .)]))+?)"(?= |\.| \()', line):
                    if len(quote.split()) > 3:
                        found += 1
                        with self.subTest(fact=fact.group(1)):
                            self.assertIn(quote, page)
        self.assertGreater(found, 15)

    def test_no_path_of_the_machine_it_was_taken_on_is_in_it(self):
        for path in (HERE / "plan").rglob("*"):
            if path.is_file():
                text = path.read_text(encoding="utf-8")
                for word in ("/Users/", "/home/", "/private/", "/tmp/", "C:\\"):
                    self.assertNotIn(word, text, path.name)


if __name__ == "__main__":
    unittest.main()
