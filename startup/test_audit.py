"""The audit record: kept only where the user said so for the session, inside the VM, and fetched by them."""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import unittest

from standin_machine import Machine

HERE = pathlib.Path(__file__).resolve().parent
SAID = [
    {"type": "user", "sessionId": "s1", "timestamp": "2026-12-01T10:00:00Z", "message": {"role": "user", "content": "what's next"}},
    {"type": "assistant", "sessionId": "s1", "timestamp": "2026-12-01T10:00:05Z", "message": {
        "id": "m1", "model": "claude-sonnet-5-5", "usage": {"input_tokens": 10, "cache_read_input_tokens": 90, "output_tokens": 7},
        "content": [{"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": 'sh "/p/startup/stage.sh" report'}}]}},
    # The same message again, as a conversation's file carries it: counted once.
    {"type": "assistant", "sessionId": "s1", "timestamp": "2026-12-01T10:00:06Z", "message": {
        "id": "m1", "model": "claude-sonnet-5-5", "usage": {"input_tokens": 10, "cache_read_input_tokens": 90, "output_tokens": 7},
        "content": [{"type": "tool_use", "id": "t1", "name": "Bash", "input": {"command": 'sh "/p/startup/stage.sh" report'}}]}},
    {"type": "user", "sessionId": "s1", "timestamp": "2026-12-01T10:00:07Z", "message": {
        "role": "user", "content": [{"type": "tool_result", "tool_use_id": "t1", "content": "ok"}]}},
    {"type": "cost-state", "totalCostUSD": 0.25},
]


def conversation(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(line) for line in SAID) + "\nnot a line of it\n", encoding="utf-8")
    return path


class Inside(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.inside_vm()
        self.machine.repository()
        self.kept = self.machine.root / ".kd-dev-team" / "audit"
        self.said = conversation(self.machine.root / "said" / "abc.jsonl")

    def audit(self, *args, given=None):
        if given is None:
            return self.machine.run("audit.sh", *args)
        return self.machine.run("audit.sh", *args, given=json.dumps(given))

    def end_of_turn(self):
        return self.audit("keep", given={"session_id": "abc", "transcript_path": self.said.as_posix(), "hook_event_name": "Stop"})

    def test_with_no_answer_nothing_is_kept_and_the_report_says_to_ask(self):
        self.assertEqual(self.end_of_turn().stdout, "")
        self.assertFalse(self.kept.exists())
        said = self.machine.run("report.sh").stdout
        self.assertIn("\nRecord\n- no record of this session is kept", said)
        self.assertIn("Ask the user at the start of every session", said)
        self.assertIn('audit.sh" on', said)

    def test_where_the_record_cannot_be_kept_on_is_refused_and_none_is_kept(self):
        # Met in decision 76's pilot: a home the session's shell could not write.
        self.kept.parent.mkdir(parents=True, exist_ok=True)
        self.kept.write_text("in the way\n", encoding="utf-8")
        done = self.audit("on")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED: the record's folder", done.stdout)
        self.assertIn("- no record of this session is kept", self.audit("state").stdout)

    def test_on_keeps_the_conversation_at_the_end_of_every_turn(self):
        said = self.audit("on").stdout
        self.assertIn("audit: on for this session", said)
        # The owner, 2026-12-01: turned on, it did not say where a record goes or when that is asked.
        self.assertIn("asked once on their own machine", said)
        self.assertIn("nothing leaves the VM before that", said)
        self.end_of_turn()
        self.assertEqual((self.kept / "transcripts" / "abc.jsonl").read_text(encoding="utf-8"), self.said.read_text(encoding="utf-8"))
        self.assertIn("- a record of this session is kept", self.audit("state").stdout)

    def test_what_the_session_handed_to_others_is_kept_beside_it(self):
        conversation(self.machine.root / "said" / "abc" / "subagents" / "one.jsonl")
        self.audit("on")
        self.end_of_turn()
        self.assertTrue((self.kept / "transcripts" / "abc" / "subagents" / "one.jsonl").is_file())

    def test_a_new_session_is_off_again(self):
        self.audit("on")
        self.audit("start")
        self.end_of_turn()
        self.assertFalse((self.kept / "transcripts" / "abc.jsonl").exists())
        self.assertIn("- no record of this session is kept", self.audit("state").stdout)

    def test_off_drops_what_this_session_had_kept_and_no_other(self):
        self.audit("on")
        earlier = conversation(self.kept / "transcripts" / "earlier.jsonl")
        self.end_of_turn()
        self.assertIn("audit: off", self.audit("off").stdout)
        self.assertFalse((self.kept / "transcripts" / "abc.jsonl").exists())
        self.assertTrue(earlier.is_file())
        self.end_of_turn()
        self.assertFalse((self.kept / "transcripts" / "abc.jsonl").exists())

    def test_any_other_word_is_refused(self):
        done = self.audit("maybe")
        self.assertEqual(done.returncode, 3)
        self.assertIn("REFUSED", done.stdout)

    def test_a_place_is_not_named_and_nothing_is_fetched_from_inside(self):
        for words in (("to", "somewhere"), ("fetch",)):
            done = self.audit(*words)
            self.assertEqual(done.returncode, 3, done.stdout)
            self.assertIn("the user's own machine", done.stdout)

    def test_the_record_is_read_a_session_a_block(self):
        self.audit("on")
        self.end_of_turn()
        # By the reader itself: the test machine's tools are links, and a linked Python does not start on Windows.
        said = subprocess.run([sys.executable, "-I", str(HERE / "audit_read.py"), str(self.kept / "transcripts")],
                              capture_output=True, text=True, encoding="utf-8").stdout
        self.assertIn("1 conversations under", said)
        self.assertIn("asked 1 times; the model answered 1 times (claude-sonnet-5-5 1)", said)
        self.assertIn("tools: Bash 1", said)
        self.assertIn("the plugin's scripts: stage.sh report 1", said)
        self.assertIn("tokens: 100 read, 7 written; cost recorded: $0.25", said)
        self.assertIn("1 lines could not be read", said)


class Outside(unittest.TestCase):
    def setUp(self):
        self.machine = Machine(self)
        self.machine.repository()
        self.name = self.machine.run("machine.sh", "name").stdout.strip()
        self.machine.vm_tool(vms=[self.name])
        conversation(self.machine.state / "sbx" / "cp" / "transcripts" / "abc.jsonl")

    def audit(self, *args):
        return self.machine.run("audit.sh", *args)

    def end_of_turn(self, **env):
        said = conversation(self.machine.root / "said" / "here.jsonl")
        return self.machine.run("audit.sh", "keep", env_=env or None,
                                given=json.dumps({"session_id": "here", "transcript_path": said.as_posix(), "hook_event_name": "Stop"}))

    def test_on_the_users_own_machine_a_record_is_kept_there_a_project_apart(self):
        # Decision 79: the project is planned on the user's own machine, and its record is kept there.
        kept = self.machine.root / ".kd-dev-team" / "audit-of" / self.name
        self.assertIn("Ask the user at the start of every session", self.audit("state").stdout)
        said = self.audit("on").stdout
        self.assertIn("audit: on for this session", said)
        self.assertIn("goes nowhere else until the user asks", said)
        self.end_of_turn()
        self.assertTrue((kept / "transcripts" / "here.jsonl").is_file())
        self.assertIn("- a record of this session is kept", self.audit("state").stdout)
        # Another project on the same machine is not recorded by this one's yes.
        other = self.machine.root / "another"
        other.mkdir()
        self.assertIn("- no record of this session is kept", self.machine.run("audit.sh", "state", cwd=other).stdout)

    def test_what_was_kept_here_is_fetched_with_what_the_vm_holds(self):
        place = self.machine.root / "records"
        self.audit("to", place.as_posix())
        self.audit("on")
        self.end_of_turn()
        done = self.audit("fetch")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("2 conversations in", done.stdout)
        for name in ("here.jsonl", "abc.jsonl"):
            self.assertTrue((place / self.machine.project.name / "transcripts" / name).is_file(), name)

    def test_with_no_vm_tool_what_was_kept_here_is_still_fetched(self):
        machine = Machine(self)
        machine.repository()
        machine.run("audit.sh", "to", (machine.root / "records").as_posix())
        machine.run("audit.sh", "on")
        said = conversation(machine.root / "said" / "here.jsonl")
        machine.run("audit.sh", "keep", given=json.dumps({"transcript_path": said.as_posix()}))
        done = machine.run("audit.sh", "fetch")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("1 conversations in", done.stdout)

    def test_a_second_readers_session_neither_ends_the_record_nor_is_kept(self):
        # The owner's own session, 2026-12-03: the first second reader's start switched the record off.
        self.audit("on")
        self.machine.run("audit.sh", "start", env_={"KD_READER_SESSION": "1"})
        self.assertIn("- a record of this session is kept", self.audit("state").stdout)
        self.end_of_turn(KD_READER_SESSION="1")
        self.assertFalse((self.machine.root / ".kd-dev-team" / "audit-of" / self.name / "transcripts" / "here.jsonl").exists())
        # A session of the user's own still starts with no record kept.
        self.audit("start")
        self.assertIn("- no record of this session is kept", self.audit("state").stdout)

    def test_with_no_place_named_nothing_is_fetched_and_the_report_says_to_ask(self):
        done = self.audit("fetch")
        self.assertEqual(done.returncode, 3)
        self.assertIn("nowhere is named for audit records", done.stdout)
        self.assertIn("- nowhere is named yet for audit records", self.machine.run("report.sh").stdout)

    def test_fetched_to_a_folder_under_the_projects_name(self):
        place = self.machine.root / "records"
        self.assertIn("audit records are sent to the folder", self.audit("to", place.as_posix()).stdout)
        done = self.audit("fetch")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertIn("1 conversations in", done.stdout)
        self.assertTrue((place / self.machine.project.name / "transcripts" / "abc.jsonl").is_file())
        self.assertTrue(any(call.startswith(f"sbx cp {self.name}:/home/agent/.kd-dev-team/audit/transcripts ") for call in self.machine.calls()))
        if os.name != "nt":
            self.assertIn("asked 1 times", self.audit("read").stdout)

    def test_fetched_to_a_repository_it_is_committed_and_pushed(self):
        there = self.machine.root / "theirs.git"
        subprocess.run(["git", "init", "-q", "--bare", str(there)], check=True)
        link = there.as_uri()
        self.assertIn("audit records are sent to the repository", self.audit("to", link).stdout)
        clone = self.machine.root / ".kd-dev-team" / "audit-repository"
        for key, value in (("user.email", "someone@example.org"), ("user.name", "someone")):
            subprocess.run(["git", "config", key, value], cwd=clone, check=True)
        done = self.audit("fetch")
        self.assertIn("- committed and pushed to", done.stdout, done.stdout + done.stderr)
        pushed = subprocess.run(["git", "log", "--all", "--format=%s"], cwd=there, capture_output=True, text=True).stdout
        self.assertIn(f"Record of {self.machine.project.name}: 1 conversations", pushed)
        self.assertIn("nothing new since the last time", self.audit("fetch").stdout)

    def test_a_second_repository_is_refused_while_the_first_is_cloned(self):
        for name in ("one.git", "two.git"):
            subprocess.run(["git", "init", "-q", "--bare", str(self.machine.root / name)], check=True)
        self.audit("to", (self.machine.root / "one.git").as_uri())
        done = self.audit("to", (self.machine.root / "two.git").as_uri())
        self.assertEqual(done.returncode, 3)
        self.assertIn("records already go to another repository", done.stdout)

    def test_a_repository_known_to_be_public_is_refused(self):
        self.machine.have("gh")
        (self.machine.state / "gh").mkdir(parents=True, exist_ok=True)
        (self.machine.state / "gh" / "public").write_text("", encoding="utf-8")
        done = self.audit("to", "https://github.com/someone/record.git")
        self.assertEqual(done.returncode, 3, done.stdout)
        self.assertIn("is a public repository", done.stdout)
        self.assertFalse((self.machine.root / ".kd-dev-team" / "audit-to").exists())

    def test_with_no_record_in_the_vm_the_fetch_says_so(self):
        self.audit("to", (self.machine.root / "records").as_posix())
        shutil.rmtree(self.machine.state / "sbx" / "cp")
        done = self.audit("fetch")
        self.assertEqual(done.returncode, 3)
        self.assertIn("there is no record of this project to send", done.stdout)


if __name__ == "__main__":
    unittest.main()
