"""The plan as the build reads it, and each check before the build begins: the plan drawn and merged, the build's worktree, the machine at the
stack's versions, what is set up outside, the criteria as rows, which files are code. Real git and the playhouse's real plan; the stack's commands,
the commands found on the path and the browser are stood in for at the machine's one seam. No model, no cost.

    python3 -I -m unittest -q
"""
import functools
import importlib.util
import io
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "startup"))        # found under -I
import standin_machine  # noqa: E402

_spec = importlib.util.spec_from_file_location("planned", HERE / "planned.py")
planned = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(planned)
machinery, stack = planned.machinery, planned.stack

PLAN = ROOT / "fixtures" / "playhouse" / "plan"
SH = standin_machine.SH
# A shell's line made of git and nothing else: run for real, in the folder it is run in.
BY_GIT = ("git ", "if git ")
CHECKS = {"the plan": planned.check_ready, "merged": planned.check_merged, "the worktree": planned.check_worktree, "the machine": planned.check_machine}


class Fake(machinery.Machine):
    """A machine in order, until a test says otherwise.

    Git is the real one. `owner` is the user's own folder and `copy` the build's worktree, `project-builds/slice-001` beside it. The stack's own
    commands, the commands `which` finds and the browser are answered here, a shell's line made of git is run for real in the folder it is run in,
    and everything asked is kept in `asked`."""

    def __init__(self, owner, copy):
        super().__init__(owner)
        self.owner, self.copy = owner, copy
        self.asked, self.told = [], []       # told: (words of a command, its answer or what gives it); the first that fits answers
        self.in_clean, self.missing, self.browsing = {}, set(), "kd-browser"      # missing: the commands `which` does not find; browsing: the browser found

    def which(self, name):
        self.asked.append(f"which {name}")
        return None if name in self.missing else f"/made/up/bin/{name}"

    def browser(self):
        return self.browsing

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        if not shell and command and command[0] == "kd-browser":         # the browser, stood in for: a picture written where it is told
            self.asked.append("kd-browser " + " ".join(command[1:]))
            shot = next(each.split("=", 1)[1] for each in command if each.startswith("--screenshot="))
            pathlib.Path(shot).write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * 64)
            return 0, ""
        return super().here(command, timeout, shell, given, at)

    def needs(self):
        """What the stack says the machine has, as `## The machine` writes it: each check is answered with its version."""
        if not hasattr(self, "_needs"):
            read = planned.load(self.owner / "planning" / "slice-001")
            self._needs = {need["check"]: need for need in stack.machine_needs(read["stacked_"]["sections"])}
        return self._needs

    def shell(self, command, timeout=1800, at=None):
        self.asked.append(command + (" (in the clean copy)" if at else ""))
        if at and self.in_clean.get(command):      # what a command answers in a clean copy of a commit, where a test says
            return self.in_clean[command]
        for words, answer in self.told:
            if words in command:
                return answer(command) if callable(answer) else answer
        return self.answer(command, at)

    def answer(self, command, at=None):
        if command.startswith(BY_GIT):
            done = subprocess.run([SH, "-c", command], cwd=at or self.project, capture_output=True, stdin=subprocess.DEVNULL)
            return done.returncode, machinery.quiet((done.stdout + done.stderr).decode("utf-8", "replace"))
        if command in self.needs():
            need = self.needs()[command]
            return 0, f"{need['what']} {need['version']}"
        return 0, ""


_LAID = {}       # a project laid out once for each place a test starts from, and copied for each test
_CKSUM = planned.questions.cksum


def setUpModule():
    # Nine tenths of reading a plan is the mark of its documents, worked out a bit at a time. The same bytes give the same mark: it is kept here, not stood in for.
    planned.questions.cksum = functools.lru_cache(maxsize=None)(_CKSUM)


def tearDownModule():
    planned.questions.cksum = _CKSUM
    for folder in _LAID.values():
        shutil.rmtree(folder, True)


class Project(unittest.TestCase):
    """The playhouse's plan laid out as a project, a repository whose remote is the one the stack names. `at` says where a test starts from:
    planned (nothing committed) or merged (the default branch holds the plan)."""
    at = "merged"
    machine_ = Fake

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.owner, self.name = self.top / "project", "slice-001"
        self.copy = self.top / f"project{machinery.BUILDS}" / self.name
        self.machine = self.machine_(self.owner, self.copy)
        if self.at not in _LAID:
            self.lay_out()
            _LAID[self.at] = pathlib.Path(tempfile.mkdtemp(prefix="build-laid-")).resolve()
            shutil.copytree(self.top, _LAID[self.at], dirs_exist_ok=True)
            self.machine = self.machine_(self.owner, self.copy)
        else:
            shutil.copytree(_LAID[self.at], self.top, dirs_exist_ok=True)

    def lay_out(self):
        shutil.copytree(PLAN, self.owner)
        self.git("init", "-q", "-b", "main")
        # No maintenance in the background: met on git 2.56, its lock left in `.git/objects` while the repository was being copied.
        for name, value in (("user.email", "someone@example.org"), ("user.name", "Someone"), ("core.autocrlf", "false"), ("maintenance.auto", "false"),
                            ("gc.auto", "0")):
            self.git("config", name, value)
        self.git("remote", "add", "origin", "https://github.com/someone/something.git")
        if self.at != "planned":
            self.commit("The plan of slice 1")

    @property
    def project(self):
        """Where this session is: the user's own folder."""
        return self.machine.project

    @property
    def folder(self):
        return self.project / "planning" / self.name

    def git(self, *arguments, where=None):
        return subprocess.run(["git", "-C", str(where or self.project), *arguments], check=True, capture_output=True, text=True, encoding="utf-8").stdout.strip()

    def commit(self, said, *paths):
        self.git("add", "--", *(paths or ["."]))
        self.git("commit", "-q", "-m", said)

    def lay(self, files, where=None):
        for name, text in files.items():
            path = (where or self.project) / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

    def changed(self, name, old, new):
        path = self.folder / name
        text = path.read_text(encoding="utf-8")
        assert old in text, old
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")

    def read(self):
        return planned.load(self.folder)

    def check(self, name):
        return CHECKS[name](self.read(), self.machine)

    def answered(self, answer, name, words):
        given, said = self.check(name)
        self.assertEqual(given, answer, said)
        for each in words:
            self.assertIn(each, said)
        return said

    def no(self, name, *words):
        return self.answered("no", name, words)

    def yes(self, name, *words):
        return self.answered("yes", name, words)

    def later(self, name, *words):
        return self.answered("later", name, words)

    def nothing_made(self):
        """No worktree, no branch of the build's, and the user's own folder as it was."""
        self.assertFalse(self.copy.exists())
        self.assertEqual(self.git("branch", "--format=%(refname:short)", where=self.owner), "main")
        self.untouched()

    def untouched(self):
        """The user's own folder as it was: on its branch, at its commit, nothing in it the repository does not hold. The build's branch is the one
        thing of the build its repository holds."""
        self.assertFalse((self.owner / "building").exists())
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.owner), "main")
        self.assertEqual(self.git("status", "--porcelain", "--ignored", where=self.owner), "")
        self.assertEqual(self.git("rev-parse", "HEAD", where=self.owner), self.git("rev-parse", "main", where=self.owner))


class ThePlanCheck(Project):
    def test_a_plan_drawn_ready_with_nothing_stale_says_yes(self):
        self.yes("the plan", "readiness is drawn Ready, no drawing is stale, and the plan is drawn, 2 left open")

    def test_a_document_changed_after_its_stage_drew_it_says_no_and_names_the_stage(self):
        self.changed("010_design.md", "## C2: Refund", "## C2: Refunds")
        self.no("the plan", "a stage of the plan is not drawn as its documents stand", "design: stale", "drawn again by its own command")

    def test_a_readiness_changed_after_it_was_drawn_says_no(self):
        self.changed("013_readiness.md", "Holds: yes: nothing earlier speaks of it.", "Holds: yes: nothing earlier speaks of it at all.")
        self.no("the plan", "readiness is not drawn with nothing going back (stale")

    def test_a_list_changed_after_the_plan_was_drawn_says_no(self):
        self.changed("014_owner-list.md", "Harm: low", "Harm: medium")
        self.no("the plan", "the plan is not drawn from readiness as it stands (stale")

    def test_a_plan_or_a_readiness_that_was_never_drawn_says_no(self):
        (self.folder / "014_plan.md").unlink()
        self.no("the plan", "the plan is not drawn from readiness as it stands (written", "drawn again by its own command")
        (self.folder / "013_ready.md").unlink()
        self.no("the plan", "readiness is not drawn with nothing going back", "drawn at its own stage")

    def test_readiness_skipped_at_the_owners_recorded_word_says_yes_and_says_so(self):
        path = self.folder / "013_readiness.md"
        path.write_text('Skipped at the user\'s word, 2026-03-02: "skip it, I have read it"\n\n' + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        for stage in (planned.readiness, planned.plan_):
            self.assertEqual(stage.main(["draw", str(self.folder)], io.StringIO()), 0)
        self.yes("the plan", 'readiness was skipped at the user\'s recorded word (Skipped at the user\'s word, 2026-03-02: "skip it, I have read it")', "no drawing is stale")

    def test_a_proof_of_the_stack_an_older_plugin_drew_is_no_part_of_the_plan_checked(self):
        # A slice planned under 0.1.34 to 0.2.0 has the proof's drawing between readiness and the list: the plan reads as drawn and ready as before.
        (self.folder / "014_proven.md").write_text("# The stack proven: Slice 1\n\n<!-- drawn from: 1; proven: yes -->\n\nDrawn by the build's script.\n",
                                                  encoding="utf-8", newline="\n")
        self.yes("the plan", "readiness is drawn Ready, no drawing is stale, and the plan is drawn, 2 left open")


class Merged(Project):
    at = "planned"

    def test_a_plan_on_the_default_branch_as_it_stands_here_is_merged(self):
        self.commit("The plan of slice 1")
        self.yes("merged", "the plan of slice-001 is merged: its documents are on main as they stand here")

    def test_a_plan_still_on_its_own_branch_is_not_merged(self):
        self.commit("Start of the repository", ".gitignore")
        self.git("checkout", "-q", "-b", "plan/slice-001")
        self.commit("The plan of slice 1")
        self.no("merged", "the plan of slice-001 is not merged: main does not hold its documents as they stand here", "Merging its pull request is the owner's")

    def test_a_plan_merged_at_the_code_host_and_not_brought_here_says_how_to_bring_it(self):
        remote = self.top / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True, capture_output=True)
        self.commit("Start of the repository", ".gitignore")
        self.git("checkout", "-q", "-b", "plan/slice-001")
        self.commit("The plan of slice 1")
        self.git("remote", "set-url", "origin", remote.as_posix())
        self.git("push", "-q", "origin", "plan/slice-001:main")
        self.git("fetch", "-q", "origin")
        self.no("merged", "merged at the code host and main here does not hold it yet", "git checkout main && git pull")

    def test_nothing_is_fetched_from_the_code_host_to_answer(self):
        remote = self.top / "remote.git"
        subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True, capture_output=True)
        self.commit("Start of the repository", ".gitignore")
        self.git("checkout", "-q", "-b", "plan/slice-001")
        self.commit("The plan of slice 1")
        self.git("push", "-q", remote.as_posix(), "plan/slice-001:main")       # merged there, and nothing here knows it yet
        self.git("remote", "set-url", "origin", remote.as_posix())
        self.no("merged", "the plan of slice-001 is not merged: main does not hold its documents as they stand here")
        self.assertEqual(self.git("branch", "-r"), "")

    def test_a_document_changed_under_the_build_after_the_merge_says_no(self):
        self.commit("The plan of slice 1")
        self.changed("009_read.md", "\n", "\n\n")
        self.no("merged", "1 documents of the plan were changed here after it was committed (the first: planning/slice-001/009_read.md)", "at the stage whose it is")

    def test_a_project_with_no_repository_or_no_commit_says_no(self):
        self.no("merged", "no default branch with a commit is known here")
        for path in (self.project / ".git").rglob("*"):   # git keeps what it holds read-only, and a system that minds is let remove it
            os.chmod(path, 0o700)
        shutil.rmtree(self.project / ".git")
        self.no("merged", "this project has no repository")

    def test_a_plan_with_no_pull_request_at_the_owners_word_goes_with_the_builds(self):
        path = self.folder / "014_owner-list.md"
        path.write_text('Skipped at the user\'s word, 2026-03-02: "no pull request for the plan"\n\n' + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        self.assertEqual(planned.plan_.main(["draw", str(self.folder)], io.StringIO()), 0)
        self.yes("merged", "no pull request was opened for this plan, at the user's recorded word")


class TheWorktree(Project):
    def test_a_place_beside_the_project_in_no_folder_git_tracks_says_yes(self):
        self.yes("the worktree", f"the build's worktree can be made at {self.copy.as_posix()}, on the branch build/slice-001, beside the project and in no "
                                 "folder git tracks")

    def test_a_place_already_there_says_no(self):
        self.copy.mkdir(parents=True)
        self.no("the worktree", f"{self.copy.as_posix()} is there already and is no worktree of this build's: it is moved away by you")

    def test_a_place_inside_a_folder_git_tracks_says_no(self):
        subprocess.run(["git", "init", "-q", str(self.top)], check=True, capture_output=True)
        self.no("the worktree", "a folder git tracks: the build's worktree is made outside any")

    def test_the_builds_worktree_is_found_by_git_by_its_branch_and_once_made_it_says_yes(self):
        self.assertIsNone(planned.worktree_of(self.read(), self.machine))
        self.git("worktree", "add", "-q", "-b", "build/slice-001", str(self.copy), "main")
        self.assertEqual(planned.worktree_of(self.read(), self.machine).resolve(), self.copy.resolve())
        self.yes("the worktree", "the build's worktree is there already", "on build/slice-001")
        moved = self.top / "elsewhere"
        self.git("worktree", "move", str(self.copy), str(moved))
        self.assertEqual(planned.worktree_of(self.read(), self.machine).resolve(), moved.resolve(), "found by git, never by a remembered path")


class TheMachine(Project):
    def stack_saying(self, *lines):
        read = self.read()
        read["stacked_"] = {**read["stacked_"], "sections": {**read["stacked_"]["sections"], "the machine": list(lines)}}
        return read

    def test_what_the_stack_says_the_machine_has_at_its_versions_says_yes(self):
        read = self.stack_saying("Runtime: Python 3.14; check: python3 --version; install: uv python install 3.14",
                                 "Install tool: uv 0.13.9; check: uv --version; install: pipx install uv==0.13.9")
        self.machine.told = [("python3 --version", (0, "Python 3.14.2")), ("uv --version", (0, "uv 0.13.9 (Homebrew)"))]
        self.assertEqual(planned.check_machine(read, self.machine), ("yes", "on this machine at the stack's versions: Python 3.14, uv 0.13.9"))

    def test_one_missing_or_at_another_version_says_no_with_the_owners_own_line(self):
        read = self.stack_saying("Runtime: Python 3.14; check: python3 --version; install: uv python install 3.14",
                                 "Install tool: uv 0.13.9; check: uv --version; install: pipx install uv==0.13.9")
        self.machine.told = [("python3 --version", (0, "Python 3.12.1")), ("uv --version", (127, "uv: command not found"))]
        answer, said = planned.check_machine(read, self.machine)
        self.assertEqual(answer, "no")
        self.assertIn("Python 3.14 (`python3 --version` said: Python 3.12.1; installing it is yours: `uv python install 3.14`)", said)
        self.assertIn("uv 0.13.9 (`uv --version` said: uv: command not found; installing it is yours: `pipx install uv==0.13.9`)", said)

    def test_a_stack_that_names_nothing_of_the_machine_leaves_it_to_the_build(self):
        said = self.later("the machine", "the stack names nothing under `## The machine`", "proven by the build")
        self.assertNotIn("step 0", said)


class TheRows(Project):
    def test_a_slice_with_no_screen_says_so_in_every_row(self):
        (self.folder / "011_screens.md").write_text("No screen: the slice is a command, and nothing is shown.\n", encoding="utf-8", newline="\n")
        found, wrong = planned.rows(self.read())
        self.assertEqual(wrong, [])
        self.assertEqual({row["not shown"] for row in found}, {"the slice has no screen"})

    def test_a_criterion_with_no_words_is_not_made_a_row_of(self):
        self.changed("004_slice.md", "- **renew-and-pay / 2**: Given her card is refused, when she pays, then she is told the card was refused and can pay with another.", "- **renew-and-pay / 2**:")
        found, wrong = planned.rows(self.read())
        self.assertEqual(len(found), 18)
        self.assertEqual(wrong, ["renew-and-pay / 2 has no words: a criterion is written at its own stage, as Given, when, then"])

    def test_a_plan_that_names_no_criterion_has_no_row_to_make_and_none_is_guessed(self):
        (self.folder / "004_slice.md").unlink()
        self.changed("008_answers.md", "Criterion:", "Criteria:")
        found, wrong = planned.rows(self.read())
        self.assertEqual(found, [])
        self.assertEqual(len(wrong), 1)
        self.assertIn("the plan of slice-001 names no criterion, so there is no row to make and nothing to build: it goes back to the slice stage", wrong[0])

    def test_a_criterion_with_no_home_and_no_reason_says_it_goes_back_to_the_design(self):
        self.changed("010_design.md", "Home of: A932\n", "Home of: A935\n")
        _found, wrong = planned.rows(self.read())
        self.assertIn("A932 has no home in the design, and the design does not say why: a builder cannot be told where its code goes. It goes back to the design stage",
                      "\n".join(wrong))


class KeptUnderDocs(unittest.TestCase):
    def test_a_plan_kept_under_docs_is_built_at_the_repositorys_root(self):
        # Met on 2026-12-14: the register, the helper and step 0 were laid in docs, beside the planning folder.
        top = pathlib.Path(tempfile.mkdtemp(prefix="build-test-")).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(PLAN, top / "docs")
        (top / ".git").mkdir()
        read = planned.load(str(top / "docs" / "planning" / "slice-001"))
        self.assertEqual((read["project"], read["made"]), (top, top / planned.BUILDING / "slice-001"))
        self.assertEqual(planned.relative(read, read["folder"]), "docs/planning/slice-001")


class Words(unittest.TestCase):
    def test_the_command_of_a_line_of_the_stack_is_taken_without_what_is_said_of_it_backticks_first(self):
        for words, command in (("uv sync --frozen", "uv sync --frozen"), ("sh check.sh, which runs every row of the checks and the tests; written with the first build", "sh check.sh"),
                               ("`npm run check -- --max-warnings=0`, written with the first build", "npm run check -- --max-warnings=0"),
                               ("`make check; make lint` (both, in this order)", "make check; make lint"), ("make check; written with the first build", "make check"),
                               ("go test ./... (every package)", "go test ./..."), ("cargo test: the runtime's own", "cargo test"), ("", "")):
            read = {"stacked_": {"sections": {"commands": [f"- check: {words}"]}}}
            self.assertEqual(planned.command_of(read, "check"), command)
            self.assertEqual(planned.command_of(read, "install"), "")

    def test_what_is_no_code_is_left_alone_and_said(self):
        read = {"project": pathlib.Path("/p"), "planning": pathlib.Path("/p/planning")}
        for name, why in (("planning/slice-001/004_slice.md", "the plan's"), ("building/slice-001/register.json", "the plan's"), (".github/workflows/check.yml", "a tool's"),
                          ("pyproject.toml", "the stack's"), ("uv.lock", "the stack's"), ("web/package-lock.json", "the stack's"), ("README.md", "prose"), ("LICENSE", "prose"),
                          ("shop/renewal.py", ""), ("check.sh", ""), ("pages/renew.html", ""), ("pages/renew.css", ""), ("templates/renew.tmpl", ""), ("data/prices.json", "settings or data"),
                          ("rates.YAML", "settings or data"), ("seats.csv", "settings or data"), ("logo.svg", "settings or data"), ("app.ini", "settings or data"),
                          ("playwright.config.ts", "the journey tool's settings")):
            self.assertEqual(planned.no_code(read, name), why, name)


class SetUpOutside(unittest.TestCase):
    """Met on the owner's build: the plan committed to an account of theirs that its first step needed, and the build's first check never said what
    was to be set up, by whom or where."""

    class Here:
        def __init__(self, found, answers):
            self.found, self.answers, self.asked = found, answers, []

        def which(self, name):
            return f"/made/up/{name}" if self.found else None

        def here(self, command, **_named):
            self.asked.append(command)
            return self.answers, "a line that is never said"

    def row(self, line):
        return planned.stack.setup_rows([line])[0]

    def test_each_row_says_what_is_yours_and_whether_it_is_seen_here_without_a_secret(self):
        line = ("- the host's account: an account with a spending limit; by: owner; on: the owner's machine; sites: api.host.example; first needed: step 1; "
                "tool: examplecli; check: examplecli whoami; secret: HOST_TEST_KEY")
        answer, said = planned.set_up(self.row(line), self.Here(True, 0))
        self.assertEqual(answer, planned.YES)
        self.assertIn("`examplecli` is installed here and `examplecli whoami` answered (only that it answered is read); needed first at step 1", said)
        self.assertNotIn("never said", said)
        self.assertEqual(planned.set_up(self.row(line), self.Here(True, 1))[0], planned.NO)
        answer, said = planned.set_up(self.row(line), self.Here(False, 0))
        self.assertEqual((answer, "is not installed on this machine" in said), (planned.NO, True))
        self.assertEqual(planned.set_up(self.row("- a store: a bucket; by: build; on: the machine; first needed: step 2"), self.Here(True, 0))[0], planned.UNSHOWN)
        self.assertEqual(planned.set_up(self.row("- the payments service: nothing: its test mode needs no account"), self.Here(True, 0))[0], planned.YES)


if __name__ == "__main__":
    unittest.main()
