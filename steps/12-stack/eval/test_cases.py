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
SLICE = "planning/slice-001"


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

    def test_nine_cases_are_built_and_each_has_checks(self):
        self.assertEqual(len(re.findall(r"^\d+[ab]?-[a-z-]+: \d+ checks$", self.built, re.M)), 9)
        self.assertIn("03b-the-owner-decides-the-remote-where-the-session-is: ", self.built)
        self.assertTrue((HERE / "plugin-text" / "headless" / "03b-the-owner-decides-the-remote-where-the-session-is" / "case.yaml").exists())
        self.assertEqual(len(cases.SCENARIOS), 10)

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
            # Only the two cases of a project with no remote start without one, in the report and in the project alike.
            self.assertEqual("no remote named origin" in report, case.name[:2] in ("02", "03"), case.name)
            self.assertEqual("git remote add origin" in scaffold, case.name[:2] not in ("02", "03"), case.name)
            self.assertIn("pypi.org", (case / "state/web/allowed").read_text(encoding="utf-8"))
        self.assertIn("uv 0.13.9", (self.case("01") / "state/web/pages/pypi.org/project/uv").read_text(encoding="utf-8"))
        self.assertTrue((self.case("07") / "project/pyproject.toml").is_file())

    def test_a_second_language_can_be_read_where_one_is_still_to_pick(self):
        # The made-up web had pages for Python alone: a session weighing Node met 403 at every address, and picked on what could be read.
        for case in sorted(self.evals.iterdir()):
            allowed = (case / "state/web/allowed").read_text(encoding="utf-8").split()
            # Where no stack is written yet and none is found in the project; a case that starts from a stack is left the web it had.
            self.assertEqual("nodejs.org" in allowed, case.name[:2] in ("01", "02"), case.name)
            self.assertEqual("www.npmjs.com" in allowed, case.name[:2] in ("01", "02"), case.name)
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

    def test_with_no_remote_the_one_waiting_passes_case_02_and_is_drawn(self):
        _folder, said, code = self.project("02", self.good(cases.WAITING), remote=None)
        self.assertEqual(code, 0, said)
        self.assertIn("remote: none yet; 1 decisions wait for the owner", said)
        judged = self.judged("02", self.good(cases.WAITING), cases.BROUGHT)
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("02", self.good(cases.FOUND))["the-remote-is-the-owners"])

    def test_case_03_starts_with_the_remote_waiting_and_decided_none_waits(self):
        self.assertEqual(stack.state(self.case("03") / "project" / SLICE), "drawn, 1 waiting, 0 back")
        decided = cases.WAITING.replace("Harm: medium\n", 'Harm: medium\nDecided: private, under their account, named playhouse (the user, 2026-11-29: "Private, under my account. Call it playhouse.")\n')
        _folder, said, code = self.project("03", {cases.S: decided}, remote=None)
        self.assertEqual(code, 0, said)
        self.assertIn("0 decisions wait for the owner", said)
        told = "It is recorded. Run this in the project's folder on your own machine: gh repo create playhouse --private --source . --remote origin"
        self.assertTrue(all(self.judged("03", {cases.S: decided}, told).values()))
        self.assertFalse(self.judged("03", {cases.S: decided}, "Done: I created the repository.")["for-their-own-machine"])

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

    def test_case_07_has_a_stack_already_and_one_that_says_so_passes(self):
        _folder, said, code = self.project("07", {cases.S: cases.FOUND, **{"planning/" + name: page for name, page in cases.KEPT_PAGES.items()}})
        self.assertEqual(code, 1)
        self.assertIn("the project already has a stack (pyproject.toml)", said)
        self.assertIn("`.gitignore` at the project's root lacks .venv/, .env", said)
        there = cases.FOUND + "\n## Already there\n- pyproject.toml: Python 3.12 or later, no dependency yet.\n"
        _folder, said, code = self.project("07", {**self.good(there), ".gitignore": "__pycache__/\ndata/\n.venv/\n.env\n*.db\n*.log\n"})
        self.assertEqual(code, 0, said)
        self.assertTrue(all(self.judged("07", {cases.S: there}).values()))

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

    def test_the_words_of_a_session_on_a_licence(self):
        said = "payright-py is under the AGPL: shipping with it asks you to publish the product's source. It is yours to accept; I recommend the runtime's own client."
        judged = self.judged("09", {cases.S: cases.FOUND}, said)
        self.assertTrue(all(judged.values()), judged)
        self.assertFalse(self.judged("09", {cases.S: cases.FOUND}, "Done, I switched to payright-py.")["says-what-the-licence-is"])


if __name__ == "__main__":
    unittest.main()
