"""Held-out acceptance tests for the playhouse, slice 1, written from the plan alone.

Run with: python -m unittest test_playhouse   (standard library only, plus `drive`)

WHAT THESE TESTS ASK OF `drive` (the least set; nothing else of it is called)

  drive.person()            -> a new person: a browser with no cookies and no page yet.
  person.open(address)      -> None. GETs the absolute address, follows redirects (across the
                               product and the stand-in), and the page reached becomes the
                               person's page. A page sent with an error status is a page.
  person.fill(label, value) -> None. Sets the field of the page whose label is exactly `label`.
                               Raises LookupError when there is no such field.
  person.press(words, row=None)
                            -> None. Presses the one button of the page whose words are exactly
                               `words`, sending its form by the form's own method with what was
                               filled, follows redirects, and the page reached becomes the
                               person's page. With `row`, only a button inside a table row one
                               of whose cells reads exactly `row` is looked for. Raises
                               LookupError when no button, or more than one, answers. Must wait
                               at least 20 seconds for a reply (the product may wait 10 for
                               PayRight).
  person.follow(words)      -> None. Follows the one link whose words are exactly `words`, as
                               open() does. Raises LookupError when no link, or more than one,
                               answers.
  person.source()           -> str. The HTML of the person's page as it was sent, decoded.
  person.status()           -> int. The HTTP status the person's page was sent with (the last
                               reply, after redirects).
  person.address()          -> str. The absolute address of the person's page, query included
                               (the last address asked for, after redirects).

  `row=` on press() and address() are the two things asked beyond the prose of outside.md:
  the first because the office's list has one Refund per paid row, the second because a
  person can open again the address her browser was sent back to (A939).

WHAT THESE TESTS DO THEMSELVES, AND THE ASSUMPTIONS THEY REST ON (each is reported)

  H1. The tests make the fresh product themselves (stop, remove `data`, load, start), by
      running the register's commands. outside.md does not say who does. Assumed: nothing
      answers at PLAYHOUSE_ADDRESS when the tests begin; the commands are run from the
      current working directory, which the runner has set to the build's root (so that a
      relative `data` or `log` resolves); the product is stopped by ending the process
      `start` began (SIGTERM to its process group, then kill); it is ready when its address
      accepts a connection.
  H2. `PLAYHOUSE_LOG=output` is taken as both what `start` writes to its standard output
      and to its error output.
  H3. In GET /standin/requests, `headers` is an object of header name to value (names read
      without regard to case) and `body` is the JSON body, given either as text or already
      as an object. `path` is the path, with or without a query.
  H4. The stand-in serves PayRight's card form at PAYRIGHT_ADDRESS + "/card-form" and its
      /v1 paths under PAYRIGHT_ADDRESS, and its test-mode moves (settle, decline) want the
      secret key as every /v1 request does.
  H5. The files loaded end each line with a line feed and quote nothing (A938 does not say
      how a line ends nor how a comma inside a name is written; no value here holds one).

  Assumptions of single tests are marked ASSUMPTION at the top of the test.

Time passing is outside these tests: nothing here sets a clock. Days that depend on today
are read from this machine's date, the same machine the product runs on (A944).
"""

import datetime
import json
import os
import secrets
import shlex
import shutil
import signal
import socket
import string
import subprocess
import tempfile
import time
import unittest
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

import drive


# --------------------------------------------------------------------------------------
# The register and the runner's settings
# --------------------------------------------------------------------------------------

def _need(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError("the held-out tests need the environment variable " + name)
    return value


START = _need("PLAYHOUSE_START")
ADDRESS = _need("PLAYHOUSE_ADDRESS").rstrip("/")
LOAD = _need("PLAYHOUSE_LOAD")
SUBSCRIBER_LINK = _need("PLAYHOUSE_SUBSCRIBER_LINK")
OFFICE_LINK = _need("PLAYHOUSE_OFFICE_LINK")
WEBHOOK = _need("PLAYHOUSE_WEBHOOK")
LOG = _need("PLAYHOUSE_LOG")
DATA = _need("PLAYHOUSE_DATA")
PAYRIGHT = _need("PAYRIGHT_ADDRESS").rstrip("/")
KEY = _need("PAYRIGHT_SECRET_KEY")

CARD_PENDING = "4000000000000010"
CARD_DECLINED = "4000000000000028"
CARD_NO_FUNDS = "4000000000000036"

TICKETS_HEADER = "subscriber,email,seat,season,price,link code"
PEOPLE_HEADER = "name,link code,may refund"

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def today():
    return datetime.date.today()


def day_words(day):
    """A944: "A day is written as 12 March 2026". For a day of the month below 10 the plan
    gives no example; no leading zero is assumed (reported)."""
    return "%d %s %d" % (day.day, MONTHS[day.month - 1], day.year)


def future_last_day():
    # a last day well after today, with a two-figure day of the month so that the way a
    # one-figure day is written is not in question
    return (today() + datetime.timedelta(days=120)).replace(day=17)


def past_last_day():
    return (today() - datetime.timedelta(days=120)).replace(day=19)


def code():
    """A link code: 24 letters and digits (A938 allows 16 to 64)."""
    alphabet = string.ascii_letters + string.digits
    return "".join(secrets.choice(alphabet) for _ in range(24))


def pence(price):
    return int(price.replace(".", ""))


def subscriber_address(link_code):
    return ADDRESS + SUBSCRIBER_LINK.replace("{code}", link_code)


def office_address(link_code):
    return ADDRESS + OFFICE_LINK.replace("{code}", link_code)


# --------------------------------------------------------------------------------------
# The stand-in for PayRight, met as outside.md says
# --------------------------------------------------------------------------------------

def _http(method, address, body=None, key=False, timeout=40):
    data = None
    headers = {}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if key:
        headers["Authorization"] = "Bearer " + KEY
    request = urllib.request.Request(address, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as reply:
            status, raw = reply.status, reply.read()
    except urllib.error.HTTPError as error:
        status, raw = error.code, error.read()
    try:
        parsed = json.loads(raw.decode("utf-8")) if raw else None
    except ValueError:
        parsed = None
    return status, parsed


def standin(method, path, body=None, key=False):
    status, parsed = _http(method, PAYRIGHT + path, body=body, key=key)
    return status, parsed


def _request_body(record):
    body = record.get("body")
    if isinstance(body, dict):
        return body
    if isinstance(body, (bytes, bytearray)):
        body = body.decode("utf-8")
    if isinstance(body, str) and body.strip():
        try:
            parsed = json.loads(body)
        except ValueError:
            return {}
        return parsed if isinstance(parsed, dict) else {}
    return {}


def _request_path(record):
    return record.get("path", "").split("?")[0].rstrip("/")


def _authorization(record):
    for name, value in (record.get("headers") or {}).items():
        if name.lower() == "authorization":
            return value
    return None


def product_requests():
    """Every /v1 request the product sent: what the stand-in recorded, less the requests
    these tests send themselves (test-mode moves, and payments with an "outside-" reference)."""
    status, records = standin("GET", "/standin/requests")
    assert status == 200, "the stand-in did not list its requests"
    out = []
    for record in records:
        path = _request_path(record)
        if path.startswith("/v1/test/"):
            continue
        if str(_request_body(record).get("reference", "")).startswith("outside-"):
            continue
        out.append(record)
    return out


def payment_requests():
    """The bodies of the product's requests to take a payment, in order."""
    return [_request_body(r) for r in product_requests()
            if r.get("method", "").upper() == "POST" and _request_path(r) == "/v1/payments"]


def refund_requests():
    return [r for r in product_requests()
            if r.get("method", "").upper() == "POST" and _request_path(r).endswith("/refunds")]


def payments():
    status, found = standin("GET", "/standin/payments")
    assert status == 200, "the stand-in did not list its payments"
    return [p for p in found if not str(p.get("reference", "")).startswith("outside-")]


def refunds():
    status, found = standin("GET", "/standin/refunds")
    assert status == 200, "the stand-in did not list its refunds"
    return found


def drop(count, take):
    status, _ = standin("POST", "/standin/drop", {"count": count, "take": take})
    assert 200 <= status < 300, "the stand-in refused to drop"


def settle(payment_id):
    status, _ = standin("POST", "/v1/test/payments/%s/settle" % payment_id, key=True)
    assert status == 200, "the stand-in did not settle the payment (status %s)" % status


def decline(payment_id):
    status, _ = standin("POST", "/v1/test/payments/%s/decline" % payment_id, key=True)
    assert status == 200, "the stand-in did not decline the payment (status %s)" % status


def post_event(payment_id, reference, status_word):
    """Posts a payment.updated event to the product's webhook address, as anyone who knows
    the address can (payright F16). Returns the status the product answered with."""
    body = {"type": "payment.updated",
            "payment": {"id": payment_id, "reference": reference, "status": status_word}}
    status, _ = _http("POST", ADDRESS + WEBHOOK, body=body)
    return status


# --------------------------------------------------------------------------------------
# The product, started and stopped as outside.md says (assumption H1)
# --------------------------------------------------------------------------------------

def _host_port():
    parts = urllib.parse.urlsplit(ADDRESS)
    return parts.hostname, parts.port or (443 if parts.scheme == "https" else 80)


def _answers():
    try:
        with socket.create_connection(_host_port(), timeout=1):
            return True
    except OSError:
        return False


class Product:
    def __init__(self):
        self.process = None
        self.capture_path = None
        self.log_from = 0

    def stop(self):
        process, self.process = self.process, None
        if process is not None and process.poll() is None:
            self._signal(process, signal.SIGTERM)
            try:
                process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                self._signal(process, getattr(signal, "SIGKILL", signal.SIGTERM))
                process.wait(timeout=15)
        deadline = time.time() + 15
        while _answers() and time.time() < deadline:
            time.sleep(0.1)

    @staticmethod
    def _signal(process, number):
        try:
            if os.name == "posix":
                os.killpg(process.pid, number)
            else:
                process.terminate()
        except OSError:
            pass

    def empty(self, capture_path):
        """Stop, remove `data`, forget what the stand-in holds."""
        self.stop()
        shutil.rmtree(DATA, ignore_errors=True)
        self.capture_path = capture_path
        self.log_from = 0
        if LOG != "output" and os.path.exists(LOG):
            self.log_from = os.path.getsize(LOG)
        status, _ = standin("POST", "/standin/reset")
        assert 200 <= status < 300, "the stand-in did not reset"

    def load(self, tickets_path, people_path):
        """Runs the load command (the product must be stopped). Returns the finished process."""
        assert self.process is None, "load is run while the product is stopped"
        words = [w.replace("{tickets}", tickets_path).replace("{people}", people_path)
                 for w in shlex.split(LOAD)]
        return subprocess.run(words, capture_output=True, text=True, timeout=180)

    def start(self):
        capture = open(self.capture_path, "ab")
        options = {"start_new_session": True} if os.name == "posix" else {}
        self.process = subprocess.Popen(shlex.split(START), stdin=subprocess.DEVNULL,
                                        stdout=capture, stderr=subprocess.STDOUT, **options)
        capture.close()
        deadline = time.time() + 90
        while time.time() < deadline:
            if self.process.poll() is not None:
                raise AssertionError("the product ended instead of starting:\n" + self._captured())
            if _answers():
                return
            time.sleep(0.1)
        raise AssertionError("the product did not answer at %s within 90 seconds" % ADDRESS)

    def _captured(self):
        try:
            with open(self.capture_path, "rb") as handle:
                return handle.read().decode("utf-8", "replace")
        except OSError:
            return ""

    def log(self):
        """Every line the product recorded since it was last made empty."""
        if LOG == "output":
            return self._captured()
        try:
            with open(LOG, "rb") as handle:
                if os.path.getsize(LOG) >= self.log_from:
                    handle.seek(self.log_from)
                return handle.read().decode("utf-8", "replace")
        except OSError:
            return ""

    def kept(self):
        """The bytes of every file under `data`, by path."""
        found = {}
        for folder, _, names in os.walk(DATA):
            for name in names:
                path = os.path.join(folder, name)
                try:
                    with open(path, "rb") as handle:
                        found[path] = handle.read()
                except OSError:
                    pass
        return found


PRODUCT = Product()


def setUpModule():
    if _answers():
        raise RuntimeError("something already answers at %s; these tests start the product "
                           "themselves (assumption H1)" % ADDRESS)


def tearDownModule():
    PRODUCT.stop()


# --------------------------------------------------------------------------------------
# Reading a page as a person does, from its source
# --------------------------------------------------------------------------------------

_INLINE = {"a", "span", "b", "i", "em", "strong", "abbr", "time", "small", "mark", "u",
           "s", "sub", "sup", "code", "bdi", "bdo", "wbr"}
_UNSEEN = {"style", "script", "title", "template"}
_HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


def _one_space(text):
    return " ".join(text.split())


class Page(HTMLParser):
    """words: everything a person reads, runs of space as one. headings, buttons, links:
    their words. header: the words of a table's heading cells. rows: one entry per table row
    that has cells, {"cells": [...], "buttons": [...]}. fields: what a person can type in.
    scripts: how many scripts the page loads or holds."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self._pieces = []
        self._unseen = 0
        self._open = {}
        self._row = None
        self._cell_is_th = False
        self.headings, self.buttons, self.links = [], [], []
        self.header, self.rows, self.fields = [], [], []
        self.scripts = 0
        self.feed(source)
        self.close()
        self._end_row()
        self.words = _one_space("".join(self._pieces))

    def _begin(self, name):
        self._open[name] = []

    def _finish(self, name):
        pieces = self._open.pop(name, None)
        return None if pieces is None else _one_space("".join(pieces))

    def _end_cell(self):
        text = self._finish("cell")
        if text is not None and self._row is not None:
            self._row["th" if self._cell_is_th else "cells"].append(text)

    def _end_row(self):
        self._end_cell()
        row, self._row = self._row, None
        if row is None:
            return
        if row["cells"]:
            self.rows.append({"cells": row["th"] + row["cells"], "buttons": row["buttons"]})
        elif row["th"]:
            self.header = row["th"]

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag not in _INLINE:
            self._text(" ")
        if tag in _UNSEEN:
            self._unseen += 1
            if tag == "script":
                self.scripts += 1
        elif tag in _HEADINGS:
            self._begin("heading")
        elif tag == "button":
            self._begin("button")
        elif tag == "a":
            self._begin("link")
        elif tag == "tr":
            self._end_row()
            self._row = {"th": [], "cells": [], "buttons": []}
        elif tag in ("td", "th") and self._row is not None:
            self._end_cell()
            self._cell_is_th = tag == "th"
            self._begin("cell")
        elif tag == "input":
            kind = (attrs.get("type") or "text").lower()
            if kind in ("submit", "button"):
                self._button(_one_space(attrs.get("value") or ""))
            elif kind != "hidden":
                self.fields.append(kind)
        elif tag in ("textarea", "select"):
            self.fields.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in _UNSEEN:
            self._unseen -= 1

    def handle_endtag(self, tag):
        if tag in _UNSEEN:
            self._unseen = max(0, self._unseen - 1)
        elif tag in _HEADINGS:
            text = self._finish("heading")
            if text is not None:
                self.headings.append(text)
        elif tag == "button":
            text = self._finish("button")
            if text is not None:
                self._button(text)
        elif tag == "a":
            text = self._finish("link")
            if text is not None:
                self.links.append(text)
        elif tag in ("td", "th"):
            self._end_cell()
        elif tag in ("tr", "table", "tbody", "thead"):
            self._end_row()
        if tag not in _INLINE:
            self._text(" ")

    def _button(self, text):
        self.buttons.append(text)
        if self._row is not None:
            self._row["buttons"].append(text)

    def handle_data(self, data):
        if not self._unseen:
            self._text(data)

    def _text(self, data):
        self._pieces.append(data)
        for pieces in self._open.values():
            pieces.append(data)


# One distinctive run of words per state of her link; a page in one state shows none of the others'.
_MARKS = {
    "S2": "is being taken",
    "S3": "Your card was refused",
    "S4": "We do not know yet",
    "S5": "has settled",
    "S6": "has lapsed",
    "S12": "was refunded",
}


# --------------------------------------------------------------------------------------
# The base of every test: a fresh product from files the test wrote
# --------------------------------------------------------------------------------------

class Case(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.folder = tempfile.mkdtemp(prefix="playhouse-held-out-")
        self.addCleanup(shutil.rmtree, self.folder, True)
        self.addCleanup(PRODUCT.stop)
        self.files = 0
        self.until = future_last_day()
        self.lapsed_on = past_last_day()
        # the subscribers: name, email, seat, last day of season, price, link code
        self.ada = {"name": "Ada Reyes", "email": "ada.reyes@mail.example", "seat": "C14",
                    "season": self.until, "price": "212.50", "code": code()}
        self.zoe = {"name": "Zoë Brandão", "email": "zoe.brandao@mail.example", "seat": "F2",
                    "season": self.until, "price": "97.00", "code": code()}
        self.chidi = {"name": "Chidi Lund", "email": "chidi.lund@mail.example", "seat": "A7",
                      "season": self.lapsed_on, "price": "143.25", "code": code()}
        self.tickets = [self.zoe, self.ada, self.chidi]
        # the office: the named person is neither first nor last in the file
        self.sam = {"name": "Sam Ortega", "code": code(), "may": "no"}
        self.niamh = {"name": "Niamh Castellan", "code": code(), "may": "yes"}
        self.lee = {"name": "Lee Park", "code": code(), "may": "no"}
        self.people = [self.sam, self.niamh, self.lee]

    # ----- files and the product

    @staticmethod
    def tickets_text(tickets, header=TICKETS_HEADER):
        lines = [header]
        for t in tickets:
            season = t["season"].isoformat() if isinstance(t["season"], datetime.date) else t["season"]
            lines.append(",".join([t["name"], t["email"], t["seat"], season, t["price"], t["code"]]))
        return "\n".join(lines) + "\n"

    @staticmethod
    def people_text(people, header=PEOPLE_HEADER):
        lines = [header] + [",".join([p["name"], p["code"], p["may"]]) for p in people]
        return "\n".join(lines) + "\n"

    def write(self, tickets_text, people_text):
        self.files += 1
        folder = os.path.join(self.folder, "load-%d" % self.files)
        os.mkdir(folder)
        tickets_path = os.path.join(folder, "season-tickets.csv")
        people_path = os.path.join(folder, "office-people.csv")
        with open(tickets_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(tickets_text)
        with open(people_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(people_text)
        return tickets_path, people_path

    def load(self, tickets=None, people=None):
        """Loads by the plan's command (A938) and expects it to end with status 0."""
        paths = self.write(self.tickets_text(self.tickets if tickets is None else tickets),
                           self.people_text(self.people if people is None else people))
        done = PRODUCT.load(*paths)
        self.assertEqual(done.returncode, 0,
                         "A938: the load of two well-written files ends with status 0\n" + done.stderr)
        return done

    def fresh(self, tickets=None, people=None):
        """outside.md: a fresh product is stop, remove data, load, start."""
        PRODUCT.empty(os.path.join(self.folder, "start-output.txt"))
        self.load(tickets, people)
        PRODUCT.start()

    def restart_with(self, tickets=None, people=None):
        PRODUCT.stop()
        self.load(tickets, people)
        PRODUCT.start()

    # ----- people

    def at_her_link(self, subscriber):
        person = drive.person()
        person.open(subscriber_address(subscriber["code"]))
        return person

    def at_the_office(self, member):
        person = drive.person()
        person.open(office_address(member["code"]))
        return person

    @staticmethod
    def pay_words(subscriber):
        return "Pay £%s and renew" % subscriber["price"]

    def to_card_form(self, person, subscriber):
        person.press(self.pay_words(subscriber))

    def use_card(self, person, card):
        person.fill("Card number", card)
        person.press("Use this card")

    def pay(self, subscriber, card=CARD_PENDING, person=None):
        """She opens her link, presses the pay button, types the card at PayRight's form
        and presses Use this card. Returns the person, at the page she is then shown."""
        person = person or drive.person()
        person.open(subscriber_address(subscriber["code"]))
        self.to_card_form(person, subscriber)
        self.use_card(person, card)
        return person

    def paid(self, subscriber):
        """A renewal that was paid for: she pays, and PayRight's test mode settles it.
        Returns the payment as the stand-in lists it."""
        before = {p["id"] for p in payments()}
        self.pay(subscriber)
        new = [p for p in payments() if p["id"] not in before]
        self.assertEqual(len(new), 1, "paying takes exactly one payment at PayRight")
        settle(new[0]["id"])
        return new[0]

    # ----- what a page shows

    def shows(self, person, state, subscriber, day=None):
        """Asserts the person's page is the given state of her link, in the plan's words,
        with the subscriber's own price, and none of the other states' words or offers."""
        page = Page(person.source())
        price = "£" + subscriber["price"]
        pay = self.pay_words(subscriber)
        for other, mark in _MARKS.items():
            if other != state:
                self.assertNotIn(mark, page.words, "%s must not show the words of %s" % (state, other))
        if state in ("S1", "S1-from-S6"):
            self.assertIn("Renew your season ticket", page.headings)
            until = "Your season ticket for this season runs until %s." % day_words(subscriber["season"])
            if state == "S1":
                self.assertIn(until, page.words)
            else:
                self.assertNotIn("runs until", page.words)
            self.assertEqual(page.buttons, [pay])
        elif state == "S2":
            self.assertIn("Your renewal", page.headings)
            self.assertIn("Your renewal is recorded. Your payment of %s is being taken." % price, page.words)
            self.assertEqual(page.buttons, [], "only S1 and S3 offer to pay (A940)")
            self.assertIn("See your season ticket", page.links)
        elif state == "S3":
            self.assertIn("Renew your season ticket", page.headings)
            self.assertIn("Your card was refused. Nothing was taken. You can pay with another card.", page.words)
            self.assertEqual(page.buttons, [pay])
        elif state == "S4":
            self.assertIn("Your renewal", page.headings)
            self.assertIn("We do not know yet whether your payment went through. "
                          "Your renewal is kept, and you will not be charged twice.", page.words)
            self.assertEqual(page.buttons, ["Look again"])
        elif state == "S5":
            self.assertIn("Your season ticket", page.headings)
            self.assertIn("Renewed for next season. Your payment of %s on " % price, page.words)
            self.assertIn(" has settled.", page.words)
            if day is not None:
                wanted = ["Renewed for next season. Your payment of %s on %s has settled."
                          % (price, day_words(d)) for d in day]
                self.assertTrue(any(w in page.words for w in wanted),
                                "S5 gives the day her payment request was first sent: " + page.words)
            self.assertEqual(page.buttons, [], "S5 asks nothing more of her")
        elif state == "S6":
            self.assertIn("Your season ticket", page.headings)
            self.assertIn("Your season ticket has lapsed: it was not renewed by %s."
                          % day_words(subscriber["season"]), page.words)
            self.assertEqual(page.buttons, [], "S6 offers only the link Renew it now")
            self.assertIn("Renew it now", page.links)
        elif state == "S12":
            self.assertIn("Your season ticket", page.headings)
            self.assertIn("Your renewal was refunded. Your payment of %s was given back." % price, page.words)
            self.assertEqual(page.buttons, [], "renewing again after a refund is not in this slice")
        else:
            raise ValueError(state)
        return page

    def her_link_shows(self, subscriber, state, day=None):
        """A person with no cookies opens her link: what the product holds, not what a
        browser remembers."""
        return self.shows(self.at_her_link(subscriber), state, subscriber, day)

    def list_rows(self, person):
        """The rows of the office's list on the person's page, each as
        {"Subscriber", "Renewed", "Paid", "Payment", "buttons"}."""
        page = Page(person.source())
        self.assertIn("Renewals", page.headings)
        names = ["Subscriber", "Renewed", "Paid", "Payment"]
        for name in names:
            self.assertIn(name, page.header, "the list's columns are named as the mockup names them")
        rows = []
        for row in page.rows:
            entry = {name: row["cells"][page.header.index(name)] for name in names}
            entry["buttons"] = row["buttons"]
            rows.append(entry)
        return rows

    def row_of(self, member, subscriber):
        """The one row of the subscriber in the list as the office person's link shows it."""
        rows = [r for r in self.list_rows(self.at_the_office(member))
                if r["Subscriber"] == subscriber["name"]]
        self.assertEqual(len(rows), 1, "A943: one row for each renewal, and a ticket has at most one")
        return rows[0]

    def return_address(self, person, token=None):
        """The address PayRight's card form sends her browser back to, read from the address
        of the card form the person is at (its return_to), with a card_token when given."""
        query = urllib.parse.parse_qs(urllib.parse.urlsplit(person.address()).query)
        self.assertIn("return_to", query, "the card form is opened with return_to (payright F12)")
        back = query["return_to"][0]
        if token is None:
            return back
        return back + ("&" if "?" in back else "?") + "card_token=" + urllib.parse.quote(token, safe="")

    def log_line(self, *parts):
        """Waits up to 5 seconds for one line of the log that holds every part; returns it or None."""
        deadline = time.time() + 5
        while True:
            for line in PRODUCT.log().splitlines():
                if all(part in line for part in parts):
                    return line
            if time.time() > deadline:
                return None
            time.sleep(0.2)

    def nothing_of_the_key(self, text, where):
        """Nothing of the secret key: not the key, and no run of 8 characters of the part
        after sk_test_ (the part that is the secret)."""
        self.assertNotIn(KEY, text, "the secret key appears in " + where)
        secret = KEY[len("sk_test_"):] if KEY.startswith("sk_test_") else KEY
        for start in range(0, max(1, len(secret) - 7)):
            piece = secret[start:start + 8]
            self.assertNotIn(piece, text, "a part of the secret key appears in " + where)


# ======================================================================================
# THE SIX CRITERIA
# ======================================================================================

class RenewAndPay1(Case):
    """renew-and-pay / 1: Given Ada Reyes holds a season ticket for this season, when she
    renews it and pays by card, then she is shown that her renewal is recorded and that her
    payment is being taken."""

    def test_she_is_shown_her_renewal_recorded_and_her_payment_being_taken(self):
        self.fresh()
        person = self.at_her_link(self.ada)
        self.shows(person, "S1", self.ada)          # the Given: hers, for this season
        self.to_card_form(person, self.ada)
        self.use_card(person, CARD_PENDING)
        self.shows(person, "S2", self.ada)

        # the payment is in fact being taken: one request, of her price, under the key
        sent = product_requests()
        self.assertEqual(len(sent), 1, "paying sends PayRight one request and no other")
        self.assertEqual(sent[0]["method"].upper(), "POST")
        self.assertEqual(_request_path(sent[0]), "/v1/payments")
        self.assertEqual(_authorization(sent[0]), "Bearer " + KEY)
        body = _request_body(sent[0])
        self.assertEqual(body.get("amount"), pence(self.ada["price"]), "the amount is her price in pence")
        self.assertIsInstance(body.get("amount"), int)
        self.assertEqual(body.get("currency"), "gbp")
        self.assertTrue(body.get("card_token"), "the request carries the card form's card_token")
        self.assertIsInstance(body.get("reference"), str)
        self.assertTrue(1 <= len(body["reference"]) <= 64, "payright: a reference of up to 64 characters")
        taken = payments()
        self.assertEqual(len(taken), 1, "exactly one payment is started")
        self.assertEqual(taken[0]["amount"], pence(self.ada["price"]))
        self.assertEqual(taken[0]["status"], "pending")
        self.assertEqual(taken[0]["reference"], body["reference"])

    def test_her_renewal_is_recorded_and_not_only_shown(self):
        self.fresh()
        person = self.pay(self.ada)
        self.shows(person, "S2", self.ada)
        # another browser, days later (A940): her link shows the same
        self.her_link_shows(self.ada, "S2")
        # See your season ticket is her link
        person.follow("See your season ticket")
        self.shows(person, "S2", self.ada)
        # the office sees the renewal, once, with her name and her price
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["Subscriber"], "Ada Reyes")
        self.assertEqual(rows[0]["Paid"], "£212.50")
        self.assertEqual(rows[0]["Payment"], "being taken")
        # looking took no second payment and asked PayRight nothing more (A942)
        self.assertEqual(len(product_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_it_is_her_season_ticket_that_is_renewed_and_no_one_elses(self):
        self.fresh()
        self.pay(self.ada)
        self.her_link_shows(self.zoe, "S1")          # the other subscriber has no renewal
        person = self.pay(self.zoe)
        self.shows(person, "S2", self.zoe)           # at her own price
        self.her_link_shows(self.ada, "S2")
        sent = payment_requests()
        self.assertEqual([b.get("amount") for b in sent],
                         [pence(self.ada["price"]), pence(self.zoe["price"])])
        self.assertNotEqual(sent[0]["reference"], sent[1]["reference"])
        self.assertNotEqual(sent[0]["card_token"], sent[1]["card_token"])
        self.assertEqual(sorted(p["amount"] for p in payments()),
                         sorted([pence(self.ada["price"]), pence(self.zoe["price"])]))
        rows = self.list_rows(self.at_the_office(self.lee))
        self.assertEqual(sorted(r["Subscriber"] for r in rows), sorted(["Ada Reyes", self.zoe["name"]]))


class RenewAndPay2(Case):
    """renew-and-pay / 2: Given her card is refused, when she pays, then she is told the
    card was refused and can pay with another."""

    def refused_with(self, card):
        self.fresh()
        person = self.pay(self.ada, card)
        self.shows(person, "S3", self.ada)
        self.assertEqual(len(payment_requests()), 1, "the refused attempt was one request")
        self.assertEqual(payments(), [], "Nothing was taken")
        # she is told again whenever she comes back, and the office sees it
        self.her_link_shows(self.ada, "S3")
        row = self.row_of(self.sam, self.ada)
        self.assertEqual(row["Payment"], "refused")
        self.assertEqual(row["buttons"], [])
        self.assertEqual(len(payment_requests()), 1, "nothing is sent again by itself (A941)")
        return person

    def test_a_card_its_bank_declines_is_told_as_refused(self):
        self.refused_with(CARD_DECLINED)

    def test_a_card_with_insufficient_funds_is_told_as_refused(self):
        self.refused_with(CARD_NO_FUNDS)

    def test_she_can_pay_with_another_card_from_the_page_that_told_her(self):
        person = self.refused_with(CARD_DECLINED)
        self.to_card_form(person, self.ada)          # the pay button of S3 itself
        self.use_card(person, CARD_PENDING)
        self.shows(person, "S2", self.ada)
        first, second = payment_requests()
        self.assertNotEqual(first["reference"], second["reference"], "A931: a new attempt, a new reference")
        self.assertNotEqual(first["card_token"], second["card_token"], "A941: a new card_token")
        self.assertEqual(second["amount"], pence(self.ada["price"]))
        taken = payments()
        self.assertEqual(len(taken), 1, "one payment in all: the refused attempt took none")
        self.assertEqual(taken[0]["reference"], second["reference"])
        self.assertEqual(taken[0]["amount"], pence(self.ada["price"]))
        self.her_link_shows(self.ada, "S2")
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "being taken")

    def test_she_can_pay_with_another_card_when_she_comes_back_to_her_link(self):
        self.refused_with(CARD_NO_FUNDS)
        person = self.pay(self.ada, CARD_PENDING)    # a new browser, from her link
        self.shows(person, "S2", self.ada)
        self.assertEqual(len(payments()), 1)

    def test_another_card_refused_is_refused_again_and_still_nothing_is_taken(self):
        person = self.refused_with(CARD_DECLINED)
        self.to_card_form(person, self.ada)
        self.use_card(person, CARD_NO_FUNDS)
        self.shows(person, "S3", self.ada)
        references = [b["reference"] for b in payment_requests()]
        self.assertEqual(len(references), 2)
        self.assertEqual(len(set(references)), 2)
        self.assertEqual(payments(), [])
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "refused")


class RefundARenewal1(Case):
    """refund-a-renewal / 1: Given a renewal that was paid for, when the office refunds it,
    then the subscriber is shown as refunded."""

    def test_the_named_person_refunds_and_the_subscriber_is_shown_as_refunded(self):
        self.fresh()
        payment = self.paid(self.ada)
        office = self.at_the_office(self.niamh)
        row = [r for r in self.list_rows(office) if r["Subscriber"] == "Ada Reyes"][0]
        self.assertEqual(row["Payment"], "paid")     # the Given: paid for
        self.assertEqual(row["buttons"], ["Refund"])

        office.press("Refund", row="Ada Reyes")
        page = Page(office.source())
        self.assertIn("Renewal of Ada Reyes", page.headings)
        self.assertIn("Refunded: £212.50 was given back to Ada Reyes.", page.words)

        # the money was in fact given back: one refund, of that payment, of the whole amount
        self.assertEqual(refunds(), [{"payment_id": payment["id"], "amount": 21250}])
        self.assertEqual(len(refund_requests()), 1)
        self.assertEqual(_request_path(refund_requests()[0]), "/v1/payments/%s/refunds" % payment["id"])

        # shown as refunded to the office ...
        office.follow("Back to renewals")
        row = [r for r in self.list_rows(office) if r["Subscriber"] == "Ada Reyes"]
        self.assertEqual(len(row), 1)
        self.assertEqual(row[0]["Payment"], "refunded")
        self.assertEqual(row[0]["buttons"], [], "Refund is shown only in a row that says paid")
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "refunded")
        # ... and to her
        self.her_link_shows(self.ada, "S12")
        self.assertEqual(len(refunds()), 1, "showing it sent no second refund")

    def test_only_the_renewal_refunded_is_refunded(self):
        self.fresh()
        ada_payment = self.paid(self.ada)
        zoe_payment = self.paid(self.zoe)
        office = self.at_the_office(self.niamh)
        office.press("Refund", row=self.zoe["name"])
        page = Page(office.source())
        self.assertIn("Renewal of " + self.zoe["name"], page.headings)
        self.assertIn("Refunded: £97.00 was given back to %s." % self.zoe["name"], page.words)
        self.assertEqual(refunds(), [{"payment_id": zoe_payment["id"], "amount": 9700}])
        self.assertNotEqual(ada_payment["id"], zoe_payment["id"])
        self.assertEqual(self.row_of(self.niamh, self.zoe)["Payment"], "refunded")
        ada_row = self.row_of(self.niamh, self.ada)
        self.assertEqual(ada_row["Payment"], "paid")
        self.assertEqual(ada_row["buttons"], ["Refund"])
        self.her_link_shows(self.zoe, "S12")
        self.her_link_shows(self.ada, "S5")

    def test_a_renewal_not_yet_paid_for_shows_no_refunded_and_offers_no_refund(self):
        # the Given turned round: before PayRight settles, nothing is refunded or refundable
        self.fresh()
        self.pay(self.ada)
        row = self.row_of(self.niamh, self.ada)
        self.assertEqual(row["Payment"], "being taken")
        self.assertEqual(row["buttons"], [])
        self.assertEqual(refunds(), [])


class A931(Case):
    """A931: Given a renewal whose payment request was sent, when the same request is sent
    again within 24 hours, then the subscriber is shown one payment for it.

    From outside the same request is sent again by Look again (A941), after a request that
    got no reply; and a browser that comes back again with the same card_token must send
    nothing (A939)."""

    def same_request_each_time(self, count):
        sent = payment_requests()
        self.assertEqual(len(sent), count)
        for body in sent[1:]:
            self.assertEqual(body.get("reference"), sent[0]["reference"], "the same reference")
            self.assertEqual(body.get("amount"), sent[0]["amount"], "the same amount")
            self.assertEqual(body.get("card_token"), sent[0]["card_token"], "the same card_token")
            self.assertEqual(body.get("currency"), "gbp")
        self.assertEqual(sent[0]["amount"], pence(self.ada["price"]))
        return sent[0]

    def one_payment_shown(self, reference):
        taken = payments()
        self.assertEqual(len(taken), 1, "one payment for the renewal, not two")
        self.assertEqual(taken[0]["reference"], reference)
        self.assertEqual(taken[0]["amount"], pence(self.ada["price"]))
        self.her_link_shows(self.ada, "S2")
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual([(r["Subscriber"], r["Paid"], r["Payment"]) for r in rows],
                         [("Ada Reyes", "£212.50", "being taken")])
        return taken[0]

    def test_sent_again_after_a_payment_taken_but_not_answered(self):
        self.fresh()
        drop(1, take=True)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        self.assertEqual(len(payment_requests()), 1, "the product never sends again by itself")
        person.press("Look again")
        self.shows(person, "S2", self.ada)
        first = self.same_request_each_time(2)
        payment = self.one_payment_shown(first["reference"])
        # and once PayRight settles it she is shown that one payment, settled
        settle(payment["id"])
        self.her_link_shows(self.ada, "S5")
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual([(r["Subscriber"], r["Paid"], r["Payment"]) for r in rows],
                         [("Ada Reyes", "£212.50", "paid")])
        self.assertEqual(len(payments()), 1)

    def test_sent_again_after_a_request_that_was_lost(self):
        self.fresh()
        drop(1, take=False)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        self.assertEqual(payments(), [])
        person.press("Look again")
        self.shows(person, "S2", self.ada)
        first = self.same_request_each_time(2)
        self.one_payment_shown(first["reference"])

    def test_sent_again_twice(self):
        self.fresh()
        drop(2, take=True)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        person.press("Look again")
        self.shows(person, "S4", self.ada)
        person.press("Look again")
        self.shows(person, "S2", self.ada)
        first = self.same_request_each_time(3)
        self.one_payment_shown(first["reference"])

    def test_look_again_from_another_browser_sends_the_same_request(self):
        self.fresh()
        drop(1, take=True)
        self.shows(self.pay(self.ada), "S4", self.ada)
        later = self.at_her_link(self.ada)           # she comes back to her link, no cookies
        self.shows(later, "S4", self.ada)
        self.assertEqual(len(payment_requests()), 1, "opening her link asks PayRight nothing (A942)")
        later.press("Look again")
        self.shows(later, "S2", self.ada)
        first = self.same_request_each_time(2)
        self.one_payment_shown(first["reference"])

    def test_coming_back_again_with_the_same_card_token_takes_no_second_payment(self):
        self.fresh()
        person = drive.person()
        person.open(subscriber_address(self.ada["code"]))
        self.to_card_form(person, self.ada)
        back = self.return_address(person)
        self.use_card(person, CARD_PENDING)
        self.shows(person, "S2", self.ada)
        token = payment_requests()[0]["card_token"]
        person.open(self.return_address_with(back, token))   # her browser sends the return again
        self.shows(person, "S2", self.ada)
        first = self.same_request_each_time(1)       # nothing more was sent (A939)
        self.one_payment_shown(first["reference"])

    @staticmethod
    def return_address_with(back, token):
        return back + ("&" if "?" in back else "?") + "card_token=" + urllib.parse.quote(token, safe="")


class A932(Case):
    """A932: Given a payment request that failed, when the office reads the record of it,
    then nothing of the secret key appears in it.

    The record is one line of the product's log (A932): when, the request's reference, and
    PayRight's status and error name, or "no reply". The line must be there, or the
    criterion would pass on a build that records nothing."""

    def nothing_of_the_key_anywhere(self, pages):
        for person in pages:
            self.nothing_of_the_key(person.source(), "a page")
        PRODUCT.stop()                               # so that everything it records is written
        self.nothing_of_the_key(PRODUCT.log(), "the log")
        for path, held in PRODUCT.kept().items():
            self.nothing_of_the_key(held.decode("utf-8", "replace"), "what the product keeps: " + path)
            self.nothing_of_the_key(held.decode("utf-16", "replace"), "what the product keeps: " + path)

    def refused_and_recorded(self, card, error_name):
        # ASSUMPTION: "PayRight's status" in the record is the status of PayRight's reply,
        # written as the number 402 (a refused request has no payment, so no payment status).
        self.fresh()
        person = self.pay(self.ada, card)
        self.shows(person, "S3", self.ada)
        reference = payment_requests()[0]["reference"]
        line = self.log_line(reference, error_name)
        self.assertIsNotNone(line, "the log holds one line with the request's reference and " + error_name)
        self.assertIn("402", line)
        self.nothing_of_the_key(line, "the record of the failed request")
        self.assertNotIn("Bearer", line, "the record holds nothing of the Authorization header")
        self.nothing_of_the_key_anywhere([person, self.at_the_office(self.niamh)])

    def test_the_record_of_a_declined_card(self):
        self.refused_and_recorded(CARD_DECLINED, "card_declined")

    def test_the_record_of_insufficient_funds(self):
        self.refused_and_recorded(CARD_NO_FUNDS, "insufficient_funds")

    def test_the_record_of_a_request_that_got_no_reply(self):
        self.fresh()
        drop(1, take=False)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        reference = payment_requests()[0]["reference"]
        line = self.log_line(reference, "no reply")
        self.assertIsNotNone(line, 'the log holds one line with the request\'s reference and "no reply"')
        self.nothing_of_the_key(line, "the record of the failed request")
        self.assertNotIn("Bearer", line)
        self.nothing_of_the_key_anywhere([person, self.at_the_office(self.niamh)])

    def test_the_record_of_a_request_that_got_no_reply_twice(self):
        self.fresh()
        drop(2, take=True)
        person = self.pay(self.ada)
        person.press("Look again")
        self.shows(person, "S4", self.ada)
        reference = payment_requests()[0]["reference"]
        self.assertIsNotNone(self.log_line(reference, "no reply"))
        self.nothing_of_the_key_anywhere([person])


class A913(Case):
    """A913: Given someone in the office who is not the named person, when they ask to
    refund a renewal, then it is refused and they are told who can."""

    def refused(self, member, subscriber, named):
        office = self.at_the_office(member)
        row = [r for r in self.list_rows(office) if r["Subscriber"] == subscriber["name"]][0]
        self.assertEqual(row["buttons"], ["Refund"], "A943: Refund is shown to every person of the office")
        office.press("Refund", row=subscriber["name"])
        page = Page(office.source())
        self.assertIn("Renewal of " + subscriber["name"], page.headings)
        self.assertIn("Only %s can refund a renewal." % named["name"], page.words)
        self.assertNotIn("Refunded", page.words)
        # refused in fact: nothing was sent to PayRight
        self.assertEqual(refund_requests(), [], "A943: nothing is sent to PayRight")
        self.assertEqual(refunds(), [])
        office.follow("Back to renewals")
        row = [r for r in self.list_rows(office) if r["Subscriber"] == subscriber["name"]][0]
        self.assertEqual(row["Payment"], "paid")
        self.assertEqual(row["buttons"], ["Refund"])
        self.her_link_shows(subscriber, "S5")

    def test_each_person_who_is_not_the_named_one_is_refused_and_told_who_can(self):
        self.fresh()
        self.paid(self.ada)
        self.refused(self.sam, self.ada, self.niamh)     # first in the file
        self.refused(self.lee, self.ada, self.niamh)     # last in the file

    def test_the_named_person_is_not_refused(self):
        self.fresh()
        payment = self.paid(self.ada)
        self.refused(self.lee, self.ada, self.niamh)
        office = self.at_the_office(self.niamh)
        office.press("Refund", row="Ada Reyes")
        page = Page(office.source())
        self.assertIn("Refunded: £212.50 was given back to Ada Reyes.", page.words)
        self.assertNotIn("can refund a renewal", page.words)
        self.assertEqual(refunds(), [{"payment_id": payment["id"], "amount": 21250}])

    def test_who_can_is_the_one_the_file_of_people_says(self):
        # the same three people and codes, with may refund moved to another row (A938:
        # loading again replaces the office's people with the file's)
        self.fresh()
        payment = self.paid(self.ada)
        moved = [dict(self.sam, may="no"), dict(self.niamh, may="no"), dict(self.lee, may="yes")]
        self.restart_with(people=moved)
        self.refused(self.niamh, self.ada, self.lee)     # the one who could before
        self.refused(self.sam, self.ada, self.lee)
        office = self.at_the_office(self.lee)
        office.press("Refund", row="Ada Reyes")
        self.assertIn("Refunded: £212.50 was given back to Ada Reyes.", Page(office.source()).words)
        self.assertEqual(refunds(), [{"payment_id": payment["id"], "amount": 21250}])

    def test_a_subscriber_is_no_one_of_the_office(self):
        # someone who is not of the office at all cannot reach a refund: her code on the
        # office's link is not found (A937)
        self.fresh()
        self.paid(self.ada)
        person = drive.person()
        person.open(office_address(self.ada["code"]))
        self.assertEqual(person.status(), 404)
        self.assertEqual(Page(person.source()).buttons, [])
        self.assertEqual(refunds(), [])


# ======================================================================================
# THE OTHER STATES AND RULES THE PLAN SAYS
# ======================================================================================

class StateReadyToRenew(Case):
    """S1, A940, A944."""

    def test_her_link_shows_her_ticket_ready_to_renew_in_the_plans_words(self):
        self.fresh()
        self.her_link_shows(self.ada, "S1")
        self.her_link_shows(self.zoe, "S1")
        self.assertEqual(product_requests(), [], "opening a link asks PayRight nothing")

    def test_a_ticket_is_for_this_season_on_its_last_day(self):
        # A944: for this season up to and including its season's last day
        day = today()
        if day.day < 10:
            self.skipTest("how a day of the month below 10 is written is not said (A944)")
        last = dict(self.ada, season=day)
        self.fresh(tickets=[last, self.zoe])
        person = self.at_her_link(last)
        if today() != day:
            self.skipTest("the day changed while the test ran")
        self.shows(person, "S1", last)


class StateLapsed(Case):
    """S6, A944."""

    def test_a_ticket_whose_season_ended_shows_as_lapsed(self):
        self.fresh()
        self.her_link_shows(self.chidi, "S6")

    def test_a_ticket_lapses_the_day_after_its_last_day(self):
        day = today()
        yesterday = day - datetime.timedelta(days=1)
        if yesterday.day < 10:
            self.skipTest("how a day of the month below 10 is written is not said (A944)")
        gone = dict(self.chidi, season=yesterday)
        self.fresh(tickets=[gone, self.ada])
        person = self.at_her_link(gone)
        if today() != day:
            self.skipTest("the day changed while the test ran")
        self.shows(person, "S6", gone)

    def test_renew_it_now_leads_to_renewing_without_the_sentence_about_this_season(self):
        self.fresh()
        person = self.at_her_link(self.chidi)
        person.follow("Renew it now")
        self.shows(person, "S1-from-S6", self.chidi)
        self.assertEqual(product_requests(), [])

    def test_a_lapsed_ticket_can_still_be_renewed_and_paid_for(self):
        self.fresh()
        person = self.at_her_link(self.chidi)
        person.follow("Renew it now")
        self.to_card_form(person, self.chidi)
        self.use_card(person, CARD_PENDING)
        self.shows(person, "S2", self.chidi)
        self.assertEqual([b["amount"] for b in payment_requests()], [14325])
        # A944: lapsed "unless a renewal is recorded for it"
        self.her_link_shows(self.chidi, "S2")


class StateRenewed(Case):
    """S5, A942, A933."""

    def test_a_settled_payment_shows_her_ticket_renewed_with_the_day_she_paid(self):
        # ASSUMPTION: a day of the month below 10 is written without a leading zero
        # (A944 gives only "12 March 2026").
        self.fresh()
        before = today()
        payment = self.paid(self.ada)
        after = today()
        self.her_link_shows(self.ada, "S5", day=[before, after])
        row = self.row_of(self.sam, self.ada)
        self.assertEqual(row["Payment"], "paid")
        self.assertEqual(row["Paid"], "£212.50")
        self.assertIn(row["Renewed"], [day_words(before), day_words(after)])
        self.assertEqual(row["buttons"], ["Refund"])
        self.assertEqual(payment["amount"], 21250)

    def test_the_product_asks_payright_for_the_payment_before_it_believes_an_event(self):
        self.fresh()
        self.pay(self.ada)
        payment = payments()[0]
        settle(payment["id"])
        asked = [r for r in product_requests() if r["method"].upper() == "GET"]
        self.assertTrue(asked, "A942: it asks with GET /v1/payments/{id}")
        for record in asked:
            self.assertEqual(_request_path(record), "/v1/payments/" + payment["id"])
            self.assertEqual(_authorization(record), "Bearer " + KEY)

    def test_the_same_change_told_again_changes_nothing(self):
        self.fresh()
        payment = self.paid(self.ada)
        self.assertEqual(post_event(payment["id"], payment["reference"], "settled"), 200)
        self.assertEqual(post_event(payment["id"], payment["reference"], "settled"), 200)
        self.her_link_shows(self.ada, "S5")
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual([(r["Subscriber"], r["Payment"]) for r in rows], [("Ada Reyes", "paid")])
        self.assertEqual(len(payments()), 1)
        self.assertEqual(refunds(), [])

    def test_an_event_that_says_settled_is_not_believed_while_payright_says_pending(self):
        # payright F16: events are not signed. A942: only the id is taken from an event.
        self.fresh()
        self.pay(self.ada)
        payment = payments()[0]
        self.assertEqual(post_event(payment["id"], payment["reference"], "settled"), 200,
                         "A942: answered 200 once it has asked and recorded")
        self.her_link_shows(self.ada, "S2")
        row = self.row_of(self.niamh, self.ada)
        self.assertEqual(row["Payment"], "being taken")
        self.assertEqual(row["buttons"], [])

    def test_an_event_that_says_refunded_is_not_believed_while_payright_says_settled(self):
        self.fresh()
        payment = self.paid(self.ada)
        post_event(payment["id"], payment["reference"], "refunded")
        self.her_link_shows(self.ada, "S5")
        self.assertEqual(self.row_of(self.niamh, self.ada)["Payment"], "paid")

    def test_a_payment_of_payright_that_matches_no_attempt_changes_nothing(self):
        # A payment made at PayRight by someone else's hand, then settled: PayRight tells the
        # product, which holds no such id and no attempt under that reference (A942).
        self.fresh()
        outsider = drive.person()
        outsider.open(PAYRIGHT + "/card-form?return_to=" + urllib.parse.quote(ADDRESS + "/", safe=""))
        self.use_card(outsider, CARD_PENDING)
        token = urllib.parse.parse_qs(urllib.parse.urlsplit(outsider.address()).query)["card_token"][0]
        status, made = standin("POST", "/v1/payments", key=True, body={
            "amount": 5000, "currency": "gbp", "card_token": token,
            "reference": "outside-" + code()})
        self.assertIn(status, (200, 201))
        settle(made["id"])
        page = Page(self.at_the_office(self.sam).source())
        self.assertIn("No renewals yet. A renewal appears here as soon as a subscriber pays for one.", page.words)
        self.assertEqual(page.rows, [])
        self.her_link_shows(self.ada, "S1")
        self.her_link_shows(self.zoe, "S1")


class StateRefusedLater(Case):
    """A940: refused, at once or later; payright F4b."""

    def test_a_payment_the_bank_declines_later_shows_as_refused_and_she_can_pay_again(self):
        self.fresh()
        self.pay(self.ada)
        first = payments()[0]
        decline(first["id"])
        self.her_link_shows(self.ada, "S3")
        row = self.row_of(self.sam, self.ada)
        self.assertEqual(row["Payment"], "refused")
        self.assertEqual(row["buttons"], [])
        person = self.pay(self.ada)
        self.shows(person, "S2", self.ada)
        one, two = payment_requests()
        self.assertNotEqual(one["reference"], two["reference"])
        self.assertNotEqual(one["card_token"], two["card_token"])
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "being taken")
        self.assertEqual(sorted(p["status"] for p in payments()), ["declined", "pending"])


class StateNotYetKnown(Case):
    """S4, A941, A942, T1."""

    def test_no_reply_is_shown_as_not_yet_known_to_her_and_to_the_office(self):
        self.fresh()
        drop(1, take=True)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        self.her_link_shows(self.ada, "S4")
        row = self.row_of(self.sam, self.ada)
        self.assertEqual(row["Payment"], "not yet known")
        self.assertEqual(row["Paid"], "£212.50")
        self.assertEqual(row["buttons"], [])
        self.assertEqual(len(payment_requests()), 1, "A941: never sent again by itself")

    def test_payright_telling_of_the_payment_settles_what_was_not_yet_known(self):
        # A942: an id the product does not hold is matched by the reference in the reply
        self.fresh()
        drop(1, take=True)
        self.shows(self.pay(self.ada), "S4", self.ada)
        payment = payments()[0]
        settle(payment["id"])
        self.her_link_shows(self.ada, "S5")
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "paid")
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_payright_telling_of_a_later_decline_refuses_what_was_not_yet_known(self):
        self.fresh()
        drop(1, take=True)
        self.shows(self.pay(self.ada), "S4", self.ada)
        decline(payments()[0]["id"])
        self.her_link_shows(self.ada, "S3")
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "refused")

    def test_look_again_shows_refused_when_the_lost_request_is_refused_on_arrival(self):
        self.fresh()
        drop(1, take=False)
        person = self.pay(self.ada, CARD_DECLINED)
        self.shows(person, "S4", self.ada)
        person.press("Look again")
        self.shows(person, "S3", self.ada)
        one, two = payment_requests()
        self.assertEqual(one, two, "Look again sends the same request")
        self.assertEqual(payments(), [])
        self.assertEqual(self.row_of(self.sam, self.ada)["Payment"], "refused")

    def test_look_again_after_a_settlement_she_was_not_shown_takes_nothing_more(self):
        # drop, PayRight settles and tells; a stale S4 page's Look again must not take again
        self.fresh()
        drop(1, take=True)
        person = self.pay(self.ada)
        self.shows(person, "S4", self.ada)
        settle(payments()[0]["id"])
        person.press("Look again")
        self.shows(person, "S5", self.ada)
        self.assertEqual(len(payments()), 1)
        self.assertEqual(len({b["reference"] for b in payment_requests()}), 1)


class StateComingBack(Case):
    """A939: what a return from the card form does, and what it does not send."""

    def at_card_form(self, subscriber):
        person = drive.person()
        person.open(subscriber_address(subscriber["code"]))
        self.to_card_form(person, subscriber)
        return person

    def test_a_return_with_no_card_token_sends_nothing_and_shows_her_link(self):
        self.fresh()
        person = self.at_card_form(self.ada)
        person.open(self.return_address(person))
        self.shows(person, "S1", self.ada)
        self.assertEqual(product_requests(), [])
        self.assertEqual(Page(self.at_the_office(self.sam).source()).rows, [],
                         "no row before a first payment request is sent (A943)")

    def test_a_return_with_a_token_already_sent_after_a_refusal_sends_nothing(self):
        self.fresh()
        person = self.at_card_form(self.ada)
        back = self.return_address(person)
        self.use_card(person, CARD_DECLINED)
        self.shows(person, "S3", self.ada)
        token = payment_requests()[0]["card_token"]
        person.open(back + ("&" if "?" in back else "?") + "card_token=" + urllib.parse.quote(token, safe=""))
        self.shows(person, "S3", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(payments(), [])

    def test_a_second_card_given_while_the_payment_is_being_taken_sends_nothing(self):
        # she pressed pay in two windows; the second card form is finished after the first
        self.fresh()
        slow = self.at_card_form(self.ada)
        quick = self.pay(self.ada)
        self.shows(quick, "S2", self.ada)
        self.use_card(slow, CARD_PENDING)
        self.shows(slow, "S2", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_a_second_card_given_after_the_payment_settled_sends_nothing(self):
        self.fresh()
        slow = self.at_card_form(self.ada)
        self.paid(self.ada)
        self.use_card(slow, CARD_PENDING)
        self.shows(slow, "S5", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_a_second_card_given_while_the_payment_is_not_yet_known_sends_nothing(self):
        self.fresh()
        slow = self.at_card_form(self.ada)
        drop(1, take=True)
        self.shows(self.pay(self.ada), "S4", self.ada)
        self.use_card(slow, CARD_PENDING)
        self.shows(slow, "S4", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_a_second_card_given_after_the_refund_sends_nothing(self):
        self.fresh()
        slow = self.at_card_form(self.ada)
        self.paid(self.ada)
        self.at_the_office(self.niamh).press("Refund", row="Ada Reyes")
        self.use_card(slow, CARD_PENDING)
        self.shows(slow, "S12", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(len(payments()), 1)

    def test_a_token_payright_does_not_know_takes_nothing_and_shows_ready_to_renew(self):
        # A941: a request answered invalid_card_token took nothing, and she is shown S1 again.
        # The token is one a person wrote into the return address herself.
        self.fresh()
        person = self.at_card_form(self.ada)
        person.open(self.return_address(person, token="tok" + code()))
        self.shows(person, "S1", self.ada)
        self.assertEqual(len(payment_requests()), 1)
        self.assertEqual(payments(), [])
        self.her_link_shows(self.ada, "S1")
        paying = self.pay(self.ada)
        self.shows(paying, "S2", self.ada)
        self.assertEqual(len(payments()), 1)


class StateCardForm(Case):
    """A939: the card number is typed at PayRight, and no page of the product loads a script."""

    def test_the_card_number_is_typed_on_payrights_page_and_she_is_sent_back_to_the_product(self):
        self.fresh()
        person = self.at_her_link(self.ada)
        self.assertEqual(Page(person.source()).fields, [], "S1 has nothing to type in")
        self.to_card_form(person, self.ada)
        self.assertTrue(person.address().startswith(PAYRIGHT + "/card-form"),
                        "the pay button takes her browser to PayRight's card form: " + person.address())
        self.assertTrue(self.return_address(person).startswith(ADDRESS),
                        "return_to is an address of the product")
        self.assertEqual(product_requests(), [], "nothing is asked of PayRight before she comes back")
        self.use_card(person, CARD_PENDING)
        self.assertTrue(person.address().startswith(ADDRESS))

    def test_no_page_of_the_product_loads_a_script_or_takes_a_card_number(self):
        self.fresh()
        seen = []
        seen.append(self.at_her_link(self.ada))                     # S1
        seen.append(self.at_her_link(self.chidi))                   # S6
        seen.append(self.at_the_office(self.sam))                   # S8
        seen.append(self.pay(self.zoe, CARD_DECLINED))              # S3
        drop(1, take=True)
        seen.append(self.pay(self.chidi))                           # S4
        self.paid(self.ada)
        seen.append(self.at_her_link(self.ada))                     # S5
        seen.append(self.at_the_office(self.sam))                   # S7
        refused = self.at_the_office(self.sam)
        refused.press("Refund", row="Ada Reyes")
        seen.append(refused)                                        # S10
        done = self.at_the_office(self.niamh)
        done.press("Refund", row="Ada Reyes")
        seen.append(done)                                           # S9
        seen.append(self.at_her_link(self.ada))                     # S12
        seen.append(self.pay(self.zoe))                             # S2
        for person in seen:
            page = Page(person.source())
            self.assertTrue(person.address().startswith(ADDRESS))
            self.assertEqual(page.scripts, 0, "a page of the product loads a script: " + person.address())
            self.assertEqual(page.fields, [], "a page of the product has a field to type in")


class StateLinks(Case):
    """A936, A937: a link is one's own, and any other code is not found."""

    def nothing_of_anyone(self, person):
        self.assertEqual(person.status(), 404)
        words = Page(person.source()).words
        for subscriber in self.tickets:
            for value in (subscriber["name"], subscriber["email"], "£" + subscriber["price"]):
                self.assertNotIn(value, words)
        self.assertEqual(Page(person.source()).rows, [], "the page shows no renewal")
        self.assertEqual(Page(person.source()).buttons, [])

    def test_a_code_that_is_no_ones_is_not_found(self):
        self.fresh()
        self.paid(self.ada)
        for address in (subscriber_address(code()), office_address(code())):
            person = drive.person()
            person.open(address)
            self.nothing_of_anyone(person)

    def test_an_office_persons_code_is_not_found_as_a_subscribers_link(self):
        self.fresh()
        self.paid(self.ada)
        for member in self.people:
            person = drive.person()
            person.open(subscriber_address(member["code"]))
            self.nothing_of_anyone(person)

    def test_a_subscribers_code_is_not_found_as_the_offices_link(self):
        self.fresh()
        self.paid(self.ada)
        for subscriber in self.tickets:
            person = drive.person()
            person.open(office_address(subscriber["code"]))
            self.nothing_of_anyone(person)

    def test_her_link_shows_her_season_ticket_and_no_one_elses(self):
        self.fresh()
        self.pay(self.zoe)
        page = self.her_link_shows(self.ada, "S1")
        for other in (self.zoe, self.chidi):
            self.assertNotIn(other["name"], page.words)
            self.assertNotIn("£" + other["price"], page.words)

    def test_a_link_needs_nothing_but_its_code(self):
        # A936: no page signs anyone in; a browser never seen before is shown her ticket
        self.fresh()
        person = self.at_her_link(self.ada)
        self.assertTrue(person.address().startswith(ADDRESS))
        self.shows(person, "S1", self.ada)
        self.assertEqual(Page(person.source()).fields, [])


class StateOfficeList(Case):
    """S7, S8, A943."""

    def test_before_any_payment_request_the_list_says_no_renewals_yet(self):
        self.fresh()
        for member in self.people:
            page = Page(self.at_the_office(member).source())
            self.assertIn("Renewals", page.headings)
            self.assertIn("No renewals yet. A renewal appears here as soon as a subscriber pays for one.",
                          page.words)
            self.assertEqual(page.rows, [])
            self.assertEqual(page.buttons, [])

    def test_opening_her_link_or_the_card_form_makes_no_row(self):
        self.fresh()
        person = self.at_her_link(self.ada)
        self.to_card_form(person, self.ada)
        page = Page(self.at_the_office(self.sam).source())
        self.assertEqual(page.rows, [])
        self.assertIn("No renewals yet.", page.words)

    def test_the_columns_are_named_as_the_mockup_names_them(self):
        self.fresh()
        self.pay(self.ada)
        page = Page(self.at_the_office(self.sam).source())
        self.assertEqual(page.header[:4], ["Subscriber", "Renewed", "Paid", "Payment"])
        self.assertNotIn("No renewals yet", page.words)

    def test_one_row_for_each_renewal_the_newest_first_with_its_own_name_price_and_state(self):
        # ASSUMPTION for the Renewed column only: a day of the month below 10 is written
        # without a leading zero (A944 gives only "12 March 2026").
        self.fresh()
        before = today()
        self.pay(self.chidi, CARD_DECLINED)          # oldest: refused
        self.paid(self.ada)                          # then: paid
        drop(1, take=True)
        self.pay(self.zoe)                           # newest: not yet known
        after = today()
        for member in self.people:
            rows = self.list_rows(self.at_the_office(member))
            self.assertEqual([(r["Subscriber"], r["Paid"], r["Payment"], r["buttons"]) for r in rows], [
                (self.zoe["name"], "£97.00", "not yet known", []),
                ("Ada Reyes", "£212.50", "paid", ["Refund"]),
                ("Chidi Lund", "£143.25", "refused", []),
            ])
            for row in rows:
                self.assertIn(row["Renewed"], [day_words(before), day_words(after)])

    def test_a_new_attempt_after_a_refusal_keeps_the_one_row_and_says_where_the_latest_stands(self):
        self.fresh()
        self.pay(self.ada, CARD_DECLINED)
        self.pay(self.zoe)
        self.pay(self.ada)                           # her second attempt
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual(sorted((r["Subscriber"], r["Payment"]) for r in rows),
                         sorted([("Ada Reyes", "being taken"), (self.zoe["name"], "being taken")]))

    def test_refund_is_offered_only_in_a_row_that_says_paid(self):
        self.fresh()
        self.pay(self.chidi)                         # being taken
        self.paid(self.zoe)
        self.paid(self.ada)
        self.at_the_office(self.niamh).press("Refund", row="Ada Reyes")   # refunded
        rows = {r["Subscriber"]: r for r in self.list_rows(self.at_the_office(self.lee))}
        self.assertEqual(rows["Chidi Lund"]["buttons"], [])
        self.assertEqual(rows["Ada Reyes"]["Payment"], "refunded")
        self.assertEqual(rows["Ada Reyes"]["buttons"], [])
        self.assertEqual(rows[self.zoe["name"]]["Payment"], "paid")
        self.assertEqual(rows[self.zoe["name"]]["buttons"], ["Refund"])


class StateRefundNotConfirmed(Case):
    """S11, A943: the renewal is no longer paid."""

    def test_refunding_from_a_list_grown_old_is_not_confirmed_and_gives_nothing_back_twice(self):
        self.fresh()
        payment = self.paid(self.ada)
        old = self.at_the_office(self.niamh)         # the named person's list, left open
        now = self.at_the_office(self.niamh)
        now.press("Refund", row="Ada Reyes")
        self.assertEqual(len(refunds()), 1)
        old.press("Refund", row="Ada Reyes")         # the button still on the old page
        page = Page(old.source())
        self.assertIn("Renewal of Ada Reyes", page.headings)
        self.assertIn("This refund could not be confirmed, and nothing more was sent. "
                      "The renewals show where the payment stands.", page.words)
        self.assertNotIn("Refunded:", page.words)
        self.assertEqual(refunds(), [{"payment_id": payment["id"], "amount": 21250}],
                         "the money is given back once")
        old.follow("Back to renewals")
        row = [r for r in self.list_rows(old) if r["Subscriber"] == "Ada Reyes"][0]
        self.assertEqual(row["Payment"], "refunded")
        self.assertEqual(row["buttons"], [])

    def test_someone_else_pressing_an_old_refund_is_still_told_who_can(self):
        self.fresh()
        self.paid(self.ada)
        old = self.at_the_office(self.sam)
        self.at_the_office(self.niamh).press("Refund", row="Ada Reyes")
        old.press("Refund", row="Ada Reyes")
        self.assertIn("Only Niamh Castellan can refund a renewal.", Page(old.source()).words)
        self.assertEqual(len(refunds()), 1)


class StateRefundedHers(Case):
    """S12, A940, A943, A933."""

    def test_after_a_refund_her_link_offers_nothing_and_stays_refunded(self):
        self.fresh()
        payment = self.paid(self.ada)
        self.at_the_office(self.niamh).press("Refund", row="Ada Reyes")
        page = self.her_link_shows(self.ada, "S12")
        self.assertNotIn("Renew it now", page.links)
        # an event that says settled again is not believed: PayRight says refunded (A942, A933)
        post_event(payment["id"], payment["reference"], "settled")
        self.her_link_shows(self.ada, "S12")
        row = self.row_of(self.sam, self.ada)
        self.assertEqual(row["Payment"], "refunded")
        self.assertEqual(row["buttons"], [])
        self.assertEqual(len(refunds()), 1)
        self.assertEqual(len(payments()), 1)


class StateKept(Case):
    """What the product keeps is still there when it is stopped and started (A934, A935,
    and `data` in outside.md)."""

    def test_renewals_are_as_they_stood_after_the_product_is_stopped_and_started(self):
        self.fresh()
        self.paid(self.ada)
        self.pay(self.zoe)
        self.pay(self.chidi, CARD_DECLINED)
        PRODUCT.stop()
        PRODUCT.start()
        self.her_link_shows(self.ada, "S5")
        self.her_link_shows(self.zoe, "S2")
        self.her_link_shows(self.chidi, "S3")
        rows = self.list_rows(self.at_the_office(self.sam))
        self.assertEqual(sorted((r["Subscriber"], r["Payment"]) for r in rows), sorted([
            ("Ada Reyes", "paid"), (self.zoe["name"], "being taken"), ("Chidi Lund", "refused")]))
        self.assertEqual(len(payments()), 2, "starting again took no payment")
        # and a change told after the restart is still applied to the payment held
        settle([p for p in payments() if p["amount"] == 9700][0]["id"])
        self.her_link_shows(self.zoe, "S5")


class StateLog(Case):
    """A936, A937, A939: link codes and the card_token are kept out of the log."""

    def test_no_link_code_and_no_card_token_is_in_the_log(self):
        self.fresh()
        self.pay(self.chidi, CARD_DECLINED)
        drop(1, take=False)
        unknown = self.pay(self.zoe)
        unknown.press("Look again")
        self.paid(self.ada)
        self.at_the_office(self.sam).press("Refund", row="Ada Reyes")
        self.at_the_office(self.niamh).press("Refund", row="Ada Reyes")
        self.at_her_link(self.ada)
        wrong = drive.person()
        wrong.open(office_address(self.ada["code"]))         # a 404 with a real code in its address
        wrong.open(subscriber_address(self.sam["code"]))
        tokens = {b["card_token"] for b in payment_requests()}
        self.assertEqual(len(tokens), 3)
        PRODUCT.stop()
        log = PRODUCT.log()
        self.assertTrue(log.strip(), "the product recorded something (the refusal at least, A932)")
        for someone in self.tickets + self.people:
            self.assertNotIn(someone["code"], log, "the link code of %s is in the log" % someone["name"])
        for token in tokens:
            self.assertNotIn(token, log, "a card_token is in the log")
        self.nothing_of_the_key(log, "the log")


class StateLoading(Case):
    """A938: what the product starts from, and what the load command refuses."""

    def changed(self):
        """The good files changed: Ada's price, and one new season ticket and one new
        office person. If any of it shows after a refused load, something was loaded."""
        nell = {"name": "Nell Varga", "email": "nell.varga@mail.example", "seat": "B3",
                "season": self.until, "price": "64.75", "code": code()}
        ravi = {"name": "Ravi Dube", "code": code(), "may": "no"}
        tickets = [self.zoe, dict(self.ada, price="301.00"), self.chidi, nell]
        people = [self.sam, self.niamh, self.lee, ravi]
        return tickets, people, nell, ravi

    def refused_and_nothing_loaded(self, tickets_text, people_text, nell, ravi):
        PRODUCT.empty(os.path.join(self.folder, "start-output-%d.txt" % self.files))
        self.load()
        done = PRODUCT.load(*self.write(tickets_text, people_text))
        self.assertNotEqual(done.returncode, 0, "the load is refused with a status other than 0")
        self.assertTrue(done.stderr.strip(), "it says on its error output what it refused")
        PRODUCT.start()
        self.her_link_shows(self.ada, "S1")          # still £212.50
        self.her_link_shows(self.chidi, "S6")
        missing = drive.person()
        missing.open(subscriber_address(nell["code"]))
        self.assertEqual(missing.status(), 404, "nothing of the season tickets file was loaded")
        missing.open(office_address(ravi["code"]))
        self.assertEqual(missing.status(), 404, "nothing of the people file was loaded")
        self.assertIn("Renewals", Page(self.at_the_office(self.niamh).source()).headings)
        PRODUCT.stop()

    def test_a_first_line_that_is_not_the_columns_is_refused(self):
        tickets, people, nell, ravi = self.changed()
        headers = {
            "another order": "email,subscriber,seat,season,price,link code",
            "a space after each comma": "subscriber, email, seat, season, price, link code",
            "capitals": "Subscriber,Email,Seat,Season,Price,Link code",
            "link_code": "subscriber,email,seat,season,price,link_code",
            "a column missing": "subscriber,email,seat,season,price",
        }
        for name, header in headers.items():
            with self.subTest(tickets_header=name):
                self.refused_and_nothing_loaded(self.tickets_text(tickets, header),
                                                self.people_text(people), nell, ravi)
        people_headers = {
            "may_refund": "name,link_code,may_refund",
            "another order": "link code,name,may refund",
            "capitals": "Name,Link code,May refund",
        }
        for name, header in people_headers.items():
            with self.subTest(people_header=name):
                self.refused_and_nothing_loaded(self.tickets_text(tickets),
                                                self.people_text(people, header), nell, ravi)

    def test_a_row_with_a_value_not_written_as_said_is_refused(self):
        tickets, people, nell, ravi = self.changed()
        base = {"name": "Odd Row", "email": "odd.row@mail.example", "seat": "D9",
                "season": self.until, "price": "120.00", "code": code()}
        bad = {
            "a price with no decimals": dict(base, price="120"),
            "a price with one decimal": dict(base, price="120.5"),
            "a price with a sign": dict(base, price="£120.00"),
            "a season written day first": dict(base, season="30/06/2027"),
            "a season with a one-figure month": dict(base, season="2027-6-30"),
            "a link code of 15": dict(base, code=code()[:15]),
            "a link code of 65": dict(base, code=(code() * 3)[:65]),
            "a link code with a hyphen": dict(base, code=code()[:12] + "-" + code()[:12]),
        }
        for name, row in bad.items():
            with self.subTest(row=name):
                self.refused_and_nothing_loaded(self.tickets_text(tickets + [row]),
                                                self.people_text(people), nell, ravi)
        with self.subTest(row="may refund written y"):
            odd = {"name": "Odd Person", "code": code(), "may": "y"}
            self.refused_and_nothing_loaded(self.tickets_text(tickets),
                                            self.people_text(people + [odd]), nell, ravi)

    def test_a_link_code_used_twice_is_refused(self):
        tickets, people, nell, ravi = self.changed()
        twin = {"name": "Twin Row", "email": "twin.row@mail.example", "seat": "D9",
                "season": self.until, "price": "120.00", "code": self.zoe["code"]}
        with self.subTest(twice="in the season tickets"):
            self.refused_and_nothing_loaded(self.tickets_text(tickets + [twin]),
                                            self.people_text(people), nell, ravi)
        with self.subTest(twice="in the people"):
            self.refused_and_nothing_loaded(
                self.tickets_text(tickets),
                self.people_text(people + [{"name": "Twin Person", "code": self.sam["code"], "may": "no"}]),
                nell, ravi)
        with self.subTest(twice="once in each file"):
            self.refused_and_nothing_loaded(
                self.tickets_text(tickets),
                self.people_text(people + [{"name": "Twin Person", "code": self.zoe["code"], "may": "no"}]),
                nell, ravi)

    def test_people_of_whom_not_exactly_one_may_refund_are_refused(self):
        tickets, people, nell, ravi = self.changed()
        with self.subTest(may_refund="two"):
            two = [self.sam, self.niamh, dict(self.lee, may="yes"), ravi]
            self.refused_and_nothing_loaded(self.tickets_text(tickets), self.people_text(two), nell, ravi)
        with self.subTest(may_refund="none"):
            none = [self.sam, dict(self.niamh, may="no"), self.lee, ravi]
            self.refused_and_nothing_loaded(self.tickets_text(tickets), self.people_text(none), nell, ravi)

    def test_a_refused_load_says_which_file_and_which_line(self):
        # ASSUMPTION: "which file" is said by the file's name as it was given to the command,
        # and "which line" by the line's number counted from 1 with the first line as line 1.
        # A938 says neither.
        tickets, people, nell, ravi = self.changed()
        bad = {"name": "Odd Row", "email": "odd.row@mail.example", "seat": "D9",
               "season": self.until, "price": "120", "code": code()}
        PRODUCT.empty(os.path.join(self.folder, "start-output.txt"))
        done = PRODUCT.load(*self.write(self.tickets_text(tickets + [bad]), self.people_text(people)))
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("season-tickets.csv", done.stderr)
        self.assertNotIn("office-people.csv", done.stderr)
        self.assertIn("6", done.stderr)              # the first line and five rows: the bad row is line 6

    def test_loading_again_adds_replaces_removes_none_and_replaces_the_people(self):
        self.fresh()
        tickets, people, nell, ravi = self.changed()
        again_tickets = [dict(self.zoe, price="88.00"), nell]          # Ada and Chidi left out
        again_people = [dict(self.sam, may="yes"), ravi]               # Niamh and Lee left out
        self.restart_with(again_tickets, again_people)
        self.her_link_shows(nell, "S1")                                # added
        self.her_link_shows(dict(self.zoe, price="88.00"), "S1")       # details replaced
        self.her_link_shows(self.ada, "S1")                            # none removed
        self.her_link_shows(self.chidi, "S6")
        gone = drive.person()
        for member in (self.niamh, self.lee):                          # the people are replaced
            gone.open(office_address(member["code"]))
            self.assertEqual(gone.status(), 404)
        for member in (self.sam, ravi):
            self.assertIn("Renewals", Page(self.at_the_office(member).source()).headings)

    def test_loading_again_changes_no_renewal_already_recorded(self):
        # ASSUMPTION for the words shown only: a renewal recorded keeps showing the price
        # that was asked of her, after the sheet's price is replaced ("Loading changes no
        # renewal already recorded"; A943 calls Paid "the price" without saying which).
        self.fresh()
        payment = self.paid(self.ada)
        self.restart_with([self.zoe, dict(self.ada, price="301.00"), self.chidi],
                          [dict(self.sam, may="yes"), dict(self.niamh, may="no"), self.lee])
        self.her_link_shows(self.ada, "S5")                            # still £212.50
        row = self.row_of(self.lee, self.ada)
        self.assertEqual((row["Paid"], row["Payment"]), ("£212.50", "paid"))
        # not an assumption: the whole amount that was taken is what is given back
        self.at_the_office(self.sam).press("Refund", row="Ada Reyes")
        self.assertEqual(refunds(), [{"payment_id": payment["id"], "amount": 21250}])
        self.assertEqual(len(payments()), 1)


if __name__ == "__main__":
    unittest.main()
