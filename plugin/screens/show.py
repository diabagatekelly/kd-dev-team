#!/usr/bin/env python3
"""Show the user the pages a stage drew, by a link they open in their own browser.

This serves the planning folder's pages on a port of this machine and says the links once they open:
links a phone on the same network opens too, where the machine is on one. Each project has a server and a port of its own: a second project's session
leaves the first one's pages as they are.

    python3 -I show.py start SLICE [PAGE ...]   serve, and say a link for each page (all of the slice's, and the directions, when none is named).
                                                Where this machine is on a network they are served on its address there, under a path no
                                                one can guess, so that the same link opens on this machine and on a phone on that
                                                network: anyone there who has the link can, until `stop`
    python3 -I show.py start SLICE --here       the same, answered on this machine only (`--reach`, the old word for the network, still works)
    python3 -I show.py stop [SLICE]             stop serving this project's pages (the project the shell is in, where no slice is named)
    python3 -I show.py links SLICE [PAGE ...]   say the links only

Only pages and pictures under the planning folder are served (`.html`, `.png`, `.jpg`, `.svg`, and a typeface's file: `.woff2`, `.woff`, `.ttf`, `.otf`), each
with a header that has the user's browser run no script of the page and fetch nothing from anywhere:
a page can show itself and do nothing else. Nothing is listed; nothing is written.

No model, no cost.
"""
import http.server
import json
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
import zlib

PORT, PORTS = 8765, 50      # the usual port, and how many after it are tried where it is taken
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


def door(planning=None, served_at=None):
    """The port the user's browser opens the pages at: the one they are served on, which only this machine reaches; in an evaluation
    scenario, the one its made-up machine says."""
    for place in ((folder / ".cache" / "machine" / "shown-at") for folder in (pathlib.Path(planning).resolve().parents if planning else ())):
        try:
            return int(place.read_text(encoding="utf-8").strip())
        except (OSError, ValueError):
            continue
    return served_at or port()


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


def links(folder, named, out, reach=None, served_at=None):
    """Say the links; `reach` is (address, prefix) where the pages are served on the network, `served_at` the port they are served on."""
    if absent(folder):
        print(absent(folder), file=out)
        return 1, pathlib.Path(folder).resolve().parent
    planning, found = pages(folder, named)
    at = door(planning, served_at or (kept(planning) or {}).get("port"))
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


def record(planning):
    """Where this machine keeps what serves one project's pages: a record for each planning folder, so that a second project's session
    neither stops the first one's pages nor takes its port."""
    planning = pathlib.Path(planning).resolve()
    return HOME / f"show-{zlib.crc32(planning.as_posix().encode('utf-8')):08x}.json"


def kept(planning):
    """{"pid", "port", "planning"} of the server of this project's pages where one runs, else None."""
    try:
        held = json.loads(record(planning).read_text(encoding="utf-8"))
        os.kill(int(held["pid"]), 0)
        return held
    except (OSError, ValueError, KeyError, TypeError):
        return None


def serving():
    """Every server of pages this machine's records name that still runs."""
    found = []
    for path in sorted(HOME.glob("show-*.json")):
        try:
            held = kept(json.loads(path.read_text(encoding="utf-8"))["planning"])
        except (OSError, ValueError, KeyError, TypeError):
            held = None
        if held:
            found.append(held)
    return found


def free(at, address="127.0.0.1"):
    """Whether nothing on this machine holds the port."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as asked:
        asked.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            asked.bind((address, at))
        except OSError:
            return False
    return True


def answers(at, address="127.0.0.1"):
    try:
        with socket.create_connection((address, at), timeout=1):
            return True
    except OSError:
        return False


def port_for(planning, address="127.0.0.1"):
    """The port this project's pages are served on: the one named (`KD_SHOW_PORT`), else the one it had where that is free, else the first
    free one from the usual on. None where none is free."""
    if os.environ.get("KD_SHOW_PORT"):
        return port() if free(port(), address) else None
    try:
        had = int(json.loads(record(planning).read_text(encoding="utf-8"))["port"])
    except (OSError, ValueError, KeyError, TypeError):
        had = None
    return next((each for each in ([had] if had else []) + list(range(PORT, PORT + PORTS)) if free(each, address) and free(each)), None)


def stop_one(planning):
    """This project's server stopped, and its port waited for; whether one ran."""
    held = kept(planning)
    if held:
        try:
            os.kill(int(held["pid"]), signal.SIGTERM)
        except OSError:
            pass
        for _ in range(30):
            if not answers(int(held["port"]), held.get("address") or "127.0.0.1"):
                break
            time.sleep(0.1)
    try:
        record(planning).unlink()
    except OSError:
        pass
    return bool(held)


def stop(out=sys.stdout, folder=None):
    """Stop serving: the project of the slice named; with none named, the project this shell is in, and where it is in none, every one."""
    here = pathlib.Path.cwd().resolve()
    if folder:
        mine = [str(pathlib.Path(folder).resolve().parent)]
    else:
        every = [each["planning"] for each in serving()]
        mine = [each for each in every if here == pathlib.Path(each) or here in pathlib.Path(each).parents or pathlib.Path(each).is_relative_to(here)] or every
    stopped = [each for each in mine if stop_one(each)]
    others = [each for each in serving() if each["planning"] not in mine]
    print(("no longer serving" if stopped else "nothing was being served")
          + (f" ({len(others)} other project's pages are still served, and are left: `stop SLICE` from its folder stops them)" if others else ""), file=out)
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
    if arguments[:1] == ["stop"] and len(arguments) <= 2:
        return stop(out, arguments[1] if len(arguments) == 2 else None)
    if len(arguments) < 2 or arguments[0] not in ("start", "links"):
        print(__doc__, file=out)
        return 2
    # The owner, 2026-12-31: the links were still for this machine alone, and a link for the phone had to be asked for each time. Where the
    # machine is on a network the pages are served there unasked, under a path no one can guess; `--here` keeps them to this machine.
    reach, flags = None, ("--reach", "--here")
    if arguments[0] == "start" and "--here" not in arguments[2:] and not absent(arguments[1]):
        address = network_address()
        if address is None and "--reach" in arguments[2:]:
            print("this machine has no address on a network: the pages cannot be reached from a phone. Say so; serve them without --reach.", file=out)
            return 1
        reach = (address, secrets.token_urlsafe(18)) if address else None
    named = [each for each in arguments[2:] if each not in flags]
    if arguments[0] == "links" or absent(arguments[1]) or not pages(arguments[1], named)[1]:
        return links(arguments[1], named, out, reach)[0]
    # Served first, and seen to answer: a link is said only once it opens. An earlier server of this project is stopped and its port
    # waited for, so that links to the network are never said while a server that answers this machine only still holds the port.
    planning = pages(arguments[1], named)[0]
    stop_one(planning)
    at = port_for(planning, reach[0] if reach else "127.0.0.1")
    if at is None:
        print(f"the pages could not be served: " + (f"the port {port()} is taken on this machine" if os.environ.get("KD_SHOW_PORT") else
                                                    f"no port from {PORT} to {PORT + PORTS - 1} is free on this machine") + ". Say so; give no link.", file=out)
        return 1
    served = subprocess.Popen([sys.executable, "-I", str(pathlib.Path(__file__).resolve()), "serve", str(planning), str(at), *(reach or ())],
                              stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        HOME.mkdir(parents=True, exist_ok=True)
        record(planning).write_text(json.dumps({"pid": served.pid, "port": at, "planning": str(planning), "address": reach[0] if reach else "127.0.0.1"}) + "\n", encoding="utf-8")
    except OSError:
        pass   # served all the same; `stop` will not find it
    for _ in range(50):
        if served.poll() is not None or answers(at, reach[0] if reach else "127.0.0.1"):
            break
        time.sleep(0.1)
    if served.poll() is not None or not answers(at, reach[0] if reach else "127.0.0.1"):
        stop_one(planning)
        print(f"the pages could not be served on the port {at} of this machine. Say so; give no link.", file=out)
        return 1
    links(arguments[1], named, out, reach, at)
    print("They are served until `stop`. The pages run no script and fetch nothing in the user's browser.", file=out)
    if reach:
        print(f"They are served on this machine's network ({reach[0]}), not on this machine only: anyone on that network who has a link can open these pages "
              "until `stop`. Say so to the user with the links, and stop serving once they have looked.", file=out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
