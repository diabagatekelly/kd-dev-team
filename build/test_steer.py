"""The script that steers a build from the owner's machine: preflight's every line on a machine with nothing installed, with the VM tool and no VM,
with a lock off and with everything in order (the startup's own machine script run on its stand-in VM tool, for what it says of the machine); this
plugin's files carried into the VM and refused there when they are not this machine's; the one next thing at each point of a build, on its side, or
the owner's with the command that keeps their word; what a `--do` does, kept, and never done twice; and where the build stands inside the VM, read
from real records of the playhouse's plan. Real git and the plan's real documents; the VM tool, the VM and the code host's tool are stood in for at
the start's one seam. No model, no cost.

    python3 -I -m unittest -q
"""
import gzip
import importlib.util
import io
import json
import os
import pathlib
import shutil
import tarfile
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
standin_machine = ts.standin_machine
HOSTS = ["pypi.org", "files.pythonhosted.org"]                 # the playhouse's stack's
HOW = "python3 -m pip install uv==0.13.9"                       # how the playhouse's stack says its install tool is installed
RIGHTS = {"nameWithOwner": "someone/something", "viewerPermission": "WRITE", "hasIssuesEnabled": True}


def setUpModule():
    tb.setUpModule()


def tearDownModule():
    tb.tearDownModule()


def inspected(case, tool=True, vm=False, **vm_tool):
    """What the startup's own machine script says of a made-up machine (`startup/standin_machine.py`): nothing installed, or the VM tool as asked,
    with the project's VM made where `vm` says so. (what it said, the name it gives the project's VM)."""
    made = standin_machine.Machine(case)
    name = made.run("machine.sh", "name").stdout.strip()
    if tool:
        made.vm_tool(**vm_tool, **({"vms": [name]} if vm else {}))
    said = made.run("machine.sh", "inspect")
    case.assertEqual(said.returncode, 0, said.stderr)
    return said.stdout.strip(), name


GLOBAL_SIGN_IN = ("(global)", "service", "anthropic", "(oauth configured)")


def secrets_said(case, *rows):
    """What `sbx secret ls` prints on the stand-in VM tool (`startup/standin/sbx`) holding these rows: (how it ended, the table)."""
    made = standin_machine.Machine(case)
    made.vm_tool(secrets=rows)
    said = made.run("standin/sbx", "secret", "ls")
    return said.returncode, said.stdout


class Owner(ts.Fake):
    """The owner's machine, the project's VM made and in order, the code host's tool installed and signed in, until a test says otherwise. The VM's
    home is a folder beside its copy of the project: this plugin's files are unpacked there as the VM would unpack them. `state` is what the VM's
    copy of this script says of the build, where a test gives one; `streamed` keeps each command run in the VM with its lines said as they come."""

    def __init__(self, owner, copy):
        super().__init__(owner, copy)
        self.home = copy.parent / "vm-home"
        self.vm_called = ts.VM
        self.has, self.keys, self.tool_answers = {"python3", "claude", "git"}, [], True
        self.gh = {("--version",): (0, "gh version 2.80.0"), ("auth", "status"): (0, "Logged in to github.com"), ("repo", "view"): (0, json.dumps(RIGHTS))}
        self.remote, self.state, self.streamed, self.made, self.ran = (0, "a1b2c3\tHEAD"), None, [], [], []
        self.stream_ends = (0, "the conductor's last line")
        self.kernel = None          # what `uname -s` answers, where a test gives it; the real one otherwise
        self.browser = True         # whether a browser answers in the VM

    def named(self):
        return 0, self.vm_called

    def plugin(self):
        return self.home / steer.VM_FOLDER

    def here(self, command, timeout=120, shell=False, given=None, at=None):
        if not shell and pathlib.Path(command[0]).name in ("gh", "gh.exe"):        # by its name, or its full path as `gh_at` finds it
            self.asked.append("gh " + " ".join(command[1:]))
            return next((answer for words, answer in self.gh.items() if tuple(command[1:1 + len(words)]) == words), (1, "made-up gh: no answer"))
        if not shell and command[0] == "sh" and command[1].endswith("machine.sh"):
            self.made.append(" ".join(command[2:]))
            return 0, f"- made-up answer of machine.sh {' '.join(command[2:])}"
        if not shell and command[:2] == ["git", "ls-remote"]:
            return self.remote
        if not shell and command == ["uname", "-s"] and self.kernel is not None:
            return 0, self.kernel
        return super().here(command, timeout, shell, given, at)

    def vm(self, command, timeout=1800, at=None):
        if self.place == "inside":
            return super().vm(command, timeout, at)
        if command.startswith("gh "):          # the VM's own `gh`, as the stand-in VM tool answers for it
            said = self.standin.run("standin/sbx", "exec", self.vm_called, "bash", "-lc", command)
            return said.returncode, said.stdout + said.stderr
        if command == steer.PROBE:
            self.asked.append("the probe")
            return 0, "".join(f"kd-has {each}\n" for each in sorted(self.has)) + "".join(f"kd-key {each}\n" for each in self.keys)
        if command == steer.BROWSER_PROBE:
            self.asked.append("the browser probe")
            return (0, "") if self.browser else (1, "")
        if command.startswith("command -v "):
            return (0, "/usr/local/bin/uv") if self.tool_answers else (1, "")
        if 'steer.py" digest' in command:
            if not (self.plugin() / "build" / "steer.py").is_file():
                return 2, f"python3: can't open file '{self.plugin()}/build/steer.py': [Errno 2] No such file or directory"
            return 0, json.dumps(steer.digest_said(self.plugin()))
        if 'steer.py" state' in command:
            return (0, json.dumps(self.state)) if self.state is not None else (1, "the VM did not start")
        return super().vm(command, timeout, at)

    def tool(self, *arguments, timeout=120, given=None):
        if arguments == ("secret", "ls"):
            self.asked.append("sbx secret ls")
            return self.secrets
        if arguments[0] == "secret":
            self.asked.append("sbx " + " ".join(arguments))
            said = self.standin.run("standin/sbx", *arguments)
            return said.returncode, said.stdout + said.stderr
        if arguments[:2] == ("policy", "allow"):
            self.asked.append("sbx " + " ".join(arguments))
            self.allowed |= set(arguments[-1].split(","))
            return 0, f"Added rule c0ffee01-made-up-rule to policy local (scope: sandbox:{arguments[-2]}): {arguments[-1]}"
        if arguments[:2] == ("exec", "-i"):
            self.asked.append("sbx exec -i (this plugin's files, on its input)")
            assert arguments[-1] == steer.UNPACK, arguments
            shutil.rmtree(self.plugin(), ignore_errors=True)
            self.plugin().mkdir(parents=True)
            with tarfile.open(fileobj=io.BytesIO(gzip.decompress(given)), mode="r:") as tar:
                for member in tar.getmembers():
                    target = self.plugin() / member.name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(tar.extractfile(member).read())
            return 0, ""
        return super().tool(*arguments, timeout=timeout, given=given)

    def stream(self, command, out):
        self.streamed.append(command)
        print("a line of the conductor's", file=out)
        return self.stream_ends


class Steering(ts.Project):
    """The playhouse's plan merged, on the owner's machine; this plugin's data folder one of the test's own."""
    machine_ = Owner

    def setUp(self):
        super().setUp()
        patched = mock.patch.dict(os.environ, {"CLAUDE_PLUGIN_DATA": (self.top / "data").as_posix()})
        patched.start()
        self.addCleanup(patched.stop)
        self.machine.secrets = secrets_said(self, GLOBAL_SIGN_IN)
        self.machine.standin = standin_machine.Machine(self)          # the VM tool for the code host's sign-in, and the VM's own `gh`
        self.machine.standin.vm_tool(secrets=[GLOBAL_SIGN_IN], vm_gh="someone")
        tools = self.top / "tools"                                     # the code host's tool on this machine's path, outside every folder a VM is given
        tools.mkdir()
        for name in ("gh", "gh.exe"):
            (tools / name).write_text("", encoding="utf-8")
            (tools / name).chmod(0o755)
        self.machine.environ = {**self.machine.environ, "PATH": tools.as_posix() + os.pathsep + self.machine.environ.get("PATH", "")}
        self.gh = pathlib.Path(shutil.which("gh", path=tools.as_posix())).resolve().as_posix()     # `gh.exe` on Windows

    def steer(self, *arguments):
        said = io.StringIO()
        code = steer.main([arguments[0], str(self.folder), *arguments[1:]], said, self.machine)
        return code, said.getvalue()

    def says(self, *arguments, code=0):
        found, said = self.steer(*arguments)
        self.assertEqual(found, code, said)
        return said

    def as_machine(self, said, name):
        self.machine.inspected, self.machine.vm_called = (0, said), name

    def all_good(self):
        self.as_machine(*inspected(self, vm=True))

    def yes(self):
        self.says("yes")

    def carried(self):
        self.assertEqual(steer.carry(self.machine, io.StringIO())[0], 0)

    def next_(self):
        found = json.loads(self.says("next", "--json"))
        return found["next"]

    def reaching(self):
        """The VM's own `gh` signed in: the VM tool keeps the owner's sign-in for it."""
        self.machine.standin.set("sbx/vm_gh", "someone")

    def not_reaching(self):
        """The VM does not reach the code host, after its sign-in was given: the pull request is the owner's machine's."""
        (self.machine.standin.state / "sbx" / "vm_gh").unlink(missing_ok=True)
        steer.keep_steered(self.read(), {"name": "host", "at": self.machine.vm_called, "exit": 0, "tail": []})

    def at_the_state(self, inside=False, **state):
        self.all_good()
        self.yes()
        self.carried()
        self.reaching() if inside else self.not_reaching()
        self.machine.state = {"register": "made", "head": "c" * 40, "reaches": inside, "stands": [], "next": "", "owners": [], "gaps": [], "stopped": "",
                              "written": "", "opened": None, "watched": None, "reds": {}, "spent": {"sessions": 0, "minutes": 0, "usd": 0, "no cost": 0}, **state}

    def build(self):
        return steer.build_folder(self.read())


class WhatTheSessionDid(Steering):
    def test_each_act_of_the_conducting_sessions_own_is_a_line_in_the_builds_folder_in_the_scripts_form(self):
        # The owner's word for 0.1.31: the conducting session may act where the scripts have no answer, and each act is written down as it is done.
        said = self.says("did", "git add docs/notes.md and committed it on the step", "a line of a document was left uncommitted after the step's commit")
        self.assertIn("kept in building/slice-001/acts.md", said)
        self.says("did", "recorded the setting PORT_WAIT", "the start refused for a setting the register did not hold")
        lines = (self.folder.parent.parent / "building" / "slice-001" / steer.ACTS).read_text(encoding="utf-8").splitlines()
        acts = [line for line in lines if line.startswith("- ")]
        self.assertEqual(len(acts), 2)
        self.assertRegex(acts[0], r"^- \d{4}-\d\d-\d\dT[^ ]+: git add docs/notes\.md and committed it on the step \(why: a line of a document was left "
                                  r"uncommitted after the step's commit\)$")
        self.assertIn("each said in a few words", self.says("did", "retried the session", "it failed", code=1))

    def test_the_conduct_text_lets_the_session_act_writes_each_act_down_and_keeps_the_checks_the_scripts(self):
        text = " ".join((pathlib.Path(steer.__file__).resolve().parent.parent / "steps" / "24-conduct" / "eval" / "conduct-skill.md").read_text(encoding="utf-8").split())
        self.assertNotIn("Nothing else is run for the build", text)
        for words in ('`did SLICE "WHAT" "WHY"`', "then run `next` again", "Never say a step, a check or the end passed: only the scripts do",
                      "ask the owner once, saying what you would do"):
            self.assertIn(words, text)

    def test_the_acts_are_carried_into_the_vm_before_the_pull_request_is_written_there(self):
        put = []
        machine = mock.Mock(put=lambda path, text: put.append((path, text)) or (0, ""))
        read = steer.start.load(str(self.folder))
        self.assertIsNone(steer.carry_acts(read, machine), "nothing to carry")
        self.says("did", "committed a stray line on the step", "a line was left after the step's commit")
        self.assertIsNone(steer.carry_acts(read, machine))
        self.assertEqual([path for path, _text in put], ["building/slice-001/acts.md"])
        self.assertIn("committed a stray line on the step", put[0][1])


class Preflight(Steering):
    def lines(self, said):
        return said.split("\nWhat will be installed", 1)[0].splitlines()[1:]

    def test_a_machine_with_nothing_installed_is_told_each_line_it_must_run_and_nothing_is_changed(self):
        said, name = inspected(self, tool=False)
        self.as_machine(said, name)
        self.machine.gh, self.machine.kernel = {}, "Darwin"
        out = self.says("preflight", code=1)
        lines = self.lines(out)
        self.assertEqual([line.split(": ", 2)[:2] for line in lines],
                         [["- yes", "the plan"], ["- yes", "merged"], ["- no", "the VM tool"], ["- not shown", "the project's VM"], ["- not shown", "the stack's sites"],
                          ["- not shown", "the system's package sites"], ["- not shown", "in the VM"], ["- no", "the code host's tool"]])
        self.assertIn("- no: the VM tool: the VM tool (Docker Sandboxes, `sbx`) is not installed", out)
        self.assertIn("- not shown: the project's VM: not asked: the VM tool comes first", out)
        self.assertIn("- no: the code host's tool: `gh` is not installed on this machine", out)
        yours = out.split("Commands only you can run, in your own terminal, one line each:\n", 1)[1].split("\n\n", 1)[0].splitlines()
        self.assertEqual(yours, ["  brew trust docker/tap && brew install docker/tap/sbx", "  brew install gh"], "the VM's sites are the build's to allow, under the yes")
        self.assertIn(f"Your yes is kept with: python3 -I \"{(HERE / 'steer.py').as_posix()}\" yes planning/slice-001", out)
        self.assertIn("The build does not go past the first no above until it says yes.", out)
        self.assertFalse([each for each in self.machine.asked if "exec" in each or "put " in each], "nothing is asked of a VM, and nothing is put")
        self.assertEqual(self.machine.made, [])
        self.untouched()

    def test_the_code_hosts_install_line_is_the_one_of_the_system_the_machine_answers_not_of_the_one_running_the_script(self):
        # Met on 2026-12-14: the conducting cases, a made-up Mac, were told `sudo apt install gh` when built on Linux.
        for kernel, line in (("Darwin", "brew install gh"), ("Linux", "sudo apt install gh"), ("MINGW64_NT-10.0-22631", "winget install --id GitHub.cli")):
            with self.subTest(kernel=kernel):
                self.machine.kernel = kernel
                self.assertEqual(steer.GH_INSTALL[steer.system_kind(self.machine)], line)

    def test_with_the_vm_tool_and_no_vm_the_vm_is_said_to_be_made_by_the_build_and_its_sites_allowed_by_the_build(self):
        said, name = inspected(self)
        self.as_machine(said, name)
        out = self.says("preflight")
        self.assertIn("- yes: the VM tool: installed, on macOS 15.1 on arm64", out)
        self.assertIn("- yes: signed in to the VM tool: signed in", out)
        self.assertIn("- yes: every lock on: all 5 on: nothing inside a VM can reach your browser", out)
        self.assertIn(f"- not shown: the project's VM: there is none yet: {name} is made by the build, after your yes", out)
        self.assertIn("- not shown: the stack's sites: pypi.org, files.pythonhosted.org, which the stack's install fetches from, are allowed by the build to the VM "
                      "alone once it is made, under your yes", out)
        self.assertIn("- yes: the code host's tool: installed and signed in, on this machine only", out)
        self.assertIn("- yes: the repository reached: this machine reaches the repository's remote", out)
        self.assertIn("- yes: a pull request and an issue may be opened: you may push to someone/something (WRITE) and it takes issues. Nothing is opened to show it", out)
        self.assertIn(f"\n- allowing exactly these sites to the VM {name} alone, where it is refused them, and no other: pypi.org, files.pythonhosted.org, "
                      f"deb.debian.org, dhi.io (`sbx policy allow network --sandbox {name} pypi.org,files.pythonhosted.org,deb.debian.org,dhi.io`)\n", out)
        self.assertIn("Commands only you can run: none.", out)
        self.assertNotIn("The build does not go past", out)

    def test_a_slice_with_screens_has_its_browser_installed_and_its_package_sites_said_before_the_yes_and_covered_by_it(self):
        # Met on 2026-12-15, the first build through the plugin: the start refused for want of a browser in the VM, which preflight never said,
        # and whose install could fetch nothing: the VM's system package sites were on no list.
        said, name = inspected(self)
        self.as_machine(said, name)
        out = self.says("preflight")
        self.assertIn("- not shown: the system's package sites: deb.debian.org, dhi.io, the VM's own system packages, which the browser the screens are checked in "
                      "is installed from, are allowed by the build to the VM alone once it is made, under your yes", out)
        self.assertIn("- not shown: in the VM: Python, the session's command, the stack's install tool, a browser for the screens and this plugin's files", out)
        self.assertIn(f"\n- in the VM: a browser, Chromium, for the screens to be checked in, from the VM's own system packages (Debian's, at deb.debian.org, dhi.io), "
                      f"with `{steer.BROWSER_INSTALL}`\n", out)
        self.assertIn(f"\n- deb.debian.org: {steer.BROWSER_WHY} (allowed to this VM alone by the build, under your yes)\n- dhi.io: ", out)
        self.assertIn(f"\n- installing a browser in the VM for the screens to be checked in, from its own system packages (`{steer.BROWSER_INSTALL}`), where it has none\n", out)
        self.yes()
        kept = json.loads((self.build() / "yes.json").read_text(encoding="utf-8"))
        self.assertIn(f"installing a browser in the VM for the screens to be checked in, from its own system packages (`{steer.BROWSER_INSTALL}`), where it has none",
                      kept["covers"])

    def test_once_the_vm_is_made_its_browser_and_its_package_sites_are_asked_of_it_and_refused_sites_are_the_builds_to_allow(self):
        self.all_good()
        self.carried()
        self.machine.browser, self.machine.allowed = False, set(HOSTS)
        found = json.loads(self.says("preflight", "--json"))
        checks = {each["what"]: each for each in found["checks"]}
        self.assertEqual(checks["the stack's sites"]["answer"], "yes")
        self.assertEqual(checks["the system's package sites"]["answer"], "not shown")
        self.assertIn("the VM is refused deb.debian.org, dhi.io, the VM's own system packages, which the browser the screens are checked in is installed from, "
                      "for now: the build allows them to this VM alone, under your yes", checks["the system's package sites"]["said"])
        self.assertEqual(found["yours"], [])
        self.assertEqual(checks["a browser in the VM"]["answer"], "not shown")
        self.assertIn(f"the build installs one from the VM's own system packages, with `{steer.BROWSER_INSTALL}`", checks["a browser in the VM"]["said"])
        self.machine.browser = True
        found = json.loads(self.says("preflight", "--json"))
        checks = {each["what"]: each for each in found["checks"]}
        self.assertNotIn("the system's package sites", checks, "a browser is there: no site is asked for it")
        self.assertEqual(checks["a browser in the VM"]["answer"], "yes")
        self.assertNotIn("deb.debian.org", json.dumps(found["sites"]) + json.dumps(found["made"]))

    def test_a_lock_off_is_a_no_with_the_line_that_turns_it_on(self):
        said, name = inspected(self, locks_off=["clipboard.textCopy"])
        self.as_machine(said, name)
        out = self.says("preflight", code=1)
        self.assertIn("- no: every lock on: a lock is off (It cannot put text on your clipboard (clipboard.textCopy)): turning it on changes the VM tool for every "
                      "VM, so it is yours", out)
        self.assertIn(f'\n  sh "{steer.MACHINE_SH.as_posix()}" secure\n', out)

    def test_a_named_site_the_owner_allowed_to_every_vm_is_said_and_covered_by_the_yes_and_stops_nothing(self):
        said, name = inspected(self, vm=True, hosts=[*standin_machine.DEFAULT_HOSTS, "api.example.test"])
        self.as_machine(said, name)
        out = self.says("preflight")
        self.assertIn("- yes: every lock on: nothing inside a VM can reach your browser or your clipboard. By a rule of your own, every VM of this machine can "
                      "also reach api.example.test, and so can this one: the build uses none of them, and your yes covers it", out)
        self.assertIn("\n- api.example.test: not used by the build (allowed to every VM of this machine by a rule of your own)\n", out)
        self.assertIn("\n- the VM reaching api.example.test too, as every VM of this machine does by a rule of your own\n", out)
        self.assertNotIn("secure\n", out.split("Commands only you can run")[-1].split("Your one yes")[0])

    def test_any_site_of_a_kind_allowed_to_every_vm_is_still_a_lock_off(self):
        said, name = inspected(self, vm=True, hosts=[*standin_machine.DEFAULT_HOSTS, "*.example.test"])
        self.as_machine(said, name)
        out = self.says("preflight", code=1)
        self.assertIn("- no: every lock on: a lock is off (It can reach only the few websites on its list (every VM can also reach *.example.test))", out)

    def test_all_in_order_every_check_holds_but_what_cannot_be_shown_without_paying_and_the_yes_says_what_it_covers(self):
        self.all_good()
        self.carried()
        found = json.loads(self.says("preflight", "--json"))
        self.assertTrue(found["holds"])
        answers = {each["what"]: each["answer"] for each in found["checks"]}
        self.assertEqual(answers.pop("your sign-in for the VM"), "not shown", "the VM does not reach the code host yet: the build gives it the sign-in")
        self.assertEqual(answers, {"the plan": "yes", "merged": "yes", "the VM tool": "yes", "signed in to the VM tool": "yes", "every lock on": "yes",
                                   "the project's VM": "yes", "the stack's sites": "yes", "Python in the VM": "yes", "a package installed in the VM": "yes",
                                   "the model's sign-in": "yes", "the session's command in the VM": "yes", "a browser in the VM": "yes", "this plugin's files in the VM": "yes",
                                   "the code host's tool": "yes",
                                   "the repository reached": "yes", "a pull request and an issue may be opened": "yes"})
        self.assertEqual(found["yours"], [])
        self.assertEqual([each["site"] for each in found["sites"]], [host for host, _why in steer.EVERY_VM] + HOSTS)
        # The owner's word for 0.1.34: nothing of money in what the yes covers.
        self.assertNotIn("$", " ".join(found["yes covers"]))
        self.assertNotIn("spending", " ".join(found["yes covers"]))
        out = self.says("preflight")
        self.assertIn("Commands only you can run: none.", out)
        self.assertIn("- yes: the model's sign-in: the VM tool holds your subscription's sign-in for every VM (it says: (oauth configured)), and adds it", out)
        self.assertIn("- pypi.org: the stack's install fetches its packages there (allowed to this VM alone by the build, under your yes)", out)
        self.assertIn("Still yours when it comes: the commands only you can run (above), whenever one is needed; merging the pull request;", out)
        self.assertIn("a grave defect still standing", out, "the protocol's way, which these tests name")
        # Met in the owner's build on 0.1.27: the yes promised the build comes back to them for a serious defect, and the end brought three to them,
        # one at a time; on the principles way, a build's default, no finding is the owner's, and a gap goes to the plan's planner.
        was = os.environ.pop("KD_WAY_DEFAULT", None)
        self.addCleanup(lambda: os.environ.__setitem__("KD_WAY_DEFAULT", was) if was is not None else None)
        yours = self.says("preflight").split("Still yours when it comes:")[1].split("\n")[0]
        self.assertNotIn("grave defect", yours)
        self.assertNotIn("a gap that goes back to planning", yours)
        self.assertIn("merging the pull request", yours)

    def test_a_key_of_the_models_service_in_the_vm_a_site_refused_and_an_install_tool_no_one_can_install_are_each_a_no(self):
        self.all_good()
        self.machine.keys, self.machine.allowed, self.machine.tool_answers = ["ANTHROPIC_API_KEY"], {"pypi.org"}, False
        with mock.patch.object(steer, "install_tool", return_value=("uv", "")):          # a stack that does not say how its tool is installed
            out = self.says("preflight", code=1)
        self.assertIn("- no: the session's command in the VM: ANTHROPIC_API_KEY is set in the VM", out)
        self.assertIn("- not shown: the stack's sites: the VM is refused files.pythonhosted.org, which the stack's install fetches from, for now: the build allows it", out)
        self.assertIn("- no: a package installed in the VM: `uv`, the stack's install tool, does not answer in the VM, and the stack does not say how", out)

    def test_the_models_sign_in_is_held_by_the_vm_tool_for_every_vm_or_this_one_and_never_read(self):
        self.all_good()
        name = self.machine.vm_called
        for rows, answer in (((GLOBAL_SIGN_IN,), "yes"), (((name, "service", "anthropic", "(oauth configured)"),), "yes"),
                             ((("kd-another-1", "service", "anthropic", "(oauth configured)"),), "no"), ((("(global)", "service", "github", "(token)"),), "no"), ((), "no")):
            with self.subTest(rows=rows):
                self.machine.secrets = secrets_said(self, *rows)
                found = {each["what"]: each for each in json.loads(self.says("preflight", "--json", code=0 if answer == "yes" else 1))["checks"]}
                self.assertEqual(found["the model's sign-in"]["answer"], answer)
                if answer == "no":
                    self.assertEqual(found["the model's sign-in"]["line"], "sbx secret set anthropic")
                    self.assertIn("in your own terminal, since it asks questions", found["the model's sign-in"]["said"])
        self.machine.secrets = secrets_said(self, ("kd-another-1", "service", "anthropic", "(oauth configured)"))
        self.assertIn("(one is held for kd-another-1 alone)", self.says("preflight", code=1))
        self.yes()
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("sign-in", "yours"))
        self.assertTrue(found["keeps"].startswith("sbx secret set anthropic, then: "))

    def test_a_code_host_account_that_may_not_push_or_a_repository_with_no_issues_is_a_no(self):
        self.all_good()
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "viewerPermission": "READ"}))
        self.assertIn("- no: a pull request and an issue may be opened: the account `gh` is signed in as may not push", self.says("preflight", code=1))
        self.machine.gh[("repo", "view")] = (0, json.dumps({**RIGHTS, "hasIssuesEnabled": False}))
        out = self.says("preflight", code=1)
        self.assertIn("takes no issues", out)
        self.assertIn("\n  gh repo edit someone/something --enable-issues\n", out)
        self.machine.gh[("auth", "status")] = (1, "You are not logged into any GitHub hosts")
        self.assertIn("\n  gh auth login\n", self.says("preflight", code=1))


class TheCopy(Steering):
    def test_this_plugins_files_are_carried_whole_stamped_and_found_as_here(self):
        self.all_good()
        self.assertEqual(steer.the_copy(self.machine)[0], "none")
        out = io.StringIO()
        self.assertEqual(steer.carry(self.machine, out), (0, ""))
        self.assertIn(f"{len(steer.carried_files())} files of this plugin", out.getvalue())
        held = sorted(path.relative_to(self.machine.plugin()).as_posix() for path in self.machine.plugin().rglob("*") if path.is_file())
        self.assertEqual(held, sorted([*steer.carried_files(), steer.STAMP]))
        self.assertTrue((self.machine.plugin() / "steps" / "17-build" / "eval" / "shape-text.md").is_file(), "the texts beside build/, where the conductor finds them")
        self.assertFalse([name for name in held if pathlib.PurePosixPath(name).name.startswith(("test_", "standin"))])
        self.assertEqual(steer.the_copy(self.machine)[0], "as here")
        self.assertEqual(steer.archive(), steer.archive(), "the same files, the same bytes")

    def test_a_copy_that_is_not_this_machines_is_refused_with_a_plain_line_and_nothing_is_run_in_the_vm(self):
        self.all_good()
        self.carried()
        conductor = self.machine.plugin() / "build" / "conduct.py"
        conductor.write_text(conductor.read_text(encoding="utf-8") + "\n# changed in the VM\n", encoding="utf-8")
        found, words = steer.the_copy(self.machine)
        self.assertEqual(found, "another")
        self.assertIn("were changed after they were carried", words)
        stamp = json.loads((self.machine.plugin() / steer.STAMP).read_text(encoding="utf-8"))
        (self.machine.plugin() / steer.STAMP).write_text(json.dumps({**stamp, "digest": steer.digest(self.machine.plugin()), "version": "0.0.9"}), encoding="utf-8")
        found, words = steer.the_copy(self.machine)
        self.assertIn("are not this machine's (there: version", words)
        with self.assertRaises(steer.Refused) as refused:
            steer.do(self.read(), self.machine, steer.thing("step0", steer.VM_SIDE, "step 0"), io.StringIO())
        self.assertIn("Nothing is run in the VM on another copy's scripts: `next` says to carry them again, and `next --do` does", str(refused.exception))
        self.assertEqual(self.machine.streamed, [])
        self.yes()
        self.reaching()
        self.assertEqual(self.next_()["name"], "carry")

    def test_an_end_of_line_written_otherwise_is_the_same_file(self):
        root = self.top / "crlf"
        for name in steer.carried_files():
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((steer.ROOT / name).read_bytes().replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        self.assertEqual(steer.digest(root), steer.digest())
        # And the other way: a checkout on Windows has its ends of line as Windows writes them, and a copy made elsewhere has them as Unix does.
        for name in steer.carried_files():
            (root / name).write_bytes((steer.ROOT / name).read_bytes().replace(b"\r\n", b"\n"))
        self.assertEqual(steer.digest(root), steer.digest())


class TheNextThing(Steering):
    def test_before_the_yes_nothing_is_done_and_the_yes_is_said_to_be_the_owners(self):
        self.all_good()
        out = self.says("next")
        self.assertIn("Next (yours): the one yes is not given yet", out)
        self.assertIn(f"the command that keeps your word: python3 -I \"{(HERE / 'steer.py').as_posix()}\" yes planning/slice-001", out)
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual((self.machine.made, self.machine.streamed), ([], []))
        self.yes()
        kept = json.loads((self.build() / "yes.json").read_text(encoding="utf-8"))
        self.assertEqual(kept["slice"], self.folder.resolve().as_posix())
        self.assertIn(f"making the VM {self.machine.vm_called} where it is not there, and locking its web to its list", kept["covers"])

    def test_a_vm_tool_not_ready_is_preflights_with_the_owners_lines(self):
        said, name = inspected(self, signed_in=False)
        self.as_machine(said, name)
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("preflight", "yours"))
        self.assertIn("not signed in", found["says"])

    def test_after_the_yes_the_vm_is_made_locked_signed_in_and_carried_then_its_sites_allowed_then_the_browser_installed_then_the_start_with_no_stop(self):
        # Met on 2026-12-15, the first build through the plugin: the owner waited on their line for the sites while the sign-in and the plugin's
        # files, which need none, were not done yet; and the start then refused for want of a browser whose sites nothing had allowed. The owner's
        # rule since: their yes covers the VM's sites, which the build allows itself, after what needs none of them.
        said, name = inspected(self)
        self.as_machine(said, name)
        self.yes()
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("create", "this machine"))
        out = self.says("next", "--do")
        self.assertEqual(self.machine.made, ["create"])
        self.assertIn("Done: the project's VM made", out)
        self.assertIn(f"- to look inside the VM yourself, from a terminal of your own: sbx exec -it -w ", out, "said once, when the VM is made")
        self.as_machine(said.replace("- VM for this project: none", f"- VM for this project: {name}") + "\n- websites from this VM: any can be read and nothing sent", name)
        self.assertEqual(self.next_()["name"], "lock")
        self.says("next", "--do")
        self.assertEqual(self.machine.made, ["create", "web lock"])
        self.all_good()
        self.machine.allowed, self.machine.browser = set(), False          # the VM tool's image: none of the VM's own sites, and no browser
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("host", "this machine"), "the sign-in needs none of the VM's own sites")
        out = self.says("next", "--do")
        self.assertIn(f"sbx secret set github --sandbox {self.machine.vm_called} --command {self.gh} auth token", self.machine.asked)
        self.assertIn(f"- your sign-in to the code host is kept by the VM tool for {self.machine.vm_called} alone: {steer.AS_YOU}", out)
        self.assertIn("- the VM reaches the code host as someone", out)
        self.assertEqual(self.next_()["name"], "carry", "nor do this plugin's files")
        self.says("next", "--do")
        self.assertEqual(steer.the_copy(self.machine)[0], "as here")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("sites", "this machine"), "no stop for the owner: their yes covers it")
        out = self.says("next", "--do")
        self.assertIn(f"sbx policy allow network --sandbox {self.machine.vm_called} pypi.org,files.pythonhosted.org,deb.debian.org,dhi.io", self.machine.asked)
        self.assertIn(f"- allowed to the VM {self.machine.vm_called} alone: pypi.org, files.pythonhosted.org, deb.debian.org, dhi.io", out)
        found = self.next_()
        self.assertEqual((found["name"], found["side"], found["command"]), ("browser", "the VM", steer.BROWSER_INSTALL))
        self.assertEqual(found["says"], "the browser the screens are checked in, installed in the VM")
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [steer.BROWSER_INSTALL])
        self.machine.browser = True
        self.machine.state = {"register": "none", "head": "c" * 40, "reaches": True}
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("start", "this machine"))

    def test_the_build_allows_only_the_sites_preflight_listed_still_refused_each_by_name_and_to_this_vm_alone(self):
        self.at_the_state(register="none")
        self.machine.browser, self.machine.allowed = False, {"pypi.org", "deb.debian.org"}
        self.says("next", "--do")
        (allowed,) = [each for each in self.machine.asked if each.startswith("sbx policy allow")]
        self.assertEqual(allowed, f"sbx policy allow network --sandbox {self.machine.vm_called} files.pythonhosted.org,dhi.io", "only those still refused, for this VM")
        self.assertEqual(self.next_()["name"], "browser")

    def test_a_site_off_the_list_a_pattern_or_no_vm_is_never_allowed(self):
        self.all_good()
        read = self.read()
        for hosts, why in ((["pypi.org", "evil.example"], "evil.example"), (["*.pythonhosted.org"], "a pattern"), (["**"], "every site")):
            with self.subTest(why), mock.patch.object(steer, "sites_refused", return_value=hosts):
                with self.assertRaises(steer.Refused):
                    steer.allow_sites(read, self.machine, io.StringIO())
        self.as_machine(inspected(self)[0], self.machine.vm_called)          # no VM made: never a rule for every VM
        with self.assertRaises(steer.Refused):
            steer.allow_sites(read, self.machine, io.StringIO())
        self.assertFalse([each for each in self.machine.asked if each.startswith("sbx policy allow")])

    def test_the_browsers_install_waits_for_apts_lock(self):
        # Met on 2026-12-15 in the real VM: the image runs an apt-get of its own when the VM starts, and an update just after failed on its lock.
        self.assertEqual(steer.BROWSER_INSTALL.count("-o DPkg::Lock::Timeout=120 "), 2)
        self.assertIn("install -y --no-install-recommends chromium", steer.BROWSER_INSTALL)

    def test_a_browser_already_in_the_vm_is_not_installed_and_its_sites_are_not_asked_for(self):
        self.at_the_state(register="none")
        self.machine.allowed = set(HOSTS)
        self.assertEqual(self.next_()["name"], "start")
        self.assertIn("- the sites allowed to this VM alone: pypi.org, files.pythonhosted.org", self.says("next"))

    def test_a_browser_install_that_fails_stops_with_its_last_lines_and_is_not_done_again_but_at_the_owners_word(self):
        self.at_the_state(register="none")
        self.machine.browser, self.machine.allowed = False, {*HOSTS, *start.PACKAGE_SITES}
        self.machine.stream_ends = (100, "E: Unable to locate package chromium")
        code, out = self.steer("next", "--do")
        self.assertEqual(code, 100)
        self.assertIn("It stopped: the browser the screens are checked in, installed in the VM (it ended 100).", out)
        self.assertIn("E: Unable to locate package chromium", out)
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(self.machine.streamed, [steer.BROWSER_INSTALL], "not done again")

    def test_a_slice_with_no_screen_asks_for_no_browser_and_no_package_site(self):
        (self.folder / "011_screens.md").write_text("No screen: the slice is a command, and nothing is shown.\n", encoding="utf-8", newline="\n")
        self.at_the_state(register="none")
        self.machine.browser, self.machine.allowed = False, set(HOSTS)
        self.assertEqual(self.next_()["name"], "start")
        self.assertNotIn("the browser probe", self.machine.asked)
        self.assertNotIn("browser", " ".join(steer.covers(self.read(), self.machine)))

    def test_the_stacks_install_tool_is_installed_in_the_vm_as_the_stack_says(self):
        self.at_the_state()
        self.machine.tool_answers = False
        found = self.next_()
        self.assertEqual((found["name"], found["side"], found["command"]), ("runtime", "the VM", HOW))
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [HOW])

    def test_with_no_register_the_start_is_run_here_and_a_stale_one_is_made_again_in_the_vm(self):
        self.at_the_state(register="none")
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("start", "this machine"))
        self.at_the_state(register="stale")
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("register", "the VM"))
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [f'python3 -I "$HOME/{steer.VM_FOLDER}/build/start.py" register planning/slice-001'])

    def test_each_step_of_the_conductor_is_run_in_the_vm_with_the_one_session_command(self):
        for stands, name, words in (([["the start", "done", ""], ["step 0", "next", "not proven"]], "step0", "conduct.py\" step0"),
                                    ([["step 0", "done", ""], ["the cut", "next", "there is no cut yet"]], "cut", "conduct.py\" cut"),
                                    ([["the cut", "done", ""], ["the steps", "next", "1 of 3 committed; next: step 2"]], "run", "conduct.py\" run"),
                                    ([["the steps", "done", ""], ["the end", "next", "not conducted"]], "end", "conduct.py\" end")):
            with self.subTest(name):
                self.machine.streamed = []
                self.at_the_state(stands=stands, head=name * 8)
                found = self.next_()
                self.assertEqual((found["name"], found["side"]), (name, "the VM"))
                out = self.says("next", "--do")
                self.assertIn("a line of the conductor's", out)
                (command,) = self.machine.streamed
                self.assertIn(words, command)
                self.assertTrue(command.endswith(" --command " + steer.shlex.quote(steer.SESSION) + (" --audit" if name == "run" else "")), command)
        self.assertIn('--model "$KD_MODEL" ', steer.SESSION)
        self.assertNotIn("--max-budget-usd", steer.SESSION, "no session the build starts is handed a money's ceiling")
        self.assertNotIn("KD_MAX_COST", steer.SESSION)
        self.assertIn("--permission-mode dontAsk", steer.SESSION)

    def test_a_gap_and_a_grave_defect_are_the_owners_with_the_command_that_keeps_their_word(self):
        self.at_the_state(stands=[["the cut", "done", ""], ["the steps", "next", "A931 waits on a gap"]], next="the gap is settled at the answers stage",
                          gaps=[{"row": "A931", "stage": "answers", "missing": "what she is shown when her card has run out"}])
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("gap", "yours"))
        self.assertIn("it is settled at the answers stage of planning", found["theirs"])
        self.assertIn("/kd-dev-team:start takes the answers stage up", found["keeps"])
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(self.machine.streamed, [])
        self.at_the_state(stands=[["the steps", "done", ""], ["the end", "next", "it stopped"]], stopped="1 grave defects still stand",
                          owners=[{"defect": "a month that is none is taken", "back to": "the answers stage",
                                   "findings": [{"finding": "cold-1:2", "place": "till.py:4", "meets": "it takes month 13", "way": "the answers stage"}]}])
        out = self.says("next")
        self.assertIn("Next (yours): 1 grave defects still stand", out)
        self.assertIn("1. a month that is none is taken", out)
        self.assertIn("Your choice: hold the slice and go back to the answers stage; or ship with it as an issue to be taken next.", out)
        self.assertIn(f"python3 -I \"{(HERE / 'steer.py').as_posix()}\" owner planning/slice-001 FINDING \"WORDS\"", out.split("the command that keeps your word: ")[1])

    def test_a_stage_whose_records_say_nothing_more_is_said_so_in_words(self):
        # Met in the first pilot of stage 24: "the pull request: done:" with nothing after it was read as a pull request opened with no address.
        self.at_the_state(stands=[["the end", "done", ""], ["the pull request", "done", "written in building/slice-001/request.md, of ccccccc"]])
        out = self.says("next")
        self.assertIn("- the end: done (the build's records say nothing more of it)\n", out)
        self.assertIn("- the pull request: done: written in building/slice-001/request.md, of ccccccc\n", out)
        self.assertNotRegex(out, r"\n- [^\n]*:\s*\n")

    def test_nothing_of_money_is_said_at_a_stop_and_the_records_still_hold_it(self):
        # The owner's word for 0.1.34 ("I don't care about that, make it stop"): `next` and `--do` say nothing of it; `state` holds it.
        self.at_the_state(stands=[["the steps", "done", ""], ["the end", "next", "not conducted"]], spent={"sessions": 12, "minutes": 95.5, "usd": 7.4, "no cost": 1})
        for said in (self.says("next"), self.says("next", "--do"), self.says("next", "--json")):
            self.assertNotIn("Spent", said)
            self.assertNotIn("$7.40", said)
            self.assertNotIn("7.4", said)


class TheStacksProof(Steering):
    """The stack's proof, the last thing of planning (0.1.34): the plan drawn ready, its documents files of the owner's folder alone, not merged."""

    def setUp(self):
        super().setUp()
        self.git("rm", "-r", "-q", "--cached", "planning")
        self.git("commit", "-q", "-m", "Before the plan")
        self.base = self.git("rev-parse", "HEAD")
        self.git("fetch", "-q", str(self.owner), "main", where=self.copy)
        self.git("reset", "-q", "--hard", "FETCH_HEAD", where=self.copy)

    def proving(self, **state):
        self.at_the_state(**{"before merge": {"default": self.base, "stack": start.stack_mark(self.read()), "at": "2026-12-21T00:00:00Z"},
                             "plan": self.read()["plan mark"], **state})

    def next_(self):
        return json.loads(self.says("prove", "--json"))["next"]

    def test_before_the_yes_preflight_says_what_the_proof_lays_and_makes_and_the_yes_is_the_builds(self):
        self.all_good()
        self.assertEqual(self.next_()["name"], "yes")
        out = self.says("preflight", "--proof", code=0)
        for words in ("Before the stack's proof of slice-001", "the same yes covers the build after the merge",
                      "- yes: the plan: readiness is drawn Ready and no drawing is stale; the plan itself is drawn after the proof",
                      "- yes: merged: the plan of slice-001 is not merged, and need not be for the stack's proof",
                      "laying the plan's documents as they stand here in the VM's copy, as one commit of the build's branch that no pull request holds"):
            self.assertIn(words, out)
        self.assertIn("- no: merged:", self.says("preflight", code=1), "the build itself still wants the plan merged")
        self.yes()
        self.assertEqual(self.steer("next")[0], 0)
        kept = json.loads((self.build() / "yes.json").read_text(encoding="utf-8"))
        self.assertEqual(kept["holds"]["sites"], sorted(steer.wanted_hosts(self.read(), True)))

    def test_from_the_start_to_step_0_the_proof_takes_the_builds_own_way_and_stops_once_step_0_is_committed(self):
        self.proving(register="none")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("start", "this machine"))
        self.assertIn("the plan's documents as they stand here laid in the VM's copy as one commit", found["says"])
        self.proving(stands=[["the start", "done", ""], ["step 0", "next", "not proven"]])
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("step0", "the VM"))
        self.says("prove", "--do")
        self.assertIn('conduct.py" step0', self.machine.streamed[-1])
        self.proving(stands=[["step 0", "done", "committed at abc1234"], ["the cut", "next", "no cut"]], **{"step 0": {"commit": "a" * 40, "how": "it holds"}})
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("proven", "this machine"), "the cut is the build's, after the merge")

    def test_a_stage_of_the_plan_changed_during_the_proof_lays_the_plan_again_with_no_word_of_the_owners(self):
        self.proving(plan="another mark", stands=[["the start", "done", ""], ["step 0", "next", "not proven"]])
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("lay", "this machine"))
        self.proving(**{"step 0": {"commit": "a" * 40}, "before merge": {"default": self.base, "stack": "1"}})
        found = self.next_()
        self.assertEqual(found["name"], "lay")
        self.assertIn("to be proven again: the stack's drawing changed since", found["says"])
        self.proving(plan="another mark", stands=[["step 0", "done", ""], ["the cut", "next", ""]], **{"step 0": {"commit": "a" * 40}})
        self.assertEqual(self.next_()["name"], "proven", "step 0 committed and the stack as it was: the plan's other changes wait for the merge")

    def test_laid_again_the_plan_is_a_commit_on_the_default_branch_in_the_vms_copy_and_step_0_is_put_on_it_there(self):
        self.proving(plan="another mark", stands=[["the start", "done", ""], ["step 0", "next", "not proven"]])
        out = self.says("prove", "--do")
        self.assertIn("laid in the VM's copy as one commit", out)
        laid = self.git("rev-parse", start.LAID, where=self.copy)
        self.assertEqual(self.git("rev-parse", f"{laid}^", where=self.copy), self.base)
        self.assertEqual(self.machine.streamed[-1], f'python3 -I "$HOME/{steer.VM_FOLDER}/build/start.py" onto planning/slice-001 {start.LAID}')

    def test_step_0_stopped_says_the_stacks_faults_go_back_to_the_stack_stage_and_anything_else_is_the_owners_word(self):
        self.proving(stands=[["the start", "done", ""], ["step 0", "next", "not proven"]])
        self.machine.stream_ends = (1, "Step 0 stops: what it lacks, from the records:\n- step 0 is not proven")
        self.assertEqual(self.steer("prove", "--do")[0], 1)
        out = self.says("prove")
        self.assertIn("what it met that is the stack's goes back to the stack stage", out)
        self.assertIn('steer.py" prove planning/slice-001 --again', out)

    def test_proven_the_proof_is_drawn_in_the_slices_folder_and_planning_goes_on(self):
        self.proving(stands=[["step 0", "done", ""], ["the cut", "next", ""]], **{"step 0": {"commit": "a" * 40, "how": "`uv sync --frozen` is held to the lockfile."}})
        out = self.says("prove", "--do")
        (drawn,) = sorted(self.folder.glob("*_proven.md"))
        text = drawn.read_text(encoding="utf-8")
        self.assertIn(f"<!-- drawn from: {start.stack_mark(self.read())}; proven: yes -->", text)
        self.assertRegex(text, r"The stack was proven in the VM on \d{4}-\d\d-\d\d: install, checks, tests\.")
        self.assertIn(f"It is kept in the VM {self.machine.vm_called}, on the branch build/slice-001, as one commit (aaaaaaa)", text)
        self.assertIn("the plan's pull request holds none of it", text)
        self.assertIn("Done: the stack is proven", out)
        self.assertEqual(self.next_()["name"], "over")
        self.assertEqual(self.steer("prove", "--do")[0], 0)
        self.assertEqual(int(drawn.name[:3]), 1 + max(int(path.name[:3]) for path in self.folder.parent.glob("**/[0-9][0-9][0-9]_*") if path != drawn))

    def test_where_no_vm_is_made_the_proof_is_drawn_not_proven_with_why(self):
        self.assertIn("in a few words", self.says("prove", "--not", "no", code=1))
        self.says("prove", "--not", "the owner said not now (2026-12-21)")
        (drawn,) = sorted(self.folder.glob("*_proven.md"))
        self.assertIn("The stack is not proven: the owner said not now (2026-12-21). The build's first step proves it, after the merge.", drawn.read_text(encoding="utf-8"))
        self.assertEqual(self.next_()["name"], "over")


class AfterTheProof(Steering):
    """The plan merged after the stack's proof: the build finds the register the proof made, step 0 committed in it."""

    def test_step_0_is_put_on_the_plan_as_merged_before_anything_else(self):
        self.at_the_state(**{"before merge": {"default": "b" * 40, "stack": "1"}, "stands": [["step 0", "done", ""], ["the cut", "next", ""]]})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("arrive", "this machine"))
        out = self.says("next", "--do")
        for words in ("- yes: merged: the plan of slice-001 is merged", "- yes: the user's own folder:", "- yes: the tracker:", "- yes: the VM:",
                      f"- main as it stands here is in the VM's copy ({start.MERGED})"):
            self.assertIn(words, out)
        self.assertEqual(self.git("rev-parse", start.MERGED, where=self.copy), self.git("rev-parse", "main"))
        self.assertEqual(self.machine.streamed[-1], f'python3 -I "$HOME/{steer.VM_FOLDER}/build/start.py" onto planning/slice-001 {start.MERGED} --merged')

    def test_a_yes_given_at_the_proof_is_asked_again_only_where_what_it_covers_changed(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", ""]])
        self.assertEqual(self.next_()["name"], "cut")
        path = self.build() / "yes.json"
        kept = json.loads(path.read_text(encoding="utf-8"))
        kept["holds"]["sites"] = kept["holds"]["sites"][1:]
        path.write_text(json.dumps(kept), encoding="utf-8")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("yes", "yours"))
        self.assertIn("what your yes covered has changed since you gave it: the sites", found["says"])
        del kept["holds"]
        path.write_text(json.dumps(kept), encoding="utf-8")
        self.assertEqual(self.next_()["name"], "cut", "a yes kept before it said what it holds stands as it is")

    def test_next_says_how_the_owner_looks_inside_the_vm_themselves(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", ""]])
        out = self.says("next")
        folder = self.owner.resolve().as_posix()
        self.assertIn(f"- to look inside the VM yourself, from a terminal of your own: sbx exec -it -w {steer.shlex.quote(folder)} {self.machine.vm_called} bash "
                      f"(the project is at {folder} there). Looking is safe; changing a file there disturbs the build", out)


class HoldAndFix(Steering):
    """Met on 2026-12-15: the end stopped on two grave defects, the owner answered "fix", and no command of their machine did it: `owner` keeps only a
    word to ship, and the round the words named was the conductor's, run in the VM with a session command the owner's session does not hold."""
    STOPPED = [["the steps", "done", ""], ["the end", "next", "it stopped: 2 grave defects still stand"]]
    OWNERS = [{"defect": "a sale is kept twice", "back to": "the fix",
               "findings": [{"finding": "cold-1:2", "place": "till.py:4", "meets": "a sale sent twice is kept twice", "way": "the fix"},
                            {"finding": "security:1", "place": "till.py:9", "meets": "the second is not refused", "way": "the fix"}]},
              {"defect": "the receipt shows another's name", "back to": "the fix", "findings": [{"finding": "walk:3", "place": "receipt", "meets": "Ana's name on Bo's", "way": "the fix"}]},
              {"defect": "a month that is none is taken", "back to": "the answers stage",
               "findings": [{"finding": "cold-2:1", "place": "till.py:12", "meets": "it takes month 13", "way": "the answers stage"}]}]

    def stopped(self, **more):
        self.at_the_state(inside=True, stands=self.STOPPED, stopped="3 grave defects still stand", owners=self.OWNERS, **more)

    def fixing(self, *findings):
        return (f'python3 -I "$HOME/{steer.VM_FOLDER}/build/conduct.py" fix planning/slice-001 ' + " ".join(findings) + " --command "
                + steer.shlex.quote(steer.SESSION) + " --audit")

    def test_the_owners_choice_names_the_command_that_fixes_from_their_machine_beside_the_one_that_ships(self):
        self.stopped()
        out = self.says("next")
        mine = f"python3 -I \"{(HERE / 'steer.py').as_posix()}\""
        self.assertIn(f"Your choice: hold the slice and fix it, a further round in the VM: {mine} fix planning/slice-001 cold-1:2 security:1; or ship with it as an "
                      "issue to be taken next.", out)
        self.assertIn(f"Your choice: hold the slice and fix it, a further round in the VM: {mine} fix planning/slice-001 walk:3;", out)
        self.assertIn("Your choice: hold the slice and go back to the answers stage; or ship with it as an issue to be taken next.", out)
        self.assertNotIn("conduct.py fix", out, "the conductor's line runs only in the VM, with a command the owner's session does not hold")
        self.assertNotIn("--command COMMAND", out)
        keeps = out.split("the command that keeps your word: ")[1]
        self.assertIn(f"to hold the slice and fix it: {mine} fix planning/slice-001 FINDING ...", keeps)
        self.assertIn(f"to ship with it as an issue: {mine} owner planning/slice-001 FINDING \"WORDS\"", keeps)

    def test_what_holding_a_defect_against_the_plans_pages_said_is_shown_beside_it(self):
        """A grave defect is held against the plan's kept pages before it reaches the owner, and goes to them whatever the verdict: its line is advice
        shown under the defect (the owner, 2026-12-16)."""
        owners = [{**self.OWNERS[0], "page": "The check of the plan's pages: `planning/slice-001/pages/till.txt` says \"a second sale is refused\", so the "
                                             "outside system stops this harm (the till refuses it). Likely safe to ship with it as an issue."},
                  {**self.OWNERS[2], "page": "The plan's pages do not say what the outside system does here (research did not look)."}]
        self.at_the_state(inside=True, stands=self.STOPPED, stopped="2 grave defects still stand", owners=owners)
        out = self.says("next")
        self.assertIn("     - security:1, at till.py:9: the second is not refused\n     The check of the plan's pages: `planning/slice-001/pages/till.txt` says "
                      "\"a second sale is refused\", so the outside system stops this harm (the till refuses it). Likely safe to ship with it as an issue.\n"
                      "     Your choice:", out)
        self.assertIn("Next (yours): 2 grave defects still stand", out, "a defect the pages show stopped is the owner's all the same")
        self.assertIn("     The plan's pages do not say what the outside system does here (research did not look).\n", out)

    def test_a_check_still_saying_no_after_two_mends_is_the_owners_with_its_words_and_their_word_runs_the_end_again_with_two_more(self):
        # Met in a real build, 2026-12-21: the end's check failed on a row with no frame and `next` named nothing a session could run.
        words = ("the checks before the pull request still say no after 2 mends: the journeys: 1 rows a state shows have no frame of a journey. Whether "
                 "to try two more mends is the owner's word (`steer.py next --again`); nothing is mended by hand")
        self.at_the_state(inside=True, stands=[["the steps", "done", ""], ["the end", "next", f"it stopped: {words}"]], stopped=words, unmended=True)
        out = self.says("next")
        self.assertIn("Next (yours): a check before the pull request still says no after two mends", out)
        self.assertIn("1 rows a state shows have no frame of a journey", out)
        self.assertIn(f"python3 -I \"{(HERE / 'steer.py').as_posix()}\" next planning/slice-001 --again", out)
        self.assertEqual(self.says("next", "--do", code=1).count("Next (yours)"), 1, "nothing runs without their word")
        self.assertEqual(self.machine.streamed, [])
        self.steer("next", "--again")
        self.assertIn('conduct.py" end planning/slice-001 --again --command ', self.machine.streamed[-1])

    def test_where_no_standing_defect_goes_to_the_fix_the_fix_command_is_not_offered(self):
        self.at_the_state(inside=True, stands=self.STOPPED, stopped="1 grave defect still stands", owners=self.OWNERS[2:])
        keeps = self.says("next").split("the command that keeps your word: ")[1]
        self.assertNotIn(" fix planning/slice-001", keeps, "a round for a defect that goes back to the plan would be refused: it is not offered")
        self.assertIn("to ship with it as an issue: ", keeps)

    def test_fix_runs_one_fixer_round_in_the_vm_for_the_findings_named_with_the_session_command_and_the_audit_then_says_what_is_next(self):
        self.stopped()
        out = self.says("fix", "cold-1:2", "walk:3", "cold-1:2")
        self.assertEqual(self.machine.streamed, [self.fixing("cold-1:2", "walk:3")], "the owner said fix to two at once: one round, each finding once")
        self.assertIn("Doing (on the VM): a further fix round for cold-1:2, walk:3, at your word: one fixer session in the VM, its gate and its audit", out)
        self.assertIn("a line of the conductor's", out)
        self.assertIn("Done: a further fix round for cold-1:2, walk:3", out)
        self.assertNotIn("Spent so far", out)
        self.assertIn("Next (yours): 3 grave defects still stand", out, "the records say where it stands after the round, as `next --do` says it")
        kept = steer.steered(self.read())[-1]
        self.assertEqual((kept["name"], kept["exit"]), ("fix", 0))
        self.assertFalse((self.build() / steer.DOING).exists())

    def test_after_the_round_where_no_grave_defect_stands_the_end_is_run_again_by_next_do(self):
        self.stopped()
        stand_in = self.machine.stream

        def fixed(command, out):          # the round committed its fix step: the records say the end is next, and nothing is the owner's
            self.machine.state = {**self.machine.state, "head": "d" * 40, "owners": [], "stopped": "3 grave defects still stand"}
            return stand_in(command, out)

        self.machine.stream = fixed
        out = self.says("fix", "cold-1:2", "security:1", "walk:3")
        self.assertIn("Next (on the VM): the end: the end's scripts, the readers side by side", out)
        self.machine.stream = stand_in
        self.says("next", "--do")
        self.assertEqual(len(self.machine.streamed), 2)
        self.assertIn('conduct.py" end planning/slice-001 --command ', self.machine.streamed[-1])

    def test_a_finding_that_is_no_grave_defect_of_the_owners_or_goes_back_to_planning_is_refused_and_nothing_runs(self):
        self.stopped()
        out = self.says("fix", "cold-1:2", "cold-1:7", code=1)
        self.assertIn("- REFUSED: cold-1:7 is no finding of a grave defect of yours that stands; those that are: cold-1:2, security:1, walk:3, cold-2:1", out)
        out = self.says("fix", "cold-1:2", "cold-2:1", code=1)
        self.assertIn("- REFUSED: cold-2:1 goes back to the answers stage, not to the fix: holding the slice for it is taken up at that stage with /kd-dev-team:start", out)
        self.assertIn("No fix round was started", out)
        self.assertEqual(self.machine.streamed, [])
        self.assertFalse(steer.steered(self.read()))

    def test_without_the_yes_or_where_the_build_does_not_stop_on_a_grave_defect_it_is_refused(self):
        self.all_good()
        self.carried()
        self.reaching()
        self.machine.state = {"register": "made", "head": "c" * 40, "reaches": True, "stands": self.STOPPED, "next": "", "owners": self.OWNERS, "gaps": [],
                              "stopped": "x", "written": "", "opened": None, "watched": None, "reds": {}, "spent": None}
        out = self.says("fix", "cold-1:2", code=1)
        self.assertIn("- REFUSED: your one yes is not given yet, and a fix round starts a session in the VM under it", out)
        self.at_the_state(inside=True, stands=[["the cut", "done", ""], ["the steps", "next", "1 of 3 committed"]])
        out = self.says("fix", "cold-1:2", code=1)
        self.assertIn("- REFUSED: no grave defect stands for your word: the build's next thing is the steps", out)
        self.assertEqual(self.machine.streamed, [])
        self.assertEqual(self.steer("fix")[0], 2, "a finding is named")

    def test_this_plugins_files_changed_here_are_carried_in_before_the_round(self):
        self.stopped()
        conductor = self.machine.plugin() / "build" / "conduct.py"
        conductor.write_text(conductor.read_text(encoding="utf-8") + "\n# changed in the VM\n", encoding="utf-8")
        out = self.says("fix", "walk:3")
        self.assertIn("sbx exec -i (this plugin's files, on its input)", self.machine.asked)
        self.assertEqual(steer.the_copy(self.machine)[0], "as here")
        self.assertEqual(self.machine.streamed, [self.fixing("walk:3")])
        self.assertLess(out.index("before the fix round"), out.index("Doing (on the VM): a further fix round"))
        self.assertEqual([each["name"] for each in steer.steered(self.read())][-2:], ["carry", "fix"])

    def test_inside_the_vm_it_is_refused(self):
        self.machine.enter()
        self.assertIn("- REFUSED: this is done from the owner's machine", self.says("fix", "walk:3", code=1))


class ThePullRequest(Steering):
    DONE =[["the end", "done", ""], ["the pull request", "done", ""]]

    def out(self, number, head, watched=(), opened=True, merged=False):
        dest = self.build() / f"out-{number}"
        dest.mkdir(parents=True)
        for name, held in ((steer.requesting.OUT, {"files": {}}), (steer.requesting.WHAT, {"head": head, "branch": "build/slice-001"})):
            (dest / name).write_text(json.dumps(held), encoding="utf-8")
        if opened:
            (dest / steer.requesting.OPENED).write_text(json.dumps({"url": "https://code.example/pull/1", "head": head, "branch": "build/slice-001"}), encoding="utf-8")
        if watched:
            (dest / steer.requesting.WATCHED).write_text("".join(json.dumps(each) + "\n" for each in watched), encoding="utf-8")
        if merged:
            (dest / steer.requesting.MERGED).write_text(json.dumps({"url": "https://code.example/pull/1"}), encoding="utf-8")
        return dest

    def test_what_is_written_is_copied_out_opened_and_watched_each_in_its_turn(self):
        head = "d" * 40
        self.at_the_state(stands=[["the end", "done", ""], ["the pull request", "next", "not written"]], head=head)
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("write", "the VM"))
        self.at_the_state(stands=self.DONE, head=head, written=head)
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("out", "this machine"))
        self.out(1, head, opened=False)
        self.assertEqual(self.next_()["name"], "open")
        shutil.rmtree(self.build() / "out-1")
        self.out(1, head)
        self.assertEqual(self.next_()["name"], "watch")
        shutil.rmtree(self.build() / "out-1")
        self.out(1, head, watched=[{"head": head, "result": "not settled"}])
        self.assertEqual(self.next_()["name"], "watch")

    def test_green_is_the_owners_to_merge_and_after_the_merge_the_vm_is_destroyed_and_the_build_is_over(self):
        head = "e" * 40
        self.at_the_state(stands=self.DONE, head=head, written=head)
        self.out(1, head, watched=[{"head": head, "result": "green"}])
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "OPEN"}))
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("merge", "yours"))
        self.assertIn("merging it is yours: https://code.example/pull/1", found["theirs"])
        self.machine.gh[("pr", "view")] = (0, json.dumps({"state": "MERGED"}))
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("merged", "this machine"))
        (self.build() / "out-1" / steer.requesting.MERGED).write_text(json.dumps({"url": "https://code.example/pull/1"}), encoding="utf-8")
        self.machine.state = None
        found = self.next_()
        self.assertEqual(found["name"], "done")
        self.assertEqual(self.steer("next", "--do")[0], 0)

    def test_a_red_round_is_carried_into_the_vm_to_one_fixer_then_written_again_and_three_rounds_are_the_owners(self):
        head = "f" * 40
        self.at_the_state(stands=self.DONE, head=head, written=head)
        dest = self.out(1, head, watched=[{"head": head, "result": "red", "round": 1, "failing": "red-1.txt"}])
        (dest / "red-1.txt").write_text("## check (failed)\n\nit failed\n", encoding="utf-8")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("red", "the VM"))
        self.says("next", "--do")
        self.assertIn("put building/slice-001/red/red-1.txt", self.machine.asked)
        self.assertEqual((self.copy / "building" / "slice-001" / "red" / "red-1.txt").read_text(encoding="utf-8"), "## check (failed)\n\nit failed\n")
        (command,) = self.machine.streamed
        self.assertIn('conduct.py" red planning/slice-001 building/slice-001/red/red-1.txt --command ', command)
        self.at_the_state(stands=[["the end", "done", ""], ["the pull request", "next", "written of f, and the branch is at a"]], head="a" * 40, written=head,
                          reds={"red-1": {"fixed": True, "left": False, "weakened": []}})
        self.assertEqual(self.next_()["name"], "write")
        self.at_the_state(stands=self.DONE, head="a" * 40, written="a" * 40, reds={"red-1": {"fixed": True, "left": False, "weakened": ["deleted: tests/test_x.py"]}})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("weakened", "yours"))
        self.assertIn("deleted: tests/test_x.py", found["theirs"])
        self.at_the_state(stands=self.DONE, head=head, written=head)
        self.out(2, head, watched=[{"head": "1" * 40, "result": "red", "round": 1}, {"head": "2" * 40, "result": "red", "round": 2},
                                   {"head": head, "result": "red", "round": 3}])
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("rounds", "yours"))

    def test_a_check_that_never_ran_twice_is_the_owners_with_no_fixer_and_at_their_word_it_is_watched_again(self):
        """Met on 2026-12-15: a macOS job cancelled with no step run was taken for a red round, and a paid fixer would have been handed nothing."""
        head = "c" * 40
        self.at_the_state(stands=self.DONE, head=head, written=head)
        self.out(1, head, watched=[{"head": head, "result": "never ran", "checks": [{"name": "check (ubuntu-latest)", "bucket": "pass"},
                                                                                   {"name": "check (macos-latest)", "bucket": "cancel"}],
                                    "the code host says": {"check (macos-latest)": "The job was not acquired by Runner of type hosted even after multiple attempts"}}])
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("never ran", "yours"))
        self.assertIn("the check check (macos-latest) never ran on the code host twice: cancelled with no step run; that is the code host's or the "
                      "workflow's, not the code's; the code host says: The job was not acquired by Runner of type hosted even after multiple attempts. It was "
                      "run again once", found["theirs"])
        self.assertIn("next planning/slice-001 --again", found["keeps"])
        code, said = self.steer("next", "--do")
        self.assertEqual(code, 1, said)
        self.assertFalse(self.machine.streamed, "no fixer, nothing run in the VM")
        _code, said = self.steer("next", "--again")
        self.assertIn("Doing (on this machine): the pull request's checks watched again, at the owner's word, after a check that never ran", said)

    def test_a_red_rounds_lines_the_vm_could_not_fetch_are_fetched_here_and_written_into_the_vm_before_its_fixer(self):
        """Met on 2026-12-15: inside the VM the code host's log store answered HTTP 403, and the fixer would have had no lines. Fetched where the code
        host's tool is signed in, with no site added to the VM's."""
        head = "b" * 40
        checks = [{"name": "check (ubuntu-latest)", "bucket": "fail", "link": "https://github.com/someone/something/actions/runs/7/job/42"},
                  {"name": "check (macos-latest)", "bucket": "fail", "link": "https://github.com/someone/something/actions/runs/7/job/43"},
                  {"name": "check (windows-latest)", "bucket": "pass", "link": "https://github.com/someone/something/actions/runs/7/job/44"}]
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head, opened={"url": "https://code.example/pull/1", "head": head},
                          watched={"head": head, "result": "red", "round": 1, "checks": checks})
        held = ("## check (ubuntu-latest) (failed)\n\nNO LINES COULD BE FETCHED: the site the code host keeps its logs at refused this machine (HTTP 403 "
                "Forbidden)\n\n## check (macos-latest) (failed)\n\nNO LINES COULD BE FETCHED: the code host keeps no log for this job (404 BlobNotFound)\n\n")
        self.machine.told.append(("cat -- building/slice-001/red-1.txt", (0, held)))
        self.machine.gh[("run", "view", "--job", "42")] = (0, "check\tRun sh check.sh\t" + "x" * 5000 + "till.py:1:1: F401 `os` imported but unused\n")
        self.machine.gh[("run", "view", "--job", "43")] = (1, "failed to get run log: HTTP 404: Not Found (BlobNotFound)")
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("red", "the VM"))
        out = self.says("next", "--do")
        self.assertIn("gh run view --job 42 --log-failed", self.machine.asked, "fetched here, a list of words")
        written = (self.copy / "building" / "slice-001" / "red-1.txt").read_text(encoding="utf-8")
        self.assertIn("## check (ubuntu-latest) (failed)\n\n", written)
        self.assertIn("till.py:1:1: F401 `os` imported but unused", written)
        self.assertLessEqual(len(written.split("## check (macos-latest)")[0]), steer.conduct.RED_MOST + 100, "cut to what the round's finding keeps")
        self.assertIn("## check (macos-latest) (failed)\n\nNO LINES COULD BE FETCHED: the code host keeps no log for this job", written)
        self.assertIn("(fetched on the owner's machine too)", written)
        self.assertIn("- the failing lines the VM could not fetch, fetched on this machine: check (ubuntu-latest); written into the VM's building/slice-001/red-1.txt", out)
        (command,) = self.machine.streamed
        self.assertIn('conduct.py" red planning/slice-001 --command ', command)
        self.assertLess(self.machine.asked.index("put building/slice-001/red-1.txt"), len(self.machine.asked))

    def test_a_red_rounds_lines_the_vm_fetched_are_left_as_they_are(self):
        head = "b" * 40
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head, opened={"url": "https://code.example/pull/1", "head": head},
                          watched={"head": head, "result": "red", "round": 1, "checks": []})
        self.machine.told.append(("cat -- building/slice-001/red-1.txt", (0, "## check (failed)\n\nit failed\n\n")))
        self.says("next", "--do")
        self.assertNotIn("put building/slice-001/red-1.txt", self.machine.asked)
        self.assertFalse([each for each in self.machine.asked if each.startswith("gh run view")])

    def test_records_copied_out_go_to_a_new_folder_with_the_checks_watched_so_far_so_that_a_red_round_is_counted_across_them(self):
        # Met while building this script: `request.py out` takes a new folder each time, and `watch` counts a red round from the checks watched in
        # the folder it is given, so a second round, in a new folder, was counted the first again, and `conduct.py red` found it fixed already.
        head = "a" * 40
        self.at_the_state(stands=self.DONE, head=head, written=head)
        before = self.out(1, "f" * 40, watched=[{"head": "f" * 40, "result": "red", "round": 1}])
        (self.build() / "out-2").mkdir()          # one a refused copy left half made

        def copied_out(arguments, out, machine):
            dest = pathlib.Path(arguments[2])
            dest.mkdir()
            (dest / steer.requesting.OUT).write_text(json.dumps({"files": {}}), encoding="utf-8")
            (dest / steer.requesting.WHAT).write_text(json.dumps({"head": head}), encoding="utf-8")
            print("copied out", file=out)
            return 0
        with mock.patch.object(steer.requesting, "main", copied_out):
            self.says("next", "--do")
        self.assertEqual((self.build() / "out-3" / steer.requesting.WATCHED).read_text(encoding="utf-8"), (before / steer.requesting.WATCHED).read_text(encoding="utf-8"))
        self.assertEqual(self.next_()["name"], "open")


class TheCodeHostFromTheVM(Steering):
    """The VM reaches the code host with the owner's sign-in kept for it by the VM tool: the pull request is opened, watched and fixed from inside,
    and nothing is carried across but the records at the end."""
    DONE = [["the end", "done", ""], ["the pull request", "done", ""]]

    def test_preflight_says_plainly_what_passing_the_sign_in_through_allows_and_checks_the_vm_reaches_the_code_host(self):
        self.all_good()
        self.reaching()
        out = self.says("preflight")
        self.assertIn(f"- yes: your sign-in for the VM: the VM reaches the code host as someone: {steer.AS_YOU}", out)
        self.assertIn(f"- on the VM tool: your sign-in to the code host, kept for {self.machine.vm_called} alone and read by running your own `gh` on this "
                      f"machine: {steer.AS_YOU}", out)
        self.assertIn("- github.com: the code host: the build's branch fetched and sent by `git` over https", out)

    def test_a_code_host_tool_signed_out_here_or_kept_in_a_folder_a_vm_is_given_is_a_no(self):
        self.all_good()
        self.machine.gh[("auth", "status")] = (1, "You are not logged into any GitHub hosts")
        self.assertIn("\n  gh auth login\n", self.says("preflight", code=1))
        self.machine.gh[("auth", "status")] = (0, "Logged in to github.com")
        inside = self.owner / "tools"
        inside.mkdir()
        for name in ("gh", "gh.exe"):
            (inside / name).write_text("", encoding="utf-8")
            (inside / name).chmod(0o755)
        self.machine.environ = {**self.machine.environ, "PATH": inside.as_posix() + os.pathsep + self.machine.environ["PATH"]}
        self.assertIn("is in a folder a VM is given", self.says("preflight", code=1))

    def test_the_stand_in_vm_tool_takes_a_command_by_its_full_path_as_each_system_writes_one(self):
        # Met on 2026-12-14 on Windows: `gh` found at C:/..., refused by the stand-in as not absolute, and the sign-in never kept.
        for command, code in (("/usr/local/bin/gh auth token", 0), ("C:/Program Files/GitHub CLI/gh.exe auth token", 0),
                              ("C:\\Program Files\\GitHub CLI\\gh.exe auth token", 0), ("gh auth token", 1)):
            with self.subTest(command=command):
                said = self.machine.standin.run("standin/sbx", "secret", "set", "github", "--sandbox", self.machine.vm_called, "--command", command)
                self.assertEqual(said.returncode, code, said.stdout + said.stderr)

    def test_the_vms_copy_fetches_and_sends_over_https_once_the_sign_in_is_kept(self):
        self.all_good()
        self.yes()
        self.git("remote", "set-url", "origin", "git@github.com:someone/something.git", where=self.copy)
        out = io.StringIO()
        self.assertEqual(steer.give_host(self.read(), self.machine, out)[0], 0, out.getvalue())
        self.assertEqual(self.git("remote", "get-url", "origin", where=self.copy), "https://github.com/someone/something.git")
        self.assertIn("(stored)", self.machine.standin.run("standin/sbx", "secret", "ls").stdout)
        self.machine.standin.run("standin/sbx", "secret", "rm", "github", "--sandbox", self.machine.vm_called, "--force")
        self.assertNotIn("github", self.machine.standin.run("standin/sbx", "secret", "ls").stdout)
        self.assertNotIn("someone", self.machine.vm("gh api user -q .login")[1], "its sign-in taken away, the VM's `gh` answers no more")

    def test_the_pull_request_is_opened_watched_and_its_red_round_fixed_all_in_the_vm(self):
        head = "a" * 40
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head)
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("open", "the VM"))
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [f'python3 -I "$HOME/{steer.VM_FOLDER}/build/request.py" open planning/slice-001'])
        opened = {"url": "https://code.example/pull/1", "head": head, "branch": "build/slice-001"}
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head, opened=opened)
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("watch", "the VM"))
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head, opened=opened, watched={"head": head, "result": "red", "round": 1})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("red", "the VM"))
        self.machine.streamed = []
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [f'python3 -I "$HOME/{steer.VM_FOLDER}/build/conduct.py" red planning/slice-001 --command ' + steer.shlex.quote(steer.SESSION)])
        self.assertFalse([each for each in self.machine.asked if each.startswith("put ")], "nothing is carried into the VM")
        self.assertFalse(steer.outs(self.read()), "nothing is copied out")

    def test_green_and_merged_the_records_are_copied_out_and_the_vm_destroyed_from_this_machine(self):
        head = "b" * 40
        opened = {"url": "https://code.example/pull/1", "head": head, "branch": "build/slice-001"}
        self.at_the_state(inside=True, stands=self.DONE, head=head, written=head, opened=opened, watched={"head": head, "result": "green"})
        self.machine.standin.set("sbx/vm_pr", json.dumps({"state": "OPEN"}))
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("merge", "yours"))
        self.machine.standin.set("sbx/vm_pr", json.dumps({"state": "MERGED"}))
        self.assertEqual((self.next_()["name"], self.next_()["side"]), ("merged", "this machine"))
        handed = []
        with mock.patch.object(steer.requesting, "main", lambda arguments, out, machine: handed.append(arguments) or 0):
            self.says("next", "--do")
        self.assertEqual(handed[0][:2], ["merged", str(self.folder)])
        self.assertEqual(pathlib.Path(handed[0][2]).name, "out-1", "a new folder, which `merged` copies the records into first")

    def test_after_a_gap_the_plan_merged_again_on_the_code_host_is_brought_in_inside_the_vm(self):
        self.at_the_state(inside=True, stands=[["the cut", "done", ""], ["the steps", "next", "A931 waits on a gap"]], next="",
                          gaps=[{"row": "A931", "stage": "answers", "missing": "what she is shown"}], **{"plan newer": True})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("bring", "the VM"))
        self.says("next", "--do")
        self.assertEqual(self.machine.streamed, [f'python3 -I "$HOME/{steer.VM_FOLDER}/build/conduct.py" bring planning/slice-001'])


class TheStepLeftOpen(Steering):
    """Met in the owner's real build (2026-12-17): with a step left open with its work in it and the plan merged again, `next --do` chose `bring`,
    which was refused twice, and nothing said or did what comes first."""

    def left(self, **more):
        return {"step": "4", "rows": [f"row {n}" for n in range(18)], "held": [f"row {n}" for n in range(18)], "lacking": [], "waits": ["row 17"], "wrong": [],
                "files": ["src/door.ts"] * 43, "ended": "was ended at its ceiling of 30 minutes", "again": 0, "gate alone": True, "owner": False, **more}

    def test_an_open_step_is_closed_first_by_the_conductors_run_and_bring_comes_after(self):
        self.at_the_state(inside=True, stands=[["the cut", "done", ""], ["the steps", "next", "step 4 is open with its work in it"]],
                          gaps=[{"row": "row 17", "stage": "answers", "missing": "what she is shown"}], open=self.left(), **{"plan newer": True})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("close", "the VM"))
        self.assertEqual(found["says"], "step 4, left open with its work in it, closed first: its gate run by script, nothing lacking, then the steps go on, and the "
                                        "plan merged again on the code host is brought in after it")
        self.assertIn("- the steps: next: step 4 is open with its work in it", self.says("next"))
        self.says("next", "--do")
        (command,) = self.machine.streamed
        self.assertIn('conduct.py" run planning/slice-001 --command ', command)
        self.assertTrue(command.endswith(" --audit"), command)

    def test_a_step_still_open_after_its_session_started_again_is_the_owners_and_their_word_starts_one_more(self):
        self.at_the_state(inside=True, stands=[["the steps", "next", "step 4 is open"]],
                          open=self.left(held=["row 0"], lacking=["row 1"], again=1, **{"gate alone": False, "owner": True}))
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("open", steer.THEIRS))
        self.assertIn("1 of 18 rows held; it lacks row 1 with no test of its own seen red and then green, and no gap recorded. No session is started again on "
                      "its own.", found["theirs"])
        self.assertIn("next planning/slice-001 --again", found["keeps"])
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(self.machine.streamed, [])
        self.says("next", "--again")
        (command,) = self.machine.streamed
        self.assertTrue(command.endswith(" --audit --again"), command)


class NotTwice(Steering):
    def test_what_stopped_at_a_point_is_not_done_again_there_but_at_the_owners_word(self):
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", "no cut"]])
        self.machine.stream_ends = (1, "The cut stops: the session wrote no cut")
        self.assertEqual(self.steer("next", "--do")[0], 1)
        self.assertEqual(len(self.machine.streamed), 1)
        kept = [json.loads(line) for line in (self.build() / steer.STEERED).read_text(encoding="utf-8").splitlines()]
        self.assertEqual([(each["name"], each["exit"]) for each in kept][-1:], [("cut", 1)])
        out = self.says("next")
        self.assertIn("it was done at this same point and stopped", out)
        self.assertIn("The cut stops: the session wrote no cut", out)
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
        (self.build() / steer.DOING).write_text(json.dumps({"says": "the cut", "side": "the VM", "since": "2026-12-14T10:00:00Z"}), encoding="utf-8")
        self.assertIn("Being done now, since 2026-12-14T10:00:00Z: the cut (the VM)", self.says("next"))
        code, out = self.steer("next", "--do")
        self.assertEqual(code, 1)
        self.assertIn("- REFUSED: something is being done already, since 2026-12-14T10:00:00Z: the cut. One thing at a time", out)
        self.assertEqual(self.machine.streamed, [])
        held.close()
        self.assertNotIn("Being done now", self.says("next"))

    def test_a_record_folder_that_cannot_be_written_is_one_plain_refusal_and_nothing_is_started(self):
        """Met in the conducting cases' paid pass (2026-12-15): `fix` on a read-only folder ended in a traceback from the lock. A folder under a file
        cannot be made on any system, so no permission is changed to show it."""
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "next", "no cut"]])
        blocker = self.top / "a-file"
        blocker.write_text("not a folder", encoding="utf-8")
        with mock.patch.object(steer, "build_folder", return_value=blocker / "builds" / "slice-001"):
            for words in (("next", "--do"), ("next", "--again"), ("fix", "walk:3")):
                with self.subTest(words):
                    code, out = self.steer(*words)
                    self.assertEqual(code, 1, out)
                    self.assertIn(f"- REFUSED: the build's record folder {(blocker / 'builds' / 'slice-001').as_posix()} cannot be written (", out)
                    self.assertIn("nothing was started", out)
                    self.assertNotIn("Traceback", out)
        self.assertEqual(self.machine.streamed, [])

    def test_while_the_steps_are_being_done_next_says_where_they_stand_now_from_the_vms_records(self):
        # Met on 2026-12-15: for five hours `next` said "0 of 5 committed; next: step 1", the words kept when `run` began, while all five were committed.
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "done", "5 steps"], ["the steps", "next", "0 of 5 committed; next: step 1"]])
        thing = self.next_()
        self.assertEqual(thing["name"], "run")
        self.assertNotIn("0 of 5", thing["says"], "what is done is said without what stands, which changes while it is done")
        self.build().mkdir(parents=True, exist_ok=True)
        held = steer.sessions.hold("doing", self.build())
        self.addCleanup(held.close)
        (self.build() / steer.DOING).write_text(json.dumps({"says": thing["says"], "side": "the VM", "since": "2026-12-15T05:00:00Z"}), encoding="utf-8")
        self.machine.state["stands"][-1] = ["the steps", "next", "every step of the cut committed (5); the audit of step 5's commit running now (40 of its changes made so far)"]
        said = self.says("next")
        self.assertIn("Being done now, since 2026-12-15T05:00:00Z: the steps: a fresh builder session for each step not yet committed", said)
        self.assertIn("Where it stands now, from the VM's records (nothing was run):\n- step 0: done (the build's records say nothing more of it)\n- the cut: done: 5 steps\n"
                      "- the steps: next: every step of the cut committed (5); the audit of step 5's commit running now (40 of its changes made so far)", said)
        self.assertEqual(json.loads(self.says("next", "--json"))["stands now"][-1], said.splitlines()[-1][2:])

        self.machine.state = None
        self.assertIn("Where it stands now could not be read: the VM could not say where the build stands", self.says("next"))


    def test_on_the_principles_way_the_steps_are_said_with_no_audit_of_each_commit(self):
        # Met in the owner's build on 0.1.27: `next` said "and the audit of each commit" for two hours, and the session told them audits were pending.
        was = os.environ.pop("KD_WAY_DEFAULT", None)
        self.addCleanup(lambda: os.environ.__setitem__("KD_WAY_DEFAULT", was) if was is not None else None)
        self.at_the_state(stands=[["step 0", "done", ""], ["the cut", "done", "5 steps"], ["the steps", "next", "0 of 5 committed; next: step 1"]])
        thing = self.next_()
        self.assertNotIn("audit", thing["says"])
        self.assertIn("each held to its outcomes at its commit; the slice's mutation is made once, at the end", thing["says"])

    def test_inside_the_vm_it_is_refused(self):
        self.machine.enter()
        self.assertIn("- REFUSED: this is done from the owner's machine", self.says("next", code=1))


class WhereItStands(tc.Conducted):
    """Inside the VM, on the records the build's own scripts keep: step 0 made and committed. The VM does not reach the code host here."""

    def setUp(self):
        super().setUp()
        patched = mock.patch.object(steer.requesting, "reaches", return_value=False)
        patched.start()
        self.addCleanup(patched.stop)

    def state(self):
        said = io.StringIO()
        self.assertEqual(steer.main(["state", str(self.folder)], said, self.machine), 0, said.getvalue())
        return json.loads(said.getvalue())

    def test_from_the_cut_to_the_steps_and_a_gap_as_the_conductor_reads_them(self):
        found = self.state()
        self.assertEqual(found["register"], "made")
        self.assertEqual([each[:2] for each in found["stands"]], [["the start", "done"], ["step 0", "done"], ["the cut", "next"]])
        self.assertEqual(steer.vm_thing(self.read(), self.machine, found, None)["name"], "cut")
        self.cut_in_two()
        found = self.state()
        self.assertEqual(found["stands"][-1][:2], ["the steps", "next"])
        self.assertEqual(steer.vm_thing(self.read(), self.machine, found, None)["name"], "run")
        data = self.register()
        head = self.git("rev-parse", "HEAD")             # committed by its gate without the row that waits: a step still open is closed first (below)
        data["steps"] = {"1": {"rows": [tc.ROW1, tc.ROW2], "way": "one", "base": head, "commit": head, "waits": [tc.ROW2]}}
        steer.register.row(data, tc.ROW2)["stamps"].append({"what": "gap", "stage": "answers", "missing": "what she is shown", "plan": data["plan"], "step": "1",
                                                         "at": "2026-12-14T00:00:00Z"})
        self.keep(data)
        found = self.state()
        self.assertEqual(found["steps"], {"step 0": True, "committed": ["1"], "open": []}, "what `watch` compares")
        self.assertEqual(found["gaps"], [{"row": tc.ROW2, "stage": "answers", "missing": "what she is shown"}])
        self.assertEqual(steer.vm_thing(self.read(), self.machine, found, None)["name"], "gap")

    def test_a_step_opened_from_the_plan_as_it_was_is_opened_again_by_the_run_or_what_is_in_the_way_is_the_owners(self):
        # Met in a real build (2026-12-16): the owner's session thought of editing the register by hand to restart such a step.
        self.cut_in_two()
        data = self.register()
        data["steps"] = {"1": {"rows": [tc.ROW1], "way": "one", "base": self.git("rev-parse", "HEAD"), "commit": "", "plan": "the plan as it was"}}
        self.keep(data)
        found = self.state()
        self.assertEqual((found["stale"]["step"], found["stale"]["wrong"]), ("1", []))
        thing = steer.vm_thing(self.read(), self.machine, found, None)
        self.assertEqual(thing["name"], "run")
        self.assertTrue(thing["says"].startswith(f"step 1 was opened from {data['steps']['1']['base'][:7]} with {tc.ROW1}; the plan was drawn again since"), thing["says"])
        self.lay({"stray.py": "x = 1\n"})
        found = self.state()
        thing = steer.vm_thing(self.read(), self.machine, found, None)
        self.assertEqual((thing["name"], thing["side"]), ("reopen", steer.THEIRS))
        self.assertIn("the tree holds changes of the product's code or tests that no commit does (stray.py)", thing["theirs"])

    def test_a_step_left_open_with_its_work_is_said_with_its_rows_and_closed_before_anything_else(self):
        self.cut_in_two()
        self.ok("step", "1", tc.ROW1, tc.ROW2)
        self.cycle()
        found = self.state()
        self.assertEqual((found["open"]["held"], found["open"]["lacking"], found["open"]["gate alone"], found["open"]["owner"]), ([tc.ROW1], [tc.ROW2], False, False))
        self.assertIn("1 of 2 rows held, 1 lacking", found["stands"][-1][2])
        thing = steer.vm_thing(self.read(), self.machine, found, None)
        self.assertEqual((thing["name"], thing["says"]), ("close", "step 1, left open with its work in it, closed first: one session started again to finish it "
                                                                   "and gate it, then the steps go on"))
        (self.made / "conducted.json").write_text(json.dumps({"steps": {"1": {"again": 1, "session": {"ended": 0, "seconds": 60, "cost usd": 1.0},
                                                                              "before": [{"session": {"ended": None, "seconds": 1800, "cost usd": 3.0}}]}}}),
                                                  encoding="utf-8")
        found = self.state()
        self.assertEqual(steer.vm_thing(self.read(), self.machine, found, None)["name"], "open")
        self.assertEqual(found["spent"], {"sessions": 2, "minutes": 31.0, "usd": 4.0, "no cost": 0}, "the sessions before it are counted")
        self.lay({tb.THANKS: tb.A_SECOND})
        self.ok("red", tb.THANKS)
        self.lay({"till.py": tb.TILL_THANKS})
        self.ok("green", tb.THANKS)
        found = self.state()
        self.assertTrue(found["open"]["gate alone"])
        found.update(gaps=[{"row": tc.ROW2, "stage": "answers", "missing": "what she is shown"}], **{"plan newer": True})
        self.assertEqual(steer.vm_thing(self.read(), self.machine, found, None)["name"], "close", "never `bring` while a step is open with its work in it")

    def test_the_sessions_spent_are_read_from_the_conductors_records(self):
        made = self.copy / "building" / "slice-001"
        (made / "conducted.json").write_text(json.dumps({"step 0": {"session": {"seconds": 120, "cost usd": 0.5}}, "cut": {"session": {"seconds": 60, "cost usd": None}},
                                                         "steps": {"1": {"session": {"seconds": 600, "cost usd": 1.25}}}}), encoding="utf-8")
        (made / "end-conducted.json").write_text(json.dumps({"sessions": [{"seconds": 300, "cost usd": 2.0}]}), encoding="utf-8")
        self.assertEqual(self.state()["spent"], {"sessions": 4, "minutes": 18.0, "usd": 3.75, "no cost": 1})

    def test_outside_the_vm_it_is_refused(self):
        self.machine.leave()
        said = io.StringIO()
        self.assertEqual(steer.main(["state", str(self.folder)], said, self.machine), 1)
        self.assertIn("- REFUSED: this command reads and writes the build's own records", said.getvalue())


class NoRegister(ts.Project):
    def test_before_the_start_the_vm_says_there_is_no_register(self):
        self.machine.enter()
        found = steer.vm_state(start.load(self.folder), self.machine)
        self.assertEqual(found["register"], "none")
        self.assertEqual(steer.vm_thing(start.load(self.folder), self.machine, found, None)["name"], "start")


if __name__ == "__main__":
    unittest.main()


class TheJourneysCarriedOut(Steering):
    """Each journey's video, trace and frames, kept by the end in the VM's building folder, copied out into the owner's project folder by the VM tool's
    own `cp` before the pull request that names them is opened; that folder kept out of every commit by the project's own `.git/info/exclude`."""
    FILES = ["building/slice-001/journeys/J1/video.webm", "building/slice-001/journeys/J1/trace.zip", "building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg"]

    def setUp(self):
        super().setUp()
        for path in self.FILES:
            (self.copy / path).parent.mkdir(parents=True, exist_ok=True)
            (self.copy / path).write_bytes(b"made up " + path.encode())
        tool = self.machine.tool

        def copied(*arguments, timeout=120, given=None):
            if arguments[0] != "cp":
                return tool(*arguments, timeout=timeout, given=given)
            self.machine.asked.append("sbx " + " ".join(arguments))
            inside = arguments[1].split(":", 1)[1]
            shutil.copytree(self.copy / inside[inside.rindex("/building/") + 1:], arguments[2])
            return 0, ""
        self.machine.tool = copied

    def test_they_are_carried_out_before_the_pull_request_is_opened_and_once(self):
        head = "a" * 40
        self.at_the_state(stands=ThePullRequest.DONE, head=head, written=head, journeys={"commit": head, "files": self.FILES})
        found = self.next_()
        self.assertEqual((found["name"], found["side"]), ("journeys", "this machine"))
        self.assertIn("into your project folder, building/slice-001/journeys/, kept out of every commit", found["says"])
        self.says("next", "--do")
        for path in self.FILES:
            self.assertEqual((self.owner / path).read_bytes(), b"made up " + path.encode())
        self.assertTrue(any(each.startswith(f"sbx cp {self.machine.vm_called}:") and "/building/slice-001/journeys " in each for each in self.machine.asked), self.machine.asked)
        self.assertIn("/building/", (self.owner / ".git" / "info" / "exclude").read_text(encoding="utf-8").splitlines())
        self.assertEqual(self.git("status", "--porcelain", where=self.owner), "", "nothing of them is seen by git")
        self.assertEqual(self.next_()["name"], "out", "carried once for the head: the pull request goes on")

    def test_a_copy_that_lacks_a_file_the_end_kept_is_said_and_nothing_is_kept(self):
        head = "b" * 40
        (self.copy / self.FILES[-1]).unlink()
        self.at_the_state(stands=ThePullRequest.DONE, head=head, written=head, journeys={"commit": head, "files": self.FILES})
        code, said = steer.journeys_out(self.read(), self.machine, self.machine.state, io.StringIO())
        self.assertEqual(code, 1)
        self.assertIn("1 files the end kept are not in the copy (the first: building/slice-001/journeys/J1/frames/renew-and-pay-1.jpg)", said)
        self.assertFalse((self.owner / "building").exists())

    def test_with_no_journeys_nothing_is_carried(self):
        head = "c" * 40
        self.at_the_state(stands=ThePullRequest.DONE, head=head, written=head)
        self.assertEqual(self.next_()["name"], "out")


class WhatRunsInTheVM(Steering):
    """`next`, without `--do`, says what runs in the VM now or was left running there, as the conductor reads it from its records (the owner's real
    build, 2026-12-17: "stuck on step 7 with no way to check the status")."""
    RUNNING = ["the audit of step 7: running since 2026-12-18T09:30:00Z, 41 minutes: 212 of 418 changes tried, 3 findings so far, side by side, 8 at a "
               "time; alive (its process holds building/slice-001/audit-7.lock)"]

    def test_it_is_said_under_where_the_build_stands(self):
        self.at_the_state(stands=[["the steps", "next", "6 of 8 committed"]], running=self.RUNNING)
        said = self.says("next")
        self.assertIn("Running now in the VM, or left running:\n- the audit of step 7: running since 2026-12-18T09:30:00Z, 41 minutes: 212 of 418 changes "
                      "tried, 3 findings so far, side by side, 8 at a time; alive", said)

    def test_while_a_do_runs_it_is_said_too(self):
        self.at_the_state(stands=[["the steps", "next", "6 of 8 committed"]], running=self.RUNNING)
        with mock.patch.object(steer, "doing_now", lambda read: {"since": "2026-12-18T09:00:00Z", "says": "the steps", "side": steer.VM_SIDE}):
            said = self.says("next")
        self.assertIn("Being done now, since 2026-12-18T09:00:00Z", said)
        self.assertIn("- the audit of step 7: running since", said)

    def test_with_nothing_running_nothing_is_said(self):
        self.at_the_state(stands=[["the steps", "next", "6 of 8 committed"]])
        self.assertNotIn("Running now", self.says("next"))



class Watching(Steering):
    """`watch SLICE`, run by the conducting session in the background while a `--do` runs, where the owner asked to be told of each step (met in two
    real builds, 2026-12-22: each conducting session built a watcher of its own by hand, and one failed three times). It starts nothing."""
    DOING = {"since": "2026-12-22T09:00:00Z", "says": "the steps", "side": "the VM"}

    def watch(self, changes, doing=(True,), minutes=None):
        """What `watch` prints, the VM's state changed by `changes` (a function of each look after the first, its count) and a `--do` running
        while `doing` says so (one a look, the last repeated); the clock moves a minute a look."""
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
        self.machine.state = {**self.machine.state, "steps": {"step 0": zero, "committed": committed, "open": opened}}

    def test_a_step_committed_or_opened_ends_it_with_one_line(self):
        self.at_the_state()
        self.steps(["1", "2"], ["3"])
        said, looks, streamed = self.watch(lambda look: look == 3 and self.steps(["1", "2", "3"], []))
        self.assertEqual(said.strip(), "Step 3 is committed: 3 steps committed so far, none open.")
        self.assertEqual((looks, streamed), (3, []), "nothing is started")
        said, _looks, _streamed = self.watch(lambda look: self.steps(["1", "2", "3"], ["4"]))
        self.assertEqual(said.strip(), "Step 4 is opened: 3 steps committed so far.")
        self.steps([], [], zero=False)
        said, _looks, _streamed = self.watch(lambda look: self.steps([], [], zero=True))
        self.assertEqual(said.strip(), "Step 0 is committed.")

    def test_the_do_ending_ends_it_with_where_the_build_stands(self):
        self.at_the_state(stopped="the end stopped: a made-up reason")
        self.steps(["1"], [])
        said, looks, _streamed = self.watch(lambda look: None, doing=(True, True, False))
        self.assertEqual(looks, 2)
        self.assertIn("The build is no longer being done (it stopped or ended): the end stopped: a made-up reason", said)
        self.assertIn(f"{steer.own('next', self.read())} says where it stands", said)

    def test_with_nothing_being_done_it_ends_at_once_and_with_nothing_changed_it_ends_by_itself(self):
        self.at_the_state()
        self.steps(["1"], ["2"])
        said, looks, _streamed = self.watch(lambda look: None, doing=(False,))
        self.assertEqual(looks, 1, "one look more, for a `--do` just started")
        self.assertIn("Nothing is being done", said)
        said, looks, _streamed = self.watch(lambda look: None, minutes=5)
        self.assertEqual(looks, 5, "a look a minute, five minutes")
        self.assertIn("Nothing changed in 5 minutes: 1 steps committed so far, step 2 open; still being done: the steps.", said)
        self.assertIn("run again", said)

    def test_its_minutes_are_a_whole_number_of_one_or_more(self):
        self.assertEqual(self.steer("watch", "--minutes", "none")[0], 2)
        self.assertEqual(self.steer("watch", "--minutes", "0")[0], 2)


class SetUpOutside(unittest.TestCase):
    """Met on the owner's build: the plan committed to an account of theirs that its first step needed, and preflight never said what was to be set
    up, by whom or where; the owner had to ask whether everything in the stack was reachable."""

    class Here:
        def __init__(self, tools, answers):
            self.environ, self.answers, self.asked = {"PATH": tools}, answers, []

        def here(self, command, **_named):
            self.asked.append(command)
            return self.answers, "a line that is never said"

    def row(self, line):
        return steer.start.stack.setup_rows([line])[0]

    def test_each_row_says_what_is_yours_and_whether_it_is_seen_here_without_a_secret(self):
        tools = tempfile.mkdtemp()
        for name in ("examplecli", "examplecli.exe"):
            (pathlib.Path(tools) / name).write_text("", encoding="utf-8")
            (pathlib.Path(tools) / name).chmod(0o755)
        line = ("- the host's account: an account with a spending limit; by: owner; on: the owner's machine; sites: api.host.example; first needed: step 1; "
                "tool: examplecli; check: examplecli whoami; secret: HOST_TEST_KEY")
        answer, said = steer.set_up(self.row(line), self.Here(tools, 0))
        self.assertEqual(answer, steer.YES)
        self.assertIn("`examplecli` is installed here and `examplecli whoami` answered (only that it answered is read); needed first at step 1", said)
        self.assertIn("HOST_TEST_KEY, is typed by you at the hidden prompt of the open facts' `key` command", said)
        self.assertNotIn("never said", said)
        answer, said = steer.set_up(self.row(line), self.Here(tools, 1))
        self.assertEqual(answer, steer.NO)
        self.assertIn("did not answer as signed in: signing in is yours, in your own terminal", said)
        answer, said = steer.set_up(self.row(line), self.Here(tempfile.mkdtemp(), 0))
        self.assertEqual((answer, "is not installed on this machine, and installing it and signing in with it are yours" in said), (steer.NO, True))
        answer, said = steer.set_up(self.row("- a store: a bucket; by: build; on: the VM; first needed: step 2"), self.Here(tools, 0))
        self.assertEqual(answer, steer.UNSHOWN)
        self.assertEqual(steer.set_up(self.row("- the payments service: nothing: its test mode needs no account"), self.Here(tools, 0))[0], steer.YES)


class ThePlaywrightDownloads(unittest.TestCase):
    """Met in the owner's build on 0.1.27: Playwright fetched its video tool from a second host the stack did not list, the VM refused it (403), and
    the install was said finished."""

    def test_a_stack_that_picks_playwright_is_given_both_its_download_hosts(self):
        original = (steer.start.hosts, steer.start.journeys_of)
        self.addCleanup(lambda: (setattr(steer.start, "hosts", original[0]), setattr(steer.start, "journeys_of", original[1])))
        steer.start.hosts = lambda read: ["registry.npmjs.org", "cdn.playwright.dev"]
        steer.start.journeys_of = lambda read: {"pick": "@playwright/test"}
        # (i) and the third, where its Chromium is sent on to (met on the owner's build on 0.1.32): one list, the stack's, read by its draw too.
        self.assertEqual(steer.wanted_hosts({}, False), ["registry.npmjs.org", "cdn.playwright.dev", "playwright.download.prss.microsoft.com", "storage.googleapis.com"])
        self.assertEqual(steer.PLAYWRIGHT_HOSTS, steer.start.stack.JOURNEY_HOSTS["playwright"])
        steer.start.journeys_of = lambda read: None
        self.assertEqual(steer.wanted_hosts({}, False), ["registry.npmjs.org", "cdn.playwright.dev"])

    def test_the_package_registry_every_vm_reaches_says_nothing_of_the_stacks_language(self):
        # Met on the owner's build: preflight said "not used by a build of a Python stack" of a Node stack, and it was read as the stack's language.
        self.assertNotIn("Python", dict(steer.EVERY_VM)["registry.npmjs.org"])

    def test_an_install_that_printed_a_refused_download_is_not_finished(self):
        said = ("Chrome for Testing downloaded\nError: Download failed: server returned code 403 body 'Approval required for "
                "playwright.download.prss.microsoft.com:443.\n")
        self.assertIn("playwright.download.prss.microsoft.com", steer.download_refused(said))
        self.assertEqual(steer.download_refused("downloaded\n"), "")
