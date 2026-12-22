#!/usr/bin/env python3
"""A command kept apart for the audit: run in a network namespace of its own, so that each copy of the product it starts has a loopback of its
own and listens at the same port as every other copy, unseen by them, by the builder's own product and by anything else on the machine.

    python3 -I apart.py probe        whether this machine keeps a command apart, and why not where it does not (what the audit asks once)

How: `sudo -n unshare -n` makes the namespace (only root may make one with a loopback that is brought up); inside it, this script, still root,
brings the loopback up, then becomes the build's own user again (its user, its group and its other groups) and runs the command there with the
environment it was handed, so that every file the command writes is the user's, as it would be without the namespace. The command is given its
time inside, where the user's own processes can be ended; what it started is ended with it.

Only on Linux, with `sudo` asking no password and `unshare` on the path: the probe says which is missing. Elsewhere (macOS, Windows, a machine
without them) the audit runs its changes one at a time, as it did before this file, and says so in a line. The namespace has no way out but the
loopback: a test that reaches beyond the machine fails there, which the audit sees when the tests fail kept apart on the commit as it is.
"""
import json
import os
import shlex
import shutil
import socket
import subprocess
import sys
import tempfile
import time

HERE = os.path.abspath(__file__)
GRACE = 60          # seconds the run outside gives the run inside past the command's own time, before it is ended from outside
NO_LOOPBACK = 125   # the exit where the namespace's loopback could not be brought up
SIOCGIFFLAGS, SIOCSIFFLAGS, IFF_UP = 0x8913, 0x8914, 0x1


def line():
    """The command that makes the namespace and runs this script inside it, as root."""
    return ["sudo", "-n", "unshare", "-n", "--", sys.executable, "-I", HERE, "within"]


def run(command, timeout, at, environ):
    """(how it ended, what it printed): a shell's line run in a namespace of its own, in the folder `at`, with `environ`, as the build's own user.
    124 where it ran past `timeout` seconds, as the machine's own runs say it."""
    given = json.dumps({"command": command, "at": str(at), "environ": dict(environ), "uid": os.getuid(), "gid": os.getgid(), "timeout": timeout})
    try:
        done = subprocess.run(line(), input=given.encode("utf-8"), capture_output=True, timeout=timeout + GRACE)
    except OSError as error:
        return 127, f"`sudo` could not be run: {error}"
    except subprocess.TimeoutExpired:
        return 124, f"no answer after {timeout} seconds"
    return done.returncode, (done.stdout + done.stderr).decode("utf-8", "replace")


def loopback_up():
    """The namespace's loopback brought up, by the kernel's own call (what `ip link set lo up` does), with no tool the machine may lack."""
    import fcntl
    import struct
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as handle:
        asked = struct.pack("16sH22x", b"lo", 0)
        flags = struct.unpack("16sH22x", fcntl.ioctl(handle, SIOCGIFFLAGS, asked))[1]
        fcntl.ioctl(handle, SIOCSIFFLAGS, struct.pack("16sH22x", b"lo", flags | IFF_UP))


def within():
    """Inside the namespace, as root: the loopback up, then the user again, then the command, given its time; what it started ended with it."""
    import pwd
    import signal
    given = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    try:
        loopback_up()
    except OSError as error:
        print(f"the namespace's loopback could not be brought up ({error})", flush=True)
        return NO_LOOPBACK
    uid, gid = given["uid"], given["gid"]
    os.setgroups(os.getgrouplist(pwd.getpwuid(uid).pw_name, gid))
    os.setgid(gid)
    os.setuid(uid)
    process = subprocess.Popen(["/bin/sh", "-c", given["command"]], cwd=given["at"], env=given["environ"], stdin=subprocess.DEVNULL, start_new_session=True)
    try:
        code = process.wait(given["timeout"])
    except subprocess.TimeoutExpired:
        code = None
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except OSError:
        pass
    if code is None:
        process.wait()
        print(f"no answer after {given['timeout']} seconds", flush=True)
        return 124
    return code if code >= 0 else 128 - code


PROBE = """import os, socket, sys
port = int(sys.argv[1])
try:
    socket.create_connection(("127.0.0.1", port), timeout=3).close()
    print("the probe's listener outside is seen from inside")
    sys.exit(3)
except OSError:
    pass
mine = socket.socket()
mine.bind(("127.0.0.1", port))
mine.listen()
socket.create_connection(("127.0.0.1", port), timeout=3).close()
print("kd-apart", os.getuid(), os.environ.get("KD_APART_MARK", ""))
"""


def probe(environ=None):
    """(whether this machine keeps a command apart, why not): a listener held here at a port, and inside a namespace the same port taken and answered,
    the listener here not seen, the command run as this user with the environment handed to it."""
    if not sys.platform.startswith("linux"):
        return False, f"only Linux makes a network namespace of its own for a command (this is {sys.platform})"
    for tool in ("sudo", "unshare"):
        if not shutil.which(tool):
            return False, f"`{tool}` is not on this machine"
    mark = f"{os.getpid()}-{time.monotonic_ns()}"
    with socket.socket() as here, tempfile.TemporaryDirectory(prefix="kd-apart-") as folder:
        here.bind(("127.0.0.1", 0))
        here.listen()
        port = here.getsockname()[1]
        command = shlex.join([sys.executable, "-I", "-c", PROBE, str(port)])
        code, said = run(command, 60, folder, {**(os.environ if environ is None else environ), "KD_APART_MARK": mark})
    lines = said.strip().splitlines()
    if code != 0 or not lines or lines[-1] != f"kd-apart {os.getuid()} {mark}":
        return False, f"a command could not be kept apart in a network namespace of its own (`sudo -n unshare -n`: {lines[-1] if lines else 'it printed nothing'}, exit {code})"
    return True, ""


if __name__ == "__main__":
    if sys.argv[1:] == ["within"]:
        sys.exit(within())
    if sys.argv[1:] == ["probe"]:
        can, why = probe()
        print("kept apart: each command in a network namespace of its own" if can else f"not kept apart: {why}")
        sys.exit(0 if can else 1)
    print(__doc__)
    sys.exit(2)
