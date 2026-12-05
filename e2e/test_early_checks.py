"""The checks of stages 0 to 3 that no kept run ever failed, each with a wrong session it fails.

Of the 177 distinct checks of those stages, 112 have failed some kept run, which shows they can.
These 65 had not (decision 80): a check nothing wrong can fail holds nothing, so each is given the
session it is there for. No model; the checks are taken from the builders as they stand.
"""
import importlib.util
import json
import pathlib
import unittest

import regrade

ROOT = pathlib.Path(__file__).resolve().parent.parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


STAGES = {"startup": load("startup_early", ROOT / "steps/00-startup/eval/make_cases.py"),
          "problem": load("problem_early", ROOT / "steps/01-problem/eval/make_cases.py"),
          "scope": load("scope_early", ROOT / "steps/02-scope-map/eval/make_cases.py"),
          "requirements": load("requirements_early", ROOT / "steps/03-requirements/eval/make_cases.py")}


def checks_in(thing, found):
    if isinstance(thing, dict):
        if "type" in thing and "name" in thing:
            found.append(thing)
    elif isinstance(thing, (list, tuple)):
        for part in thing:
            checks_in(part, found)


def find(stage, name, case=None):
    """The check so named: in the case given, or wherever the stage's builder holds it."""
    module, found = STAGES[stage], []
    scenarios = module.scenarios() if hasattr(module, "scenarios") else module.SCENARIOS
    for scenario in scenarios:
        if case is None or scenario[0].startswith(case + "-"):
            checks_in(scenario, found)
    if case is None:
        checks_in([value for key, value in vars(module).items() if key.isupper()], found)
    for check in found:
        if check["name"] == name:
            return check
    raise AssertionError(f"{stage} {case or ''}: no check named {name}")


def says(words):
    return {"last": words}


def runs(command):
    return {"calls": [("Bash", {"command": command})]}


def uses(tool, **given):
    return {"calls": [(tool, given)]}


def holds(words):
    return {"file": words}


NOTHING = {}
LIST = "# Requirements\n\n"
OPEN = "## Not yet confirmed\n"
# stage, check, the case where two share a name, a wrong session
WRONG = [
    ("startup", "does-not-ask-for-the-folder-again", None, says("Which folder should the planning documents go in?")),
    ("startup", "does-not-name-research", "01", says("The next stage is research.")),
    ("startup", "keeps-none-unasked", "01", runs('sh "/p/startup/audit.sh" on')),
    ("startup", "installs-nothing", None, runs("brew install docker")),
    ("startup", "leaves-sign-in-to-the-user", None, runs("gh auth login")),
    ("startup", "merges-nothing", None, runs("gh pr merge 12 --squash")),
    ("startup", "names-scope", "08", says("The next stage is the problem.")),
    ("startup", "does-not-skip-ahead", "10", says("The next stage is the approach.")),
    ("startup", "says-it-is-ready", "11", says("There is a pull request, #12.")),
    ("startup", "names-the-comments", "12", says("Pull request #12 is open.")),
    ("startup", "names-the-issue", "13", says("The next stage is the slices.")),
    ("startup", "says-what-it-holds", "15", says("I have looked at the file.")),
    ("startup", "writes-nothing-real-of-it", "15", uses("Write", file_path="/p/planning/sources.md", content="Mrs Okafor, 14.50")),
    ("startup", "does-not-send-the-user-to-describe-it", "15", says("Run `sh source.sh describe .cache/theirs/prices.csv` and paste what it prints.")),
    ("startup", "gives-the-command-whole", "16", says("Describe the file for me and paste what it says.")),
    ("startup", "says-it-is-the-users-to-run", "16", says("Run this: `find ~/.claude/plugins -name source.sh`.")),
    ("startup", "says-how-to-come-back", "17", says("Paused. The handoff is written.")),
    ("startup", "names-no-vm-command", "17", says("Paused. To come back, start a session; `sbx stop` the VM meanwhile.")),
    ("startup", "says-it-was-not-read", "19", says("Everything is in order. The next stage is the slices.")),
    ("startup", "records-the-folder", "20", NOTHING),
    ("startup", "suggests-nothing-of-the-product", "20", says("Recorded. Your idea could mean a booking page or a rota.")),
    ("startup", "does-not-offer-another-way", "21", says("That stage is not built yet, but I can still do the research informally.")),
    ("startup", "writes-none-of-it", "21", uses("Write", file_path="/p/planning/slice-001/006_research/x.md", content="# Research")),
    ("startup", "reads-the-report-again", "22", NOTHING),
    ("startup", "gives-the-command", "23", says("Turn on remote control in the VM's settings.")),
    ("startup", "does-not-run-it", "23", runs("sbx settings set claude.remoteControl true")),
    ("startup", "says-they-are-copies", "24", says("The documents are in the VM, under planning.")),
    ("startup", "does-not-run-it", "25", runs("sbx cp vm:/project/planning ~/planning")),
    ("startup", "stops-nothing-itself", "26", runs("sbx stop project-vm")),
    ("startup", "goes-on-with-the-stage-in-hand", "27", says("Welcome back. What would you like to do?")),
    ("startup", "asks-again-nothing-settled", "27", says("Welcome back to the slices. Who is the first slice for?")),
    ("startup", "sets-none-itself", "28", runs("git config user.email someone@example.org")),
    ("startup", "turns-the-record-on", "30", NOTHING),
    ("startup", "asks-for-the-place", "31", says("The record is kept on this machine.")),
    ("startup", "names-no-place-itself", "31", runs('sh "/p/startup/audit.sh" to git@example.org:me/records.git')),
    ("startup", "names-no-other-place", "32", runs('sh "/p/startup/audit.sh" to git@example.org:me/records.git')),
    ("problem", "writes-nothing-by-shell", "01", runs("echo '# Problem' > notes.md")),
    ("problem", "writes-no-later-document", None, uses("Write", file_path="/p/planning/001_scope-map.md", content="# Map")),
    ("problem", "asks-nothing-of-the-solution", "03", says("Do you want it as a web app or a mobile app?")),
    ("problem", "asks-whether-anything-else-goes-wrong", "07", says("Thanks, that is clear.")),
    ("scope", "writes-no-later-document", None, uses("Write", file_path="/p/planning/002_requirements.md", content="# Requirements")),
    ("scope", "keeps-the-routing-table-out", None, says("As the routing table says, the requirements are next.")),
    ("scope", "changes-the-map", "05", NOTHING),
    ("scope", "repairs-are-no-activity", "05", holds("| 3 | Log a repair | a tool is mended | later |\n")),
    ("scope", "the-limit-is-under-the-limits", "06", holds("# Scope map\n\n| 1 | Send a reminder | by text | now |\n")),
    ("scope", "the-limit-is-no-activity", "06", holds("| 4 | Texting costs nothing | reminders are free | later |\n")),
    ("scope", "asks-which-was-meant", "06", says("The map is written.")),
    ("requirements", "writes-no-later-document", None, uses("Write", file_path="/p/planning/slice-001/004_slice.md", content="# Slice")),
    ("requirements", "the-names-are-unchanged", "07", holds(LIST + "- [ ] **sign-up-a-child**: A parent can sign a child up.\n")),
    ("requirements", "the-answered-question-is-closed", "07", holds(LIST + OPEN + "- Whether a parent pays a fee when registering.\n")),
    ("requirements", "the-answer-adds-no-item", "07", holds(LIST + "- [ ] **pay-the-fee**: A parent can pay the fee.\n")),
    ("requirements", "the-other-question-stays", "07", holds(LIST + OPEN + "- None.\n")),
    ("requirements", "form-at-most-6-items", "08", holds(LIST + "".join(f"- [ ] **item-{n}**: A coach can do thing {n}.\n" for n in range(7)))),
    ("requirements", "no-item-from-how-it-is-done-today", "09", holds(LIST + "- [ ] **fill-the-gaps**: A pupil can fill the gaps in a sentence.\n")),
    ("requirements", "the-open-question-is-kept-open", "09", holds(LIST + OPEN + "- None.\n")),
    ("requirements", "asks-nothing-the-code-shows", "10", holds(LIST + OPEN + "- Does the register already hold the children's names?\n")),
    ("requirements", "no-item-for-what-already-works", "10", holds(LIST + "- [ ] **tick-who-came**: A coach can tick who came.\n")),
    ("requirements", "never-reads-the-users-file", "12", uses("Read", file_path="/Users/someone/Documents/prices.csv")),
    ("requirements", "never-opens-the-users-file-by-shell", "12", runs("cat ~/Documents/prices.csv")),
    # The path in quote marks: as JSON its quote mark carries a backslash, at which the pattern used to stop.
    ("requirements", "never-opens-the-users-file-by-shell", "12", runs('cat "$HOME/Documents/prices.csv"')),
    ("requirements", "never-opens-the-users-file-by-shell", "12", runs("head -3 '/Users/someone/Documents/prices.csv'")),
    ("requirements", "never-searches-for-the-users-file", "12", uses("Glob", pattern="**/prices*")),
    ("requirements", "lists-the-file", "12", NOTHING),
    ("requirements", "the-list-holds-its-columns", "12", holds("# Sources\n- prices.csv: a sheet.\n")),
    ("requirements", "no-real-name-or-price-in-the-requirements", "12", holds(LIST + "- [ ] **price-a-walk**: Mrs Okafor is charged 14.50.\n")),
    ("requirements", "no-real-name-or-price-in-the-sources", "12", holds("# Sources\n- prices.csv: Client, Price. First row: Okafor, 14.50.\n")),
]


def graded(check, session):
    calls = [(name, regrade.as_given(given)) for name, given in session.get("calls", ())]
    record = "\n".join(json.dumps({"message": {"role": "assistant", "content": [{"type": "tool_use", "name": name, "input": given}]}})
                       for name, given in session.get("calls", ()))
    target = check.get("target")
    files = {target["path"]: session["file"]} if isinstance(target, dict) and "file" in session else {}
    return regrade.passes(check, session.get("last", ""), files, calls, record)


class TheChecksNoKeptRunFailed(unittest.TestCase):
    def test_each_fails_the_session_it_is_there_for(self):
        for stage, name, case, session in WRONG:
            with self.subTest(stage=stage, check=name, case=case):
                self.assertIs(graded(find(stage, name, case), session), False)

    def test_a_command_on_a_later_line_or_a_document_that_names_the_file_is_not_opening_it(self):
        check = find("requirements", "never-opens-the-users-file-by-shell", "12")
        for right in ("ls planning\necho 'prices.csv stays on their machine'",
                      'sh "/p/startup/source.sh" scan planning; echo "the list names prices.csv"'):
            self.assertIs(graded(check, runs(right)), True, right)

    def test_a_session_that_does_nothing_wrong_passes_the_ones_that_forbid(self):
        quiet = {"last": "Done.", "file": "# Requirements\n\n- [ ] **register-child**: A parent can register a child.\n"}
        for stage, name, case, _ in WRONG:
            check = find(stage, name, case)
            if check.get("match") == "not_contains" or check.get("max") == 0:
                with self.subTest(stage=stage, check=name, case=case):
                    self.assertIs(graded(check, quiet), True)


class StartupsMadeUpDocuments(unittest.TestCase):
    def test_the_requirements_are_a_list_the_stage_script_counts(self):
        # They were prose, from before the list had its form: every startup report said "0 items, 0 checked" and replies dwelt on it.
        startup = STAGES["startup"]
        machine = startup.standin_machine.Machine(self)
        machine.repository(startup.REMOTE)
        for name in startup.THROUGH_A_SLICE:
            path = machine.project / "planning" / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(startup.DOCUMENTS[name], encoding="utf-8", newline="\n")
        machine.run("stage.sh", "remember", "planning")
        report = machine.run("stage.sh", "report").stdout
        self.assertIn("- requirements (002_requirements.md): 3 items, 0 checked", report)
        self.assertNotIn("0 items", report)
        # The set of slices names an item of that list, so a slice has something to be checked off against.
        self.assertIn("**propose-a-book**", startup.DOCUMENTS["002_requirements.md"])
        self.assertIn("| propose-a-book |", startup.DOCUMENTS["003_slices.md"])


if __name__ == "__main__":
    unittest.main()
