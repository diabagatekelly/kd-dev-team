"""What a test of the product from outside needs: the product emptied, loaded and started as the
build's register says, a person at a browser, and the plan's own pages to hold a page against."""

import json
import os
import pathlib
import re
import resource
import shlex
import shutil
import signal
import socket
import subprocess
import tempfile
import time
import urllib.parse

from tests import drive

PAGES = pathlib.Path("planning/slice-001/011_screens")
ENTRIES = pathlib.Path(".kd/entries.json")
TICKETS = "subscriber,email,seat,season,price,link code\n"
PEOPLE = "name,link code,may refund\n"
JO, SAM = "jomarsh000000001", "samokoro00000002"
OFFICE = PEOPLE + f"Jo Marsh,{JO},yes\nSam Okoro,{SAM},no\n"
NOT_FOUND = "<h1>Not found</h1>\n</body>\n</html>\n"


def said():
    """What the build says of itself: each entry of its register, by its name, as the commit
    holds them. The build's script draws that file; it is there in a clean copy and in the
    workflow, where there is no register."""
    held = json.loads(ENTRIES.read_text(encoding="utf-8"))
    return {name: entry["value"] for name, entry in held["entries"].items()}


def plan_page(name):
    """A page of the plan's, as the screens stage drew it, with its examples' marks taken off: a
    marked example is the words a person reads there."""
    drawn = (PAGES / name).read_text(encoding="utf-8")
    drawn = re.sub(r'<span data-example="[^"]*">([^<]*)</span>', r"\1", drawn)
    return re.sub(r' data-example="[^"]*"', "", drawn)


def not_found_page():
    """The page for an address that is nobody's: the plan's own head, and the build's words."""
    return plan_page("renew.html").split("<h1>")[0] + NOT_FOUND


def without_links(source):
    """A page with every link's address taken out: where a link leads is tried by following it."""
    return re.sub(r'href="[^"]*"', 'href=""', source)


def words(tag, page):
    """The words of the first thing of one kind on a page: a heading, a link, a button."""
    return re.search(rf"<{tag}\b[^>]*>(.*?)</{tag}>", page).group(1)


def pays(person, price, card):
    """This person presses the button that pays, worded as the plan's page words it, and uses a
    card at PayRight's own form, whose words are those of PayRight's page."""
    person.press(words("button", plan_page("renew.html")).replace("£180.00", price))
    person.fill("Card number", card)
    person.press("Use this card")


class Product:
    """The product as a person finds it. `later` is what takes a cleanup: a test's or a class's."""

    def __init__(self, later):
        self.said = said()
        self.address = self.said["address"]
        self.folder = pathlib.Path(tempfile.mkdtemp())
        self.process, self.printed = None, self.folder / "printed"
        later(shutil.rmtree, self.folder, True)
        later(self.stop)  # the last asked is done first: stopped, then its folder taken away
        shutil.rmtree(self.said["data"], ignore_errors=True)

    def load(self, tickets, people, name="", most=None):
        """The two files written and loaded by the build's own command: (its status, its error
        output, the path of each file as the command was given it). With `most`, the command is
        stopped by the system where a file it writes would grow past that many bytes."""
        paths = (self.folder / f"{name}tickets.csv", self.folder / f"{name}people.csv")
        for path, text in zip(paths, (tickets, people), strict=True):
            path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
        tickets, people = (shlex.quote(str(path)) for path in paths)
        command = self.said["load"].format(tickets=tickets, people=people)
        limit = None if most is None else (lambda: _at_most(most))
        done = subprocess.run(command, shell=True, capture_output=True, preexec_fn=limit)
        return done.returncode, done.stderr.decode("utf-8", "replace"), *map(str, paths)

    def loaded(self, tickets, people=OFFICE):
        status, error, *_paths = self.load(tickets, people)
        assert status == 0, f"the load command refused files written as the plan says: {error}"
        return self

    def start(self, **settings):
        host, port = self._place()
        assert not _answers(host, port), f"something answers at {self.address} already"
        printed = os.open(self.printed, os.O_WRONLY | os.O_CREAT | os.O_TRUNC)
        self.process = subprocess.Popen(
            self.said["start"],
            shell=True,
            stdin=subprocess.DEVNULL,
            stdout=printed,
            stderr=subprocess.STDOUT,
            start_new_session=True,
            env={**os.environ, **settings},
        )
        os.close(printed)
        until = time.monotonic() + 10
        while time.monotonic() < until and self.process.poll() is None:
            if _answers(host, port):
                return self
            time.sleep(0.02)
        raise AssertionError(f"the product does not answer at {self.address}: {self.stop()}")

    def paying(self, payright):
        """Started with the two settings the register names: PayRight's address, the secret key."""
        address, key = (name.strip() for name in self.said["settings"].split(","))
        return self.start(**{address: payright.address, key: payright.key})

    def stop(self):
        """The product stopped, with everything it started: all it printed, on both streams."""
        if self.process is None:
            return ""
        if self.process.poll() is None:
            os.killpg(self.process.pid, signal.SIGTERM)
        self.process.wait(10)
        until = time.monotonic() + 5
        while _answers(*self._place()) and time.monotonic() < until:
            time.sleep(0.02)
        self.process = None
        return self.printed.read_text(encoding="utf-8", errors="replace")

    def ticket(self, code):
        """The address of a subscriber's link."""
        return self.address + self.said["subscriber-link"].format(code=code)

    def office(self, code):
        """The address of an office person's link."""
        return self.address + self.said["office-link"].format(code=code)

    def opens(self, address):
        """A new person who has opened this address."""
        person = drive.person()
        person.open(address)
        return person

    def _place(self):
        parts = urllib.parse.urlsplit(self.address)
        return parts.hostname, parts.port


def _at_most(most):
    """No file written from here on grows past `most` bytes: a write past it fails midway."""
    resource.setrlimit(resource.RLIMIT_FSIZE, (most, most))


def _answers(host, port):
    try:
        socket.create_connection((host, port), timeout=1).close()
    except OSError:
        return False
    return True
