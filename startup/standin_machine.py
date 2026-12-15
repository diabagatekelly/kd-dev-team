"""A made-up machine for the startup scripts' tests: which tools it has and what they answer.

The scripts see only the stand-ins in `standin/` and a short list of ordinary utilities,
so a tool the test did not ask for is missing whatever the real machine has installed.
"""
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
SH = shutil.which("sh") or shutil.which("bash")
UTILITIES = ("sh awk sed grep head tail tr cat git sort wc basename dirname mkdir rm mv ls cut "
             "printf test cksum find xargs cp mktemp python3").split()
LOCKS = ["browser.enabled", "claude.chrome", "claude.remoteControl",
         "clipboard.imagePaste", "clipboard.textCopy"]
DEFAULT_HOSTS = ["api.anthropic.com", "api.github.com", "claude.ai", "github.com", "platform.claude.com", "registry.npmjs.org"]
_farm = None


def _utilities_path():
    """The directories holding the ordinary utilities and nothing a test stands in for."""
    global _farm
    if os.name == "nt":
        # Python too: the scripts that read a file of the user's and an audit record run it, by either of its names.
        return [*(str(pathlib.Path(shutil.which(tool)).parent) for tool in ("sh", "git")), str(pathlib.Path(sys.executable).parent)]
    if _farm is None:
        _farm = pathlib.Path(tempfile.mkdtemp(prefix="startup-utilities-"))
        for tool in UTILITIES:
            found = shutil.which(tool)
            if found:
                (_farm / tool).symlink_to(found)
    return [str(_farm)]


class Machine:
    """macOS 15.1 on Apple silicon with nothing installed, until the test says otherwise."""

    def __init__(self, case):
        self.root = pathlib.Path(tempfile.mkdtemp(prefix="startup-test-")).resolve()
        case.addCleanup(shutil.rmtree, self.root, True)
        self.bin, self.state = self.root / "bin", self.root / "state"
        self.project, self.data = self.root / "project", self.root / "data"
        for folder in (self.bin, self.state, self.project, self.data):
            folder.mkdir()
        self.system("Darwin", "arm64", macos="15.1")

    def system(self, kernel, arch, release="24.1.0", macos=None, os_release=None):
        self.have("uname")
        self.set("sys/kernel", kernel)
        self.set("sys/arch", arch)
        self.set("sys/release", release)
        for name in ("sw_vers",):
            (self.bin / name).unlink(missing_ok=True)
        if macos:
            self.have("sw_vers")
            self.set("sys/macos", macos)
        self.set("sys/os-release", os_release or "")

    def have(self, *tools):
        for tool in tools:
            shutil.copy(HERE / "standin" / tool, self.bin / tool)
            (self.bin / tool).chmod(0o755)

    def vm_tool(self, signed_in=True, locks_off=(), vms=(), deny_by_default=True, hosts=DEFAULT_HOSTS, secrets=(), vm_gh=None):
        """The VM tool installed, every lock on unless named in locks_off; `secrets` the rows `sbx secret ls` lists, (scope, type, name, what it
        says of the value); `vm_gh` the login a VM's `gh` answers with once the tool keeps a code host's sign-in for it (None: no `gh` in the VM)."""
        self.have("sbx")
        (self.state / "absent" / "sbx").unlink(missing_ok=True)
        self.set("sbx/settings", "".join(f"{key} {'true' if key in locks_off else 'false'}\n" for key in LOCKS))
        self.set("sbx/vms", "".join(f"{name}\n" for name in vms))
        self.set("sbx/hosts", "".join(f"{host}\n" for host in hosts))
        self.set("sbx/secrets", "".join(f"{scope:<20} {kind:<9} {name:<11} {said}\n" for scope, kind, name, said in secrets))
        if vm_gh:
            self.set("sbx/vm_gh_installed", vm_gh)
            if any(name == "github" for _scope, _kind, name, _said in secrets):
                self.set("sbx/vm_gh", vm_gh)
        if deny_by_default:
            self.set("sbx/deny_by_default", "")
        if not signed_in:
            self.set("sbx/signed_out", "")

    def inside_vm(self):
        """This session is inside a VM the tool made: nothing of the tool is installed here."""
        (self.state / "sys" / "inside-vm").mkdir(parents=True, exist_ok=True)
        # A file in it: a scenario's state is carried to where it runs file by file, and an empty folder is not.
        (self.state / "sys" / "inside-vm" / ".keep").write_text("", encoding="utf-8")
        # Where a scenario runs, the stand-in under the VM tool's name answers "command not found" for a tool marked absent: without the
        # mark a script the session runs took the scenario for the user's own machine while its report said a VM (the pass of 2026-12-03).
        self.set("absent/sbx", "")

    def shared_folder(self, where="/Users/someone/project-planning"):
        """Inside a VM made with a folder of the user's machine to write to; returns it as the VM sees it."""
        seen = self.state / "sys" / "seen"
        seen.mkdir(parents=True, exist_ok=True)
        (seen / ".where").write_text(where + "\n", encoding="utf-8")
        return seen

    def set(self, relative, text):
        path = self.state / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text if text.endswith("\n") or not text else text + "\n", encoding="utf-8", newline="\n")

    def read(self, relative):
        return (self.state / relative).read_text(encoding="utf-8")

    def calls(self):
        log = self.state / "calls.log"
        return log.read_text(encoding="utf-8").splitlines() if log.exists() else []

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.project, check=True, capture_output=True)

    def repository(self, remote=None):
        self.git("init", "-q")
        if remote:
            self.git("remote", "add", "origin", remote)

    def document(self, relative, folder="planning"):
        path = self.project / folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("A document.\n", encoding="utf-8")

    def run(self, script, *args, cwd=None, given=None, env_=None):
        """`env_` adds to what the script is told; a name given as None is one it is not told."""
        env = {
            "PATH": os.pathsep.join([str(self.bin), *_utilities_path()]),
            "STANDIN_STATE": str(self.state),
            "KD_OS_RELEASE": str(self.state / "sys" / "os-release"),
            "KD_VM_MARK": str(self.state / "sys" / "inside-vm"),
            "KD_SEEN": (self.state / "sys" / "seen").as_posix(),
            "CLAUDE_PLUGIN_DATA": self.data.as_posix(),
            "HOME": str(self.root),
        }
        for kept in ("SYSTEMROOT", "TEMP", "TMP"):
            if kept in os.environ:
                env[kept] = os.environ[kept]
        for name, value in (env_ or {}).items():
            env.pop(name, None) if value is None else env.update({name: value})
        return subprocess.run([SH, str(HERE / script), *args], cwd=cwd or self.project, env=env, input=given,
                              capture_output=True, text=True, encoding="utf-8")
