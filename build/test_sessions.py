"""What a session of the build is held to, by the scripts that start it: the code host's and cloud accounts' sign-ins left out of its environment,
and its record read afterwards for what it named outside the build's worktree. Guards and a look, not a lock: no session is started here. No model,
no cost.

    python3 -I -m unittest -q
"""
import importlib.util
import json
import os
import pathlib
import shutil
import tempfile
import time
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


conduct = _load("conduct")
sessions, planner = conduct.sessions, conduct.requesting.planner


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


class Withheld(Apart):
    OWNERS = {"HOME": "/home/someone", "PATH": "/usr/bin", "GH_TOKEN": "ghp_made_up", "GITHUB_TOKEN": "made-up", "SSH_AUTH_SOCK": "/tmp/agent",
              "AWS_ACCESS_KEY_ID": "AKIAMADEUP", "AWS_PROFILE": "work", "GOOGLE_APPLICATION_CREDENTIALS": "/home/someone/key.json",
              "AZURE_CLIENT_SECRET": "made-up", "KD_MODEL": "claude-sonnet-5-5", "KD_SESSION": "step-1"}

    def test_the_code_hosts_and_the_clouds_sign_ins_are_left_out_and_their_tools_pointed_at_empty_ones_of_the_session(self):
        given = sessions.withheld(self.OWNERS, self.folder, self.worktree)
        for name in ("GH_TOKEN", "GITHUB_TOKEN", "SSH_AUTH_SOCK", "AWS_ACCESS_KEY_ID", "AWS_PROFILE", "GOOGLE_APPLICATION_CREDENTIALS", "AZURE_CLIENT_SECRET"):
            self.assertNotIn(name, given)
        empty = self.folder / sessions.EMPTY
        self.assertEqual(given["GH_CONFIG_DIR"], str(empty / "gh"))
        self.assertEqual((given["AWS_CONFIG_FILE"], given["AWS_SHARED_CREDENTIALS_FILE"]), (str(empty / "aws-config"), str(empty / "aws-credentials")))
        self.assertEqual((given["CLOUDSDK_CONFIG"], given["AZURE_CONFIG_DIR"]), (str(empty / "gcloud"), str(empty / "azure")))
        self.assertEqual(list((empty / "gh").iterdir()), [])
        self.assertEqual((empty / "aws-credentials").read_text(encoding="utf-8"), "")
        self.assertEqual((given["HOME"], given["PATH"], given["KD_SESSION"]), ("/home/someone", "/usr/bin", "step-1"), "the rest is the owner's, home and all")
        self.assertEqual(given["ANTHROPIC_MODEL"], "claude-sonnet-5-5", "the model of its kind, named for the model's own command")
        self.assertEqual(given[sessions.WORKTREE], str(self.worktree))
        self.assertIn("GH_TOKEN", self.OWNERS, "the environment handed in is left as it was")

    def test_a_model_signed_in_through_a_cloud_keeps_that_clouds_sign_in(self):
        bedrock = sessions.withheld({**self.OWNERS, "CLAUDE_CODE_USE_BEDROCK": "1"}, self.folder)
        self.assertEqual((bedrock["AWS_ACCESS_KEY_ID"], bedrock["AWS_PROFILE"]), ("AKIAMADEUP", "work"))
        self.assertNotIn("AWS_CONFIG_FILE", bedrock)
        self.assertNotIn("GH_TOKEN", bedrock)
        vertex = sessions.withheld({**self.OWNERS, "CLAUDE_CODE_USE_VERTEX": "1"}, self.folder)
        self.assertEqual(vertex["GOOGLE_APPLICATION_CREDENTIALS"], "/home/someone/key.json")
        self.assertNotIn("CLOUDSDK_CONFIG", vertex)
        self.assertNotIn("AWS_ACCESS_KEY_ID", vertex)

    def test_each_seam_that_starts_a_session_hands_it_the_withheld_environment(self):
        seen = []
        (self.folder / "read").mkdir()
        started = lambda line, project, environ, out, minutes, given=None: (seen.append(environ), (0, 1.0, 1.0))[1]     # noqa: E731
        with mock.patch.object(sessions, "session", started), mock.patch.object(planner.sessions, "session", started):
            conduct.session("a session", self.worktree, self.OWNERS, folder=self.folder / "build", given="text", minutes=5)
            conduct.reading_session({"folder": str(self.worktree)}, {**self.OWNERS, sessions.WORKTREE: str(self.worktree)}, "text", 5, self.folder / "read")
            planner.run_session("a session", self.worktree, self.OWNERS, self.folder / "plan", 5, "text")
        self.assertEqual(len(seen), 3)
        for environ in seen:
            self.assertNotIn("GH_TOKEN", environ)
            self.assertNotIn("SSH_AUTH_SOCK", environ)
            self.assertEqual(environ[sessions.WORKTREE], str(self.worktree))


class Outside(Apart):
    def test_what_a_session_named_outside_its_worktree_is_kept_and_what_it_changed_there_told_apart(self):
        began = time.time() - 60
        old, new = self.top / "elsewhere" / "old.txt", self.top / "elsewhere" / "new.txt"
        old.parent.mkdir()
        old.write_text("there before\n", encoding="utf-8")
        os.utime(old, (began - 3600, began - 3600))
        new.write_text("written by the session\n", encoding="utf-8")
        inside, temporary = self.worktree / "src" / "app.py", pathlib.Path(tempfile.gettempdir()) / "kd-scratch.txt"
        found = sessions.outside(record(("Edit", {"file_path": str(inside)}), ("Write", {"file_path": str(new)}),
                                        ("Bash", {"command": f"cat {old.as_posix()} && ls {temporary.as_posix()}"}), ("Bash", {"command": "sudo apt-get install -y jq"}),
                                        ("Read", {"file_path": "/etc/hosts"})),
                                 [self.worktree, tempfile.gettempdir()], began)
        named = {each["path"]: each["by"] for each in found["named"]}
        self.assertEqual(named, {new.resolve().as_posix(): "Write", old.resolve().as_posix(): "Bash"}, "the worktree, the temporary folder and a read are left out")
        self.assertEqual(found["sudo"], ["sudo apt-get install -y jq"])
        self.assertEqual(found["changed"], [new.resolve().as_posix()], "a path only named, and not changed since the session began, is not said")

    def test_it_is_kept_in_the_sessions_folder_only_where_something_was_named_and_said_only_where_something_changed(self):
        made = self.worktree / "building" / "slice-001"
        out = made / "sessions" / "step-1"
        out.mkdir(parents=True)
        (out / "record.jsonl").write_text(record(("Edit", {"file_path": str(self.worktree / "a.py")})), encoding="utf-8")
        sessions.keep_outside(out, self.worktree, {}, time.time() - 60)
        self.assertFalse((out / sessions.OUTSIDE).exists())
        self.assertEqual(sessions.changed_outside(made), [])
        named = self.top / "named.txt"
        named.write_text("x\n", encoding="utf-8")
        os.utime(named, (1, 1))
        (out / "record.jsonl").write_text(record(("Bash", {"command": f"cat {named.as_posix()}"})), encoding="utf-8")
        sessions.keep_outside(out, self.worktree, {}, time.time() - 60)
        self.assertEqual(json.loads((out / sessions.OUTSIDE).read_text(encoding="utf-8"))["named"], [{"path": named.resolve().as_posix(), "by": "Bash"}])
        self.assertEqual(sessions.changed_outside(made), [], "named and unchanged: kept, and said to nobody")
        os.utime(named, None)
        sessions.keep_outside(out, self.worktree, {}, time.time() - 60)
        self.assertEqual(sessions.changed_outside(made), [{"session": "sessions/step-1", "path": named.resolve().as_posix()}])


if __name__ == "__main__":
    unittest.main()
