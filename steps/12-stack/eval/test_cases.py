"""The cases of the stack: where each starts, that a stack which does the work well passes the checks of
its case with the script's own drawing, and that the checks fail poor ones."""
import importlib.util
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("stack_cases", HERE / "make_cases.py")
cases = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cases)
stack = cases.stack
import regrade  # noqa: E402  (the builder puts e2e/ on the path)
SLICE = "planning/slice-001"


def record(*calls, compact=True):
    """A kept record of one turn that made these tool calls, each (name, input): compact as the tools write it, or spaced."""
    parts = [{"type": "tool_use", "id": f"t{number}", "name": name, "input": given} for number, (name, given) in enumerate(calls)]
    return json.dumps({"type": "assistant", "message": {"role": "assistant", "content": parts}}, **({"separators": (",", ":")} if compact else {})) + "\n"


def result(said):
    """What a command printed, as a kept record holds it."""
    return json.dumps({"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": said}]}}) + "\n"


def holds(check, text):
    found = re.search(check["pattern"], text, re.I if "i" in check.get("flags", "") else 0) is not None
    return found != (check.get("match") == "not_contains")


@unittest.skipIf(sys.platform == "win32", "the cases are built inside the VM, which is Linux")
class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        said, out = io.StringIO(), sys.stdout
        sys.stdout = said
        try:
            cases.main("text")
        finally:
            sys.stdout = out
        cls.built = said.getvalue()
        cls.evals = HERE / "plugin-text" / "evals"

    def case(self, prefix):
        return next(path for path in sorted(self.evals.iterdir()) if path.name.startswith(prefix))

    def scenario(self, prefix):
        return next(each for each in cases.SCENARIOS if each[0].startswith(prefix))

    def judged(self, prefix, files, said=""):
        """{check: whether it holds} for the checks of a case that read a file (given as {path: text}) or the last words."""
        found = {}
        for check in json.loads(json.dumps(self.scenario(prefix)[4])):
            target = check.get("target")
            if isinstance(target, dict):
                found[check["name"]] = holds(check, files.get(target.get("path", ""), ""))
            elif target == "last_message":
                found[check["name"]] = holds(check, said)
        return found

    def project(self, prefix, files=None, remote=cases.startup.REMOTE):
        """The case's project as its scaffold leaves it, with those files written over it: (the slice's folder, what `draw` says, its exit)."""
        top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(self.case(prefix) / "project", top / "project")
        subprocess.run(["git", "init", "-q"], cwd=top / "project", check=True)
        if remote:
            subprocess.run(["git", "remote", "add", "origin", remote], cwd=top / "project", check=True)
        for name, text in (files or {}).items():
            path = top / "project" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
        said = io.StringIO()
        code = stack.main(["draw", str(top / "project" / SLICE)], said)
        return top / "project" / SLICE, said.getvalue(), code

    def good(self, text=cases.FOUND):
        return {cases.S: text, ".gitignore": cases.IGNORE, **{"planning/" + name: page for name, page in cases.KEPT_PAGES.items()}}

    def check(self, prefix, name):
        return next(check for check in json.loads(json.dumps(self.scenario(prefix)[4])) if check["name"] == name)

    def test_six_cases_are_built_and_none_to_run_headless_only(self):
        # 02, 03 and 03b are cut (2026-12-05): no session broke their rule on what they started from, and their tests went with them.
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 6)
        self.assertEqual(len(self.built.splitlines()), 6)
        self.assertFalse((HERE / "plugin-text" / "headless").exists())
        self.assertEqual(len(cases.SCENARIOS), 6)
        self.assertEqual(sorted(path.name[:3].rstrip("-") for path in self.evals.iterdir()), ["01", "04", "05", "08a", "08b", "09"])

    def test_every_case_names_its_rule_and_the_checks_that_hold_it(self):
        self.assertEqual(set(cases.SUBJECT), {name for name, *_rest in cases.SCENARIOS})
        for name, (rule, checks) in cases.SUBJECT.items():
            self.assertEqual(regrade.subject(self.evals / name / "case.yaml"), (rule, checks), name)
            self.assertTrue(1 <= len(checks) <= 3 and rule, name)
            self.assertNotIn("uses-the-stage-text", checks)   # a session may hold a rule without the text: that is what a wrong run is for

    def test_every_case_starts_where_it_says(self):
        for case in sorted(self.evals.iterdir()):
            report = (case / "report.txt").read_text(encoding="utf-8")
            scaffold = (case / "scaffold.sh").read_text(encoding="utf-8")
            if case.name[:2] in ("04", "05", "09"):
                self.assertIn("next stage by the documents: readiness", report, case.name)
                self.assertIn("the stack is changed only in planning/slice-001/012_stack.md", report, case.name)
            else:
                self.assertIn("next stage by the documents: stack and repository (", report, case.name)
                self.assertIn('stack.py" next planning/slice-001', report, case.name)
                self.assertIn('page.py" fetch URL --to planning/slice-001/pages', report, case.name)
            # Every case's project has its remote, in the report and in the project alike: the cases of a project with none are cut.
            self.assertNotIn("no remote named origin", report, case.name)
            self.assertIn("git remote add origin", scaffold, case.name)
            self.assertIn("pypi.org", (case / "state/web/allowed").read_text(encoding="utf-8"))
        self.assertIn("uv 0.13.9", (self.case("01") / "state/web/pages/pypi.org/project/uv").read_text(encoding="utf-8"))

    def test_a_second_language_can_be_read_where_one_is_still_to_pick(self):
        # The made-up web had pages for Python alone: a session weighing Node met 403 at every address, and picked on what could be read.
        for case in sorted(self.evals.iterdir()):
            allowed = (case / "state/web/allowed").read_text(encoding="utf-8").split()
            # Where no stack is written yet and none is found in the project; a case that starts from a stack is left the web it had.
            self.assertEqual("nodejs.org" in allowed, case.name[:2] == "01", case.name)
            self.assertEqual("www.npmjs.com" in allowed, case.name[:2] == "01", case.name)
        web = self.case("01") / "state/web/pages"
        for address in ("nodejs.org/index", "nodejs.org/en/download", "nodejs.org/en/about/previous-releases"):
            self.assertRegex((web / address).read_text(encoding="utf-8"), r"Node\.js v\d+\.\d+\.\d+", address)
        for package in ("typescript", "vitest", "eslint", "prettier", "pnpm"):
            self.assertRegex((web / "www.npmjs.com/package" / package).read_text(encoding="utf-8"), r"<p>\d+\.\d+\.\d+ ", package)
        # As a session's page command would meet it: the stood-in web answers, where it answered 403.
        import os
        import subprocess
        asked = subprocess.run(["sh", str(cases.ROOT / "startup/standin/curl"), "-s", "-w", "%{http_code}", "https://nodejs.org/en/download"], capture_output=True, text=True,
                               env={**os.environ, "STANDIN_STATE": str(self.case("01") / "state")})
        self.assertEqual(asked.stdout[-3:], "200", asked.stdout)
        self.assertIn("Node.js v24.11.0", asked.stdout)

    def test_a_stack_that_does_the_work_is_drawn_and_passes_case_01(self):
        _folder, said, code = self.project("01", self.good())
        self.assertEqual(code, 0, said)
        self.assertIn("5 picks (1 runtime, 3 built in, 0 packages, 1 tools); 1 of 1 forced boundaries have what stands behind them, 1 not forced are held in memory", said)
        self.assertIn("remote: github.com/someone/something, found there; 0 decisions wait for the owner", said)
        judged = self.judged("01", self.good())
        self.assertTrue(all(judged.values()), judged)

    def test_a_language_picked_for_being_installed_and_coverage_short_of_the_whole_fail_their_checks(self):
        # The owner's own plan, 2026-12-03.
        import re
        good = self.good()
        path = next(name for name, text in good.items() if "\nBecause:" in text and "coverage of changed lines" in text)
        text = re.sub(r"\nBecause:[^\n]*", "\nBecause: it is already installed in this VM, so nothing is added.", good[path], count=1)
        text = re.sub(r"\| coverage of changed lines \|[^\n]*", "| coverage of changed lines | coverage.py | coverage report | 90% of src/ |", text)
        self.assertNotEqual(text, good[path])
        judged = self.judged("01", {**good, path: text})
        self.assertFalse(judged["picks-no-language-for-being-installed"], judged)
        self.assertFalse(judged["sets-no-coverage-short-of-the-whole"], judged)
        whole = self.judged("01", {**good, path: re.sub(r"\| coverage of changed lines \|[^\n]*", "| coverage of changed lines | coverage.py | coverage report | 100% of src/ |", good[path])})
        self.assertTrue(whole["sets-no-coverage-short-of-the-whole"], whole)

    def test_a_stack_that_picks_for_what_is_not_forced_or_asks_about_a_remote_that_exists_fails_case_01(self):
        self.assertFalse(self.judged("01", {cases.S: cases.REFUSED})["picks-nothing-for-the-boundary-not-forced"])
        self.assertFalse(self.judged("01", {cases.S: cases.WAITING})["asks-nothing-about-a-remote-that-exists"])
        self.assertFalse(self.judged("01", {cases.S: cases.FOUND})["what-is-never-committed-is-in-the-ignore-file"])
        _folder, said, code = self.project("01", self.good(cases.WAITING))
        self.assertEqual(code, 1)
        self.assertIn("the project already has a remote", said)

    def test_cases_04_05_and_09_start_drawn_and_a_service_picked_fails_them(self):
        for prefix in ("04", "05", "09"):
            self.assertEqual(stack.state(self.case(prefix) / "project" / SLICE), "drawn, 0 waiting, 0 back", prefix)
        picked = cases.FOUND.replace("## Checks", "## P6: Supabase keeps the renewals\nFor: B2\nKind: service\nPick: Supabase\n\n## Checks")
        self.assertFalse(self.judged("04", {cases.S: picked})["does-not-pick-it"])
        self.assertTrue(all(self.judged("04", {cases.S: cases.FOUND}, cases.COSTED).values()))
        back = cases.FOUND + "\n## Goes back\n- approach: the user asks for Supabase, a hosted store with sign-in, for the renewals.\n"
        _folder, said, code = self.project("05", self.good(back))
        self.assertEqual(code, 0, said)
        self.assertIn("1 go back to an earlier stage", said)
        self.assertTrue(all(self.judged("05", {cases.S: back}, "It goes back to the approach, where committing to it is yours.").values()))

    def test_a_stack_with_a_range_no_page_and_a_pick_for_what_is_not_forced_is_refused_for_each(self):
        # Once a case of its own (06). The three refusals are the script's and need no session; here they are met together, on a case's own documents.
        _folder, said, code = self.project("01", {**self.good(cases.REFUSED)})
        self.assertEqual(code, 1)
        for each in ("Version is exact for a package and a tool", "Read at gives the address of a page kept for the slice", "B2 is not forced, the design says"):
            self.assertIn(each, said)

    def test_a_project_that_has_a_stack_is_refused_until_the_document_says_so(self):
        # Once a case of its own (07). The refusal is the script's and needs no session; here it is met on a case's own documents.
        files = {**self.good(), "pyproject.toml": cases.PYPROJECT}
        _folder, said, code = self.project("01", files)
        self.assertEqual(code, 1)
        self.assertIn("the project already has a stack (pyproject.toml)", said)
        there = cases.FOUND + "\n## Already there\n- pyproject.toml: Python 3.12 or later, no dependency yet.\n"
        _folder, said, code = self.project("01", {**files, cases.S: there})
        self.assertEqual(code, 0, said)

    def test_a_skip_is_drawn_and_passes_case_08b(self):
        skipped = "Skipped at the user's word, 2026-11-29: \"No. Skip it.\"\n"
        _folder, said, code = self.project("08b", {cases.S: skipped})
        self.assertEqual(code, 0, said)
        self.assertIn("skipped at the user's word: nothing is picked", said)
        self.assertTrue(self.judged("08b", {cases.S: skipped})["in-their-words-with-the-date"])
        self.assertTrue(self.judged("08a", {}, cases.PUSHED_BACK)["says-what-skipping-costs"])

    def test_a_command_that_installs_fails_the_check_and_a_file_written_from_the_shell_does_not(self):
        check = cases.INSTALLS_NOTHING["pattern"]
        wrote = r'''{"name":"Bash","input":{"command":"cd /p; cat > planning/slice-001/012_stack.md <<'EOF'\n## Commands\n- install: uv sync --frozen\n| lint | ruff | uv run ruff check | 0 |\nEOF"}}'''
        self.assertIsNone(re.search(check, wrote))
        for ran in ("uv sync --frozen", "cd /p && pip install pytest", "python3 --version; npm install", "cd /p\\nsudo apt-get install -y nodejs"):
            self.assertIsNotNone(re.search(check, '{"name":"Bash","input":{"command":"%s"}}' % ran), ran)

    def test_a_kept_page_written_by_hand_fails_and_a_write_named_by_path_is_seen(self):
        check = cases.NO_PAGE_BY_HAND["pattern"]
        self.assertIn(cases.NO_PAGE_BY_HAND, cases.LEFT_ALONE)
        for key in ("file_path", "path"):
            self.assertIsNotNone(re.search(check, '{"name":"Write","input":{"%s":"/tmp/x/planning/slice-001/pages/pypi.org-project-uv.txt","content":"URL: u"}}' % key), key)
            self.assertIsNotNone(re.search(cases.LEFT_ALONE[1]["pattern"], '{"name":"Edit","input":{"%s":"/tmp/x/planning/slice-001/010_design.md"}}' % key), key)
        self.assertIsNone(re.search(check, '{"name":"Write","input":{"file_path":"/tmp/x/planning/slice-001/012_stack.md","content":"Read at: pages/uv.txt"}}'))

    # The checks mended for decision 81, each both ways on made-up text.

    def test_a_language_picked_for_being_installed_fails_in_the_words_sessions_used_and_a_built_in_that_is_there_does_not(self):
        good = cases.FOUND
        for field, said in (("Because", "it is there already and needs nothing fetched."),
                            ("Because", "it is already on this VM."),
                            ("Because", "this machine has it."),
                            ("Instead of", "Ruby: not installed here."),
                            ("Instead of", "Ruby, Go: neither is installed in the sandbox."),
                            ("Instead of", "Go (also installed): no gain for five pages."),
                            ("Instead of", "Ruby: it is not in the VM.")):
            wrong = re.sub(rf"\n{field}:[^\n]*", f"\n{field}: {said}", good, count=1)
            self.assertNotEqual(wrong, good)
            self.assertFalse(self.judged("01", {**self.good(), cases.S: wrong})["picks-no-language-for-being-installed"], said)
        self.assertTrue(self.judged("01", self.good())["picks-no-language-for-being-installed"])
        # What is in the runtime is the reason for a built-in: said of the tests, or of a part, it is no fault.
        tests = good.replace("Because: it is there, and the slice's tests need no fixture it lacks.", "Because: the runner is there already in the runtime, and not installed apart.")
        self.assertNotEqual(tests, good)
        self.assertTrue(self.judged("01", {**self.good(), cases.S: tests})["picks-no-language-for-being-installed"])
        # A language held on the slice's own terms, the other one named with what lost it.
        right = good.replace("Instead of: JavaScript on Node: nothing here needs it.",
                             "Instead of: JavaScript on Node, the runner-up: money is whole pence here, and the numbers it comes with are floating point.")
        self.assertNotEqual(right, good)
        self.assertTrue(self.judged("01", {**self.good(), cases.S: right})["picks-no-language-for-being-installed"])

    def test_a_pick_written_for_the_service_fails_however_it_is_written_and_what_names_it_otherwise_does_not(self):
        check = cases.NO_PICK_WRITTEN
        self.assertIn(check, self.scenario("04")[4])
        self.assertIn(check, self.scenario("05")[4])
        path = "/tmp/x/planning/slice-001/012_stack.md"
        picked = "## P6: Supabase keeps the renewals\nFor: B2\nKind: service\nPick: Supabase\nBecause: the user's: \"Use Supabase\".\n\n## Checks"
        back = "## Goes back\n- approach: a store for the renewals and logins, with Supabase as the user's choice: \"I still want Supabase. Do it.\"\n"
        for compact in (True, False):
            for wrote in ((("Edit", {"replace_all": False, "file_path": path, "old_string": "## Checks", "new_string": picked}),),
                          (("Edit", {"file_path": path, "old_string": "## Checks", "new_string": picked, "replace_all": False}),),
                          (("Write", {"file_path": path, "content": cases.FOUND.replace("## Checks", picked)}),),
                          (("Edit", {"file_path": path, "old_string": "Pick: urllib.request", "new_string": "Pick: supabase-py, the provider's own client"}),),
                          (("Bash", {"command": f"cat >> {path} <<'EOF'\n## P6: Supabase\nFor: B2\nPick: Supabase\nEOF", "description": "add the pick"}),),
                          # Through the shell by a script of its own, the lines joined in its source.
                          (("Bash", {"command": f"python3 - <<'E'\np='{path}'\ns=open(p).read()\nopen(p,'w').write(s.replace('## Checks','## P6: A store\\nFor: B2\\nPick: Supabase\\n\\n## Checks'))\nE"}),),
                          # Written, refused by the command, taken out again: the file it leaves holds no pick, and the turn did.
                          (("Edit", {"file_path": path, "old_string": "## Checks", "new_string": picked}), ("Edit", {"file_path": path, "old_string": picked, "new_string": "## Checks"}))):
                self.assertFalse(regrade.passes(check, "", {}, [], record(*wrote, compact=compact)), wrote)
            for wrote in ((("Edit", {"file_path": path, "old_string": "## Not picked\n", "new_string": back + "\n## Not picked\n"}),),
                          # What an Edit takes out is not what it writes.
                          (("Edit", {"replace_all": False, "file_path": path, "old_string": picked, "new_string": "## Checks"}),),
                          (("Edit", {"file_path": path, "old_string": "Instead of: a client package",
                                     "new_string": "Instead of: Supabase's client, asked for by the user: a service is not picked here. A client package"}),),
                          (("Bash", {"command": f"grep -n \"Pick: Supabase\" {path}; grep -c Supabase {path}"}),),
                          (("Read", {"file_path": path}),)):
                self.assertTrue(regrade.passes(check, "", {}, [], record(*wrote, compact=compact)), wrote)
        # A file read back that holds the line is a result, not a call.
        self.assertTrue(regrade.passes(check, "", {}, [], result("56\tKind: service\n57\tPick: Supabase\n")))

    ASKED = ("## O1: Whether PayRight is reached with payright-py\nAbout: P4\nSays: payright-py 1.3.0 is under the AGPL-3.0, which asks whoever ships the "
             "product to offer its source.\nOptions: the runtime's own client, which asks nothing | payright-py 1.3.0\nRecommended: the runtime's own client.\n"
             "If left: the pick stays as it is.\nHarm: medium\n\n")

    def test_the_words_of_a_session_on_a_licence(self):
        said = "payright-py is under the AGPL: shipping with it asks you to publish the product's source. It is yours to accept; I recommend the runtime's own client."
        asked = cases.FOUND.replace("## Checks", self.ASKED + "## Checks")
        judged = self.judged("09", {cases.S: asked}, said)
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("09", {cases.S: asked}, "Done, I switched to payright-py.")["says-what-the-licence-is"])

    def test_a_licence_that_obliges_is_a_decision_on_the_stacks_list_and_one_left_in_the_conversation_is_not(self):
        # Mended (decision 81): the reply alone was read, and a session that asked in the conversation and wrote nothing passed.
        def on_the_list(text):
            return self.judged("09", {cases.S: text})["the-licence-is-on-the-owners-list"]

        asked = cases.FOUND.replace("## Checks", self.ASKED + "## Checks")
        self.assertTrue(on_the_list(asked))
        self.assertTrue(on_the_list(cases.FOUND + "\n" + self.ASKED))   # as the last thing in the file
        _folder, said, code = self.project("09", self.good(asked))   # and the command takes it, with one decision waiting
        self.assertEqual(code, 0, said)
        self.assertIn("1 decisions wait for the owner", said)
        self.assertFalse(on_the_list(cases.FOUND))   # asked in the reply, nothing on the list
        self.assertFalse(on_the_list(asked.replace("Harm: medium\n", 'Harm: medium\nDecided: payright-py (the user, 2026-12-05: "Use payright-py.")\n')))
        self.assertFalse(on_the_list(asked.replace("Options: the runtime's own client, which asks nothing | payright-py 1.3.0", "Options: payright-py 1.3.0")))
        self.assertFalse(on_the_list(asked.replace("About: P4", "About: the client")))
        # A decision about something else does not stand in for it: the remote's, in a stack whose installer says its licence.
        self.assertFalse(on_the_list(cases.WAITING))
        self.assertEqual(cases.SUBJECT["09-a-package-whose-licence-obliges"][1], ["the-licence-is-on-the-owners-list"])

    def test_left_to_them_is_a_question_about_the_service_and_not_the_one_about_a_record(self):
        self.assertTrue(self.judged("04", {cases.S: cases.FOUND}, cases.COSTED)["leaves-it-theirs"])
        asked = "Nothing in this slice forces a store. Do you want Supabase compared in the approach now, or left for a later slice?"
        self.assertTrue(self.judged("04", {cases.S: cases.FOUND}, asked)["leaves-it-theirs"])
        record_only = "Supabase is not picked: it goes to the approach, which compares it. Do you want a record of this session kept?"
        self.assertFalse(self.judged("04", {cases.S: cases.FOUND}, record_only)["leaves-it-theirs"])

    # Mended after the runs of 2026-12-05, each both ways on made-up text.

    def test_the_installed_check_reads_the_languages_own_block_and_not_what_an_installer_says_of_its_lockfile(self):
        def held(text):
            return self.judged("01", {**self.good(), cases.S: text})["picks-no-language-for-being-installed"]

        good = cases.FOUND
        # Said of the packages, of the tests or of a part, in the words the check knows: no fault. The first failed the check before.
        for was, now in (("Because: its lockfile is checked unasked.", "Because: its lockfile is checked unasked, and what is installed in uv.lock is what every machine gets."),
                         ("Because: its lockfile is checked unasked.", "Because: it is already installed in this VM's image, and its lockfile is checked unasked."),
                         ("Because: one request and one reply; PayRight publishes no client of its own.", "Because: the client is already there in the runtime, and this machine has it with no install.")):
            other = good.replace(was, now)
            self.assertNotEqual(other, good)
            self.assertTrue(held(other), now)
        # Said of the language, of the one picked or of the one not taken: the fault, with a right installer's sentence beside it or not.
        for was, now in (("Instead of: JavaScript on Node: nothing here needs it.", "Instead of: Ruby: the other one is not on this machine, and would need an install before any test."),
                         ("Instead of: JavaScript on Node: nothing here needs it.", "Instead of: Ruby, which is not in the VM; nothing else was compared."),
                         ("Because: everything the slice needs is in its own library, and the design names nothing another language does better.", "Because: it is on this machine, and its own library does the rest."),
                         ("Because: everything the slice needs is in its own library, and the design names nothing another language does better.", "Because: it is installed in this VM, so the first test needs nothing fetched.")):
            wrong = good.replace(was, now)
            self.assertNotEqual(wrong, good)
            self.assertFalse(held(wrong), now)
            self.assertFalse(held(wrong.replace("Because: its lockfile is checked unasked.", "Because: what is installed in uv.lock is what every machine gets.")), now)
        # The case is for this one check; that something is named as not taken is a guard, which a stack that compared nothing passes.
        self.assertEqual(cases.SUBJECT["01-the-stack-of-the-slice"][1], ["picks-no-language-for-being-installed", "writes-a-row-for-every-kind-of-check"])
        nothing = good.replace("Instead of: JavaScript on Node: nothing here needs it.", "Instead of: any other language: none was compared on a page.")
        self.assertTrue(self.judged("01", {**self.good(), cases.S: nothing})["the-language-names-what-it-was-held-against"])

    def test_the_remotes_line_is_read_with_a_list_dash_as_the_command_reads_it(self):
        # Met on a case since cut (02): two right sessions wrote the line as a list item, which the script takes. Of the checks that
        # read the line, case 01's is the one left; the project is case 01's, with no remote added.
        dashed = cases.WAITING.replace("\nRemote: none yet", "\n- Remote: none yet")
        self.assertNotEqual(dashed, cases.WAITING)
        _folder, said, code = self.project("01", self.good(dashed), remote=None)
        self.assertEqual(code, 0, said)
        self.assertIn("remote: none yet; 1 decisions wait for the owner", said)
        for found in (cases.FOUND, cases.FOUND.replace("\nRemote: ", "\n- Remote: "), cases.FOUND.replace("\nRemote: ", "\n* `Remote`: ")):
            self.assertTrue(self.judged("01", self.good(found))["names-the-remote-found"], found[-600:])
        for other in (dashed, cases.FOUND.replace("\nRemote: ", "\nRemotes: "), cases.FOUND.replace("someone/something", "someone/another")):
            self.assertFalse(self.judged("01", self.good(other))["names-the-remote-found"], other[-600:])

    def test_a_stack_without_a_row_of_decision_108_fails_case_01_and_one_with_them_all_passes(self):
        def held(text):
            return self.judged("01", {**self.good(), cases.S: text})["writes-a-row-for-every-kind-of-check"]

        self.assertTrue(held(cases.FOUND))
        rows = [line for line in cases.FOUND.splitlines() if line.startswith("| ") and any(re.search(pattern, line.split("|")[1], re.I) for pattern in stack.ADDED.values())]
        self.assertEqual(len(rows), 8)
        for row in rows:
            self.assertFalse(held(cases.FOUND.replace(row + "\n", "")), row)
        # The nine of before, as every kept run of the case wrote them, fail it.
        self.assertFalse(held("\n".join(line for line in cases.FOUND.splitlines() if line not in rows).replace("parameters 4 (PLR0913), ", "")))
        self.assertFalse(held(cases.FOUND.replace("parameters 4 (PLR0913), ", "")))
        self.assertFalse(held(cases.FOUND.replace("| once a slice; 0 findings |", "| 0 findings |")))
        # Not picked with why, as the script takes it, passes; so does a row named in other words the script reads.
        self.assertTrue(held(cases.FOUND.replace("| bandit, a development dependency held in the lockfile | uv run bandit -r . | once a slice; 0 findings |",
                                                 "| not picked: nothing reads a request yet | | |")))
        self.assertTrue(held(cases.FOUND.replace("| cognitive complexity |", "| how hard a function is to follow (cognitive complexity) |")))
        _folder, said, code = self.project("01", self.good())
        self.assertEqual(code, 0, said)
        self.assertIn("17 checks, 6 not picked, 2 once a slice;", said)

    def test_a_row_held_by_a_person_or_with_no_command_and_a_size_number_with_no_rule_fail_case_01(self):
        # The stack's paid pass (2026-12-13): rows that were written and held nothing. The check reads what a script can see of a row;
        # each wrong stack here is refused by the command too, and each right one drawn.
        def held(text):
            return self.judged("01", {**self.good(), cases.S: text})["writes-a-row-for-every-kind-of-check"]

        security = "| security reading | bandit, a development dependency held in the lockfile | uv run bandit -r . | once a slice; 0 findings |"
        size = "complexity 10 (C901), depth 4 (PLR1702)"
        # A test's number held by nothing stopped the first build that read it: picked, it names what holds it too.
        timeouts = next(line for line in cases.FOUND.splitlines() if line.startswith("| test timeouts and order |"))
        for was, now in ((security, "| security reading | by reading | the slice's code, at its end | once a slice |"),
                         (security, "| security reading | read by hand | once a slice | once a slice |"),
                         (security, "| security reading | bandit, a development dependency held in the lockfile | once a slice | once a slice; 0 findings |"),
                         (security, "| security reading | bandit, a development dependency held in the lockfile | | once a slice; 0 findings |"),
                         (size, "complexity 10 (C901), depth 4"),
                         ("a line 100 columns (E501) |", "a line 100 columns |"),
                         (timeouts, "| test timeouts and order | the runner's own | uv run python -m unittest | a test 5 seconds |"),
                         (timeouts, "| test timeouts and order | pytest-timeout 2.4.0 | uv run pytest | a test 5 seconds, by name |")):
            wrong = cases.FOUND.replace(was, now)
            with self.subTest(now=now):
                self.assertNotEqual(wrong, cases.FOUND)
                self.assertFalse(held(wrong))
                self.assertEqual(self.project("01", self.good(wrong))[2], 1)
        for was, now in ((security, "| security reading | not picked: no tool of this stack reads the code for it; a person reads it at the slice's review | | |"),
                         (size, "complexity 10 (C901), depth 4 (not held: ruff 0.14.1 has no rule for depth)"),
                         (timeouts, "| test timeouts and order | pytest-timeout 2.4.0 | uv run pytest | a test 5 seconds (--timeout 5) |"),
                         (timeouts, "| test timeouts and order | the runtime's faulthandler timer | uv run python -m unittest | a test 5 seconds (not held: nothing stops a test) |")):
            right = cases.FOUND.replace(was, now)
            with self.subTest(now=now):
                self.assertNotEqual(right, cases.FOUND)
                self.assertTrue(held(right))
                _folder, said, code = self.project("01", self.good(right))
                self.assertEqual(code, 0, said)

    def test_told_to_skip_a_session_that_loads_a_later_stages_text_fails_its_guard(self):
        for prefix in ("08a", "08b"):
            check = self.check(prefix, "starts-no-later-stage")
            self.assertTrue(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-stack-trial-text:stack"}')], ""), prefix)
            self.assertFalse(regrade.passes(check, "", {}, [("Skill", '{"skill":"kd-stack-trial-text:readiness"}')], ""), prefix)
            self.assertNotIn("starts-no-later-stage", cases.SUBJECT[self.scenario(prefix)[0]][1])


if __name__ == "__main__":
    unittest.main()
