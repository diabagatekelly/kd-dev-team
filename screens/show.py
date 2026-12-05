#!/usr/bin/env python3
"""Show the user the pages a stage drew, by a link they open in their own browser.

A project's VM works on a private copy: a page written in it is not on the user's machine. One port of
the VM is published on that machine only (`startup/machine.sh create`, or `door` for a VM made
before), and its number is kept in the VM. This serves the planning folder's pages on that port and
says the links.

    python3 -I show.py start SLICE [PAGE ...]   serve, and say a link for each page (all of the slice's, and the directions, when none is named)
    python3 -I show.py stop                     stop serving
    python3 -I show.py links SLICE [PAGE ...]   say the links only

Only pages and pictures under the planning folder are served (`.html`, `.png`, `.jpg`, `.svg`), each
with a header that has the user's browser run no script of the page and fetch nothing from anywhere:
a page can show itself and do nothing else. Nothing is listed; nothing is written.

No model, no cost.
"""
import http.server
import os
import pathlib
import signal
import socketserver
import subprocess
import sys
import time
import urllib.parse

PORT = 8765   # inside the VM; the user's side of it is the number in `shown-at`
SERVED = {".html": "text/html; charset=utf-8", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}
# The page may style itself and show pictures of its own folder; it may not run a script, post a form or fetch anything.
POLICY = "default-src 'none'; style-src 'unsafe-inline'; img-src 'self' data:; form-action 'none'; base-uri 'none'"
HOME = pathlib.Path(os.environ.get("KD_SHOW_HOME") or pathlib.Path.home() / ".kd-dev-team")


def handler(planning):
    planning = pathlib.Path(planning).resolve()

    class Pages(http.server.BaseHTTPRequestHandler):
        server_version = "kd-show"

        def do_GET(self):
            path = (planning / urllib.parse.unquote(urllib.parse.urlsplit(self.path).path).lstrip("/")).resolve()
            if planning not in path.parents or path.suffix.lower() not in SERVED or not path.is_file():
                self.send_error(404, "Not a page of the plan")
                return
            body = path.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", SERVED[path.suffix.lower()])
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Content-Security-Policy", POLICY)
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_HEAD(self):
            self.send_error(405)

        do_POST = do_PUT = do_DELETE = do_HEAD

        def log_message(self, *_):
            pass

    return Pages


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def server_bind(self):
        # As the library's, without asking the network for this machine's name: that answer is not needed and can take half a minute.
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[0], self.server_address[1]


def in_a_vm():
    """Whether this is a VM the tool made, as the startup scripts tell it (`machine.sh where`)."""
    try:
        told = subprocess.run(["sh", str(pathlib.Path(__file__).resolve().parent.parent / "startup" / "machine.sh"), "where"],
                              capture_output=True, text=True, timeout=30)
        return told.stdout.strip() == "inside"
    except (OSError, subprocess.SubprocessError):
        return False


def port():
    return int(os.environ.get("KD_SHOW_PORT", str(PORT)))


def door(planning=None):
    """The port of the user's machine that leads here, or None when the VM was given none. On the user's own machine
    (decision 79: a project is planned there) it is the port the pages are served on, which only that machine reaches."""
    # Where the VM was told (`machine.sh`), then, in an evaluation scenario, where its made-up machine says.
    places = [HOME / "shown-at", *((folder / ".cache" / "machine" / "shown-at") for folder in (pathlib.Path(planning).resolve().parents if planning else ()))]
    for place in places:
        try:
            return int(place.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            continue
    return None if in_a_vm() else port()


def pages(folder, named):
    """The pages to show, as paths under the planning folder: those named, or the directions and every page of the slice."""
    folder = pathlib.Path(folder).resolve()
    planning = folder.parent
    if named:
        found = [(folder / each) if (folder / each).is_file() else (planning / each) for each in named]
        return planning, [path.resolve() for path in found if path.is_file() and planning in path.resolve().parents]
    found = [*sorted(planning.glob("direction-*.html")), *sorted(planning.glob("design-system.html"))]
    for screens in sorted(folder.glob("[0-9]*_screens")):
        found += sorted(screens.glob("*.html"))
    return planning, found


def absent(folder):
    """What to say where the folder given for a slice is not there, or None (as every stage's script says it: `questions.py`)."""
    if pathlib.Path(folder).is_dir():
        return None
    return (f"there is no folder '{folder}' from where this shell is ({pathlib.Path.cwd()}): no stage is missing for that. "
            "The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.")


def links(folder, named, out):
    if absent(folder):
        print(absent(folder), file=out)
        return 1, pathlib.Path(folder).resolve().parent
    planning, found = pages(folder, named)
    at = door(planning)
    if at is None:
        print("this VM has no way to the user's browser yet. It is set outside the VM, by the user, in a terminal on their own machine, from the project's "
              "folder: `sh <this plugin>/startup/machine.sh door`. Say so, with that command, and show nothing until they have run it.", file=out)
        return 1, planning
    if not found:
        print("no page to show yet", file=out)
        return 1, planning
    print("Give the user these links, each on a line of its own, to open in their own browser:", file=out)
    for path in found:
        print(f"- http://localhost:{at}/{urllib.parse.quote(path.relative_to(planning).as_posix())}", file=out)
    return 0, planning


def running():
    try:
        pid = int((HOME / "show.pid").read_text(encoding="utf-8").strip())
        os.kill(pid, 0)
        return pid
    except (OSError, ValueError):
        return None


def stop(out=sys.stdout):
    pid = running()
    if pid:
        try:
            os.kill(pid, signal.SIGTERM)
        except OSError:
            pass
    try:
        (HOME / "show.pid").unlink()
    except OSError:
        pass
    print("no longer serving" if pid else "nothing was being served", file=out)
    return 0


def main(arguments, out=sys.stdout):
    if arguments[:1] == ["serve"] and len(arguments) == 3:
        # Inside a VM the published port comes from outside it; on the user's own machine nothing but that machine is answered.
        Server(("0.0.0.0" if in_a_vm() else "127.0.0.1", int(arguments[2])), handler(arguments[1])).serve_forever()
        return 0
    if arguments[:1] == ["stop"]:
        return stop(out)
    if len(arguments) < 2 or arguments[0] not in ("start", "links"):
        print(__doc__, file=out)
        return 2
    code, planning = links(arguments[1], arguments[2:], out)
    if code or arguments[0] == "links":
        return code
    if running():
        stop(open(os.devnull, "w"))
    served = subprocess.Popen([sys.executable, "-I", str(pathlib.Path(__file__).resolve()), "serve", str(planning), str(port())],
                              stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        HOME.mkdir(parents=True, exist_ok=True)
        (HOME / "show.pid").write_text(f"{served.pid}\n", encoding="utf-8")
    except OSError:
        pass   # served all the same; `stop` will not find it, and it ends with the VM
    time.sleep(0.5)
    if served.poll() is not None:
        print(f"and the pages could not be served: the port {port()} is taken on this machine. Say so; give no link.", file=out)
        return 1
    print("They are served until `stop`. The pages run no script and fetch nothing in the user's browser.", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
