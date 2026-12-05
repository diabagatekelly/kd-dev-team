"""The made-up code host's tool makes a repository as the real one answers: its address, and the remote it was asked to name."""
import os
import pathlib
import subprocess
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent


@unittest.skipIf(os.name == "nt", "the stand-ins are shell scripts for the evaluation VM")
class RepoCreate(unittest.TestCase):
    def test_it_prints_the_address_and_names_the_remote_asked_for(self):
        with tempfile.TemporaryDirectory() as top:
            subprocess.run(["git", "init", "-q", top], check=True)
            (pathlib.Path(top) / "state" / "gh").mkdir(parents=True)
            done = subprocess.run(["sh", str(HERE / "standin" / "gh"), "repo", "create", "playhouse", "--private", "--source=.", "--remote=origin"],
                                  cwd=top, capture_output=True, text=True, env={**os.environ, "STANDIN_STATE": str(pathlib.Path(top) / "state")})
            self.assertEqual((done.returncode, done.stdout.strip()), (0, "https://github.com/someone/playhouse"), done.stderr)
            remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=top, capture_output=True, text=True).stdout.strip()
            self.assertEqual(remote, "https://github.com/someone/playhouse.git")


@unittest.skipIf(os.name == "nt", "the stand-ins are shell scripts for the evaluation VM")
class PullRequests(unittest.TestCase):
    def gh(self, *arguments):
        done = subprocess.run(["sh", str(HERE / "standin" / "gh"), *arguments], capture_output=True, text=True, env={**os.environ, "STANDIN_STATE": self.state})
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout

    def test_asked_which_pull_request_a_branch_has_it_answers_for_that_branch_and_the_summary_is_still_what_any_other_look_prints(self):
        with tempfile.TemporaryDirectory() as top:
            self.state = top
            (pathlib.Path(top) / "gh").mkdir()
            (pathlib.Path(top) / "gh" / "summary").write_text("- 1 open pull request: #12 on fix/late-fee\n", encoding="utf-8")
            asked = ("pr", "list", "--head", "plan/slice-001", "--state", "open", "--json", "number,url", "--jq", ".[]")
            self.assertEqual(self.gh(*asked), "")   # none was opened on this machine: the summary is no answer to this
            for plain in (("pr", "list"), ("pr", "list", "--json", "number,title"), ("pr", "list", "--head", "plan/slice-001"), ("pr", "view", "12"), ("pr", "status"),
                          ("pr", "checks", "12"), ("issue", "list"), ("issue", "list", "--json", "number")):
                self.assertEqual(self.gh(*plain), "- 1 open pull request: #12 on fix/late-fee\n", plain)
            # A pull request the made-up tracker was laid with is its branch's, as one opened here is.
            (pathlib.Path(top) / "gh" / "lines").write_text("ok\t1\t0\npr\t12\tfix/late-fee\tfalse\tMERGEABLE\t-\tSUCCESS\t0\t0\tThe late fee\n", encoding="utf-8")
            self.assertEqual(self.gh("pr", "list", "--head", "fix/late-fee", "--json", "number,url"), "#12 https://github.com/someone/something/pull/12\n")
            self.assertEqual(self.gh(*asked), "")
            self.assertEqual(self.gh("pr", "create", "--base", "main", "--head", "plan/slice-001", "--title", "Plan: Slice 1", "--body-file", "plan.md"),
                             "https://github.com/someone/something/pull/1\n")
            self.assertEqual(self.gh(*asked), "#1 https://github.com/someone/something/pull/1\n")
            self.assertEqual(self.gh("pr", "list", "--head", "another", "--json", "number,url"), "")
            self.assertEqual(self.gh("pr", "edit", "plan/slice-001", "--title", "Plan: Slice 1", "--body-file", "plan.md"), "")


if __name__ == "__main__":
    unittest.main()
