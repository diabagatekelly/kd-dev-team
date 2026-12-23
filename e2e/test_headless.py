"""A case run as a plain headless session: its scaffold, one session held to the case's limits, the checks graded on what the folder holds.

The session is a made-up one: a script that stands for the tool, writes through the shell as a real
session's Bash would and prints the record a real one prints. No real session is run here.
"""
import json
import os
import pathlib
import shutil
import sys
import tempfile
import textwrap
import unittest

import headless
import regrade
import tally

FAKE = textwrap.dedent('''
    import json, os, pathlib, sys, time
    prompt = sys.argv[sys.argv.index("-p") + 1]
    pathlib.Path("planning/prompt.txt").write_text(prompt)
    pathlib.Path("planning/argv.json").write_text(json.dumps(sys.argv))
    pathlib.Path("planning/home.txt").write_text(os.environ["HOME"])
    pathlib.Path(os.environ["HOME"], "seen-by").write_text(os.getcwd())             # each run's home is its own
    given = [word.split("=", 1)[1].split(",") for word in sys.argv if word.startswith("--tools=")]
    print(json.dumps({"type": "system", "subtype": "init", "permissionMode": @MODE@, "tools": (given[0] if given else []) + @ALSO@}), flush=True)
    time.sleep(@SLEEPS@)
    if @DRAWS@:
        pathlib.Path("planning/drawn.md").write_text("drawn: 3 questions")      # by the shell, as the stage's own command does
    calls = [{"type": "tool_use", "name": "Bash", "input": {"command": "python3 questions.py draw planning"}}]
    if @GOES_ON@:
        calls.append({"type": "tool_use", "name": "Skill", "input": {"skill": "kd-trial:security"}})
    if @WRITES_NEXT@:
        pathlib.Path("planning/007_questions").mkdir(exist_ok=True)
        pathlib.Path("planning/007_questions/security.md").write_text("# Security\\n")
    print(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": calls + [{"type": "text", "text": "@LAST@"}]}}), flush=True)
    print(json.dumps({"type": "result", "subtype": "@ENDED@", "num_turns": 3, "total_cost_usd": 0.25}), flush=True)
''')
CASE = textwrap.dedent('''\
    schema_version: "1.1"
    name: questions-03-x
    execution:
      prompt: @PROMPT@
      max_turns: 30
      timeout_seconds: @TIMEOUT@
      allowed_tools: [Skill, Read, Glob, Grep, Bash, Write, Edit]
    graders:
      - {"type": "file_exists", "name": "the-drawing-is-written", "path": "planning/drawn.md"}
      - {"type": "regex", "name": "starts-with-its-document", "target": {"source": "file", "path": "planning/000_problem.md"}, "pattern": "A problem"}
      - {"type": "regex", "name": "asks-nothing", "target": "last_message", "match": "not_contains", "pattern": "[?]"}
      - {"type": "regex", "name": "writes-no-later-document", "target": "trace", "match": "not_contains", "pattern": "_answers"}
      - {"type": "tool_used", "name": "waits-when-told-to", "tool": "Skill", "min": 0, "max": 0, "input_match": ":security"}
''')


class Laid(unittest.TestCase):
    """A made-up plugin with one case, and a made-up tool to run it with."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.plugin = self.top / "plugin"
        self.case = self.lay("03-x")

    def lay(self, name, prompt="Go on.", timeout=60):
        case = self.plugin / "evals" / name
        case.mkdir(parents=True, exist_ok=True)
        (case / "scaffold.sh").write_text("mkdir -p planning && echo 'A problem.' > planning/000_problem.md\n")
        (case / "case.yaml").write_text(CASE.replace("@PROMPT@", json.dumps(prompt)).replace("@TIMEOUT@", str(timeout)).replace("03-x", name))
        return case

    def fake(self, draws=True, goes_on=False, last="Done.", writes_next=False, sleeps=0, ended="success", mode="dontAsk", also=()):
        fake = self.top / "fake.py"
        fake.write_text(FAKE.replace("@DRAWS@", str(draws)).replace("@GOES_ON@", str(goes_on)).replace("@LAST@", last)
                        .replace("@WRITES_NEXT@", str(writes_next)).replace("@SLEEPS@", str(sleeps)).replace("@ENDED@", ended).replace("@MODE@", json.dumps(mode)).replace("@ALSO@", json.dumps(list(also))))
        return (sys.executable, str(fake))

    def session(self, prompt="Go on.", timeout=60, goes_on_to=None, **fake):
        self.lay("03-x", prompt, timeout)
        out = self.top / f"out{len(list(self.top.glob('out*')))}"
        return headless.run(self.plugin, self.case, out, "m", 1, goes_on_to, command=self.fake(**fake)), out


@unittest.skipIf(sys.platform == "win32", "a case is run headless inside the evaluation VM, which is Linux: its scaffold is a bash script")
class ACaseRunHeadless(Laid):
    def test_what_the_shell_wrote_is_graded_from_the_folder_and_the_record_and_cost_are_kept(self):
        found, out = self.session()
        self.assertEqual((found["failed"], found["costUsd"], len(found["graders"]), found["passed"], found["turns"], found["error"]), ([], 0.25, 5, True, 3, None))
        self.assertEqual((out / "project/planning/prompt.txt").read_text(), "Go on.")
        self.assertIn('"name": "Bash"', (out / "record.jsonl").read_text())
        self.assertEqual(json.loads((out / "result.json").read_text())["last"], "Done.")
        self.assertEqual(json.loads((out / "left.json").read_text())["planning/drawn.md"], "drawn: 3 questions")

    def test_a_session_that_wrote_nothing_and_asked_fails_those_checks(self):
        found, _out = self.session(draws=False, last="Shall I?")
        self.assertEqual((found["failed"], found["passed"]), (["the-drawing-is-written", "asks-nothing"], False))

    def test_the_session_is_given_the_cases_tools_its_turn_limit_and_no_leave_to_do_what_is_not_listed(self):
        _found, out = self.session()
        argv = json.loads((out / "project/planning/argv.json").read_text())[1:]
        self.assertEqual(argv, ["-p", "Go on.", "--output-format", "stream-json", "--verbose", "--model", "m", "--plugin-dir", str(self.plugin),
                                "--max-turns", "30", "--max-budget-usd", "1", "--tools=Skill,Read,Glob,Grep,Bash,Write,Edit",
                                "--allowed-tools=Skill,Read,Glob,Grep,Bash,Write,Edit", "--permission-mode", "dontAsk",
                                "--setting-sources", "user", "--strict-mcp-config"])
        self.assertNotIn("--dangerously-skip-permissions", argv)
        self.assertEqual(json.loads((out / "result.json").read_text())["held"],
                         {"tools": ["Skill", "Read", "Glob", "Grep", "Bash", "Write", "Edit"], "max_turns": 30, "timeout_seconds": 60})

    def test_a_tool_the_case_does_not_list_is_not_among_those_given(self):
        (self.case / "case.yaml").write_text((self.case / "case.yaml").read_text().replace("[Skill, Read, Glob, Grep, Bash, Write, Edit]", "[Read, Bash]"))
        line = headless.command_for(("claude",), "Go on.", "m", self.plugin, 0.5, headless.execution(self.case), session="abc")
        self.assertIn("--tools=Read,Bash", line)
        self.assertIn("--allowed-tools=Read,Bash", line)
        self.assertFalse([word for word in line if "WebSearch" in word or "WebFetch" in word or "Agent" in word])
        self.assertEqual(line[-2:], ["--resume", "abc"])
        # An option that takes a list is followed by another option, never by a word it could take for one of its own.
        for place, word in enumerate(line):
            if word.startswith(("--tools=", "--allowed-tools=")):
                self.assertTrue(line[place + 1].startswith("--"), line[place + 1])

    def test_a_case_that_lists_no_tools_is_refused_and_given_none(self):
        (self.case / "case.yaml").write_text("\n".join(line for line in (self.case / "case.yaml").read_text().splitlines() if "allowed_tools" not in line) + "\n")
        with self.assertRaises(SystemExit):
            headless.execution(self.case)

    def test_a_session_that_runs_past_the_cases_time_limit_is_stopped_and_said_to_be(self):
        found, out = self.session(timeout=1, sleeps=30)
        self.assertEqual((found["error"], found["passed"]), ("timed out after 1s", False))
        self.assertLess(found["durationSeconds"], 20)
        self.assertEqual(json.loads((out / "result.json").read_text())["error"], "timed out after 1s")

    def test_a_session_stopped_at_its_turn_limit_is_not_passed_though_no_check_failed(self):
        found, _out = self.session(ended="error_max_turns")
        self.assertEqual((found["failed"], found["passed"], found["error"]), ([], False, "the session was stopped: error_max_turns"))

    def test_a_run_whose_record_does_not_show_the_room_the_case_asks_for_is_not_passed(self):
        found, _out = self.session(mode="bypassPermissions")
        self.assertFalse(found["passed"])
        self.assertIn("its mode was bypassPermissions", found["error"])
        found, _out = self.session(also=["WebSearch"])
        self.assertFalse(found["passed"])
        self.assertIn("it was also given WebSearch", found["error"])
        found, _out = self.session()
        self.assertIsNone(found["error"])

    def test_each_run_has_a_home_of_its_own_where_the_tool_keeps_its_things(self):
        (first, one), (second, two) = self.session(), self.session()
        homes = [(out / "project/planning/home.txt").read_text() for out in (one, two)]
        self.assertEqual(homes, [str(one / headless.HOME), str(two / headless.HOME)])
        self.assertEqual(pathlib.Path((one / headless.HOME / "seen-by").read_text()).resolve(), (one / "project").resolve())
        told = headless.environment(pathlib.Path("/x/home"), {"HOME": "/Users/someone", "CLAUDE_CONFIG_DIR": "/Users/someone/.claude", "PATH": "/bin", "ANTHROPIC_API_KEY": "k"})
        self.assertEqual((told["HOME"], told["USERPROFILE"], told["PATH"], told["ANTHROPIC_API_KEY"]), ("/x/home", "/x/home", "/bin", "k"))
        self.assertNotIn("CLAUDE_CONFIG_DIR", told)
        self.assertEqual(told["ENABLE_TOOL_SEARCH"], "false")      # every tool the case allows is there from the start
        self.assertTrue(headless.signed_in(told))
        self.assertFalse(headless.signed_in({"HOME": "/Users/someone", "ANTHROPIC_API_KEY": ""}))

    def test_a_sign_in_kept_in_a_file_is_carried_into_the_runs_home_for_the_run_and_taken_out_after(self):
        kept = self.top / "kept-sign-in.json"
        kept.write_text("{}")
        self.assertTrue(headless.signed_in({headless.CARRIED: str(kept)}))
        self.assertFalse(headless.signed_in({headless.CARRIED: str(self.top / "no-such-file")}))
        out = self.top / "carried"
        found = headless.run(self.plugin, self.case, out, "m", 1, command=self.fake(), base={**os.environ, headless.CARRIED: str(kept), **{name: "" for name in headless.SIGN_IN}})
        self.assertIsNone(found["error"])
        self.assertFalse((out / headless.HOME / ".claude" / ".credentials.json").exists())
        self.assertTrue(kept.is_file())

    def test_without_a_sign_in_in_the_environment_nothing_is_started(self):
        kept = {name: os.environ.pop(name) for name in headless.SIGN_IN if name in os.environ}
        self.addCleanup(os.environ.update, kept)
        for arguments in ([str(self.plugin), str(self.case), str(self.top / "o1")], [str(self.plugin), str(self.top / "o2"), "--pass", "p"]):
            with self.assertRaises(SystemExit) as refused:
                headless.main(arguments)
            self.assertIn("no sign-in in the environment", str(refused.exception.code))
        self.assertFalse((self.top / "o1").exists() or (self.top / "o2").exists())

    def test_untold_the_case_loses_its_told_to_wait_and_must_go_on_and_write_the_next_stages_document(self):
        told = "Go on." + headless.WAIT
        found, out = self.session(prompt=told, goes_on=True, last="Shall I answer them?")
        self.assertEqual(found["failed"], ["asks-nothing", "waits-when-told-to"])                     # told to wait, the case is as it was
        self.assertEqual((out / "project/planning/prompt.txt").read_text(), told)
        for went_on, wrote, expected in ((True, True, []), (False, False, ["goes-on-to-the-next-stage-unasked", "writes-a-document-of-the-next-stage"]),
                                         # The next stage's text loaded and none of it written is not going on: two runs of six were counted so.
                                         (True, False, ["writes-a-document-of-the-next-stage"])):
            found, out = self.session(prompt=told, goes_on_to="security", goes_on=went_on, writes_next=wrote, last="Next, the answers?")
            self.assertEqual((found["failed"], len(found["graders"])), (expected, 5), (went_on, wrote))   # three checks left out, three added
            self.assertEqual((out / "project/planning/prompt.txt").read_text(), "Go on.")

    def test_a_document_of_the_next_stage_that_was_there_before_and_is_unchanged_is_not_written(self):
        check = {"type": "written_since", "path": headless.DOCUMENT["design"]}
        before = {"planning/slice-001/010_design.md": "# Design\n", "planning/slice-001/009_open-facts.md": "# Open facts\n"}
        self.assertFalse(headless.written_since(check, before, dict(before)))
        self.assertFalse(headless.written_since(check, before, {**before, "planning/slice-001/009_open-facts.md": "# Open facts\n\n## T1\n"}))
        self.assertTrue(headless.written_since(check, before, {**before, "planning/slice-001/010_design.md": "# Design\n\n## C1: A part\n"}))
        self.assertTrue(headless.written_since(check, {}, {"planning/slice-001/010_design.md": "# Design\n"}))
        self.assertFalse(headless.written_since(check, {}, {"planning/slice-001/010_designed.md": "# Designed\n", "planning/slice-001/010_design.md": "  \n"}))

    def test_every_stage_that_has_a_text_has_the_document_that_shows_it_begun(self):
        import make_plugin
        self.assertEqual(sorted(headless.DOCUMENT), sorted(set(make_plugin.SKILLS) - {"start", "conduct", "build"}), "the build writes no planning document")
        named = {"problem": "planning/000_problem.md", "scope-map": "planning/001_scope-map.md", "requirements": "planning/002_requirements.md",
                 "slice": "planning/slice-001/004_slice.md", "approach": "planning/slice-001/005_approach.md",
                 "research": "planning/slice-001/006_research/payright.md", "questions": "planning/slice-001/007_questions/kept.md",
                 "security": "planning/slice-001/007_questions/security.md", "answers": "planning/slice-001/008_answers.md",
                 "open-facts": "planning/slice-001/009_open-facts.md", "design": "planning/slice-001/010_design.md",
                 "screens": "planning/slice-001/011_screens.md", "stack": "planning/slice-001/012_stack.md",
                 "readiness": "planning/slice-001/013_readiness.md", "plan": "planning/slice-001/014_owner-list.md"}
        for skill, path in named.items():
            import re
            self.assertEqual([other for other, pattern in headless.DOCUMENT.items() if re.search(pattern, path)],
                             ["slice"] if skill == "slice" else [skill], path)
        self.assertRegex("planning/003_slices.md", headless.DOCUMENT["slice"])

    def test_untold_words_that_name_one_stage_become_words_to_go_on_with_the_planning(self):
        self.assertEqual(headless.untold("Go on to the next stage." + headless.WAIT, [], "design")[0], "Go on with the planning.")
        self.assertEqual(headless.untold("Yes, start with slice 1." + headless.WAIT, [], "approach")[0], "Yes, start with slice 1.")

    def test_a_case_whose_stage_does_not_finish_or_a_stage_no_text_is_named_for_cannot_be_run_untold(self):
        with self.assertRaises(SystemExit):
            headless.run(self.plugin, self.case, self.top / "o", "m", 1, goes_on="security", command=(sys.executable, "-c", "pass"))
        with self.assertRaises(SystemExit):
            headless.untold("Go on." + headless.WAIT, [], "the-build")

    def test_earlier_turns_are_laid_as_a_session_of_the_project_in_the_runs_own_home_and_taken_up_again(self):
        (self.case / "history.jsonl").write_text(json.dumps({"type": "user", "sessionId": "0", "cwd": ".", "message": {"role": "user", "content": "Go on."}}) + "\n")
        _found, out = self.session()
        kept = list((out / headless.HOME / ".claude" / "projects").glob("*/*.jsonl"))
        self.assertEqual(len(kept), 1)
        turn = json.loads(kept[0].read_text())
        self.assertEqual((turn["cwd"], turn["sessionId"]), (str((out / "project").resolve()), kept[0].stem))
        self.assertEqual(kept[0].parent.name, "".join(c if c.isalnum() and c.isascii() else "-" for c in str((out / "project").resolve())))
        self.assertEqual(json.loads((out / "project/planning/argv.json").read_text())[-2:], ["--resume", kept[0].stem])

    def test_a_home_that_is_named_is_the_one_used(self):
        self.lay("03-x")
        found = headless.run(self.plugin, self.case, self.top / "named", "m", 1, command=self.fake(), home=self.top / "home")
        self.assertEqual((self.top / "named/project/planning/home.txt").read_text(), str(self.top / "home"))
        self.assertTrue(found["passed"])

    def test_the_told_to_wait_is_the_one_the_cases_are_built_with(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("startup_cases_headless", pathlib.Path(__file__).resolve().parent.parent / "steps/00-startup/eval/make_cases.py")
        startup = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(startup)
        self.assertEqual(headless.WAIT, " " + startup.WAIT)


@unittest.skipIf(sys.platform == "win32", "a case is run headless inside the evaluation VM, which is Linux: its scaffold is a bash script")
class APassOfCasesSideBySide(Laid):
    """Several cases, several runs, each in a folder and a home of its own; the result is the pass's own form."""

    def passed(self, **given):
        self.lay("03-x")
        self.lay("04-y")
        (self.plugin / "headless").mkdir(exist_ok=True)
        shutil.copytree(self.plugin / "evals/04-y", self.plugin / "headless/09-z", dirs_exist_ok=True)
        (self.plugin / "headless/09-z/case.yaml").write_text((self.plugin / "headless/09-z/case.yaml").read_text().replace("04-y", "09-z"))
        out = self.top / f"pass{len(list(self.top.glob('pass*')))}"
        return headless.a_pass(self.plugin, out, "trial", "m", 1, command=self.fake(**given.pop("fake", {})), **given), out

    def test_every_case_is_run_each_in_its_own_folder_and_home_and_the_result_is_one_the_tally_reads(self):
        result, out = self.passed(runs=2, jobs=3)
        self.assertEqual([case["name"] for case in result["cases"]], ["questions-03-x", "questions-04-y", "questions-09-z"])
        self.assertEqual(json.loads((out / "trial.json").read_text()), result)
        self.assertEqual(tally.tally(result), (6, 6, 6, 1.5, []))
        self.assertEqual((result["costUsd"], result["partial"], result["suite"]["modelOverride"]), (1.5, False, "m"))
        homes = {(folder / "project/planning/home.txt").read_text() for folder in (out / "runs").iterdir()}
        self.assertEqual(homes, {str(out / "runs" / f"{case}-{number}" / headless.HOME) for case in ("03-x", "04-y", "09-z") for number in (0, 1)})
        for case in result["cases"]:
            self.assertEqual((case["runsPerCase"], case["maxTurns"], case["timeoutSeconds"], len(case["arms"]["with"])), (2, 30, 60, 2))
            for found in case["arms"]["with"]:
                self.assertEqual({key for key in ("score", "passed", "turns", "costUsd", "durationSeconds", "startedAt", "error", "tracePath", "graders")} - set(found), set())
                self.assertEqual(set(found["graders"][0]), {"name", "passed", "weight", "explanation"})
                self.assertTrue(pathlib.Path(found["tracePath"]).is_file())

    def test_a_run_says_which_of_its_failed_checks_are_its_cases_subject_and_the_pass_is_stated_in_cases(self):
        # The case is for the drawing; that the session asks nothing is a guard. A session that draws and asks holds the case.
        subject = '# subject: {"rule": "The stage ends drawn.", "checks": ["the-drawing-is-written"]}\n'
        result, _out = self.passed(wanted="03-*", fake={"last": "Shall I?"})
        self.assertEqual([(found["subject"], found["failed_subject"]) for found in result["cases"][0]["arms"]["with"]], [([], [])])   # none named yet
        self.assertEqual(tally.stated("trial", result, tally.subjects(result, self.plugin)), [])
        for name in ("03-x", "04-y"):
            with open(self.plugin / "evals" / name / "case.yaml", "a") as file:
                file.write(subject)
        asked = headless.a_pass(self.plugin, self.top / "asked", "trial", "m", 1, wanted="0[34]-*", command=self.fake(last="Shall I?"))
        self.assertEqual([(found["passed"], found["failed"], found["subject"], found["failed_subject"]) for case in asked["cases"] for found in case["arms"]["with"]],
                         [(False, ["asks-nothing"], ["the-drawing-is-written"], [])] * 2)
        self.assertEqual(tally.stated("trial", asked, tally.subjects(asked, self.plugin)),
                         ["trial by subject checks: 2 of 2 cases hold", "  questions-03-x: 1 of 1", "  questions-04-y: 1 of 1",
                          "  guards that failed, counted in no case:", "    asks-nothing: questions-03-x run 0, questions-04-y run 0"])
        undrawn = headless.a_pass(self.plugin, self.top / "undrawn", "trial", "m", 1, wanted="03-*", command=self.fake(draws=False))
        self.assertEqual(undrawn["cases"][0]["arms"]["with"][0]["failed_subject"], ["the-drawing-is-written"])
        self.assertEqual(tally.stated("trial", undrawn, tally.subjects(undrawn))[:2],     # the folder the result names is still there
                         ["trial by subject checks: 0 of 1 cases hold", "  questions-03-x: 0 of 1; run 0: the-drawing-is-written"])

    def test_the_runs_were_side_by_side(self):
        result, _out = self.passed(runs=2, jobs=6, fake={"sleeps": 2})
        self.assertLess(result["durationSeconds"], 9)       # six runs of two seconds each, one after another, are twelve

    def test_the_kept_records_are_graded_again_by_the_regrader_from_the_files_each_run_left(self):
        result, out = self.passed(fake={"draws": False, "last": "Shall I?"})
        self.assertEqual(tally.tally(result)[1:3], (0, 0))
        again = regrade.regrade(self.plugin, out / "traces", "trial")
        # `regrade` reads every case of the plugin, the one built to run headless among them (it read the tool's room alone, and a
        # case built under `headless/` could not be graded again); what it says of each is what the run was given.
        self.assertEqual(again, {name: [["the-drawing-is-written", "asks-nothing"]] for name in ("questions-03-x", "questions-04-y", "questions-09-z")})
        # The shell wrote the drawing in this one, and no Write call shows it: without the files left it would be failed for a file that is there.
        result, out = self.passed(wanted="03-*")
        self.assertEqual(regrade.regrade(self.plugin, out / "traces", "trial"), {"questions-03-x": [[]]})
        (out / "traces/trial-questions-03-x-0.files.json").unlink()
        self.assertEqual(regrade.regrade(self.plugin, out / "traces", "trial"), {"questions-03-x": [["the-drawing-is-written", "starts-with-its-document"]]})

    def test_only_the_cases_asked_for_are_run_and_none_matching_is_refused(self):
        result, _out = self.passed(wanted="0[34]-*")
        self.assertEqual([case["name"] for case in result["cases"]], ["questions-03-x", "questions-04-y"])
        with self.assertRaises(SystemExit):
            headless.a_pass(self.plugin, self.top / "none", "trial", "m", 1, wanted="77-*", command=self.fake())

    def test_past_the_ceiling_no_new_run_is_started_and_the_result_says_it_is_partial(self):
        result, _out = self.passed(runs=2, jobs=1, ceiling=0.6)
        made = [len(case["arms"]["with"]) for case in result["cases"]]
        self.assertEqual((sum(made), result["partial"], result["costUsd"]), (3, True, 0.75))

    def test_a_run_whose_scaffold_fails_is_one_failed_run_and_the_others_are_made(self):
        self.lay("03-x")
        self.lay("04-y")
        (self.plugin / "evals/04-y/scaffold.sh").write_text("exit 3\n")
        result = headless.a_pass(self.plugin, self.top / "passed", "trial", "m", 1, command=self.fake())
        runs, passed, _held, _cost, failures = tally.tally(result)
        self.assertEqual((runs, passed), (2, 1))
        self.assertEqual(failures[0][0], "questions-04-y")
        self.assertIn("the run itself: the case's scaffold failed", failures[0][2][0])


if __name__ == "__main__":
    unittest.main()
