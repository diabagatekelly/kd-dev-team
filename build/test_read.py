"""The build's one reader: the cold copy it is given, its findings read back and the command that checks them, its session command, and what
its session is held to: the code host's and cloud accounts' sign-ins left out of its environment, a lock held while it runs, and its record read
afterwards for what it named outside the build's worktree. Real git and real processes; no model is started. No model, no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("read", HERE / "read.py")
reader = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(reader)
FINDING = {"place": "playhouse/renewal.py:12", "meets": "a renewal is recorded twice", "command": "python3 -c 'renew twice'", "ran": True, "grave": True}


def record(*calls):
    """A record of the model's command, one tool call an event, as its stream writes them."""
    return "".join(json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": given}]}}) + "\n"
                   for name, given in calls)


class Apart(unittest.TestCase):
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="kd-sessions-", dir=pathlib.Path.home())).resolve()     # outside the system's temporary folder
        self.addCleanup(shutil.rmtree, self.top, True)
        self.worktree, self.folder = self.top / "project-builds" / "slice-001", self.top / "session"
        self.worktree.mkdir(parents=True)
        self.folder.mkdir()


class TheColdCopy(Apart):
    def git(self, *arguments, where=None):
        return subprocess.run(["git", "-C", str(where or self.worktree), *arguments], check=True, capture_output=True, text=True).stdout.strip()

    def test_it_holds_the_project_as_it_stands_without_the_plan_the_builds_folder_the_history_or_a_remote(self):
        self.git("init", "-q", "-b", "main")
        for name, value in (("user.email", "someone@example.org"), ("user.name", "Someone"), ("core.autocrlf", "false")):
            self.git("config", name, value)
        self.git("remote", "add", "origin", "https://github.com/someone/something.git")
        files = {"playhouse/__init__.py": "NAME = 'playhouse'\n", "README.md": "# The playhouse\n", "planning/slice-001/004_slice.md": "# A slice\n",
                 ".kd/entries.json": "{}\n", ".gitignore": "/data/\n"}
        for name, text in files.items():
            (self.worktree / name).parent.mkdir(parents=True, exist_ok=True)
            (self.worktree / name).write_text(text, encoding="utf-8")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "A start")
        for name, text in (("playhouse/later.py", "LATER = 1\n"), ("data/kept.json", "{}"), ("building/slice-001/notes.md", "a note\n")):
            (self.worktree / name).parent.mkdir(parents=True, exist_ok=True)
            (self.worktree / name).write_text(text, encoding="utf-8")
        read = {"project": self.worktree, "planning": self.worktree / "planning"}
        dest = self.top / "cold"
        held = reader.cold(read, dest)
        self.assertEqual(sorted(held), [".gitignore", ".kd/entries.json", "README.md", "playhouse/__init__.py", "playhouse/later.py"],
                         "what git does not ignore, committed or not, but the planning folder and the build's records")
        log = self.git("log", "--all", "--format=%s", where=dest).splitlines()
        self.assertEqual(log, ["The project as a stranger is given it"], "one commit and no history")
        self.assertEqual(self.git("remote", where=dest), "", "no remote")
        self.assertEqual(self.git("status", "--porcelain", where=dest), "")
        self.assertNotIn("someone@example.org", self.git("log", "--format=%ae %ce", where=dest))
        with self.assertRaises(reader.Refused) as said:
            reader.cold(read, dest)
        self.assertIn("holds something already", str(said.exception))


class TheFindings(Apart):
    def file(self, name, lines):
        path = self.top / name
        path.write_text("".join((each if isinstance(each, str) else json.dumps(each)) + "\n" for each in lines), encoding="utf-8")
        return path

    def reading(self, *arguments):
        said = io.StringIO()
        return reader.main([str(each) for each in arguments], said), said.getvalue()

    def test_findings_as_asked_are_counted_and_an_empty_file_is_no_finding(self):
        code, said = self.reading("findings", self.file("security.jsonl", [FINDING, {**FINDING, "command": "", "ran": False, "grave": False}]))
        self.assertEqual((code, said.strip()), (0, "2 findings, 1 grave, 1 run."))
        self.assertEqual(self.reading("findings", self.file("code.jsonl", []))[1].strip(), "0 findings, 0 grave, 0 run.")

    def test_a_finding_not_of_the_form_is_refused_with_its_line_and_why(self):
        for line, words in (({**FINDING, "ran": "yes"}, "line 1: \"ran\" is not true or false"), ({**FINDING, "says": "x"}, "\"says\" is no key"),
                            ({k: v for k, v in FINDING.items() if k != "grave"}, "it has no \"grave\""), ({**FINDING, "place": " "}, "\"place\" is empty"),
                            ({**FINDING, "command": ""}, "\"ran\" is true and \"command\" is empty"), ("[1]", "it is not an object")):
            with self.subTest(words=words):
                code, said = self.reading("findings", self.file("f.jsonl", [line]))
                self.assertEqual(code, 1, said)
                self.assertIn(words, said)

    def test_a_command_not_written_as_asked_is_answered_with_the_usage(self):
        self.assertEqual(self.reading("items", "planning/slice-001")[0], 2)
        self.assertEqual(self.reading()[0], 2)

    def test_the_readers_text_names_this_script_and_its_command_and_every_place_it_has(self):
        text = reader.TEXT.read_text(encoding="utf-8")
        self.assertIn("python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl", text)
        self.assertEqual(reader.marks(text), ["helper", "out", "outside", "scripts"])

    def test_the_looking_readers_text_names_the_same_check_and_its_browser_and_ends_as_the_cold_ones_does(self):
        text = reader.TEXTS["looking"].read_text(encoding="utf-8")
        self.assertEqual(reader.TEXTS["cold"], reader.TEXT)
        self.assertIn("python3 -I [[scripts]]/read.py findings [[out]]/findings.jsonl", text)
        self.assertEqual(reader.marks(text), ["browser", "out", "scripts"])
        self.assertTrue(text.startswith("You are looking at a product you have never seen, at a phone's width"))
        self.assertIn("it is also true where text a person relies on is shown wrong or in part", text)
        self.assertIn("never by a name or a port", text)


class TheSessionCommand(unittest.TestCase):
    def test_its_file_tools_write_under_the_worktree_alone_and_it_names_no_variable_of_a_shell(self):
        folder = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(lambda: folder.rmdir())
        said = reader.session_command(folder)
        self.assertIn(reader.edit_rule(folder), said)
        self.assertTrue(reader.edit_rule(folder).endswith(f"{folder.name}/**)"))
        self.assertTrue(reader.edit_rule(folder).startswith("Edit(//"))
        self.assertIn("--permission-mode dontAsk", said)
        self.assertIn("--allowed-tools=Bash,Read,Glob,Grep,Edit(", said)
        self.assertIn("--tools=Bash,Read,Write,Edit,Glob,Grep", said)
        self.assertNotIn("$", said, "the model is handed in the environment: no shell's variable, which Windows' shell does not read")
        self.assertNotIn("max-budget", said)

    def test_a_windows_drive_is_written_by_its_letter(self):
        with mock.patch.object(reader.pathlib.Path, "resolve", lambda self: self), mock.patch.object(reader.pathlib.Path, "as_posix", lambda self: "C:/Work/shop-builds/slice-001"):
            self.assertEqual(reader.edit_rule("C:/Work/shop-builds/slice-001"), "Edit(//c/Work/shop-builds/slice-001/**)")


class Withheld(Apart):
    OWNERS = {"HOME": "/home/someone", "PATH": "/usr/bin", "GH_TOKEN": "ghp_made_up", "GITHUB_TOKEN": "made-up", "SSH_AUTH_SOCK": "/tmp/agent",
              "AWS_ACCESS_KEY_ID": "AKIAMADEUP", "AWS_PROFILE": "work", "GOOGLE_APPLICATION_CREDENTIALS": "/home/someone/key.json",
              "AZURE_CLIENT_SECRET": "made-up", "KD_MODEL": "claude-opus-5-5", "KD_SESSION": "read-1"}

    def test_the_code_hosts_and_the_clouds_sign_ins_are_left_out_and_their_tools_pointed_at_empty_ones_of_the_session(self):
        given = reader.withheld(self.OWNERS, self.folder, self.worktree)
        for name in ("GH_TOKEN", "GITHUB_TOKEN", "SSH_AUTH_SOCK", "AWS_ACCESS_KEY_ID", "AWS_PROFILE", "GOOGLE_APPLICATION_CREDENTIALS", "AZURE_CLIENT_SECRET"):
            self.assertNotIn(name, given)
        empty = self.folder / reader.EMPTY
        self.assertEqual(given["GH_CONFIG_DIR"], str(empty / "gh"))
        self.assertEqual((given["AWS_CONFIG_FILE"], given["AWS_SHARED_CREDENTIALS_FILE"]), (str(empty / "aws-config"), str(empty / "aws-credentials")))
        self.assertEqual((given["CLOUDSDK_CONFIG"], given["AZURE_CONFIG_DIR"]), (str(empty / "gcloud"), str(empty / "azure")))
        self.assertEqual(list((empty / "gh").iterdir()), [])
        self.assertEqual((empty / "aws-credentials").read_text(encoding="utf-8"), "")
        self.assertEqual((given["HOME"], given["PATH"], given["KD_SESSION"]), ("/home/someone", "/usr/bin", "read-1"), "the rest is the owner's, home and all")
        self.assertEqual(given["ANTHROPIC_MODEL"], "claude-opus-5-5", "the model, named for the model's own command")
        self.assertEqual(given[reader.WORKTREE], str(self.worktree))
        self.assertIn("GH_TOKEN", self.OWNERS, "the environment handed in is left as it was")

    def test_a_model_signed_in_through_a_cloud_keeps_that_clouds_sign_in(self):
        bedrock = reader.withheld({**self.OWNERS, "CLAUDE_CODE_USE_BEDROCK": "1"}, self.folder)
        self.assertEqual((bedrock["AWS_ACCESS_KEY_ID"], bedrock["AWS_PROFILE"]), ("AKIAMADEUP", "work"))
        self.assertNotIn("AWS_CONFIG_FILE", bedrock)
        self.assertNotIn("GH_TOKEN", bedrock)
        vertex = reader.withheld({**self.OWNERS, "CLAUDE_CODE_USE_VERTEX": "1"}, self.folder)
        self.assertEqual(vertex["GOOGLE_APPLICATION_CREDENTIALS"], "/home/someone/key.json")
        self.assertNotIn("CLOUDSDK_CONFIG", vertex)
        self.assertNotIn("AWS_ACCESS_KEY_ID", vertex)

    def test_the_seam_hands_its_session_the_withheld_environment(self):
        seen = []
        started = lambda line, project, environ, out, minutes, given=None: (seen.append((environ, given, minutes)), (0, 1.0, 1.0))[1]     # noqa: E731
        with mock.patch.object(reader, "run_session", started):
            self.assertEqual(reader.session("a session", self.worktree, self.OWNERS, folder=self.folder / "read", given="text", minutes=5), (0, 1.0))
        environ, given, minutes = seen[0]
        self.assertNotIn("GH_TOKEN", environ)
        self.assertNotIn("SSH_AUTH_SOCK", environ)
        self.assertEqual((environ[reader.WORKTREE], given, minutes), (str(self.worktree), "text", 5))

    def test_with_no_folder_the_seam_runs_its_line_in_the_projects_folder_with_its_environment(self):
        line = f'"{sys.executable}" -I -c "import os, sys; sys.exit(int(os.environ[\'KD_STEP\']) + len(os.listdir(\'.\')))"'
        with tempfile.TemporaryDirectory() as here:
            code, seconds = reader.session(line, here, {**os.environ, "KD_STEP": "3"})
        self.assertEqual(code, 3)
        self.assertGreaterEqual(seconds, 0)


class ARealSession(Apart):
    def test_a_real_session_holds_its_lock_while_it_runs_is_given_its_text_and_says_when_it_ended(self):
        line = [sys.executable, "-c", "import pathlib, sys; print(pathlib.Path(sys.argv[1], 'session.lock').is_file(), sys.stdin.read())", str(self.folder)]
        code, _seconds, _wall = reader.run_session(line, self.top, dict(os.environ), self.folder, 1, given="the text")
        self.assertEqual(code, 0)
        self.assertEqual((self.folder / "record.jsonl").read_text(encoding="utf-8").strip(), "True the text")
        held = reader.hold(reader.LIVE, self.folder)
        self.assertIsNotNone(held, "ended, nothing holds its lock")
        held.close()
        self.assertEqual(json.loads((self.folder / reader.ENDED).read_text(encoding="utf-8"))["code"], 0)
        self.assertEqual(json.loads((self.folder / reader.BEGAN).read_text(encoding="utf-8"))["minutes"], 1)


class Outside(Apart):
    def test_what_a_session_named_outside_its_worktree_is_kept_and_what_it_changed_there_told_apart(self):
        began = time.time() - 60
        old, new = self.top / "elsewhere" / "old.txt", self.top / "elsewhere" / "new.txt"
        old.parent.mkdir()
        old.write_text("there before\n", encoding="utf-8")
        os.utime(old, (began - 3600, began - 3600))
        new.write_text("written by the session\n", encoding="utf-8")
        inside, temporary = self.worktree / "src" / "app.py", pathlib.Path(tempfile.gettempdir()) / "kd-scratch.txt"
        found = reader.outside(record(("Edit", {"file_path": str(inside)}), ("Write", {"file_path": str(new)}),
                                      ("Bash", {"command": f"cat {old.as_posix()} && ls {temporary.as_posix()}"}), ("Bash", {"command": "sudo apt-get install -y jq"}),
                                      ("Read", {"file_path": "/etc/hosts"})),
                               [self.worktree, tempfile.gettempdir()], began)
        named = {each["path"]: each["by"] for each in found["named"]}
        self.assertEqual(named, {new.resolve().as_posix(): "Write", old.resolve().as_posix(): "Bash"}, "the worktree, the temporary folder and a read are left out")
        self.assertEqual(found["sudo"], ["sudo apt-get install -y jq"])
        self.assertEqual(found["changed"], [new.resolve().as_posix()], "a path only named, and not changed since the session began, is not said")

    def test_it_is_kept_in_the_sessions_folder_only_where_something_was_named(self):
        out = self.worktree / "building" / "slice-001" / "read" / "1" / "session"
        out.mkdir(parents=True)
        (out / "record.jsonl").write_text(record(("Edit", {"file_path": str(self.worktree / "a.py")})), encoding="utf-8")
        reader.keep_outside(out, self.worktree, {}, time.time() - 60)
        self.assertFalse((out / reader.OUTSIDE).exists())
        named = self.top / "named.txt"
        named.write_text("x\n", encoding="utf-8")
        (out / "record.jsonl").write_text(record(("Bash", {"command": f"cat {named.as_posix()}"})), encoding="utf-8")
        reader.keep_outside(out, self.worktree, {}, time.time() - 60)
        self.assertEqual(json.loads((out / reader.OUTSIDE).read_text(encoding="utf-8"))["named"], [{"path": named.resolve().as_posix(), "by": "Bash"}])


if __name__ == "__main__":
    unittest.main()
