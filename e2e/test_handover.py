"""Each stage accepts what the one before left, on the documents real runs of the four examples left.

`examples/NAME/after/STAGE/` is the planning folder as a run left it once STAGE was done. Each stage's
own unit tests start from documents written by hand; here the scripts as they stand today are given
what sessions really wrote, stage by stage. A script changed so that it no longer takes what the stage
before it leaves (a field renamed, a mark worked out otherwise, a refusal added) would send every
real plan back a stage, and no test on a hand-written document would show it.

For every kept folder two things are held, with no session and no model:

- the stage script names a later stage as next, never the stage just done or one before it;
- the next stage's own script takes the folder: it lists what is to do, and refuses nothing of
  what the earlier stages left.
"""
import importlib.util
import io
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "startup"))   # the made-up machine the startup scripts are tested on
from standin_machine import Machine  # noqa: E402

REMOTE = "https://github.com/someone/something.git"
# The stages in the order `startup/stage.sh` goes through them, by the name it gives each as next.
ORDER = ["problem", "scope map", "requirements", "slice", "approach", "research", "questions", "security", "answers",
         "tests of open facts", "design", "screens", "stack and repository", "readiness", "the owner's list"]
# A kept folder is named for the stage's text; the stage script names the stage otherwise for one of them.
KEPT_AS = {"open-facts": "tests of open facts"}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module     # each script finds the ones it reads by name
    spec.loader.exec_module(module)
    return module


questions = load("questions", ROOT / "questions/questions.py")
answers = load("answers", ROOT / "answers/answers.py")
openfacts = load("openfacts", ROOT / "openfacts/openfacts.py")
design = load("design", ROOT / "designing/design.py")


def said(script, *arguments):
    """(what the script's command returned, what it printed)."""
    out = io.StringIO()
    return script.main([str(argument) for argument in arguments], out), out.getvalue()


def laid(folder, to):
    """A kept folder copied to a place of its own, as the run left it: with the line ends a checkout on Windows may have changed put back."""
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.name != "made-with.json":
            raw = path.read_bytes()
            try:
                raw.decode("utf-8")
                raw = raw.replace(b"\r\n", b"\n")
            except UnicodeDecodeError:
                pass
            (to / path.relative_to(folder)).parent.mkdir(parents=True, exist_ok=True)
            (to / path.relative_to(folder)).write_bytes(raw)
    return to


def kept():
    """Every folder a run left: (the example, the stage it was kept after, the folder)."""
    return [(folder.parent.parent.name, folder.name, folder) for folder in sorted((ROOT / "e2e/examples").glob("*/after/*")) if folder.is_dir()]


class WhatAStageLeftIsTakenByTheNext(unittest.TestCase):
    def test_there_are_kept_folders_of_every_example_and_each_is_after_a_stage_the_script_knows(self):
        found = kept()
        self.assertEqual(sorted({example for example, _stage, _folder in found}),
                         ["01-a-one-line-idea", "02-an-outside-system", "03-an-existing-codebase", "04-similar-verses"])
        for _example, stage, _folder in found:
            self.assertIn(KEPT_AS.get(stage, stage), ORDER, stage)

    def next_named(self, folder, change=None):
        """The stage the stage script names as next for a kept folder laid as a project's planning folder; and its whole report."""
        machine = Machine(self)
        machine.repository(REMOTE)
        laid(folder, machine.project / "planning")
        if change:
            change(machine.project / "planning")
        machine.run("stage.sh", "remember", "planning")
        report = machine.run("stage.sh", "report")
        self.assertEqual(report.returncode, 0, report.stdout + report.stderr)
        named = re.findall(r"next stage by the documents: ([^(\n]*?)\s*\(", report.stdout)
        self.assertEqual(len(named), 1, report.stdout)
        self.assertIn(named[0], ORDER, report.stdout)
        return named[0], report.stdout

    def test_the_stage_script_names_a_later_stage_as_next_and_never_the_one_done_or_one_before(self):
        for example, stage, folder in kept():
            with self.subTest(example=example, after=stage):
                named, report = self.next_named(folder)
                self.assertGreater(ORDER.index(named), ORDER.index(KEPT_AS.get(stage, stage)), f"after {stage} the documents are sent back to {named}")
                self.assertNotIn("no longer exists", report)

    def test_a_folder_the_script_does_send_back_is_seen_to_be(self):
        # What the test above would meet if a script stopped taking what was left: the questions' own file changed under their drawing.
        def changed(planning):
            file = next(planning.glob("slice-*/*_questions/kept.md"))
            file.write_text(file.read_text(encoding="utf-8") + "\n| `a-new-value` | text | the invoice | none | monthly-client-invoice / 1 |\n", encoding="utf-8", newline="\n")
        folder = ROOT / "e2e/examples/02-an-outside-system/after/answers"
        self.assertEqual(self.next_named(folder)[0], "tests of open facts")
        named, _report = self.next_named(folder, changed)
        self.assertEqual(named, "questions")
        self.assertLess(ORDER.index(named), ORDER.index("answers"))

    def test_the_next_stages_own_script_takes_the_folder_as_it_was_left(self):
        for example, stage, folder in kept():
            # On a copy: a script that lists what is to do may leave a file of its own beside the documents, and the examples are kept as they were left.
            copy = laid(folder, pathlib.Path(tempfile.mkdtemp()) / "planning")
            self.addCleanup(shutil.rmtree, copy.parent, True)
            for chosen in sorted(copy.glob("slice-*")):
                with self.subTest(example=example, after=stage, slice=chosen.name):
                    # The questions' script reads the slice, its approach and its research from the first of them on.
                    self.assertEqual(said(questions, "things", chosen)[0], 0)
                    if stage in ("security", "answers", "open-facts"):
                        # The questions as the questions stage and the security pass left them are what today's script draws.
                        self.assertEqual(said(questions, "state", chosen), (0, "drawn\n"))
                        self.assertEqual(said(questions, "check", chosen), (0, "ok\n"))
                        code, listed = said(answers, "next", chosen)
                        self.assertEqual(code, 0, listed)
                        self.assertRegex(listed, r"^\d+ of \d+ questions are settled by \d+ answers; \d+ are left\.")
                    if stage in ("answers", "open-facts"):
                        # The answers as left settle every question, are drawn, and the two stages after take them.
                        self.assertEqual(said(answers, "state", chosen), (0, "drawn\n"))
                        self.assertRegex(said(answers, "next", chosen)[1], r"; 0 are left\.")
                        code, listed = said(openfacts, "next", chosen)
                        self.assertEqual(code, 0, listed)
                        self.assertRegex(listed, r"^\d+ answers are still a test; \d+ have no block yet\.")
                        code, listed = said(design, "next", chosen)
                        self.assertEqual(code, 0, listed)
                        self.assertRegex(listed, r"^0 of \d+ things settled before have their home; \d+ are left\.")
                    if stage == "open-facts":
                        # Every test has its block and the drawing is today's: nothing is sent back to be sorted again.
                        self.assertRegex(said(openfacts, "state", chosen)[1], r"^drawn, \d+ waiting\n$")
                        self.assertRegex(said(openfacts, "next", chosen)[1], r"; 0 have no block yet\.")


    def test_the_examples_are_left_as_they_were_kept(self):
        # Met writing this test: asked what is to do, the open facts' script left a folder of its own in an example.
        before = {path.relative_to(ROOT).as_posix() for path in (ROOT / "e2e/examples").rglob("*")}
        self.test_the_next_stages_own_script_takes_the_folder_as_it_was_left()
        self.assertEqual({path.relative_to(ROOT).as_posix() for path in (ROOT / "e2e/examples").rglob("*")}, before)


if __name__ == "__main__":
    unittest.main()
