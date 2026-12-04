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


if __name__ == "__main__":
    unittest.main()
