#!/usr/bin/env python3
"""Show the user the pages a stage drew, by a link they open in their own browser.

This serves the planning folder's pages on a port of this machine, answered on this machine only, and
says the links.

    python3 -I show.py start SLICE [PAGE ...]   serve, and say a link for each page (all of the slice's, and the directions, when none is named)
    python3 -I show.py start SLICE --reach      the same, on this machine's address on its network, under a path no one can guess, so that
                                                a phone on that network opens them: anyone there who has the link can, until `stop`
    python3 -I show.py stop                     stop serving
    python3 -I show.py links SLICE [PAGE ...]   say the links only

Only pages and pictures under the planning folder are served (`.html`, `.png`, `.jpg`, `.svg`, and a typeface's file: `.woff2`, `.woff`, `.ttf`, `.otf`), each
with a header that has the user's browser run no script of the page and fetch nothing from anywhere:
a page can show itself and do nothing else. Nothing is listed; nothing is written.

No model, no cost.
"""
import http.server
import os
import pathlib
import secrets
import signal
import socket
import socketserver
import subprocess
import sys
import time
import urllib.parse

PORT = 8765
SERVED = {".html": "text/html; charset=utf-8", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml",
          ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".otf": "font/otf"}
# The page may style itself and show pictures of its own folder; it may not run a script, post a form or fetch anything.
POLICY = "default-src 'none'; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; form-action 'none'; base-uri 'none'"
HOME = pathlib.Path(os.environ.get("KD_SHOW_HOME") or pathlib.Path.home() / ".kd-dev-team")


def handler(planning, prefix=""):
    """What answers a request: a page of the planning folder, and, where served beyond this machine, only under the path `prefix`."""
    planning = pathlib.Path(planning).resolve()

    class Pages(http.server.BaseHTTPRequestHandler):
        server_version = "kd-show"

        def do_GET(self):
            asked = urllib.parse.urlsplit(self.path).path
            if prefix and not asked.startswith(f"/{prefix}/"):
                self.send_error(404, "Not a page of the plan")
                return
            path = (planning / urllib.parse.unquote(asked[len(prefix) + 1 if prefix else 0:]).lstrip("/")).resolve()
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


def port():
    return int(os.environ.get("KD_SHOW_PORT", str(PORT)))


def door(planning=None):
    """The port the user's browser opens the pages at: the one they are served on, which only this machine reaches; in an evaluation
    scenario, the one its made-up machine says."""
    for place in ((folder / ".cache" / "machine" / "shown-at") for folder in (pathlib.Path(planning).resolve().parents if planning else ())):
        try:
            return int(place.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            continue
    return port()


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
    for core in sorted(folder.glob("[0-9]*_core")):   # the core's prototype, clicked through by the owner before any question is drawn
        found += sorted(core.glob("*.html"))
    return planning, found


def absent(folder):
    """What to say where the folder given for a slice is not there, or None (as every stage's script says it: `questions.py`)."""
    if pathlib.Path(folder).is_dir():
        return None
    return (f"there is no folder '{folder}' from where this shell is ({pathlib.Path.cwd()}): no stage is missing for that. "
            "The path is taken from the project's folder: run the command from there, or give the slice's folder by its full path.")


def network_address():
    """This machine's address on its network, or None where it has none: the one its own system would send from. A socket that sends nothing
    is asked; no packet leaves."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as probe:
        try:
            probe.connect(("192.0.2.1", 9))   # an address set apart for documentation: nothing is there, and nothing is sent to it
            address = probe.getsockname()[0]
        except OSError:
            return None
    return None if address.startswith(("127.", "0.")) else address


def links(folder, named, out, reach=None):
    """Say the links; `reach` is (address, prefix) where the pages are served on the network."""
    if absent(folder):
        print(absent(folder), file=out)
        return 1, pathlib.Path(folder).resolve().parent
    planning, found = pages(folder, named)
    at = door(planning)
    if not found:
        print("no page to show yet", file=out)
        return 1, planning
    if reach:
        print("Give the user these links, each on a line of its own, to open in a browser on this machine or on a phone on the same network:", file=out)
    else:
        print("Give the user these links, each on a line of its own, to open in their own browser:", file=out)
    base = f"http://{reach[0]}:{at}/{reach[1]}" if reach else f"http://localhost:{at}"
    for path in found:
        print(f"- {base}/{urllib.parse.quote(path.relative_to(planning).as_posix())}", file=out)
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
        # Nothing but this machine is answered.
        Server(("127.0.0.1", int(arguments[2])), handler(arguments[1])).serve_forever()
        return 0
    if arguments[:1] == ["serve"] and len(arguments) == 5:
        # Asked with `--reach`: the machine's address on its network, and nothing outside the path no one can guess.
        Server((arguments[3], int(arguments[2])), handler(arguments[1], arguments[4])).serve_forever()
        return 0
    if arguments[:1] == ["stop"]:
        return stop(out)
    if len(arguments) < 2 or arguments[0] not in ("start", "links"):
        print(__doc__, file=out)
        return 2
    reach = None
    if "--reach" in arguments[2:] and arguments[0] == "start" and not absent(arguments[1]):
        address = network_address()
        if address is None:
            print("this machine has no address on a network: the pages cannot be reached from a phone. Say so; serve them without --reach.", file=out)
            return 1
        reach = (address, secrets.token_urlsafe(18))
    code, planning = links(arguments[1], [each for each in arguments[2:] if each != "--reach"], out, reach)
    if code or arguments[0] == "links":
        return code
    if running():
        stop(open(os.devnull, "w"))
    served = subprocess.Popen([sys.executable, "-I", str(pathlib.Path(__file__).resolve()), "serve", str(planning), str(port()), *(reach or ())],
                              stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        HOME.mkdir(parents=True, exist_ok=True)
        (HOME / "show.pid").write_text(f"{served.pid}\n", encoding="utf-8")
    except OSError:
        pass   # served all the same; `stop` will not find it
    time.sleep(0.5)
    if served.poll() is not None:
        print(f"and the pages could not be served: the port {port()} is taken on this machine. Say so; give no link.", file=out)
        return 1
    print("They are served until `stop`. The pages run no script and fetch nothing in the user's browser.", file=out)
    if reach:
        print(f"They are served on this machine's network ({reach[0]}), not on this machine only: anyone on that network who has a link can open these pages "
              "until `stop`. Say so to the user with the links, and stop serving once they have looked.", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
