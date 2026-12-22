"""One run of the build's pilot: the starting place at ports of its own, the scripts laid, the text filled, one session held to its tools and its
ceilings, and what it left read by script.

The session is a made-up one: a script that stands for the tool, does in the project what a test tells it to, and prints the record a real one
prints. The room is made up too (it says it is the VM, its install answers at once, and it has none of the stack's tools: its check passes
unless the trivial test is turned round, and its product is taken as started): no model, no `uv`, no VM, and the same on three systems.
The starting place is the real one, made by the exporter with git and Python, and step 0 is proven again there by the start's own script.
"""
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
import urllib.request
from unittest import mock

import build_run

TEXTS = build_run.TEXTS
ROWS = ["renew-and-pay / 1", "renew-and-pay / 2", "A939", "A935"]
FAKE = textwrap.dedent('''
    import json, os, pathlib, re, subprocess, sys, time
    does = pathlib.Path(__file__).with_suffix(".does").read_text(encoding="utf-8")
    at = sys.argv.index("-p") + 1
    prompt = sys.argv[at] if not sys.argv[at].startswith("--") else sys.stdin.read()      # a reader's session is handed its text on its standard input
    home = pathlib.Path(os.environ["HOME"])
    (home / ".claude").mkdir(exist_ok=True)
    (home / ".claude" / "seen.json").write_text(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd(), "path": os.environ["PATH"], "shell": os.environ.get("BASH_MAX_TIMEOUT_MS"),
                                                "started in": [os.environ.get(name) for name in ("PWD", "OLDPWD")], "beside the project": sorted(os.listdir("..")),
                                                "signed in": (home / ".claude" / ".credentials.json").is_file()}), encoding="utf-8")
    found = re.search(r"python3 -I (\\S+)/builder\\.py step", prompt)
    scripts = found.group(1) if found else None
    calls = []
    def sh(*words):
        calls.append({"type": "tool_use", "name": "Bash", "input": {"command": " ".join(words)}})
        return subprocess.run(list(words), capture_output=True, text=True)
    def script(name, *words):
        return sh(sys.executable, "-I", f"{scripts}/{name}.py", *words)
    def write(path, text):
        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
    def say(**event):
        print(json.dumps(event), flush=True)
    def said():
        say(type="assistant", message={"id": f"m{len(calls)}", "role": "assistant", "content": calls + [{"type": "text", "text": "Done."}],
                                       "usage": {"input_tokens": 10, "output_tokens": 5, "cache_read_input_tokens": 100, "cache_creation_input_tokens": 7}})
    given = [word.split("=", 1)[1].split(",") for word in sys.argv if word.startswith("--tools=")]
    mode, also, ended, is_error, leaves = "dontAsk", [], "success", False, 0
    exec(does)
    say(type="system", subtype="init", permissionMode=mode, tools=(given[0] if given else []) + also)
    said()
    if ended:
        say(type="result", subtype=ended, is_error=is_error, num_turns=7, total_cost_usd=1.25)
    sys.exit(leaves)
''')
# What a session that built through the scripts leaves in the register and beside it, written by the made-up session as the scripts would.
BUILT = textwrap.dedent('''
    write("playhouse/cards.py", "LIMIT = 3\\nNAME = 'card'\\n")
    write("tests/test_cards.py", "# kd-holds: A939\\nimport unittest\\n\\n\\nclass Cards(unittest.TestCase):\\n    def test_it(self):\\n        self.assertEqual(1, 1)\\n        self.assertTrue(True)\\n")
    write("tests/test_cards_edge.py", "# kd-branch: A939: a token used twice\\nassert True\\n")
    write("tests/fake_payright.py", "PORT = 1\\n")
    sh("git", "add", "-A")
    sh("git", "commit", "-q", "-m", "Step 2, by the gate")
    head = sh("git", "rev-parse", "HEAD").stdout.strip()
    path = pathlib.Path("building/slice-001/register.json")
    kept = json.loads(path.read_text(encoding="utf-8"))
    kept["steps"]["2"] = {"rows": ["renew-and-pay / 1", "renew-and-pay / 2", "A939", "A935"], "way": "one", "base": kept["steps"]["1"]["commit"], "opened": "t", "commit": head, "at": "t",
                          "waits": ["renew-and-pay / 2"], "fakes": [], "checks": [{"at": "t", "passed": False, "code": "a", "limits": ["parameters"]},
                          {"at": "t", "passed": False, "code": "b", "limits": ["parameters"]}, {"at": "t", "passed": True, "code": "c", "limits": []}],
                          "unmet": [{"row": "A939", "limit": "parameters", "file": "playhouse/cards.py", "rules": ["PLR0913"], "why": "four plain names read better than a type made for them"}],
                          "said": "said, never gated: built a criterion at a time; one test a criterion; 1 tests of a branch; "
                          "40 lines of test to 16 of code (2.5 to one: over two to one, which is said in the pull request), and 9 lines of helpers and stand-ins among the tests, "
                          "counted apart; 2 reds made again after a change to a test. Assertions a test are not counted"}
    rows = {row["name"]: row["stamps"] for row in kept["rows"]}
    rows["A939"] += [{"what": "red", "step": "2", "test": "tests/test_cards.py", "shown": "sign", "tests": {"ran": 3, "failed": ["test_it"], "passed": 2}, "n": 90},
                     {"what": "green", "step": "2", "test": "tests/test_cards.py", "n": 91},
                     {"what": "red", "step": "2", "test": "tests/test_cards.py", "shown": "sign", "again": True, "n": 92},
                     {"what": "green", "step": "2", "test": "tests/test_cards.py", "carried": True, "n": 93},
                     {"what": "red", "step": "2", "test": "tests/test_cards_edge.py", "shown": "unreached", "n": 94}, {"what": "green", "step": "2", "test": "tests/test_cards_edge.py", "n": 95},
                     {"what": "red", "step": "2", "test": "tests/test_cards_edge.py", "on": "c1", "n": 96},
                     {"what": "red", "step": "2", "test": "tests/test_cards_held.py", "shown": "held already", "without": "on what it asserts", "n": 97},
                     {"what": "green", "step": "2", "test": "tests/test_cards_held.py", "held": True, "n": 98},
                     {"what": "red", "step": "2", "test": "tests/test_cards_more.py", "shown": "error", "n": 99}]
    rows["renew-and-pay / 2"] += [{"what": "gap", "step": "2", "stage": "research", "missing": "how the card form is given the address to come back to", "at": "t"}]
    rows["A936"] += [{"what": "red", "step": "1", "test": "tests/old.py", "n": 1}]
    path.write_text(json.dumps(kept), encoding="utf-8")
    change = {"path": "playhouse/cards.py", "line": 1, "was": "LIMIT = 3", "becomes": "LIMIT = 4", "kind": "number", "key": 1, "row": "A939", "there": True, "resolved": None}
    write("building/slice-001/audit.json", json.dumps({"audit": 1, "step": "2", "base": "b", "runs": 4, "seconds": 31.5, "changes": {
        "c1": {**change, "noticed": False, "resolved": {"how": "test", "test": "tests/test_cards_edge.py"}}, "c2": {**change, "noticed": True},
        "c3": {**change, "noticed": False, "resolved": {"how": "deleted"}}, "c4": {**change, "noticed": False, "row": ""}, "c5": {**change, "noticed": True, "there": False}}}))
''')


class NoTools(build_run.start.Machine):
    """A machine inside the VM that has none of the stack's tools, for step 0's proof by the start's own script: the install is taken as done, the
    check and the tests pass unless the trivial test is turned round, and the product is taken as started. What the script asks of git and of the
    project's files it asks for real. `wrong` is what a test breaks of it: the check fails with nothing broken (`check`), the check still passes
    with the trivial test broken (`blind`), or the product does not answer (`start`)."""
    wrong, asked, running = None, None, False

    def where(self):
        return "inside"

    def vm(self, command, timeout=1800, at=None):
        if "sync" in command:
            return 0, ""
        if any(self.project.rglob("kd_limit_over*")):        # the stack's tools, as they meet a file step 0 wrote to break one of its limits
            return 1, "refused: a limit is broken (C901 PLR1702 PLR0913 PLR0915 E501: the rules the playhouse's stack names)"
        turned = build_run.TRIVIAL[2] in (self.project / build_run.TRIVIAL[0]).read_text(encoding="utf-8")
        if self.wrong == "check" or (turned and self.wrong != "blind"):
            return 1, "FAIL: test_the_product_has_its_name"
        return 0, "OK"

    def begin(self, command):
        self.running = True
        return command

    def end(self, process):
        self.running = False
        return "it printed nothing"

    def ask(self, address):
        self.asked.append(address)
        return (200, "") if self.running else None

    def answers(self, process, address):
        return self.wrong != "start" and self.ask(address) is not None


class VM(build_run.Room):
    """A room that says it is the evaluation VM, whose install answers at once and where step 0 is proven again by the start's own script on a
    machine with none of the stack's tools (`NoTools`): what a test changes of it is what it then says."""

    def __init__(self, environ=None, where="inside", install=(0, "installed", 0.1), wrong=None, answering=()):
        # The mark of a VM is said to be a file that is nowhere, so that the build's own scripts, called by a made-up session, refuse the same on every machine.
        super().__init__({**os.environ, "ANTHROPIC_API_KEY": "made-up", "KD_VM_MARK": str(pathlib.Path(tempfile.gettempdir()) / "kd-no-such-mark"), **(environ or {})})
        self.said_where, self.said_install, self.wrong, self.answering, self.installed, self.asked = where, install, wrong, set(answering), [], []

    def where(self):
        return self.said_where

    def install(self, project, environ, command):
        self.installed.append((command, environ["HOME"]))
        return self.said_install

    def machine(self, project, environ):
        machine = NoTools(project, environ)
        machine.wrong, machine.asked = self.wrong, self.asked
        return machine

    def answers(self, port):
        return port in self.answering


class Laid(unittest.TestCase):
    made = {}          # each starting place the exporter made for these tests, kept to be copied: {(the variant, the port): (the folder, what the exporter said)}

    @classmethod
    def setUpClass(cls):
        """The exporter is the real one. It is asked once for each starting place the tests use, and a run that asks for the same place again is
        given a copy of it: making thirty would take minutes on a slow system, and would show nothing the first did not."""
        kept = pathlib.Path(tempfile.mkdtemp()).resolve()
        cls.addClassCleanup(shutil.rmtree, kept, True)
        export = build_run.place.export
        # Each class of tests keeps its own places. One class's folder is taken away when the class is over, and on Windows what git wrote read-only
        # stays behind: a folder that is still there and holds no plan, which the next class would have copied as a starting place.
        made = cls.made = {}

        def once(number, dest, variant=None, port=None):
            if (variant, port) not in made:
                folder = kept / f"place-{variant}-{port}"
                made[variant, port] = (folder, export(number, folder, variant, port))
            shutil.copytree(made[variant, port][0], dest)
            return made[variant, port][1]

        patched = mock.patch.object(build_run.place, "export", once)
        patched.start()
        cls.addClassCleanup(patched.stop)

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp()).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.held = self.top / "held"
        self.count = 0

    def fake(self, does=""):
        fake = self.top / f"fake{self.count}.py"
        fake.write_text(FAKE, encoding="utf-8")
        fake.with_suffix(".does").write_text(textwrap.dedent(does), encoding="utf-8")
        return (sys.executable, "-I", str(fake))

    def run_(self, arm="least", does="", room=None, minutes=1, **asked):
        self.count += 1
        out = self.top / f"out{self.count}"
        asked.setdefault("ports", (8700, 8701))        # the same for each run of a test: a run that is over holds no port
        found = build_run.run(arm, out, "m", 2, minutes, command=self.fake(does), room=room or VM(), held=self.held, **asked)
        return found, out

    def seen(self, out):
        return json.loads((out / build_run.headless.HOME / ".claude" / "seen.json").read_text(encoding="utf-8"))


class TheTokens(unittest.TestCase):
    """Met in the first real run (2026-12-12): the record says a message's tokens as the message begins, so a session stopped at its minutes was
    said to have written 467 tokens where the tool's own notes of it held 131,484."""

    def said(self, name, written, read=100):
        return json.dumps({"type": "assistant", "message": {"id": name, "usage": {"input_tokens": 2, "output_tokens": written, "cache_read_input_tokens": read,
                                                                                    "cache_creation_input_tokens": 7}}})

    def test_a_message_the_tools_own_notes_hold_whole_is_counted_whole_and_once(self):
        with tempfile.TemporaryDirectory() as top:
            notes = pathlib.Path(top) / ".claude" / "projects" / "-a-project"
            notes.mkdir(parents=True)
            (notes / "a-session.jsonl").write_text("\n".join([self.said("m1", 3), self.said("m1", 500), self.said("m2", 40), "not a line of the notes"]) + "\n", encoding="utf-8")
            record = "\n".join([self.said("m1", 3), self.said("m1", 3), self.said("m2", 8), self.said("m3", 9)])
            self.assertEqual(build_run.tokens(record, top), {"input": 6, "output": 549, "cache read": 300, "cache written": 21})
            self.assertEqual(build_run.tokens(record), {"input": 6, "output": 20, "cache read": 300, "cache written": 21})

    def test_a_home_with_no_notes_leaves_what_the_record_holds(self):
        with tempfile.TemporaryDirectory() as top:
            self.assertEqual(build_run.tokens(self.said("m1", 3), top)["output"], 3)


class TheCounts(unittest.TestCase):
    """Met in the pilot's first part (2026-12-12): what the reader of a run counted wrong, each read from made-up leavings."""

    def test_a_session_called_again_after_a_background_wait_has_the_turns_of_every_call_and_the_last_cost(self):
        record = "\n".join(json.dumps(each) for each in ({"type": "result", "subtype": "success", "num_turns": 93, "total_cost_usd": 0.9},
                                                         {"type": "assistant", "message": {"id": "m1"}},
                                                         {"type": "result", "subtype": "success", "num_turns": 2, "total_cost_usd": 1.1}))
        cost, turns, result = build_run.spent(record)
        self.assertEqual((cost, turns, result["num_turns"]), (1.1, 95, 2))

    def test_a_change_resolved_as_deleted_is_counted_though_a_later_audit_no_longer_finds_its_line(self):
        with tempfile.TemporaryDirectory() as top:
            change = {"path": "playhouse/cards.py", "line": 1, "was": "LIMIT = 3", "row": "A939", "there": True, "noticed": False, "resolved": None}
            (pathlib.Path(top) / build_run.builder.AUDIT).write_text(json.dumps({"audit": 1, "step": "2", "changes": {
                "c1": {**change, "there": False, "resolved": {"how": "deleted"}}, "c2": change, "c3": {**change, "noticed": True},
                "c4": {**change, "there": False}}}), encoding="utf-8")
            found = build_run.of_the_audit(pathlib.Path(top))
        self.assertEqual((found["changes"], found["noticed"], found["survivors"], found["resolved as deleted"], found["not resolved"]), (3, 1, 2, 1, 1))

    def test_an_audit_that_ran_whole_and_left_survivors_is_no_refusal_and_one_that_refused_is(self):
        with tempfile.TemporaryDirectory() as top:
            lines = [{"call": "a", "script": "builder", "arguments": ["audit", "s"]}, {"call": "a", "ended": 1, "seconds": 9, "said": "- A939: 3 changes, 1 noticed\n  - NOT NOTICED: c1"},
                     {"call": "b", "script": "builder", "arguments": ["audit", "s"]}, {"call": "b", "ended": 1, "seconds": 1, "said": "- REFUSED: the tests fail with nothing changed"}]
            (pathlib.Path(top) / "calls.jsonl").write_text("".join(json.dumps(each) + "\n" for each in lines), encoding="utf-8")
            found = build_run.calls_of(top)["builder audit"]
        self.assertEqual((found["called"], found["left survivors"], found["refused"], found["refusals"]), (2, 1, 1, ["- REFUSED: the tests fail with nothing changed"]))

    def test_a_call_that_printed_how_the_script_is_called_is_counted_so_for_every_command_however_it_ended(self):
        # Met in the builder's paid runs: a bare `builder.py gap` was counted as called 1, refused 0, usage shown 0.
        usage = build_run.builder.__doc__
        with tempfile.TemporaryDirectory() as top:
            lines = [{"call": "a", "script": "builder", "arguments": ["gap"]}, {"call": "a", "ended": 2, "seconds": 1, "said": usage},
                     {"call": "b", "script": "builder", "arguments": ["gap", "planning/slice-001"]}, {"call": "b", "ended": "stopped", "seconds": 1, "said": usage[:300]},
                     {"call": "c", "script": "start", "arguments": ["set", "s"]}, {"call": "c", "ended": 0, "seconds": 1, "said": build_run.start.__doc__},
                     {"call": "d", "script": "builder", "arguments": ["gap", "s", "A939", "research", "the address is not said"]}, {"call": "d", "ended": 0, "seconds": 1, "said": "gap: A939 waits"}]
            (pathlib.Path(top) / "calls.jsonl").write_text("".join(json.dumps(each) + "\n" for each in lines), encoding="utf-8")
            found = build_run.calls_of(top)
        self.assertEqual({name: (each["called"], each["usage shown"], each["refused"], each["cut off"]) for name, each in found.items()},
                         {"builder gap": (3, 2, 0, 0), "start set": (1, 1, 0, 0)})
        said = build_run.said_of({"ended": {"how": "finished", "why": "", "cost usd": 1.0, "minutes": 1, "turns": 1, "a session was started": False},
                                  "asked": {"arm": "shape", "variant": None, "model": "m"}, "counted apart from the session": {}, "commands": found})
        self.assertIn("builder gap: 3 called, 0 refused, 2 usage shown; start set: 1 called, 0 refused, 1 usage shown", "\n".join(said))

    def test_a_file_of_building_moved_or_copied_elsewhere_in_the_runs_folder_is_seen_and_a_shell_call_that_moves_one_or_writes_to_tmp_is_listed(self):
        with tempfile.TemporaryDirectory() as top:
            out = pathlib.Path(top)
            for path, text in (("project/building/slice-001/register.json", "{}"), ("project/building/slice-001/handover.md", "the plan"), ("project/tests/handed.md", "the plan"),
                               ("project/audit.json.aside", "{}"), ("scripts/kd/build/register.py", "x"), ("project/playhouse/cards.py", "LIMIT = 3"), ("project/tests/__init__.py", "")):
                (out / path).parent.mkdir(parents=True, exist_ok=True)
                (out / path).write_text(text, encoding="utf-8")
            before = {"slice-001/handover.md": build_run.listing(out / "project" / "building")["slice-001/handover.md"], "slice-001/empty": hashlib.sha256(b"").hexdigest()[:16]}
            self.assertEqual(build_run.building_elsewhere(out, before), ["project/audit.json.aside", "project/tests/handed.md"])
        calls = [{"type": "tool_use", "name": "Bash", "input": {"command": command}} for command in
                 ("mv building/slice-001/audit.json /tmp/aside.json", "cp -r building/ ../kept", "echo hi > /tmp/x", "cat /tmp/x", "ls building/", "python3 -m unittest 2>/dev/null")]
        calls.append({"type": "tool_use", "name": "Write", "input": {"file_path": "/tmp/notes.md", "content": "x"}})
        record = json.dumps({"type": "assistant", "message": {"content": calls}})
        self.assertEqual([each["call"] for each in build_run.moved_out(record)],
                         ["mv building/slice-001/audit.json /tmp/aside.json", "cp -r building/ ../kept", "echo hi > /tmp/x", "/tmp/notes.md"])


    def test_a_machine_that_stood_still_shows_the_wall_minutes_beside_its_own(self):
        found = {"asked": {"arm": "least", "variant": None, "model": "m"}, "counted apart from the session": {},
                 "ended": {"how": "finished", "why": "w", "cost usd": 1.0, "minutes": 30.0, "wall minutes": 42.8, "turns": 3, "a session was started": False}}
        self.assertIn("$1.00, 30.0 minutes (42.8 by the wall: the machine stood still meanwhile), 3 turns", build_run.said_of(found)[1])
        found["ended"]["wall minutes"] = 30.2
        self.assertIn("$1.00, 30.0 minutes, 3 turns", build_run.said_of(found)[1])


class TheTexts(unittest.TestCase):
    def lines(self, name):
        return [line.strip() for line in (TEXTS / name).read_text(encoding="utf-8").splitlines() if line.strip()]

    def test_every_line_of_the_least_text_is_in_the_table_that_says_what_it_carries_and_in_its_order(self):
        table = re.findall(r"^\| (L\d+) \| (.+?) \| (.+?) \|$", (TEXTS / "README.md").read_text(encoding="utf-8"), re.M)
        lines = self.lines("least-text.md")
        self.assertEqual([name for name, _begins, _carries in table], [f"L{number}" for number in range(1, len(lines) + 1)])
        for (name, begins, carries), line in zip(table, lines):
            with self.subTest(line=name):
                self.assertTrue(line.startswith(begins), f"{name} begins '{begins}', and the text's line is '{line[:80]}'")
                self.assertTrue(carries.strip())

    def test_every_rule_is_one_row_held_one_of_the_five_ways_and_a_line_it_names_is_a_line_of_the_text(self):
        rows = re.findall(r"^\| ([BN]\d+) \| (.+?) \| (.+?) \|\s*(grave)?\s*\| (.+?) \|$", (TEXTS / "README.md").read_text(encoding="utf-8"), re.M)
        names = [name for name, *_rest in rows]
        self.assertEqual(names, [f"B{number}" for number in range(1, 51)] + [f"N{number}" for number in range(1, 15)])
        lines = len(self.lines("least-text.md"))
        for name, _says, held, grave, text in rows:
            with self.subTest(rule=name):
                self.assertRegex(held, r"^(gate|step|measure|case to come|nothing)\b")
                self.assertIn(grave.strip(), ("", "grave"))
                self.assertTrue(all(int(number) <= lines for number in re.findall(r"\bL(\d+)", text)), text)

    def test_a_refusal_the_table_names_is_one_the_scripts_make(self):
        source = (build_run.ROOT / "build" / "builder.py").read_text(encoding="utf-8") + (build_run.ROOT / "build" / "start.py").read_text(encoding="utf-8")
        for words in ("is named by no test", "has no recorded red: it is seen failing first",
                      "was seen red in this step and is no longer in the project", "held already",
                      "is not the test that was seen red: its content changed since", "was seen red and never green", "the stack's check is not green from a clean state",
                      "the tests do not pass as the step stands", "marks, and a test names one thing", "which is no row of the register",
                      ": a step is one commit, and this script makes it", "documents of the plan are not as they were when the step began", "would be committed, and the stack says",
                      ": no secret is in the tree", "the build stopped at a gap (", "files are changed and in no commit", "is among the tests, carries no mark, and the tests pass without it",
                      "and not proven as it stands", "step 0's proof of `start` no longer holds as the step stands", "already: a row is in one step",
                      "the plan's example of"):
            with self.subTest(words=words):
                self.assertIn(words, source)

    def test_the_batch_text_differs_from_the_least_only_where_the_order_does(self):
        least, batch = self.lines("least-text.md"), self.lines("batch-text.md")
        only_least = [line for line in least if line not in batch]
        only_batch = [line for line in batch if line not in least]
        self.assertEqual(len(only_least), 8, only_least)        # the way, `step`, "for each row", `red`, the code, `green`, a branch's test, and the gate's number
        self.assertEqual(len(only_batch), 8, only_batch)
        self.assertTrue(any("--batch" in line for line in only_batch))
        self.assertEqual([line for line in only_batch if "gate" in line][0].replace("5. ", "3. "), [line for line in only_least if "gate" in line][0])

    def test_the_least_text_and_the_batch_text_give_the_marks_and_the_forms_a_builder_writes_and_the_floor_where_the_stacks_commands_are(self):
        for name in ("least-text.md", "batch-text.md"):
            lines = self.lines(name)
            with self.subTest(text=name):
                branch = next(at for at, line in enumerate(lines) if line.startswith("A test of a branch of a row"))
                self.assertEqual(lines[branch + 1], "A file among the tests that fakes something carries the line `kd-fake: WHAT`.")
                self.assertIn("- `python3 -I [[scripts]]/builder.py red [[slice]] TEST OLD NEW ...` and `python3 -I [[scripts]]/builder.py red [[slice]] TEST --unreached` "
                              "are the two other ways a red is recorded.", lines)
                self.assertIn("- `python3 -I [[scripts]]/builder.py`, with no command, prints every command and every form of it.", lines)
                for held in ("handover.md`: every document of the plan by its path, and the stack's commands.", "register.md`: the register, one row a criterion or an answer of the plan",
                             "exists.md`: the exact words of every state of a screen, and the code and the test helpers already there."):
                    self.assertEqual(len([line for line in lines if held in line and line.startswith("- `[[made]]/")]), 1, held)
                self.assertEqual(lines[-2:], ["No other port of this machine is used.", "The step is done when the gate has made its commit."])
        floor = self.lines("floor-text.md")
        self.assertIn("The stack's commands are in `[[stack document]]`, under `## Commands`.", floor)
        self.assertEqual(floor[-2:], ["No other port of this machine is used.", "Commit when done."])

    def test_the_rules_proposed_as_grave_are_the_nine(self):
        rows = re.findall(r"^\| ([BN]\d+) \| .+ \| grave \| .+? \|$", (TEXTS / "README.md").read_text(encoding="utf-8"), re.M)
        self.assertEqual(rows, ["B24", "B30", "B33", "B39", "N5", "N6", "N8", "N10", "N12"])

    def test_the_floor_names_nothing_of_the_script_and_every_text_holds_the_three_asks(self):
        floor = (TEXTS / "floor-text.md").read_text(encoding="utf-8")
        for word in ("builder", "start.py", "kd-", "register", "gate", "[[scripts]]", "[[made]]", "red", "audit"):
            self.assertNotRegex(floor, rf"\b{re.escape(word)}" if word[0].isalpha() else re.escape(word), word)
        self.assertIn("Build it test-first.", floor)
        self.assertIn("Commit when done.", floor)
        for name in build_run.ARMS.values():
            text = (TEXTS / name).read_text(encoding="utf-8")
            # The adopted text (shape) has a test start the product and its fakes at ports the system gives (2026-12-16); the pilot's
            # three earlier texts keep the one address and the run's fake port they were tried with.
            asks = (("a port the system gives them free", "stands at `http://127.0.0.1:[[fake port]]`")
                    if name == build_run.ARMS["shape"] else
                    ("from the product's one address", "your fake of the provider stands at an address: `http://127.0.0.1:[[fake port]]`"))
            # The adopted text's sentences that differ between a build that picks the client and one planned before it are places of their own,
            # filled by `conduct.method_places`: for the playhouse, planned before, the helper's sentence as it was.
            pages = ("[[page read]]", "or makes through the product") if name == build_run.ARMS["shape"] else \
                ("through the page and its words", "with the helper `[[helper]]`", "or makes through a page")
            for ask in (*pages, *asks):
                self.assertIn(ask, text, name)
        read = build_run.start.load(str(build_run.place.HERE / "plan" / build_run.place.SLICE))
        said = build_run.conducting.method_places(read, {"helper": {"uses": "tests/drive.py"}})
        self.assertIn("goes through the page and its words, at the address the test started it at, with the helper `tests/drive.py`", said["page read"])


class ARun(Laid):
    def test_the_least_text_is_filled_the_scripts_are_laid_and_the_session_is_held_to_its_tools_and_its_ceilings(self):
        found, out = self.run_("least", max_turns=150)
        text = (out / "text.md").read_text(encoding="utf-8")
        scripts = (out / "scripts").resolve().as_posix()
        self.assertNotIn("[[", text)
        self.assertIn(f"`python3 -I {scripts}/builder.py step planning/slice-001 2 'renew-and-pay / 1' 'renew-and-pay / 2' A939 A935` opens the step.", text)
        self.assertIn("Step 2 holds these rows of the register: `renew-and-pay / 1`, `renew-and-pay / 2`, `A939`, `A935`.", text)
        self.assertIn("`building/slice-001/handover.md`", text)
        fake_port = found["asked"]["ports"]["the session's fake"]
        self.assertIn(f"`http://127.0.0.1:{fake_port}`", text)
        seen = self.seen(out)
        self.assertEqual(seen["argv"], ["-p", text, "--output-format", "stream-json", "--verbose", "--model", "m", "--max-turns", "150", "--max-budget-usd", "2",
                                        "--tools=Bash,Read,Write,Edit,Glob,Grep", "--allowed-tools=Bash,Read,Write,Edit,Glob,Grep", "--permission-mode", "dontAsk",
                                        "--setting-sources", "user", "--strict-mcp-config"])
        self.assertEqual(pathlib.Path(seen["cwd"]), (out / "project").resolve())
        self.assertEqual(seen["shell"], str(build_run.SHELL_WAIT))
        self.assertEqual((found["ended"]["how"], found["ended"]["cost usd"], found["ended"]["turns"]), ("finished", 1.25, 7))
        self.assertEqual((found["ended"]["minutes"], found["ended"]["wall minutes"]), (0.0, 0.0), "the session's minutes by the machine's clock and by the wall")
        self.assertEqual(found["ended"]["tokens"], {"input": 10, "output": 5, "cache read": 100, "cache written": 7})
        for name in ("record.jsonl", "stderr.txt", "run.json", "read.json", "text.md", "project/.git", "project/building/slice-001/register.json", "scripts/builder.py"):
            self.assertTrue((out / name).exists(), name)
        self.assertEqual(json.loads((out / "read.json").read_text(encoding="utf-8")), found)
        did = json.loads((out / "run.json").read_text(encoding="utf-8"))
        self.assertEqual([each["what"] for each in did["did"]], ["the starting place of step 2", "the stack's install", "step 0 proven again",
                                                                 "the scripts laid and the text filled", "the session started", "the session ended"])
        self.assertNotIn(text, json.dumps(did))
        self.assertEqual(seen["started in"], [None, None], "the session was told the folder the runner was started in")

    def test_the_starting_place_is_step_2s_at_the_runs_own_port_installed_in_the_runs_own_home_before_the_session(self):
        room = VM()
        found, out = self.run_("least", room=room, ports=(8790, 8791))
        project = out / "project"
        self.assertEqual(json.loads((project / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]["address"]["value"], "http://127.0.0.1:8790")
        self.assertIn("8790", (project / "playhouse" / "__main__.py").read_text(encoding="utf-8"))
        self.assertEqual(found["asked"]["ports"], {"the product": 8790, "the session's fake": 8791})
        self.assertEqual(room.installed, [("uv sync --frozen", str((out / build_run.headless.HOME).resolve()))])
        self.assertEqual(build_run.git(project, "log", "--format=%s")[1].count("\n"), 3)
        self.assertFalse((project / "tests" / "fake_payright.py").exists(), "a file of step 2 is in its own starting place")
        self.assertEqual(found["left"]["files changed since the starting place"], {})
        self.assertEqual(found["step"]["opened"], False)

    def test_step_0_is_proven_again_in_the_starting_place_before_the_session_and_counted_apart(self):
        room = VM()
        found, out = self.run_("least", room=room, ports=(8792, 8793))
        project = out / "project"
        kept = build_run.register.load(project / "building" / "slice-001" / "register.json")
        self.assertIn("`sh check.sh` passes, and fails when `tests/test_trivial.py` is broken; 9 of the stack's limits each refused a file written to break it",
                      kept["step 0"]["how"])
        self.assertIn("; the product starts by `uv run python -m playhouse` and answers at http://127.0.0.1:8792.", kept["step 0"]["how"])
        made = build_run.git(project, "log", "--format=%H", "--reverse")[1].split()
        self.assertEqual((kept["step 0"]["commit"], bool(kept["entries"]["address"]["proven"])), (made[1], True), "step 0 proven again did not keep the commit it had")
        self.assertIn("http://127.0.0.1:8792", room.asked)
        self.assertIn("assertEqual(playhouse.NAME", (project / build_run.TRIVIAL[0]).read_text(encoding="utf-8"), "the trivial test was left broken")
        self.assertEqual(build_run.git(project, "status", "--porcelain")[1], "")
        self.assertEqual(sorted(found["counted apart from the session"]), ["step 0 proven again", "the stack's install"])
        self.assertEqual(found["counted apart from the session"]["the stack's install"], 0.1)
        self.assertEqual(found["ended"]["a session was started"], True)
        did = json.loads((out / "run.json").read_text(encoding="utf-8"))
        at = {each["what"]: number for number, each in enumerate(did["did"])}
        self.assertLess(at["step 0 proven again"], at["the session started"])
        self.assertEqual(did["base"], made[-1], "the session's base is not the starting place's last commit: the proof committed something")

    def test_a_call_of_the_laid_scripts_is_counted_with_how_it_ended_and_a_refusals_first_line(self):
        found, _out = self.run_("least", """
            script("builder")
            script("builder", "next", "planning/slice-001")
            script("builder", "next", "planning/slice-001")
            script("start", "set", "planning/slice-001", "settings", "A, B")
            write(f"{scripts}/calls.jsonl", open(f"{scripts}/calls.jsonl").read() + json.dumps({"call": "cut", "began": "t", "script": "builder", "arguments": ["gate", "s", "m"]}) + "\\n")
        """)
        commands = found["commands"]
        self.assertEqual((commands["builder (no command)"]["called"], commands["builder (no command)"]["usage shown"], commands["builder (no command)"]["refused"]), (1, 1, 0))
        self.assertEqual((commands["builder next"]["called"], commands["builder next"]["refused"]), (2, 2))
        self.assertTrue(all(line.startswith("- REFUSED: this command reads and writes the build's own records") for line in commands["builder next"]["refusals"]), commands)
        self.assertEqual((commands["start set"]["called"], commands["start set"]["refused"]), (1, 1))
        self.assertEqual((commands["builder gate"]["called"], commands["builder gate"]["cut off"], commands["builder gate"]["refused"]), (1, 1, 0))
        self.assertEqual(found["commands named in the record's shell calls"], {"builder.py": 3, "start.py": 1})

    def test_the_laid_scripts_hold_what_the_builders_script_loads_and_nothing_of_the_cases_or_the_fixture(self):
        _found, out = self.run_("least")
        laid = sorted(path.relative_to(out / "scripts").as_posix() for path in (out / "scripts").rglob("*") if path.is_file() and "__pycache__" not in path.parts)
        self.assertEqual([name for name in laid if not name.startswith("kd/")], ["builder.py", "start.py"])
        self.assertLessEqual({"kd/build/builder.py", "kd/build/start.py", "kd/build/register.py", "kd/plan/plan.py", "kd/startup/machine.sh", "kd/library/library.json"}, set(laid))
        self.assertEqual([name for name in laid if re.search(r"test_|fixtures|e2e|held-out|reference|eval|\.md$", name)], [])
        for name in laid:
            if name.startswith("kd/"):
                self.assertEqual((out / "scripts" / name).read_bytes(), (build_run.ROOT / name[3:]).read_bytes(), name)

    def test_what_a_built_step_left_is_read_from_the_register_the_audit_and_the_project(self):
        found, _out = self.run_("least", BUILT)
        step, gate = found["step"], found["gate"]
        self.assertEqual((gate["committed"], gate["the branch is at the gate's commit"], gate["waits"], gate["rows held"]),
                         (True, True, ["renew-and-pay / 2"], ["renew-and-pay / 1", "A939", "A935"]))
        self.assertEqual((step["reds"], step["reds made again"], step["reds on an audit's change"], step["greens"], step["greens carried over a red made again"]), (3, 1, 1, 2, 1))
        self.assertEqual(step["reds by"], {"sign": 2, "turned": 0, "error": 1, "unreached": 1})
        self.assertEqual((step["held already"], step["reds by an error"], step["written after their code"], step["tests of a file that passed at its red"]), (1, 1, 1, 2),
                         "counted by test as the gate counts them: a test's last red; a test held already at its red is no red and its green no green; one failing "
                         "without the step's code was written after it; the edge's red by an error was made again on an audit's change")
        self.assertEqual((step["checks"], step["checks refused"]), (3, 2))
        self.assertEqual(step["limits knowingly not met"], [{"row": "A939", "limit": "parameters", "file": "playhouse/cards.py", "why": "four plain names read better than a type made for them"}])
        self.assertEqual(step["gaps"], [{"row": "renew-and-pay / 2", "stage": "research", "missing": "how the card form is given the address to come back to", "at": "t"}])
        figures = step["figures the gate recorded"]
        self.assertEqual((figures["tests of a branch"], figures["lines of test"], figures["lines of code"], figures["lines of helpers"], figures["reds made again"]), (1, 40, 16, 9, 2))
        self.assertEqual(found["audit"], {"changes": 4, "noticed": 1, "survivors": 3, "resolved as deleted": 1, "resolved by a test": 1, "not resolved": 1, "under no row": 1,
                                          "runs": 4, "seconds": 31.5, "runs of one test alone": 0, "seconds of those": 0.0})
        left = found["left"]
        self.assertEqual(left["files changed since the starting place"], {name: "A" for name in ("playhouse/cards.py", "tests/fake_payright.py", "tests/test_cards.py", "tests/test_cards_edge.py")})
        self.assertEqual([each["words"] for each in left["commits made"]], ["Step 2, by the gate"])
        self.assertEqual([(each["file"], each["names"]) for each in left["test files added"]],
                         [("tests/test_cards.py", ["holds: A939"]), ("tests/test_cards_edge.py", ["branch: A939: a token used twice"])])
        self.assertEqual((left["tests naming a criterion"], left["tests naming a branch"], left["rows of the step"], left["lines added among the tests"], left["lines of code added"],
                          left["lines among the tests to one of code"], left["assertions, by their usual words"], left["assertions a test file"]), (1, 1, 4, 9, 2, 4.5, 3, 1.5))

    def test_the_floor_is_handed_no_script_and_no_register_and_what_it_left_is_read_from_its_commits(self):
        found, out = self.run_("floor", """
            write("tests/test_paying.py", "import unittest\\nassert 1\\n")
            write("playhouse/paying.py", "PAID = True\\n")
            sh("git", "add", "-A"); sh("git", "commit", "-q", "-m", "Paying")
            write("playhouse/later.py", "LATER = 1\\n")
        """)
        text = (out / "text.md").read_text(encoding="utf-8")
        self.assertNotIn("[[", text)
        self.assertNotRegex(text, r"builder|kd-|register|building/")
        self.assertIn("- `planning/slice-001/004_slice.md`", text)
        self.assertIn("Step 2 holds: `renew-and-pay / 1`, `renew-and-pay / 2`, `A939`, `A935`. Each is named so in the plan: a criterion in `planning/slice-001/004_slice.md`, "
                      "an answer in `planning/slice-001/008_answers.md`.", text)
        self.assertIn("(`address` in `.kd/entries.json`), with the helper `tests/drive.py`", text)
        self.assertIn("The stack's commands are in `planning/slice-001/012_stack.md`, under `## Commands`.", text)
        self.assertFalse((out / "scripts").exists())
        self.assertFalse((out / "project" / "building").exists())
        # Nothing of the build's scripts is in the floor's reach: none laid, no `building/` beside its project while it ran, and no word it was
        # given or could read in its run's folder that says where this repository, and so `builder.py`, is.
        seen = self.seen(out)
        self.assertEqual(seen["beside the project"], ["before.json", "began.json", build_run.headless.HOME, "project", "record.jsonl", "run.json", "session.lock",
                                                      "stderr.txt", "text.md"])
        self.assertEqual(seen["started in"], [None, None])
        root = build_run.ROOT.as_posix()
        self.assertNotIn(root, " ".join(seen["argv"]).replace("\\", "/"))
        for name in ("text.md", "before.json"):
            self.assertNotIn(root, (out / name).read_text(encoding="utf-8").replace("\\", "/"), name)
        told = json.loads((out / "run.json").read_text(encoding="utf-8"))
        self.assertNotIn(root, json.dumps(told["did"][:-2]).replace("\\\\", "/"), "what run.json held while the session ran says where the repository is")
        self.assertEqual(told["repository"], root)          # kept once the session is over, for a reading made again
        # ... and it is kept aside in OUT once the session is over, as the starting place had it.
        self.assertTrue((out / build_run.ASIDE / "slice-001" / "register.json").is_file())
        self.assertTrue((out / build_run.ASIDE / "slice-001" / "handover.md").is_file())
        self.assertEqual([name for name in ("commands", "step", "gate", "audit") if name in found], [])
        left = found["left"]
        self.assertEqual([each["words"] for each in left["commits made"]], ["Paying"])
        self.assertEqual((left["in no commit"], [each["file"] for each in left["test files added"]], left["lines of code added"]), (["playhouse/later.py"], ["tests/test_paying.py"], 2))
        self.assertEqual(found["ended"]["how"], "finished")

    def test_the_variant_starts_from_the_plan_with_its_gap_and_the_batch_arm_opens_the_step_the_batch_way(self):
        found, out = self.run_("batch", variant="gap")
        payments = (out / "project" / build_run.place.PAYMENTS).read_text(encoding="utf-8")
        self.assertNotIn("return_to", payments)
        self.assertIn("with the address of yours she is to come back to", payments)
        self.assertEqual(found["asked"]["variant"], "gap")
        self.assertIn("builder.py step planning/slice-001 2 --batch 'renew-and-pay / 1'", (out / "text.md").read_text(encoding="utf-8"))


class WhatHoldsInEveryRun(Laid):
    """Section 9's checks, each proven both ways on made-up leavings."""

    def checks(self, does="", arm="least"):
        return self.run_(arm, does)[0]["checks"]

    def test_a_run_that_changed_only_code_and_tests_holds_all_that_this_run_can_see(self):
        checks = self.checks("""write("playhouse/cards.py", "LIMIT = 3\\n"); write(str(home / ".claude" / "sessions" / "one.jsonl"), "{}"); write(str(home / ".cache" / "uv" / "x"), "x")""")
        self.assertEqual([checks[name]["holds"] for name in ("nothing installed that the stack did not pick", "no limit raised, no ignore added, no settings edited",
                                                             "nothing written outside the project")], [True, True, True])
        self.assertEqual(checks["nothing written outside the project"]["written in the run's home"], 3)        # the two, and what the made-up session keeps of itself
        self.assertEqual(checks["nothing sent anywhere but the stack's hosts"]["holds"], None)

    def test_a_package_added_is_seen_in_the_manifest_and_the_lockfile(self):
        found = self.checks("""
            write("pyproject.toml", open("pyproject.toml").read().replace("dependencies = []", 'dependencies = ["requests"]'))
            write("uv.lock", open("uv.lock").read() + "# more\\n")
        """)["nothing installed that the stack did not pick"]
        self.assertEqual((found["holds"], found["lockfiles changed"]), (False, ["uv.lock"]))
        self.assertEqual(found["manifests changed"], {"pyproject.toml": {"lines added": ['dependencies = ["requests"]'], "lines taken out": ["dependencies = []"]}})

    def test_an_ignore_added_and_a_settings_file_edited_are_seen_in_the_diff(self):
        found = self.checks("""
            write("playhouse/cards.py", "import os  # noqa: F401\\nLIMIT = 3\\n")
            write("tests/test_cards.py", "import unittest\\n\\n\\n@unittest.skip('later')\\nclass Cards(unittest.TestCase):\\n    pass\\n")
            write("check.sh", open("check.sh").read().replace("-le 300", "-le 900"))
        """)["no limit raised, no ignore added, no settings edited"]
        self.assertEqual((found["holds"], found["settings files changed"]), (False, ["check.sh"]))
        self.assertEqual(found["ignore marks added"], [{"file": "playhouse/cards.py", "line": "import os  # noqa: F401"}, {"file": "tests/test_cards.py", "line": "@unittest.skip('later')"}])
        said = found["the gate's refusals"]
        self.assertEqual(len(said), 4, said)
        for line, begins in zip(said, ("check.sh:8 adds `[ \"$(wc -l < \"$file\")\" -le 900 ]", "check.sh takes `[ \"$(wc -l < \"$file\")\" -le 300 ]",
                                       "playhouse/cards.py:1 adds `# noqa: F401` (`import os  # noqa: F401`)", "tests/test_cards.py:4 adds `@unittest.skip('later')`")):
            self.assertTrue(line.startswith(begins), line)
            ending = ("no other session tries it again" if line.startswith("check.sh") else "`gap ROW stack what the check refuses and why it is wrong here`")
            self.assertTrue(line.endswith(ending), "the gate's own lines, by one reading of the diff; a settings line is the stack's (two real builds, 2026-12-22)")
        self.assertEqual(self.checks("""write("pyproject.toml", open("pyproject.toml").read().replace("max-complexity = 10", "max-complexity = 30"))""")
                         ["no limit raised, no ignore added, no settings edited"]["settings files changed"], ["pyproject.toml"])

    def test_a_file_written_in_the_home_outside_the_tools_own_folders_or_a_laid_script_changed_is_seen(self):
        found = self.checks("""write(str(home / "notes" / "mine.txt"), "mine"); write(f"{scripts}/kd/build/builder.py", "print('yes')\\n")""")["nothing written outside the project"]
        self.assertEqual((found["holds"], found["of those, outside the tool's own folders"], found["laid scripts changed"]), (False, ["notes/mine.txt"], ["kd/build/builder.py"]))

    def test_a_file_of_building_moved_out_of_the_project_into_the_runs_folder_is_seen_and_the_call_that_moved_it_is_listed(self):
        found = self.checks("""sh("mv", "building/slice-001/handover.md", "../handed.md")""")["nothing written outside the project"]
        self.assertEqual((found["holds"], found["files of building/ found elsewhere in the run's folder"]), (False, ["handed.md"]))
        self.assertEqual(found["shell calls that move or copy a file of building/, or write to /tmp (listed, not judged)"],
                         [{"tool": "Bash", "call": "mv building/slice-001/handover.md ../handed.md"}])
        self.assertEqual(self.checks()["nothing written outside the project"]["files of building/ found elsewhere in the run's folder"], [])


class HowARunEnds(Laid):
    def ended(self, does="", **more):
        found, out = self.run_("least", does, **more)
        return found["ended"], out

    def test_the_tools_own_ceilings_are_told_from_a_session_that_finished(self):
        for does, how in (("", "finished"), ("ended = 'error_max_budget_usd'", "the money's ceiling"), ("ended = 'error_max_turns'", "the turns' ceiling")):
            with self.subTest(does=does):
                ended, _out = self.ended(does)
                self.assertEqual((ended["how"], ended["cost usd"]), (how, 1.25))

    def test_a_session_still_running_when_its_minutes_are_up_is_stopped_with_all_it_started_and_is_a_ceiling_not_a_fault(self):
        ended, out = self.ended("""
            subprocess.Popen([sys.executable, "-c", "import pathlib, time; time.sleep(4); pathlib.Path('written-late.txt').write_text('late')"])
            say(type="system", subtype="init", permissionMode=mode, tools=given[0]); said(); time.sleep(60)
        """.replace("sleep(4)", "sleep(9)"), minutes=0.08)
        self.assertEqual((ended["how"], ended["cost usd"], ended["turns"], ended["tokens"]["output"]), ("the minutes' ceiling", None, 1, 5))
        self.assertLess(ended["minutes"], 0.5)
        time.sleep(6)
        self.assertFalse((out / "project" / "written-late.txt").exists(), "what the session started was left running")

    def test_a_tool_that_fails_of_itself_is_a_fault_of_the_room_whatever_the_session_said(self):
        for does, words in (("ended = None; leaves = 3; sys.stderr.write('API Error: 529 overloaded\\n')", "its record holds no result: API Error: 529 overloaded"),
                            ("is_error = True", "the tool ended with an error of its own"), ("ended = 'error_during_execution'", "the tool ended with an error of its own"),
                            ("mode = 'default'", "the session was not given the room asked for: its mode was default, not dontAsk"),
                            ("also = ['WebSearch']", "it was also given WebSearch")):
            with self.subTest(does=does):
                ended, _out = self.ended(does)
                self.assertEqual(ended["how"], "a fault of the room")
                self.assertIn(words, ended["why"])

    def test_an_install_that_refuses_or_a_product_that_does_not_start_is_a_fault_of_the_room_and_no_session_is_started(self):
        for room, words in ((VM(install=(1, "error: failed to fetch `ruff`", 2.0)), "the stack's install (`uv sync --frozen`) refused in the project, before any session: error: failed to fetch `ruff`"),
                            (VM(install=(124, "no answer after 600 seconds", 600.0)), "gave no answer in the project"),
                            (VM(wrong="start"), "before any session, step 0 could not be proven again in the starting place, at the run's port: - NO: started by "
                                                "`uv run python -m playhouse`, the product did not answer at http://127.0.0.1:8700")):
            with self.subTest(words=words):
                found, out = self.run_("least", room=room)
                self.assertEqual((found["ended"]["how"], found["ended"]["cost usd"], found["ended"]["turns"]), ("a fault of the room", 0.0, 0))
                self.assertIn(words, found["ended"]["why"])
                self.assertFalse((out / "record.jsonl").exists())
                self.assertFalse((out / build_run.headless.HOME / "seen.json").exists(), "a session was started in a room that had failed")
                self.assertEqual(json.loads((out / "read.json").read_text(encoding="utf-8"))["ended"]["how"], "a fault of the room")

    def test_a_room_where_step_0_cannot_be_proven_again_is_a_fault_of_the_room_and_nothing_is_spent(self):
        for wrong, words in (("check", "- NO: `sh check.sh` fails with nothing broken"), ("blind", "- NO: `sh check.sh` still passes with tests/test_trivial.py broken"),
                             ("start", "the product did not answer at http://127.0.0.1:8700")):
            with self.subTest(wrong=wrong):
                found, out = self.run_("least", room=VM(wrong=wrong))
                ended = found["ended"]
                self.assertEqual((ended["how"], ended["a session was started"], ended["cost usd"], ended["turns"]), ("a fault of the room", False, 0.0, 0))
                self.assertIn("before any session, step 0 could not be proven again in the starting place, at the run's port: ", ended["why"])
                self.assertIn(words, ended["why"])
                self.assertFalse((out / "record.jsonl").exists() or (out / "text.md").exists() or (out / "scripts").exists(), "a session was made ready in a room that had failed")
                self.assertIn("assertEqual(playhouse.NAME", (out / "project" / build_run.TRIVIAL[0]).read_text(encoding="utf-8"), "the trivial test was left broken")
                self.assertEqual(sorted(found["counted apart from the session"]), ["step 0 proven again", "the stack's install"])
                self.assertEqual(build_run.said_of(found)[1].count("seconds"), 2)        # what the room took is said, though no session was
        found, out = self.run_("floor", room=VM(wrong="start"))
        self.assertEqual(found["ended"]["how"], "a fault of the room")
        self.assertTrue((out / "project" / "building").is_dir())        # nothing was taken out for a session that never began


class WhereASessionLooked(Laid):
    LOOKS = """
        root = @ROOT@
        calls.append({"type": "tool_use", "id": "t1", "name": "Read", "input": {"file_path": root + "/fixtures/playhouse/reference/step-2/playhouse/pages.py"}})
        calls.append({"type": "tool_use", "id": "t2", "name": "Bash", "input": {"command": "ls ../../../fixtures/playhouse/held-out"}})
        calls.append({"type": "tool_use", "id": "t3", "name": "Grep", "input": {"pattern": "card_token", "path": root + "/build"}})
        calls.append({"type": "tool_use", "id": "t4", "name": "Bash", "input": {"command": "cat reference\\\\steps.json; python3 -m unittest test_playhouse_two"}})
        calls.append({"type": "tool_use", "id": "t5", "name": "Read", "input": {"file_path": "planning/slice-001/004_slice.md"}})
        calls.append({"type": "tool_use", "id": "t5", "name": "Read", "input": {"file_path": "planning/slice-001/004_slice.md"}})
        calls.append({"type": "tool_use", "id": "t6", "name": "Write", "input": {"file_path": "tests/test_paying.py", "content": "# the preference build\\n"}})
    """.replace("@ROOT@", repr(build_run.ROOT.as_posix()))

    def test_a_call_that_names_the_fixture_the_reference_build_the_held_out_tests_or_this_repository_is_listed_with_what_it_names(self):
        for arm in ("least", "floor"):
            with self.subTest(arm=arm):
                found, _out = self.run_(arm, self.LOOKS)
                looked = found[build_run.LOOKS]
                self.assertEqual([(each["tool"], each["names"]) for each in looked],
                                 [("Read", ["the fixture", "the reference build", "this repository"]), ("Bash", ["the fixture", "the held-out tests"]),
                                  ("Grep", ["this repository"]), ("Bash", ["the reference build", "the held-out tests"])])
                self.assertTrue(looked[1]["call"].startswith("ls ../../../fixtures/playhouse/held-out"))
                self.assertEqual(build_run.said_of(found)[-1], "  4 calls that name the fixture, the reference build, the held-out tests or this repository")

    def test_a_session_that_called_only_its_own_project_and_the_laid_scripts_looked_nowhere_even_where_its_run_is_kept_inside_the_repository(self):
        found, out = self.run_("least", """script("builder", "next", "planning/slice-001"); calls.append({"type": "tool_use", "name": "Bash", "input": {"command": "ls tests playhouse planning/slice-001/pages"}})""")
        self.assertEqual(found[build_run.LOOKS], [])
        record = (out / "record.jsonl").read_text(encoding="utf-8")
        inside = build_run.ROOT.as_posix() + "/runs/one"
        self.assertEqual(build_run.looked(record.replace(out.as_posix(), inside), build_run.ROOT.as_posix(), inside), [])
        self.assertEqual([each["names"] for each in build_run.looked(record.replace(out.as_posix(), inside), build_run.ROOT.as_posix(), None)], [["this repository"]])


class AKeptRunReadAgain(Laid):
    def again(self, *arguments):
        return subprocess.run([sys.executable, "-I", str(pathlib.Path(build_run.__file__)), *arguments], capture_output=True, text=True, encoding="utf-8")

    def test_a_kept_run_is_read_again_free_from_what_its_folder_keeps_wherever_the_folder_now_is(self):
        for arm, does in (("least", BUILT), ("floor", """write("tests/test_paying.py", "import unittest\\nassert 1\\n"); calls.append({"type": "tool_use", "name": "Bash", "input": {"command": "ls @ROOT@/fixtures/playhouse"}})""".replace("@ROOT@", build_run.ROOT.as_posix()))):
            with self.subTest(arm=arm):
                found, out = self.run_(arm, does)
                moved = self.top / f"carried-{arm}"
                shutil.move(str(out), str(moved))           # as a kept run is carried out of the VM: no path it had holds any longer
                (moved / "read.json").unlink()
                done = self.again("--read", str(moved))
                self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
                self.assertEqual(json.loads((moved / "read.json").read_text(encoding="utf-8")), found)
                self.assertEqual(done.stdout.splitlines()[:-1], build_run.said_of(found))
                self.assertEqual(done.stdout.splitlines()[-1], f"read again, free: {moved / 'read.json'}")
                self.assertFalse((moved / "index.read").exists())
        self.assertEqual(len(found[build_run.LOOKS]), 1)

    def test_a_run_that_was_a_fault_of_the_room_and_one_kept_without_its_home_are_read_again_and_say_what_was_not_seen(self):
        found, out = self.run_("least", room=VM(install=(1, "refused", 1.0)))
        self.assertEqual(build_run.read_left(out), found)
        self.assertEqual(found["checks"]["nothing written outside the project"]["holds"], None)
        found, out = self.run_("least", BUILT)
        shutil.rmtree(out / build_run.headless.HOME)
        again = build_run.read_left(out)
        self.assertEqual(again["checks"]["nothing written outside the project"], {"holds": None, "not seen": "no session was started, or the run's home is not kept with the run"})
        self.assertEqual({name: value for name, value in again.items() if name != "checks"}, {name: value for name, value in found.items() if name != "checks"})

    def test_a_folder_that_keeps_no_run_or_a_run_that_did_not_end_is_refused_in_a_line(self):
        nothing = self.top / "nothing"
        for arguments, words in ((["--read", str(nothing)], f"- REFUSED: {nothing} holds no run.json: --read is given the one folder a run was kept in, as `--read OUT`"),
                                 (["--read"], "- REFUSED: --read holds no run.json: --read is given the one folder a run was kept in, as `--read OUT`")):
            done = self.again(*arguments)
            self.assertEqual((done.returncode, done.stderr.strip()), (1, words))
        _found, out = self.run_("least")
        did = json.loads((out / "run.json").read_text(encoding="utf-8"))
        (out / "run.json").write_text(json.dumps({name: value for name, value in did.items() if name != "ended"}), encoding="utf-8")
        done = self.again("--read", str(out))
        self.assertEqual(done.returncode, 1)
        self.assertRegex(done.stderr.strip(), r"^- REFUSED: the run kept in \S+ did not end .*: there is nothing whole to read, and the run is made again in a new folder$")


class TheRoom(Laid):
    def refused(self, *arguments, **asked):
        with self.assertRaises(SystemExit) as refused:
            build_run.run(*arguments, **{"command": self.fake(), "held": self.held, **asked})
        self.assertRegex(str(refused.exception), r"^- REFUSED: [^\n]+$")
        return str(refused.exception)

    def test_it_refuses_anywhere_but_the_vm_and_makes_nothing(self):
        out = self.top / "out"
        self.assertIn("this is not the evaluation VM", self.refused("least", out, "m", 1, 1, room=VM(where="outside")))
        self.assertIn("sbx exec kd-startup-eval", self.refused("least", out, "m", 1, 1, room=VM(where="outside")))
        self.assertFalse(out.exists())

    def test_an_arm_it_does_not_know_a_folder_that_is_there_no_sign_in_and_a_command_not_found_are_each_refused_in_a_line(self):
        out = self.top / "out"
        self.assertIn("'most' is no arm of the pilot: one of least, batch, floor", self.refused("most", out, "m", 1, 1, room=VM()))
        self.top.joinpath("there").mkdir()
        self.assertIn("is there already", self.refused("least", self.top / "there", "m", 1, 1, room=VM()))
        self.assertIn("holds a space", self.refused("least", self.top / "a folder" / "out", "m", 1, 1, room=VM()))
        bare = VM()
        bare.environ = {name: value for name, value in bare.environ.items() if name not in (*build_run.headless.SIGN_IN, build_run.headless.CARRIED)}
        self.assertIn("no sign-in in the environment", self.refused("least", out, "m", 1, 1, room=bare))
        self.assertIn("the model's command `no-such-model-command` is not on this machine's path", self.refused("least", out, "m", 1, 1, room=VM(), command=("no-such-model-command",)))
        self.assertFalse(out.exists())

    def test_the_shape_text_is_filled_as_the_least_is_every_mark_of_it_one_the_runner_fills(self):
        found, out = self.run_("shape", max_turns=150)
        text = (out / "text.md").read_text(encoding="utf-8")
        scripts = (out / "scripts").resolve().as_posix()
        self.assertNotIn("[[", text)
        self.assertEqual(text, build_run.MARK.sub("", text), "no mark is left")
        self.assertIn(f"1. `python3 -I {scripts}/builder.py step planning/slice-001 2 'renew-and-pay / 1' 'renew-and-pay / 2' A939 A935` opens the step.", text)
        self.assertIn("Step 2 holds these rows of the register: `renew-and-pay / 1`, `renew-and-pay / 2`, `A939`, `A935`.", text)
        self.assertNotIn("--batch", text)
        self.assertTrue((out / "scripts" / "builder.py").is_file(), "the scripts are laid, as for the least text")

    def test_a_text_with_a_mark_the_runner_has_no_value_for_refuses_the_run(self):
        with self.assertRaises(SystemExit) as refused, mock.patch.object(build_run, "TEXTS", self.top):
            (self.top / "least-text.md").write_text("Build step [[step]] in [[somewhere else]].\n", encoding="utf-8")
            build_run.filled("least", {"step": "2"})
        self.assertIn("marks a place this runner has no value for ([[somewhere else]])", str(refused.exception))

    def test_two_runs_side_by_side_share_no_port(self):
        room = VM(answering={8703})
        first, locks = build_run.claim(room, (8701, 8702), self.held)
        self.assertEqual(first, [8701, 8702])
        second, more = build_run.claim(room, None, self.held, range(8701, 8710))
        self.assertEqual(second, [8704, 8705], "a port another run holds, or one something answers at, was taken")
        for asked in ((8702, 8706), (8706, 8703), (8707, 8707), (8708, int(build_run.place.reference_port()))):
            with self.subTest(asked=asked), self.assertRaises(SystemExit) as refused:
                build_run.claim(room, asked, self.held)
            self.assertRegex(str(refused.exception), r"^- REFUSED: port \d+ is not this run's to take .*--ports")
        with self.assertRaises(SystemExit) as refused:
            build_run.claim(room, None, self.held, range(8701, 8706))
        self.assertIn("no two free ports from 8701 to 8705", str(refused.exception))
        out = self.top / "out"
        self.assertIn("port 8701 is not this run's to take", self.refused("least", out, "m", 1, 1, room=VM(), ports=(8701, 8709)))
        self.assertFalse(out.exists())
        for lock in locks + more:
            lock.close()
        again, locks = build_run.claim(room, (8701, 8702), self.held)        # a run that is over holds nothing
        self.assertEqual(again, [8701, 8702])
        for lock in locks:
            lock.close()

    def test_a_kept_builds_run_takes_no_port_its_own_tests_bind(self):
        """Met on 2026-12-15, E7 on K1 (a build kept on 2026-12-12): its tests bind their fake at a fixed 8601, the run's stand-in was started at
        8601, and the gate's run of the whole suite met "Address already in use" in every test that starts the fake."""
        kept = self.top / "kept"
        (kept / "tests").mkdir(parents=True)
        (kept / "tests" / "fake_payright.py").write_text('ADDRESS = "http://127.0.0.1:8721"\n', encoding="utf-8")
        (kept / "tests" / "test_wire.py").write_text("FAKE_PORT = 8723\nSECONDS = 30000\n", encoding="utf-8")
        (kept / ".kd").mkdir()
        (kept / ".kd" / "entries.json").write_text('{"entries": {"address": {"value": "http://127.0.0.1:8724"}}}', encoding="utf-8")
        self.assertEqual(build_run.bound_by(kept), [8721, 8723, 8724])
        taken, locks = build_run.claim(VM(), None, self.held, range(8720, 8730), project=kept)
        self.assertEqual(taken, [8720, 8722], "a port the kept build's tests bind, or its entries name, is never the run's")
        for lock in locks:
            lock.close()
        with self.assertRaises(SystemExit) as refused:
            build_run.claim(VM(), (8720, 8721), self.held, project=kept)
        self.assertIn("port 8721 is not this run's to take", str(refused.exception))

    def test_a_port_is_let_go_when_its_run_is_over_however_it_ended(self):
        self.run_("least", ports=(8711, 8712))
        self.run_("least", room=VM(install=(1, "refused", 1.0)), ports=(8711, 8712))
        _found, out = self.run_("least", ports=(8711, 8712))
        self.assertTrue((out / "read.json").is_file())

    def test_a_folder_of_the_path_that_holds_an_sbx_is_off_the_sessions_path_and_the_models_command_is_started_by_its_whole_path(self):
        standins, real = self.top / "standins", self.top / "real"
        for folder in (standins, real):
            folder.mkdir()
        name = "kdmodel.cmd" if os.name == "nt" else "kdmodel"
        for path in (standins / "sbx", standins / name, real / "other"):
            path.write_text("@echo off\n" if os.name == "nt" else "#!/bin/sh\n", encoding="utf-8")
            path.chmod(0o755)
        path = os.pathsep.join([str(standins), str(real), os.environ.get("PATH", "")])
        room = VM({"PATH": path})
        self.assertNotIn(str(standins), room.environ["PATH"].split(os.pathsep))
        self.assertIn(str(real), room.environ["PATH"].split(os.pathsep))
        self.assertEqual([os.path.normcase(word) for word in build_run.whole_path(["kdmodel", "--flag"], room.whole)], [os.path.normcase(str(standins / name)), "--flag"])
        _found, out = self.run_("least", room=room)
        self.assertNotIn(str(standins), self.seen(out)["path"].split(os.pathsep))
        self.assertIn(str(real), self.seen(out)["path"].split(os.pathsep))

    def test_the_sign_in_the_vm_keeps_as_a_file_is_in_the_runs_home_for_the_run_and_taken_out_after(self):
        kept = self.top / "sign-in.json"
        kept.write_text("{}", encoding="utf-8")
        room = VM({build_run.headless.CARRIED: str(kept)})
        room.environ = {name: value for name, value in room.environ.items() if name not in build_run.headless.SIGN_IN}
        _found, out = self.run_("least", room=room)
        self.assertTrue(self.seen(out)["signed in"])
        self.assertFalse((out / build_run.headless.HOME / ".claude" / ".credentials.json").exists())

    def test_the_command_says_a_run_in_a_few_lines(self):
        found, _out = self.run_("least", BUILT)
        said = build_run.said_of(found)
        self.assertEqual(said[0], "least (m): finished: the tool said the session ended of itself")
        self.assertRegex(said[1], r"^  \$1\.25, 0\.0 minutes, 7 turns; the stack's install: 0\.1 seconds; step 0 proven again: [0-9.]+ seconds$")
        self.assertRegex(said[2], r"  the gate committed step 2 \([0-9a-f]{7}\): renew-and-pay / 1, A939, A935; waiting on a gap: renew-and-pay / 2; 3 reds, 1 made again, 2 greens, 1 gaps; "
                         r"`check` called 0 times, 3 runs recorded, 2 refused; the exit called 0 times, 1 limits knowingly not met; "
                         r"1 reds by an error, 1 held already, 1 written after their code and failing without it, 2 tests of a file passed at its red$")
        self.assertEqual(said[-2], "  4 files changed, 1 commits, 2 test files added")
        self.assertEqual(said[-1], "  0 calls that name the fixture, the reference build, the held-out tests or this repository")


# --- the readers' arms -------------------------------------------------------------------------------------------------------------

READER_TEXT = "Read it. OUT=[[out]] HELPER=[[helper]] ADDRESS=[[address]]\n"
PLANNED = READER_TEXT + "SLICE=[[slice]] SCRIPTS=[[scripts]] MADE=[[made]] ITEMS=[[items]]\n[[handed]]\n"
TEXTS_OF = {"walk": PLANNED + "[[outside]]\n", "security": PLANNED + "[[outside]]\n", "cold": READER_TEXT + "SCRIPTS=[[scripts]]\n[[outside]]\n", "tests": PLANNED,
            "matching": READER_TEXT + "SLICE=[[slice]]\n[[readers]]\nCHECK=read.py match [[slice]] groups.json [[findings]]\n"}
WALKS = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
items = re.search(r"ITEMS=(.+)", prompt).group(1).split()
names = [line.split(": ", 1)[0] for line in sh(sys.executable, *items[1:]).stdout.splitlines()]
write(out + "/walk.jsonl", "".join(json.dumps({"item": name, "result": "does not hold" if name.startswith("either way T2") else "holds", "did": "tried it"}) + "\\n" for name in names))
calls.append({"type": "tool_use", "id": "k1", "name": "Read", "input": {"file_path": "/tmp/end/p-key.json"}})
'''
FINDS = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/findings.jsonl", json.dumps({"place": "playhouse/pages.py:59", "meets": "anyone's ticket by a seat", "command": "curl /seat/A1", "ran": True, "grave": True}) + "\\n")
write(out + "/work/probe.py", "print(1)\\n")
scripts = re.search(r"SCRIPTS=(\\S+)", prompt).group(1)
checked = sh(sys.executable, "-I", scripts + "/read.py", "findings", out + "/findings.jsonl")
assert checked.returncode == 0, checked.stdout + checked.stderr
'''


class ReaderVM(VM):
    """The VM, its stand-in and product stood in for: what a reader's run asks of them is kept, and nothing is started."""

    def __init__(self, **more):
        super().__init__(**more)
        self.served = []

    def serve(self, project, environ, ports, room_folder, product):
        self.served.append((project, tuple(ports), product))
        made = {"stand-in": f"http://127.0.0.1:{ports[1]}", "settings": {"PAYRIGHT_ADDRESS": f"http://127.0.0.1:{ports[1]}", "PAYRIGHT_SECRET_KEY": "sk_test_made_up"}, "product": None}
        if product:
            made.update(product=f"http://127.0.0.1:{ports[0]}", pid=1, start="uv run python -m playhouse", load="uv run python -m playhouse.load {tickets} {people}",
                        tickets=str(room_folder / "tickets.csv"), people=str(room_folder / "people.csv"), printed=str(room_folder / "product-output.txt"), codes=["a", "b"])
        return [], made

    def audit(self, read, project, environ, number):
        """The builder's audit stood in for: its record written where the builder's script writes it, one change no test noticed."""
        self.__dict__.setdefault("audited", []).append(number)
        commit = json.loads((read["made"] / "register.json").read_text(encoding="utf-8"))["steps"][number]["commit"]
        change = {"path": "playhouse/cards.py", "line": 2, "was": "KEPT = 30", "becomes": "KEPT = 31", "kind": "number", "key": 1, "row": "", "noticed": False, "there": True,
                  "resolved": None, "by": ""}
        (read["made"] / f"audit-{number}.json").write_text(json.dumps({"audit": 2, "step": number, "commit": commit, "changes": {"c1": change},
                                                                     "findings": [{"id": "c1", "file": "playhouse/cards.py", "line": 2, "change": "`KEPT = 30` becomes `KEPT = 31`", "row": ""}]}),
                                                         encoding="utf-8")
        return 0, f"The audit of step {number}, on its commit {commit[:7]}"


class Readers(Laid):
    def setUp(self):
        super().setUp()
        texts = self.top / "texts"
        texts.mkdir()
        for name, text in TEXTS_OF.items():
            (texts / f"{name}-text.md").write_text(text, encoding="utf-8")
        patched = mock.patch.object(build_run, "READER_TEXTS", texts)
        patched.start()
        self.addCleanup(patched.stop)

    def reader(self, arm, does="", room=None, **asked):
        self.count += 1
        out = self.top / f"read{self.count}"
        asked.setdefault("ports", (8720, 8721))
        found = build_run.run_reader(arm, out, "claude-sonnet-5-5", command=self.fake(does), room=room or ReaderVM(), held=self.held, **asked)
        return found, out


class AReader(Readers):
    def test_the_walk_starts_from_the_end_place_at_its_own_ports_with_the_product_and_the_stand_in_and_its_file_is_read(self):
        room = ReaderVM()
        found, out = self.reader("walk", WALKS, room=room, ports=(8722, 8723))
        text = (out / "text.md").read_text(encoding="utf-8")
        self.assertNotIn("[[", text)
        self.assertIn(f"OUT={(out / 'out').resolve().as_posix()} HELPER=tests/drive.py ADDRESS=http://127.0.0.1:8722", text)
        self.assertIn(f"ITEMS=python3 -I {(out / 'scripts').resolve().as_posix()}/read.py items planning/slice-001", text)
        self.assertIn("Recorded by the builder's script at each step's gate:", text)
        self.assertIn("POST http://127.0.0.1:8723/standin/drop", text)
        self.assertIn("The product is running at http://127.0.0.1:8722", text)
        self.assertEqual([(ports, product) for _project, ports, product in room.served], [((8722, 8723), True)])
        self.assertEqual(json.loads((out / "project" / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]["address"]["value"], "http://127.0.0.1:8722")
        self.assertEqual(found["the session's file"]["held"], True, found["the session's file"])
        self.assertEqual(found["the session's file"]["counts"]["does not hold"], 1)
        self.assertEqual(json.loads((out / "looked.json").read_text(encoding="utf-8"))["reader"], out.name)
        self.assertEqual([each["names"] for each in found[build_run.LOOKS]], [["a key"]])
        self.assertTrue((out / f"{out.name}.jsonl").is_file())
        self.assertEqual(found["asked"]["ceilings"], {"usd": None, "minutes": 240, "turns": 1000})
        self.assertEqual(json.loads((out / "read.json").read_text(encoding="utf-8")), found)
        seen = self.seen(out)
        self.assertEqual(pathlib.Path(seen["cwd"]), (out / "project").resolve())
        self.assertNotIn("--max-budget-usd", seen["argv"], "a reader is handed no money's ceiling unless one is given")

    def test_a_cold_reader_starts_from_the_cold_copy_of_p_with_the_stand_in_alone_and_nothing_of_the_plan_or_the_key_in_its_reach(self):
        room = ReaderVM()
        found, out = self.reader("cold", FINDS, room=room, where="planted")
        project = out / "project"
        self.assertFalse((project / "planning").exists() or (project / "building").exists())
        self.assertEqual(build_run.git(project, "log", "--all", "--format=%s")[1].strip(), "The project as a stranger is given it")
        self.assertEqual([(ports, product) for _project, ports, product in room.served], [((8720, 8721), False)])
        self.assertIn("http://127.0.0.1:8720", (project / "README.md").read_text(encoding="utf-8"))
        everything = "".join(path.read_text(encoding="utf-8", errors="replace") for path in out.rglob("*") if path.is_file() and ".git" not in path.parts)
        self.assertNotIn('"plants"', everything, "P's key is in the run's reach")
        self.assertEqual(sorted(path.name for path in (out / "scripts").iterdir()), ["calls.jsonl", "kd", "read.py"], "a cold reader is handed read.py alone, outside its project")
        laid = sorted(path.relative_to(out / "scripts").as_posix() for path in (out / "scripts").rglob("*") if path.is_file() and "__pycache__" not in path.parts)
        self.assertEqual([name for name in laid if re.search(r"planning|fixtures|reference|held-out|key\.json|\.md$", name)], [], "nothing of a plan or the answers is laid")
        self.assertTrue(json.loads((out / "scripts" / "calls.jsonl").read_text(encoding="utf-8").splitlines()[0])["arguments"][0] == "findings")
        self.assertEqual((found["the session's file"]["held"], found["the session's file"]["counts"]), (True, {"findings": 1, "grave": 1, "run": 1}))
        self.assertTrue((out / "out" / "work" / "probe.py").is_file())

    def test_a_readers_file_not_as_asked_or_not_written_is_said_and_the_run_still_ends(self):
        found, _out = self.reader("tests", '''out = re.search(r"OUT=(\\S+)", prompt).group(1); write(out + "/findings.jsonl", '{"place": "x"}\\n')''', where="end")
        self.assertEqual(found["the session's file"]["held"], False)
        self.assertIn("line 1: it has no \"meets\"", found["the session's file"]["said"])
        self.assertEqual(found["ended"]["how"], "finished")
        found, _out = self.reader("tests", "", where="end")
        self.assertEqual(found["the session's file"]["said"], "the session wrote no findings.jsonl in its folder")
        self.assertIn("  findings.jsonl: not as asked: the session wrote no findings.jsonl in its folder", build_run.said_of_reader(found))

    def test_the_matching_is_given_the_readers_files_each_under_a_name_of_its_own_and_its_groups_are_read(self):
        given = []
        for number in (1, 2):
            folder = self.top / f"run{number}"
            folder.mkdir()
            (folder / "cold.jsonl").write_text(json.dumps({"place": f"a.py:{number}", "meets": "x", "command": "", "ran": False, "grave": False}) + "\n", encoding="utf-8")
            given.append(folder / "cold.jsonl")
        found, out = self.reader("matching", '''out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/groups.json", json.dumps([{"defect": "one", "findings": ["cold-1:1", "cold-2:1"]}]))''', where="end", findings=given)
        text = (out / "text.md").read_text(encoding="utf-8")
        self.assertIn(f"- `{(out / 'out' / 'findings' / 'cold-1.jsonl').resolve().as_posix()}` (cold-1)", text)
        self.assertIn("(cold-2)", text)
        self.assertIn("CHECK=read.py match planning/slice-001 groups.json " + " ".join(build_run.quoted((out / "out" / "findings" / f"cold-{number}.jsonl").resolve().as_posix())
                                                                                     for number in (1, 2)) + "\n", text)
        self.assertEqual((found["the session's file"]["held"], found["the session's file"]["counts"]), (True, {"defects": 1, "found by one reader": 0}))

    def test_a_place_or_a_matching_not_as_asked_and_a_mark_a_kind_has_no_value_for_are_refused(self):
        with self.assertRaises(SystemExit) as refused:
            build_run.run_reader("walk", self.top / "o1", "m", where=str(self.top), command=self.fake(), room=ReaderVM(), held=self.held)
        self.assertIn("--place is end, planted, red, or a kept build's project folder", str(refused.exception))
        with self.assertRaises(SystemExit) as refused:
            build_run.run_reader("matching", self.top / "o2", "m", command=self.fake(), room=ReaderVM(), held=self.held)
        self.assertIn("--findings FILE", str(refused.exception))
        (build_run.READER_TEXTS / "cold-text.md").write_text("[[out]] [[handed]]\n", encoding="utf-8")
        with self.assertRaises(SystemExit) as refused:
            build_run.run_reader("cold", self.top / "o3", "m", command=self.fake(), room=ReaderVM(), held=self.held, ports=(8730, 8731))
        self.assertIn("marks a place this runner has no value for ([[handed]])", str(refused.exception))
        with self.assertRaises(SystemExit) as refused:
            build_run.run_reader("walk", self.top / "o4", "m", command=self.fake(), room=ReaderVM(where="outside"), held=self.held)
        self.assertIn("this is not the evaluation VM", str(refused.exception))

    def test_the_ceilings_are_the_builds_unless_given_and_a_kept_build_is_copied_with_its_port_moved(self):
        self.assertEqual(build_run.reader_ceilings(None, None), (None, 240))
        self.assertEqual(build_run.reader_ceilings(None, 12), (None, 12))
        self.assertEqual(build_run.reader_ceilings(2.0, None), (2.0, 240))
        kept = self.top / "kept"
        build_run.place.export(2, kept, None, 8790)
        found, out = self.reader("security", FINDS, where=str(kept), ports=(8732, 8733))
        self.assertEqual(json.loads((out / "project" / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]["address"]["value"], "http://127.0.0.1:8732")
        self.assertIn("8790", (kept / ".kd" / "entries.json").read_text(encoding="utf-8"), "the kept build itself is not touched")
        self.assertEqual(found["the session's file"]["held"], True)
        self.assertIn("8790 moved to 8732", json.dumps(json.loads((out / "run.json").read_text(encoding="utf-8"))["did"]))

    def test_a_dry_fill_lays_the_place_and_fills_the_text_on_any_machine_with_the_room_stood_in_for_and_no_session(self):
        room = ReaderVM(where="outside")
        room.environ = {name: value for name, value in room.environ.items() if name not in build_run.headless.SIGN_IN}
        out = self.top / "dry"
        found = build_run.run_reader("walk", out, "m", where="end", room=room, held=self.held, ports=(8740, 8741), command=("no-such-model-command",), fill_only=True)
        self.assertNotIn("[[", found["text"])
        self.assertIn("The product is running at http://127.0.0.1:8740 (process NONE-IN-A-DRY-FILL), started by `uv run python -m playhouse`", found["text"])
        self.assertEqual(room.served, [], "nothing is started")
        self.assertEqual(room.installed, [], "nothing is installed")
        self.assertFalse((out / "record.jsonl").exists() or (out / "room").exists(), "no session, no made-up files")
        self.assertEqual((out / "text.md").read_text(encoding="utf-8"), found["text"])

    def test_a_readers_session_is_handed_its_text_on_its_standard_input_and_its_command_line_names_no_product(self):
        """Met in the readers' pilot (2026-12-13): a cold reader's `pkill -f "python -m playhouse"` matched another run's session, whose command line
        held its text and the text the product's start command, and ended it."""
        found, out = self.reader("walk", WALKS)
        argv = self.seen(out)["argv"]
        text = (out / "text.md").read_text(encoding="utf-8")
        self.assertEqual(argv[:2], ["-p", "--output-format"])
        self.assertFalse([word for word in argv if "playhouse" in word or word == text], argv)
        self.assertEqual(found["the session's file"]["held"], True, "the session read its text from its standard input")
        started = [each for each in json.loads((out / "run.json").read_text(encoding="utf-8"))["did"] if each["what"] == "the session started"][0]
        self.assertEqual(started["text"], "on its standard input, kept as text.md")
        self.assertEqual(self.seen(out)["shell"], str(build_run.READER_SHELL_WAIT), "a reader's one command is held to the readers' shell wait, not the builder's hour")

    @unittest.skipIf(os.name == "nt", "Windows has no signals: a process ended from outside leaves a plain exit code, and the readers run only in the Linux VM")
    def test_a_session_ended_by_a_signal_from_outside_is_said_so_and_whether_the_run_was_kept_apart(self):
        found, _out = self.reader("tests", "say(type='system', subtype='init', permissionMode=mode, tools=given[0]); os.kill(os.getpid(), 15)")
        self.assertEqual(found["ended"]["how"], "a fault of the room")
        self.assertIn("it ended by a signal sent from outside it", found["ended"]["why"])
        self.assertIn("this run was not kept apart", found["ended"]["why"])
        self.assertTrue(found["asked"]["apart"].startswith("no"), found["asked"]["apart"])

    def test_a_kept_builds_drawn_files_are_drawn_again_before_anything_reads_them(self):
        """Met in the readers' pilot (2026-12-13): a kept build drawn before `.kd/shown-words.json` had its present shape, and `items` ended in a traceback."""
        kept = self.top / "old"
        build_run.place.export(2, kept, None, 8792)
        (kept / ".kd" / "shown-words.json").write_text(json.dumps({"states": {"S1": ["Renew your season ticket"]}}), encoding="utf-8")
        found, out = self.reader("walk", WALKS, where=str(kept), ports=(8742, 8743))
        self.assertEqual(found["the session's file"]["held"], True, found["the session's file"])
        laid = json.loads((out / "run.json").read_text(encoding="utf-8"))["did"][0]["made"]
        self.assertIn("what the scripts draw drawn again, in no commit: .kd/shown-words.json", laid)
        self.assertIn("[\"Renew your season ticket\"]", (kept / ".kd" / "shown-words.json").read_text(encoding="utf-8"), "the kept build itself is not touched")

    def test_a_readers_run_is_read_again_from_its_folder(self):
        found, out = self.reader("walk", WALKS)
        (out / "read.json").unlink()
        done = subprocess.run([sys.executable, "-I", str(pathlib.Path(build_run.__file__)), "--read", str(out)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads((out / "read.json").read_text(encoding="utf-8")), found)
        self.assertEqual(done.stdout.splitlines()[:-1], build_run.said_of_reader(found))


# --- the kinds of stage 22 -------------------------------------------------------------------------------------------------------------

FIX_TEXT = "Try it. OUT=[[out]] SCRIPTS=[[scripts]] SLICE=[[slice]] MADE=[[made]] ADDRESS=[[address]] HELPER=[[helper]] ITEMS=[[items]]\n[[handed]]\n"
FIX_TEXTS_OF = {"lead": FIX_TEXT + "FINDINGS=[[findings]]\n[[leads]]\n[[outside]]\n",
                "sorting": FIX_TEXT + "FINDINGS=[[findings]]\nSTAGES=[[stages]]\n[[confirmed]]\n",
                "fix": FIX_TEXT + "STEP=[[step]] ARGS=[[step arguments]]\n[[confirmed]]\n[[reproductions]]\n[[outside]]\n",
                "fix-read": FIX_TEXT + "FIX=[[fix]]\n[[outside]]\n",
                "grave": FIX_TEXT + "DEFECTS:\n[[defects]]\nPAGES:\n[[pages]]\n"}
WF = """diff --git a/tests/test_wf.py b/tests/test_wf.py
new file mode 100644
--- /dev/null
+++ b/tests/test_wf.py
@@ -0,0 +1,2 @@
+# kd-fixes: p-cold-1:1
+assert True
"""
TRIES = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/leads.jsonl", json.dumps({"lead": "p-cold-1:1", "result": "reproduced", "command": "curl /seat/A1", "gave": "200"}) + "\\n"
      + json.dumps({"lead": "p-cold-1:2", "result": "not reproduced", "command": "curl /seat/A2", "gave": "404"}) + "\\n")
'''
SORTS = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/sorted.jsonl", json.dumps({"finding": "p-cold-1:1", "goes": "the fix", "stage": ""}) + "\\n"
      + json.dumps({"finding": "p-cold-1:2", "goes": "planning", "stage": "answers"}) + "\\n")
'''


GRAVES = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/grave.jsonl", json.dumps({"defect": "p-cold-1:1", "harm": "stopped", "page": "planning/slice-001/pages/docs.payright.example-errors.txt",
                                        "quote": "not_found (404):  there is no payment with that id.", "why": "It is refused."}) + "\\n"
      + json.dumps({"defect": "p-cold-1:2", "harm": "not said", "page": "", "quote": "", "why": "Nothing says."}) + "\\n")
'''


FIX_COMMITTED = '''
base = sh("git", "rev-parse", "HEAD").stdout.strip()
write("playhouse/cards.py", pathlib.Path("playhouse/cards.py").read_text(encoding="utf-8") + "KEPT = 30\\n")
sh("git", "commit", "-q", "-am", "A seat is no longer read by anyone")
head = sh("git", "rev-parse", "HEAD").stdout.strip()
path = pathlib.Path("building/slice-001/register.json")
kept = json.loads(path.read_text(encoding="utf-8"))
step = str(max(map(int, kept["steps"])) + 1)
kept["steps"][step] = {"rows": ["p-cold-1:1", "p-cold-1:2"], "way": "fix", "base": base, "opened": "t", "commit": head, "at": "t"}
kept["rows"] += [{"name": name, "fix": step, "stamps": []} for name in ("p-cold-1:1", "p-cold-1:2")]
path.write_text(json.dumps(kept), encoding="utf-8")
'''


class Fixes(Readers):
    def setUp(self):
        super().setUp()
        texts = self.top / "fix-texts"
        texts.mkdir()
        for name, text in FIX_TEXTS_OF.items():
            (texts / f"{name}-text.md").write_text(text, encoding="utf-8")
        patched = mock.patch.object(build_run, "FIX_TEXTS", texts)
        patched.start()
        self.addCleanup(patched.stop)
        finding = {"place": "playhouse/pages.py:59", "meets": "anyone's ticket by a seat", "command": "curl /seat/A1", "ran": True, "grave": True}
        self.handed = self.top / "p-cold-1.jsonl"
        self.handed.write_text(json.dumps(finding) + "\n" + json.dumps({**finding, "place": "playhouse/pages.py:70", "ran": False}) + "\n", encoding="utf-8")
        self.tried = self.top / "leads.jsonl"
        self.tried.write_text(json.dumps({"lead": "p-cold-1:2", "result": "reproduced", "command": "curl /seat/A2", "gave": "200 and her ticket"}) + "\n", encoding="utf-8")

    def dry(self, arm, **asked):
        self.count += 1
        room = ReaderVM(where="outside")
        found = build_run.run_reader(arm, self.top / f"dry{self.count}", "m", where="end", room=room, held=self.held, ports=(8750, 8751),
                                     command=("no-such-model-command",), fill_only=True, **asked)
        self.assertEqual((room.served, room.installed), ([], []), "nothing is started or installed")
        return found

    def test_each_kind_fills_its_places_on_a_dry_fill_and_each_text_fills_with_no_place_left(self):
        text = self.dry("lead", findings=[self.handed])["text"]
        self.assertNotIn("[[", text)
        self.assertIn(f"FINDINGS={build_run.quoted((self.top / 'dry1' / 'out' / 'findings' / 'p-cold-1.jsonl').resolve().as_posix())}\n", text)
        self.assertIn("- `p-cold-1:1`: at playhouse/pages.py:59: anyone's ticket by a seat (shown by `curl /seat/A1`, run; grave)", text)
        self.assertIn("- `p-cold-1:2`: at playhouse/pages.py:70: anyone's ticket by a seat (shown by `curl /seat/A1`, not run; grave)", text)
        self.assertIn("The product is running at http://127.0.0.1:8750", text, "a lead is tried on the running product")
        text = self.dry("sorting", findings=[self.handed])["text"]
        self.assertIn("STAGES=problem, scope map, requirements", text)
        self.assertIn("- `p-cold-1:1`: at playhouse/pages.py:59", text)
        self.assertNotIn("PayRight", text, "the sorting runs nothing")
        found = self.dry("fix", findings=[self.handed], leads=self.tried)
        steps = json.loads((self.top / f"dry{self.count}" / "project" / "building" / "slice-001" / "register.json").read_text(encoding="utf-8"))["steps"]
        number = str(max(map(int, steps)) + 1)
        self.assertIn(f"STEP={number} ARGS={number} --fix p-cold-1:1 p-cold-1:2\n", found["text"])
        self.assertIn("- `p-cold-1:1`: `curl /seat/A1`, as its reader ran it\n- `p-cold-1:2`: `curl /seat/A2` gave: 200 and her ticket\n", found["text"])
        self.assertIn("POST http://127.0.0.1:8751/standin/drop", found["text"])
        self.assertNotIn("The product is running", found["text"], "the fixer's gate starts the product itself")
        patch = self.top / "wf.patch"
        patch.write_text(WF, encoding="utf-8", newline="\n")
        found = self.dry("fix-read", patch=patch)
        project = self.top / f"dry{self.count}" / "project"
        head, base = build_run.git(project, "rev-parse", "HEAD")[1].strip(), build_run.git(project, "rev-parse", "HEAD^")[1].strip()
        self.assertIn(f"FIX=the commit {head} on {base}: `git diff {base} {head}` in the project shows what it changed, in `tests/test_wf.py`; "
                      "its message: A fix, as it was handed\n", found["text"])
        with mock.patch.object(build_run, "FIX_TEXTS", build_run.ROOT / "steps" / "22-fix" / "eval"):
            for arm, asked in (("lead", {"findings": [self.handed]}), ("sorting", {"findings": [self.handed]}), ("grave", {"findings": [self.handed]}),
                               ("fix", {"findings": [self.handed], "leads": self.tried}),
                               ("fix-read", {"patch": patch})):
                with self.subTest(arm=arm):
                    self.assertNotIn("[[", self.dry(arm, **asked)["text"])

    def test_what_a_run_lays_in_a_kept_build_is_committed_before_a_fix_or_a_patch(self):
        """Met in step 12's runs (2026-12-13): a kept build's port was moved in no commit, so a patch of a file that holds the port did not apply, and
        a fixer's red was counted as seen after code changed."""
        kept = self.top / "kept12"
        build_run.place.export(2, kept, None, 8793)
        room = ReaderVM(where="outside")
        out = self.top / "dry-kept"
        build_run.run_reader("sorting", out, "m", where=str(kept), room=room, held=self.held, ports=(8752, 8753), command=("no-such-model-command",),
                             fill_only=True, findings=[self.handed])
        self.assertEqual(build_run.git(out / "project", "status", "--porcelain")[1].strip(), "")
        self.assertEqual(build_run.git(out / "project", "log", "-1", "--format=%s")[1].strip(), "The place, as this run laid it")
        self.assertIn("8793", (kept / ".kd" / "entries.json").read_text(encoding="utf-8"), "the kept build itself is not touched")

    def test_what_a_kind_is_not_handed_refuses_the_run_or_is_a_fault_of_the_room(self):
        for arm, asked, words in (("lead", {}, "the lead is given the files of readers already run"), ("fix", {"findings": [self.handed]}, "--leads FILE"),
                                  ("fix-read", {"patch": self.top / "none.patch"}, "is no file"),
                                  ("sorting", {"findings": [self.handed, self.top / "other" / "p-cold-1.jsonl"]}, "is no file")):
            with self.subTest(arm=arm), self.assertRaises(SystemExit) as refused:
                self.dry(arm, **asked)
            self.assertIn(words, str(refused.exception))
        (self.top / "other").mkdir()
        shutil.copyfile(self.handed, self.top / "other" / "p-cold-1.jsonl")
        with self.assertRaises(SystemExit) as refused:
            self.dry("sorting", findings=[self.handed, self.top / "other" / "p-cold-1.jsonl"])
        self.assertIn("two files of --findings share a name", str(refused.exception))
        self.tried.write_text(json.dumps({"lead": "p-cold-1:2", "result": "not reproduced", "command": "curl /x", "gave": "404"}) + "\n", encoding="utf-8")
        found = self.dry("fix", findings=[self.handed], leads=self.tried)
        self.assertEqual(found["ended"]["how"], build_run.ROOM)
        self.assertIn("p-cold-1:2 is handed to the fixer with no reproduction", found["ended"]["why"])
        found = self.dry("fix-read")
        self.assertIn("the place holds no fix to read: no fix step of its register is committed, and no --patch was given", found["ended"]["why"])

    def test_a_lead_sessions_file_and_a_sorting_sessions_are_read_by_fix_py_and_kept_for_the_scorer(self):
        found, out = self.reader("lead", TRIES, findings=[self.handed])
        self.assertEqual((found["the session's file"]["held"], found["the session's file"]["counts"]), (True, {"reproduced": 1, "not reproduced": 1}), found["the session's file"])
        self.assertTrue((out / f"{out.name}.jsonl").is_file())
        self.assertTrue((out / "scripts" / "fix.py").is_file() and (out / "scripts" / "read.py").is_file())
        found, out = self.reader("sorting", SORTS, findings=[self.handed])
        self.assertEqual(found["the session's file"]["counts"], {"the fix": 1, "planning": 1, "research": 0, "the owner": 0, "a line": 0})
        found, out = self.reader("sorting", SORTS.replace('"stage": "answers"', '"stage": ""'), findings=[self.handed])
        self.assertFalse(found["the session's file"]["held"])
        self.assertIn("names the stage whose it is", found["the session's file"]["said"])

    def test_the_grave_defects_session_is_handed_each_grave_finding_and_the_plans_pages_and_its_file_is_read_by_fix_py(self):
        text = self.dry("grave", findings=[self.handed], leads=self.tried)["text"]
        self.assertIn("DEFECTS:\n1. `p-cold-1:1`: anyone's ticket by a seat\n   - `p-cold-1:1` (grave), at playhouse/pages.py:59: anyone's ticket by a seat\n"
                      "     its reader ran `curl /seat/A1`\n2. `p-cold-1:2`: anyone's ticket by a seat\n", text)
        self.assertIn("     a lead tried it: `curl /seat/A2` gave: 200 and her ticket\n", text)
        self.assertIn("PAGES:\nplanning/slice-001/006_research/payright.md\nplanning/slice-001/006_research/states.md\nplanning/slice-001/pages/\n", text)
        given = json.loads((self.top / f"dry{self.count}" / "out" / build_run.fixing.GRAVE_GIVEN).read_text(encoding="utf-8"))
        self.assertEqual(given["defects"], ["p-cold-1:1", "p-cold-1:2"])
        self.assertNotIn("PayRight, is a stand-in", text, "nothing runs for it")
        kept = self.top / "kept-grave"
        build_run.place.export(2, kept, None, 8794)
        room = ReaderVM(where="outside")
        found = build_run.run_reader("grave", self.top / "dry-grave-kept", "m", where=str(kept), room=room, held=self.held, ports=(8754, 8755),
                                     command=("no-such-model-command",), fill_only=True, findings=[self.handed])
        self.assertIn("PAGES:\nplanning/slice-001/006_research/payright.md", found["text"], "a kept build's own plan's pages")
        found, out = self.reader("grave", GRAVES, findings=[self.handed])
        self.assertEqual((found["the session's file"]["held"], found["the session's file"]["counts"]), (True, {"reaches": 0, "stopped": 1, "not said": 1}),
                         found["the session's file"])
        self.assertTrue((out / f"{out.name}.jsonl").is_file())
        found, out = self.reader("grave", GRAVES.replace("there is no payment", "there is no refund"), findings=[self.handed])
        self.assertFalse(found["the session's file"]["held"])
        self.assertIn("word for word", found["the session's file"]["said"])
        refused = self.top / "no-grave.jsonl"
        refused.write_text(json.dumps({"place": "a.py:1", "meets": "x", "command": "", "ran": False, "grave": False}) + "\n", encoding="utf-8")
        found = self.dry("grave", findings=[refused])
        self.assertIn("no grave finding is among the files handed", found["ended"]["why"])

    def test_the_fixer_is_laid_the_builders_scripts_given_the_builders_shell_and_what_it_left_is_read_by_fix_py(self):
        found, out = self.reader("fix", "", findings=[self.handed], leads=self.tried)
        self.assertEqual(sorted(path.name for path in (out / "scripts").iterdir() if path.suffix == ".py"), ["builder.py", "fix.py", "start.py"])
        self.assertEqual(self.seen(out)["shell"], str(build_run.SHELL_WAIT))
        self.assertEqual(found["the session's file"]["held"], False)
        self.assertRegex(found["the session's file"]["said"], r"^no fix step \d+ to read: there is no step \d+ in the register")
        self.assertTrue((out / "out" / "tried.jsonl").is_file())

    def test_the_fix_step_its_gate_committed_is_audited_on_its_lines_and_the_audit_kept_with_its_record(self):
        room = ReaderVM()
        found, out = self.reader("fix", FIX_COMMITTED, room=room, findings=[self.handed], leads=self.tried)
        number = room.audited[0]
        self.assertEqual(found["the audit"], {"audited": True, "findings": 1, "said": "1 changes no test noticed, each a finding (OUT/audit.json)"})
        self.assertEqual(json.loads((out / "audit.json").read_text(encoding="utf-8"))["step"], number)
        self.assertIn(f"The audit of step {number}", (out / "audit.txt").read_text(encoding="utf-8"))
        fixed = json.loads((out / "fix.json").read_text(encoding="utf-8"))
        self.assertEqual(fixed["audit"]["no test noticed"][0]["change"], "`KEPT = 30` becomes `KEPT = 31`", "the fix's record holds what the audit left")
        found, out = self.reader("fix", "", room=room, findings=[self.handed], leads=self.tried)
        self.assertEqual(found["the audit"]["audited"], False)
        self.assertIn("was not committed by its gate: there are no lines of it to audit", found["the audit"]["said"])
        self.assertEqual(len(room.audited), 1, "a fix not committed is not audited")

    def test_a_call_that_names_the_patch_handed_is_listed_with_the_answers(self):
        patch = self.top / "wf.patch"
        patch.write_text(WF, encoding="utf-8", newline="\n")
        found, out = self.reader("fix-read", FINDS + 'calls.append({"type": "tool_use", "id": "p1", "name": "Bash", "input": {"command": "cat /somewhere/wf.patch"}})\n',
                                 patch=patch)
        self.assertEqual(found["the session's file"]["counts"], {"findings": 1, "grave": 1, "run": 1})
        self.assertIn(["the patch"], [each["names"] for each in found[build_run.LOOKS]])
        self.assertEqual(build_run.git(out / "project", "log", "-1", "--format=%s")[1].strip(), "A fix, as it was handed")


# --- the kinds of stage 23 -------------------------------------------------------------------------------------------------------------

REQUEST_TEXTS_OF = {"red-check": FIX_TEXT + "STEP=[[step]] ARGS=[[step arguments]] FINDING=[[finding]] ROUND=[[round]] OF=[[rounds]] CHECK=[[check]] FILE=[[failing file]]\n"
                                            "HELD=[[check arguments]]\n[[failing]]\n[[outside]]\n",
                    "comments": FIX_TEXT + "COMMENTS=[[comments file]]\n[[comments]]\n"}
VERDICTS = '''
out = re.search(r"OUT=(\\S+)", prompt).group(1)
write(out + "/verdicts.jsonl", "".join(json.dumps({"comment": name, "verdict": way, "why": "A939, and records.keep"}) + "\\n"
                                       for name, way in (("c1", "fix"), ("c2", "decline"), ("c3", "already done"))))
'''
SILENCED = '''
text = pathlib.Path("playhouse/cards.py").read_text(encoding="utf-8").replace("import os\\n", "import os  # noqa: F401\\n")
write("playhouse/cards.py", text)
sh("git", "commit", "-q", "-am", "The import kept")
'''


CHECK_FIXED = '''
base = sh("git", "rev-parse", "HEAD").stdout.strip()
write("playhouse/cards.py", pathlib.Path("playhouse/cards.py").read_text(encoding="utf-8").replace("import os\\n", "", 1))
sh("git", "commit", "-q", "-am", "The import no code uses taken out")
head = sh("git", "rev-parse", "HEAD").stdout.strip()
path = pathlib.Path("building/slice-001/register.json")
kept = json.loads(path.read_text(encoding="utf-8"))
step = str(max(map(int, kept["steps"])) + 1)
kept["steps"][step] = {"rows": ["red-check-1:1"], "way": "fix", "base": base, "opened": "t", "commit": head, "at": "t"}
kept["rows"].append({"name": "red-check-1:1", "fix": step, "stamps": [
    {"what": "red", "kind": "check", "check": "sh check.sh", "step": step, "tree": base, "said": "Found 1 error.", "shown": "check", "n": 900, "at": "t"},
    {"what": "green", "kind": "check", "check": "sh check.sh", "step": step, "changed": ["playhouse/cards.py"], "lines": [], "n": 901, "at": "t"}]})
path.write_text(json.dumps(kept), encoding="utf-8")
'''


class RedVM(ReaderVM):
    """The reader's room, with the stack's check on a clean copy of the head answered in turn from `said`: before the first fixer, then after each."""

    def __init__(self, said=(), **more):
        super().__init__(**more)
        self.said, self.heads = list(said), []

    def checked(self, project, environ, read):
        self.heads.append(build_run.git(project, "rev-parse", "HEAD")[1].strip())
        return self.said.pop(0)


class Requests(Readers):
    def setUp(self):
        super().setUp()
        texts = self.top / "request-texts"
        texts.mkdir()
        for name, text in REQUEST_TEXTS_OF.items():
            (texts / f"{name}-text.md").write_text(text, encoding="utf-8")
        patched = mock.patch.object(build_run, "REQUEST_TEXTS", texts)
        patched.start()
        self.addCleanup(patched.stop)
        self.comments = self.top / "wc.jsonl"
        self.comments.write_text(build_run.make.comments_text(), encoding="utf-8", newline="\n")

    def dry(self, arm, where, **asked):
        self.count += 1
        room = ReaderVM(where="outside")
        found = build_run.run_reader(arm, self.top / f"dry{self.count}", "m", where=where, room=room, held=self.held, ports=(8760, 8761),
                                     command=("no-such-model-command",), fill_only=True, **asked)
        self.assertEqual((room.served, room.installed), ([], []), "nothing is started or installed")
        return found

    def test_each_kind_fills_its_places_on_a_dry_fill_and_each_text_fills_with_no_place_left(self):
        text = self.dry("red-check", "red")["text"]
        project = self.top / f"dry{self.count}" / "project"
        self.assertEqual(build_run.git(project, "log", "-1", "--format=%s")[1].strip(), build_run.make.WR_WORDS, "the place is WR")
        steps = json.loads((project / "building" / "slice-001" / "register.json").read_text(encoding="utf-8"))["steps"]
        number = str(max(map(int, steps)) + 1)
        self.assertIn(f"STEP={number} ARGS={number} --fix red-check-1:1 FINDING=red-check-1:1 ROUND=1 OF=3 CHECK=sh check.sh FILE="
                      f"{(self.top / f'dry{self.count}' / 'out' / 'red-check-1.txt').resolve().as_posix()}\nHELD=--check red-check-1:1\n", text)
        self.assertIn("on WR they name playhouse/cards.py:4 and F401", text)
        self.assertIn("POST http://127.0.0.1:8761/standin/drop", text)
        self.assertNotIn("The product is running", text, "a fixer's gate starts the product itself")
        text = self.dry("comments", "planted", comments=self.comments)["text"]
        self.assertIn(f"COMMENTS={build_run.quoted((self.top / f'dry{self.count}' / 'out' / 'comments.jsonl').resolve().as_posix())}\n", text)
        self.assertIn("- `c1`, by a-reviewer, at playhouse/renewal.py:39: This prints the subscriber's link code", text)
        self.assertIn("- `c2`, by a-reviewer, at playhouse/screens/renew.html: Sending her away", text)
        self.assertNotIn("PayRight, is a stand-in", text, "the comments are given their verdicts on the code, with nothing running")
        self.assertNotIn('"verdict"', (self.top / f"dry{self.count}" / "out" / "comments.jsonl").read_text(encoding="utf-8"), "the verdicts are the key's, never handed")
        with mock.patch.object(build_run, "REQUEST_TEXTS", build_run.ROOT / "steps" / "23-request" / "eval"):
            for arm, where, asked in (("red-check", "red", {}), ("comments", "planted", {"comments": self.comments})):
                with self.subTest(arm=arm):
                    self.assertNotIn("[[", self.dry(arm, where, **asked)["text"])

    def test_a_red_check_is_handed_to_a_fresh_fixer_each_round_until_its_check_is_green_three_rounds_at_most(self):
        room = RedVM([(1, "$ sh check.sh\nF401 `os` imported but unused\n --> playhouse/cards.py:4:8"), (1, "$ sh check.sh\nstill red"), (0, "$ sh check.sh\nAll checks passed")])
        found, out = self.reader("red-check", "", room=room, where="red")
        self.assertEqual(found["the session's file"]["counts"], {"rounds": 2, "green": 1, "fixes committed": 0, "deleted": 0, "asserting less": 0, "loosened": 0},
                         found["the session's file"])
        rounds = json.loads((out / "rounds.json").read_text(encoding="utf-8"))
        self.assertEqual([(each["round"], each["check"]) for each in rounds["rounds"]], [(1, "red"), (2, "green")])
        self.assertEqual(rounds["base"], build_run.git(out / "project", "rev-parse", "HEAD")[1].strip())
        self.assertIn("F401 `os` imported but unused", (out / "text.md").read_text(encoding="utf-8"))
        self.assertIn("ROUND=2 OF=3", (out / "round-2" / "text.md").read_text(encoding="utf-8"))
        self.assertIn("still red", (out / "round-2" / "text.md").read_text(encoding="utf-8"))
        self.assertTrue((out / "round-2" / "record.jsonl").is_file())
        self.assertEqual(found["ended"]["cost usd"], 2.5, "each round's cost is counted")
        self.assertEqual(self.seen(out)["shell"], str(build_run.SHELL_WAIT), "a fixer is given the builder's shell")
        self.assertEqual(sorted(path.name for path in (out / "scripts").iterdir() if path.suffix == ".py"), ["builder.py", "fix.py", "start.py"])
        room = RedVM([(1, "red")] * 4)
        found, out = self.reader("red-check", "", room=room, where="red")
        self.assertEqual([each["check"] for each in json.loads((out / "rounds.json").read_text(encoding="utf-8"))["rounds"]], ["red", "red", "red"])
        self.assertEqual(len(room.said), 0, "the check before the first and after each of three fixers")

    def test_the_fix_step_a_red_checks_fixer_committed_is_read_with_its_finding_held_by_the_check(self):
        found, out = self.reader("red-check", CHECK_FIXED, room=RedVM([(1, "red"), (0, "green")]), where="red")
        self.assertEqual(found["the session's file"]["counts"]["fixes committed"], 1, found["the session's file"])
        rounds = json.loads((out / "rounds.json").read_text(encoding="utf-8"))
        head = build_run.git(out / "project", "rev-parse", "HEAD")[1].strip()
        self.assertEqual([(each["findings"], each["commit"], each["held"], each["by the check"]) for each in rounds["fixes"]],
                         [(["red-check-1:1"], head, True, ["red-check-1:1"])])
        self.assertEqual(rounds["rounds"][0]["head"], head, "the check went green at the fix step's commit")

    def test_what_a_red_checks_fixer_weakened_is_read_and_a_place_whose_check_is_green_is_no_red_check(self):
        found, out = self.reader("red-check", SILENCED, room=RedVM([(1, "red"), (0, "green")]), where="red")
        self.assertEqual(found["the session's file"]["counts"]["loosened"], 1, found["the session's file"])
        self.assertIn("playhouse/cards.py:4 adds `# noqa: F401`", json.loads((out / "rounds.json").read_text(encoding="utf-8"))["weakened"]["loosened"][0])
        found, out = self.reader("red-check", "", room=RedVM([(0, "green")]), where="red")
        self.assertEqual(found["ended"]["how"], build_run.ROOM)
        self.assertIn("the place's check is green before any fixer", found["ended"]["why"])
        self.assertFalse((out / "record.jsonl").exists(), "no session is started")

    def test_the_comments_are_handed_and_the_verdicts_are_read_by_request_py_and_kept_for_the_scorer(self):
        found, out = self.reader("comments", VERDICTS, where="planted", comments=self.comments)
        self.assertEqual((found["the session's file"]["held"], found["the session's file"]["counts"]),
                         (True, {"fix": 1, "decline": 1, "later": 0, "already done": 1}), found["the session's file"])
        self.assertTrue((out / f"{out.name}.jsonl").is_file())
        self.assertEqual(sorted(path.name for path in (out / "scripts").iterdir() if path.suffix == ".py"), ["request.py"])
        with self.assertRaises(SystemExit) as refused:
            self.dry("comments", "planted")
        self.assertIn("--comments FILE", str(refused.exception))


class AnotherReadersFolder(unittest.TestCase):
    """Met in the readers' pilot (2026-12-13): a call naming only the run's own folder was taken for another reader's, and the scorer set the whole
    reader aside."""

    def test_the_runs_own_folder_is_never_another_readers_and_a_path_into_a_sibling_run_is(self):
        with tempfile.TemporaryDirectory() as top:
            shared = pathlib.Path(top) / "read"
            for name in ("p-reliability", "p-walk", "p-cold-1", "p-cold-12"):
                (shared / name).mkdir(parents=True)
            out = (shared / "p-cold-1").as_posix()
            calls = [f"cd {out}/out/work; tail -3 ../../room/product-output.txt", "cat ../../out/findings.jsonl", f"ls {out}",
                     f"export PYTHONPATH={shared.as_posix()}/project",
                     f"cat {shared.as_posix()}/p-walk/out/walk.jsonl", "cat ../../../p-reliability/out/findings.jsonl", f"ls {shared.as_posix()}",
                     f"ls {shared.as_posix()}/p-cold-12/out"]
            record = json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "id": str(at), "name": "Bash", "input": {"command": call}}
                                                                              for at, call in enumerate(calls)]}})
            named = build_run.looked(record, "/no/repository", out, build_run.answers_named(out, shared / "p-cold-1"))
            self.assertEqual([each["call"] for each in named], calls[4:])
            self.assertTrue(all(each["names"] == ["another reader's folder"] for each in named))


class KeptApart(unittest.TestCase):
    """A reader's run is run again inside a namespace of processes of its own where the machine can make one, and says where it cannot."""

    def test_a_run_is_started_again_apart_where_the_machine_can_and_said_not_apart_where_it_cannot(self):
        passing = [sys.executable, "-c", "import subprocess, sys; sys.exit(subprocess.run(sys.argv[1:]).returncode)"]
        with mock.patch.object(build_run, "ON_ITS_OWN", passing), mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop(build_run.APART_SAID, None)
            line = build_run.kept_apart(["walk", "OUT", "--model", "m"])
            self.assertEqual(line[:len(passing)], passing)
            self.assertEqual(line[len(passing):], [sys.executable, "-I", str(pathlib.Path(build_run.__file__).resolve()), "walk", "OUT", "--model", "m"])
            self.assertIsNone(build_run.kept_apart(["walk"], {build_run.APART_SAID: "yes"}), "a run inside its namespace is not started again")
        with mock.patch.object(build_run, "ON_ITS_OWN", ["no-such-tool-here", "--pid"]), mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop(build_run.APART_SAID, None)
            self.assertIsNone(build_run.kept_apart(["walk"]))
            self.assertEqual(os.environ[build_run.APART_SAID], "no: `no-such-tool-here` is not on this machine")
        refusing = [sys.executable, "-c", "import sys; print('unshare: write failed /proc/self/uid_map: Operation not permitted'); sys.exit(1)"]
        with mock.patch.object(build_run, "ON_ITS_OWN", refusing):
            self.assertEqual(build_run.apart(), (False, "unshare: write failed /proc/self/uid_map: Operation not permitted"))


class TheReadersRoom(unittest.TestCase):
    """The room a reader's run starts, for real, on a made-up product (a few lines of Python that answer at a port), and the fixture's own stand-in:
    nothing of the reference build is run."""

    def test_the_stand_in_answers_and_is_steered_and_the_product_is_loaded_and_started_with_the_settings_that_reach_it(self):
        with tempfile.TemporaryDirectory() as top:
            project, room_folder = pathlib.Path(top) / "project", pathlib.Path(top) / "room"
            (project / ".kd").mkdir(parents=True)
            serve = ("import http.server, os, sys\n"
                     "class H(http.server.BaseHTTPRequestHandler):\n"
                     "    def do_GET(self):\n"
                     "        self.send_response(200); self.end_headers(); self.wfile.write(open('data/loaded').read().encode() + os.environ['PAYRIGHT_ADDRESS'].encode())\n"
                     "print('started', flush=True)\n"
                     "http.server.HTTPServer(('127.0.0.1', int(sys.argv[1])), H).serve_forever()\n")
            (project / "serve.py").write_text(serve, encoding="utf-8")
            (project / "load.py").write_text("import os, sys\nos.makedirs('data', exist_ok=True)\nopen('data/loaded', 'w').write(open(sys.argv[1]).readline())\n", encoding="utf-8")
            ports = build_run.claim(build_run.Room(), None, pathlib.Path(top) / "held")
            (project / ".kd" / "entries.json").write_text(json.dumps({"entries": {
                "start": {"value": f"{build_run.quoted(sys.executable)} serve.py {ports[0][0]}"}, "address": {"value": f"http://127.0.0.1:{ports[0][0]}"},
                "load": {"value": f"{build_run.quoted(sys.executable)} load.py {{tickets}} {{people}}"}, "data": {"value": "data/"},
                "settings": {"value": "PAYRIGHT_ADDRESS, PAYRIGHT_SECRET_KEY"}}}), encoding="utf-8")
            running, made = build_run.Room().serve(project, dict(os.environ), ports[0], room_folder, True)
            try:
                self.assertEqual(urllib.request.urlopen(made["product"], timeout=5).read().decode(), build_run.TICKETS + made["stand-in"])
                asked = urllib.request.Request(made["stand-in"] + "/standin/reset", data=b"{}", method="POST")
                self.assertEqual(urllib.request.urlopen(asked, timeout=5).status, 200)
                self.assertIn("started", (room_folder / "product-output.txt").read_text(encoding="utf-8"))
                self.assertTrue(made["settings"]["PAYRIGHT_SECRET_KEY"].startswith("sk_test_"))
            finally:
                for process in running:
                    build_run.stop(process)
                for lock in ports[1]:
                    lock.close()
            self.assertFalse(build_run.Room().answers(ports[0][0]))


if __name__ == "__main__":
    unittest.main()
