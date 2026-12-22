"""The start of a build, by its script: each check's yes, no and later, the branch and the register made in the VM's copy from the playhouse's
plan, what exists, what a builder is handed, and step 0's proofs with each way they refuse. Real git, the plan's real documents, a real small
server and a real test run; the machine, the VM tool and the VM are stood in for at the script's one seam, and the VM's copy of the project is a
second real copy of the repository, in which what the start asks of the VM by git is run. No model, no cost.

    python3 -I -m unittest -q
"""
import atexit
import base64
import functools
import importlib.util
import io
import json
import os
import pathlib
import re
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time
import unittest

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "startup"))        # found under -I
import standin_machine  # noqa: E402

_spec = importlib.util.spec_from_file_location("start", HERE / "start.py")
start = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(start)
register = start.register
stack = start.stack

PLAN = ROOT / "fixtures" / "playhouse" / "plan"
# The fixture's readiness was written before each criterion a state shows was walked as its test would be written: a plan drawn again now
# walks them, and the fixture, from which the reference build was made, is left as it was.
WALKS = """
## renew-and-pay / 1
Given: S1, where she presses "Pay £180.00 and renew"; C1 holds her season ticket for this season.
Told: S2 "Your renewal is recorded. Your payment of £180.00 is being taken."
Does: nothing: the words ask nothing more of her.

## renew-and-pay / 2
Given: S1, where she presses "Pay £180.00 and renew", and PayRight's reply refuses the card.
Told: S3 "Your card was refused. Nothing was taken. You can pay with another card."
Does: S3 "Pay £180.00 and renew"

## refund-a-renewal / 1
Given: a renewal paid for from S1, which C1 keeps and S7 lists.
Told: S9 "Refunded: £180.00 was given back to Ada Reyes."
Does: nothing: the words ask nothing more of the office.

## A931
Given: a renewal whose payment request was sent from S1, which C1 keeps with its reference.
Told: S2 "Your payment of £180.00 is being taken."
Does: nothing: the words ask nothing more of her.

## A913
Given: a renewal paid for from S1, and someone in the office who is not the named person, at S7.
Told: S10 "Only Jo Marsh can refund a renewal."
Does: nothing: the words name who can, and ask nothing more of the one who asked.

## A932
Given: a payment request that failed, which C4 records.
Told: not shown: A932 "The record of a failed payment request is one line in the product's log"
Does: nothing: the words ask nothing of a person.

## A933
Given: a change of a renewal payment PayRight tells, which C3 receives.
Told: not shown: C3 "applies it once, and sets aside one older than the state already held, recording that it did"
Does: nothing: the words ask nothing of a person.

## A934
Given: a renewal recorded at S1, whose payment's reply C1 cannot record.
Told: not shown: C1 "When the payment was taken and its reply cannot be recorded, the renewal stays not yet known"
Does: nothing: the words ask nothing of a person.

## A935
Given: stored renewals that C5 cannot read, there when the product starts.
Told: not shown: C5 "At start it refuses records it cannot read, says which, and changes nothing"
Does: nothing: the words ask nothing of a person.

## A936
Given: a season ticket loaded from the office's sheet by C5, with its link code.
Told: not shown: C7 "Knows the subscriber, and each person of the office, by the link they opened"
Does: nothing: the words ask nothing of her.

## A937
Given: a person of the office in the office's file, with the link code of their row.
Told: not shown: C7 "shows the office each renewal with its payment, and who may refund"
Does: nothing: the words ask nothing of them.

## A938
Given: the office's sheet of season tickets, a file of comma-separated values, loaded by C5's one command.
Told: not shown: C5 "Loads the office's sheet of season tickets and its list of the office's people by one command"
Does: nothing: the words ask nothing of a person.

## A939
Given: a season ticket for this season, at S1.
Told: not shown: C1 "It sends her to the provider's card form and takes her back with the card's token"
Does: S1 "Pay £180.00 and renew"

## A940
Given: a season ticket loaded by C5, in each of the states the answer lists.
Told: not shown: C7 "Shows the subscriber her season ticket, by where it stands"
Does: nothing: the words ask nothing of her.

## A941
Given: a payment request C4 sends to PayRight.
Told: not shown: C1 "counts a request as not answered after 10 seconds, and sends one again only when she asks"
Does: nothing: the words ask nothing of a person.

## A942
Given: a payment.updated event PayRight posts to the product's address.
Told: not shown: C4 "receives its events and asks PayRight for the payment each one names"
Does: nothing: the words ask nothing of a person.

## A943
Given: renewals recorded at S1, which C2 lists.
Told: S11 "The renewals show where the payment stands."
Does: S11 "Back to renewals"

## A944
Given: a season ticket loaded by C5, with the last day of its season.
Told: not shown: C1 "It knows this season from the season ticket's last day and the machine's date"
Does: nothing: the words ask nothing of a person.
"""
SH = standin_machine.SH
PY = f'"{sys.executable}"' if " " in sys.executable else sys.executable
VM = "kd-project-4242"
# A small real server for the tests that start a product. Python's own (`-m http.server`) asks the machine for its full name before it
# answers, which took longer than a product is waited for on a hosted macOS machine (the first run on three systems, 2026-12-07).
_SERVER = pathlib.Path(tempfile.mkdtemp(prefix="kd-small-server-")) / "small_server.py"
_SERVER.write_text("""import http.server, socketserver, sys
class Quick(http.server.HTTPServer):
    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = "127.0.0.1", self.server_address[1]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *said): pass
Quick(("127.0.0.1", int(sys.argv[1])), Quiet).serve_forever()
""", encoding="utf-8", newline="\n")
atexit.register(shutil.rmtree, str(_SERVER.parent), True)
SERVER = f'"{_SERVER}"' if " " in str(_SERVER) else str(_SERVER)
# A made-up lint for the proof of the stack's limits: each NAME=NUMBER it is given it holds, as a tool would, over the Python files of the folder it
# is run in, and it prints a rule's code for each file it refuses. It counts what its name says (`statements` are statements, `lines` a function's lines).
_LINT = _SERVER.parent / "made_up_lint.py"
_LINT.write_text('''import ast, pathlib, sys
held = dict(each.split("=") for each in sys.argv[1:])
def deepest(node, at=0):
    inner = [deepest(each, at + isinstance(node, (ast.For, ast.While, ast.If, ast.With, ast.Try))) for each in ast.iter_child_nodes(node)]
    return max(inner + [at + isinstance(node, (ast.For, ast.While, ast.If, ast.With, ast.Try))])
def cognitive(node, at=0):
    nests = isinstance(node, (ast.For, ast.While, ast.If))
    here = (1 + at) * nests + isinstance(node, ast.BoolOp)
    return here + sum(cognitive(each, at + nests) for each in ast.iter_child_nodes(node))
def said(path, text):
    lines, tree, found = text.splitlines(), ast.parse(text), []
    if len(lines) > int(held.get("file", 10**6)): found.append("FL001")
    if any(len(line) > int(held.get("line", 10**6)) for line in lines): found.append("E501")
    if "todo" in held and "TODO" in text: found.append("FIX002")
    names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
    if "unused" in held and any(alias.name not in names for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names): found.append("F401")
    for node in (each for each in ast.walk(tree) if isinstance(each, ast.FunctionDef)):
        if len(node.args.args) > int(held.get("params", 10**6)): found.append("PLR0913")
        if sum(isinstance(each, ast.stmt) for each in ast.walk(node)) - 1 > int(held.get("statements", 10**6)): found.append("PLR0915")
        if node.end_lineno - node.lineno + 1 > int(held.get("lines", 10**6)): found.append("FN001")
        if 1 + sum(isinstance(each, (ast.If, ast.For, ast.While)) for each in ast.walk(node)) > int(held.get("complexity", 10**6)): found.append("C901")
        if deepest(node) > int(held.get("depth", 10**6)): found.append("PLR1702")
        if cognitive(node) > int(held.get("cognitive", 10**6)): found.append("CC001")
    return [f"{path}: {code}" for code in found]
paths = [path for path in sorted(pathlib.Path(".").rglob("*.py")) if not {".git", "building", "planning"} & set(path.parts)
         and not (path.parts[:1] == ("tests",) and path.name in ("drive.py", "drive_page.py", "drive_wire.py"))]     # the build's helper, written to pass the playhouse's own checks
found = [line for path in paths for line in said(path, path.read_text(encoding="utf-8"))]
texts = [path.read_text(encoding="utf-8") for path in paths]
if "twins" in held and len(set(texts)) < len(texts): found.append("DUP001: two files are the same")
print("\\n".join(found) or "All checks passed!")
sys.exit(1 if found else 0)
''', encoding="utf-8", newline="\n")
LINT = f'"{_LINT}"' if " " in str(_LINT) else str(_LINT)
PROOF = "kd_limit_"          # how the proof of the stack's limits names the files it writes to break them, and takes away again


def by_name(project):
    """A tool that refuses a file the proof of the limits wrote to break one, by its name alone, saying every rule the playhouse's stack names for
    a limit, as it cannot tell which the file breaks: for the tests that are about something else."""
    over = sorted(path.name for path in pathlib.Path(project).rglob(PROOF + "over*") if ".git" not in path.parts)
    return (1, f"{over[0]}: refused: {' '.join(RULES_NAMED)}") if over else (0, "All checks passed!")


RULES_NAMED = ("C901", "PLR1702", "PLR0913", "PLR0915", "E501")      # the rules the playhouse's stack names in brackets beside its size limits


TOOLS = {"uv run ruff check": by_name, "uv run ruff format --check": by_name}      # the playhouse's stack's tools, for the tests that are about something else
INSPECT = f"""- system: macOS 15.1 on Apple silicon (supported by the VM tool)
- VM tool (Docker Sandboxes, `sbx`): installed (v0.54.0)
- signed in to the VM tool: yes
- locks: all 5 on
- steering a session in a VM from another device (Claude's remote control): off; it is the user's choice, switched on by: sbx settings set claude.remoteControl true
- VMs: 1 ({VM})
- VM for this project: {VM}
- websites from this VM: only the few on its list; letting it read any website and send to none, while the project is planned: sh "machine.sh" web open
- continuing inside it (the user's to run, in their own terminal): sbx run --name {VM}"""
TRACKER = "- repository: someone/something on GitHub\n- open pull requests: 0\n- open issues: 0"
TRIVIAL = "import unittest\n\n\nclass Trivial(unittest.TestCase):\n    def test_it_runs(self):\n        self.assertEqual(1, 1)\n"
WORKFLOW = "on: [pull_request]\njobs:\n  check:\n    strategy:\n      matrix:\n        os: [ubuntu-latest, macos-latest]\n    steps:\n      - run: sh check.sh\n"
INSTALL, CHECK, TEST = "uv sync --frozen", "sh check.sh", "uv run python -m unittest"          # as the playhouse's stack names them
START, ADDRESS = "uv run python -m playhouse", "http://127.0.0.1:8000"
COVERED = "uv run kd-cover {file} {out}"        # `test-one-covered`, answered by `covered` below: the stack's runner with line coverage, stood in for


def covered(command, project):
    """A run of `test-one-covered` stood in for: it writes an lcov report in the folder it is given (its last word), naming the project's check script
    with its first line run, as a coverage tool names a file of the product the trivial test ran."""
    out = pathlib.Path(shlex.split(command)[-1])
    out.mkdir(parents=True, exist_ok=True)
    (out / "lcov.info").write_text(f"TN:\nSF:{pathlib.Path(project).resolve().as_posix()}/check.sh\nDA:1,1\nDA:2,0\nend_of_record\n", encoding="utf-8")
    return 0, "1 passed"
NAMES = ["renew-and-pay / 1", "renew-and-pay / 2", "refund-a-renewal / 1", "A931", "A932", "A913"]
BUILT = ["A933", "A934", "A935", "A936", "A937", "A938", "A939", "A940", "A941", "A942", "A943", "A944"]      # answers with a home in the design and no criterion
MADE = ["exists.md", "handover.md", "register.json", "register.md"]
AT = "2026-01-01T00:00:00Z"
NOTICE = "\n╭──────────────────────────────────╮\n│ Docker Sandboxes Update Available │\n├──────────────────────────────────┤\n│ v0.54.0  →  v0.54.1               │\n╰──────────────────────────────────╯\n"
# What the start asks of the VM with nothing but git and a shell: run for real, in the VM's copy.
BY_GIT = ("git ", "if git ", "f=$(git ", "if [ -f ", "rm -rf ", "d=$(mktemp", "f=$(mktemp")       # the last two: the plan laid, a bundle taken (the proof)


def a_rule(*resources, scope=f"sandbox:{VM}", kind="network", decision="allow", status="active", via="added"):
    """A rule as `sbx policy ls NAME --json` lists it. Every host here is made up, but the two the playhouse's stack names."""
    return {"scope": scope, "resource_type": kind, "decision": decision, "status": status, "resources": list(resources), "editable": via == "added",
            "provenance": {"created_via": via}}


RULES = [a_rule("**", scope="global", kind="filesystem:read", via="default"), a_rule("api.example", "registry.example:443", scope="global", via="default"),
         a_rule("gateway.example:3128", via="provisioned"), a_rule("pypi.org", "files.pythonhosted.org:443")]


def free_port():
    with socket.socket() as held:
        held.bind(("127.0.0.1", 0))
        return held.getsockname()[1]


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


class Fake(start.Machine):
    """A machine in order, with the project's VM made, locked to its list and holding a clean copy, until a test says otherwise.

    Git is the real one. `owner` is the user's own folder and `copy` the VM's copy of the project, a second real copy of the repository: what
    the start asks of the VM by git and by `cat` is run there, and a file put into the VM is written there. What is asked of the VM tool and
    the stack's own commands are answered here, and everything asked is kept in `asked`."""
    wait = 1

    def __init__(self, owner, copy):
        super().__init__(owner)
        self.owner, self.copy = owner, copy
        self.place, self.inspected, self.tracked = "outside", (0, INSPECT), (0, TRACKER)
        self.allowed, self.rules = {"pypi.org", "files.pythonhosted.org"}, list(RULES)
        self.asked, self.told = [], []       # told: (words of a command, its answer or what gives it); the first that fits answers
        self.unwritable, self.garbled, self.in_clean = [], [], {}      # the files a put is refused, and those it writes otherwise than given
        self.up, self.pages, self.before, self.last_words = False, {ADDRESS: (200, "<h1>The playhouse</h1>")}, {}, "it printed nothing"

    def enter(self):
        """This session is inside the VM, in its copy of the project."""
        self.place, self.project = "inside", self.copy

    def leave(self):
        self.place, self.project = "outside", self.owner

    def where(self):
        return self.place

    def inspect(self):
        return self.inspected

    def tracker(self):
        return self.tracked

    def named(self):
        return 0, VM

    def tool(self, *arguments, timeout=120, given=None):
        self.asked.append("sbx " + " ".join(arguments))
        if arguments[:2] == ("policy", "ls"):
            return self.rules if isinstance(self.rules, tuple) else (0, json.dumps({"rules": self.rules}, indent=2))
        host = arguments[-1].split("/")[2]
        return (0, f"  Allowed:     GET https://{host}:443/") if host in self.allowed else (1, f"  Denied:      GET https://{host}:443/\n  Reason:      no matching allow rule (default deny)")

    def vm(self, command, timeout=1800, at=None):
        self.asked.append(command + (" (in the clean copy)" if at else ""))
        if at and self.in_clean.get(command):      # what a command answers in a clean copy of a commit, where a test says
            return self.in_clean[command]
        for words, answer in self.told:
            if words in command:
                return answer(command) if callable(answer) else answer
        return self.answer(command)

    def answer(self, command):
        if command.startswith(BY_GIT):
            done = subprocess.run([SH, "-c", command], cwd=self.copy, capture_output=True, stdin=subprocess.DEVNULL)
            return done.returncode, start.quiet((done.stdout + done.stderr).decode("utf-8", "replace"))
        if "--screenshot" in command:
            return 0, "KD-CAPTURED 4312"
        if command.startswith(COVERED.split("{")[0]):
            return covered(command, self.project)
        if command in TOOLS:
            return TOOLS[command](self.project)
        return 0, ""

    def put(self, path, text):
        self.asked.append("put " + path)
        if any(path.endswith(name) for name in self.unwritable):
            return 1, "Error: the sandbox did not start"
        target = self.copy / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((text.replace("renew", "renw") if any(path.endswith(name) for name in self.garbled) else text).encode("utf-8"))
        return 0, ""

    def begin(self, command):
        self.asked.append("begin " + command)
        self.up = True
        return "the product"

    def end(self, process):
        self.asked.append("end")
        self.up = False
        return self.last_words

    def answers(self, process, address):
        return self.ask(address) is not None

    def ask(self, address):
        return (self.pages if self.up else self.before).get(address)


class Real(Fake):
    """Inside the VM, with what a builder made run for real: `stands` says what each of the stack's commands is on this machine, and the
    product is started, asked and stopped by the script's own seam."""
    wait = 20
    begin, end, ask, answers = start.Machine.begin, start.Machine.end, start.Machine.ask, start.Machine.answers

    def __init__(self, owner, copy):
        super().__init__(owner, copy)
        self.stands = {}

    def answer(self, command):
        if command in self.stands or command.startswith(PY):
            return start.Machine.here(self, self.stands.get(command, command), 120, shell=True)
        return super().answer(command)


_LAID = {}       # a project laid out once for each place a test starts from, and copied for each test
_CKSUM = start.questions.cksum


def setUpModule():
    # Nine tenths of reading a plan is the mark of its documents, worked out a bit at a time. The same bytes give the same mark: it is kept here, not stood in for.
    start.questions.cksum = functools.lru_cache(maxsize=None)(_CKSUM)


def tearDownModule():
    start.questions.cksum = _CKSUM
    for folder in _LAID.values():
        shutil.rmtree(folder, True)


class Project(unittest.TestCase):
    """The playhouse's plan laid out as a project, a repository whose remote is the one the stack names, and the VM's copy of it beside it.
    `at` says where a test starts from: planned (nothing committed), merged (the default branch holds the plan, and the VM's copy is at it),
    started (the start has run, and this session is inside the VM) or step 0 (a builder has made it there)."""
    at = "merged"
    machine_ = Fake

    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-test-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.owner, self.copy, self.name = self.top / "project", self.top / "copy", "slice-001"
        self.machine = self.machine_(self.owner, self.copy)
        if self.at not in _LAID:
            self.lay_out()
            _LAID[self.at] = pathlib.Path(tempfile.mkdtemp(prefix="build-laid-")).resolve()
            shutil.copytree(self.top, _LAID[self.at], dirs_exist_ok=True)
            self.machine = self.machine_(self.owner, self.copy)
        else:
            shutil.copytree(_LAID[self.at], self.top, dirs_exist_ok=True)
        if self.at in ("started", "step 0"):
            self.machine.enter()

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
        shutil.copytree(self.owner, self.copy)       # the VM's copy: the same repository, at the same commit
        if self.at in ("planned", "merged"):
            return
        code, said = self.go("start")
        assert code == 0, said
        self.machine.enter()
        if self.at == "step 0":
            self.lay({"pyproject.toml": "[project]\nname = \"playhouse\"\n", "uv.lock": "version = 1\n", ".github/workflows/check.yml": WORKFLOW,
                      "tests/test_trivial.py": TRIVIAL, "check.sh": "uv run ruff check && uv run python -m unittest\n"})
            self.git("add", "--", ".")            # in no commit: step 0's commit is the gate's to make
            for name, value in (("start", START), ("address", ADDRESS), ("test-one-covered", COVERED)):
                assert self.go("set", name, value)[0] == 0

    @property
    def project(self):
        """Where this session is: the user's own folder, or the VM's copy once inside."""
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

    def renamed(self, name):
        (self.project / "planning" / self.name).rename(self.project / "planning" / name)
        self.name = name

    def read(self):
        return start.load(self.folder)

    def go(self, *arguments):
        said = io.StringIO()
        code = start.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def check(self, name):
        return dict(start.CHECKS)[name](self.read(), self.machine)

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

    def register(self):
        return register.load(self.copy / "building" / "slice-001" / "register.json")

    def keep(self, data):
        register.save(self.copy / "building" / "slice-001" / "register.json", data)

    def made(self, name):
        return (self.copy / "building" / "slice-001" / name).read_text(encoding="utf-8")

    def asked_of_the_vm(self):
        return [each for each in self.machine.asked if not each.startswith(("sbx ", "put "))]

    def nothing_made(self):
        """Nothing of a start is in the VM's copy, and the user's own folder is as it was."""
        self.assertFalse((self.copy / "building").exists())
        self.assertEqual(self.git("branch", "--format=%(refname:short)", where=self.copy), "main")
        self.untouched()

    def untouched(self):
        self.assertFalse((self.owner / "building").exists())
        self.assertEqual(self.git("branch", "--format=%(refname:short)", where=self.owner), "main")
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
        for stage in (start.readiness, start.plan_):
            self.assertEqual(stage.main(["draw", str(self.folder)], io.StringIO()), 0)
        self.yes("the plan", 'readiness was skipped at the user\'s recorded word (Skipped at the user\'s word, 2026-03-02: "skip it, I have read it")', "no drawing is stale")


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
        self.assertEqual(start.plan_.main(["draw", str(self.folder)], io.StringIO()), 0)
        self.yes("merged", "no pull request was opened for this plan, at the user's recorded word")


class Tracker(Project):
    def test_nothing_open_says_yes(self):
        self.yes("the tracker", "no pull request of an earlier slice and no issue labelled critical, high or blocking is open (open pull requests: 0; open issues: 0)")

    def open(self, *lines, pulls=0, issues=0, ranked=""):
        self.machine.tracked = (0, "\n".join(["- repository: someone/something on GitHub", f"- open pull requests: {pulls}", *lines[:pulls], f"- open issues: {issues}{ranked}", *lines[pulls:]]))

    def test_a_pull_request_of_an_earlier_slice_says_no_and_names_it(self):
        self.renamed("slice-002")
        for branch in ("plan/slice-001", "build/slice-001"):
            self.open(f'  - #7 "Plan: Slice 1" (branch {branch}): ready to merge', pulls=1)
            self.no("the tracker", f'the pull request #7 of an earlier slice ("Plan: Slice 1", branch {branch})', "merged or closed by the owner")

    def test_an_earlier_slice_is_one_with_a_lower_number_not_a_name_that_sorts_before(self):
        self.renamed("slice-10")
        self.open('  - #7 "Build: Slice 9" (branch build/slice-9): ready to merge', pulls=1)       # "slice-9" sorts after "slice-10", and comes before it
        self.no("the tracker", 'the pull request #7 of an earlier slice ("Build: Slice 9", branch build/slice-9)')
        self.open('  - #8 "Plan: Slice 11" (branch plan/slice-11): ready to merge', pulls=1)
        self.yes("the tracker", "open pull requests: 1")

    def test_a_pull_request_that_is_a_later_slices_or_no_slices_does_not_stop_the_start(self):
        self.open('  - #7 "A README" (branch readme): ready to merge', '  - #8 "Plan: Slice 1" (branch plan/slice-001): not ready (a draft)',
                  '  - #9 "Plan: Slice 2" (branch plan/slice-002): ready to merge', pulls=3)
        self.yes("the tracker", "open pull requests: 3")

    def test_an_issue_labelled_blocking_says_no_and_one_with_no_such_label_does_not(self):
        self.open('  - #3 "Money taken twice" [critical, bug]', '  - with no such label: #4 "A typo"', issues=2, ranked=", of which 1 is labelled critical, high or blocking")
        self.no("the tracker", 'the issue #3 ("Money taken twice", labelled critical, bug)', "fixed and closed")
        self.open('  - none labelled critical, high or blocking: #4 "A typo"', issues=1)
        self.yes("the tracker", "open issues: 1")

    def test_a_tracker_that_was_not_read_cannot_be_answered_and_stops_the_start(self):
        self.machine.tracked = (0, "- repository: someone/something on GitHub\n- tracker: not read (`gh` is not signed in; `gh auth login` asks questions in a terminal)")
        self.no("the tracker", "cannot be answered: the tracker was not read (`gh` is not signed in", "a build does not start on a guess")

    def test_a_tracker_that_refused_or_read_only_a_part_cannot_be_answered(self):
        self.machine.tracked = (3, "- repository: someone/something on GitHub\n- REFUSED: `gh api graphql` failed: gh: Could not resolve to a Repository")
        self.no("the tracker", "the tracker could not be read", "Could not resolve to a Repository")
        self.machine.tracked = (0, "- repository: someone/something on GitHub\n- open pull requests: 44 (the first 30 read)\n- open issues: 0")
        self.no("the tracker", "cannot be answered: not every open pull request could be read")

    def test_a_project_with_no_code_host_has_nothing_open(self):
        self.machine.tracked = (0, "- repository: a git repository with no remote named origin")
        self.yes("the tracker", "this project has no code host")


class TheVM(Project):
    def inspected(self, old, new):
        assert old in INSPECT, old
        self.machine.inspected = (0, INSPECT.replace(old, new))

    def test_a_vm_that_is_there_locked_and_reaching_the_stacks_hosts_and_no_more_says_yes(self):
        said = self.yes("the VM", f"the VM {VM} is there with all 5 on; it reaches the stack's hosts (pypi.org, files.pythonhosted.org), an address on no list is refused, "
                                  "and no host beyond the stack's and the system's package sites the browser the screens are checked in is installed from (deb.debian.org, dhi.io) was added for this VM alone (2 of its own rules read)",
                        "That it is up is shown by the checks that follow, which are answered from inside it")
        self.assertNotIn("not something the VM tool is asked", said)
        self.assertEqual(self.machine.asked, [f"sbx policy check http --sandbox {VM} https://pypi.org/", f"sbx policy check http --sandbox {VM} https://files.pythonhosted.org/",
                                              f"sbx policy ls {VM} --json"])

    def test_from_inside_a_vm_it_cannot_be_answered_and_says_where_to_run(self):
        self.machine.place = "inside"
        self.no("the VM", "cannot be answered from here", "the start is run on the user's own machine, in the project's folder")

    def test_no_vm_tool_or_one_not_signed_in_says_no(self):
        self.machine.inspected = (0, "- system: macOS 15.1 on Apple silicon (supported by the VM tool)\n- VM tool (Docker Sandboxes, `sbx`): not installed\n- the command that would install it (not run): brew install docker/tap/sbx")
        self.no("the VM", "the VM tool is not installed")
        self.machine.inspected = (0, "- system: macOS 15.1\n- VM tool (Docker Sandboxes, `sbx`): installed (v0.54.0)\n- signed in to the VM tool: no (`sbx login` signs in)")
        self.no("the VM", "the VM tool is not signed in: `sbx login`")

    def test_a_lock_that_is_off_says_no_and_names_it(self):
        self.inspected("- locks: all 5 on", "- locks: 1 of 5 OFF\n  - OFF: It cannot put text on your clipboard (clipboard.textCopy)")
        self.no("the VM", "a lock is off (It cannot put text on your clipboard (clipboard.textCopy))", "`secure`")

    def test_a_project_with_no_vm_says_no(self):
        self.inspected(f"- VM for this project: {VM}", "- VM for this project: none")
        self.no("the VM", "this project has no VM: it is made with the user's yes")

    def test_a_vm_that_can_still_read_any_website_says_no(self):
        self.inspected("- websites from this VM: only the few on its list", "- websites from this VM: any can be read and nothing sent, while the project is planned")
        self.no("the VM", "the VM can still read any website", "`web lock`")

    def test_a_host_of_the_stack_the_vm_is_refused_says_no_with_the_owners_command(self):
        self.machine.allowed = {"pypi.org"}
        self.no("the VM", "the VM is refused files.pythonhosted.org, which the stack lists for its install: allowing a host is the owner's",
                f"sbx policy allow network --sandbox {VM} files.pythonhosted.org")
        self.assertNotIn(f"sbx policy ls {VM} --json", self.machine.asked)

    def test_an_answer_the_startups_script_refused_is_never_guessed_from(self):
        self.machine.inspected = (3, "- REFUSED: `sbx settings ls` gave 'maybe' for browser.enabled, neither true nor false")
        self.no("the VM", "the machine could not be read", "neither true nor false")

    def test_a_stack_that_lists_no_host_asks_for_none_and_allows_none(self):
        self.changed("012_stack.md", "Hosts: pypi.org, files.pythonhosted.org", "Hosts: none: everything is in the runtime's own library")
        self.machine.rules = RULES[:3]
        self.yes("the VM", "it reaches no host of the stack's, which lists none", "(1 of its own rules read)")
        self.assertEqual(self.machine.asked, [f"sbx policy ls {VM} --json"])
        self.machine.rules = RULES
        self.no("the VM", "is allowed pypi.org, files.pythonhosted.org by a rule added for it alone, and the stack does not list them")

    def test_a_hosts_line_written_in_prose_is_read_for_each_host_it_names(self):
        # Met on the owner's build: `Hosts:` in prose, its hosts between semicolons and brackets, was read as no site, and preflight said none.
        self.changed("012_stack.md", "Hosts: pypi.org, files.pythonhosted.org",
                     "Hosts: pypi.org (every package); files.pythonhosted.org (the files) and the host its downloads lead to, not read on a page")
        self.assertEqual(start.hosts(self.read()), ["pypi.org", "files.pythonhosted.org"])

    # --- its hosts are the stack's, and no more ---------------------------------------------------------------------------
    def test_a_host_added_for_this_vm_alone_that_the_stack_does_not_list_says_no_with_the_command_that_removes_it(self):
        self.machine.rules = [*RULES, a_rule("downloads.example")]
        self.no("the VM", f"the VM {VM} is allowed downloads.example by a rule added for it alone, and the stack does not list it: its hosts are the stack's and "
                f"the system's package sites the browser the screens are checked in is installed from (deb.debian.org, dhi.io) and no more",
                f"Removing a rule is the owner's, on their own machine: sbx policy rm network --sandbox {VM} --resource downloads.example --force")

    def test_where_the_slice_has_screens_the_system_package_sites_added_for_this_vm_are_taken_and_no_other_host(self):
        # Met on 2026-12-15, the first build through the plugin: the browser the screens are checked in is installed from the VM's own system
        # packages, whose sites the owner's one line allows to this VM alone, and this check would have refused them as hosts beyond the stack's.
        self.machine.rules = [*RULES, a_rule("deb.debian.org", "dhi.io:443")]
        self.yes("the VM", "and no host beyond the stack's and the system's package sites the browser the screens are checked in is installed from (deb.debian.org, dhi.io) was added for this VM alone (3 of its own rules read)")
        self.machine.rules = [*RULES, a_rule("deb.debian.org", "dhi.io:443", "downloads.example")]
        self.no("the VM", "is allowed downloads.example by a rule added for it alone", "--resource downloads.example --force")
        (self.folder / "011_screens.md").write_text("No screen: the slice is a command, and nothing is shown.\n", encoding="utf-8", newline="\n")
        self.machine.rules = [*RULES, a_rule("deb.debian.org", "dhi.io:443")]
        said = self.no("the VM", "is allowed deb.debian.org, dhi.io by a rule added for it alone, and the stack does not list them: its hosts are the stack's and no more")
        self.assertNotIn("package sites", said)

    def test_a_host_with_its_port_is_named_without_it_and_removed_as_its_rule_has_it(self):
        self.machine.rules = [*RULES, a_rule("mirror.example:80", "PyPI.org:443")]
        said = self.no("the VM", "is allowed mirror.example by a rule", f"sbx policy rm network --sandbox {VM} --resource mirror.example:80 --force")
        self.assertNotIn("pypi.org by a rule", said.lower())

    def test_every_host_beyond_the_stacks_is_named_whichever_kind_of_rule_allows_it(self):
        self.machine.rules = [*RULES, a_rule("downloads.example"), a_rule("pages.example", kind="http")]
        self.no("the VM", "is allowed downloads.example, pages.example by a rule added for it alone, and the stack does not list them",
                f"sbx policy rm network --sandbox {VM} --resource downloads.example --force; sbx policy rm http --sandbox {VM} --resource pages.example --force")

    def test_a_rule_that_is_another_vms_or_every_vms_or_the_tools_own_or_allows_nothing_is_not_this_vms_to_answer_for(self):
        self.machine.rules = [*RULES, a_rule("other.example", scope="sandbox:kd-another-1"), a_rule("everyone.example", scope="global"),
                              a_rule("tool.example", via="provisioned"), a_rule("usual.example", via="default"), a_rule("refused.example", decision="deny"),
                              a_rule("gone.example", status="inactive"), a_rule("/the/project", kind="filesystem:read")]
        self.yes("the VM", "(6 of its own rules read)")

    def test_an_answer_that_is_not_its_rules_as_json_cannot_be_answered_and_refuses(self):
        table = "POLICY             SOURCE   APPLIES TO   SUMMARY\nlocal-policy       local    all          network: some allow"
        for answer, why in (((0, table), "did not answer with its rules as JSON (local-policy"), ((0, ""), "did not answer with its rules as JSON (it said nothing)"),
                            ((0, '{"policies": []}'), "did not answer with its rules as JSON"), ((0, "[]"), "did not answer with its rules as JSON"),
                            ((0, '{"rules": {"scope": "global"}}'), "answered with rules in a form this script does not know"),
                            ((0, '{"rules": ["allow pypi.example"]}'), "answered with rules in a form this script does not know"),
                            ((1, "Error: the daemon did not answer"), "failed (Error: the daemon did not answer)")):
            self.machine.rules = answer
            self.no("the VM", f"cannot be answered: whether the VM {VM} may reach a host beyond the stack's is not known, since `sbx policy ls {VM} --json` {why}",
                    "a build does not start on a guess")

    def test_a_rule_of_this_vms_that_is_not_in_the_known_form_cannot_be_answered(self):
        whole = a_rule("downloads.example")
        for lacking in ("decision", "status", "resources", "provenance"):
            self.machine.rules = [*RULES, {name: value for name, value in whole.items() if name != lacking}]
            self.no("the VM", "cannot be answered", "answered with a rule of this VM's in a form this script does not know")
        self.machine.rules = [*RULES, {**whole, "resources": "downloads.example"}]
        self.no("the VM", "cannot be answered")
        self.machine.rules = [*RULES, {"scope": "global", "resource_type": "network"}]      # no rule of this VM's: its form is not this check's to mind
        self.yes("the VM")


class MadeUpData(Project):
    def test_a_copy_that_holds_what_the_repository_holds_and_nothing_else_says_yes_and_says_what_is_not_looked_at(self):
        self.yes("made-up data", "the VM's copy holds what the repository holds and nothing else", "whatever it is started on, the build made",
                 "Not looked at: the VM's environment, and the user's own folder, which the VM can read at /run/sandbox/source")
        self.assertEqual(self.machine.asked, ["git rev-parse --abbrev-ref HEAD && git rev-parse HEAD && git status --porcelain --ignored"])

    def test_a_settings_file_or_stored_data_lying_in_the_copy_says_no(self):
        self.lay({".env": "PAYRIGHT_SECRET_KEY=made-up\n", "data/playhouse.db": "rows\n"}, self.copy)
        said = self.no("made-up data", "2 things are in the VM's copy that the repository does not hold, or holds otherwise (the first: .env)", "the product could be started on them", "git clean -xfd")
        self.assertNotIn("made-up\n", said)

    def test_a_file_of_the_repository_changed_in_the_copy_says_no(self):
        self.lay({"notes.txt": "left by an earlier session\n", ".gitignore": "*.log\n"}, self.copy)
        self.no("made-up data", "2 things are in the VM's copy", "(the first: .gitignore)")

    def test_a_copy_that_is_not_the_project_as_it_stands_here_says_no_and_how_to_bring_it(self):
        self.git("commit", "-q", "--allow-empty", "-m", "Something of the VM's own", where=self.copy)
        other = self.git("rev-parse", "HEAD", where=self.copy)
        self.no("made-up data", f"the VM's copy is not the project as it stands here (it is on main at {other[:7]}", "git fetch /run/sandbox/source main && git checkout main && git merge --ff-only FETCH_HEAD", "the VM's `origin` is the code host")

    def test_a_copy_already_on_the_slices_branch_is_the_builds_own(self):
        self.git("checkout", "-q", "-b", "build/slice-001", where=self.copy)
        self.git("commit", "-q", "--allow-empty", "-m", "Step 0", where=self.copy)
        self.yes("made-up data")

    def test_a_copy_that_cannot_be_read_says_no(self):
        self.machine.told = [("git status --porcelain --ignored", (1, "Error: the sandbox did not start"))]
        self.no("made-up data", "the VM's copy of the project could not be read (Error: the sandbox did not start)")


class InstallAndCheck(Project):
    def later_slice(self):
        """A later slice: an earlier one left code on the default branch."""
        self.lay({"pyproject.toml": "[project]\nname = 'playhouse'\n", "playhouse/renewal.py": "RENEWED = 'renewed'\n"})
        self.commit("Slice 0")

    def test_with_nothing_built_yet_the_installs_tool_answers_and_the_rest_is_left_for_step_0(self):
        self.later("install and check", "nothing is built yet, so there is no lockfile to hold an install to: `uv` answers in the VM",
                   "the install (`uv sync --frozen`) and the check (`sh check.sh`) are proven at step 0")
        self.assertEqual(self.asked_of_the_vm(), ["command -v uv"])

    def test_a_vm_without_the_installs_tool_says_no_with_what_the_stack_says_of_the_vm(self):
        self.machine.told = [("command -v uv", (1, ""))]
        self.no("install and check", "`uv`, which the stack's install runs, does not answer in the VM", "installed with: python3 -m pip install uv==0.13.9")

    def test_on_a_later_slice_the_install_and_the_check_are_run_in_the_vm(self):
        self.later_slice()
        self.yes("install and check", "the stack's install (`uv sync --frozen`) works in the VM and changes nothing the lockfile holds, and its check (`sh check.sh`) passes")
        self.assertEqual(self.asked_of_the_vm(), ["uv sync --frozen", "git status --porcelain", "sh check.sh"])

    def test_an_install_that_fails_stops_the_start_and_no_way_round_is_offered(self):
        self.later_slice()
        self.machine.told = [("uv sync", (2, "Resolving\nerror: Failed to fetch: `https://pypi.org/simple/ruff/`: 403 Forbidden"))]
        self.no("install and check", "the stack's install (`uv sync --frozen`) fails in the VM: error: Failed to fetch", "no builder finds a way round it")
        self.assertEqual(self.asked_of_the_vm(), ["uv sync --frozen"])

    def test_an_install_that_changes_the_lockfile_is_not_held_to_it(self):
        self.later_slice()
        self.machine.told = [("uv sync", lambda _command: (self.lay({"planning/000_problem.md": "changed by the install\n"}, self.copy), (0, ""))[1])]
        self.no("install and check", "changed what the repository holds (planning/000_problem.md): it is not held to the lockfile")
        self.assertEqual(self.asked_of_the_vm(), ["uv sync --frozen", "git status --porcelain"])

    def test_a_check_that_fails_before_anything_is_built_says_no(self):
        self.later_slice()
        self.machine.told = [("sh check.sh", (1, "playhouse/renewal.py:1:1: E501 line too long\nFound 1 error."))]
        self.no("install and check", "the stack's check (`sh check.sh`) fails in the VM before anything is built: Found 1 error.")

    def test_a_stack_that_names_no_check_command_goes_back_to_the_stack(self):
        self.changed("012_stack.md", "- check: sh check.sh", "- checks: sh check.sh")
        self.no("install and check", "the stack names no check command under `## Commands`")


class ABrowser(Project):
    def test_a_real_browser_that_opens_a_page_and_captures_it_says_yes(self):
        self.yes("a browser", "a real browser in the VM opened a page and captured it (4312 bytes of picture)")
        asked = self.asked_of_the_vm()[0]
        for words in ("--headless", "--screenshot=", "command -v", "chromium", "PNG"):
            self.assertIn(words, asked)

    def test_no_browser_no_start(self):
        self.machine.told = [("--screenshot", (4, "KD-NO-BROWSER"))]
        self.no("a browser", "the slice has screens and the VM has no browser: one is installed in the VM first", "apt-get install")

    def test_a_browser_that_captures_nothing_says_no_with_its_last_words(self):
        self.machine.told = [("--screenshot", (6, "Missing X server or $DISPLAY"))]
        self.no("a browser", "the browser in the VM opened no page: Missing X server or $DISPLAY")
        self.machine.told = [("--screenshot", (0, "KD-CAPTURED 0"))]
        self.no("a browser", "opened no page")

    def test_a_slice_with_no_screen_asks_for_no_browser(self):
        (self.folder / "011_screens.md").write_text("No screen: the slice is a command, and nothing is shown.\n", encoding="utf-8", newline="\n")
        self.yes("a browser", "the slice has no screen, so no browser is asked for")
        self.assertEqual(self.machine.asked, [])


class Start(Project):
    def test_every_check_says_yes_or_later_of_the_playhouse_and_next_makes_nothing(self):
        code, said = self.go("next")
        self.assertEqual(code, 0, said)
        self.assertIn("The checks before the build of Slice 1: Renew a season ticket and pay for it:", said)
        self.assertEqual([line.split(":")[0] + ":" + line.split(":")[1] for line in said.splitlines() if line.startswith("- ")],
                         ["- yes: the plan", "- yes: merged", "- yes: the user's own folder", "- yes: the tracker", "- yes: the VM", "- yes: made-up data", "- later: install and check",
                          "- yes: a browser"])
        self.assertIn("7 of 8 hold, and install and check is proven later, at step 0. The build can start", said)
        self.nothing_made()

    def test_one_no_refuses_the_start_and_nothing_is_made(self):
        self.machine.tracked = (0, TRACKER.replace("open issues: 0", 'open issues: 1, of which 1 is labelled critical, high or blocking\n  - #3 "Money taken twice" [blocking]'))
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn('- NO: the tracker: 1 things are open that come before this slice: the issue #3 ("Money taken twice", labelled blocking)', said)
        self.assertIn("6 of 8 hold, and install and check is proven later, at step 0. The build does not start: nothing is made, and no builder is launched, "
                      "until each of these says yes: the tracker.", said)
        self.nothing_made()
        code, said = self.go("next")
        self.assertEqual(code, 0, said)
        self.assertIn("The build does not start until each says yes.", said)

    def test_while_the_vm_says_no_nothing_more_is_asked_of_it(self):
        self.machine.inspected = (0, INSPECT.replace(f"- VM for this project: {VM}", "- VM for this project: none"))
        self.machine.told = [("register.json", (1, "Error: sandbox not found"))]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        for name in ("made-up data", "install and check", "a browser"):
            self.assertIn(f"- NO: {name}: not asked: it is asked of the VM, and the VM's own check comes first", said)
        self.assertEqual(len(self.machine.asked), 1, self.machine.asked)       # whether a build is already started, and nothing after
        self.nothing_made()

    def test_the_start_makes_the_branch_and_the_four_files_in_the_vms_copy_and_nothing_in_the_users_folder(self):
        before = self.git("rev-parse", "main")
        code, said = self.go("start")
        self.assertEqual(code, 0, said)
        self.assertIn("7 of 8 hold, and install and check is proven later, at step 0.\n- the branch: build/slice-001, in the VM's copy, made from main\n"
                      "- commits as: the name and address this folder's git commits as, set in the VM's copy for step 0's commit and every step's\n", said)
        self.assertIn("- the register: building/slice-001/register.json: 6 criteria (3 the slice's, 3 from the answers), each with its home and where it is shown, "
                      "and 12 answers the design gives a home, each a row under its own name with the answer's words; "
                      "the build's own entries: start (empty), address (empty), load (empty)", said)
        self.assertIn("- what exists: building/slice-001/exists.md: 12 states of a screen with their exact words, 24 examples named by what they stand for; no code yet", said)
        self.assertIn("- what a builder is handed: building/slice-001/handover.md", said)
        self.assertIn("- what each state says: .kd/shown-words.json, which the next commit holds\n"
                      "- the helper that drives pages: tests/drive.py, tests/drive_page.py, tests/drive_wire.py, laid by the start in the VM's copy, in no commit: step 0's commit holds it\n- all of it is in the VM's copy of the project and in no commit (.kd/shown-words.json, tests/drive.py, tests/drive_page.py, tests/drive_wire.py go in step 0's); nothing was written, switched or committed in this folder", said)
        self.assertIn("Next is step 0, inside the VM, by a builder handed building/slice-001/handover.md and nothing else", said)
        # In the VM's copy: the branch, from the default branch's commit; the four files, in no commit; its own exclude line, and the project's ignore file as it was.
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.copy), "build/slice-001")
        self.assertEqual(self.git("rev-parse", "build/slice-001", where=self.copy), before)
        self.assertEqual(sorted(path.name for path in (self.copy / "building" / "slice-001").iterdir()), MADE)
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all", where=self.copy), "?? .kd/shown-words.json\n?? tests/drive.py\n?? tests/drive_page.py\n?? tests/drive_wire.py")
        self.assertEqual((self.copy / ".kd" / "shown-words.json").read_text(encoding="utf-8"), start.shown_words(self.read()))
        self.assertEqual((self.copy / ".git" / "info" / "exclude").read_text(encoding="utf-8").splitlines()[-1], "/building/")
        self.assertEqual((self.copy / ".gitignore").read_bytes(), (PLAN / ".gitignore").read_bytes())
        self.assertEqual([each for each in self.machine.asked if each.startswith("put ")],
                         ["put .kd/shown-words.json", *(f"put tests/{name}" for name in start.HELPER), *(f"put building/slice-001/{name}" for name in ("handover.md", "exists.md", "register.md", "register.json"))])
        # In the user's own folder: nothing.
        self.untouched()
        self.assertNotIn("/building/", (self.owner / ".git" / "info" / "exclude").read_text(encoding="utf-8"))
        self.assertEqual(self.git("rev-parse", "main"), before)

    def test_the_plans_documents_are_byte_for_byte_as_they_were_in_both_places(self):
        self.assertEqual(self.go("start")[0], 0)
        for path in PLAN.rglob("*"):
            if path.is_file():
                for where in (self.owner, self.copy):
                    self.assertEqual((where / path.relative_to(PLAN)).read_bytes(), path.read_bytes(), path.name)

    def test_what_is_put_into_the_vm_is_what_was_drawn_here_and_reads_back_the_same(self):
        self.assertEqual(self.go("start")[0], 0)
        self.assertEqual(self.made("register.json"), register.text(self.register()))
        self.assertEqual(self.made("register.md"), register.drawing(self.register()))
        self.assertEqual(self.register()["plan"], self.read()["plan mark"])
        for name in MADE:
            self.assertEqual((self.copy / "building" / "slice-001" / name).read_bytes().count(b"\r"), 0, name)

    def test_started_already_the_start_says_so_and_makes_nothing(self):
        self.assertEqual(self.go("start")[0], 0)
        kept = self.register()
        register.fill(kept, "start", START)
        self.keep(kept)
        self.machine.asked = []
        code, said = self.go("start")
        self.assertEqual((code, said), (0, "The build of Slice 1: Renew a season ticket and pay for it has started already (started, step 0 not proven): nothing is made. "
                                           "What step 0 still lacks is said by the `next` command.\n"))
        self.assertEqual(len(self.machine.asked), 1, self.machine.asked)        # the register read out of the VM, and nothing after
        self.assertIn("cat building/slice-001/register.json", self.machine.asked[0])
        self.assertEqual(self.register()["entries"]["start"]["value"], START)
        self.untouched()

    def test_started_already_next_says_what_step_0_still_lacks_from_the_register_read_out_of_the_vm(self):
        self.assertEqual(self.go("start")[0], 0)
        kept = self.register()
        register.fill(kept, "start", START)
        self.keep(kept)
        self.machine.asked = []
        code, said = self.go("next")
        self.assertEqual(code, 0, said)
        self.assertIn("The build of Slice 1: Renew a season ticket and pay for it has started: started, step 0 not proven.", said)
        self.assertIn(f"- start: written (`{START}`), and not proven as it stands: the `step0` command proves it", said)
        self.assertIn("- address: not written yet (the one address it answers at once started, on the machine it runs on)", said)
        self.assertIn("- load: not written yet", said)
        self.assertIn("- step 0: not proven yet", said)
        self.assertEqual(len(self.machine.asked), 1, self.machine.asked)

    def test_started_already_on_a_plan_that_changed_since_the_start_says_how_the_register_is_made_again(self):
        self.assertEqual(self.go("start")[0], 0)
        self.changed("005_approach.md", "\n", "\n\n")
        code, said = self.go("start")
        self.assertEqual(code, 0, said)
        self.assertIn("has started already (stale: the plan changed after the register was made): nothing is made", said)
        self.assertIn("the register is made again inside the VM, with the `register` command", said)

    def test_state_is_asked_of_the_vm_from_outside_and_read_here_inside(self):
        self.assertEqual(self.go("state"), (0, "none\n"))
        self.machine.enter()
        self.assertEqual(self.go("state"), (0, "none\n"))
        self.machine.leave()
        self.assertEqual(self.go("start")[0], 0)
        self.machine.asked = []
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))
        self.assertEqual(len(self.machine.asked), 1)
        self.changed("005_approach.md", "\n", "\n\n")
        self.assertEqual(self.go("state"), (0, "stale: the plan changed after the register was made\n"))
        self.machine.enter()
        self.machine.asked = []
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))
        self.assertEqual(self.machine.asked, [])

    def test_a_vm_that_cannot_be_asked_for_the_register_is_said_and_never_taken_for_no_build(self):
        for answer, why in (((1, "Error: the sandbox did not start"), "Error: the sandbox did not start"), ((0, ""), "it answered nothing")):
            self.machine.told = [("register.json", answer)]
            code, said = self.go("state")
            self.assertEqual((code, said), (1, f"not known: the VM could not be asked for the register ({why}): it is asked again once the VM answers\n"))
            code, said = self.go("start")
            self.assertEqual(code, 1, said)
            self.assertIn(f"- REFUSED: whether a build of this slice is already started could not be asked of the VM ({why}): the start is run again once the VM answers", said)
            code, said = self.go("next")
            self.assertEqual(code, 0, said)
            self.assertIn(f"Whether a build of this slice is already started could not be asked of the VM ({why})", said)
            self.assertNotIn("The build can start", said)
            self.nothing_made()

    def test_a_register_in_the_vm_that_someone_wrote_over_is_said_and_never_taken_for_none(self):
        self.assertEqual(self.go("start")[0], 0)
        (self.copy / "building" / "slice-001" / "register.json").write_text("{ start: uv run", encoding="utf-8")
        self.assertEqual(self.go("state"), (0, "stale: the register cannot be read, and is made again by the `register` command, inside the VM\n"))
        for command in ("next", "start"):
            code, said = self.go(command)
            self.assertEqual(code, 1, said)
            self.assertIn("the register (building/slice-001/register.json, in the VM's copy of the project) is not as the script wrote it (line 1", said)
            self.assertIn("make it again with the start's `register` command, inside the VM", said)
        self.assertEqual((self.copy / "building" / "slice-001" / "register.json").read_text(encoding="utf-8"), "{ start: uv run")

    def test_a_notice_the_vm_tool_boxes_round_the_register_is_not_read_as_part_of_it(self):
        self.assertEqual(self.go("start")[0], 0)
        answer = self.machine.answer
        self.machine.answer = lambda command: (lambda code, said: (code, start.quiet(f"✓ sandbox {VM} — started\n{said}{NOTICE}")))(*answer(command))
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))

    def test_the_start_and_next_are_refused_inside_a_vm(self):
        self.machine.enter()
        for command in ("next", "start"):
            code, said = self.go(command)
            self.assertEqual((code, said), (1, "- REFUSED: this session is inside a VM, and the VM's locks and the hosts it may reach are set and read outside it: "
                                               "the start is run on the user's own machine, in the project's folder\n"))
        self.assertEqual(self.machine.asked, [])
        self.nothing_made()

    def test_what_reads_and_writes_the_builds_records_is_refused_outside_the_vm(self):
        self.assertEqual(self.go("start")[0], 0)
        self.machine.asked = []
        for arguments in (("set", "start", START), ("step0", "tests/test_trivial.py", "1, 1", "1, 2"), ("load", "Ada Reyes", "/ticket/x", "tickets=tickets.csv"), ("register",)):
            code, said = self.go(*arguments)
            self.assertEqual(code, 1, said)
            self.assertIn("- REFUSED: this command reads and writes the build's own records and runs what a builder wrote, and that is done inside the project's VM and nowhere else: "
                          "run it inside the VM, in its copy of the project", said)
        self.assertEqual(self.machine.asked, [])
        self.untouched()

    # --- what is made, made in the VM's copy --------------------------------------------------------------------------------
    def test_a_branch_already_there_in_the_vms_copy_is_the_one_the_build_goes_on(self):
        self.git("branch", "build/slice-001", where=self.copy)
        code, said = self.go("start")
        self.assertEqual(code, 0, said)
        self.assertIn("- the branch: build/slice-001, in the VM's copy, there already\n", said)
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.copy), "build/slice-001")

    def test_the_exclude_line_is_added_once_after_whatever_the_copys_list_already_holds(self):
        exclude = self.copy / ".git" / "info" / "exclude"
        exclude.write_bytes(b"*.tmp")           # no end of line after it
        self.assertEqual(self.go("start")[0], 0)
        self.assertEqual(exclude.read_text(encoding="utf-8"), "*.tmp\n/building/\n")
        shutil.rmtree(self.copy / "building"), shutil.rmtree(self.copy / ".kd"), shutil.rmtree(self.copy / "tests")      # what the start made, the helper among it
        self.assertEqual(self.go("start")[0], 0)
        self.assertEqual(exclude.read_text(encoding="utf-8"), "*.tmp\n/building/\n")
        exclude.unlink()
        shutil.rmtree(self.copy / "building"), shutil.rmtree(self.copy / ".kd"), shutil.rmtree(self.copy / "tests")      # what the start made, the helper among it
        self.assertEqual(self.go("start")[0], 0)
        self.assertEqual(exclude.read_text(encoding="utf-8"), "/building/\n")

    def test_a_vms_copy_that_cannot_be_put_on_the_branch_is_refused_and_nothing_is_written(self):
        self.machine.told = [("git checkout", (128, "fatal: a branch named 'build/slice-001' already exists"))]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: the VM's copy could not be put on the branch build/slice-001 (fatal: a branch named 'build/slice-001' already exists): "
                      "what stands in the way is looked at inside the VM, and the start is run again", said)
        self.assertFalse(any(each.startswith("put ") for each in self.machine.asked))
        self.nothing_made()

    def test_a_copy_that_cannot_be_told_to_keep_the_builds_folder_out_of_its_commits_is_refused(self):
        self.machine.told = [("info/exclude", (1, "sh: cannot create .git/info/exclude: Permission denied"))]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: the VM's copy could not be told to keep building/ out of its commits (sh: cannot create .git/info/exclude: Permission denied)", said)
        self.assertFalse((self.copy / "building").exists())

    def test_a_file_that_cannot_be_written_in_the_vm_refuses_the_start_and_what_was_written_is_taken_out(self):
        self.machine.unwritable = ["register.md"]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: building/slice-001/register.md could not be written in the VM's copy (Error: the sandbox did not start). "
                      "What was written of the start is taken out again, and the start is run again once the VM answers", said)
        self.assertFalse((self.copy / "building" / "slice-001").exists())
        self.assertEqual(self.go("state"), (0, "none\n"))
        self.machine.unwritable = []
        self.assertEqual(self.go("start")[0], 0)
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))

    def test_what_cannot_be_taken_out_again_is_said_with_the_command_that_removes_it(self):
        self.machine.unwritable = ["register.md"]
        self.machine.told = [("rm -rf building", (1, "Error: the sandbox did not start"))]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("What was written of it is removed inside the VM (rm -rf building/slice-001 .kd/shown-words.json tests/drive.py tests/drive_page.py tests/drive_wire.py), and the start is run again once the VM answers", said)

    def test_a_register_that_reads_back_out_of_the_vm_otherwise_than_written_refuses_the_start(self):
        self.machine.garbled = ["register.json"]
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: building/slice-001/register.json could not be written in the VM's copy (read back out of the VM, it is not what was written)", said)
        self.assertFalse((self.copy / "building" / "slice-001").exists())

    def test_a_document_of_the_plan_that_the_default_branch_does_not_hold_as_it_stands_here_refuses_the_start(self):
        self.lay({"planning/000_problem.md": "# The problem\n\nSaid another way, and in no commit.\n", "planning/notes.md": "A note.\n"})
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("7 of 8 hold", said)
        self.assertIn("- REFUSED: main does not hold 2 of the plan's documents as they stand here (the first: planning/000_problem.md), and the VM's copy is that branch's commit: "
                      "a builder would be handed what is not there. The change is merged first, or taken back", said)
        self.nothing_made_but_the_change()

    def nothing_made_but_the_change(self):
        self.assertFalse((self.copy / "building").exists())
        self.assertEqual(self.git("branch", "--format=%(refname:short)", where=self.copy), "main")
        self.assertFalse((self.owner / "building").exists())

    def test_a_plan_with_no_pull_request_is_in_the_vm_only_once_the_default_branch_holds_it(self):
        path = self.folder / "014_owner-list.md"
        path.write_text('Skipped at the user\'s word, 2026-03-02: "no pull request for the plan"\n\n' + path.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        self.assertEqual(start.plan_.main(["draw", str(self.folder)], io.StringIO()), 0)
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- yes: merged: no pull request was opened for this plan, at the user's recorded word", said)
        self.assertIn("- REFUSED: main does not hold 2 of the plan's documents as they stand here (the first: planning/slice-001/014_owner-list.md)", said)
        self.assertIn("(a plan with no pull request of its own is committed on main by its owner), and the start is run again", said)
        self.nothing_made_but_the_change()
        self.commit("The plan, with no pull request of its own")
        self.git("fetch", "-q", self.owner.as_posix(), "main", where=self.copy)
        self.git("merge", "-q", "--ff-only", "FETCH_HEAD", where=self.copy)
        code, said = self.go("start")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["plan"], self.read()["plan mark"])

    def test_a_folder_that_is_not_there_and_a_command_that_is_none_are_said(self):
        said = io.StringIO()
        self.assertEqual(start.main(["start", str(self.project / "planning" / "slice-009")], said, self.machine), 1)
        self.assertIn("there is no folder", said.getvalue())
        self.assertIn("no stage is missing for that", said.getvalue())
        for arguments in ([], ["begin", str(self.folder)], ["set", str(self.folder), "start"], ["step0", str(self.folder), "tests/test_trivial.py", "1"]):
            said = io.StringIO()
            self.assertEqual(start.main(arguments, said, self.machine), 2)
            self.assertIn("python3 -I start.py start SLICE", said.getvalue())
            self.assertIn("Not settled here: how this plugin's `build` folder comes to be inside the VM", said.getvalue())


class TheRegister(Project):
    at = "started"

    def rows(self):
        return {row["name"]: row for row in self.register()["rows"]}

    def test_it_has_a_row_for_each_of_the_six_criteria_under_the_name_planning_gave_it(self):
        rows = self.rows()
        self.assertEqual(list(rows), NAMES + BUILT)
        rows = {name: rows[name] for name in NAMES}
        self.assertEqual({name: row["homes"] for name, row in rows.items()},
                         {"renew-and-pay / 1": ["C1"], "renew-and-pay / 2": ["C1"], "refund-a-renewal / 1": ["C2"], "A931": ["C1"], "A932": ["C4"], "A913": ["C2"]})
        self.assertEqual({name: [each["state"] for each in row["shown"]] for name, row in rows.items()},
                         {"renew-and-pay / 1": ["S2"], "renew-and-pay / 2": ["S3"], "refund-a-renewal / 1": ["S7", "S8", "S9", "S12"], "A931": ["S2"], "A932": [], "A913": ["S10"]})
        self.assertEqual(rows["renew-and-pay / 2"]["shown"], [{"state": "S3", "title": "Card refused"}])
        self.assertEqual(rows["renew-and-pay / 1"]["not shown"], "")
        self.assertEqual(rows["A932"]["not shown"], "the secret key is what never appears; no state shows it. The record the office reads is the product's log, not a screen of this slice.")
        self.assertTrue(all(row["stamps"] == [] and row["no home"] == "" and row["mark"] == register.row_mark(row) for row in rows.values()))

    def test_an_answer_the_design_gives_a_home_and_no_criterion_is_a_row_too_after_the_criteria_with_the_answers_own_words(self):
        rows = self.rows()
        self.assertEqual(list(rows)[6:], BUILT)
        written = (self.folder / "008_answers.md").read_text(encoding="utf-8")
        for name in BUILT:
            self.assertIn(f"\nSays: {rows[name]['criterion']}\n", written, name)
            self.assertTrue(rows[name]["from"].startswith(f"answer {name}: "), name)
            self.assertTrue(rows[name]["homes"] and rows[name]["stamps"] == [], name)
        self.assertEqual((rows["A938"]["homes"], rows["A940"]["homes"], rows["A944"]["homes"]), (["C5"], ["C7"], ["C1"]))
        self.assertEqual(rows["A943"]["shown"], [{"state": "S11", "title": "Refund not confirmed"}])       # a state that shows one is kept
        self.assertEqual(rows["A938"]["not shown"], "an answer with no criterion of its own: the screens stage was not asked which state shows it")
        self.assertNotIn("A901", rows)      # an answer with no home in the design is no row: nothing of it is built
        self.assertNotIn("A204", rows)

    def test_each_row_has_the_criterions_own_words(self):
        rows = self.rows()
        written = (self.folder / "004_slice.md").read_text(encoding="utf-8")
        for name in NAMES[:3]:
            self.assertIn(f"- **{name}**: {rows[name]['criterion']}\n", written)
            self.assertTrue(rows[name]["criterion"].startswith("Given "))
        self.assertEqual(rows["renew-and-pay / 1"]["criterion"], "Given Ada Reyes holds a season ticket for this season, when she renews it and pays by card, "
                                                                 "then she is shown that her renewal is recorded and that her payment is being taken.")
        self.assertEqual(rows["A932"]["criterion"], "Given a payment request that failed, when the office reads the record of it, then nothing of the secret key appears in it.")
        self.assertEqual(rows["A913"]["criterion"], "Given someone in the office who is not the named person, when they ask to refund a renewal, then it is refused and they are told who can.")

    def test_a_row_from_an_answer_names_it_and_carries_its_harm_where_it_has_one(self):
        rows = self.rows()
        self.assertEqual(rows["A913"]["from"], "answer A913: Who in the office may refund")
        self.assertEqual((rows["A913"]["harm"], rows["A913"]["under"]), ("high", "refund-a-renewal"))
        self.assertEqual((rows["A931"]["harm"], rows["A931"]["under"]), ("", "renew-and-pay"))
        self.assertEqual((rows["renew-and-pay / 1"]["from"], rows["renew-and-pay / 1"]["harm"], rows["renew-and-pay / 1"]["under"]), ("the slice", "", "renew-and-pay"))

    def test_it_names_the_parts_and_holds_the_builds_own_entries_empty(self):
        kept = self.register()
        self.assertEqual((kept["register"], kept["slice"], kept["title"]), (1, "slice-001", "Slice 1: Renew a season ticket and pay for it"))
        self.assertEqual(kept["plan"], self.read()["plan mark"])
        self.assertEqual(kept["parts"]["C4"], "Card payments")
        self.assertEqual(list(kept["entries"]), ["start", "address", "load"])
        self.assertTrue(all(entry["value"] == "" and entry["proven"] is None for entry in kept["entries"].values()))
        self.assertIsNone(kept["step 0"])

    def test_its_drawing_is_a_table_a_person_reads_with_each_parts_title_beside_its_name(self):
        drawn = self.made("register.md")
        self.assertIn("## Each criterion (18)", drawn)
        self.assertIn("| refund-a-renewal / 1 | Given a renewal that was paid for, when the office refunds it, then the subscriber is shown as refunded. | the slice | C2 (Refund) | "
                      "S7 (The office's renewals), S8 (No renewals yet), S9 (Refunded), S12 (Her renewal was refunded) | - | none yet |", drawn)
        self.assertIn("| C4 (Card payments) | not shown: the secret key is what never appears; no state shows it.", drawn)
        self.assertIn("| answer A913: Who in the office may refund | C2 (Refund) | S10 (Not the one who may refund) | high | none yet |", drawn)
        self.assertIn("| `start` | the command that starts the product, run from the project's folder | step 0 | - | empty | no |", drawn)
        self.assertIn("## Step 0\n\nNot proven yet.", drawn)

    def test_what_exists_holds_the_exact_words_of_every_state_and_says_nothing_is_built(self):
        listed = self.made("exists.md")
        self.assertEqual(listed.count("\n### S"), 12)
        self.assertIn('### S3: Card refused\n\nThe screen "Renew", its page `planning/slice-001/011_screens/refused.html`.\n\n'
                      "Enters by: she comes back from PayRight's card form and her card is refused; or she opens her link after her payment was declined\n"
                      "Leaves by: Pay {the sheet's price} and renew -> S2; Pay {the sheet's price} and renew -> S3; Pay {the sheet's price} and renew -> S4\n\n"
                      '- "Renew your season ticket"\n'
                      '- "Your card was refused. Nothing was taken. You can pay with another card."\n- "Pay {the sheet\'s price} and renew"\n', listed)
        self.assertIn('- "being taken", "paid", "refused", "not yet known", "refunded", "disputed", "lost": one of these in each row\'s Payment column', listed)
        self.assertIn('- "Refund": only in a row that says paid', listed)
        screens = (self.folder / "011_screens.md").read_text(encoding="utf-8")
        said = [line[len("Says: "):] for line in screens.splitlines() if line.startswith("Says: ")]
        self.assertEqual(len(said), 27)
        for each in said:
            self.assertIn(f"- {each}\n", listed.replace("{the sheet's price}", "£180.00").replace("{the subscriber's name}", "Ada Reyes").replace(
                "{the named person's name}", "Jo Marsh").replace("{the season's last day}", "30 June 2026").replace("{the day the payment request was first sent}", "12 March 2026"))
        self.assertTrue((self.project / "planning/slice-001/011_screens/refused.html").is_file())
        self.assertIn("## Test files and helpers\n\nNone yet: nothing is built.", listed)
        self.assertIn("## Code already there\n\nNone yet: this is the first slice built.", listed)

    def test_what_exists_names_each_examples_place_and_lists_the_examples_once(self):
        # Builders typed a page's sentences into their tests: no one could tell a page's examples from its own words.
        listed = self.made("exists.md")
        self.assertIn('- "Refunded: {the sheet\'s price} was given back to {the subscriber\'s name}."\n', listed)
        self.assertIn("Each sentence with its places, for a test to read: `.kd/shown-words.json`.", listed)
        self.assertEqual(listed.count('- "£180.00": the sheet\'s price\n'), 1)
        self.assertIn('- "Subscriber 20": another subscriber\'s name\n', listed)
        self.assertNotIn("£180.00", listed.split("### S1:")[1])

    def test_a_test_in_any_language_reads_each_states_sentences_with_a_place_for_each_example(self):
        # Met in the builder's paid runs: the file was in no commit, so the clean copy's check failed on it, and sessions parsed the plan's pages with
        # patterns of their own; a test picked a button by its index; a link no `Says:` line gave was typed into a test.
        held = json.loads((self.copy / ".kd" / "shown-words.json").read_text(encoding="utf-8"))
        self.assertEqual(set(held), {"drawn", "states"})
        self.assertEqual(len(held["states"]), 12)
        self.assertFalse((self.copy / "building" / "slice-001" / "shown-words.json").exists(), "one copy, the one the commits hold")
        states = held["states"]
        self.assertEqual(states["S1"]["says"], [{"kind": "heading", "says": "Renew your season ticket", "places": []},
                                                {"kind": "text", "says": "Your season ticket for this season runs until {the season's last day}.",
                                                 "places": ["the season's last day"], "note": "(left out when she came from S6)"},
                                                {"kind": "button", "says": "Pay {the sheet's price} and renew", "places": ["the sheet's price"]}])
        self.assertEqual(states["S2"]["says"][-1], {"kind": "link", "says": "See your season ticket", "places": []}, "a link no `Says:` line gives")
        one = states["S5"]["says"][1]
        self.assertEqual(one["places"], ["the sheet's price", "the day the payment request was first sent"])
        mine = one["says"].replace("{the sheet's price}", "£42.50").replace("{the day the payment request was first sent}", "1 May 2027")
        self.assertEqual(mine, "Renewed for next season. Your payment of £42.50 on 1 May 2027 has settled.")
        self.assertEqual([each["kind"] for each in states["S7"]["says"]].count("button"), 1, "fourteen buttons of the same words, said once")
        self.assertIn("- `.kd/shown-words.json`: for each state, how it is entered (`entered`) and each way out (`leaves`: by what, to which state)", self.made("handover.md"))

    def test_each_state_says_how_it_is_entered_and_left_and_no_examples_value_is_handed_as_a_tests_data(self):
        # Met in the builder's paid runs: S1 is entered from her link or by Renew it now from S6; two builds of three broke Pay on the second way and
        # none tested it, as nothing handed said how a state is entered; and two of three filled a place with the example's value beside it.
        text = (self.copy / ".kd" / "shown-words.json").read_text(encoding="utf-8")
        states = json.loads(text)["states"]
        self.assertEqual(states["S1"]["entered"], "the subscriber opens her link while her season ticket is for this season and has no renewal; or she follows Renew it now from S6")
        self.assertEqual(states["S1"]["leaves"], [{"by": "Pay {the sheet's price} and renew", "to": to} for to in ("S2", "S3", "S4")])
        self.assertEqual(states["S6"]["leaves"], [{"by": "Renew it now", "to": "S1"}])
        self.assertEqual((states["S5"]["leaves"], states["S5"]["ends"]), ([], "the renewal is done and nothing more is asked of her"))
        self.assertEqual(states["S7"]["says"][1]["note"], "one of these in each row's Payment column")
        for value in ("£180.00", "30 June 2026", "12 March 2026", "Ada Reyes", "Jo Marsh", "Subscriber 1"):
            self.assertNotIn(value, text)
        self.assertEqual(len([line for line in text.splitlines() if '"says": ' in line and '"kind": ' in line]), sum(len(each["says"]) for each in states.values()), "a line a sentence")
        listed = self.made("exists.md")
        self.assertIn("Enters by: the subscriber opens her link while her season ticket is for this season and has no renewal; or she follows Renew it now from S6\n"
                      "Leaves by: Pay {the sheet's price} and renew -> S2; Pay {the sheet's price} and renew -> S3; Pay {the sheet's price} and renew -> S4\n", listed)
        self.assertIn("the plan's, and never a test's data", listed)

    def test_a_builder_is_handed_every_document_of_the_plan_by_its_path_and_no_summary(self):
        handed = self.made("handover.md")
        documents = [path.relative_to(self.project).as_posix() for path in sorted((self.project / "planning").rglob("*")) if path.is_file()]
        self.assertEqual(len(documents), 51)
        for each in documents:
            self.assertIn(f"- `{each}`\n", handed)
        for each in ("- `building/slice-001/register.json`: one row a criterion", "- `building/slice-001/exists.md`: the exact words of every state of a screen",
                     "As `planning/slice-001/012_stack.md` writes them:\n- install: uv sync --frozen\n- test: uv run python -m unittest\n- check: sh check.sh, which runs every row",
                     "nothing here is a summary, and no earlier finding or opinion is handed", "the build's one page of rules is not written yet"):
            self.assertIn(each, handed)
        # Nothing of the plan's own words is said again: the hand-over is paths, and the stack's three commands as written.
        self.assertNotIn("Ada Reyes", handed)
        self.assertNotIn("Given ", handed)

    def test_a_builder_is_told_the_checks_a_step_is_held_to_with_their_numbers_as_the_stack_script_reads_them(self):
        handed = self.made("handover.md")
        self.assertIn("## The checks a step is held to\n\nAs `planning/slice-001/012_stack.md` sets them, read by the stack stage's own script. "
                      "One command runs every check of a step: `sh check.sh`, before each row's `green` and at the gate.\n\nAt every step:\n", handed)
        self.assertIn("\n- size limits: complexity 10, depth 4, parameters 4, a function 40, a file 300, a line 100 (looser: ruff counts a function's statements", handed)
        self.assertIn("\n- unused code: 0; with ruff F401, F841: `uv run ruff check`\n", handed)
        self.assertIn("\nOnce a slice, at its end:\n- security reading: once a slice; each finding mended, or answered in the slice's pull request; "
                      "with ruff's S rules (flake8-bandit's), run apart from the selection, an assert in the tests' files left out, as a test asserts by its nature: "
                      '`uv run ruff check --select S --per-file-ignores "tests/*:S101"`\n- advisories and licences: not picked: ', handed)
        at_every_step = handed.split("At every step:")[1].split("Once a slice")[0]
        self.assertEqual(len(re.findall(r"^- ", at_every_step, re.M)), len(stack.CHECKS) - len(stack.ONCE_A_SLICE))

    def test_a_looser_number_is_told_as_the_stack_sets_it_with_its_reason_and_a_check_not_picked_is_told_as_not_picked(self):
        self.changed("012_stack.md", "| complexity 10 (C901), depth 4 (PLR1702), parameters 4", "| complexity 12 (C901), depth 3 (PLR1702), parameters 4")
        self.changed("012_stack.md", "| type-aware lint | ruff 0.14.1, a development dependency held in the lockfile; a wide selection | uv run ruff check | new code: 0 |",
                     "| type-aware lint | not picked: the language's own reading is enough here | | |")
        handed = start.handover(self.read())
        self.assertIn("\n- size limits: complexity 12, depth 3, parameters 4, a function 40, a file 300, a line 100 (looser: ruff counts", handed)
        self.assertIn("\n- type-aware lint: not picked: the language's own reading is enough here\n", handed)

    def test_a_number_the_stack_says_no_rule_holds_is_told_as_not_held(self):
        self.changed("012_stack.md", "depth 4 (PLR1702),", "depth 4 (not held: no rule of this tool counts depth),")
        handed = start.handover(self.read())
        self.assertIn("depth 4 (not held: no rule of this tool counts depth), parameters 4", handed)

    def test_a_tests_time_is_told_with_what_holds_it_or_that_nothing_does_and_no_file_is_written_to_break_it(self):
        # A plan's "a test 5 seconds" beside unittest, which has no limit on a test's time, stopped the first build that read it: the stack's script
        # asks what holds the number, in brackets after it, and each reader of the row takes it with its brackets.
        was = next(line for line in (self.folder / "012_stack.md").read_text(encoding="utf-8").splitlines() if line.startswith("| test timeouts and order |"))
        held = "| test timeouts and order | pytest-timeout 2.4.0, a development dependency held in the lockfile | uv run pytest -p timeout | a test 5 seconds (--timeout 5) |"
        unheld = "| test timeouts and order | the runtime's faulthandler timer | uv run python -m unittest | a test 5 seconds (not held: nothing stops a test that runs on) |"
        for old, new, told in ((was, held, "\n- test timeouts and order: a test 5 seconds (--timeout 5); with pytest-timeout 2.4.0, a development dependency held "
                                            "in the lockfile: `uv run pytest -p timeout`\n"),
                               (held, unheld, "\n- test timeouts and order: a test 5 seconds (not held: nothing stops a test that runs on); with the runtime's "
                                              "faulthandler timer: `uv run python -m unittest`\n")):
            with self.subTest(new=new):
                self.changed("012_stack.md", old, new)
                self.assertEqual([each for each in stack.problems(stack.load(self.folder))[0] if "test timeouts" in each], [])
                self.assertIn(told, start.handover(self.read()))
                proven, not_proved = start.limits_of(self.read())
                self.assertEqual([each for each in proven if each[0] == "test timeouts and order"], [])
                self.assertIn(f"test timeouts and order: {start.NOT_PROVED['test timeouts and order']}", not_proved)
        self.assertEqual(stack.not_held(stack.load(self.folder))[-1], ("test timeouts and order", "a test", 5, "nothing stops a test that runs on"))

    def test_a_to_do_the_row_says_no_rule_holds_is_not_proved(self):
        # Met on 2026-12-14: the real build's stack wrote "to-dos (not held: no rule read)", and step 0's proof asked for a rule all the same.
        row = "commented-out code (ERA001); to-dos (not held: no rule read)"
        self.assertTrue(start.said_not_held("a to-do", row))
        self.assertFalse(start.said_not_held("a to-do", "commented-out code (not held: no rule read); to-dos (FIX002)"))
        self.assertFalse(start.said_not_held("an unused import", row))
        was = next(line for line in (self.folder / "012_stack.md").read_text(encoding="utf-8").splitlines() if line.startswith("| code in comments and to-dos |"))
        cells = was.split("|")
        cells[4] = " " + row + " "
        self.changed("012_stack.md", was, "|".join(cells))
        proven, not_proved = start.limits_of(self.read())
        self.assertEqual([each for each in proven if each[1] == "a to-do"], [])
        self.assertIn("a to-do (code in comments and to-dos): the stack says no rule holds it", not_proved)

    def test_a_stack_with_no_table_of_checks_tells_the_check_command_alone(self):
        stacked = self.folder / "012_stack.md"
        text = stacked.read_text(encoding="utf-8")
        stacked.write_text(text.split("## Checks")[0] + "## Commands" + text.split("## Commands")[1], encoding="utf-8", newline="\n")
        self.assertIn("## The checks a step is held to\n\nThe stack has no table of checks: a step is held to its `check` command alone.\n", start.handover(self.read()))

    def test_the_page_of_rules_is_handed_by_its_path_once_it_is_written_and_never_made_up(self):
        self.assertFalse(start.RULES.is_file())
        self.assertIn("the build's one page of rules is not written yet: it comes with the builder's text", start.handover(self.read()))
        rules = self.top / "rules.md"
        rules.write_text("# The rules\n", encoding="utf-8")
        self.assertIn("- the build's one page of rules, the same for every project: `build/rules.md` of this plugin", start.handover(self.read(), rules))

    def test_nothing_it_makes_names_a_path_of_the_machine_it_was_made_on(self):
        for name in MADE:
            self.assertNotIn(self.top.as_posix(), self.made(name), name)
            self.assertNotIn(str(self.top), self.made(name), name)

    def test_the_plans_mark_is_the_same_however_a_system_ends_its_lines_and_counts_every_document(self):
        before = self.read()["plan mark"]
        path = self.folder / "004_slice.md"
        path.write_bytes(path.read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        self.assertEqual(self.read()["plan mark"], before)
        self.lay({"planning/slice-002/004_slice.md": "# Another slice\n"})
        self.assertEqual(self.read()["plan mark"], before)
        for name in ("planning/000_problem.md", "planning/slice-001/011_screens/refused.html"):
            with (self.project / name).open("ab") as held:
                held.write(b"more\n")
            self.assertNotEqual(self.read()["plan mark"], before, name)
            before = self.read()["plan mark"]

    def test_a_later_slice_is_told_the_code_and_the_test_helpers_already_there(self):
        self.lay({"playhouse/renewal.py": "RENEWED = 'renewed'\n", "tests/helpers.py": "def a_subscriber():\n    return 'Ada Reyes'\n", "tests/test_renewal.py": "import unittest\n", "check.sh": "uv run ruff check\n"})
        self.commit("Step 1")
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertIn("5 test files and helpers and 2 other files already there", said)
        listed = self.made("exists.md")
        self.assertIn("## Test files and helpers\n\n- `tests/drive.py`\n- `tests/drive_page.py`\n- `tests/drive_wire.py`\n- `tests/helpers.py`\n- `tests/test_renewal.py`\n", listed)
        self.assertIn("## Code already there\n\n- `check.sh`\n- `playhouse/renewal.py`\n", listed)
        self.assertNotIn("building/", listed.split("## Code already there")[1])

    def test_made_again_it_keeps_what_the_build_said_and_every_stamp(self):
        kept = self.register()
        register.stamp(kept, "A931", "red", AT, test="tests/test_pay.py")
        register.fill(kept, "start", START)
        self.keep(kept)
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertNotIn("not kept", said)
        self.assertIn("start (written), address (empty), load (empty)", said)
        again = self.register()
        self.assertEqual(register.row(again, "A931")["stamps"], [{"what": "red", "at": AT, "test": "tests/test_pay.py"}])
        self.assertEqual(again["entries"]["start"]["value"], START)

    def test_made_again_after_a_gap_it_keeps_what_the_build_wrote_and_drops_what_no_longer_holds(self):
        self.go("set", "start", START)
        kept = self.register()
        for name in ("renew-and-pay / 1", "A913"):
            register.stamp(kept, name, "red", AT, saw="seen failing on what it asserts")
        self.keep(kept)
        # The gap went back to the answers: the criterion of A913 says something else now, and every drawing after it is drawn again.
        self.changed("008_answers.md", "then it is refused and they are told who can.", "then it is refused and they are told who can, by name.")
        self.redraw()
        self.assertEqual(self.go("state"), (0, "stale: the plan changed after the register was made\n"))
        code, said = self.go("set", "address", ADDRESS)
        self.assertEqual(code, 1, said)
        self.assertIn("the plan changed after the register was made: the register is made again first, with the `register` command", said)
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertIn("- not kept: A913: the plan says it differently now, so its 1 stamps are dropped: its test is seen red again", said)
        self.assertIn("start (written), address (empty), load (empty)", said)
        rows = self.rows()
        self.assertEqual(rows["renew-and-pay / 1"]["stamps"], [{"what": "red", "at": AT, "saw": "seen failing on what it asserts"}])
        self.assertEqual(rows["A913"]["stamps"], [])
        self.assertTrue(rows["A913"]["criterion"].endswith("told who can, by name."))
        self.assertEqual(self.register()["entries"]["start"]["value"], START)
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))

    def redraw(self):
        """The plan drawn again, as planning draws it in the owner's own folder: the helper the start laid in the VM's copy is not there, and the design
        stage would ask what of it the slice touches, as it asks of a later slice whose default branch holds it."""
        readiness = self.folder / "013_readiness.md"
        if WALKS not in readiness.read_text(encoding="utf-8"):
            readiness.write_text(readiness.read_text(encoding="utf-8") + WALKS, encoding="utf-8", newline="\n")
        aside = self.top / "helper-aside"
        laid = [path for path in (self.project / "tests").glob("drive*.py")]
        aside.mkdir()
        for path in laid:
            path.rename(aside / path.name)
        try:
            for stage in (start.answers, start.readiness.openfacts, start.design, start.screens, start.stack, start.readiness, start.plan_):
                said = io.StringIO()
                assert stage.main(["draw", str(self.folder)], said) == 0, said.getvalue()
        finally:
            for path in laid:
                (aside / path.name).rename(path)

    def test_a_register_made_again_from_a_plan_that_does_not_hold_is_refused(self):
        self.changed("010_design.md", "## C2: Refund", "## C2: Refunds")
        before = self.made("register.json")
        code, said = self.go("register")
        self.assertEqual(code, 1, said)
        self.assertIn("The register is not made again from a plan that does not hold: a stage of the plan is not drawn as its documents stand", said)
        self.assertEqual(self.made("register.json"), before)

    def test_a_register_someone_wrote_over_is_said_and_never_taken_for_none(self):
        (self.copy / "building" / "slice-001" / "register.json").write_text("{ start: uv run", encoding="utf-8")
        self.assertEqual(self.go("state"), (0, "stale: the register cannot be read, and is made again by the `register` command, inside the VM\n"))
        for arguments in (("set", "start", START), ("step0", "tests/test_trivial.py", "1, 1", "1, 2"), ("load", "Ada Reyes", "/ticket/x", "tickets=tickets.csv")):
            code, said = self.go(*arguments)
            self.assertEqual(code, 1, said)
            self.assertIn("is not as the script wrote it (line 1", said)
            self.assertIn("make it again with the start's `register` command, inside the VM, which sets this one aside", said)

    def test_a_register_that_cannot_be_read_is_set_aside_and_made_afresh_and_it_is_said(self):
        (self.copy / "building" / "slice-001" / "register.json").write_text("{ half a register", encoding="utf-8")
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        self.assertIn("- the register that was there could not be read, and is set aside as building/slice-001/register.json.unreadable: ", said)
        self.assertEqual(self.made("register.json.unreadable"), "{ half a register")
        self.assertEqual(list(self.rows()), NAMES + BUILT)
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))

    def test_before_the_start_there_is_no_register_to_make_again(self):
        shutil.rmtree(self.copy / "building")
        code, said = self.go("register")
        self.assertEqual(code, 1, said)
        self.assertIn("the build of slice-001 has not started: there is no register yet. The `start` command makes it, on the user's own machine", said)
        self.assertFalse((self.copy / "building").exists())


class OddPlans(Project):
    def drawn(self):
        return start.drawn(self.read(), self.machine, "main")

    def test_a_criterion_with_no_home_and_no_reason_stops_the_register_and_goes_back_to_the_design(self):
        self.changed("010_design.md", "Home of: A932\n", "Home of: A935\n")
        texts, wrong = self.drawn()
        self.assertIsNone(texts)
        self.assertEqual(len(wrong), 1)
        self.assertIn("A932 has no home in the design, and the design does not say why: a builder cannot be told where its code goes. It goes back to the design stage", wrong[0])

    def test_a_criterion_the_design_gives_no_home_with_its_reason_is_a_row_that_carries_the_reason(self):
        self.changed("010_design.md", "Home of: A932\n", "Home of: A935\n")
        self.changed("010_design.md", "## No home\n", "## No home\n- A932: the key is read by the start-up wiring and nothing of the slice keeps it.\n")
        texts, said = self.drawn()
        self.assertEqual(len(said), 5, said)       # the helper's line among them
        row = register.row(json.loads(texts["register.json"]), "A932")
        self.assertEqual((row["homes"], row["no home"]), ([], "the key is read by the start-up wiring and nothing of the slice keeps it."))
        self.assertIn("| answer A932: ", texts["register.md"])
        self.assertIn("| none: the key is read by the start-up wiring and nothing of the slice keeps it. | not shown: the secret key", texts["register.md"])

    def test_a_criterion_no_state_shows_and_no_line_explains_goes_back_to_the_screens(self):
        self.changed("011_screens.md", "- A932: the secret key", "- A935: the secret key")
        texts, wrong = self.drawn()
        self.assertIsNone(texts)
        self.assertIn("A932 is shown by no state of a screen, and the screens do not say why: it goes back to the screens stage", wrong[0])

    def test_a_slice_with_no_screen_says_so_in_every_row(self):
        (self.folder / "011_screens.md").write_text("No screen: the slice is a command, and nothing is shown.\n", encoding="utf-8", newline="\n")
        found, wrong = start.rows(self.read())
        self.assertEqual(wrong, [])
        self.assertEqual({row["not shown"] for row in found}, {"the slice has no screen"})
        self.assertIn("None: the slice has no screen.", start.exists(self.read(), [])[0])

    def test_a_criterion_with_no_words_is_not_made_a_row_of(self):
        self.changed("004_slice.md", "- **renew-and-pay / 2**: Given her card is refused, when she pays, then she is told the card was refused and can pay with another.", "- **renew-and-pay / 2**:")
        found, wrong = start.rows(self.read())
        self.assertEqual(len(found), 18)
        self.assertEqual(wrong, ["renew-and-pay / 2 has no words: a criterion is written at its own stage, as Given, when, then"])

    def test_a_plan_that_names_no_criterion_has_no_row_to_make_and_none_is_guessed(self):
        (self.folder / "004_slice.md").unlink()
        self.changed("008_answers.md", "Criterion:", "Criteria:")
        found, wrong = start.rows(self.read())
        self.assertEqual(found, [])
        self.assertEqual(len(wrong), 1)
        self.assertIn("the plan of slice-001 names no criterion, so there is no row to make and nothing to build: it goes back to the slice stage", wrong[0])

    def test_a_missing_document_refuses_the_start_in_a_sentence_whichever_it_is(self):
        for name in sorted(path.name for path in self.folder.glob("[0-9]*.md")):       # the slice, the answers, the design, the screens, the stack, each drawing
            with self.subTest(document=name):
                kept = (self.folder / name).read_bytes()
                (self.folder / name).unlink()
                try:
                    code, said = self.go("start")
                    self.assertEqual(code, 1, said)
                    self.assertIn("- NO: ", said)
                    self.assertIn("The build does not start", said)
                    self.assertFalse((self.copy / "building").exists())
                    self.assertFalse((self.owner / "building").exists())
                finally:
                    (self.folder / name).write_bytes(kept)

    def test_a_start_whose_checks_hold_on_a_plan_with_a_homeless_criterion_makes_no_register_and_no_branch(self):
        self.changed("010_design.md", "Home of: A932\n", "Home of: A935\n")
        self.commit("A design with a criterion that has no home")
        self.git("fetch", "-q", self.owner.as_posix(), "main", where=self.copy)
        self.git("merge", "-q", "--ff-only", "FETCH_HEAD", where=self.copy)
        checks = start.CHECKS
        start.CHECKS = tuple((name, (lambda read, machine: ("yes", "held for the test")) if name == "the plan" else check) for name, check in checks)
        self.addCleanup(setattr, start, "CHECKS", checks)
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: the register cannot be made from the plan as it stands:\n  - A932 has no home in the design", said)
        self.assertFalse((self.copy / "building").exists())
        self.assertEqual(self.git("branch", "--format=%(refname:short)", where=self.copy), "main")


class Entries(Project):
    at = "started"

    def test_before_the_start_there_is_no_register_to_write_in(self):
        shutil.rmtree(self.copy / "building")
        code, said = self.go("set", "start", START)
        self.assertEqual(code, 1)
        self.assertIn("the build of slice-001 has not started: there is no register yet. The `start` command makes it", said)

    def test_the_builder_writes_how_the_product_is_started_and_it_is_not_yet_proven(self):
        code, said = self.go("set", "start", "uv", "run", "python", "-m", "playhouse")
        self.assertEqual((code, said), (0, "written: start: `uv run python -m playhouse`: not proven as it stands; the `step0` command proves it. "
                                           "It is in .kd/entries.json too, which the next commit holds\n"))
        code, said = self.go("set", "address", ADDRESS)
        self.assertEqual(code, 0, said)
        kept = self.register()
        self.assertEqual((kept["entries"]["start"]["value"], kept["entries"]["address"]["value"]), (START, ADDRESS))
        self.assertIsNone(kept["entries"]["start"]["proven"])
        self.assertIn("| `start` | the command that starts the product, run from the project's folder | step 0 | step 0 | `uv run python -m playhouse` | no |", self.made("register.md"))
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), "?? .kd/entries.json\n?? .kd/shown-words.json\n?? tests/drive.py\n?? tests/drive_page.py\n?? tests/drive_wire.py")            # the register is in no commit, whatever is written in it: its entries are in one file that will be

    def test_there_is_room_for_the_entries_a_projects_tests_from_outside_need(self):
        for name, value in (("load", "uv run python -m playhouse.load {tickets} {people}"), ("subscriber-link", "/ticket/{code}"), ("office-link", "/office/{code}"),
                            ("webhook", "/payright/events"), ("log", "data/playhouse.log"), ("data", "data/"), ("settings", "PAYRIGHT_ADDRESS, PAYRIGHT_SECRET_KEY")):
            code, said = self.go("set", name, value)
            self.assertEqual(code, 0, said)
        self.assertIn("written: settings: `PAYRIGHT_ADDRESS, PAYRIGHT_SECRET_KEY`: held as written; no script proves it. It is in .kd/entries.json too", said)
        kept = self.register()["entries"]
        self.assertEqual(list(kept), ["start", "address", "load", "subscriber-link", "office-link", "webhook", "log", "data", "settings"])
        self.assertEqual((kept["webhook"]["value"], kept["webhook"]["by"]), ("/payright/events", "the builder"))
        self.assertIn("| `webhook` | said by the builder; this script proves nothing of it | the builder | step 0 | `/payright/events` | no |", self.made("register.md"))

    def test_an_entry_that_is_no_name_or_holds_nothing_is_refused(self):
        for name, value, words in (("Start Command", START, "is not the name of an entry"), ("start", " ", "the entry start is one line, and not empty")):
            code, said = self.go("set", name, value)
            self.assertEqual(code, 1, said)
            self.assertIn(words, said)
        self.assertEqual(self.register()["entries"]["start"]["value"], "")

    def test_an_address_that_is_not_the_products_own_machine_is_refused(self):
        for value, words in (("https://example.com:443", "it names example.com: an answer from anywhere else would say nothing of the product"),
                             ("127.0.0.1:8000", "the address is written whole, with its port, as http://127.0.0.1:8000"),
                             ("http://localhost", "the address is written whole, with its port")):
            code, said = self.go("set", "address", value)
            self.assertEqual(code, 1, said)
            self.assertIn(words, said)
        self.assertEqual(self.register()["entries"]["address"]["value"], "")
        self.assertEqual(self.go("set", "address", "http://localhost:8000")[0], 0)


class KeptUnderDocs(unittest.TestCase):
    def test_a_plan_kept_under_docs_is_built_at_the_repositorys_root(self):
        # Met on 2026-12-14: the register, the helper and step 0 were laid in docs, beside the planning folder.
        top = pathlib.Path(tempfile.mkdtemp(prefix="build-test-")).resolve()
        self.addCleanup(shutil.rmtree, top, True)
        shutil.copytree(PLAN, top / "docs")
        (top / ".git").mkdir()
        read = start.load(str(top / "docs" / "planning" / "slice-001"))
        self.assertEqual((read["project"], read["made"]), (top, top / start.BUILDING / "slice-001"))
        self.assertEqual(start.relative(read, read["folder"]), "docs/planning/slice-001")


class Inside(Project):
    """Inside the project's VM, after the start: a builder has made step 0."""
    at = "step 0"

    def setUp(self):
        super().setUp()
        self.test = self.project / "tests" / "test_trivial.py"
        self.seen = []           # the trivial test as each run of the check found it
        self.machine.told = [("sh check.sh", self.checked), ("uv run python -m unittest", self.checked)]
        now = start.now
        start.now = lambda: AT
        self.addCleanup(setattr, start, "now", now)

    def checked(self, _command):
        self.seen.append(self.test.read_text(encoding="utf-8"))
        return (0, "Ran 1 test\n\nOK") if "assertEqual(1, 1)" in self.seen[-1] else (1, "FAIL: test_it_runs (test_trivial.Trivial.test_it_runs)\nAssertionError: 1 != 2\nFAILED (failures=1)")

    def step0(self, test="tests/test_trivial.py", old="assertEqual(1, 1)", new="assertEqual(1, 2)"):
        return self.go("step0", test, old, new)

    def refused(self, *words, **given):
        code, said = self.step0(**given)
        self.assertEqual(code, 1, said)
        for each in ("- NO: ", "Step 0 is refused: no step is built on it until every proof holds.", *words):
            self.assertIn(each, said)
        self.assertEqual(self.test.read_text(encoding="utf-8"), TRIVIAL)
        self.assertFalse((self.project / "building" / "slice-001" / "test-as-it-was").exists())
        self.assertIsNone(self.register()["step 0"])
        self.assertIsNone(self.register()["entries"]["start"]["proven"])
        self.assertFalse(self.machine.up)
        return said

    def nothing_run(self, *words, **given):
        said = self.refused(*words, "Nothing was run.", **given)
        self.assertEqual(self.machine.asked, [])
        return said


class TheStacksProof(Project):
    """The stack's proof, before the plan's merge (0.1.34): the default branch holds what was there before the plan, the plan's documents are files of
    the user's folder alone, drawn ready, and the VM's copy is at that branch."""

    def setUp(self):
        super().setUp()
        self.git("rm", "-r", "-q", "--cached", "planning")
        self.git("commit", "-q", "-m", "Before the plan")
        self.base = self.git("rev-parse", "HEAD")
        self.git("fetch", "-q", str(self.owner), "main", where=self.copy)
        self.git("reset", "-q", "--hard", "FETCH_HEAD", where=self.copy)

    def proof(self):
        code, said = self.go("start", "--proof")
        self.assertEqual(code, 0, said)
        return said

    def test_without_the_proof_a_plan_not_merged_is_refused_as_before(self):
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: merged: ", said)
        self.assertFalse((self.copy / "building").exists())
        self.untouched_but_the_plan()

    def test_the_proof_lays_the_plan_as_it_stands_here_as_one_commit_in_the_vm_and_makes_the_branch_from_it(self):
        said = self.proof()
        self.assertIn("- yes: the plan: readiness is drawn Ready and no drawing is stale; the plan itself is drawn after the proof", said)
        self.assertIn("- yes: merged: the plan of slice-001 is not merged, and need not be for the stack's proof", said)
        self.assertRegex(said, r"- the plan's documents as they stand here \(\d+ files\), laid in the VM's copy as one commit \([0-9a-f]{7}\) on [0-9a-f]{7}, and found there "
                               r"file for file")
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.copy), "build/slice-001")
        head = self.git("rev-parse", "HEAD", where=self.copy)
        self.assertEqual(self.git("rev-parse", "HEAD^", where=self.copy), self.base, "one commit, on the default branch as it is")
        self.assertEqual(self.git("diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD", where=self.copy).split("\n")[0].split("/")[0], "planning")
        self.assertEqual(self.git("rev-parse", start.LAID, where=self.copy), head)
        kept = self.register()
        self.assertEqual(kept["from"], head)
        self.assertEqual(kept[register.BEFORE_MERGE]["default"], self.base)
        self.assertEqual(kept[register.BEFORE_MERGE]["stack"], start.stack_mark(self.read()))
        self.assertFalse((self.copy / "building" / "slice-001" / "plan-laid.b64").exists(), "the archive is taken away")
        self.untouched_but_the_plan()
        self.machine.enter()
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"), "the plan in the VM is the plan here, file for file")

    def untouched_but_the_plan(self):
        self.assertFalse((self.owner / "building").exists())
        self.assertEqual(self.git("rev-parse", "--abbrev-ref", "HEAD", where=self.owner), "main")
        self.assertEqual(self.git("rev-parse", "HEAD", where=self.owner), self.base)
        self.assertEqual(self.git("status", "--porcelain", where=self.owner), "?? planning/")

    def committed_step_0(self):
        """In the VM: a step 0 committed on the branch, as the gate commits one, and the register saying so."""
        self.machine.enter()
        self.lay({"pyproject.toml": "[project]\nname = \"playhouse\"\n"})
        self.git("add", "--", "pyproject.toml")
        self.git("commit", "-q", "-m", "Step 0: the manifest")
        kept = self.register()
        kept["step 0"] = {"at": AT, "how": "proven", "check": "sh check.sh", "test": "tests/test_trivial.py", "head": kept["from"], "base": kept["from"],
                          "commit": self.git("rev-parse", "HEAD")}
        self.keep(kept)
        self.machine.leave()

    def merged(self):
        """The plan merged here, and the default branch fetched into the VM's copy as the build's `arrive` does."""
        self.commit("The plan of slice 1", "planning")
        self.git("fetch", "-q", str(self.owner), f"+main:{start.MERGED}", where=self.copy)
        return self.git("rev-parse", "HEAD")

    def test_after_the_merge_step_0s_commit_is_put_on_the_plan_as_merged_and_the_register_made_again(self):
        self.proof()
        self.committed_step_0()
        merged = self.merged()
        self.machine.enter()
        code, said = self.go("onto", start.MERGED, "--merged")
        self.assertEqual(code, 0, said)
        self.assertIn(f"- step 0 is on {merged[:7]}, the plan as merged", said)
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("rev-parse", "HEAD^"), merged)
        kept = self.register()
        self.assertEqual((kept["from"], kept["step 0"]["base"], kept["step 0"]["commit"]), (merged, merged, head))
        self.assertNotIn(register.BEFORE_MERGE, kept)
        self.assertEqual(self.go("state"), (0, "step 0 proven\n"))
        self.assertEqual(self.go("onto", start.MERGED, "--merged")[0], 1, "once only: the register no longer waits for the merge")

    def test_where_the_stacks_drawing_changed_since_step_0_is_proven_again_its_commit_kept(self):
        self.proof()
        self.committed_step_0()
        kept = self.register()
        kept[register.BEFORE_MERGE]["stack"] = "1"          # proven on another drawing of the stack
        self.keep(kept)
        merged = self.merged()
        self.machine.enter()
        code, said = self.go("onto", start.MERGED, "--merged")
        self.assertEqual(code, 0, said)
        self.assertIn("the stack's drawing is not the one step 0 was proven on: step 0 is proven again, its commit kept", said)
        kept = self.register()
        self.assertIsNone(kept["step 0"])
        self.assertEqual(kept[register.ZERO_COMMIT], {"base": merged, "commit": self.git("rev-parse", "HEAD")})

    def test_a_stage_changed_during_the_proof_is_laid_again_and_the_branch_moved_to_it_keeping_what_step_0_wrote(self):
        self.proof()
        self.machine.enter()
        self.lay({"pyproject.toml": "[project]\nname = \"playhouse\"\n"})        # step 0's work, in no commit yet
        self.machine.leave()
        self.lay({"planning/slice-001/pages/a-page.txt": "a page the stack read\n"})
        laid, why = start.lay_plan(self.read(), self.machine, self.base, io.StringIO())
        self.assertTrue(laid, why)
        self.machine.enter()
        code, said = self.go("onto", start.LAID)
        self.assertEqual(code, 0, said)
        self.assertEqual(self.git("rev-parse", "HEAD"), laid)
        self.assertTrue((self.copy / "pyproject.toml").is_file(), "what step 0 wrote is kept")
        self.assertTrue((self.copy / "planning" / "slice-001" / "pages" / "a-page.txt").is_file())
        kept = self.register()
        self.assertEqual(kept["from"], laid)
        self.assertIn(register.BEFORE_MERGE, kept, "still before the merge")
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))


class ThePlanMergedAgain(Inside):
    # Met on 2026-12-14: a gap of the stack went back before step 0 was committed, the plan was merged again, and the gate refused its commits.
    def test_the_plans_own_commits_before_step_0_move_where_the_branch_is_made_from(self):
        was = self.register()["from"]
        self.lay({"planning/slice-001/pages/a-page.txt": "a page the stack read\n"})
        self.git("add", "--", "planning/slice-001/pages/a-page.txt")
        self.git("commit", "-q", "-m", "The plan, merged again", "--", "planning/slice-001/pages/a-page.txt")
        code, said = self.go("register")
        self.assertEqual(code, 0, said)
        head = self.git("rev-parse", "HEAD")
        self.assertNotEqual(head, was)
        self.assertEqual(self.register()["from"], head)
        self.assertIn(f"the build's branch is made from {head[:7]} now", said)

    def test_a_commit_of_anything_else_moves_nothing(self):
        was = self.register()["from"]
        self.git("commit", "-q", "-m", "By hand", "--", "check.sh")
        code, said = self.go("register")
        self.assertEqual((code, self.register()["from"]), (0, was), said)
        self.assertNotIn("is made from", said)


class StepZero(Inside):
    def test_the_install_is_held_the_check_passes_and_fails_when_the_test_is_broken_and_the_product_starts_and_answers(self):
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(head, self.git("rev-parse", "main"), "nothing is committed: step 0's commit is the gate's")
        lines = said.splitlines(keepends=True)
        proof = [line for line in lines if line.startswith(("- yes: complexity", "- yes: depth", "- yes: parameters", "- yes: a ", "- yes: an ", "- not proved: "))]
        self.assertEqual(len(proof), 9 + 4, "nine limits proved, and the four kinds or parts of kinds the stack picks that are not, each said")
        said = "".join(line for line in lines if line not in proof)
        self.assertEqual(said, "- yes: the stack's install (`uv sync --frozen`) works, and changes no file the repository holds: it is held to the lockfile\n"
                               "- yes: `sh check.sh` passes\n"
                               "- yes: `sh check.sh` fails when tests/test_trivial.py is broken (FAILED (failures=1)), and the test is put back as it was\n"
                               "- yes: `test-one-covered` run on tests/test_trivial.py writes an lcov naming check.sh with a line run\n"
                               f"- yes: started by `{START}`, the product answers at {ADDRESS}; it is stopped again\n"
                               "Step 0 is proven, and the register says so. Its commit is the gate's to make, after checking it alone in a new folder and looking through it "
                               "for a secret: builder.py gate SLICE \"what step 0 holds, in a line\".\n")
        asked = [each for each in self.machine.asked if not each.startswith("git ")]
        self.assertEqual(asked[:4] + asked[-2:], ["uv sync --frozen", "sh check.sh", "sh check.sh", "uv run python -m unittest", f"begin {START}", "end"])
        self.assertTrue(asked[4].startswith("uv run kd-cover tests/test_trivial.py "), "then `test-one-covered` on the trivial test")
        self.assertEqual(set(asked[5:-2]), {"uv run ruff check", "sh check.sh", "uv run ruff format --check"}, "between them, the rows' commands on the limits' files")
        self.assertEqual(["assertEqual(1, 2)" in text for text in self.seen][:3], [False, True, True])
        self.assertNotIn(True, ["assertEqual(1, 2)" in text for text in self.seen][3:])
        self.assertEqual(self.test.read_text(encoding="utf-8"), TRIVIAL)
        self.assertFalse((self.project / "building" / "slice-001" / "test-as-it-was").exists())
        kept = self.register()
        self.assertEqual(kept["step 0"], {"at": AT, "how": f"`uv sync --frozen` is held to the lockfile; `sh check.sh` passes, and fails when `tests/test_trivial.py` is broken; "
                                                           "9 of the stack's limits each refused a file written to break it, and passed one within it (4 not proved, each said); "
                                                           f"the product starts by `{START}` and answers at {ADDRESS}.",
                                          "check": "sh check.sh", "test": "tests/test_trivial.py", "head": head, "base": "", "commit": "",
                                          # what a step after it proves it again with, where the stack's drawing changes (two real builds, 2026-12-22)
                                          "stack": start.stack_mark(self.read()), "proved with": {"test": ["tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)"]}})
        self.assertTrue(kept["step 0"]["stack"])
        self.assertEqual(kept["entries"]["start"]["proven"], {"at": AT, "how": f"started by it, the product answered at {ADDRESS}"})
        self.assertEqual(kept["entries"]["address"]["proven"], {"at": AT, "how": "the product answered there once started by `start`"})
        self.assertIsNone(kept["entries"]["load"]["proven"])
        self.assertEqual(self.go("state"), (0, "step 0 proven\n"))
        self.assertIn(f"| `address` | the one address it answers at once started, on the machine it runs on | step 0 | step 0 | `http://127.0.0.1:8000` | {AT}: the product answered there once started by `start` |",
                      self.made("register.md"))
        self.assertIn(f"## Step 0\n\nProven {AT}: `uv sync --frozen` is held to the lockfile", self.made("register.md"))
        self.assertIn(" Not committed yet: its commit is the gate's.", self.made("register.md"))
        self.assertIn("- step 0's commit: not made yet: the builder's `gate` command makes it", self.go("next")[1])
        self.machine.leave()
        code, said = self.go("next")
        self.assertEqual(code, 0, said)
        self.assertIn("has started: step 0 proven.", said)
        self.assertIn(f"- start: proven: started by it, the product answered at {ADDRESS}", said)
        self.assertIn("- step 0: `uv sync --frozen` is held to the lockfile", said)

    def test_every_proof_that_can_still_be_made_is_made_and_all_that_failed_are_said_and_kept_together(self):
        # 0.1.34: two real builds met one fault of the stack at a time at step 0, each a pull request of the plan.
        self.machine.told = [("sh check.sh", lambda _command: (1, "E501 line too long")), ("uv run python -m unittest", self.checked)]
        kept = self.register()
        kept["entries"]["test-one-covered"]["value"] = "made-up-runner {file} {out}"
        self.keep(kept)
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: `sh check.sh` fails with nothing broken: E501 line too long", said)
        self.assertIn("- NO: the register's `test-one-covered` ('made-up-runner {file} {out}') is not it", said)
        self.assertRegex(said, r"Step 0 is refused: no step is built on it until every proof holds. \d+ proofs failed, each said above.")
        refused = self.register()[register.REFUSED]["said"]
        self.assertGreaterEqual(len(refused), 2)
        self.assertTrue(refused[0].startswith("`sh check.sh` fails with nothing broken"))
        self.assertIsNone(self.register()["step 0"])

    def test_a_start_command_written_again_is_not_the_one_that_was_proven(self):
        self.assertEqual(self.step0()[0], 0)
        code, said = self.go("set", "start", "uv run python -m playhouse.server")
        self.assertIn("(it was `uv run python -m playhouse`): not proven as it stands", said)
        self.assertIn("`start` was proven as it stood, and is not as it stands now: it is proven again, and step 0 with it", said)
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))
        self.assertIsNone(self.register()["entries"]["start"]["proven"])

    # --- before anything is run: what must be there --------------------------------------------------------------------------
    def test_a_step_0_that_is_not_all_there_is_refused_with_each_thing_it_lacks_and_nothing_is_run(self):
        (self.project / "pyproject.toml").unlink()
        shutil.rmtree(self.project / ".github")
        kept = self.register()
        kept["entries"]["address"]["value"] = ""
        self.keep(kept)
        said = self.nothing_run("- NO: no manifest is at the project's root (package.json, pyproject.toml, requirements.txt, setup.py, ...): step 0 makes it and its lockfile",
                                "- NO: no workflow is there (.github/workflows/): step 0 writes the one that runs the check command on the stack's systems",
                                "- NO: the register does not say how the product is started (address not written): the builder writes them with the `set` command",
                                "- NO: there is no test file 'tests/test_other.py' in the project", test="tests/test_other.py")
        self.assertEqual(said.count("- NO: "), 4)

    def test_a_workflow_that_runs_another_command_or_not_every_system_of_the_stacks_refuses_step_0(self):
        self.lay({".github/workflows/check.yml": WORKFLOW.replace("sh check.sh", "uv run ruff check")})
        self.nothing_run("- NO: no workflow runs `sh check.sh`: the workflow runs the same one command a builder runs, and no list of its own")
        self.lay({".github/workflows/check.yml": WORKFLOW.replace(", macos-latest", "")})
        self.nothing_run("- NO: no workflow names every system the stack does (ubuntu, macos)")
        self.lay({".github/workflows/check.yml": WORKFLOW.replace(", macos-latest", ""), ".github/workflows/more.yaml": WORKFLOW})
        self.assertEqual(self.step0()[0], 0)

    def test_a_test_file_that_is_not_there_or_not_in_the_project_refuses_step_0(self):
        self.nothing_run("there is no test file 'tests/test_other.py' in the project", test="tests/test_other.py")
        (self.top / "elsewhere.py").write_text(TRIVIAL, encoding="utf-8")
        self.nothing_run("there is no test file '../elsewhere.py' in the project", test="../elsewhere.py")
        self.assertEqual((self.top / "elsewhere.py").read_text(encoding="utf-8"), TRIVIAL)

    def test_words_that_name_no_one_place_in_the_test_refuse_step_0(self):
        self.nothing_run('the words to change ("assertEqual(2, 2)") are in tests/test_trivial.py 0 times', old="assertEqual(2, 2)")
        self.nothing_run('the words to change ("1") are in tests/test_trivial.py 2 times', old="1", new="2")
        self.nothing_run("they name one place in the test, and become something else there", new="assertEqual(1, 1)")

    def test_a_stack_that_names_no_check_command_refuses_step_0(self):
        self.changed("012_stack.md", "- check: sh check.sh", "- checks: sh check.sh")
        kept = self.register()
        kept["plan"] = self.read()["plan mark"]
        self.keep(kept)
        self.nothing_run("- NO: the stack names no check command under `## Commands`: that goes back to the stack stage")

    # --- the proofs, each way they refuse -------------------------------------------------------------------------------------
    def test_an_install_that_fails_refuses_step_0(self):
        self.machine.told.insert(0, ("uv sync", (2, "error: Failed to fetch: `https://pypi.org/simple/ruff/`: 403 Forbidden")))
        self.refused("the stack's install (`uv sync --frozen`) fails: error: Failed to fetch", "allowed by the owner: no way round it is found here")
        self.assertEqual(self.machine.asked, ["uv sync --frozen"])

    def test_an_install_that_changes_a_file_the_repository_holds_is_not_held_to_the_lockfile(self):
        self.machine.told.insert(0, ("uv sync", lambda _command: (self.lay({"uv.lock": "version = 2\n"}), (0, "Resolved 3 packages"))[1]))
        self.refused("the stack's install (`uv sync --frozen`) changed 1 files the repository holds (uv.lock): an install held to the lockfile changes none. "
                     "The lockfile is made whole and committed first")
        self.assertEqual(self.machine.asked, ["uv sync --frozen"])

    def test_a_lockfile_in_no_commit_yet_is_held_all_the_same(self):
        # Step 0 is proven before its commit: an install that writes the lockfile again is seen though git does not hold the file yet.
        self.git("rm", "-q", "--cached", "uv.lock")
        self.machine.told.insert(0, ("uv sync", lambda _command: (self.lay({"uv.lock": "version = 2\n"}), (0, "Resolved 3 packages"))[1]))
        self.refused("changed 1 files the repository holds (uv.lock)")

    def test_a_file_already_changed_before_the_install_is_not_laid_at_its_door(self):
        self.lay({"check.sh": "uv run ruff check && uv run ruff format --check && uv run python -m unittest\n"})
        self.assertEqual(self.step0()[0], 0)

    def test_a_check_that_fails_with_nothing_broken_refuses_step_0(self):
        self.machine.told.insert(0, ("sh check.sh", (1, "Found 3 errors.")))
        self.refused("`sh check.sh` fails with nothing broken: Found 3 errors.")

    def test_a_check_that_still_passes_with_the_test_broken_cannot_refuse_and_refuses_step_0(self):
        self.machine.told = [("sh check.sh", (0, "All checks passed!")), ("uv run python -m unittest", self.checked)]
        self.refused("`sh check.sh` still passes with tests/test_trivial.py broken: it does not run the tests, or not that one. The gate cannot refuse yet. The test is put back")

    def test_a_change_that_breaks_the_check_and_not_the_test_refuses_step_0(self):
        self.machine.told = [("sh check.sh", self.checked), ("uv run python -m unittest", (0, "Ran 1 test\n\nOK"))]
        self.refused("`sh check.sh` fails and the stack's own test command (`uv run python -m unittest`) still passes: the change broke something else than what the test asserts")

    def test_something_already_answering_at_the_address_is_not_taken_for_the_product(self):
        self.machine.before = {ADDRESS: (200, "another server")}
        said = self.refused(f"something answers at {ADDRESS} before the product is started: it is stopped first")
        self.assertNotIn(f"begin {START}", self.machine.asked)
        self.assertIn("- yes: `sh check.sh` fails when tests/test_trivial.py is broken", said)

    def test_a_product_that_does_not_answer_refuses_step_0_with_its_last_words(self):
        self.machine.pages, self.machine.last_words = {}, "ModuleNotFoundError: No module named 'playhouse'"
        self.refused(f"started by `{START}`, the product did not answer at {ADDRESS} within 1 seconds. Its last words: ModuleNotFoundError: No module named 'playhouse'",
                     "one of them is put right, with the `set` command")
        self.assertEqual(self.machine.asked[-2:], [f"begin {START}", "end"])

    # --- the test put back -------------------------------------------------------------------------------------------------------
    def test_the_test_is_put_back_even_when_the_run_is_broken_off(self):
        def broken_off(_command):
            if "assertEqual(1, 2)" in self.test.read_text(encoding="utf-8"):
                self.assertTrue((self.project / "building" / "slice-001" / "test-as-it-was").is_file())
                raise KeyboardInterrupt
            return 0, "OK"
        self.machine.told = [("sh check.sh", broken_off)]
        with self.assertRaises(KeyboardInterrupt):
            self.step0()
        self.assertEqual(self.test.read_text(encoding="utf-8"), TRIVIAL)
        self.assertFalse((self.project / "building" / "slice-001" / "test-as-it-was").exists())

    def test_a_test_left_broken_by_a_run_that_was_stopped_dead_is_put_back_at_the_start_of_the_next_command(self):
        original = self.test.read_bytes()
        for arguments in (("set", "log", "data/playhouse.log"), ("step0", "tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)"), ("register",)):
            start.write(start.kept_test(self.read()), "tests/test_trivial.py\n" + base64.b64encode(original).decode("ascii"))       # as a run stopped dead leaves it
            self.test.write_bytes(original.replace(b"assertEqual(1, 1)", b"assertEqual(1, 2)"))
            code, said = self.go(*arguments)
            self.assertEqual(code, 0, said)
            self.assertTrue(said.startswith("- tests/test_trivial.py had been left broken by a proof that was stopped: it is put back as it was\n"), said)
            self.assertEqual(self.test.read_bytes(), original)
            self.assertFalse((self.project / "building" / "slice-001" / "test-as-it-was").exists())
        self.assertNotIn("had been left broken", self.go("set", "log", "data/other.log")[1])


class Loads(Inside):
    LOAD = "uv run python -m playhouse.load {tickets} {people}"

    def setUp(self):
        super().setUp()
        self.lay({"tests/made-up/tickets.csv": "subscriber,email,seat,season,price,link code\nAda Reyes,ada@example.org,B14,2026-06-30,180.00,abcdefgh12345678\n",
                  "tests/made-up/people.csv": "name,link code,may refund\nJo Marsh,zyxwvuts87654321,yes\n"})
        self.go("set", "load", self.LOAD)
        self.loaded = {}
        self.machine.told = [("playhouse.load", self.load)]

    def load(self, command):
        """The made-up product's load: it keeps what the files say, and its page shows the subscriber's name."""
        _uv, _run, _python, _m, _module, tickets, people = start.shlex.split(command)
        self.loaded = {"tickets": pathlib.Path(tickets).read_text(encoding="utf-8"), "people": pathlib.Path(people).read_text(encoding="utf-8")}
        name = self.loaded["tickets"].splitlines()[1].split(",")[0]
        self.machine.pages[ADDRESS + "/ticket/abcdefgh12345678"] = (200, f"<h1>Renew your season ticket</h1><p>{name}</p>")
        return 0, ""

    def prove(self, find="Ada Reyes", at="/ticket/abcdefgh12345678", files=("tickets=tests/made-up/tickets.csv", "people=tests/made-up/people.csv")):
        return self.go("load", find, at, *files)

    def refused(self, *words, **given):
        code, said = self.prove(**given)
        self.assertEqual(code, 1, said)
        for each in ("- NO: ", "The load command is not proven.", *words):
            self.assertIn(each, said)
        self.assertIsNone(self.register()["entries"]["load"]["proven"])
        self.assertFalse(self.machine.up)


class TheLoadCommand(Loads):
    def test_a_value_no_code_could_know_is_loaded_and_found_in_the_product(self):
        code, said = self.prove()
        self.assertEqual(code, 0, said)
        token = start.re.search(r'with "([A-Z][a-z]{2} [A-Z][a-z]{4})" in place of "Ada Reyes"', said).group(1)
        self.assertNotEqual(token, "Ada Reyes")
        self.assertIn(f"{token},ada@example.org,B14", self.loaded["tickets"])
        self.assertIn("Jo Marsh", self.loaded["people"])
        self.assertIn("and the page at /ticket/abcdefgh12345678 showed it", said)
        self.assertIn("The load command is proven, and the register says so.", said)
        self.assertEqual(self.register()["entries"]["load"]["proven"],
                         {"at": AT, "how": f'a made-up file was loaded with "{token}" in place of "Ada Reyes", and the page at /ticket/abcdefgh12345678 showed it'})
        self.assertEqual(self.machine.asked[-2:], [f"begin {START}", "end"])
        # The builder's own made-up files are as they were: the proof loads copies.
        self.assertIn("Ada Reyes", (self.project / "tests/made-up/tickets.csv").read_text(encoding="utf-8"))
        self.machine.leave()
        self.assertIn("- load: proven: a made-up file was loaded", self.go("next")[1])

    def test_a_page_that_shows_a_name_the_code_already_knew_does_not_prove_it(self):
        def load(_command):
            self.machine.pages[ADDRESS + "/ticket/abcdefgh12345678"] = (200, "<p>Ada Reyes</p>")
            return 0, ""
        self.machine.told = [("playhouse.load", load)]
        self.refused('and the page at /ticket/abcdefgh12345678 does not show it (it answered 200): what the command loads is not what the product shows')

    def test_a_load_that_refuses_the_files_or_a_page_that_is_not_there_does_not_prove_it(self):
        self.machine.told = [("playhouse.load", (1, "tickets.csv, line 2: the price is not written as 180.00"))]
        self.refused("the load command (`uv run python -m playhouse.load {tickets} {people}`) refused the made-up files: tickets.csv, line 2")
        self.machine.told = [("playhouse.load", (0, ""))]
        self.refused("does not show it (nothing answered there)")

    def test_what_is_given_wrongly_is_said_before_anything_is_run(self):
        self.refused('"Someone Else" is in none of the files given', find="Someone Else")
        self.refused("a made-up file is given for each `{name}` in it, as NAME=FILE (people has none that is there)", files=("tickets=tests/made-up/tickets.csv",))
        self.refused("the page that shows the value is given as a path", at="ticket/abcdefgh12345678")
        kept = self.register()
        kept["entries"]["load"]["value"] = ""
        self.keep(kept)
        self.refused("the register does not hold load: the builder writes them with the `set` command")
        self.assertEqual(self.machine.asked, [])

    def test_a_file_from_outside_the_project_is_never_loaded(self):
        real = self.top / "the-office-sheet.csv"
        real.write_text("subscriber,email\nA Real Person,real@example.org\n", encoding="utf-8")
        for given in (str(real), "../the-office-sheet.csv"):
            self.refused(f"tickets={given} is not a file inside the project: a load is proven on a made-up file a builder wrote here, never on a file of anyone's from outside",
                         find="A Real Person", files=(f"tickets={given}", "people=tests/made-up/people.csv"))
        self.assertEqual(self.machine.asked, [])
        self.assertEqual(self.loaded, {})

    def test_what_the_product_kept_before_is_set_aside_for_the_proof_and_put_back(self):
        self.go("set", "data", "data/")
        self.lay({"data/renewals.txt": "a renewal recorded by an earlier test\n"})
        seen = []
        self.machine.told = [("playhouse.load", lambda command: (seen.append((self.project / "data").exists()), self.load(command))[1])]
        code, said = self.prove()
        self.assertEqual(code, 0, said)
        self.assertEqual(seen, [False])
        self.assertEqual((self.project / "data" / "renewals.txt").read_text(encoding="utf-8"), "a renewal recorded by an earlier test\n")
        self.assertIn("what the product kept before was set aside and is put back", said)


APP = '''import http.server, pathlib, socketserver, sys
class Pages(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        held = pathlib.Path("data/loaded.txt")
        page = (held.read_text(encoding="utf-8") if held.is_file() else "nothing is loaded").encode("utf-8")
        self.send_response(200); self.send_header("Content-Type", "text/plain; charset=utf-8"); self.end_headers(); self.wfile.write(page)
    def log_message(self, *said): pass
class Quick(http.server.HTTPServer):
    def server_bind(self):
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = "127.0.0.1", self.server_address[1]
Quick(("127.0.0.1", int(sys.argv[1])), Pages).serve_forever()
'''
LOAD = '''import pathlib, sys
text = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
if not text.startswith("subscriber,"):
    sys.exit("refused: " + sys.argv[1] + " line 1")
pathlib.Path("data").mkdir(exist_ok=True); pathlib.Path("data/loaded.txt").write_text(text, encoding="utf-8")
'''


class RunForReal(Project):
    """Step 0 as a builder made it, small and real: the check is a real run of the one trivial test, and the product a real small server."""
    at = "step 0"
    machine_ = Real

    def setUp(self):
        super().setUp()
        self.machine.stands = {INSTALL: f"{PY} -I -c pass", CHECK: f"{PY} -I -m unittest discover -s tests -q", TEST: f"{PY} -I -m unittest discover -s tests -q"}
        self.port = free_port()
        self.address = f"http://127.0.0.1:{self.port}"
        self.serve = f"{PY} -I {SERVER} {self.port}"
        self.assertEqual(self.go("set", "start", self.serve)[0], 0)
        self.assertEqual(self.go("set", "address", self.address)[0], 0)
        self.test = self.project / "tests" / "test_trivial.py"

    def step0(self):
        return self.go("step0", "tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)")

    def refused(self, *words):
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        for each in ("Step 0 is refused", *words):
            self.assertIn(each, said)
        self.assertIsNone(self.register()["step 0"])
        self.assertEqual(self.test.read_text(encoding="utf-8"), TRIVIAL, "the trivial test is as the builder wrote it, whatever was refused")
        self.assertIsNone(self.machine.ask(self.address), "nothing is left running")
        return said

    def test_step_0_is_proven_by_running_it_and_the_product_is_stopped_again(self):
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- yes: `sh check.sh` fails when tests/test_trivial.py is broken (FAILED (failures=1)), and the test is put back as it was", said)
        self.assertIn(f"- yes: started by `{self.serve}`, the product answers at {self.address}; it is stopped again", said)
        self.assertEqual(self.machine.asked[:4], [INSTALL, CHECK, CHECK, TEST])
        self.assertTrue(self.machine.asked[4].startswith("uv run kd-cover tests/test_trivial.py "))
        self.assertEqual(set(self.machine.asked[5:]), {"uv run ruff check", CHECK, "uv run ruff format --check"}, "then the rows' commands, on the files of the limits' proof")
        self.assertEqual(self.test.read_text(encoding="utf-8"), TRIVIAL)
        self.assertIsNone(self.machine.ask(self.address), "the product is stopped once it has answered")
        self.assertEqual(self.go("state"), (0, "step 0 proven\n"))
        self.assertRegex(self.register()["step 0"]["at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")

    def test_refused_where_the_check_runs_no_test(self):
        self.machine.stands[CHECK] = f"{PY} -I -c pass"
        self.refused("`sh check.sh` still passes with tests/test_trivial.py broken")

    def test_refused_where_the_check_fails_on_step_0_as_it_was_made(self):
        self.lay({"tests/test_other.py": TRIVIAL.replace("assertEqual(1, 1)", "assertEqual(1, 3)")})
        self.refused("`sh check.sh` fails with nothing broken: FAILED (failures=1)")

    def test_refused_where_the_start_command_ends_by_itself(self):
        self.go("set", "start", f'{PY} -I -c "print(12345)"')
        began = time.monotonic()
        self.refused(f"the product did not answer at {self.address} within 20 seconds. Its last words: 12345")
        self.assertLess(time.monotonic() - began, 15, "a product that has stopped is not waited for")

    def test_refused_where_the_product_never_answers_and_it_is_stopped(self):
        self.go("set", "start", f'{PY} -I -c "import time; time.sleep(120)"')
        self.machine.wait = 1
        began = time.monotonic()
        self.refused(f"the product did not answer at {self.address} within 1 seconds. Its last words: it printed nothing")
        self.assertLess(time.monotonic() - began, 60)

    def test_refused_where_something_already_answers_at_the_address(self):
        other = subprocess.Popen([sys.executable, "-I", str(_SERVER), str(self.port)], cwd=self.top, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.addCleanup(other.wait)
        self.addCleanup(other.kill)
        until = time.monotonic() + 20
        while self.machine.ask(self.address) is None and time.monotonic() < until:
            time.sleep(0.1)
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn(f"something answers at {self.address} before the product is started", said)
        self.assertEqual(self.machine.asked[:4], [INSTALL, CHECK, CHECK, TEST])
        self.assertFalse([each for each in self.machine.asked if each.startswith("begin")], "the product is not started over another, and nothing is committed or checked after")

    @unittest.skipIf(os.name == "nt", "the load's line is written for the VM's shell, which is a Linux one")
    def test_a_real_load_is_proven_by_finding_in_a_real_product_the_value_put_in_the_made_up_file(self):
        self.lay({"app.py": APP, "load.py": LOAD, "tests/made-up/tickets.csv": "subscriber,email,seat\nAda Reyes,ada@example.org,B12\n", "tests/made-up/wrong.csv": "name,seat\nAda Reyes,B12\n"})
        for name, value in (("start", f"{PY} -I app.py {self.port}"), ("load", f"{PY} -I load.py {{tickets}}"), ("data", "data/")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        code, said = self.go("load", "Ada Reyes", "/ticket/abcdefgh12345678", "tickets=tests/made-up/wrong.csv")
        self.assertEqual(code, 1, said)
        self.assertIn("refused the made-up files: refused: ", said)
        code, said = self.go("load", "Ada Reyes", "/ticket/abcdefgh12345678", "tickets=tests/made-up/tickets.csv")
        self.assertEqual(code, 0, said)
        self.assertRegex(said, r'- yes: a made-up file was loaded with "[A-Z][a-z]{2} [A-Z][a-z]{4}" in place of "Ada Reyes", and the page at /ticket/abcdefgh12345678 showed it')
        self.assertIsNone(self.machine.ask(self.address), "the product is stopped again")
        self.assertIsNotNone(self.register()["entries"]["load"]["proven"])


class TheStacksLimits(Project):
    """Step 0's proof that each limit the stack gives refuses a small file written to break it (`DECISIONS.md`, 110 and 111): the playhouse's stack,
    its tools a made-up lint that holds what it is given, run for real."""
    at = "step 0"
    machine_ = Real
    HELD = "complexity=10 depth=4 params=4 statements=40 file=300 line=100 unused=1 todo=1"

    def setUp(self):
        super().setUp()
        self.machine.stands = {INSTALL: f"{PY} -I -c pass", CHECK: f"{PY} -I -m unittest discover -s tests -q", TEST: f"{PY} -I -m unittest discover -s tests -q",
                               "uv run ruff check": f"{PY} -I {LINT} {self.HELD}"}
        self.port = free_port()
        self.assertEqual(self.go("set", "start", f"{PY} -I {SERVER} {self.port}")[0], 0)
        self.assertEqual(self.go("set", "address", f"http://127.0.0.1:{self.port}")[0], 0)

    def step0(self):
        return self.go("step0", "tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)")

    def stack_says(self, old, new):
        self.changed("012_stack.md", old, new)
        kept = self.register()
        kept["plan"] = self.read()["plan mark"]
        self.keep(kept)

    def left_behind(self):
        return sorted(path.name for path in self.project.rglob(PROOF + "*") if ".git" not in path.parts)

    def test_each_limit_the_stack_gives_refuses_a_file_written_to_break_it_and_the_files_are_taken_away(self):
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        for each in ("- yes: complexity 10 (size limits): ", "- yes: depth 4 (size limits): ", "- yes: parameters 4 (size limits): ", "- yes: a function 40 statements (size limits): ",
                     "- yes: a file 300 (size limits): ", "- yes: a line 100 (size limits): ", "- yes: an unused import (unused code): ", "- yes: a to-do (code in comments and to-dos): ",
                     "- yes: a file the formatter would change (format): ", "refused a file written to break it",
                     "- not proved: type-aware lint: ", "- not proved: code left in a comment (code in comments and to-dos): ",
                     "- not proved: marks that silence a check: ", "- not proved: security reading: "):
            self.assertIn(each, said)
        self.assertNotIn("- NO: ", said)
        limits = self.register()["limits"]
        self.assertEqual((len(limits["proved"]), limits["gaps"]), (9, []))
        self.assertIn("9 of the stack's limits each refused a file written to break it", self.register()["step 0"]["how"])
        self.assertEqual(self.left_behind(), [], "no file written to break a limit is left")
        self.assertFalse((self.project / "building" / "slice-001" / start.LIMIT_FILES).exists())
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all").count(PROOF), 0)

    def test_cognitive_complexity_and_duplication_are_proved_where_the_stack_picks_a_tool_for_them(self):
        self.stack_says("| cognitive complexity | not picked: ruff 0.14.1 has no rule for it, and a tool for it alone is a package this slice takes for nothing else; "
                        "complexity 10 and depth 4 hold the branches | | |", "| cognitive complexity | complexipy | uv run complexipy . | 15 |")
        self.stack_says("| duplication | not picked: one module a part | | |", "| duplication | jscpd | uv run jscpd | no copy of ten lines |")
        self.machine.stands.update({"uv run complexipy .": f"{PY} -I {LINT} cognitive=15", "uv run jscpd": f"{PY} -I {LINT} twins=1"})
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- yes: cognitive complexity 15 (cognitive complexity): `uv run complexipy .` refused a file written to break it", said)
        self.assertIn("- yes: duplication (duplication): `uv run jscpd` refused a file written to break it", said)
        self.machine.stands.update({"uv run complexipy .": f"{PY} -I {LINT} complexity=10", "uv run jscpd": f"{PY} -I {LINT} lines=40"})
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: cognitive complexity 15 (cognitive complexity): nothing refused a file written to break it", said)
        self.assertIn("- NO: duplication (duplication): nothing refused a file written to break it", said)

    def test_duplication_said_as_a_figure_reported_is_no_limit_to_prove(self):
        # The owner's word for 0.1.30, met in their build on 0.1.27: a zero-duplication threshold in the one check command. A figure is no gate.
        self.stack_says("| duplication | not picked: one module a part | | |", "| duplication | jscpd | uv run jscpd | a figure reported, never a threshold in the check |")
        self.machine.stands.update({"uv run jscpd": f"{PY} -I {LINT} lines=40"})
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("duplication: a figure reported, no threshold: nothing is refused for it", said)
        self.assertNotIn("- NO: duplication", said)

    def test_a_rule_that_counts_statements_set_down_for_a_functions_lines_refuses_nothing_and_goes_back_to_the_stack_as_a_gap(self):
        # The paid pass of 2026-12-13: a rule that counts statements was named for "a function 40 lines". The made-up lint counts statements.
        self.stack_says("a function 40 statements", "a function 40 lines")
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: a function 40 lines (size limits): nothing refused a file written to break it", said)
        self.assertIn("a gap of the stack stage", said)
        self.assertIn("Step 0 is refused", said)
        gaps = self.register()["limits"]["gaps"]
        self.assertEqual([(gap["kind"], gap["limit"], gap["stage"]) for gap in gaps], [("size limits", "a function 40 lines", "stack")])
        self.assertIsNone(self.register()["step 0"])
        self.assertFalse([each for each in self.machine.asked if each.startswith("begin")], "the product is not started on a step 0 that is refused")
        self.assertEqual(self.left_behind(), [])
        self.assertIn("a function 40 lines", self.go("next")[1])

    def test_a_limit_whose_named_rule_does_not_refuse_the_file_is_a_gap_though_another_rule_did(self):
        self.machine.stands["uv run ruff check"] = f"{PY} -I {LINT} statements=20"
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("- NO: complexity 10 (size limits): ", said)
        self.assertIn("not by C901", said)

    def test_a_tool_that_refuses_a_file_within_the_limit_too_proves_nothing_and_says_so(self):
        self.machine.stands["uv run ruff check"] = f"{PY} -I {LINT} complexity=0"
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- not proved: complexity 10 (size limits): `uv run ruff check` refused the file within the limit too", said)

    def test_a_language_no_breaking_file_is_known_for_is_said_as_not_proved_and_nothing_is_written(self):
        self.stack_says("Pick: Python", "Pick: Gleam")
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- not proved: no breaking file known for Gleam", said)
        self.assertNotIn("- yes: complexity", said)
        self.assertEqual(self.left_behind(), [])

    def test_the_files_are_taken_away_when_the_run_is_broken_off_and_one_a_run_stopped_dead_left_is_taken_away_by_the_next_command(self):
        def broken_off(_command):
            if self.left_behind():
                raise KeyboardInterrupt
            return 0, ""
        self.machine.told = [("uv run ruff check", broken_off)]
        with self.assertRaises(KeyboardInterrupt):
            self.step0()
        self.assertEqual(self.left_behind(), [])
        self.assertFalse((self.project / "building" / "slice-001" / start.LIMIT_FILES).exists())
        (self.project / f"{PROOF}over.py").write_text("x = 1\n", encoding="utf-8")         # as a run stopped dead leaves it
        start.write(self.project / "building" / "slice-001" / start.LIMIT_FILES, f"{PROOF}over.py\n")
        code, said = self.go("set", "log", "data/playhouse.log")
        self.assertEqual(code, 0, said)
        self.assertIn(f"- {PROOF}over.py had been left by a proof of the stack's limits that was stopped: it is taken away", said)
        self.assertEqual(self.left_behind(), [])


class AFileChangedAndPutBack(unittest.TestCase):
    def test_a_file_changed_twice_within_a_second_is_given_a_later_time_each_time(self):
        # A runtime's compiled copy is kept by the file's time and length: a test broken to the same length, or put back, within
        # the second would be read as the file it was before.
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "test_trivial.py"
            path.write_text("assert 1 == 1\n", encoding="utf-8")
            was = path.stat().st_mtime
            start.moved_on(path)
            first = path.stat().st_mtime
            path.write_text("assert 1 == 2\n", encoding="utf-8")
            start.moved_on(path)
            second = path.stat().st_mtime
        self.assertGreaterEqual(first - was, 1.5)
        self.assertGreaterEqual(second - first, 1.5)


class Words(unittest.TestCase):
    def test_the_command_of_a_line_of_the_stack_is_taken_without_what_is_said_of_it_backticks_first(self):
        for words, command in (("uv sync --frozen", "uv sync --frozen"), ("sh check.sh, which runs every row of the checks and the tests; written with the first build", "sh check.sh"),
                               ("`npm run check -- --max-warnings=0`, written with the first build", "npm run check -- --max-warnings=0"),
                               ("`make check; make lint` (both, in this order)", "make check; make lint"), ("make check; written with the first build", "make check"),
                               ("go test ./... (every package)", "go test ./..."), ("cargo test: the runtime's own", "cargo test"), ("", "")):
            read = {"stacked_": {"sections": {"commands": [f"- check: {words}"]}}}
            self.assertEqual(start.command_of(read, "check"), command)
            self.assertEqual(start.command_of(read, "install"), "")

    def test_what_the_vm_tool_adds_to_an_answer_is_dropped_and_the_answer_is_kept_as_it_was(self):
        self.assertEqual(start.quiet(f"✓ sandbox {VM} — started\n M uv.lock\n\n?? data/\r\n{NOTICE}"), " M uv.lock\n?? data/")
        self.assertEqual(start.quiet(f"  ✓ sandbox {VM} — started  \nmain"), "main")
        for kept in ("✓ sandbox started", f"✓ sandbox {VM} — started, and more", "- yes: ✓", '  "criterion": "Given a box │ with an edge"'):
            self.assertEqual(start.quiet(kept), kept.rstrip())
        text = json.dumps({"rows": [{"criterion": "Given £2 │ and a line\u2028 in it"}]}, indent=2, ensure_ascii=False)
        self.assertEqual(json.loads(start.quiet(f"✓ sandbox {VM} — started\n{text}\n{NOTICE}")), json.loads(text))

    def test_the_time_is_written_the_same_on_every_system(self):
        self.assertRegex(start.now(), r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")


class TheRealMachine(unittest.TestCase):
    """The seam itself, where it can be tried with nothing but this machine: a command run, a file put, and a product started, asked and stopped."""
    def setUp(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="build-machine-")).resolve()
        self.addCleanup(shutil.rmtree, self.top, True)
        self.machine = start.Machine(self.top)
        self.machine.wait = 20
        self.address = f"http://127.0.0.1:{free_port()}"

    def recorded(self, place="outside", name=(0, VM), answer=(0, "")):
        """A machine that keeps what it would run on this machine and what it would give it to read, and runs none of it."""
        ran = []

        class Recorded(start.Machine):
            def here(self, command, timeout=120, shell=False, given=None):
                ran.append((command, given))
                if not shell and command[-1] == "where":
                    return 0, place
                if not shell and command[-1] == "name":
                    return name
                return answer

        return Recorded(self.top), ran

    def test_a_command_is_run_in_the_projects_folder_and_one_that_is_not_there_is_said(self):
        (self.top / "here.txt").write_text("found\n", encoding="utf-8")
        self.assertEqual(self.machine.here([sys.executable, "-I", "-c", "print(open('here.txt').read()); raise SystemExit(3)"]), (3, "found"))
        code, said = self.machine.here(["kd-no-such-tool-anywhere", "--version"])
        self.assertEqual((code, said), (127, "`kd-no-such-tool-anywhere` is not on this machine"))
        self.assertEqual(self.machine.here([sys.executable, "-I", "-c", "import time; time.sleep(30)"], timeout=1), (124, "no answer after 1 seconds"))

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

    def test_a_notice_the_vm_tool_boxes_into_an_answer_and_its_line_for_a_vm_it_had_to_start_are_not_read(self):
        printed = f"✓ sandbox {VM} — started\n  Allowed: yes\n{NOTICE}"
        code, said = self.machine.here([sys.executable, "-I", "-c", f"import sys; sys.stdout.buffer.write({printed!r}.encode('utf-8'))"])
        self.assertEqual((code, said), (0, "  Allowed: yes"))
        answer = json.dumps({"rules": [a_rule("pypi.example:443")]}, indent=2)
        code, said = self.machine.here([sys.executable, "-I", "-c", f"import sys; sys.stderr.buffer.write({NOTICE!r}.encode('utf-8')); sys.stdout.buffer.write({answer!r}.encode('utf-8'))"])
        self.assertEqual((code, json.loads(said)), (0, json.loads(answer)))

    def test_what_is_asked_of_the_vm_goes_through_the_vm_tool_outside_it_and_is_run_where_it_is_inside(self):
        machine, ran = self.recorded()
        machine.vm("uv sync --frozen")
        self.assertEqual(ran[-1], (["sbx", "exec", "-w", self.top.as_posix(), VM, "bash", "-lc", "uv sync --frozen"], None))
        self.assertEqual([command[-1] for command, _given in ran[:-1]], ["where", "name"])
        machine, ran = self.recorded("inside")
        machine.vm("uv sync --frozen")
        self.assertEqual(ran[-1], ("uv sync --frozen", None))
        self.assertNotIn("sbx", str(ran))

    def test_a_vm_whose_name_cannot_be_told_is_asked_nothing(self):
        machine, ran = self.recorded(name=(128, "fatal: not a git repository"))
        self.assertEqual(machine.vm("uv sync --frozen"), (128, "fatal: not a git repository"))
        self.assertEqual(machine.put("building/slice-001/register.json", "{}\n"), (128, "fatal: not a git repository"))
        self.assertNotIn("sbx", str(ran))

    def test_a_file_is_put_into_the_vm_through_the_vm_tool_with_its_text_as_utf_8_on_standard_input(self):
        machine, ran = self.recorded(answer=(0, ""))
        text = '{\n  "criterion": "Given £180.00 │ a “quoted” word, é and 日本"\n}\n'
        self.assertEqual(machine.put("building/slice-001/register.json", text), (0, ""))
        command, given = ran[-1]
        self.assertEqual(command, ["sbx", "exec", "-i", "-w", self.top.as_posix(), VM, "sh", "-c", 'mkdir -p "$(dirname "$1")" && cat > "$1"', "sh", "building/slice-001/register.json"])
        self.assertEqual(given, text.encode("utf-8"))
        self.assertEqual(given.count(b"\r"), 0)
        # What the VM is given to run, run here as the VM would: the folder is made, and the file holds the text byte for byte, also over an older one.
        for again in (given, b"written over\n"):
            done = subprocess.run([SH, *command[7:]], cwd=self.top, input=again, capture_output=True)
            self.assertEqual((done.returncode, done.stdout + done.stderr), (0, b""))
            self.assertEqual((self.top / "building" / "slice-001" / "register.json").read_bytes(), again)

    def test_a_put_the_vm_tool_refuses_says_how_it_ended_and_what_it_said(self):
        machine, _ran = self.recorded(answer=(1, "Error: the sandbox did not start"))
        self.assertEqual(machine.put("building/slice-001/exists.md", "# What exists\n"), (1, "Error: the sandbox did not start"))

    def test_inside_the_vm_a_file_is_put_by_writing_it_where_it_goes(self):
        machine, ran = self.recorded("inside")
        text = "# What exists\n\n- \"Pay £180.00 and renew\"\n"
        self.assertEqual(machine.put("building/slice-001/exists.md", text), (0, ""))
        self.assertEqual((self.top / "building" / "slice-001" / "exists.md").read_bytes(), text.encode("utf-8"))
        self.assertEqual(len(ran), 1)                   # where it is, and nothing of the VM tool
        (self.top / "building" / "slice-001" / "in-the-way").write_text("a file\n", encoding="utf-8")
        code, said = machine.put("building/slice-001/in-the-way/exists.md", text)
        self.assertEqual(code, 1)
        self.assertIn("building/slice-001/in-the-way/exists.md could not be written (", said)

    def test_the_vm_tool_is_asked_by_a_list_of_arguments_and_never_by_a_shells_line(self):
        machine, ran = self.recorded()
        machine.tool("policy", "ls", VM, "--json")
        machine.git("status", "--porcelain")
        machine.inspect()
        machine.tracker()
        machine.put("a file with a space.md", "text; rm -rf $HOME\n")
        machine.vm("echo 'a line for the VM's shell'")
        self.assertTrue(all(isinstance(command, list) for command, _given in ran), ran)
        self.assertEqual(ran[0][0], ["sbx", "policy", "ls", VM, "--json"])

    def test_a_product_is_started_answers_at_its_address_and_is_stopped(self):
        kept = {"entries": {"start": {"value": f"{PY} -I {SERVER} {self.address.rsplit(':', 1)[1]}"}, "address": {"value": self.address}}}
        self.assertIsNone(self.machine.ask(self.address))
        process, wrong = start.started(None, self.machine, kept)
        self.assertIsNone(wrong)
        self.assertEqual(self.machine.ask(self.address)[0], 200)
        self.assertEqual(self.machine.ask(self.address + "/no-such-page")[0], 404)
        self.machine.end(process)
        self.assertIsNotNone(process.poll())
        self.assertIsNone(self.machine.ask(self.address))

    def test_a_product_that_stops_at_once_is_not_waited_for_and_its_last_words_are_said(self):
        kept = {"entries": {"start": {"value": f"{PY} -I -c \"print('no settings: PAYRIGHT_ADDRESS is not set'); raise SystemExit(1)\""}, "address": {"value": self.address}}}
        process, wrong = start.started(None, self.machine, kept)
        self.assertIsNone(process)
        self.assertIn(f"the product did not answer at {self.address} within 20 seconds. Its last words: no settings: PAYRIGHT_ADDRESS is not set", wrong)


class InTheirOwnWords(Project):
    """The checks read what the startup's own scripts say: here those scripts are run, on planning's made-up machine, and their words are what is read."""
    def setUp(self):
        super().setUp()
        self.standin = standin_machine.Machine(self)
        machine, standin = self.machine, self.standin
        said = lambda done: (done.returncode, start.quiet(done.stdout))   # noqa: E731
        machine.inspect = lambda: said(standin.run("machine.sh", "inspect", cwd=self.project))
        machine.tracker = lambda: said(standin.run("tracker.sh", cwd=self.project))
        machine.where = lambda: said(standin.run("machine.sh", "where", cwd=self.project))[1]
        machine.named = lambda: said(standin.run("machine.sh", "name", cwd=self.project))
        self.vm = machine.named()[1]
        machine.rules = [a_rule("gateway.example:3128", scope=f"sandbox:{self.vm}", via="provisioned"), a_rule("pypi.org", "files.pythonhosted.org", scope=f"sandbox:{self.vm}")]

    def by_the_stand_in(self):
        """`sbx policy check` answered by planning's stand-in for the VM tool, in the tool's own words."""
        standin, tool = self.standin, self.machine.tool

        def asked(*arguments, timeout=120, given=None):
            if arguments[:2] != ("policy", "check"):
                return tool(*arguments, timeout=timeout, given=given)
            env = {**os.environ, "STANDIN_STATE": str(standin.state)}
            done = subprocess.run([SH, str(standin.bin / "sbx"), *arguments], cwd=self.project, env=env, capture_output=True, text=True, encoding="utf-8")
            return done.returncode, start.quiet(done.stdout + done.stderr)
        self.machine.tool = asked

    def test_the_machines_own_words_for_a_vm_in_order_are_read_as_yes(self):
        self.standin.vm_tool(vms=[self.vm])
        self.assertEqual(self.machine.where(), "outside")
        self.yes("the VM", f"the VM {self.vm} is there with all 5 on", "(2 of its own rules read)")

    def test_the_machines_own_words_for_a_lock_off_no_vm_and_an_open_web_are_read_as_no(self):
        self.standin.vm_tool(vms=[self.vm], locks_off=["clipboard.textCopy"])
        self.no("the VM", "a lock is off (It cannot put text on your clipboard (clipboard.textCopy))")
        self.standin.vm_tool(vms=["kd-another-1"])
        self.no("the VM", "this project has no VM")
        self.standin.vm_tool(vms=[self.vm])
        self.standin.set("sbx/web_open", "ba76f132-made-up-rule")
        self.no("the VM", "the VM can still read any website")
        (self.standin.bin / "sbx").unlink()
        self.no("the VM", "the VM tool is not installed")

    def test_the_machines_own_words_for_a_vm_tool_that_is_not_signed_in_are_read_as_no(self):
        self.standin.vm_tool(vms=[self.vm], signed_in=False)
        self.no("the VM", "the VM tool is not signed in: `sbx login`")

    def test_the_vm_tools_own_words_for_a_host_it_refuses_are_read_as_no(self):
        self.standin.vm_tool(vms=[self.vm])
        self.by_the_stand_in()
        self.no("the VM", "the VM is refused pypi.org, files.pythonhosted.org, which the stack lists for its install",
                f"sbx policy allow network --sandbox {self.vm} pypi.org,files.pythonhosted.org")
        self.assertIn(f"sbx policy check http --sandbox {self.vm} https://pypi.org/", self.standin.calls())

    def test_inside_a_vm_the_machines_own_words_say_so_and_the_start_is_refused_there(self):
        self.standin.inside_vm()
        self.assertEqual(self.machine.where(), "inside")
        self.no("the VM", "cannot be answered from here")
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: this session is inside a VM", said)

    def test_the_trackers_own_words_are_read(self):
        self.standin.have("gh")
        self.standin.set("gh/lines", "ok\t0\t0")
        self.yes("the tracker", "open pull requests: 0; open issues: 0")
        self.standin.set("gh/lines", "ok\t2\t2\npr\t7\tplan/slice-001\tfalse\tMERGEABLE\t-\tSUCCESS\t0\t0\tPlan: Slice 1\npr\t9\tplan/slice-003\ttrue\tUNKNOWN\t-\t-\t0\t0\tPlan: Slice 3\n"
                                     "issue\t3\tblocking,bug\tMoney taken twice\nissue\t4\t-\tA typo")
        self.no("the tracker", '1 things are open that come before this slice: the issue #3 ("Money taken twice", labelled blocking)')
        self.renamed("slice-002")
        self.no("the tracker", '2 things are open', 'the pull request #7 of an earlier slice ("Plan: Slice 1", branch plan/slice-001)')
        self.standin.set("gh/lines", "ok\t1\t0\npr\t9\tplan/slice-003\ttrue\tUNKNOWN\t-\t-\t0\t0\tPlan: Slice 3")
        self.yes("the tracker", "open pull requests: 1")

    def test_the_trackers_own_words_for_a_tracker_it_did_not_read_are_never_taken_for_nothing_open(self):
        self.no("the tracker", "cannot be answered: the tracker was not read (the code host's tool, `gh`, is not installed)")
        self.standin.have("gh")
        self.standin.set("gh/signed_out", "")
        self.no("the tracker", "cannot be answered: the tracker was not read (`gh` is not signed in")
        (self.standin.state / "gh" / "signed_out").unlink()
        self.standin.set("gh/api_fail", "")
        self.no("the tracker", "the tracker could not be read, so what is open on it is not known")
        (self.standin.state / "gh" / "api_fail").unlink()
        self.standin.set("gh/lines", "ok\t40\t0\npr\t7\tbuild/slice-000\tfalse\tMERGEABLE\t-\tSUCCESS\t0\t0\tBuild: Slice 0")
        self.no("the tracker", "cannot be answered: not every open pull request could be read")

    def test_the_trackers_own_words_for_a_project_with_no_remote_are_read_as_nothing_open(self):
        self.git("remote", "remove", "origin")
        self.yes("the tracker", "this project has no code host")


class TheUsersOwnFolder(Project):
    """Before a start, and never once a build is started: a file in the user's own folder that the repository does not hold stops the start."""

    def stray(self):
        self.lay({"notes/bank-export.csv": "never read\n", ".env": "KEY=never-read\n", "planning/slice-001/scratch.md": "the plan's own check says this\n"}, self.owner)

    def test_a_file_the_repository_does_not_hold_is_named_never_opened_and_stops_the_start(self):
        self.stray()
        os.chmod(self.owner / ".env", 0)                # a file that cannot be opened: it is named all the same. (On Windows this only makes it read-only: the test holds there, and shows less)
        self.addCleanup(os.chmod, self.owner / ".env", 0o600)
        said = self.no("the user's own folder", "2 things are in this folder that the repository does not hold, or holds otherwise (the first: notes/; all: notes/, .env). None was opened.",
                       "the owner is asked what each is before going on", "the start is run again with each named after `--kept`")
        self.assertNotIn("never", said)
        self.assertNotIn("scratch.md", said, "a document of the plan is the plan's own check's")
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("until each of these says yes: merged, the user's own folder.", said)
        self.assertFalse((self.copy / "building").exists())

    def test_the_builds_own_folder_with_its_acts_is_never_counted(self):
        # Met on the owner's build on 0.1.32: `steer.py did` wrote building/<slice>/acts.md before the start, and the start check stopped on it.
        self.lay({"building/slice-001/acts.md": "- 2026-12-21: allowed a site. Why: the stack named it\n", ".kd/journeys.json": "[]\n"}, self.owner)
        said = self.yes("the user's own folder", "this folder holds nothing the repository does not hold")
        self.assertNotIn("building", said)

    def test_what_the_owner_said_stays_is_named_as_the_check_named_it_and_the_register_keeps_the_names(self):
        self.lay({"notes/bank-export.csv": "never read\n", ".env": "KEY=never-read\n"}, self.owner)
        code, said = self.go("start", "--kept", "notes/")
        self.assertEqual(code, 1, said)
        self.assertIn("1 things are in this folder that the repository does not hold, or holds otherwise (the first: .env; all: .env)", said)
        code, said = self.go("start", "--kept", "notes/", ".env", "secrets.txt")
        self.assertIn("secrets.txt is named as kept by the owner, and is no file this folder holds that the repository does not", said)
        code, said = self.go("next", "--kept", "notes/", ".env")
        self.assertIn("- yes: the user's own folder: this folder holds nothing the repository does not hold, but for what the owner was asked of and said stays (notes/, .env), none of it opened. "
                      "Not held by this script: that the owner was in fact asked", said)
        code, said = self.go("start", "--kept", "notes/", ".env")
        self.assertEqual(code, 0, said)
        self.assertEqual(self.register()["kept by the owner"], ["notes/", ".env"])
        self.assertIn("Kept in the owner's own folder at their word, asked before the start, and never opened: notes/, .env.", self.made("register.md"))
        self.machine.enter()
        self.assertEqual(self.go("register")[0], 0)
        self.assertEqual(self.register()["kept by the owner"], ["notes/", ".env"], "kept when the register is made again")

    def test_once_a_build_is_started_it_goes_on_whatever_the_folder_holds(self):
        self.assertEqual(self.go("start")[0], 0)
        self.lay({"notes/bank-export.csv": "never read\n"}, self.owner)
        for command in ("start", "next"):
            code, said = self.go(command)
            self.assertEqual(code, 0, said)
            self.assertNotIn("the user's own folder", said)

    def test_a_folder_git_cannot_read_cannot_be_answered_and_inside_a_vm_it_is_not_asked(self):
        self.machine.project = self.top / "nowhere"
        (self.top / "nowhere").mkdir()
        given, said = start.check_folder({**start.load(self.owner / "planning" / self.name), "project": self.top / "nowhere"}, self.machine)
        self.assertEqual(given, "no")
        self.assertIn("cannot be answered: git could not say what this folder holds", said)


class WhoCommits(Project):
    def test_the_vms_copy_is_given_the_name_and_address_this_folders_git_commits_as(self):
        for name in ("user.name", "user.email"):
            self.git("config", "--unset", name, where=self.copy)
        code, said = self.go("start")
        self.assertEqual(code, 0, said)
        self.assertEqual((self.git("config", "--local", "user.name", where=self.copy), self.git("config", "--local", "user.email", where=self.copy)), ("Someone", "someone@example.org"))
        self.assertNotIn("someone@example.org", said, "the address is set, and not said")
        self.assertEqual(self.register()["from"], self.git("rev-parse", "main", where=self.owner))

    def test_a_folder_whose_git_has_no_address_to_commit_as_refuses_the_start_before_anything_is_made(self):
        self.git("config", "--unset", "user.email")
        (self.top / "no-settings-of-gits").write_text("", encoding="utf-8")         # an empty file in the place of the user's own settings: the same on every system
        self.machine.environ = {**self.machine.environ, "GIT_CONFIG_GLOBAL": str(self.top / "no-settings-of-gits"), "GIT_CONFIG_NOSYSTEM": "1"}
        code, said = self.go("start")
        self.assertEqual(code, 1, said)
        self.assertIn("- REFUSED: this folder's git has no address to commit as", said)
        self.assertIn("the owner sets them here (git config user.name, git config user.email), and the start is run again", said)
        self.nothing_made()


class StepZerosRuns(Inside):
    """What step 0's proofs are handed, and what a builder is told of the entries. Step 0's commit is the gate's: see the builder's tests."""

    def setUp(self):
        super().setUp()
        self.machine.told = [("sh check.sh", self.checked), ("uv run python -m unittest", self.checked)]

    def checked(self, _command):
        return (0, "OK") if "assertEqual(1, 1)" in self.test.read_text(encoding="utf-8") else (1, "FAILED (failures=1)")

    def test_step_0_proven_again_commits_nothing_and_keeps_the_word_of_the_commit_it_has(self):
        self.lay({"playhouse/__init__.py": "NAME = 'Playhouse'\n"})
        head = self.git("rev-parse", "HEAD")
        self.assertEqual(self.step0()[0], 0)
        self.assertEqual((self.git("rev-parse", "HEAD"), self.git("status", "--porcelain").splitlines()[-1]), (head, "?? playhouse/"), "nothing is committed, and nothing staged")
        kept = self.register()
        kept["step 0"].update(base="a" * 40, commit="b" * 40)          # as the gate records its commit
        self.keep(kept)
        code, said = self.step0()
        self.assertEqual((code, said.splitlines()[-1]), (0, "Step 0 is proven, and the register says so."))
        self.assertEqual((self.register()["step 0"]["base"], self.register()["step 0"]["commit"]), ("a" * 40, "b" * 40))
        self.assertEqual(self.go("set", "start", START + " --port 8000")[0], 0)         # the product comes to start another way: step 0 is to be proven again
        kept = self.register()
        self.assertEqual((kept["step 0"], kept["step 0 commit"]), (None, {"base": "a" * 40, "commit": "b" * 40}))
        self.assertEqual(self.go("register")[0], 0)
        self.assertEqual(self.register()["step 0 commit"]["commit"], "b" * 40, "kept when the register is made again")
        self.assertEqual(self.step0()[0], 0)
        kept = self.register()
        self.assertEqual((kept["step 0"]["commit"], "step 0 commit" in kept), ("b" * 40, False), "its commit stands")

    def test_a_builder_is_told_where_a_test_from_outside_reads_how_the_product_is_started(self):
        self.assertIn("- `.kd/entries.json`: the entries alone, as each commit holds them, drawn by the script at every `set`: a test that reaches the product from outside reads "
                      "`start` and `address` there", self.made("handover.md"))

    def test_every_run_of_step_0_is_handed_where_the_register_is(self):
        seen = []
        self.machine.told = [("sh check.sh", lambda command: (seen.append(self.machine.environ.get("KD_REGISTER")), self.checked(command))[1]), ("uv run python -m unittest", self.checked)]
        self.assertEqual(self.step0()[0], 0)
        self.assertEqual(set(seen), {str(self.copy / "building" / "slice-001" / "register.json")})


class EntriesMended(Inside):
    def test_a_value_is_kept_as_written_its_ends_too_and_a_command_is_not(self):
        code, said = self.go("set", "asserted", "^FAIL: ")
        self.assertEqual((code, said.splitlines()[0]), (0, "written: asserted: `^FAIL: `: not proven as it stands; the builder's `prove` command proves it. It is in .kd/entries.json too, "
                                                           "which the next commit holds"))
        self.assertEqual(self.register()["entries"]["asserted"]["value"], "^FAIL: ")
        self.assertIn("| `^FAIL: ` |", self.made("register.md"))
        self.assertEqual(json.loads((self.project / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]["asserted"], {"value": "^FAIL: "})
        self.assertEqual(self.go("set", "load", " uv run python -m playhouse.load {tickets} ")[0], 0)
        self.assertEqual(self.register()["entries"]["load"]["value"], "uv run python -m playhouse.load {tickets}")

    def test_an_entry_is_taken_out_again(self):
        for name, value in (("webhook", "/payright/events"), ("load", "uv run python -m playhouse.load {tickets}")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        self.assertEqual(self.go("unset", "webhook"), (0, "taken out: webhook (it was `/payright/events`)\n"))
        self.assertNotIn("webhook", self.register()["entries"])
        self.assertEqual(self.go("unset", "load")[0], 0)
        self.assertEqual((self.register()["entries"]["load"]["value"], self.register()["entries"]["load"]["holds"][:11]), ("", "the command"))
        self.assertEqual(set(json.loads((self.project / ".kd" / "entries.json").read_text(encoding="utf-8"))["entries"]), {"start", "address", "test-one-covered"})
        code, said = self.go("unset", "webhook")
        self.assertEqual((code, said), (1, "the register has no entry `webhook` written: the entries written are start, address, test-one-covered\n"))

    def test_taking_out_how_the_product_is_started_leaves_step_0_to_be_proven_again(self):
        self.machine.told = [("sh check.sh", lambda command: (0, "OK") if "assertEqual(1, 1)" in self.test.read_text(encoding="utf-8") else (1, "FAILED (failures=1)")),
                             ("uv run python -m unittest", (1, "FAILED (failures=1)"))]
        self.assertEqual(self.go("step0", "tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)")[0], 0)
        code, said = self.go("unset", "address")
        self.assertEqual(code, 0, said)
        self.assertIn("`address` was proven as it stood, and is not as it stands now: it is proven again, and step 0 with it", said)
        self.assertEqual(self.go("state"), (0, "started, step 0 not proven\n"))

    def test_an_entry_is_tied_to_the_step_it_was_written_in(self):
        self.assertEqual(self.register()["entries"]["start"]["step"], "0")
        kept = self.register()
        kept["steps"] = {"1": {"rows": ["A931"], "base": "", "opened": AT, "commit": "abc"}, "2": {"rows": ["A932"], "base": "", "opened": AT, "commit": ""}}
        self.keep(kept)
        self.assertEqual(self.go("set", "log", "output")[0], 0)
        kept = self.register()
        self.assertEqual(kept["entries"]["log"]["step"], "2", "the open step")
        kept["steps"]["2"]["commit"] = "def"
        self.keep(kept)
        self.assertEqual(self.go("set", "data", "data/")[0], 0)
        self.assertEqual(self.go("set", "log", "output")[0], 0)
        kept = self.register()
        self.assertEqual((kept["entries"]["data"]["step"], kept["entries"]["log"]["step"]), ("3", "2"), "the next step's commit will hold it; a value written again the same is not moved")
        self.assertIn("| `data` | said by the builder; this script proves nothing of it | the builder | step 3 | `data/` | no |", self.made("register.md"))

    def test_inside_the_vm_next_says_what_a_started_build_still_lacks_and_which_entries_are_not_proven(self):
        for name, value in (("load", "uv run python -m playhouse.load {tickets}"), ("asserted", "^FAIL: "), ("webhook", "/payright/events")):
            self.assertEqual(self.go("set", name, value)[0], 0)
        code, said = self.go("next")
        self.assertEqual(code, 0, said)
        self.assertIn("has started: started, step 0 not proven.", said)
        self.assertIn("- load: written (`uv run python -m playhouse.load {tickets}`), and not proven as it stands: the `load` command proves it; a step's gate refuses while it is so", said)
        self.assertIn("- asserted: written (`^FAIL: `), and not proven as it stands: the builder's `prove` command proves it", said)
        self.assertIn("- webhook: written (`/payright/events`), held as written: no script proves it", said)


class TheLoadOfAProductThatChecksItsColumns(Loads):
    """The playhouse's own case: no page shows a loaded value of free words, and the load refuses a price or a code that is not written as one."""

    def load(self, command):
        _uv, _run, _python, _m, _module, tickets, people = start.shlex.split(command)
        _name, _email, _seat, _season, price, code = pathlib.Path(tickets).read_text(encoding="utf-8").splitlines()[1].split(",")
        if not start.re.fullmatch(r"\d+\.\d\d", price) or not start.re.fullmatch(r"[a-z0-9]{16}", code):
            return 1, f"refused: {tickets} line 2"
        self.loaded = {"price": price, "code": code}
        self.machine.pages[ADDRESS + f"/ticket/{code}"] = (200, f"<h1>Renew your season ticket</h1><button>Pay £{price} and renew</button><p>Your link ends {code}</p>")
        return 0, ""

    def test_an_amount_is_made_up_as_an_amount_and_found_on_the_page(self):
        code, said = self.prove(find="180.00")
        self.assertEqual(code, 0, said)
        self.assertRegex(self.loaded["price"], r"^\d{3}\.\d\d$")
        self.assertNotEqual(self.loaded["price"], "180.00")
        self.assertIn(f'- yes: a made-up file was loaded with "{self.loaded["price"]}" in place of "180.00", and the page at /ticket/abcdefgh12345678 showed it', said)

    def test_a_code_that_is_in_the_pages_path_is_made_up_there_too(self):
        code, said = self.prove(find="abcdefgh12345678")
        self.assertEqual(code, 0, said)
        self.assertRegex(self.loaded["code"], r"^[a-z]{8}\d{8}$")
        self.assertIn(f'in place of "abcdefgh12345678", and the page at /ticket/{self.loaded["code"]} showed it', said)

    def test_a_day_is_no_day_once_made_up_and_the_refusal_says_what_to_give_instead(self):
        self.machine.told = [("playhouse.load", (1, "refused: tickets.csv line 2"))]
        self.refused("refused the made-up files: refused: tickets.csv line 2", "each letter another letter, each figure another figure", "as a day that is no day any more",
                     "another value is given to find: free words, a number, an amount or a code", find="2026-06-30")

    def test_a_value_the_page_does_not_show_is_not_proven_and_it_says_to_give_one_it_does(self):
        self.refused("does not show it", "or a value that page does show is given to find (an amount, a seat, a name)", find="ada@example.org")

    def test_a_made_up_value_keeps_its_form_differs_everywhere_and_is_the_same_each_time(self):
        for find in ("Ada Reyes", "180.00", "abcdefgh12345678", "B14"):
            made = start.made_up(find)
            self.assertEqual(made, start.made_up(find))
            self.assertNotEqual(made, start.made_up(find, 1))
            self.assertEqual(len(made), len(find))
            for was, now in zip(find, made):
                self.assertEqual((was.isdigit(), was.isupper(), was.islower()), (now.isdigit(), now.isupper(), now.islower()))
                self.assertEqual(was == now, not was.isalnum())
        self.refused("it holds no letter and no figure", find=",")


if __name__ == "__main__":
    unittest.main()


class CoveredAtStepZero(Inside):
    """Step 0 holds `test-one-covered`, proven on the trivial test, so that the audit's map of which test runs which line is there from the first step. Met
    on 2026-12-16: nothing set it, and a build restarted from step 0 would have had its audit fall back for every change."""

    def test_step_0_is_refused_until_it_is_written_and_says_exactly_what_to_write(self):
        self.assertEqual(self.go("unset", "test-one-covered")[0], 0)
        said = self.nothing_run("the register has no `test-one-covered`: it is the stack's own command for one test file with line coverage written as an lcov "
                                "file, with {file} where the test file goes and {out} where the folder for its lcov goes, written with `start.py set SLICE "
                                "test-one-covered \"...\"`", "--coverage.thresholds.lines=0", "The stack's own coverage settings must not fail the run",
                                "it is written `none: WHY`")
        self.assertIn("--coverage.reportsDirectory={out}", said)

    def test_a_run_that_fails_writes_no_lcov_or_names_no_file_of_the_product_is_refused(self):
        self.machine.told.insert(0, ("uv run kd-cover", (1, "ERROR: Coverage for lines (12%) does not meet global threshold (80%)")))
        self.refused("`test-one-covered`, run on tests/test_trivial.py (`uv run kd-cover tests/test_trivial.py ", "does not meet global threshold",
                     "the stack's own coverage settings must not fail the run, so a threshold is turned off in this command")
        self.machine.told[0] = ("uv run kd-cover", (0, "1 passed"))
        self.refused("passes and writes no lcov file under {out}")

        def tests_only(command):
            out = pathlib.Path(shlex.split(command)[-1])
            out.mkdir(parents=True, exist_ok=True)
            (out / "lcov.info").write_text(f"SF:{self.project.resolve().as_posix()}/tests/test_trivial.py\nDA:1,1\nend_of_record\nSF:/elsewhere/x.ts\nDA:1,1\n"
                                           f"end_of_record\nSF:check.sh\nDA:1,0\nend_of_record\n", encoding="utf-8")
            return 0, "1 passed"
        self.machine.told[0] = ("uv run kd-cover", tests_only)
        self.refused("writes an lcov that names no file of the product with a line run: the trivial test is made to run some of the product's code")
        self.assertIsNone(self.register()["entries"]["test-one-covered"]["proven"])

    def test_proven_it_is_said_and_the_register_says_so(self):
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- yes: `test-one-covered` run on tests/test_trivial.py writes an lcov naming check.sh with a line run", said)
        entry = self.register()["entries"]["test-one-covered"]
        self.assertEqual(entry["proven"]["how"], "run on tests/test_trivial.py, it passed and its lcov named check.sh of the product with a line run")
        self.assertIn("map of which test file runs which line", entry["holds"])
        self.assertTrue(any(each.startswith("uv run kd-cover tests/test_trivial.py ") for each in self.machine.asked))

    def test_a_stack_with_no_coverage_tool_says_why_and_step_0_holds(self):
        code, said = self.go("set", "test-one-covered", "none:  ")
        self.assertEqual(code, 1, said)
        self.assertIn("says why the stack has no coverage tool", said)
        self.assertEqual(self.go("set", "test-one-covered", "none: the stack's runner has no line coverage")[0], 0)
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- `test-one-covered`: none (the stack's runner has no line coverage): the audit makes no map", said)
        self.assertFalse(any("kd-cover" in each for each in self.machine.asked))
        builder = start._load("builder", HERE / "builder.py")
        builder.start = start
        self.assertEqual(builder.covered_entry(self.read(), self.register()),
                         ("", "the stack has no coverage tool, as the register's `test-one-covered` says (the stack's runner has no line coverage)"))

    def test_a_build_whose_step_0_was_committed_before_it_was_asked_is_not_asked_again(self):
        self.assertEqual(self.go("unset", "test-one-covered")[0], 0)
        kept = self.register()
        kept[start.ZERO_COMMIT] = {"base": "a" * 40, "commit": "b" * 40}
        self.keep(kept)
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        self.assertIn("- `test-one-covered` is not asked: step 0 was committed before it was", said)
        self.assertEqual(self.register()["step 0"]["commit"], "b" * 40)


class LastWords(unittest.TestCase):
    """Met on a real build, 2026-12-17: the audit's reason for one change at a time read only a runner's rule of dashes."""

    def test_colours_and_a_rule_of_dashes_are_passed_over_and_the_error_given(self):
        said = ("\x1b[31m FAIL \x1b[39m tests/a2.test.ts > the way in\n"
                "Error: browserType.launch: Executable doesn't exist at /root/.cache/ms-playwright\n"
                "\x1b[31m\u23af\u23af\u23af\u23af\u23af\u23af\u23af\u23af\x1b[39m\n")
        self.assertEqual(start.last(said), "Error: browserType.launch: Executable doesn't exist at /root/.cache/ms-playwright")

    def test_the_last_line_that_failed_is_given_before_the_last_line(self):
        said = "Error: connect ECONNREFUSED 127.0.0.1:5432\n  at a test\nTest Files  1 failed (20)\n Tests  3 passed"
        self.assertEqual(start.last(said), "Test Files  1 failed (20) ... Tests  3 passed")

    def test_plain_words_are_as_before(self):
        self.assertEqual(start.last("one\ntwo\n"), "two")
        self.assertEqual(start.last("\n \n"), "it said nothing")
        self.assertEqual(start.last("\u23af\u23af\u23af"), "it said nothing")



# --- the running product's picks, made up over the playhouse's stack (the owner's method of 2026-12-17) ----------------------------------------

def a_pick(name, for_, kind, pick):
    return {"name": name, "letter": "P", "title": f"{pick} for {for_}", "line": 0, "fields": {"For": [for_], "Kind": [kind], "Pick": [pick]}}


PICKS = {"integration": a_pick("P7", "integration", "built-in", "urllib.request"), "parser": a_pick("P8", "parser", "built-in", "html.parser"),
         "journeys": a_pick("P9", "journeys", "package", "pytest-playwright")}
JOURNEY_ONE = "uv run pytest {file} --output {out}"
JOURNEYS_COMMAND, BROWSER = "uv run pytest tests/journeys", "uv run playwright install --with-deps chromium"
ANSWERS = ('"""kd-holds: none: step 0\'s trivial integration test."""\nimport subprocess\nimport sys\nimport unittest\nimport urllib.request\n'
           'from html.parser import HTMLParser\n\nSTART = [sys.executable, "playhouse/__main__.py"]\n\n\nclass Answers(unittest.TestCase):\n'
           '    def test_it_answers(self):\n        self.assertEqual("The playhouse", "The playhouse")\n')
JOURNEY = ('"""The trivial journey."""\n\n\ndef test_it_answers(page):\n    page.context.tracing.group("step 0: it answers")\n'
           '    assert page.get_by_role("heading").inner_text() == "The playhouse"\n')
FRAME = b"\xff\xd8\xff\xe0 a frame"


def made_up_trace(path, title="step 0: it answers", frame=True):
    """A trace of the journey tool's form, made up: a context, one group of the given title, and a frame before its end."""
    events = [{"type": "context-options", "monotonicTime": 1000}, {"type": "before", "callId": "g", "startTime": 1100, "method": "tracingGroup",
                                                                   "params": {"name": title}},
              *([{"type": "screencast-frame", "sha1": "f.jpeg", "timestamp": 2500}] if frame else []), {"type": "after", "callId": "g", "endTime": 3000}]
    import zipfile
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("trace.trace", "\n".join(json.dumps(each) for each in events))
        archive.writestr("resources/f.jpeg", FRAME)


class Running(Inside):
    """Step 0 where the stack picks an integration client, a parser and the journeys: made-up picks laid over the playhouse's stack as read."""

    def setUp(self):
        super().setUp()
        self.picked(*PICKS)
        self.lay({"playhouse/__init__.py": "", "playhouse/__main__.py": "print('the playhouse')\n", "tests/test_answers.py": ANSWERS,
                  "tests/journeys/test_it_answers.py": JOURNEY})
        for name, value in (("test-one", "uv run python -m unittest {file}"), (start.JOURNEY_ONE, JOURNEY_ONE), (start.JOURNEYS_AT, "tests/journeys")):
            assert self.go("set", name, value)[0] == 0
        self.answers, self.journey = self.project / "tests" / "test_answers.py", self.project / "tests" / "journeys" / "test_it_answers.py"
        self.trace = {"title": "step 0: it answers", "frame": True, "video": True}
        self.machine.told[:0] = [("uv run python -m unittest tests/test_answers.py", self.integration), ("uv run pytest tests/journeys/", self.journeyed),
                                 (BROWSER, (0, "chromium downloaded")), ("du -sm", (0, "312\t/root/.cache/ms-playwright\n"))]

    def picked(self, *names, commands=True):
        loaded = start.load

        def load(folder):
            read = loaded(folder)
            stacked = read["stacked_"]
            sections = {**stacked["sections"], "commands": [*stacked["sections"].get("commands", []),
                                                            *([f"- journeys: {JOURNEYS_COMMAND}", f"- browser: {BROWSER}"] if commands and "journeys" in names else [])]}
            read["stacked_"] = {**stacked, "blocks": [*stacked["blocks"], *(PICKS[name] for name in names)], "sections": sections}
            return read
        start.load = load
        self.addCleanup(setattr, start, "load", loaded)

    def integration(self, _command):
        return (0, "OK") if "The playhouse\", \"The playhouse\"" in self.answers.read_text(encoding="utf-8") else (1, "FAIL: test_it_answers\nAssertionError")

    def journeyed(self, command):
        if "inner_text() == \"The playhouse\"" not in self.journey.read_text(encoding="utf-8"):
            return 1, "FAILED tests/journeys/test_it_answers.py::test_it_answers - AssertionError"
        out = pathlib.Path(shlex.split(command)[-1]) / "test-it-answers-chromium"
        out.mkdir(parents=True, exist_ok=True)
        if self.trace["video"]:
            (out / "video.webm").write_bytes(b"\x1aE\xdf\xa3 a video")
        made_up_trace(out / "trace.zip", self.trace["title"], self.trace["frame"])
        return 0, "1 passed"

    def step0(self, test="tests/test_trivial.py", old="assertEqual(1, 1)", new="assertEqual(1, 2)", more=True):
        words = ["--integration", "tests/test_answers.py", '"The playhouse", "The playhouse"', '"The playhouse", "A theatre"',
                 "--journey", "tests/journeys/test_it_answers.py", '== "The playhouse"', '== "A theatre"'] if more else []
        return self.go("step0", test, old, new, *words)

    def test_each_trivial_test_proven_the_browser_kept_and_step_0_says_so(self):
        code, said = self.step0()
        self.assertEqual(code, 0, said)
        for each in ("- yes: the journey tool's browser is installed by `uv run playwright install --with-deps chromium` (",
                     "312 MB in its cache)", "- yes: tests/test_trivial.py is read as a unit test: it imports the code and starts nothing",
                     "- yes: tests/test_answers.py goes through the product (it starts playhouse/__main__.py, the file the register's `start` runs) with "
                     "urllib.request and html.parser; run alone by `test-one` it passes, and fails with",
                     "- yes: tests/journeys/test_it_answers.py runs alone by `journey-one`, writes a video and a trace, its step `step 0: it answers` is read "
                     "with a frame (at 2 s)", "`uv run python -m unittest` passes beside it"):
            self.assertIn(each, said)
        kept = self.register()
        self.assertEqual(kept["browser"]["megabytes"], 312)
        self.assertEqual(kept["browser"]["command"], BROWSER)
        self.assertTrue(kept["entries"]["journey-one"]["proven"])
        self.assertTrue(kept["entries"]["journeys-at"]["proven"])
        self.assertEqual((kept["step 0"]["integration"], kept["step 0"]["journey"]), ("tests/test_answers.py", "tests/journeys/test_it_answers.py"))
        self.assertIn("the trivial integration test `tests/test_answers.py` goes through the product with urllib.request", kept["step 0"]["how"])
        self.assertEqual(self.answers.read_text(encoding="utf-8"), ANSWERS)
        self.assertEqual(self.journey.read_text(encoding="utf-8"), JOURNEY)
        self.assertIn(BROWSER, self.machine.asked)

    def test_what_is_lacking_is_said_before_anything_is_run(self):
        self.assertEqual(self.go("unset", "journey-one")[0], 0)
        said = self.nothing_run("no trivial integration test is named: `start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2`, TEST2 a test that "
                                "makes the product whole with urllib.request", "with html.parser",
                                "the register's `journey-one` is not written with {file} and {out}", "no trivial journey is named", more=False)
        self.assertIn("one step named `step 0: it answers`", said)
        self.assertEqual(self.go("step0", "tests/test_trivial.py", "assertEqual(1, 1)", "assertEqual(1, 2)", "--integration", "tests/test_answers.py")[0], 2,
                         "an option is followed by its three words")

    def test_a_browser_the_system_cannot_install_names_the_cause_and_the_stage_whose_it_is(self):
        self.machine.told.insert(0, (BROWSER, (100, "E: Package 'ttf-unifont' has no installation candidate\nFailed to install browsers")))
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("ended 100", said)
        self.assertIn("the system's package manager does not have the packages this version of the journey tool asks for, so the version does not "
                      "support the VM's system. That goes back to the stack stage", said)
        self.machine.told[0] = (BROWSER, (1, "Error: getaddrinfo ENOTFOUND cdn.playwright.dev"))
        self.assertIn("a host it is refused is allowed by the owner", self.step0()[1])

    def test_next_says_what_step_0_still_lacks_of_them_and_a_stop_for_the_owner(self):
        code, said = self.go("next")
        self.assertIn("- no trivial integration test is named: `start.py step0 SLICE TEST OLD NEW --integration TEST2 OLD2 NEW2`", said)
        self.trace["title"] = "it answers"
        self.step0()
        self.assertIn("- step 0 stops for the owner: the trace of tests/journeys/test_it_answers.py holds no step named", self.go("next")[1])

    def test_a_trivial_unit_test_that_starts_the_product_is_refused(self):
        self.lay({"tests/test_trivial.py": TRIVIAL + "\nSTART = 'playhouse/__main__.py'\n"})
        self.test.write_text(TRIVIAL + "\nSTART = 'playhouse/__main__.py'\n", encoding="utf-8")
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("the trivial unit test, tests/test_trivial.py, is read as an integration test (it starts playhouse/__main__.py", said)

    def test_an_integration_test_the_scripts_read_as_a_unit_test_stops_for_the_owner_to_hear(self):
        self.answers.write_text(ANSWERS.replace('START = [sys.executable, "playhouse/__main__.py"]', "START = []"), encoding="utf-8")
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("the build's scripts read tests/test_answers.py as a unit test", said)
        self.assertIn("the build stops here for the owner, and nothing is guessed", said)

    def test_the_client_and_the_parser_are_named_by_the_test_or_a_helper_it_uses(self):
        self.answers.write_text(ANSWERS.replace("from html.parser import HTMLParser\n", ""), encoding="utf-8")
        code, said = self.step0()
        self.assertIn("neither tests/test_answers.py nor a helper it uses names the stack's parser (html.parser)", said)
        self.lay({"tests/support.py": "from html.parser import HTMLParser\n\nPARSER = HTMLParser\n"})
        self.answers.write_text(ANSWERS.replace("from html.parser import HTMLParser\n", "from tests.support import PARSER\n"), encoding="utf-8")
        self.assertEqual(self.step0()[0], 0)

    def test_a_trace_the_scripts_cannot_read_stops_for_the_owner(self):
        self.trace["title"] = "it answers"
        code, said = self.step0()
        self.assertEqual(code, 1, said)
        self.assertIn("- STOPS FOR THE OWNER: the trace of tests/journeys/test_it_answers.py holds no step named `step 0: ...` (1 steps read, the first: it answers)", said)
        self.assertIn("nothing is guessed", self.register()["for the owner"]["why"])
        self.trace.update(title="step 0: it answers", frame=False)
        self.assertIn("and no picture of the page: this version", self.step0()[1])
        self.trace.update(frame=True, video=False)
        code, said = self.step0()
        self.assertIn("passes and writes no video (`.webm`) under {out}", said)
        self.assertNotIn("STOPS FOR THE OWNER", said, "a setting a builder puts right is no stop for the owner")
        self.trace["video"] = True
        self.assertEqual(self.step0()[0], 0)
        self.assertNotIn("for the owner", self.register(), "proven, the stop is gone")

    def test_a_journey_that_passes_with_its_words_turned_is_refused(self):
        self.machine.told.insert(0, ("uv run pytest tests/journeys/", lambda command: self.journeyed(command) if "The playhouse" in self.journey.read_text(encoding="utf-8")
                                     else (0, "1 passed")))
        code, said = self.step0()
        self.assertIn("the trivial journey still passes with", said)

    def test_no_helper_is_laid_and_the_texts_places_are_the_picks(self):
        read = self.read()
        self.assertEqual(start.helper_of(read, self.machine, "HEAD"), {"laid": [], "why": start.NO_HELPER_LAID})
        self.assertEqual(start.picks_said(read), {"client": "urllib.request", "parser": "html.parser", "journey tool": "pytest-playwright",
                                                  "journeys": JOURNEYS_COMMAND, "browser": BROWSER})
        self.assertEqual(start.pick_names("the runtime's own client, urllib.request"), ["urllib.request"])
        self.assertEqual(start.pick_names("supertest over the app object"), ["supertest"])
        self.assertEqual(start.pick_names("the framework's own `TestClient`, from fastapi.testclient"), ["TestClient", "fastapi.testclient"])

    def test_the_journeys_are_drawn_beside_the_shown_words(self):
        self.assertTrue(start.keep_journeys(self.read(), self.register()))
        held = json.loads((self.project / start.JOURNEYS).read_text(encoding="utf-8"))
        self.assertIn("never written by hand", held["drawn"])
        rows = {row for each in held["journeys"].values() for names in each["rows"].values() for row in names}
        shown = {row["name"] for row in register.criteria(self.register()) if row["shown"]}
        self.assertEqual(rows, shown, "every row a state shows is a step of a journey")
        self.assertFalse(start.keep_journeys(self.read(), self.register()), "drawn again the same, it is not written")


class NotPicked(Inside):
    """A stack that picks none of them, as every plan drawn before them: step 0 is proven as before, the helper laid, no journeys drawn."""

    def test_nothing_new_is_asked_and_nothing_drawn(self):
        read = self.read()
        self.assertIsNone(start.client_of(read))
        self.assertFalse(start.keep_journeys(read, self.register()))
        self.assertEqual(start.running_lacking(read, self.register(), None, None), [])
        said = start.picks_said(read)
        self.assertEqual(said["client"], "(none: the stack was drawn before the running product's picks were asked)")
        self.assertTrue(said["journeys"].startswith("(none: "))


class TheSameRunner(Inside):
    """`test-one` runs the stack's own runner: its first word is the test command's, or, where that command runs a script of the project, a word
    the script runs (met in the texts' drafts: a stack whose test command is `./test.sh` could write no `test-one` the scripts took)."""

    def test_a_script_of_the_project_is_read_for_its_runner(self):
        read = self.read()
        self.assertTrue(start.same_runner(read, "uv run python -m unittest {file}", "uv run python -m unittest"))
        self.assertFalse(start.same_runner(read, "pytest {file}", "uv run python -m unittest"))
        self.lay({"test.sh": "#!/bin/sh\nnpx vitest run --exclude tests/journeys\n"})
        self.assertTrue(start.same_runner(read, "npx vitest run {file}", "./test.sh"))
        self.assertTrue(start.same_runner(read, "npx vitest run {file}", "sh test.sh"))
        self.assertFalse(start.same_runner(read, "pytest {file}", "./test.sh"))
        self.lay({"package.json": '{"scripts": {"test": "vitest run"}}'})
        self.assertTrue(start.same_runner(read, "vitest run {file}", "npm test"))


class WhatARunLeaves(unittest.TestCase):
    """Met in the trial's second round (2026-12-19): a test's helper started the product through a shell and stopped the shell alone, and 895 servers
    left behind filled the VM's memory until the session was killed. What a command leaves running in its own process group is ended, and counted."""

    @unittest.skipIf(os.name == "nt", "on Windows none is looked for: a process whose parent has ended is not found by its tree there")
    def test_a_process_left_running_in_the_runs_group_is_ended_and_counted(self):
        top = pathlib.Path(tempfile.mkdtemp(prefix="kd-left-"))
        self.addCleanup(shutil.rmtree, top, True)
        machine = start.Machine(top)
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



class NoSettingBeforeACommand(Inside):
    """Met in the four arms' pass 1b: a `load` written `RENEWALS_STORE=data node src/load.js {tickets} {people}`, which no list of arguments reads and
    no Windows shell does: the outside tests' load failed on it. Refused, with where the setting goes."""

    def test_a_command_entry_that_begins_with_a_setting_is_refused_and_told_where_the_setting_goes(self):
        code, said = self.go("set", "load", "RENEWALS_STORE=data node src/load.js {tickets} {people}")
        self.assertEqual(code, 1, said)
        self.assertIn("`load` begins with a setting written before the command (RENEWALS_STORE=data)", said)
        self.assertIn("written in `made-up-settings`", said)
        self.assertEqual(self.go("set", "load", "node src/load.js {tickets} {people}")[0], 0)
        self.assertEqual(self.go("set", "made-up-settings", "RENEWALS_STORE=data PORT=8600")[0], 0, "a setting is written where settings go")
        code, said = self.go("set", "load", "env DATA_DIR=data/ node src/load.js {tickets} {people}")
        self.assertEqual(code, 1, said)
        self.assertIn("begins with a setting written before the command (DATA_DIR=data/)", said, "`env NAME=value` is the same thing")
        self.assertIn("which every script gives each command it runs (the load and its proof, the product's start, the tests)", said)

    def test_each_command_a_script_runs_is_given_the_made_up_settings(self):
        # Met in the four arms' pass 3: the load's proof ran the load without them, so the builder wrote `env DATA_DIR=data/` before it.
        class Seen:
            environ = {"KEPT": "1"}

            def vm(self, command, timeout=1800, at=None):
                self.seen = dict(self.environ)
                return 0, ""
        machine = Seen()
        kept = {"entries": {"made-up-settings": {"value": "DATA_DIR=data/ PORT=8600"}}}
        with start.settings_given(machine, kept):
            machine.vm("node src/load.js a b")
        self.assertEqual(machine.seen, {"KEPT": "1", "DATA_DIR": "data/", "PORT": "8600"})
        self.assertEqual(machine.environ, {"KEPT": "1"}, "the machine's own environment keeps none")



class TheProductStartedWithTheRegistersSettingsAlone(unittest.TestCase):
    """Met in the owner's build on 0.1.27: a fix made the product need a new setting, and the fix sessions got past the commit's start by putting the
    setting in front of the command by hand; the end's rooms, given the register's settings alone, then had no product."""

    def test_a_setting_given_by_hand_in_front_of_a_command_is_not_handed_to_the_product(self):
        environ = {"PATH": "/bin", "HOME": "/home/agent", "LANG": "C.UTF-8", "HTTPS_PROXY": "http://proxy:3128", "BLOB_TOKEN": "made-up-by-hand",
                   "KD_REGISTER": "building/slice-001/register.json", "UV_CACHE_DIR": "/tmp/uv", "LC_ALL": "C"}
        handed, left = start.product_environ(environ, {"PORT": "8600"})
        self.assertEqual(handed, {"PATH": "/bin", "HOME": "/home/agent", "LANG": "C.UTF-8", "HTTPS_PROXY": "http://proxy:3128", "UV_CACHE_DIR": "/tmp/uv",
                                  "LC_ALL": "C", "PORT": "8600"})
        self.assertEqual(left, ["BLOB_TOKEN"])
        said = start.not_registered(left)
        self.assertIn("BLOB_TOKEN was given to this command and is not in the register: the product is started with the register's made-up settings alone", said)
        self.assertIn("start.py set SLICE made-up-settings", said)


class ASettingIsNoEntry(Inside):
    def test_a_settings_name_given_as_an_entry_is_told_the_form_it_is_written_in(self):
        # Met in the owner's build on 0.1.27: `start.py set SLICE BLOB_TOKEN value`, refused as no entry's name, with no word of where it goes.
        self.assertEqual(self.go("set", "made-up-settings", "PORT=8600")[0], 0)
        code, said = self.go("set", "BLOB_TOKEN", "made-up")
        self.assertEqual(code, 1, said)
        self.assertIn("BLOB_TOKEN is a setting, not an entry: it is written in `made-up-settings`, with every setting the product reads, as "
                      "`start.py set SLICE made-up-settings \"PORT=8600 BLOB_TOKEN=made-up\"`", said)
