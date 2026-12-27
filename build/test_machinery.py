"""What the build asks of the machine: a command run and what it said, ended with all it started past its time; the words of a command's end;
the environment a product is started with; a clean copy of a commit taken away however its command ends; the repository's own list of what
it leaves out; and a pull request's checks watched to a settled result, green, red, never ran or not settled. Real git, real processes and a
made-up code host's tool. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import re
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("machinery", HERE / "machinery.py")
machinery = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(machinery)
PY = f'"{sys.executable}"' if " " in sys.executable else sys.executable


def alive(pid):
    """Whether a process is still there: on Windows asked of `tasklist`, since a signal sent there ends it."""
    if os.name == "nt":
        listed = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout
        return re.search(rf"\b{pid}\b", listed) is not None
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def ended_by_pid(pid):
    """A process a test left behind, ended, whatever the test found."""
    if not alive(pid):
        return
    if os.name == "nt":
        subprocess.run(["taskkill", "/F", "/PID", str(pid)], capture_output=True, stdin=subprocess.DEVNULL)
    else:
        os.kill(pid, 9)


class Words(unittest.TestCase):
    def test_a_word_is_quoted_as_this_systems_own_shell_reads_it_whole(self):
        word = "tests/a test's file.py"
        if os.name == "nt":
            self.assertEqual(machinery.quoted(word), subprocess.list2cmdline([word]))
        else:
            self.assertEqual(shlex.split(machinery.quoted(word)), [word])
        self.assertEqual(machinery.quoted("tests/plain.py"), "tests/plain.py")

    def test_an_answer_is_kept_as_it_was_but_its_empty_lines(self):
        self.assertEqual(machinery.quiet(" M uv.lock\n\n?? data/\r\n"), " M uv.lock\n?? data/")
        for kept in ("- yes: ✓", '  "criterion": "Given a box │ with an edge"'):
            self.assertEqual(machinery.quiet(kept), kept.rstrip())
        text = json.dumps({"rows": [{"criterion": "Given £2 │ and a line\u2028 in it"}]}, indent=2, ensure_ascii=False)
        self.assertEqual(json.loads(machinery.quiet(f"{text}\n")), json.loads(text))

    def test_the_time_is_written_the_same_on_every_system(self):
        self.assertRegex(machinery.now(), r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")


class LastWords(unittest.TestCase):
    """Met on a real build, 2026-12-17: the audit's reason for one change at a time read only a runner's rule of dashes."""

    def test_colours_and_a_rule_of_dashes_are_passed_over_and_the_error_given(self):
        said = ("\x1b[31m FAIL \x1b[39m tests/a2.test.ts > the way in\n"
                "Error: browserType.launch: Executable doesn't exist at /root/.cache/ms-playwright\n"
                "\x1b[31m\u23af\u23af\u23af\u23af\u23af\u23af\u23af\u23af\x1b[39m\n")
        self.assertEqual(machinery.last(said), "Error: browserType.launch: Executable doesn't exist at /root/.cache/ms-playwright")

    def test_the_last_line_that_failed_is_given_before_the_last_line(self):
        said = "Error: connect ECONNREFUSED 127.0.0.1:5432\n  at a test\nTest Files  1 failed (20)\n Tests  3 passed"
        self.assertEqual(machinery.last(said), "Test Files  1 failed (20) ... Tests  3 passed")

    def test_plain_words_are_as_before(self):
        self.assertEqual(machinery.last("one\ntwo\n"), "two")
        self.assertEqual(machinery.last("\n \n"), "it said nothing")
        self.assertEqual(machinery.last("\u23af\u23af\u23af"), "it said nothing")


class TheRealMachine(unittest.TestCase):
    """The seam itself, where it can be tried with nothing but this machine: a command run, in its folder or another, and given what to read."""
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-machine-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.machine = machinery.Machine(self.top)

    def test_a_shell_line_is_run_by_this_systems_own_shell_in_the_folder_or_the_one_it_is_given(self):
        (self.top / "here.txt").write_text("found\n", encoding="utf-8")
        (self.top / "there").mkdir()
        (self.top / "there" / "here.txt").write_text("found there\n", encoding="utf-8")
        line = subprocess.list2cmdline([sys.executable, "-I", "-c", "print(open('here.txt').read().strip())"]) if os.name == "nt" else \
            shlex.join([sys.executable, "-I", "-c", "print(open('here.txt').read().strip())"])
        self.assertEqual(self.machine.shell(line), (0, "found"))
        self.assertEqual(self.machine.shell(line, at=self.top / "there"), (0, "found there"))
        self.assertEqual(self.machine.shell("exit 3")[0], 3)

    def test_a_command_is_found_on_this_machines_path_or_not(self):
        self.assertIsNotNone(self.machine.which("git"))
        self.assertIsNone(self.machine.which("kd-no-such-tool-anywhere"))

    def test_a_command_is_run_in_the_projects_folder_and_one_that_is_not_there_is_said(self):
        (self.top / "here.txt").write_text("found\n", encoding="utf-8")
        self.assertEqual(self.machine.here([sys.executable, "-I", "-c", "print(open('here.txt').read()); raise SystemExit(3)"]), (3, "found"))
        code, said = self.machine.here(["kd-no-such-tool-anywhere", "--version"])
        self.assertEqual((code, said), (127, "`kd-no-such-tool-anywhere` is not on this machine"))
        self.assertEqual(self.machine.here([sys.executable, "-I", "-c", "import time; time.sleep(30)"], timeout=1), (124, "no answer after 1 seconds"))

    def test_a_command_can_be_run_in_another_folder_than_the_projects(self):
        with tempfile.TemporaryDirectory() as other:
            (pathlib.Path(other) / "here.txt").write_text("x", encoding="utf-8")
            look = [sys.executable, "-I", "-c", "import os; print(os.path.exists('here.txt'))"]
            self.assertEqual((self.machine.here(look), self.machine.here(look, at=other)), ((0, "False"), (0, "True")))
            self.assertEqual(self.machine.within(other).here(look), (0, "True"), "the same machine, for another folder")

    def test_a_shell_line_run_past_its_time_is_ended_with_all_it_started(self):
        # Met in a real build: only the shell was killed, and the tests it started went on at a full processor for up to an hour.
        child = self.top / "child.pid"
        (self.top / "child.py").write_text(f"import os, time\nopen({str(child)!r}, 'w').write(str(os.getpid()))\ntime.sleep(120)\n", encoding="utf-8")
        (self.top / "parent.py").write_text("import subprocess, sys, time\nsubprocess.Popen([sys.executable, '-I', 'child.py'])\ntime.sleep(120)\n", encoding="utf-8")
        words = [sys.executable, "-I", "parent.py"]
        line = subprocess.list2cmdline(words) if os.name == "nt" else shlex.join(words)
        began = time.monotonic()
        self.assertEqual(self.machine.here(line, timeout=3, shell=True), (124, "no answer after 3 seconds"))
        self.assertLess(time.monotonic() - began, 30, "the answer is not held up by what the command started")
        self.assertTrue(child.is_file(), "the child had started before the time ran out")
        pid = int(child.read_text(encoding="utf-8"))
        self.addCleanup(ended_by_pid, pid)
        for _ in range(50):
            if not alive(pid):
                break
            time.sleep(0.1)
        self.assertFalse(alive(pid), "what the command started is ended with it")

    def test_what_a_command_is_given_to_read_reaches_it_byte_for_byte(self):
        given = "£2 │ é\nand a second line\n".encode("utf-8")
        code, said = self.machine.here([sys.executable, "-I", "-c", "import sys; data = sys.stdin.buffer.read(); print(len(data), data.count(b'\\r'))"], given=given)
        self.assertEqual((code, said), (0, f"{len(given)} 0"))
        self.assertEqual(self.machine.here([sys.executable, "-I", "-c", "import sys; print(len(sys.stdin.buffer.read()))"]), (0, "0"))


class WhatARunLeaves(unittest.TestCase):
    """Met in the trial's second round (2026-12-19): a test's helper started the product through a shell and stopped the shell alone, and 895 servers
    left behind filled the machine's memory until the session was killed. What a command leaves running in its own process group is ended, and counted."""

    @unittest.skipIf(os.name == "nt", "on Windows none is looked for: a process whose parent has ended is not found by its tree there")
    def test_a_process_left_running_in_the_runs_group_is_ended_and_counted(self):
        top = pathlib.Path(tempfile.mkdtemp(prefix="kd-left-"))
        self.addCleanup(shutil.rmtree, top, True)
        machine = machinery.Machine(top)
        code, _said = machine.here(f"{PY} -c 'import time; time.sleep(60)' > /dev/null 2>&1 & echo $! > pid", 30, shell=True)
        self.assertEqual(code, 0)
        pid = int((top / "pid").read_text().strip())
        self.assertEqual(machine.left, [{"command": machine.left[0]["command"], "processes": 1}])
        for _ in range(20):
            if not alive(pid):
                break
            time.sleep(0.2)
        self.assertFalse(alive(pid), "it is ended")
        machine.left = []
        machine.here("true", 30, shell=True)
        self.assertEqual(machine.left, [], "a run that leaves nothing is said nothing of")


class TheProductsEnvironment(unittest.TestCase):
    """Met in the owner's build on 0.1.27: a fix made the product need a new setting, and the sessions got past the commit's start by putting the
    setting in front of the command by hand. The check on a clean copy is run with what a system needs and no setting given by hand."""

    def test_a_setting_given_by_hand_in_front_of_a_command_is_not_handed_to_the_product(self):
        environ = {"PATH": "/bin", "HOME": "/home/agent", "LANG": "C.UTF-8", "HTTPS_PROXY": "http://proxy:3128", "BLOB_TOKEN": "made-up-by-hand",
                   "KD_REGISTER": "building/slice-001/register.json", "UV_CACHE_DIR": "/tmp/uv", "LC_ALL": "C"}
        handed, left = machinery.product_environ(environ, {"PORT": "8600"})
        self.assertEqual(handed, {"PATH": "/bin", "HOME": "/home/agent", "LANG": "C.UTF-8", "HTTPS_PROXY": "http://proxy:3128", "UV_CACHE_DIR": "/tmp/uv",
                                  "LC_ALL": "C", "PORT": "8600"})
        self.assertEqual(left, ["BLOB_TOKEN"])


def repository(folder):
    folder.mkdir()
    for words in (["init", "-q", "-b", "main"], ["config", "user.email", "someone@example.org"], ["config", "user.name", "Someone"],
                  ["config", "gc.auto", "0"], ["commit", "-q", "--allow-empty", "-m", "One"]):
        subprocess.run(["git", "-C", str(folder), *words], check=True, capture_output=True)
    return folder


class ACleanCopyIsAlwaysTakenAway(unittest.TestCase):
    """Met after a real build, 2026-12-26: the check cut off while it ran (its command ended by a signal, once by a time limit) left three clean
    copies registered as worktrees of the project, in the machine's temporary folder. Real git, a repository of the test's own."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="copies-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, ignore_errors=True)
        self.project = repository(self.top / "project")
        self.machine = machinery.Machine(self.project)
        self.addCleanup(self.machine.git, "worktree", "prune")

    def copies(self, project=None):
        """The worktrees git lists for the project besides itself."""
        said = subprocess.run(["git", "-C", str(project or self.project), "worktree", "list", "--porcelain"], check=True, capture_output=True, text=True).stdout
        return [pathlib.Path(line[9:]).resolve() for line in said.splitlines() if line.startswith("worktree ")][1:]

    def left_by_hand(self, prefix="kd-end-", maker=None, project=None, days=0):
        """A copy as a run cut off leaves it: a folder of the temporary folder holding a worktree at `copy`, and the process that made it named."""
        folder = pathlib.Path(tempfile.mkdtemp(prefix=prefix)).resolve()
        self.addCleanup(shutil.rmtree, folder, ignore_errors=True)
        subprocess.run(["git", "-C", str(project or self.project), "worktree", "add", "-q", "--detach", str(folder / "copy"), "HEAD"], check=True, capture_output=True)
        if maker is not None:
            (folder / machinery.MAKER).write_text(f"{maker}\n", encoding="utf-8")
        if days:
            then = time.time() - days * 86400
            os.utime(folder, (then, then))
        return folder / "copy"

    def test_a_copy_is_taken_away_when_what_runs_in_it_fails_or_is_stopped(self):
        with self.assertRaises(RuntimeError), machinery.temporary_copy(self.machine, "HEAD", "kd-end-") as (copy, code, said):
            self.assertEqual(code, 0, said)
            self.assertEqual(self.copies(), [copy.resolve()])
            raise RuntimeError("the check failed")
        self.assertEqual(self.copies(), [])
        self.assertFalse(copy.parent.exists())
        if hasattr(signal, "SIGTERM") and os.name != "nt":
            before = signal.getsignal(signal.SIGTERM)
            with self.assertRaises(SystemExit), machinery.temporary_copy(self.machine, "HEAD", "kd-end-") as (copy, code, said):
                os.kill(os.getpid(), signal.SIGTERM)
                time.sleep(5)
            self.assertEqual(self.copies(), [], "stopped by a signal, as a session's command is ended")
            self.assertFalse(copy.parent.exists())
            self.assertIs(signal.getsignal(signal.SIGTERM), before, "the handler there was before is put back")

    def test_a_clean_copy_that_git_cannot_make_is_refused_in_a_sentence(self):
        with self.assertRaises(machinery.Refused) as said, machinery.clean_copy(self.machine, "no-such-commit"):
            pass
        self.assertIn("a clean copy of no-such-commit could not be made", str(said.exception))
        self.assertEqual(self.copies(), [])

    def test_a_copy_left_by_a_process_killed_while_it_stood_is_taken_away_by_the_next_and_said(self):
        child = ("import importlib.util, os, sys\n"
                 f"spec = importlib.util.spec_from_file_location('machinery', {str(HERE / 'machinery.py')!r})\n"
                 "machinery = importlib.util.module_from_spec(spec); spec.loader.exec_module(machinery)\n"
                 f"with machinery.temporary_copy(machinery.Machine({str(self.project)!r}), 'HEAD', 'kd-end-') as (copy, code, said):\n"
                 "    print(copy, flush=True)\n"
                 "    os._exit(9)\n")          # killed: nothing after runs, as with a signal no process can catch
        ran = subprocess.run([sys.executable, "-I", "-c", child], capture_output=True, text=True)
        self.assertEqual(ran.returncode, 9, ran.stderr)
        left = pathlib.Path(ran.stdout.strip()).resolve()
        self.addCleanup(shutil.rmtree, left.parent, ignore_errors=True)
        self.assertEqual(self.copies(), [left], "what the killed process left")
        said = io.StringIO()
        with machinery.temporary_copy(self.machine, "HEAD", "kd-clean-", out=said) as (copy, code, _said):
            self.assertEqual(self.copies(), [copy.resolve()])
        self.assertEqual(self.copies(), [])
        self.assertFalse(left.parent.exists())
        self.assertEqual(said.getvalue().count("\n"), 1, said.getvalue())
        self.assertIn(f"Taken away first, left by a run cut off before it could: 1 clean copy ({left.as_posix()})", said.getvalue())

    def test_a_copy_whose_maker_still_runs_another_naming_or_another_project_is_never_touched_and_a_registration_with_no_folder_is_pruned(self):
        running_ = subprocess.Popen([sys.executable, "-I", "-c", "import time; time.sleep(60)"])
        self.addCleanup(running_.wait)
        self.addCleanup(running_.kill)
        running = self.left_by_hand(maker=running_.pid)
        other_naming = self.left_by_hand(prefix="someone-else-", maker=999999999, days=3)
        elsewhere = repository(self.top / "elsewhere")
        other_project = self.left_by_hand(maker=999999999, project=elsewhere, days=3)
        self.addCleanup(subprocess.run, ["git", "-C", str(elsewhere), "worktree", "prune"])
        recent, unrecorded = self.left_by_hand(), self.left_by_hand(days=2)
        gone = self.left_by_hand(maker=999999999)
        shutil.rmtree(gone.parent)
        said = io.StringIO()
        with machinery.temporary_copy(self.machine, "HEAD", "kd-end-", out=said) as (copy, code, _said):
            self.assertEqual(sorted(self.copies()), sorted([running.resolve(), other_naming.resolve(), recent.resolve(), copy.resolve()]))
        self.assertEqual(self.copies(elsewhere), [other_project.resolve()])
        self.assertIn(f"1 clean copy ({unrecorded.as_posix()}), and 1 registration of a worktree whose folder was gone", said.getvalue())
        self.assertEqual(said.getvalue().count("\n"), 1)


class TheWorktrees(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-worktrees-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.owner = repository(self.top / "project")
        self.machine = machinery.Machine(self.owner)

    def test_the_exclude_line_is_added_once_after_whatever_the_repositorys_list_already_holds(self):
        exclude = self.owner / ".git" / "info" / "exclude"
        exclude.parent.mkdir(parents=True, exist_ok=True)
        exclude.write_bytes(b"*.tmp")           # no end of line after it
        machinery.exclude_building(self.machine)
        self.assertEqual(exclude.read_text(encoding="utf-8"), "*.tmp\n/building/\n")
        machinery.exclude_building(self.machine)
        self.assertEqual(exclude.read_text(encoding="utf-8"), "*.tmp\n/building/\n")

    def test_each_worktree_is_listed_with_its_branch_the_projects_own_first_and_the_builds_found_by_its_branch(self):
        place = machinery.worktree_place({"project": self.owner, "folder": self.owner / "planning" / "slice-001"})
        self.assertEqual(place, self.top / "project-builds" / "slice-001")
        subprocess.run(["git", "-C", str(self.owner), "worktree", "add", "-q", "-b", "build/slice-001", str(place), "main"], check=True, capture_output=True)
        found = machinery.worktrees(self.machine)
        self.assertEqual([(each["path"].resolve(), each["branch"]) for each in found],
                         [(self.owner, "refs/heads/main"), (place, "refs/heads/build/slice-001")])
        self.assertEqual(machinery.worktree_of({"branch": "build/slice-001"}, self.machine).resolve(), place)
        self.assertIsNone(machinery.worktree_of({"branch": "build/slice-002"}, self.machine))
        self.assertEqual(machinery.tracked_above(self.machine, place), None, "beside the project, in no folder git tracks")


# A made-up code host's tool: what it is asked is kept in calls.log, and it answers from the files of its folder (FAKE_GH).
GH = textwrap.dedent('''
    import json, os, pathlib, sys
    state = pathlib.Path(os.environ["FAKE_GH"])
    args = sys.argv[1:]
    with open(state / "calls.log", "a", encoding="utf-8") as log:
        log.write(json.dumps(args) + "\\n")
    def held(name, default):
        path = state / name
        return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default
    def option(name):
        return args[args.index(name) + 1] if name in args else None
    if args[:2] == ["pr", "checks"]:
        answers = held("checks.json", None)
        if answers is None:
            print(f"no checks reported on the '{args[2]}' branch", file=sys.stderr)
            sys.exit(1)
        print(json.dumps(answers[0]))
        if len(answers) > 1:
            (state / "checks.json").write_text(json.dumps(answers[1:]), encoding="utf-8")
    elif args[:2] == ["run", "view"]:
        refused = state / f"log-{option('--job')}.refused"
        if refused.is_file():
            print(refused.read_text(encoding="utf-8"), file=sys.stderr)
            sys.exit(1)
        print((state / f"log-{option('--job')}.txt").read_text(encoding="utf-8"))
    elif args[:2] == ["run", "rerun"]:
        print(f"Requested rerun of the failed jobs of run {args[2]}")
    elif args[0] == "api" and args[1].startswith("repos/{owner}/{repo}/check-runs/"):
        print(json.dumps(held("annotations-" + args[1].split("/")[4] + ".json", [])))
    elif args[0] == "api" and args[1].startswith("repos/{owner}/{repo}/actions/jobs/"):
        print(json.dumps(held("job-" + args[1].rsplit("/", 1)[1] + ".json", {"steps": [{"name": "Set up job", "conclusion": "success"}]})))
    else:
        print("made-up gh: no answer", file=sys.stderr)
        sys.exit(1)
''')


class TheChecksWatched(unittest.TestCase):
    """The pull request's checks, waited on until they settle: green only where each ran and passed, red with its failing lines kept, and a check
    that never ran run again once and never counted as a round."""

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-watched-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.dest, self.state = self.top / "records", self.top / "code-host"
        self.dest.mkdir()
        self.state.mkdir()
        (self.dest / machinery.OPENED).write_text(json.dumps({"url": "https://code.example/someone/till/pull/1", "branch": "build/slice-001", "head": "a" * 40}),
                                                  encoding="utf-8")
        (self.top / "gh.py").write_text(GH, encoding="utf-8")
        self.gh = (sys.executable, "-I", str(self.top / "gh.py"))
        self.machine = machinery.Machine(self.top, {**os.environ, "FAKE_GH": str(self.state)})
        self.addCleanup(setattr, machinery, "sleep", machinery.sleep)
        self.waited = []
        machinery.sleep = self.waited.append

    def watch(self, minutes=0):
        green, lines = machinery.watch({"made": self.dest}, self.machine, self.gh, minutes)
        return green, "\n".join(lines)

    def asked(self):
        return [json.loads(line) for line in (self.state / "calls.log").read_text(encoding="utf-8").splitlines()]

    def checks_answer(self, *answers):
        (self.state / "checks.json").write_text(json.dumps(list(answers)), encoding="utf-8")

    def never_ran(self, job, said=()):
        """The code host's job with no step run: cancelled before a runner took it, with the host's own annotations where `said` gives them."""
        (self.state / f"job-{job}.json").write_text(json.dumps({"id": int(job), "conclusion": "cancelled", "steps": [], "runner_name": ""}), encoding="utf-8")
        if said:
            (self.state / f"annotations-{job}.json").write_text(json.dumps([{"annotation_level": level, "message": words} for level, words in said]), encoding="utf-8")

    def test_the_checks_are_green_only_where_each_ran_and_passed(self):
        passed = [{"name": "check (ubuntu-latest)", "bucket": "pass", "link": "l"}, {"name": "check (macos-latest)", "bucket": "pass", "link": "l"}]
        self.checks_answer(passed)
        green, said = self.watch()
        self.assertTrue(green, said)
        self.assertIn("check (ubuntu-latest) passed, check (macos-latest) passed. Merging is the owner's", said)
        (self.state / "checks.json").unlink()
        green, said = self.watch()
        self.assertFalse(green, said)
        self.assertIn("no result is never green", said)
        self.checks_answer([{**passed[0], "bucket": "pending"}, passed[1]])
        green, said = self.watch()
        self.assertFalse(green, said)
        self.assertIn("1 checks still running", said)
        self.assertEqual([each["result"] for each in machinery.watched_lines(self.dest)], ["green", "none", "not settled"])

    def test_the_checks_are_waited_on_until_they_settle(self):
        self.checks_answer([{"name": "check", "bucket": "pending", "link": "l"}], [{"name": "check", "bucket": "pending", "link": "l"}], [{"name": "check", "bucket": "pass", "link": "l"}])
        green, said = self.watch(minutes=30)
        self.assertTrue(green, said)
        self.assertEqual(self.waited, [machinery.PAUSE, machinery.PAUSE])

    def test_a_red_check_keeps_its_failing_lines_and_a_head_watched_again_is_the_same_round(self):
        red = [{"name": "check (ubuntu-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/42"},
               {"name": "check (macos-latest)", "bucket": "pass", "link": "l"}]
        (self.state / "log-42.txt").write_text("check\tRun sh check.sh\ttill.py:1:1: F401 [*] `os` imported but unused\n", encoding="utf-8")
        self.checks_answer(red)
        green, said = self.watch()
        self.assertFalse(green, said)
        self.assertIn("round 1 of 3: check (ubuntu-latest) failed", said)
        self.assertIn("F401 [*] `os` imported but unused", (self.dest / "red-1.txt").read_text(encoding="utf-8"))
        self.assertIn("They are mended in the build's worktree", said)
        self.assertNotIn("conduct.py", said)
        self.checks_answer(red)
        self.assertIn("round 1 of 3", self.watch()[1], "a head watched again is the same round")
        self.assertIn(["run", "view", "--job", "42", "--log-failed"], self.asked())

    def test_a_check_that_never_ran_is_run_again_once_and_watched_again_and_no_round_is_counted(self):
        self.never_ran("51")
        ubuntu = {"name": "check (ubuntu-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/50"}
        self.checks_answer([ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "pending", "link": "https://code.example/someone/till/actions/runs/9/job/52"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/52"}])
        green, said = self.watch(minutes=1)
        self.assertTrue(green, said)
        self.assertIn("cancelled with no step run; that is the code host's or the workflow's, not the code's): run again once on the code host "
                      "(`gh run rerun 9 --failed`), and watched again", said)
        self.assertIn(["run", "rerun", "9", "--failed"], self.asked())
        self.assertFalse(list(self.dest.glob("red-*.txt")))
        self.assertEqual(machinery.watched_lines(self.dest)[-1]["run again"], ["check (macos-latest)"])

    def test_a_check_that_never_ran_twice_is_the_owners_and_no_round(self):
        self.never_ran("51", [("failure", "The job was not acquired by Runner of type hosted even after multiple attempts")])
        self.never_ran("53", [("failure", "The job was not acquired by Runner of type hosted even after multiple attempts")])
        ubuntu = {"name": "check (ubuntu-latest)", "bucket": "pass", "link": "https://code.example/someone/till/actions/runs/9/job/50"}
        self.checks_answer([ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/51"}],
                           [ubuntu, {"name": "check (macos-latest)", "bucket": "cancel", "link": "https://code.example/someone/till/actions/runs/9/job/53"}])
        green, said = self.watch(minutes=1)
        self.assertFalse(green, said)
        self.assertIn("The check check (macos-latest) never ran on the code host twice", said)
        self.assertIn("the code host says: The job was not acquired by Runner of type hosted even after multiple attempts", said)
        self.assertEqual(sum(1 for each in self.asked() if each[:2] == ["run", "rerun"]), 1)
        line = machinery.watched_lines(self.dest)[-1]
        self.assertEqual((line["result"], line.get("round")), ("never ran", None))

    def test_a_red_check_whose_log_cannot_be_fetched_says_so_and_whether_it_was_refused_or_is_not_there(self):
        failed = [{"name": "check (ubuntu-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/42"},
                  {"name": "check (macos-latest)", "bucket": "fail", "link": "https://code.example/someone/till/actions/runs/7/job/43"}]
        (self.state / "log-42.refused").write_text("failed to get run log: HTTP 403 Forbidden (https://results-receiver.actions.githubusercontent.com/x)", encoding="utf-8")
        (self.state / "log-43.refused").write_text("failed to get run log: 404 BlobNotFound", encoding="utf-8")
        self.checks_answer(failed)
        green, said = self.watch()
        self.assertFalse(green, said)
        red = (self.dest / "red-1.txt").read_text(encoding="utf-8")
        self.assertIn("NO LINES COULD BE FETCHED: the site the code host keeps its logs at refused this machine", red)
        self.assertIn("NO LINES COULD BE FETCHED: the code host keeps no log for this job (failed to get run log: 404 BlobNotFound)", red)

    def test_a_pull_request_never_opened_is_refused_in_a_sentence(self):
        (self.dest / machinery.OPENED).unlink()
        with self.assertRaises(machinery.Refused) as said:
            self.watch()
        self.assertIn("holds no opened.json: the pull request is opened first", str(said.exception))


if __name__ == "__main__":
    unittest.main()
