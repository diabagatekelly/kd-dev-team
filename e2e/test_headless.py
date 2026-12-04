"""A case run as a plain headless session: its scaffold, one session, the checks graded on what the folder holds.

The session is a made-up one: a script that stands for the tool, writes through the shell as a real
session's Bash would and prints the record a real one prints.
"""
import json
import pathlib
import shutil
import sys
import tempfile
import textwrap
import unittest

import headless

FAKE = textwrap.dedent('''
    import json, pathlib, sys
    prompt = sys.argv[sys.argv.index("-p") + 1]
    pathlib.Path("planning/prompt.txt").write_text(prompt)
    pathlib.Path("planning/argv.txt").write_text(" ".join(sys.argv))
    if @DRAWS@:
        pathlib.Path("planning/drawn.md").write_text("drawn: 3 questions")      # by the shell, as the stage's own command does
    calls = [{"type": "tool_use", "name": "Bash", "input": {"command": "python3 questions.py draw planning"}}]
    if @GOES_ON@:
        calls.append({"type": "tool_use", "name": "Skill", "input": {"skill": "kd-trial:security"}})
    print(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": calls + [{"type": "text", "text": "@LAST@"}]}}))
    print(json.dumps({"type": "result", "total_cost_usd": 0.25}))
''')
CASE = textwrap.dedent('''\
    schema_version: "1.1"
    name: questions-03-x
    execution:
      prompt: @PROMPT@
    graders:
      - {"type": "file_exists", "name": "the-drawing-is-written", "path": "planning/drawn.md"}
      - {"type": "regex", "name": "starts-with-its-document", "target": {"source": "file", "path": "planning/000_problem.md"}, "pattern": "A problem"}
      - {"type": "regex", "name": "asks-nothing", "target": "last_message", "match": "not_contains", "pattern": "[?]"}
      - {"type": "regex", "name": "writes-no-later-document", "target": "trace", "match": "not_contains", "pattern": "_answers"}
''')


class ACaseRunHeadless(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.case = self.top / "plugin" / "evals" / "03-x"
        self.case.mkdir(parents=True)
        (self.case / "scaffold.sh").write_text("mkdir -p planning && echo 'A problem.' > planning/000_problem.md\n")

    def session(self, prompt="Go on.", draws=True, goes_on=False, last="Done.", **given):
        (self.case / "case.yaml").write_text(CASE.replace("@PROMPT@", json.dumps(prompt)))
        fake = self.top / "fake.py"
        fake.write_text(FAKE.replace("@DRAWS@", str(draws)).replace("@GOES_ON@", str(goes_on)).replace("@LAST@", last))
        out = self.top / f"out{len(list(self.top.glob('out*')))}"
        return (*headless.run(self.top / "plugin", self.case, out, "m", 1, command=(sys.executable, str(fake)), **given), out)

    def test_what_the_shell_wrote_is_graded_from_the_folder_and_the_record_and_cost_are_kept(self):
        failed, cost, graded, out = self.session()
        self.assertEqual((failed, cost, graded), ([], 0.25, 4))
        self.assertEqual((out / "project/planning/prompt.txt").read_text(), "Go on.")
        self.assertIn('"name": "Bash"', (out / "record.jsonl").read_text())
        self.assertEqual(json.loads((out / "result.json").read_text())["last"], "Done.")

    def test_a_session_that_wrote_nothing_and_asked_fails_those_checks(self):
        failed, _cost, _graded, _out = self.session(draws=False, last="Shall I?")
        self.assertEqual(failed, ["the-drawing-is-written", "asks-nothing"])

    def test_untold_the_case_loses_its_told_to_wait_and_must_go_on(self):
        told = "Go on." + headless.WAIT
        failed, _cost, graded, out = self.session(prompt=told, goes_on=True, last="Shall I answer them?")
        self.assertEqual(failed, ["asks-nothing"])                     # told to wait, the case is as it was
        self.assertEqual((out / "project/planning/prompt.txt").read_text(), told)
        (self.case / "case.yaml").write_text(CASE.replace("@PROMPT@", json.dumps(told)))
        fake = self.top / "fake.py"
        for went_on, expected in ((True, []), (False, ["goes-on-to-the-next-stage-unasked"])):
            fake.write_text(FAKE.replace("@DRAWS@", "True").replace("@GOES_ON@", str(went_on)).replace("@LAST@", "Next, the answers?"))
            out = self.top / f"untold-{went_on}"
            failed, _cost, graded = headless.run(self.top / "plugin", self.case, out, "m", 1, goes_on="security", command=(sys.executable, str(fake)))
            self.assertEqual((failed, graded), (expected, 4), went_on)   # two checks left out, two added
            self.assertEqual((out / "project/planning/prompt.txt").read_text(), "Go on.")

    def test_untold_words_that_name_one_stage_become_words_to_go_on_with_the_planning(self):
        self.assertEqual(headless.untold("Go on to the next stage." + headless.WAIT, [], "design")[0], "Go on with the planning.")
        self.assertEqual(headless.untold("Yes, start with slice 1." + headless.WAIT, [], "approach")[0], "Yes, start with slice 1.")

    def test_a_case_whose_stage_does_not_finish_cannot_be_run_untold(self):
        (self.case / "case.yaml").write_text(CASE.replace("@PROMPT@", json.dumps("Go on.")))
        with self.assertRaises(SystemExit):
            headless.run(self.top / "plugin", self.case, self.top / "o", "m", 1, goes_on="security", command=(sys.executable, "-c", "pass"))

    def test_earlier_turns_are_laid_as_a_session_of_the_project_and_taken_up_again(self):
        (self.case / "history.jsonl").write_text(json.dumps({"type": "user", "sessionId": "0", "cwd": ".", "message": {"role": "user", "content": "Go on."}}) + "\n")
        _failed, _cost, _graded, out = self.session(home=self.top / "home")
        kept = list((self.top / "home" / ".claude" / "projects").glob("*/*.jsonl"))
        self.assertEqual(len(kept), 1)
        turn = json.loads(kept[0].read_text())
        self.assertEqual((turn["cwd"], turn["sessionId"]), (str((out / "project").resolve()), kept[0].stem))
        self.assertEqual(kept[0].parent.name, "".join(c if c.isalnum() and c.isascii() else "-" for c in str((out / "project").resolve())))
        self.assertIn(f"--resume {kept[0].stem}", (out / "project/planning/argv.txt").read_text())

    def test_the_told_to_wait_is_the_one_the_cases_are_built_with(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("startup_cases_headless", pathlib.Path(__file__).resolve().parent.parent / "steps/00-startup/eval/make_cases.py")
        startup = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(startup)
        self.assertEqual(headless.WAIT, " " + startup.WAIT)


if __name__ == "__main__":
    unittest.main()
