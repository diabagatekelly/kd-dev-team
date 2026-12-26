"""The script that steers a build from the owner's folder: preflight's every line on a machine in order and on one that lacks something; the one
yes and what it covers; the one next thing at each point of a build, done on this machine in the build's worktree or the owner's with the command
that keeps their word; the session command that holds a session's file tools to the worktree; what a `--do` does, kept, and never done twice; and
where the build stands, read from real records of the playhouse's plan. Real git and the plan's real documents; the code host's tool, the stack's
commands and the conductor's run are stood in for at the start's seam. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import tempfile
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tc = _load("test_conduct")         # the builder's project and machine, and the conductor with one copy of each script
tb, ts = tc.tb, tc.tb.ts
steer = _load("steer")
steer.conduct, steer.start, steer.register, steer.builder = tc.conduct, tb.start, tb.start.register, tb.builder
steer.requesting, steer.sessions, steer.Refused = tc.conduct.requesting, tc.conduct.sessions, tb.builder.Refused
start = tb.start
RIGHTS = {"nameWithOwner": "someone/something", "viewerPermission": "WRITE", "hasIssuesEnabled": True}
PYTHON = {"name": "Runtime", "what": "Python", "version": "3.14", "check": "python3 --version", "install": "uv python install 3.14"}
SPENT = {"sessions": 0, "minutes": 0, "usd": 0, "no cost": 0}


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


class Owner(ts.Fake):
    """The owner's machine in order: the code host's tool installed and signed in, the repository reached, until a test says otherwise. `within`
    gives the same machine for the build's worktree; `streamed` keeps each command streamed there, with the folder it ran in."""

    def __init__(self, owner, copy):
        super().__init__(owner, copy)
        self.gh = {("--version",): (0, "gh version 2.80.0"), ("auth", "status"): (0, "Logged in to github.com"), ("repo", "view"): (0, json.dumps(RIGHTS))}
        self.remote, self.streamed, self.stream_ends = (0, "a1b2c3\tHEAD"), [], (0, "the conductor's last line")

    def within(self, folder):
        twin = self.__class__.__new__(self.__class__)
        twin.__dict__.update(self.__dict__)
        twin.project = pathlib.Path(folder)
        return twin

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        if not shell and pathlib.Path(command[0]).name in ("gh", "gh.exe"):
            self.asked.append("gh " + " ".join(command[1:]))
            return next((answer for words, answer in self.gh.items() if tuple(command[1:1 + len(words)]) == words), (1, "made-up gh: no answer"))
        if not shell and command[:2] == ["git", "ls-remote"]:
            return self.remote
        return super().here(command, timeout, shell, given, at)

    def stream(self, command, out):
        self.streamed.append((self.project, command))
        print("a line of the conductor's", file=out)
        return self.stream_ends


class Steering(ts.Project):
    """The playhouse's plan merged, in the owner's folder; this plugin's data folder one of the test's own."""
    machine_ = Owner

    def setUp(self):
        super().setUp()
        patched = mock.patch.dict(os.environ, {"CLAUDE_PLUGIN_DATA": (self.top / "data").as_posix()})
        patched.start()
        self.addCleanup(patched.stop)
        self.state = None

    def steer(self, *arguments):
        said = io.StringIO()
        code = steer.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def says(self, *arguments, code=0):
        found, said = self.steer(*arguments)
        self.assertEqual(found, code, said)
        return said

    def next_(self):
        return json.loads(self.says("next", "--json"))["next"]

    def build(self):
        return steer.build_folder(self.read())

    def inner(self):
        """The worktree's reading of the plan, as `within` gives it, for a test that stands in for where the build stands."""
        read = self.read()
        made = self.copy / "building" / self.name
        return {**read, "project": self.copy, "folder": self.copy / "planning" / self.name, "made": made, "register": made / "register.json"}

    def at_the_state(self, **state):
        """The yes given, a worktree there and the build standing where `state` says, as `build_state` would read it."""
        self.says("yes")
        self.state = {"register": "made", "head": "c" * 40, "stands": [], "next": "", "owners": [], "gaps": [], "stopped": "", "written": "", "opened": None,
                      "watched": None, "reds": {}, "spent": SPENT, "outside": [], **state}
        for name, value in (("within", lambda read, machine: (self.inner(), self.machine.within(self.copy))), ("build_state", lambda inner, build: self.state)):
            patched = mock.patch.object(steer, name, value)
            patched.start()
            self.addCleanup(patched.stop)


class TheSessionCommand(unittest.TestCase):
    def test_its_file_tools_write_under_the_worktree_alone_and_it_names_no_variable_of_a_shell(self):
        folder = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(lambda: folder.rmdir())
        said = steer.session_command(folder)
        self.assertIn(steer.edit_rule(folder), said)
        self.assertTrue(steer.edit_rule(folder).endswith(f"{folder.name}/**)"))
        self.assertTrue(steer.edit_rule(folder).startswith("Edit(//"))
        self.assertIn("--permission-mode dontAsk", said)
        self.assertIn("--allowed-tools=Bash,Read,Glob,Grep,Edit(", said)
        self.assertIn("--tools=Bash,Read,Write,Edit,Glob,Grep", said)
        self.assertNotIn("$", said, "the model is handed in the environment: no shell's variable, which Windows' shell does not read")
        self.assertNotIn("max-budget", said)

    def test_a_windows_drive_is_written_by_its_letter(self):
        with mock.patch.object(steer.pathlib.Path, "resolve", lambda self: self), mock.patch.object(steer.pathlib.Path, "as_posix", lambda self: "C:/Work/shop-builds/slice-001"):
            self.assertEqual(steer.edit_rule("C:/Work/shop-builds/slice-001"), "Edit(//c/Work/shop-builds/slice-001/**)")


class Preflight(Steering):
    def needing(self, *needs):
        patched = mock.patch.object(start.stack, "machine_needs", lambda sections: list(needs))
        patched.start()
        self.addCleanup(patched.stop)

    def test_all_in_order_every_check_holds_and_the_yes_says_plainly_what_it_covers(self):
        self.needing(PYTHON)
        said = self.says("preflight")
        place = (self.top / "project-builds" / "slice-001").as_posix()
        for line in ("- yes: the plan:", "- yes: merged:", f"- yes: the worktree: the build's worktree can be made at {place}, on the branch build/slice-001",
                     "- yes: Python 3.14: `python3 --version` says Python 3.14", "- yes: the stack's install tool: `uv` is on this machine",
                     "- yes: the session's command: `claude` is on this machine", "- yes: the code host's tool: installed and signed in",
                     "- yes: the repository reached", "- yes: a pull request and an issue may be opened",
                     "Commands only you can run: none.",
                     f"- making the build's worktree at {place} and its branch build/slice-001, on this machine",
                     f"run in that worktree: {steer.AS_YOU}",
                     "after you merge it: the build's records kept in your project folder, and the worktree removed by git"):
            self.assertIn(line, said)
        self.assertIn("every session of the build runs on this machine as you: it can run any command you can, with your own sign-ins", steer.AS_YOU)
        self.assertIn("guards, not a lock", steer.AS_YOU)
        self.assertNotIn("VM", said)
        self.assertFalse((self.top / "project-builds").exists(), "nothing is made")
        self.assertTrue(json.loads(self.says("preflight", "--json"))["holds"])

    def test_a_runtime_of_another_version_is_a_no_with_the_owners_one_line_and_nothing_is_installed(self):
        self.needing(PYTHON)
        self.machine.told.append(("python3 --version", (0, "Python 3.12.4")))
        said = self.says("preflight", code=1)
        self.assertIn("- no: Python 3.14: `python3 --version` said: Python 3.12.4. It is to be on this machine at the stack's version, installed by you", said)
        self.assertIn("Commands only you can run, in your own terminal, one line each:\n  uv python install 3.14", said)

    def test_a_stack_drawn_before_the_machine_was_named_says_its_runtime_is_proven_at_step_0(self):
        self.assertIn("- not shown: the runtime: the stack names nothing under `## The machine`", self.says("preflight"))

    def test_what_is_not_on_this_machine_is_each_a_no_with_the_owners_line(self):
        self.machine.missing |= {"uv", "claude"}
        self.machine.browsing = None
        self.machine.gh[("--version",)] = (127, "`gh` is not on this machine")
        with mock.patch.object(steer.platform, "system", lambda: "Darwin"):
            said = self.says("preflight", code=1)
        for line in ("- no: the stack's install tool: `uv`, which the stack's install runs, is not on this machine", "- no: the session's command: `claude`",
                     "- no: a browser: the slice has screens and no browser of Chrome's kind", "- no: the code host's tool: `gh` is not installed", "  brew install gh"):
            self.assertIn(line, said)

    def test_a_code_host_signed_out_an_account_that_may_not_push_or_a_repository_with_no_issues_is_a_no(self):
        self.machine.gh[("auth", "status")] = (1, "You are not logged in")
        self.assertIn("  gh auth login", self.says("preflight", code=1))
        self.machine.gh[("auth", "status")] = (0, "Logged in to github.com")
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "viewerPermission": "READ"}))
        self.assertIn("may not push to someone/something (its permission there: READ)", self.says("preflight", code=1))
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "hasIssuesEnabled": False}))
        self.assertIn("  gh repo edit someone/something --enable-issues", self.says("preflight", code=1))

    def test_a_folder_already_where_the_worktree_goes_is_a_no(self):
        (self.top / "project-builds" / "slice-001").mkdir(parents=True)
        self.assertIn("is there already and is no worktree of this build's: it is moved away by you", self.says("preflight", code=1))


class TheYes(Steering):
    def test_before_the_yes_nothing_is_done_and_the_yes_is_the_owners(self):
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("yes", steer.THEIRS))
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(self.machine.streamed, [])
        said = self.says("yes")
        self.assertIn("Your yes for the build of slice-001 is kept", said)
        kept = json.loads((self.build() / "yes.json").read_text(encoding="utf-8"))
        self.assertTrue(any(steer.AS_YOU in each for each in kept["covers"]))
        self.assertEqual(self.next_()["name"], "start")

    def test_a_yes_is_asked_again_only_where_what_it_covers_changed(self):
        self.says("yes")
        self.assertEqual(steer.yes_moved(json.loads((self.build() / "yes.json").read_text(encoding="utf-8")), self.read()), "")
        with mock.patch.object(start.stack, "machine_needs", lambda sections: [PYTHON]):
            found = self.next_()
        self.assertEqual(found["name"], "yes")
        self.assertIn("the machine is to have Python 3.14", found["says"])


class TheWorktree(Steering):
    def test_the_start_makes_the_worktree_beside_the_project_found_again_by_git_and_the_conductor_runs_there(self):
        self.says("yes")
        self.assertEqual(self.next_()["name"], "start")
        self.says("next", "--do")
        place = self.top / "project-builds" / "slice-001"
        self.assertTrue((place / "building" / "slice-001" / "register.json").is_file())
        self.assertEqual(start.worktree_of(self.read(), self.machine).resolve(), place.resolve())
        said = self.says("next")
        self.assertIn(f"the build's worktree: {place.resolve().as_posix()}, on build/slice-001", said)
        self.assertEqual(self.next_()["name"], "step0")
        self.says("next", "--do")
        folder, command = self.machine.streamed[-1]
        self.assertEqual(pathlib.Path(folder).resolve(), place.resolve())
        self.assertTrue(command[2].endswith("conduct.py"))
        self.assertEqual(command[3:5], ["step0", "planning/slice-001"])
        self.assertEqual(command[-2:], ["--command", steer.session_command(place)])

    def test_where_the_build_stands_is_said_as_json_from_the_owners_folder(self):
        self.assertEqual(json.loads(self.says("state"))["register"], "none")


class TheNextThing(Steering):
    def test_each_step_of_the_conductor_is_streamed_in_the_worktree_with_the_one_session_command(self):
        for stands, name, verb in (([["step 0", "done", ""], ["the cut", "next", "no cut"]], "cut", "cut"),
                                   ([["the cut", "done", ""], ["the steps", "next", "0 of 2 committed"]], "run", "run"),
                                   ([["the steps", "done", ""], ["the end", "next", "not yet"]], "end", "end")):
            with self.subTest(name):
                self.at_the_state(stands=stands)
                self.assertEqual(self.next_()["name"], name)
                self.says("next", "--do")
                folder, command = self.machine.streamed[-1]
                self.assertEqual(folder, self.copy)
                self.assertEqual(command[3:5], [verb, "planning/slice-001"])
                self.assertIn(steer.session_command(self.copy), command)
                self.doCleanups()
                self.setUp()

    def test_a_gap_and_a_grave_defect_are_the_owners_with_the_command_that_keeps_their_word(self):
        self.at_the_state(stands=[["the steps", "next", "a gap"]], gaps=[{"row": "A931", "stage": "answers", "missing": "what she is shown"}], next="the gap")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("gap", steer.THEIRS))
        self.assertIn("/kd-dev-team:start takes the answers stage up", found["keeps"])
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(self.machine.streamed, [])

    def test_a_session_that_changed_something_outside_the_worktree_is_said_in_one_line_and_one_that_named_it_is_not(self):
        self.at_the_state(stands=[["the steps", "next", "0 of 2 committed"]])
        self.assertNotIn("outside the build's worktree", self.says("next"))
        self.state["outside"] = [{"session": "sessions/step-1/1", "path": "/elsewhere/notes.md"}]
        said = self.says("next")
        self.assertEqual(sum("outside the build's worktree" in line for line in said.splitlines()), 1)
        self.assertIn("- a session of the build (sessions/step-1/1) changed /elsewhere/notes.md, outside the build's worktree", said)

    def test_what_stopped_at_a_point_is_not_done_again_there_but_at_the_owners_word(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", "no cut"]])
        self.machine.stream_ends = (1, "The cut stops: the session wrote no cut")
        self.assertEqual(self.steer("next", "--do")[0], 1)
        out = self.says("next")
        self.assertIn("it was done at this same point and stopped", out)
        self.assertIn(f"\"{(HERE / 'steer.py').as_posix()}\" next planning/slice-001 --again", out)
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(len(self.machine.streamed), 1, "not started again")
        self.machine.stream_ends = (0, "kept")
        self.assertEqual(self.steer("next", "--again")[0], 0)
        self.assertEqual(len(self.machine.streamed), 2)

    def test_one_thing_at_a_time_and_next_says_what_is_being_done(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", "no cut"]])
        self.build().mkdir(parents=True, exist_ok=True)
        held = steer.sessions.hold("doing", self.build())
        self.addCleanup(held.close)
        (self.build() / steer.DOING).write_text(json.dumps({"says": "the cut", "since": "2026-12-14T10:00:00Z"}), encoding="utf-8")
        self.assertIn("Being done now, since 2026-12-14T10:00:00Z: the cut", self.says("next"))
        code, out = self.steer("next", "--do")
        self.assertEqual(code, 1)
        self.assertIn("- REFUSED: something is being done already, since 2026-12-14T10:00:00Z: the cut. One thing at a time", out)
        self.assertEqual(self.machine.streamed, [])

    def test_a_record_folder_that_cannot_be_written_is_one_plain_refusal_and_nothing_is_started(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", "no cut"]])
        blocker = self.top / "a-file"
        blocker.write_text("not a folder", encoding="utf-8")
        with mock.patch.object(steer, "build_folder", return_value=blocker / "builds" / "slice-001"):
            code, out = self.steer("next", "--do")
        self.assertEqual(code, 1, out)
        self.assertIn("cannot be written (", out)
        self.assertNotIn("Traceback", out)
        self.assertEqual(self.machine.streamed, [])

    def test_a_step_left_open_after_a_session_started_again_is_the_owners_and_their_word_starts_one_more(self):
        left = {"step": "1", "rows": ["A931", "A932"], "held": ["A931"], "lacking": ["A932"], "gate alone": False, "owner": True, "ended": "at its ceiling",
                "again": 1}
        self.at_the_state(stands=[["the steps", "next", "step 1 open"]], open=left)
        with mock.patch.object(steer.conduct, "lacks", lambda left: "A932 held"):
            found = self.next_()
            self.assertEqual((found["name"], found["side"]), ("open", steer.THEIRS))
            self.says("next", "--again")
        self.assertEqual(self.machine.streamed[-1][1][3:5], ["run", "planning/slice-001"])
        self.assertIn("--again", self.machine.streamed[-1][1])


class WhereTheOneBuilderIs(Steering):
    def with_the_builder(self):
        text = self.top / "SKILL.md"
        text.write_text("the build\n", encoding="utf-8")
        patched = mock.patch.object(steer, "BUILDER", text)
        patched.start()
        self.addCleanup(patched.stop)

    def test_a_merged_plan_is_not_built_in_steps_where_the_plugin_has_the_one_builder_and_the_refusal_names_its_command(self):
        self.with_the_builder()
        for arguments in (("next",), ("next", "--do"), ("preflight",), ("yes",)):
            with self.subTest(arguments):
                code, said = self.steer(*arguments)
                self.assertEqual(code, 1, said)
                self.assertIn("REFUSED", said)
                self.assertIn('build.py" begin planning/slice-001', said)
        self.assertEqual(self.machine.streamed, [])

    def test_the_stacks_proof_is_still_this_scripts_where_the_plugin_has_the_one_builder(self):
        self.with_the_builder()
        self.assertNotIn("REFUSED", self.steer("preflight", "--proof")[1])
        self.assertNotIn("REFUSED", self.steer("prove")[1])

    def test_a_build_whose_steps_are_cut_already_is_gone_on_with_in_steps(self):
        self.with_the_builder()
        with mock.patch.object(steer, "within", return_value=({"register": self.top / "register.json"}, self.machine)), \
                mock.patch.object(steer.register, "load", return_value={"steps": [{"name": "1"}]}):
            self.assertEqual(steer.builders({"folder": self.folder}, self.machine), "")

    def test_without_the_one_builder_a_merged_plan_is_built_in_steps_as_before(self):
        self.assertNotIn("REFUSED", self.steer("preflight")[1])


class HoldAndFix(Steering):
    OWNERS = [{"defect": "the refund can be pressed twice", "findings": [{"finding": "walk:3", "place": "S7", "meets": "two refunds", "way": "the fix"}]},
              {"defect": "the price is the plan's", "findings": [{"finding": "code:2", "place": "C1", "meets": "a price", "way": "the answers stage"}]}]

    def setUp(self):
        super().setUp()
        patched = mock.patch.object(steer, "not_covered", lambda read: steer.NOT_COVERED)
        patched.start()
        self.addCleanup(patched.stop)

    def test_the_owners_choice_names_the_fix_beside_the_ship_and_fix_runs_one_round_in_the_worktree(self):
        self.at_the_state(stands=[["the end", "next", "it stopped"]], stopped="2 grave defects still stand", owners=self.OWNERS)
        found = self.next_()
        self.assertEqual(found["name"], "grave")
        self.assertIn("fix planning/slice-001 walk:3", found["theirs"])
        self.assertIn("owner planning/slice-001 FINDING", found["keeps"])
        self.assertIn("code:2 goes back to the answers stage", self.says("fix", "code:2", code=1))
        self.assertIn("no finding of a grave defect of yours", self.says("fix", "walk:9", code=1))
        self.assertEqual(self.machine.streamed, [])
        self.says("fix", "walk:3")
        command = self.machine.streamed[-1][1]
        self.assertEqual(command[3:6], ["fix", "planning/slice-001", "walk:3"])
        self.assertIn("--audit", command)

    def test_without_the_yes_or_without_a_grave_defect_a_fix_is_refused(self):
        self.assertIn("your one yes is not given yet", self.says("fix", "walk:3", code=1))
        self.at_the_state(stands=[["the steps", "next", "0 of 2"]])
        self.assertIn("no grave defect stands for your word", self.says("fix", "walk:3", code=1))

    def test_the_owners_word_to_ship_is_kept_by_the_worktrees_request_script(self):
        self.at_the_state()
        self.says("owner", "walk:3", "ship it as an issue")
        folder, command = self.machine.streamed[-1]
        self.assertEqual(folder, self.copy)
        self.assertTrue(command[2].endswith("request.py"))
        self.assertEqual(command[3:], ["owner", "planning/slice-001", "walk:3", "ship it as an issue"])


class ThePullRequest(Steering):
    DONE = [["the end", "done", "conducted"]]
    HEAD = "c" * 40

    def test_what_is_written_is_opened_and_watched_each_in_its_turn_in_the_worktree(self):
        for state, name in (({}, "write"), ({"written": self.HEAD}, "open"),
                            ({"written": self.HEAD, "opened": {"url": "https://code.example/pull/1", "head": self.HEAD, "branch": "build/slice-001"}}, "watch")):
            with self.subTest(name):
                self.at_the_state(stands=self.DONE, **state)
                self.assertEqual(self.next_()["name"], name)
                self.says("next", "--do")
                self.assertEqual(self.machine.streamed[-1][1][2:5], [str(HERE / "request.py"), name, "planning/slice-001"])
                self.doCleanups()
                self.setUp()

    def test_green_is_the_owners_to_merge_and_after_the_merge_the_records_are_kept_and_the_worktree_removed(self):
        opened = {"url": "https://code.example/pull/1", "head": self.HEAD, "branch": "build/slice-001"}
        watched = {"head": self.HEAD, "result": "green", "checks": []}
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "OPEN"}))
        self.at_the_state(stands=self.DONE, written=self.HEAD, opened=opened, watched=watched)
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("merge", steer.THEIRS))
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "MERGED"}))
        self.assertEqual(self.next_()["name"], "merged")
        given, removed = [], []

        def merged(arguments, out, machine, removing):
            given.append(arguments)
            print(removing()[1], file=out)
            return 0

        with mock.patch.object(steer.requesting, "main", merged), mock.patch.object(steer.start, "remove_worktree", lambda read, machine: removed.append(read) or (0, "removed")):
            self.says("next", "--do")
        self.assertEqual(given, [["merged", str(self.inner()["folder"]), str(self.read()["made"])]])
        self.assertEqual(len(removed), 1, "by git, from the owner's folder")
        made = self.owner / "building" / "slice-001"
        made.mkdir(parents=True, exist_ok=True)
        (made / steer.requesting.MERGED).write_text(json.dumps({"url": opened["url"]}), encoding="utf-8")
        self.assertEqual(self.next_()["name"], "done")

    def test_a_red_round_goes_to_one_fixer_and_three_rounds_are_the_owners(self):
        opened = {"url": "https://code.example/pull/1", "head": self.HEAD, "branch": "build/slice-001"}
        self.at_the_state(stands=self.DONE, written=self.HEAD, opened=opened, watched={"head": self.HEAD, "result": "red", "round": 1, "checks": []})
        self.assertEqual(self.next_()["name"], "red")
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed[-1][1][3:5], ["red", "planning/slice-001"])
        self.state["watched"]["round"] = steer.requesting.ROUNDS
        self.assertEqual(self.next_()["name"], "rounds")

    def test_a_check_that_never_ran_twice_is_the_owners_and_at_their_word_it_is_watched_again(self):
        opened = {"url": "https://code.example/pull/1", "head": self.HEAD, "branch": "build/slice-001"}
        self.at_the_state(stands=self.DONE, written=self.HEAD, opened=opened,
                          watched={"head": self.HEAD, "result": "never ran", "checks": [{"name": "check", "bucket": "fail"}]})
        self.assertEqual(self.next_()["side"], steer.THEIRS)
        self.says("next", "--again")
        self.assertEqual(self.machine.streamed[-1][1][3], "watch")


class TheJourneysCopied(Steering):
    """Each journey's video, trace and frames, kept by the end in the worktree's records, copied into the owner's project folder before the pull
    request that names them is opened; that folder kept out of every commit by the repository's own `.git/info/exclude`."""
    FILES = ["building/slice-001/journeys/J1/video.webm", "building/slice-001/journeys/J1/trace.zip", "building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg"]
    HEAD = "a" * 40

    def setUp(self):
        super().setUp()
        for path in self.FILES:
            (self.copy / path).parent.mkdir(parents=True, exist_ok=True)
            (self.copy / path).write_bytes(b"made up " + path.encode())

    def test_they_are_copied_before_the_pull_request_is_opened_and_once(self):
        self.at_the_state(stands=ThePullRequest.DONE, head=self.HEAD, written=self.HEAD, journeys={"commit": self.HEAD, "files": self.FILES})
        found = self.next_()
        self.assertEqual(found["name"], "journeys")
        self.says("next", "--do")
        for path in self.FILES:
            self.assertEqual((self.owner / path).read_bytes(), b"made up " + path.encode())
        self.assertIn("/building/", (self.owner / ".git" / "info" / "exclude").read_text(encoding="utf-8").splitlines())
        self.assertEqual(self.git("status", "--porcelain", where=self.owner), "", "nothing of them is seen by git")
        self.assertEqual(self.next_()["name"], "open", "copied once for the head")

    def test_a_copy_that_lacks_a_file_the_end_kept_is_said(self):
        self.at_the_state(stands=ThePullRequest.DONE, head=self.HEAD, written=self.HEAD, journeys={"commit": self.HEAD, "files": [*self.FILES, "building/slice-001/journeys/J2/video.webm"]})
        code, said = steer.journeys_out(self.read(), self.inner(), self.machine, self.state, io.StringIO())
        self.assertEqual(code, 1)
        self.assertIn("1 files the end kept are not in the copy (the first: building/slice-001/journeys/J2/video.webm)", said)


class TheStacksProof(Steering):
    def test_a_stage_changed_meanwhile_lays_the_plan_again_and_step_0_is_put_on_it_in_the_worktree(self):
        with mock.patch.object(steer, "proof_over", lambda read, machine: None):
            self.at_the_state(stands=[["step 0", "next", ""]], plan="the plan as it was", **{"before merge": {"default": "d" * 40, "stack": ""}, "step 0": None})
            found = json.loads(self.says("prove", "--json"))["next"]
            self.assertEqual(found["name"], "lay")
            with mock.patch.object(steer.start, "lay_plan", lambda read, machine, base, out: (base, "")):
                self.says("prove", "--do")
        folder, command = self.machine.streamed[-1]
        self.assertEqual(folder, self.copy)
        self.assertEqual(command[2:], [str(HERE / "start.py"), "onto", "planning/slice-001", start.LAID])

    def test_after_the_merge_step_0_is_put_on_the_default_branch_before_anything_else(self):
        self.at_the_state(stands=[["step 0", "done", ""]], **{"before merge": {"default": "d" * 40, "stack": ""}})
        self.assertEqual(self.next_()["name"], "arrive")
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed[-1][1][2:], [str(HERE / "start.py"), "onto", "planning/slice-001", "refs/heads/main", "--merged"])

    def test_proven_the_proof_is_drawn_in_the_slices_folder_and_not_proven_with_why(self):
        state = {"step 0": {"commit": "e" * 40, "how": "proven"}}
        code, _said = steer.draw_proven(self.read(), self.inner(), state, io.StringIO())
        self.assertEqual(code, 0)
        drawn = steer.proven_drawn(self.read())
        self.assertTrue(drawn["proven"])
        text = drawn["path"].read_text(encoding="utf-8")
        self.assertIn("in the build's worktree", text)
        self.assertNotIn("VM", text)
        drawn["path"].unlink()
        self.assertIn("REFUSED", self.says("prove", "--not", "no", code=1))
        self.says("prove", "--not", "the owner said not now, 2026-12-22")
        self.assertFalse(steer.proven_drawn(self.read())["proven"])


class WhatTheSessionDid(Steering):
    def test_each_act_is_a_line_of_the_builds_records_in_the_scripts_form(self):
        said = self.says("did", "git add docs/notes.md and committed it on the step", "a line of a document was left uncommitted after the step's commit")
        self.assertIn("building/slice-001/acts.md", said)
        lines = (self.owner / "building" / "slice-001" / steer.ACTS).read_text(encoding="utf-8").splitlines()
        self.assertRegex([line for line in lines if line.startswith("- ")][0], r"^- \d{4}-\d\d-\d\dT[^ ]+: git add docs/notes\.md and committed it on the step \(why: ")
        self.assertIn("each said in a few words", self.says("did", "retried the session", "it failed", code=1))

    def test_once_the_worktree_is_there_the_act_is_kept_in_its_records(self):
        self.at_the_state()
        self.says("did", "recorded the setting PORT_WAIT", "the start refused for a setting the register did not hold")
        self.assertTrue((self.copy / "building" / "slice-001" / steer.ACTS).is_file())

    def test_the_conduct_text_lets_the_session_act_writes_each_act_down_and_keeps_the_checks_the_scripts(self):
        text = " ".join((HERE.parent / "steps" / "24-conduct" / "eval" / "conduct-skill.md").read_text(encoding="utf-8").split())
        for words in ('`did SLICE "WHAT" "WHY"`', "then run `next` again", "Never say a step, a check or the end passed: only the scripts do"):
            self.assertIn(words, text)


class Watching(Steering):
    """`watch SLICE`, run in the background while a `--do` runs: it starts nothing."""
    DOING = {"since": "2026-12-22T09:00:00Z", "says": "the steps"}

    def watch(self, changes, doing=(True,), minutes=None):
        looks, clock = [0], [0.0]

        def pause(seconds):
            clock[0] += seconds
            looks[0] += 1
            changes(looks[0])

        def now():
            return None if not (doing[min(looks[0], len(doing) - 1)]) else self.DOING
        with mock.patch.object(steer, "pause", pause), mock.patch.object(steer, "clock", lambda: clock[0]), mock.patch.object(steer, "doing_now", lambda read: now()):
            said = self.says("watch", *(["--minutes", str(minutes)] if minutes else []))
        return said, looks[0], self.machine.streamed

    def steps(self, committed, opened, zero=True):
        self.state["steps"] = {"step 0": zero, "committed": committed, "open": opened}

    def test_a_step_committed_or_opened_ends_it_with_one_line(self):
        self.at_the_state()
        self.steps(["1", "2"], ["3"])
        said, looks, streamed = self.watch(lambda look: look == 3 and self.steps(["1", "2", "3"], []))
        self.assertEqual(said.strip(), "Step 3 is committed: 3 steps committed so far, none open.")
        self.assertEqual((looks, streamed), (3, []), "nothing is started")
        said, _looks, _streamed = self.watch(lambda look: self.steps(["1", "2", "3"], ["4"]))
        self.assertEqual(said.strip(), "Step 4 is opened: 3 steps committed so far.")

    def test_the_do_ending_ends_it_and_with_nothing_being_done_it_ends_at_once(self):
        self.at_the_state(stopped="the end stopped: a made-up reason")
        self.steps(["1"], [])
        said, looks, _streamed = self.watch(lambda look: None, doing=(True, True, False))
        self.assertIn("The build is no longer being done (it stopped or ended): the end stopped: a made-up reason", said)
        said, looks, _streamed = self.watch(lambda look: None, doing=(False,))
        self.assertIn("Nothing is being done", said)
        said, looks, _streamed = self.watch(lambda look: None, minutes=5)
        self.assertEqual(looks, 5)
        self.assertIn("Nothing changed in 5 minutes", said)

    def test_its_minutes_are_a_whole_number_of_one_or_more(self):
        self.assertEqual(self.steer("watch", "--minutes", "none")[0], 2)
        self.assertEqual(self.steer("watch", "--minutes", "0")[0], 2)


class WhereItStands(tc.Conducted):
    """In the build's worktree, on the records the build's own scripts keep: step 0 made and committed."""

    def state(self):
        said = io.StringIO()
        self.assertEqual(steer.main(["state", str(self.folder)], said, self.machine), 0, said.getvalue())
        return json.loads(said.getvalue())

    def test_from_the_cut_to_the_steps_and_a_gap_as_the_conductor_reads_them(self):
        found = self.state()
        self.assertEqual(found["register"], "made")
        self.assertEqual([each[:2] for each in found["stands"]], [["the start", "done"], ["step 0", "done"], ["the cut", "next"]])
        self.assertEqual(found["outside"], [])
        self.assertEqual(steer.build_thing(self.read(), self.read(), self.machine, found)["name"], "cut")
        self.cut_in_two()
        found = self.state()
        self.assertEqual(steer.build_thing(self.read(), self.read(), self.machine, found)["name"], "run")

    def test_a_session_that_changed_a_path_outside_is_read_from_its_record(self):
        folder = self.made / "sessions" / "step-1" / "1"
        folder.mkdir(parents=True)
        (folder / steer.sessions.OUTSIDE).write_text(json.dumps({"named": [{"path": "/x", "by": "Write"}], "sudo": [], "changed": ["/x"]}), encoding="utf-8")
        self.assertEqual(self.state()["outside"], [{"session": "sessions/step-1/1", "path": "/x"}])

    def test_the_sessions_spent_are_read_from_the_conductors_records(self):
        (self.made / "conducted.json").write_text(json.dumps({"step 0": {"session": {"seconds": 120, "cost usd": 0.5}}, "cut": {"session": {"seconds": 60, "cost usd": None}},
                                                              "steps": {"1": {"session": {"seconds": 600, "cost usd": 1.25}}}}), encoding="utf-8")
        (self.made / "end-conducted.json").write_text(json.dumps({"sessions": [{"seconds": 300, "cost usd": 2.0}]}), encoding="utf-8")
        self.assertEqual(self.state()["spent"], {"sessions": 4, "minutes": 18.0, "usd": 3.75, "no cost": 1})


class SetUpOutside(unittest.TestCase):
    """Met on the owner's build: the plan committed to an account of theirs that its first step needed, and preflight never said what was to be set
    up, by whom or where."""

    class Here:
        def __init__(self, found, answers):
            self.found, self.answers, self.asked = found, answers, []

        def which(self, name):
            return f"/made/up/{name}" if self.found else None

        def here(self, command, **_named):
            self.asked.append(command)
            return self.answers, "a line that is never said"

    def row(self, line):
        return steer.start.stack.setup_rows([line])[0]

    def test_each_row_says_what_is_yours_and_whether_it_is_seen_here_without_a_secret(self):
        line = ("- the host's account: an account with a spending limit; by: owner; on: the owner's machine; sites: api.host.example; first needed: step 1; "
                "tool: examplecli; check: examplecli whoami; secret: HOST_TEST_KEY")
        answer, said = steer.set_up(self.row(line), self.Here(True, 0))
        self.assertEqual(answer, steer.YES)
        self.assertIn("`examplecli` is installed here and `examplecli whoami` answered (only that it answered is read); needed first at step 1", said)
        self.assertNotIn("never said", said)
        self.assertEqual(steer.set_up(self.row(line), self.Here(True, 1))[0], steer.NO)
        answer, said = steer.set_up(self.row(line), self.Here(False, 0))
        self.assertEqual((answer, "is not installed on this machine" in said), (steer.NO, True))
        self.assertEqual(steer.set_up(self.row("- a store: a bucket; by: build; on: the machine; first needed: step 2"), self.Here(True, 0))[0], steer.UNSHOWN)
        self.assertEqual(steer.set_up(self.row("- the payments service: nothing: its test mode needs no account"), self.Here(True, 0))[0], steer.YES)


if __name__ == "__main__":
    unittest.main()
