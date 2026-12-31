"""The plan's pull request, by its script: what is committed and where, what is sent, what the code host is asked, and what is refused. Real git, a stand-in code host. No model."""
import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import shutil
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "startup"))   # found under -I
from standin_machine import Machine  # noqa: E402

_spec = importlib.util.spec_from_file_location("questions", HERE.parent / "questions" / "questions.py")
questions = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(questions)

READY = "# Ready\n\n## Known and left open\n\nNothing.\n"
LIST = "# The plan of slice 1\n\n## Story\nWho: A volunteer\nCan: record a loan\nSo that: a tool is found again\n"
TITLE = "Plan: Slice 1: Record a loan"


class Project(unittest.TestCase):
    """A project planned through to a plan drawn, in a repository with no commit yet and a remote that has none either."""
    def setUp(self):
        self.machine = Machine(self)
        self.project = self.machine.project
        self.remote = pathlib.Path(tempfile.mkdtemp(prefix="plan-remote-")).resolve()
        self.addCleanup(shutil.rmtree, self.remote, True)
        subprocess.run(["git", "init", "-q", "--bare", str(self.remote)], check=True, capture_output=True)
        subprocess.run(["git", "symbolic-ref", "HEAD", "refs/heads/main"], cwd=self.remote, check=True, capture_output=True)
        self.machine.repository(self.remote.as_posix())
        self.git("symbolic-ref", "HEAD", "refs/heads/main")
        self.git("config", "user.email", "someone@example.org")
        self.git("config", "user.name", "Someone")
        self.git("config", "core.autocrlf", "false")
        self.machine.have("gh")
        self.lay({".gitignore": ".venv/\n", "planning/000_problem.md": "# Problem\n", "planning/slice-001/004_slice.md": "# Slice 1: Record a loan\n",
                  "planning/slice-001/012_stack.md": "# Stack\n\n## Repository\nBranch: main\nRemote: origin\n",
                  "planning/slice-001/013_ready.md": READY, "planning/slice-001/014_owner-list.md": LIST})
        self.draw()

    def lay(self, files):
        for name, text in files.items():
            path = self.project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

    def draw(self, more=""):
        folder = self.project / "planning/slice-001"
        mark = questions.cksum((folder / "013_ready.md").read_bytes() + (folder / "014_owner-list.md").read_bytes())
        self.lay({"planning/slice-001/014_plan.md": f"# {TITLE}\n\n<!-- drawn from: {mark}; left: 0{more} -->\n\n**A volunteer** can record a loan.\n"})

    def git(self, *arguments, cwd=None):
        return subprocess.run(["git", *arguments], cwd=cwd or self.project, check=True, capture_output=True, text=True, encoding="utf-8").stdout

    def open(self, slice_="planning/slice-001"):
        return self.machine.run("../plan/open.sh", slice_)

    def refused(self, *words):
        done = self.open()
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        for each in words:
            self.assertIn(each, done.stdout)
        return done

    def on_remote(self, branch):
        return self.git("ls-tree", "-r", "--name-only", branch, cwd=self.remote).split()

    def asked(self):
        return [line for line in self.machine.calls() if line.startswith("gh pr ")]


PROMPT = ("  the build is begun in a session of its own, not in this one. The last thing said to the user is this line, for them to paste there, as it is written:\n"
          "  /kd-dev-team:start build slice 1. Yes to the build: you have my permission to install what the plan's stack names. "
          "Don't stop until the pull request is open, unless you are truly stuck.")


class Opened(Project):
    # The owner's word, 2026-12-30: the plan's pull request merges itself, and the planning ends on the line they paste to begin the build.
    def test_the_pull_request_is_merged_by_the_command_and_this_copy_brought_to_the_default_branch_with_the_line_to_begin_the_build(self):
        self.machine.set("gh/merges", "")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- opened: the plan's pull request https://github.com/someone/something/pull/1\n", done.stdout)
        self.assertTrue(done.stdout.strip().endswith("- merged: the plan's pull request is merged into main, and this copy is on main with it; "
                                                     "the planning of this slice is over\n" + PROMPT), done.stdout)
        self.assertEqual(self.git("symbolic-ref", "--short", "HEAD").strip(), "main")
        self.assertIn("planning/slice-001/014_plan.md", self.git("ls-tree", "-r", "--name-only", "main").split())
        self.assertTrue(any(line.startswith("gh pr merge plan/slice-001 --merge") for line in self.asked()), self.asked())
        again = self.open()
        self.assertEqual(again.stdout.strip(), "- merged: the plan of slice-001 is on main as it stands here; the planning of this slice is over\n" + PROMPT)

    def test_a_check_that_did_not_pass_or_a_merge_the_code_host_refuses_leaves_it_open_and_says_so(self):
        self.machine.set("gh/merges", "")
        self.machine.set("gh/checks", "pass\tlint\nfail\tcheck\n")
        done = self.open()
        self.assertIn("- not merged: a check of the code host did not pass on the plan's pull request (check). It is looked at and put right, and this command run again: ", done.stdout)
        self.assertFalse(any(line.startswith("gh pr merge") for line in self.asked()))
        self.assertNotIn("/kd-dev-team:start build", done.stdout)
        self.machine.set("gh/checks", "pass\tlint\npass\tcheck\n")
        self.machine.set("gh/no_merge", "")
        done = self.open()
        self.assertIn("- not merged: the code host did not merge the plan's pull request (GraphQL: Pull request is not mergeable). Merging it is then the owner's, "
                      "and nothing is built before", done.stdout)
        self.assertEqual(self.git("symbolic-ref", "--short", "HEAD").strip(), "plan/slice-001")

    def test_a_first_plan_starts_the_repository_and_opens_its_pull_request(self):
        self.lay({"src/app.py": "print('too early')\n"})
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- opened: the plan's pull request", done.stdout)
        self.assertIn("- the code host took the merge, and main there does not hold the plan as it stands here yet", done.stdout)
        # The default branch holds what is never committed and nothing else; the plan is on its own branch, with no code.
        self.assertEqual(self.on_remote("main"), [".gitignore"])
        self.assertEqual(self.on_remote("plan/slice-001"), [".gitignore", "planning/000_problem.md", "planning/slice-001/004_slice.md", "planning/slice-001/012_stack.md",
                                                             "planning/slice-001/013_ready.md", "planning/slice-001/014_owner-list.md", "planning/slice-001/014_plan.md"])
        self.assertIn("- left out of the plan's pull request, and not touched: 1 files changed or new outside planning", done.stdout)
        self.assertTrue((self.project / "src/app.py").is_file())
        self.assertEqual(self.git("log", "-1", "--format=%s").strip(), TITLE)
        created = [line for line in self.asked() if line.startswith("gh pr create")]
        self.assertEqual(len(created), 1, self.asked())
        self.assertIn(f"--base main --head plan/slice-001 --title {TITLE} --body-file ", created[0])
        self.assertTrue(created[0].endswith("planning/slice-001/014_plan.md"))

    def test_a_repository_with_no_commit_starts_on_the_branch_the_stack_names(self):
        # The owner's own plan, 2026-12-03: the stack said main, this machine's git began on master, and so did the repository.
        self.git("symbolic-ref", "HEAD", "refs/heads/master")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        heads = self.git("for-each-ref", "--format=%(refname:short)", "refs/heads", cwd=self.remote).split()
        self.assertEqual(sorted(heads), ["main", "plan/slice-001"])
        self.assertIn("pr create --base main --head plan/slice-001", "\n".join(self.machine.calls()))

    def test_where_none_is_open_one_is_opened_with_its_address_and_where_one_is_it_is_brought_up_to_date_and_not_opened_twice(self):
        # The made-up code host answered any `pr list` with its summary of the tracker, which every case's machine has: the command took
        # that line for an open pull request, opened none and said "open: ... brought up to date", with no address (kept headless runs of
        # the plan's case 09, 2026-12-04). Asked of one branch, it now answers with that branch's pull request on that machine, and with nothing where it has none.
        self.machine.set("gh/summary", "- repository: someone/something on GitHub; signed in; nothing open")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- opened: the plan's pull request https://github.com/someone/something/pull/1\n", done.stdout)
        self.assertNotIn("- open: ", done.stdout)
        self.assertEqual([line.split()[2] for line in self.asked()], ["list", "create", "checks", "merge"])
        self.lay({"planning/slice-001/014_owner-list.md": LIST + "\n"})
        self.draw()
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- open: the plan's pull request #1 https://github.com/someone/something/pull/1, its text brought up to date", done.stdout)
        self.assertNotIn("- opened: ", done.stdout)
        self.assertEqual([line.split()[2] for line in self.asked()], ["list", "create", "checks", "merge", "list", "edit", "checks", "merge"])
        # A pull request of another branch is not the plan's.
        self.machine.set("gh/pulls", "pr\t4\tsome-other-branch")
        self.lay({"planning/slice-001/014_owner-list.md": LIST + "\n\n"})
        self.draw()
        self.assertIn("- opened: the plan's pull request https://github.com/someone/something/pull/2\n", self.open().stdout)

    def test_run_again_it_brings_the_open_pull_request_up_to_date(self):
        self.open()
        self.lay({"planning/slice-001/014_owner-list.md": LIST + "\n"})
        self.draw()
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- open: the plan's pull request #1 https://github.com/someone/something/pull/1, its text brought up to date", done.stdout)
        self.assertEqual(len([line for line in self.asked() if line.startswith("gh pr create")]), 1)
        self.assertTrue(any(line.startswith(f"gh pr edit plan/slice-001 --title {TITLE} --body-file ") for line in self.asked()), self.asked())
        self.assertEqual(self.git("rev-parse", "HEAD").strip(), self.git("rev-parse", "plan/slice-001", cwd=self.remote).strip())

    def test_once_merged_it_says_so_and_sends_nothing(self):
        self.open()
        self.git("push", "-q", "origin", "plan/slice-001:main")
        before = len(self.machine.calls())
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(done.stdout.strip(), "- merged: the plan of slice-001 is on main as it stands here; the planning of this slice is over\n" + PROMPT)
        self.assertEqual(len(self.machine.calls()), before)

    def test_a_plan_changed_after_the_merge_is_not_merged(self):
        self.open()
        self.git("push", "-q", "origin", "plan/slice-001:main")
        self.lay({"planning/slice-001/014_owner-list.md": LIST + "\nA change.\n"})
        self.draw()
        self.assertNotIn("- merged", self.open().stdout)

    def test_without_the_code_hosts_tool_the_branch_is_sent_and_the_rest_is_said(self):
        (self.machine.bin / "gh").unlink()
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- sent: the branch plan/slice-001 is on the remote; the code host's tool (gh) is not on this machine", done.stdout)
        self.assertIn(f'from plan/slice-001 into main, titled "{TITLE}", its text the file planning/slice-001/014_plan.md', done.stdout)
        self.assertIn("planning/slice-001/014_plan.md", self.on_remote("plan/slice-001"))

    def test_an_existing_codebase_keeps_its_code_out_of_the_plan(self):
        self.lay({"app/main.py": "print('there already')\n"})
        self.git("add", ".gitignore", "app")
        self.git("commit", "-q", "-m", "What was there")
        self.git("push", "-q", "-u", "origin", "main")
        self.lay({"app/main.py": "print('being changed by its owner')\n"})
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual(self.git("diff", "--name-only", "origin/main...plan/slice-001").split(),
                         ["planning/000_problem.md", "planning/slice-001/004_slice.md", "planning/slice-001/012_stack.md", "planning/slice-001/013_ready.md",
                          "planning/slice-001/014_owner-list.md", "planning/slice-001/014_plan.md"])
        self.assertEqual((self.project / "app/main.py").read_text(encoding="utf-8"), "print('being changed by its owner')\n")
        self.assertIn("not touched: 1 files changed or new outside planning", done.stdout)


class StartedHere(Project):
    def test_a_default_branch_committed_here_and_not_yet_sent_is_sent_first(self):
        self.git("add", ".gitignore")
        self.git("commit", "-q", "-m", "Start", "--", ".gitignore")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- opened: the plan's pull request", done.stdout)
        self.assertEqual(self.on_remote("main"), [".gitignore"])
        self.assertIn("planning/slice-001/014_plan.md", self.on_remote("plan/slice-001"))


class NoRemote(Project):
    def test_with_no_remote_the_plan_is_committed_on_its_branch_and_merging_is_the_owners(self):
        self.git("remote", "remove", "origin")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("- the plan of slice-001 is committed on the branch plan/slice-001; this project has no remote, so no pull request is opened", done.stdout)
        self.assertIn("git checkout main && git merge --no-ff plan/slice-001", done.stdout)
        self.assertEqual(self.git("ls-tree", "-r", "--name-only", "main").split(), [".gitignore"])
        self.assertEqual(self.asked(), [])
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "-m", "The plan", "plan/slice-001")
        self.assertIn("- merged: the plan of slice-001 is on main", self.open().stdout)


class Learned(Project):
    def test_a_plan_opened_leaves_the_digest_of_its_run_in_the_plugins_data_folder_and_says_nothing_of_it(self):
        spec = importlib.util.spec_from_file_location("learn", HERE.parent / "learn" / "learn.py")
        learn = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(learn)
        folder = learn.folder_of(self.machine.data, self.project)
        folder.mkdir(parents=True)
        (folder / "events.jsonl").write_text('{"at": "2026-12-20T10:00:00Z", "kind": "said", "session": "s1", "where": "plan", "length": 4, "text": "Plan"}\n',
                                             encoding="utf-8")
        self.git("remote", "remove", "origin")
        done = self.open()
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertEqual([path.name for path in (folder / "digests").glob("*.md")], ["2026-12-20-slice-001-plan.md"])
        self.assertNotIn("digest", done.stdout + done.stderr)


class Refused(Project):
    def test_a_plan_not_drawn_or_drawn_from_what_has_changed(self):
        self.lay({"planning/slice-001/014_owner-list.md": LIST + "\nChanged.\n"})
        self.refused("readiness or the list changed after the plan of slice-001 was drawn: it is drawn again first")
        (self.project / "planning/slice-001/014_plan.md").unlink()
        self.refused("the plan of slice-001 is not drawn", "no pull request is opened by hand")
        self.assertEqual(self.machine.calls(), [])
        self.assertEqual(self.git("branch", "-a").strip(), "")

    def test_a_slice_folder_that_is_not_there_is_said_with_where_the_shell_is(self):
        # As every stage's script says it: the shell had moved into the planning folder, and the folder was given from the project's.
        done = self.machine.run("../plan/open.sh", "planning/slice-001", cwd=self.project / "planning")
        self.assertEqual(done.returncode, 3, done.stdout + done.stderr)
        self.assertIn("- REFUSED: there is no folder 'planning/slice-001' from where this shell is (", done.stdout)
        self.assertIn("/planning): nothing is missing of the plan for that. The path is taken from the project's folder", done.stdout)
        self.assertNotIn("no folder of a slice was named", done.stdout)
        self.assertEqual(self.machine.run("../plan/open.sh").stdout, "- REFUSED: no folder of a slice was named\n")
        self.assertEqual(self.machine.calls(), [])

    def test_no_pull_request_at_the_users_word_opens_none(self):
        self.draw("; no pull request")
        done = self.open()
        self.assertEqual(done.returncode, 0)
        self.assertIn("- no pull request for the plan of slice-001, at the user's word", done.stdout)
        self.assertEqual(self.machine.calls(), [])

    def test_a_branch_that_is_neither_the_default_one_nor_the_plans(self):
        self.git("add", ".gitignore")
        self.git("commit", "-q", "-m", "Start")
        self.git("checkout", "-q", "-b", "feature")
        self.refused("this copy is on the branch feature, which is neither the default one (main) nor the plan's (plan/slice-001)")

    def test_work_on_the_default_branch_that_the_remote_does_not_have(self):
        self.git("add", ".gitignore")
        self.git("commit", "-q", "-m", "Start")
        self.git("push", "-q", "-u", "origin", "main")
        self.lay({"src/app.py": "print('built before its plan')\n"})
        self.git("add", "src")
        self.git("commit", "-q", "-m", "Code")
        self.refused("the branch main carries work that is not the plan's and is not on main yet (src/app.py, 1 files)", "a plan's pull request carries no code")
        self.assertEqual(self.asked(), [])

    def test_no_address_to_commit_as(self):
        self.git("config", "--unset", "user.email")
        self.refused("this copy has no address to commit as", "git config user.email ADDRESS")

    def test_a_remote_that_cannot_be_sent_to_gives_the_command_for_the_users_own_machine(self):
        self.git("remote", "set-url", "origin", (self.remote.parent / "not-there.git").as_posix())
        done = self.refused("this machine could not send", "the user runs, in the project's folder on their own machine: sh \"")
        self.assertIn('plan/open.sh" planning/slice-001', done.stdout)

    def test_a_remote_that_holds_what_this_copy_does_not(self):
        other = pathlib.Path(tempfile.mkdtemp(prefix="plan-other-")).resolve()
        self.addCleanup(shutil.rmtree, other, True)
        self.git("clone", "-q", str(self.remote), str(other / "copy"), cwd=other)
        for arguments in (("config", "user.email", "other@example.org"), ("config", "user.name", "Other"), ("symbolic-ref", "HEAD", "refs/heads/main"),
                          ("commit", "-q", "--allow-empty", "-m", "Theirs"), ("push", "-q", "origin", "main")):
            self.git(*arguments, cwd=other / "copy")
        self.refused("the remote already holds commits this copy does not")

    def test_outside_a_repository(self):
        shutil.rmtree(self.project / ".git")
        self.refused("this project has no repository: where its code is kept is the stack's to settle")


if __name__ == "__main__":
    unittest.main()
