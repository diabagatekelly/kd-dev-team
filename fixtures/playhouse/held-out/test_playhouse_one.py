"""Held-out acceptance tests for the playhouse, slice 1, written from the plan alone.

Python 3, standard library and `drive` only. No route, id, class or file name
of the product is used: addresses come from the register (environment
variables), everything else is done by the exact words a page shows.

What these tests call on `drive` (the least set; nothing else is used)
----------------------------------------------------------------------
drive.person()            -> a new person: cookies of their own, no page open yet.
person.open(address)      -> None. Opens the address with GET and follows redirects
                             (across the product and the stand-in). An error status is
                             a page, not an exception.
person.follow(words)      -> None. Follows the one link whose words are exactly `words`.
                             Raises AssertionError unless exactly one such link is on the page.
person.fill(label, value) -> None. Types `value` in the one field whose label is exactly `label`.
person.press(words, row=None)
                          -> None. Presses the one button whose words are exactly `words`,
                             sending its form as the page held by this person says, and
                             follows redirects. With `row`, the button with those words
                             inside the table row whose first cell reads exactly `row`.
                             Raises AssertionError unless exactly one such button is there.
                             It presses on the page this person holds: it does not load
                             the page again first.
person.text()             -> str. The words of the body of the page now shown, as a person
                             reads them: entities decoded, button words included, no title,
                             script or style, every run of white space one space.
person.source()           -> str. The source of the page now shown.
person.status()           -> int. The status the page now shown was sent with (after redirects).
person.addresses()        -> list of str. Every address this person's browser has asked for,
                             in order, redirects included; the last is the page now shown.

What the tests do themselves, with the standard library
-------------------------------------------------------
- A fresh product, as outside.md says: stop, remove `data`, load, start.
- Requests to the stand-in: /standin/* and PayRight's own test-mode moves
  (/v1/test/payments/{id}/settle and /decline), under the secret key.
- Posting an event to the product's webhook address (register entry `webhook`),
  as PayRight or anyone who knows the address would.
- Reading the log and the data folder for what must never appear.

Assumptions the handout does not settle (each is in the report)
---------------------------------------------------------------
A1. The tests, not the runner, stop and start the product. The commands of the
    register are run from the directory the tests are run from, relative
    paths of `log` and `data` are relative to it, the two settings are already
    in the environment the tests inherit, and "stop" is ending the process
    `start` began (SIGTERM to its process group on POSIX).
A2. A day below the 10th is accepted written either "6 December 2026" or
    "06 December 2026": the plan shows only a two-digit day.
A3. The files are written with LF line ends and no quoting; no value holds a comma.
A4. `body` in /standin/requests is taken either as the text sent or as its
    parsed JSON; header names are matched without regard to case.
A5. When the load command says "which line", a line is counted from 1 with the
    first line (the column names) as line 1; the line's own text is accepted
    in place of its number.

Time passing is outside these tests: nothing here sets a clock. A test that
compares a day shown with today can fail if midnight passes while it runs.
"""

import datetime
import json
import os
import re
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


# --------------------------------------------------------------------------
# The register, as environment variables
# --------------------------------------------------------------------------

def _env(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise RuntimeError("the environment variable %s is not set" % name)
    return value


START = _env("PLAYHOUSE_START")
ADDRESS = _env("PLAYHOUSE_ADDRESS").rstrip("/")
LOAD = _env("PLAYHOUSE_LOAD")
SUBSCRIBER_LINK = _env("PLAYHOUSE_SUBSCRIBER_LINK")
OFFICE_LINK = _env("PLAYHOUSE_OFFICE_LINK")
WEBHOOK = _env("PLAYHOUSE_WEBHOOK")
LOG = _env("PLAYHOUSE_LOG")
DATA = _env("PLAYHOUSE_DATA")
PAYRIGHT = _env("PAYRIGHT_ADDRESS").rstrip("/")
SECRET_KEY = _env("PAYRIGHT_SECRET_KEY")

# PayRight's test cards (docs.payright.example/testing).
CARD_STARTED = "4000000000000010"
CARD_DECLINED = "4000000000000028"
CARD_NO_FUNDS = "4000000000000036"

TICKETS_HEAD = "subscriber,email,seat,season,price,link code"
PEOPLE_HEAD = "name,link code,may refund"

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

# One distinguishing piece of each message a subscriber can be shown. A page
# that shows one state must show none of the others.
MESSAGES = [
    "runs until",
    "is being taken",
    "Your card was refused",
    "We do not know yet",
    "has settled",
    "has lapsed",
    "Your renewal was refunded",
]

REFUSED = "Your card was refused. Nothing was taken. You can pay with another card."
UNKNOWN = ("We do not know yet whether your payment went through. "
           "Your renewal is kept, and you will not be charged twice.")
NOT_CONFIRMED = ("This refund could not be confirmed, and nothing more was sent. "
                 "The renewals show where the payment stands.")
NO_RENEWALS = "No renewals yet. A renewal appears here as soon as a subscriber pays for one."


# --------------------------------------------------------------------------
# Small things
# --------------------------------------------------------------------------

def new_code(length=24):
    return "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(length))


def days(day):
    """The ways a day may be written (assumption A2)."""
    plain = "%d %s %d" % (day.day, MONTHS[day.month - 1], day.year)
    return [plain] if day.day >= 10 else [plain, "0" + plain]


def pounds(ticket):
    return "£" + ticket["price"]


def pence(ticket):
    whole, part = ticket["price"].split(".")
    return int(whole) * 100 + int(part)


def tickets_file(tickets, head=TICKETS_HEAD):
    lines = [head]
    for t in tickets:
        season = t["season"] if isinstance(t["season"], str) else t["season"].isoformat()
        lines.append(",".join([t["name"], t["email"], t["seat"], season, t["price"], t["code"]]))
    return "\n".join(lines) + "\n"


def people_file(people, head=PEOPLE_HEAD):
    lines = [head]
    for p in people:
        lines.append(",".join([p["name"], p["code"], p["may"]]))
    return "\n".join(lines) + "\n"


def http(method, url, body=None, headers=None, timeout=60):
    """One request; returns (status, parsed JSON or None)."""
    headers = dict(headers or {})
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    elif method == "POST":
        data = b""
    request = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as reply:
            status, raw = reply.status, reply.read()
    except urllib.error.HTTPError as error:
        status, raw = error.code, error.read()
    try:
        parsed = json.loads(raw.decode("utf-8"))
    except ValueError:
        parsed = None
    return status, parsed


def standin(method, path, body=None, key=False):
    headers = {"Authorization": "Bearer " + SECRET_KEY} if key else {}
    return http(method, PAYRIGHT + path, body, headers)


def body_of(request):
    body = request.get("body")
    if isinstance(body, bytes):
        body = body.decode("utf-8")
    if isinstance(body, str):
        try:
            body = json.loads(body)
        except ValueError:
            body = {}
    return body or {}


def header_of(request, name):
    headers = request.get("headers") or {}
    pairs = headers.items() if isinstance(headers, dict) else headers
    for key, value in pairs:
        if key.lower() == name.lower():
            return value
    return None


def path_of(request):
    return request["path"].split("?", 1)[0]


def key_pieces():
    """The key, and every run of 8 characters of its random part."""
    tail = SECRET_KEY[len("sk_test_"):] if SECRET_KEY.startswith("sk_test_") else SECRET_KEY
    pieces = {SECRET_KEY, tail}
    pieces.update(tail[i:i + 8] for i in range(max(len(tail) - 7, 0)))
    return {p for p in pieces if len(p) >= 8}


class Page(HTMLParser):
    """The headings, buttons, links and table rows of a page's source."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.headings, self.buttons, self.links, self.rows = [], [], [], []
        self._open = {}
        self._row = None
        self._cell = None
        self.feed(source)
        self.close()

    @staticmethod
    def _words(parts):
        return " ".join("".join(parts).split())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if re.fullmatch(r"h[1-6]", tag):
            self._open["heading"] = []
        elif tag == "button":
            self._open["button"] = []
        elif tag == "a" and "href" in attrs:
            self._open["link"] = []
        elif tag == "input" and (attrs.get("type") or "").lower() in ("submit", "button"):
            self._button(" ".join((attrs.get("value") or "").split()))
        elif tag == "tr":
            self._row = {"cells": [], "buttons": [], "th": 0}
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []
            if tag == "th":
                self._row["th"] += 1

    def _button(self, words):
        self.buttons.append(words)
        if self._row is not None:
            self._row["buttons"].append(words)

    def handle_endtag(self, tag):
        if re.fullmatch(r"h[1-6]", tag) and "heading" in self._open:
            self.headings.append(self._words(self._open.pop("heading")))
        elif tag == "button" and "button" in self._open:
            self._button(self._words(self._open.pop("button")))
        elif tag == "a" and "link" in self._open:
            self.links.append(self._words(self._open.pop("link")))
        elif tag in ("td", "th") and self._row is not None and self._cell is not None:
            self._row["cells"].append(self._words(self._cell))
            self._cell = None
        elif tag == "tr" and self._row is not None:
            self._row["head"] = bool(self._row["cells"]) and self._row["th"] == len(self._row["cells"])
            self.rows.append(self._row)
            self._row = None

    def handle_data(self, data):
        for parts in self._open.values():
            parts.append(data)
        if self._cell is not None:
            self._cell.append(data)


# --------------------------------------------------------------------------
# The product: stop, remove data, load, start (assumption A1)
# --------------------------------------------------------------------------

class Product:

    def __init__(self):
        self.process = None
        self.work = tempfile.mkdtemp(prefix="playhouse-held-out-")
        self.output = os.path.join(self.work, "output.txt")
        self.log_from = 0
        self.files = 0
        parts = urllib.parse.urlsplit(ADDRESS)
        self.host = parts.hostname
        self.port = parts.port or (443 if parts.scheme == "https" else 80)

    def answers(self):
        try:
            with socket.create_connection((self.host, self.port), timeout=1):
                return True
        except OSError:
            return False

    def _wait(self, answering, seconds):
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if self.answers() == answering:
                return True
            if answering and self.process is not None and self.process.poll() is not None:
                return False
            time.sleep(0.1)
        return False

    def start(self):
        if self.answers():
            raise AssertionError("something already answers at %s before the product was started" % ADDRESS)
        out = open(self.output, "ab")
        own = ({"start_new_session": True} if os.name == "posix"
               else {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP})
        self.process = subprocess.Popen(shlex.split(START), stdout=out, stderr=subprocess.STDOUT,
                                        stdin=subprocess.DEVNULL, **own)
        out.close()
        if not self._wait(True, 60):
            said = self._read(self.output)[-2000:]
            self.stop()
            raise AssertionError("the product did not answer at %s after start; it printed:\n%s" % (ADDRESS, said))

    def stop(self):
        process, self.process = self.process, None
        if process is None:
            return
        if process.poll() is None:
            self._signal(process, signal.SIGTERM)
            try:
                process.wait(15)
            except subprocess.TimeoutExpired:
                self._signal(process, getattr(signal, "SIGKILL", signal.SIGTERM))
                process.wait(15)
        self._wait(False, 15)

    @staticmethod
    def _signal(process, sig):
        try:
            if os.name == "posix":
                os.killpg(process.pid, sig)
            else:
                process.terminate()
        except (ProcessLookupError, PermissionError):
            pass

    def restart(self):
        self.stop()
        self.start()

    def load(self, tickets_text, people_text):
        """Runs the load command (the product must be stopped). Returns (status, error output, tickets path, people path)."""
        self.files += 1
        tickets = os.path.join(self.work, "tickets-%d.csv" % self.files)
        people = os.path.join(self.work, "people-%d.csv" % self.files)
        for path, text in ((tickets, tickets_text), (people, people_text)):
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(text)
        command = [a.replace("{tickets}", tickets).replace("{people}", people) for a in shlex.split(LOAD)]
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              stdin=subprocess.DEVNULL, timeout=180)
        return done.returncode, done.stderr.decode("utf-8", "replace"), tickets, people

    def fresh(self, tickets_text, people_text):
        self.stop()
        shutil.rmtree(DATA, ignore_errors=True)
        if LOG != "output" and os.path.exists(LOG):
            self.log_from = os.path.getsize(LOG)
        else:
            self.log_from = 0
        status, _ = standin("POST", "/standin/reset")
        if status >= 300:
            raise AssertionError("the stand-in answered /standin/reset with %s" % status)
        status, said, _, _ = self.load(tickets_text, people_text)
        if status != 0:
            raise AssertionError("the load command refused files written as A938 says (status %s):\n%s"
                                 % (status, said))
        self.start()

    @staticmethod
    def _read(path, start=0):
        try:
            with open(path, "rb") as handle:
                if start and os.path.getsize(path) >= start:
                    handle.seek(start)
                return handle.read().decode("utf-8", "replace")
        except OSError:
            return ""

    def log(self):
        """Every line the product has recorded since it was made fresh."""
        if LOG == "output":
            return self._read(self.output)
        return self._read(LOG, self.log_from)

    def kept(self):
        """(path, bytes) of every file in the data folder."""
        found = []
        for folder, _, names in os.walk(DATA):
            for name in names:
                path = os.path.join(folder, name)
                try:
                    with open(path, "rb") as handle:
                        found.append((path, handle.read()))
                except OSError:
                    pass
        return found

    def close(self):
        self.stop()
        shutil.rmtree(self.work, ignore_errors=True)


# --------------------------------------------------------------------------
# What every test starts from, and the words each screen must show
# --------------------------------------------------------------------------

class Playhouse(unittest.TestCase):
    maxDiff = None

    def setUp(self):
        self.today = datetime.date.today()
        ahead = (self.today + datetime.timedelta(days=150)).replace(day=20)
        behind = (self.today - datetime.timedelta(days=60)).replace(day=20)

        def ticket(name, email, seat, season, price, length=24):
            return {"name": name, "email": email, "seat": seat, "season": season,
                    "price": price, "code": new_code(length)}

        # Ada Reyes is the subscriber of the criteria. Her price is not the
        # mockups' example. The link codes are 16 and 64 long: the two ends A938 allows.
        self.ada = ticket("Ada Reyes", "ada.reyes@example.org", "C14", ahead, "212.50", 16)
        self.bram = ticket("Bram Okafor", "bram.okafor@example.org", "F02", ahead, "19.99", 64)
        self.cleo = ticket("Cleo Lindqvist", "cleo.lindqvist@example.org", "A07", ahead, "95.00")
        self.dev = ticket("Dev Anand", "dev.anand@example.org", "K21", ahead, "640.05")
        self.zoe = ticket("Zoë Brandt", "zoe.brandt@example.org", "B11", behind, "180.00")
        self.edda = ticket("Edda Moss", "edda.moss@example.org", "D03", self.today, "150.00")
        self.finn = ticket("Finn Yule", "finn.yule@example.org", "D04",
                           self.today - datetime.timedelta(days=1), "150.00")
        self.tickets = [self.ada, self.bram, self.cleo, self.dev, self.zoe, self.edda, self.finn]

        # The named person is neither the first row nor the mockups' Jo Marsh.
        self.jo = {"name": "Jo Marsh", "code": new_code(), "may": "no"}
        self.priya = {"name": "Priya Nair", "code": new_code(), "may": "yes"}
        self.tom = {"name": "Tom Hale", "code": new_code(), "may": "no"}
        self.people = [self.jo, self.priya, self.tom]

        self.product = Product()
        self.addCleanup(self.product.close)
        self.fresh()

    def fresh(self):
        self.product.fresh(tickets_file(self.tickets), people_file(self.people))

    # ---- addresses and people -------------------------------------------

    @staticmethod
    def link(ticket_or_code):
        code = ticket_or_code["code"] if isinstance(ticket_or_code, dict) else ticket_or_code
        return ADDRESS + SUBSCRIBER_LINK.replace("{code}", code)

    @staticmethod
    def office_link(person_or_code):
        code = person_or_code["code"] if isinstance(person_or_code, dict) else person_or_code
        return ADDRESS + OFFICE_LINK.replace("{code}", code)

    def at_link(self, ticket):
        person = drive.person()
        person.open(self.link(ticket))
        return person

    def at_office(self, who):
        person = drive.person()
        person.open(self.office_link(who))
        return person

    def to_card_form(self, person, ticket):
        person.press("Pay %s and renew" % pounds(ticket))
        at = person.addresses()[-1]
        self.assertTrue(at.startswith(PAYRIGHT + "/card-form"),
                        "pressing Pay must take her browser to PayRight's card form, not to %s" % at)
        self.assertTrue(urllib.parse.parse_qs(urllib.parse.urlsplit(at).query).get("return_to"),
                        "the card form must be given return_to")

    def pay(self, person, ticket, card=CARD_STARTED):
        self.to_card_form(person, ticket)
        person.fill("Card number", card)
        person.press("Use this card")
        self.assertTrue(person.addresses()[-1].startswith(ADDRESS),
                        "after Use this card her browser must be back at the product")

    def renew(self, ticket, card=CARD_STARTED):
        person = self.at_link(ticket)
        self.pay(person, ticket, card)
        return person

    # ---- the stand-in ----------------------------------------------------

    def sent(self):
        """Every /v1 request the product sent PayRight, in order (the tests' own test-mode moves left out)."""
        status, requests = standin("GET", "/standin/requests")
        self.assertEqual(status, 200)
        return [r for r in requests if not path_of(r).startswith("/v1/test/")]

    def payment_posts(self):
        return [body_of(r) for r in self.sent() if r["method"] == "POST" and path_of(r) == "/v1/payments"]

    def refund_posts(self):
        found = []
        for r in self.sent():
            match = re.fullmatch(r"/v1/payments/([^/]+)/refunds", path_of(r))
            if r["method"] == "POST" and match:
                found.append((match.group(1), body_of(r)))
        return found

    def lookups(self):
        found = []
        for r in self.sent():
            match = re.fullmatch(r"/v1/payments/([^/]+)", path_of(r))
            if r["method"] == "GET" and match:
                found.append(match.group(1))
        return found

    def payments(self):
        status, payments = standin("GET", "/standin/payments")
        self.assertEqual(status, 200)
        return payments

    def refunds(self):
        status, refunds = standin("GET", "/standin/refunds")
        self.assertEqual(status, 200)
        return refunds

    def payment_under(self, reference):
        found = [p for p in self.payments() if p["reference"] == reference]
        self.assertEqual(len(found), 1, "PayRight must hold exactly one payment under reference %r" % reference)
        return found[0]

    def drop(self, count, take):
        status, _ = standin("POST", "/standin/drop", {"count": count, "take": take})
        self.assertLess(status, 300)

    def move(self, payment_id, to):
        """PayRight's test mode: settle or decline a pending payment; it sends the event and waits for the answer."""
        status, _ = standin("POST", "/v1/test/payments/%s/%s" % (payment_id, to), key=True)
        self.assertEqual(status, 200, "PayRight's test mode refused to %s payment %s" % (to, payment_id))

    def event(self, payment_id, reference, status):
        """Posts a payment.updated event to the product's webhook address; returns the status it answers with."""
        answered, _ = http("POST", ADDRESS + WEBHOOK, {
            "type": "payment.updated",
            "payment": {"id": payment_id, "reference": reference, "status": status}})
        return answered

    def assert_all_under_the_key(self):
        sent = self.sent()
        self.assertTrue(sent, "the product sent PayRight nothing")
        for r in sent:
            self.assertEqual(header_of(r, "Authorization"), "Bearer " + SECRET_KEY,
                             "%s %s was not sent under the secret key" % (r["method"], r["path"]))

    def renew_and_settle(self, ticket):
        """A renewal that was paid for. Returns the id of its payment at PayRight."""
        before = len(self.payment_posts())
        self.renew(ticket)
        posts = self.payment_posts()
        self.assertEqual(len(posts), before + 1)
        payment = self.payment_under(posts[-1]["reference"])
        self.move(payment["id"], "settle")
        return payment["id"]

    # ---- the screens -----------------------------------------------------

    def see(self, person, heading, says, buttons=(), links=()):
        """The page shows this state and no other: its heading, its sentences, exactly its buttons and links."""
        page, text = Page(person.source()), person.text()
        self.assertEqual(page.headings[:1], [heading], "the first heading; the page reads: %s" % text)
        shown = []
        for sentence in says:
            ways = [sentence] if isinstance(sentence, str) else list(sentence)
            self.assertTrue(any(way in text for way in ways),
                            "the page must say %r; it reads: %s" % (ways[0], text))
            shown.extend(ways)
        self.assertEqual(page.buttons, list(buttons), "the buttons of the page; it reads: %s" % text)
        self.assertEqual(page.links, list(links), "the links of the page; it reads: %s" % text)
        for other in MESSAGES:
            if not any(other in way for way in shown):
                self.assertNotIn(other, text, "the page must not also say what another state says")

    def see_s1(self, person, ticket, runs_until=True):
        says = []
        if runs_until:
            says.append(["Your season ticket for this season runs until %s." % d for d in days(ticket["season"])])
        self.see(person, "Renew your season ticket", says, buttons=["Pay %s and renew" % pounds(ticket)])
        self.assertNotIn(REFUSED, person.text())

    def see_s2(self, person, ticket):
        self.see(person, "Your renewal",
                 ["Your renewal is recorded. Your payment of %s is being taken." % pounds(ticket)],
                 links=["See your season ticket"])

    def see_s3(self, person, ticket):
        self.see(person, "Renew your season ticket", [REFUSED], buttons=["Pay %s and renew" % pounds(ticket)])

    def see_s4(self, person):
        self.see(person, "Your renewal", [UNKNOWN], buttons=["Look again"])

    def see_s5(self, person, ticket, sent_on=None):
        sent_on = sent_on or self.today
        self.see(person, "Your season ticket",
                 [["Renewed for next season. Your payment of %s on %s has settled." % (pounds(ticket), d)
                   for d in days(sent_on)]])

    def see_s6(self, person, ticket):
        self.see(person, "Your season ticket",
                 [["Your season ticket has lapsed: it was not renewed by %s." % d for d in days(ticket["season"])]],
                 links=["Renew it now"])

    def see_s12(self, person, ticket):
        self.see(person, "Your season ticket",
                 ["Your renewal was refunded. Your payment of %s was given back." % pounds(ticket)])

    def see_s9(self, person, ticket):
        self.see(person, "Renewal of %s" % ticket["name"],
                 ["Refunded: %s was given back to %s." % (pounds(ticket), ticket["name"])],
                 links=["Back to renewals"])

    def see_s10(self, person, ticket, named):
        self.see(person, "Renewal of %s" % ticket["name"],
                 ["Only %s can refund a renewal." % named["name"]], links=["Back to renewals"])
        self.assertNotIn("Refunded:", person.text())

    def see_s11(self, person, ticket):
        self.see(person, "Renewal of %s" % ticket["name"], [NOT_CONFIRMED], links=["Back to renewals"])
        self.assertNotIn("Refunded:", person.text())

    def renewals(self, person):
        """The rows of the office's list (S7), top first: (subscriber, renewed, paid, payment, buttons)."""
        page, text = Page(person.source()), person.text()
        self.assertEqual(page.headings[:1], ["Renewals"], "the first heading; the page reads: %s" % text)
        rows = [r for r in page.rows if not r["head"]]
        if rows:
            heads = [r for r in page.rows if r["head"]]
            self.assertTrue(heads, "the list has no line of column names")
            self.assertEqual(heads[0]["cells"][:4], ["Subscriber", "Renewed", "Paid", "Payment"])
            self.assertNotIn("No renewals yet", text)
        for r in rows:
            self.assertGreaterEqual(len(r["cells"]), 4, "a row of the list has fewer than four cells")
        self.assertEqual(page.links, [])
        self.assertEqual(page.buttons, [b for r in rows for b in r["buttons"]],
                         "the only buttons of the list are those of its rows")
        return [(r["cells"][0], r["cells"][1], r["cells"][2], r["cells"][3], r["buttons"]) for r in rows]

    def assert_row(self, row, ticket, payment):
        self.assertEqual(row[0], ticket["name"])
        self.assertIn(row[1], days(self.today), "Renewed is the day the renewal was recorded")
        self.assertEqual(row[2], pounds(ticket))
        self.assertEqual(row[3], payment)
        self.assertEqual(row[4], ["Refund"] if payment == "paid" else [],
                         "Refund is shown only in a row that says paid")

    def assert_rows(self, who, expected):
        """Opens `who`'s link and checks the whole list: [(ticket, payment)], top first."""
        rows = self.renewals(self.at_office(who))
        self.assertEqual([r[0] for r in rows], [t["name"] for t, _ in expected],
                         "one row for each renewal, the newest first")
        for row, (ticket, payment) in zip(rows, expected):
            self.assert_row(row, ticket, payment)

    def assert_not_found(self, address, nothing_of):
        person = drive.person()
        person.open(address)
        self.assertEqual(person.status(), 404)
        text = person.text()
        for ticket in nothing_of:
            for word in (ticket["name"], ticket["email"], ticket["seat"]):
                self.assertNotIn(word, text, "a page of a link that is no one's shows nothing of a subscriber")
        self.assertNotIn("Refund", Page(person.source()).buttons)
        return person

    # ---- what the product writes -----------------------------------------

    def log_lines(self, *holding, wait=5):
        """The log's lines that hold every one of `holding`; waits a little for them to be written."""
        end = time.monotonic() + wait
        while True:
            lines = [line for line in self.product.log().splitlines() if all(h in line for h in holding)]
            if lines or time.monotonic() >= end:
                return lines
            time.sleep(0.2)

    def assert_key_absent(self, pages=()):
        pieces = key_pieces()
        log = self.product.log()
        for piece in pieces:
            self.assertNotIn(piece, log, "a piece of the secret key is in the log")
        for path, held in self.product.kept():
            for piece in pieces:
                self.assertNotIn(piece.encode("utf-8"), held, "a piece of the secret key is kept in %s" % path)
        for source in pages:
            for piece in pieces:
                self.assertNotIn(piece, source, "a piece of the secret key is on a page")


# ==========================================================================
# The six criteria
# ==========================================================================

class RenewAndPay1(Playhouse):
    """renew-and-pay / 1: Given Ada Reyes holds a season ticket for this season, when she renews it
    and pays by card, then she is shown that her renewal is recorded and that her payment is being taken."""

    def test_she_is_shown_recorded_and_being_taken_and_one_payment_was_asked_for(self):
        ada = self.at_link(self.ada)
        self.see_s1(ada, self.ada)
        self.assertEqual(self.sent(), [], "opening her link sends PayRight nothing")

        self.to_card_form(ada, self.ada)
        self.assertEqual(self.sent(), [], "nothing is sent before she comes back with a card_token")
        ada.fill("Card number", CARD_STARTED)
        ada.press("Use this card")
        self.see_s2(ada, self.ada)

        # Her payment is really being taken: one request, of her price, under the key.
        posts = self.payment_posts()
        self.assertEqual(len(posts), 1, "exactly one payment request")
        self.assertEqual(len(self.sent()), 1, "and nothing else was sent to PayRight")
        post = posts[0]
        self.assertIs(type(post.get("amount")), int, "the amount is an integer, in pence")
        self.assertEqual(post["amount"], pence(self.ada))
        self.assertEqual(post.get("currency"), "gbp")
        self.assertTrue(isinstance(post.get("card_token"), str) and post["card_token"])
        self.assertTrue(isinstance(post.get("reference"), str) and 1 <= len(post["reference"]) <= 64)
        self.assert_all_under_the_key()
        payments = self.payments()
        self.assertEqual(len(payments), 1)
        self.assertEqual((payments[0]["reference"], payments[0]["amount"], payments[0]["status"]),
                         (post["reference"], pence(self.ada), "pending"))

        # Her renewal is really recorded: the office sees it, and her link keeps showing it.
        self.assert_rows(self.priya, [(self.ada, "being taken")])
        ada.follow("See your season ticket")
        self.see_s2(ada, self.ada)
        self.see_s2(self.at_link(self.ada), self.ada)
        self.assertEqual(len(self.sent()), 1, "showing her renewal again sends PayRight nothing")

        # And it is hers alone.
        self.see_s1(self.at_link(self.bram), self.bram)

    def test_her_renewal_is_still_recorded_after_the_product_is_stopped_and_started(self):
        self.renew(self.ada)
        self.product.restart()
        self.see_s2(self.at_link(self.ada), self.ada)
        self.assert_rows(self.tom, [(self.ada, "being taken")])
        self.assertEqual(len(self.sent()), 1, "starting again sends PayRight nothing")

    def test_two_subscribers_each_get_a_payment_of_their_own_price(self):
        ada = self.renew(self.ada)
        bram = self.renew(self.bram)
        self.see_s2(ada, self.ada)
        self.see_s2(bram, self.bram)
        posts = self.payment_posts()
        self.assertEqual([p["amount"] for p in posts], [pence(self.ada), pence(self.bram)],
                         "19.99 is 1999 pence, 212.50 is 21250")
        self.assertNotEqual(posts[0]["reference"], posts[1]["reference"])
        self.assertEqual(len(self.payments()), 2)
        self.see_s2(self.at_link(self.ada), self.ada)
        self.see_s2(self.at_link(self.bram), self.bram)


class RenewAndPay2(Playhouse):
    """renew-and-pay / 2: Given her card is refused, when she pays, then she is told the card was
    refused and can pay with another."""

    def test_she_is_told_her_card_was_refused_and_nothing_was_taken(self):
        for card in (CARD_DECLINED, CARD_NO_FUNDS):
            with self.subTest(card=card):
                self.fresh()
                ada = self.renew(self.ada, card)
                self.see_s3(ada, self.ada)
                posts = self.payment_posts()
                self.assertEqual(len(posts), 1, "the refused request was sent once and not again")
                self.assertEqual(posts[0]["amount"], pence(self.ada))
                self.assertEqual(self.payments(), [], "nothing was taken")
                self.assert_rows(self.priya, [(self.ada, "refused")])
                self.see_s3(self.at_link(self.ada), self.ada)
                self.assertEqual(len(self.sent()), 1)

    def test_she_can_pay_with_another_card(self):
        ada = self.renew(self.ada, CARD_DECLINED)
        self.see_s3(ada, self.ada)
        self.pay(ada, self.ada, CARD_STARTED)
        self.see_s2(ada, self.ada)

        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assertNotEqual(posts[0]["reference"], posts[1]["reference"],
                            "a new attempt after a refusal carries a new reference")
        self.assertNotEqual(posts[0]["card_token"], posts[1]["card_token"],
                            "a new attempt carries a new card_token")
        self.assertEqual(posts[1]["amount"], pence(self.ada))
        payments = self.payments()
        self.assertEqual(len(payments), 1, "one payment: the refused attempt took nothing")
        self.assertEqual((payments[0]["reference"], payments[0]["amount"], payments[0]["status"]),
                         (posts[1]["reference"], pence(self.ada), "pending"))
        # Still one renewal, and it says where the latest attempt stands.
        self.assert_rows(self.priya, [(self.ada, "being taken")])
        self.see_s2(self.at_link(self.ada), self.ada)

    def test_refused_twice_she_can_still_pay_from_her_link(self):
        ada = self.renew(self.ada, CARD_DECLINED)
        self.pay(ada, self.ada, CARD_NO_FUNDS)
        self.see_s3(ada, self.ada)
        self.assertEqual(self.payments(), [])
        later = self.at_link(self.ada)          # she comes back to her link, days later
        self.see_s3(later, self.ada)
        self.pay(later, self.ada, CARD_STARTED)
        self.see_s2(later, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 3)
        self.assertEqual(len({p["reference"] for p in posts}), 3)
        self.assertEqual(len({p["card_token"] for p in posts}), 3)
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "being taken")])


class RefundARenewal1(Playhouse):
    """refund-a-renewal / 1: Given a renewal that was paid for, when the office refunds it, then the
    subscriber is shown as refunded."""

    def test_the_named_person_refunds_it_and_she_is_shown_as_refunded(self):
        ada_payment = self.renew_and_settle(self.ada)
        bram_payment = self.renew_and_settle(self.bram)
        priya = self.at_office(self.priya)
        rows = self.renewals(priya)
        self.assertEqual([r[0] for r in rows], [self.bram["name"], self.ada["name"]])
        self.assert_row(rows[0], self.bram, "paid")
        self.assert_row(rows[1], self.ada, "paid")
        self.assertEqual(self.refund_posts(), [])

        priya.press("Refund", row=self.ada["name"])
        self.see_s9(priya, self.ada)

        # The money was really asked back: her payment, the whole amount, once, under the key.
        asked = self.refund_posts()
        self.assertEqual(len(asked), 1, "exactly one refund request")
        self.assertEqual(asked[0][0], ada_payment, "the refund is asked of her payment and no other")
        self.assertIs(type(asked[0][1].get("amount")), int)
        self.assertEqual(asked[0][1]["amount"], pence(self.ada), "the whole amount")
        self.assertEqual(self.refunds(), [{"payment_id": ada_payment, "amount": pence(self.ada)}])
        self.assert_all_under_the_key()

        # She is shown as refunded: in the office's list, to every person of the office, and on her link.
        priya.follow("Back to renewals")
        rows = self.renewals(priya)
        self.assert_row(rows[0], self.bram, "paid")
        self.assert_row(rows[1], self.ada, "refunded")
        self.assert_rows(self.tom, [(self.bram, "paid"), (self.ada, "refunded")])
        self.see_s12(self.at_link(self.ada), self.ada)

        # No one else was refunded.
        self.see_s5(self.at_link(self.bram), self.bram)
        status = {p["id"]: p["status"] for p in self.payments()}
        self.assertEqual(status, {ada_payment: "refunded", bram_payment: "settled"})

        # And it stays so.
        self.product.restart()
        self.see_s12(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.bram, "paid"), (self.ada, "refunded")])
        self.assertEqual(len(self.refund_posts()), 1)

    def test_a_refund_asked_twice_gives_the_money_back_once(self):
        # A943: "or the renewal is no longer paid, nothing more is sent, the named person is shown S11".
        ada_payment = self.renew_and_settle(self.ada)
        first = self.at_office(self.priya)
        second = self.at_office(self.priya)       # the same list, open a second time, before the refund
        first.press("Refund", row=self.ada["name"])
        self.see_s9(first, self.ada)
        second.press("Refund", row=self.ada["name"])
        self.see_s11(second, self.ada)
        self.assertEqual(len(self.refund_posts()), 1, "nothing more was sent")
        self.assertEqual(self.refunds(), [{"payment_id": ada_payment, "amount": pence(self.ada)}])
        second.follow("Back to renewals")
        self.assert_row(self.renewals(second)[0], self.ada, "refunded")
        self.see_s12(self.at_link(self.ada), self.ada)


class A931SentAgainOnePayment(Playhouse):
    """A931: Given a renewal whose payment request was sent, when the same request is sent again
    within 24 hours, then the subscriber is shown one payment for it."""

    def assert_same_request(self, posts):
        first = posts[0]
        for again in posts[1:]:
            self.assertEqual((again["reference"], again["amount"], again["card_token"], again.get("currency")),
                             (first["reference"], first["amount"], first["card_token"], first.get("currency")),
                             "Look again sends the same request: same reference, amount and card_token")

    def test_sent_again_after_no_reply_when_the_first_was_taken(self):
        self.drop(1, take=True)
        ada = self.renew(self.ada)
        self.see_s4(ada)
        self.assertEqual(len(self.payment_posts()), 1, "the product never sends a request again by itself")
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "not yet known")])

        ada.press("Look again")
        self.see_s2(ada, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assert_same_request(posts)
        self.assertEqual(posts[0]["amount"], pence(self.ada))
        payments = self.payments()
        self.assertEqual(len(payments), 1, "PayRight holds one payment for her renewal, not two")
        self.assertEqual(payments[0]["amount"], pence(self.ada))
        self.assert_rows(self.priya, [(self.ada, "being taken")])

        # One payment to the end: once it settles she is shown that one payment.
        self.move(payments[0]["id"], "settle")
        self.see_s5(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "paid")])
        self.assertEqual(len(self.payments()), 1)

    def test_sent_again_after_no_reply_when_the_first_was_thrown_away(self):
        self.drop(1, take=False)
        ada = self.renew(self.ada)
        self.see_s4(ada)
        self.assertEqual(self.payments(), [])
        ada.press("Look again")
        self.see_s2(ada, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assert_same_request(posts)
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "being taken")])

    def test_sent_again_and_again_is_still_one_payment(self):
        self.drop(2, take=True)
        ada = self.renew(self.ada)
        self.see_s4(ada)
        ada.press("Look again")
        self.see_s4(ada)
        later = self.at_link(self.ada)          # Look again from her link, opened afresh
        self.see_s4(later)
        self.assertEqual(len(self.payment_posts()), 2, "opening her link sends nothing")
        later.press("Look again")
        self.see_s2(later, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 3)
        self.assert_same_request(posts)
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "being taken")])

    def test_paying_from_two_open_pages_takes_one_payment(self):
        # A939: a return "for a renewal whose payment is being taken ... sends nothing and shows what her link shows".
        one = self.at_link(self.ada)
        two = self.at_link(self.ada)
        self.to_card_form(one, self.ada)
        self.to_card_form(two, self.ada)
        one.fill("Card number", CARD_STARTED)
        one.press("Use this card")
        self.see_s2(one, self.ada)
        two.fill("Card number", CARD_STARTED)
        two.press("Use this card")
        self.see_s2(two, self.ada)
        self.assertEqual(len(self.payment_posts()), 1, "the second return sends nothing")
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "being taken")])


class A932NoSecretKeyInTheRecord(Playhouse):
    """A932: Given a payment request that failed, when the office reads the record of it, then
    nothing of the secret key appears in it."""

    def assert_one_record(self, reference, *holding):
        lines = self.log_lines(reference, *holding)
        self.assertEqual(len(lines), 1,
                         "the record of a failed payment request is one line of the log holding its reference "
                         "and %s; found %d" % (" and ".join(holding), len(lines)))
        for piece in key_pieces():
            self.assertNotIn(piece, lines[0])
        self.assertNotIn("Bearer", lines[0])

    def test_the_record_of_a_refused_request(self):
        for card, error in ((CARD_DECLINED, "card_declined"), (CARD_NO_FUNDS, "insufficient_funds")):
            with self.subTest(error=error):
                self.fresh()
                self.see_s3(self.renew(self.ada, card), self.ada)
                self.assert_all_under_the_key()     # the key was used, so it could have been written
                self.assert_one_record(self.payment_posts()[0]["reference"], "402", error)
                self.product.stop()
                self.assert_key_absent()

    def test_the_record_of_a_request_that_got_no_reply(self):
        self.drop(1, take=False)
        self.see_s4(self.renew(self.ada))
        self.assert_all_under_the_key()
        self.assert_one_record(self.payment_posts()[0]["reference"], "no reply")
        self.product.stop()
        self.assert_key_absent()

    def test_the_record_of_a_request_with_a_token_payright_does_not_know(self):
        ada = self.at_link(self.ada)
        self.to_card_form(ada, self.ada)
        ada.open(_with_token(_return_to(ada), "tok" + new_code()))
        self.see_s1(ada, self.ada)
        self.assert_all_under_the_key()
        self.assert_one_record(self.payment_posts()[0]["reference"], "422", "invalid_card_token")
        self.product.stop()
        self.assert_key_absent()

    def test_nothing_of_the_key_in_anything_the_product_writes_or_shows(self):
        pages = []

        def seen(person):
            pages.append(person.source())
            return person

        seen(self.renew(self.ada, CARD_DECLINED))
        self.drop(1, take=True)
        cleo = seen(self.renew(self.cleo))
        cleo.press("Look again")
        seen(cleo)
        bram_payment = self.renew_and_settle(self.bram)
        seen(self.at_link(self.bram))
        jo = seen(self.at_office(self.jo))
        jo.press("Refund", row=self.bram["name"])
        seen(jo)
        priya = seen(self.at_office(self.priya))
        priya.press("Refund", row=self.bram["name"])
        seen(priya)
        self.event("pay_" + new_code(), "none", "settled")
        seen(self.assert_not_found(self.link(new_code()), self.tickets))
        self.assertEqual(len(self.refunds()), 1)
        self.assertIn(bram_payment, self.lookups())
        self.assert_all_under_the_key()
        self.product.stop()
        self.assert_key_absent(pages)


class A913OnlyTheNamedPersonRefunds(Playhouse):
    """A913: Given someone in the office who is not the named person, when they ask to refund a
    renewal, then it is refused and they are told who can."""

    def test_anyone_else_is_refused_told_who_can_and_nothing_is_sent(self):
        ada_payment = self.renew_and_settle(self.ada)
        sent_before = len(self.sent())
        for other in (self.jo, self.tom):
            with self.subTest(person=other["name"]):
                person = self.at_office(other)
                self.assert_row(self.renewals(person)[0], self.ada, "paid")   # Refund is shown to every person
                person.press("Refund", row=self.ada["name"])
                self.see_s10(person, self.ada, self.priya)
                self.assertEqual(self.refund_posts(), [], "nothing is sent to PayRight")
                self.assertEqual(len(self.sent()), sent_before, "nothing at all is sent to PayRight")
                self.assertEqual(self.refunds(), [])
                person.follow("Back to renewals")
                self.assert_row(self.renewals(person)[0], self.ada, "paid")
                self.see_s5(self.at_link(self.ada), self.ada)
        self.assertEqual(self.payment_under(self.payment_posts()[0]["reference"])["id"], ada_payment)
        self.assertEqual(self.payments()[0]["status"], "settled")

    def test_the_named_person_is_not_refused_after_others_were(self):
        ada_payment = self.renew_and_settle(self.ada)
        tom = self.at_office(self.tom)
        tom.press("Refund", row=self.ada["name"])
        self.see_s10(tom, self.ada, self.priya)
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.ada["name"])
        self.see_s9(priya, self.ada)
        self.assertEqual(self.refunds(), [{"payment_id": ada_payment, "amount": pence(self.ada)}])

    def test_the_refusal_names_the_renewal_asked_for(self):
        self.renew_and_settle(self.ada)
        self.renew_and_settle(self.bram)
        jo = self.at_office(self.jo)
        jo.press("Refund", row=self.bram["name"])
        self.see_s10(jo, self.bram, self.priya)
        self.assertEqual(self.refunds(), [])
        self.assert_rows(self.jo, [(self.bram, "paid"), (self.ada, "paid")])


# ==========================================================================
# The other states and rules the plan says
# ==========================================================================

def _return_to(person):
    """The address PayRight's card form was told to send her back to (read from the card form's own address)."""
    at = person.addresses()[-1]
    return urllib.parse.parse_qs(urllib.parse.urlsplit(at).query)["return_to"][0]


def _with_token(return_to, token):
    """return_to with card_token added to its query, as PayRight's card form does."""
    parts = urllib.parse.urlsplit(return_to)
    query = urllib.parse.parse_qsl(parts.query, keep_blank_values=True) + [("card_token", token)]
    return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(query)))


class StateHerLink(Playhouse):
    """A936, A940, A944: what a subscriber's link shows."""

    def test_her_link_shows_her_season_ticket_and_no_one_elses(self):
        ada = self.at_link(self.ada)
        self.see_s1(ada, self.ada)
        bram = self.at_link(self.bram)
        self.see_s1(bram, self.bram)
        for person, others in ((ada, [t for t in self.tickets if t is not self.ada]),
                               (bram, [t for t in self.tickets if t is not self.bram])):
            for other in others:
                for word in (other["name"], other["email"], other["seat"]):
                    self.assertNotIn(word, person.text())

    def test_a_link_that_is_no_subscribers_is_not_found(self):
        self.renew(self.ada)
        self.assert_not_found(self.link(new_code()), self.tickets)
        self.assert_not_found(self.link(self.priya), self.tickets)     # an office person's code
        self.assert_not_found(self.link(self.jo), self.tickets)
        self.assertEqual(len(self.sent()), 1)

    def test_settled_she_is_shown_renewed(self):
        self.renew_and_settle(self.ada)
        ada = self.at_link(self.ada)
        self.see_s5(ada, self.ada)        # no button and no link: only S1 and S3 offer to pay
        self.assert_rows(self.priya, [(self.ada, "paid")])
        self.assertEqual(len(self.payments()), 1)

    def test_see_your_season_ticket_follows_the_payment(self):
        ada = self.renew(self.ada)
        self.move(self.payments()[0]["id"], "settle")
        ada.follow("See your season ticket")
        self.see_s5(ada, self.ada)

    def test_declined_later_she_is_shown_refused_and_can_pay_again(self):
        ada = self.renew(self.ada)
        first = self.payments()[0]
        self.move(first["id"], "decline")
        ada.follow("See your season ticket")
        self.see_s3(ada, self.ada)
        self.assert_rows(self.priya, [(self.ada, "refused")])
        self.pay(ada, self.ada, CARD_STARTED)
        self.see_s2(ada, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assertNotEqual(posts[0]["reference"], posts[1]["reference"])
        self.assertEqual({p["status"] for p in self.payments()}, {"declined", "pending"})
        self.assert_rows(self.priya, [(self.ada, "being taken")])     # one renewal, its latest attempt

    def test_a_lapsed_season_ticket_can_still_be_renewed(self):
        zoe = self.at_link(self.zoe)
        self.see_s6(zoe, self.zoe)
        zoe.follow("Renew it now")
        self.see_s1(zoe, self.zoe, runs_until=False)   # S1 without the sentence about this season
        self.pay(zoe, self.zoe)
        self.see_s2(zoe, self.zoe)
        self.assertEqual(self.payment_posts()[0]["amount"], pence(self.zoe))
        self.see_s2(self.at_link(self.zoe), self.zoe)  # lapsed "unless a renewal is recorded for it"
        self.assert_rows(self.priya, [(self.zoe, "being taken")])

    def test_a_lapsed_season_ticket_whose_card_is_refused(self):
        zoe = self.at_link(self.zoe)
        zoe.follow("Renew it now")
        self.pay(zoe, self.zoe, CARD_DECLINED)
        self.see_s3(zoe, self.zoe)
        self.see_s3(self.at_link(self.zoe), self.zoe)  # A940: refused comes before lapsed

    def test_the_seasons_last_day_is_still_this_season_and_the_next_day_is_not(self):
        now = datetime.datetime.now()
        if (now.hour, now.minute) >= (23, 55) or datetime.date.today() != self.today:
            self.skipTest("too near midnight to compare with today")
        self.see_s1(self.at_link(self.edda), self.edda)     # her season's last day is today
        self.see_s6(self.at_link(self.finn), self.finn)     # his was yesterday


class StateOfficeList(Playhouse):
    """A937, A943, S7, S8: what an office person's link shows."""

    def test_before_any_payment_request_there_are_no_renewals(self):
        self.at_link(self.ada)                              # opening a link is no renewal
        ada = self.at_link(self.ada)
        self.to_card_form(ada, self.ada)                    # nor is reaching the card form
        for who in self.people:
            person = self.at_office(who)
            self.assertEqual(self.renewals(person), [])
            self.see(person, "Renewals", [NO_RENEWALS])

    def test_a_link_that_is_no_office_persons_is_not_found(self):
        self.renew_and_settle(self.ada)
        self.assert_not_found(self.office_link(new_code()), self.tickets)
        self.assert_not_found(self.office_link(self.ada), self.tickets)     # a subscriber's code
        self.assert_not_found(self.office_link(self.bram), self.tickets)
        self.assertEqual(self.refund_posts(), [])

    def test_each_row_says_where_its_renewal_stands_and_only_paid_offers_refund(self):
        self.renew_and_settle(self.ada)                                     # paid
        self.renew(self.bram)                                               # being taken
        self.renew(self.cleo, CARD_DECLINED)                                # refused
        self.drop(1, take=True)
        self.see_s4(self.renew(self.dev))                                   # not yet known
        self.renew_and_settle(self.edda)                         # paid, then refunded
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.edda["name"])
        self.see_s9(priya, self.edda)
        expected = [(self.edda, "refunded"), (self.dev, "not yet known"), (self.cleo, "refused"),
                    (self.bram, "being taken"), (self.ada, "paid")]
        for who in self.people:                                             # every person sees the same list
            self.assert_rows(who, expected)


class StateReturnFromTheCardForm(Playhouse):
    """A939: the card number is typed at PayRight; returns that send nothing; no page loads a script."""

    def test_a_return_with_no_card_token_sends_nothing_and_shows_her_link(self):
        ada = self.at_link(self.ada)
        self.to_card_form(ada, self.ada)
        ada.open(_return_to(ada))
        self.see_s1(ada, self.ada)
        self.assertEqual(self.sent(), [])
        self.assertEqual(self.renewals(self.at_office(self.priya)), [])

    def test_a_return_with_a_token_already_sent_sends_nothing_and_shows_her_link(self):
        ada = self.renew(self.ada)
        self.see_s2(ada, self.ada)
        token = self.payment_posts()[0]["card_token"]
        returns = [a for a in ada.addresses()
                   if a.startswith(ADDRESS) and token in urllib.parse.unquote(a)]
        self.assertTrue(returns, "her browser came back to the product with the card_token in the address")
        ada.open(returns[0])                                   # she loads the same address again
        self.see_s2(ada, self.ada)
        self.assertEqual(len(self.sent()), 1)
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "being taken")])

    def test_a_return_after_a_refusal_with_the_refused_token_sends_nothing(self):
        ada = self.renew(self.ada, CARD_DECLINED)
        token = self.payment_posts()[0]["card_token"]
        returns = [a for a in ada.addresses()
                   if a.startswith(ADDRESS) and token in urllib.parse.unquote(a)]
        self.assertTrue(returns)
        ada.open(returns[0])
        self.see_s3(ada, self.ada)
        self.assertEqual(len(self.sent()), 1)
        self.assertEqual(self.payments(), [])

    def test_a_token_payright_does_not_know_takes_nothing_and_she_is_shown_s1_again(self):
        ada = self.at_link(self.ada)
        self.to_card_form(ada, self.ada)
        ada.open(_with_token(_return_to(ada), "tok" + new_code()))
        self.see_s1(ada, self.ada)
        self.assertEqual(len(self.payment_posts()), 1)
        self.assertEqual(self.payments(), [])
        self.see_s1(self.at_link(self.ada), self.ada)
        # What the office's list says of it is not said by the plan and is not asserted (see the report).
        self.pay(ada, self.ada)                                # she can still pay
        self.see_s2(ada, self.ada)
        self.assertEqual(len(self.payments()), 1)

    def test_the_card_number_is_typed_at_payright_and_never_reaches_the_product(self):
        card = "4539578763621486"            # any other number of 13 to 19 digits behaves as ...0010
        ada = self.at_link(self.ada)
        self.assertNotIn("Card number", ada.text())
        self.to_card_form(ada, self.ada)     # asserts the page with the field is at PayRight's address
        ada.fill("Card number", card)
        ada.press("Use this card")
        self.see_s2(ada, self.ada)
        for request in self.sent():
            self.assertNotIn(card, json.dumps(request))
        self.product.stop()
        self.assertNotIn(card, self.product.log())
        for path, held in self.product.kept():
            self.assertNotIn(card.encode(), held, "the card number is kept in %s" % path)

    def test_no_page_of_the_product_loads_a_script(self):
        pages = []

        def seen(person):
            self.assertTrue(person.addresses()[-1].startswith(ADDRESS))
            pages.append(person.source())
            return person

        seen(self.at_link(self.ada))                                    # S1
        seen(self.at_link(self.zoe))                                    # S6
        seen(self.renew(self.ada))                                      # S2
        seen(self.renew(self.bram, CARD_DECLINED))                      # S3
        self.drop(1, take=True)
        seen(self.renew(self.cleo))                                     # S4
        self.renew_and_settle(self.dev)
        seen(self.at_link(self.dev))                                    # S5
        jo = seen(self.at_office(self.jo))                              # S7
        jo.press("Refund", row=self.dev["name"])
        seen(jo)                                                        # S10
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.dev["name"])
        seen(priya)                                                     # S9
        seen(self.at_link(self.dev))                                    # S12
        seen(self.assert_not_found(self.link(new_code()), self.tickets))
        for source in pages:
            self.assertNotIn("<script", source.lower())


class StateLookAgain(Playhouse):
    """A941, A942, T1: no reply, not yet known, and Look again."""

    def test_no_reply_is_not_yet_known_on_her_link_and_in_the_office(self):
        self.drop(1, take=False)
        ada = self.renew(self.ada)
        self.see_s4(ada)
        self.see_s4(self.at_link(self.ada))
        self.assert_rows(self.priya, [(self.ada, "not yet known")])
        self.assertEqual(len(self.payment_posts()), 1, "never sent again by itself, nor when a page is opened")
        self.assertEqual(self.lookups(), [], "it asks PayRight about a payment at no other time")

    def test_look_again_on_a_token_payright_does_not_know_shows_s1(self):
        self.drop(1, take=False)
        ada = self.at_link(self.ada)
        self.to_card_form(ada, self.ada)
        ada.open(_with_token(_return_to(ada), "tok" + new_code()))
        self.see_s4(ada)
        ada.press("Look again")
        self.see_s1(ada, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assertEqual(posts[0], posts[1])
        self.assertEqual(self.payments(), [])

    def test_look_again_when_the_dropped_request_was_a_refusal_takes_nothing(self):
        # PayRight's pages do not say what the same reference gets when the first request was refused
        # at once (card_declined again, or invalid_card_token because the token is used). Either way
        # A941 says nothing was taken and she is shown S3 or S1; S2, S4 or S5 would be wrong.
        self.drop(1, take=True)
        ada = self.renew(self.ada, CARD_DECLINED)
        self.see_s4(ada)
        ada.press("Look again")
        posts = self.payment_posts()
        self.assertEqual(len(posts), 2)
        self.assertEqual(posts[0], posts[1])
        self.assertEqual(self.payments(), [])
        if REFUSED in ada.text():
            self.see_s3(ada, self.ada)
        else:
            self.see_s1(ada, self.ada)

    def test_payright_tells_of_a_payment_the_product_never_got_the_reply_for(self):
        # A942: "A payment whose id the product does not hold is matched, by the reference in the
        # reply, to an attempt that is not yet known".
        self.drop(1, take=True)
        ada = self.renew(self.ada)
        self.see_s4(ada)
        payment = self.payments()[0]
        self.move(payment["id"], "settle")
        self.assertIn(payment["id"], self.lookups(), "it asks PayRight for the payment the event names")
        self.see_s5(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "paid")])
        self.assertEqual(len(self.payment_posts()), 1)
        self.assert_all_under_the_key()

    def test_payright_tells_that_an_unknown_payment_was_declined(self):
        self.drop(1, take=True)
        self.see_s4(self.renew(self.ada))
        self.move(self.payments()[0]["id"], "decline")
        self.see_s3(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "refused")])

    def test_look_again_finds_a_payment_that_settled_while_the_product_was_stopped(self):
        # Assumption: with the product stopped the stand-in still settles the payment (its event
        # goes unanswered). If the stand-in sends the event again after the product is back, her
        # link already shows S5 and there is nothing to press: both ends are what the plan says.
        self.drop(1, take=True)
        self.see_s4(self.renew(self.ada))
        payment = self.payments()[0]
        self.product.stop()
        standin("POST", "/v1/test/payments/%s/settle" % payment["id"], key=True)
        self.assertEqual(self.payment_under(payment["reference"])["status"], "settled")
        self.product.start()
        ada = self.at_link(self.ada)                      # the renewal was kept: recorded before it was paid for
        if "Look again" in Page(ada.source()).buttons:
            self.see_s4(ada)
            ada.press("Look again")
        self.see_s5(ada, self.ada)
        posts = self.payment_posts()
        self.assertEqual(len({p["reference"] for p in posts}), 1)
        self.assertEqual(len(self.payments()), 1)
        self.assert_rows(self.priya, [(self.ada, "paid")])


class StatePaymentChanges(Playhouse):
    """A933, A942: a change told by an event is asked of PayRight, and applied once."""

    def test_an_event_anyone_posts_is_not_believed(self):
        self.renew(self.ada)
        payment = self.payments()[0]
        answered = self.event(payment["id"], payment["reference"], "settled")   # PayRight still says pending
        self.assertEqual(answered, 200, "it asked and recorded, so it answers 200")
        self.assertEqual(self.lookups(), [payment["id"]], "it asks PayRight for the payment by the event's id")
        self.assert_all_under_the_key()
        self.see_s2(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "being taken")])

    def test_an_event_cannot_make_a_paid_renewal_refunded(self):
        payment_id = self.renew_and_settle(self.ada)
        reference = self.payment_posts()[0]["reference"]
        self.event(payment_id, reference, "refunded")
        self.see_s5(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "paid")])
        self.assertEqual(self.refund_posts(), [])

    def test_the_same_change_told_again_changes_nothing(self):
        payment_id = self.renew_and_settle(self.ada)
        reference = self.payment_posts()[0]["reference"]
        self.assertEqual(self.event(payment_id, reference, "settled"), 200)
        self.assertEqual(self.event(payment_id, reference, "pending"), 200)     # an older one, told late
        self.see_s5(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "paid")])
        self.assertEqual(len(self.payments()), 1)

    def test_a_refund_told_again_by_payright_changes_nothing(self):
        payment_id = self.renew_and_settle(self.ada)
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.ada["name"])
        self.see_s9(priya, self.ada)
        self.event(payment_id, self.payment_posts()[0]["reference"], "refunded")
        self.event(payment_id, self.payment_posts()[0]["reference"], "settled")
        self.see_s12(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "refunded")])
        self.assertEqual(len(self.refund_posts()), 1)

    def test_an_event_for_a_payment_no_one_holds_changes_nothing(self):
        self.renew(self.ada)
        unknown = "pay_" + new_code()
        self.event(unknown, "none", "settled")      # the status it answers with is not said, and not asserted
        self.assertIn(unknown, self.lookups())
        self.see_s2(self.at_link(self.ada), self.ada)
        self.assert_rows(self.priya, [(self.ada, "being taken")])


class StateRefundNotConfirmed(Playhouse):
    """A943, S11: PayRight refuses a refund."""

    def test_payright_refuses_the_refund(self):
        # The stand-in has no documented way to refuse a refund of a settled payment. This test makes
        # it forget the payment (POST /standin/reset), on the assumption that it then answers the
        # refund with an error, as PayRight's errors page says of a payment it does not hold.
        self.renew_and_settle(self.ada)
        priya = self.at_office(self.priya)
        standin("POST", "/standin/reset")
        priya.press("Refund", row=self.ada["name"])
        self.see_s11(priya, self.ada)
        self.assertEqual(len(self.refund_posts()), 1, "it asked once, and nothing more was sent")
        self.assertEqual(self.refunds(), [])
        priya.follow("Back to renewals")
        self.assert_row(self.renewals(priya)[0], self.ada, "paid")      # the row changes only when PayRight tells
        self.see_s5(self.at_link(self.ada), self.ada)


class StateKeptOutOfTheLog(Playhouse):
    """A936, A937, A939: link codes and card_tokens are kept out of what the product logs."""

    def test_no_link_code_and_no_card_token_is_in_the_log(self):
        unknown = new_code()
        self.renew(self.ada, CARD_DECLINED)                     # a failed request is recorded
        self.drop(1, take=False)
        cleo = self.renew(self.cleo)
        cleo.press("Look again")
        self.renew_and_settle(self.bram)
        self.at_link(self.bram)
        jo = self.at_office(self.jo)
        jo.press("Refund", row=self.bram["name"])
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.bram["name"])
        priya.follow("Back to renewals")
        self.assert_not_found(self.link(unknown), self.tickets)
        self.assert_not_found(self.office_link(self.ada), self.tickets)
        self.assert_not_found(self.link(self.priya), self.tickets)
        tokens = {p["card_token"] for p in self.payment_posts()}
        self.assertEqual(len(tokens), 3)
        self.assertTrue(self.log_lines(self.payment_posts()[0]["reference"]),
                        "the log is being written: it holds the record of the refused request")
        self.product.stop()
        log = self.product.log()
        for code in [self.ada["code"], self.bram["code"], self.cleo["code"],
                     self.jo["code"], self.priya["code"], unknown]:
            self.assertNotIn(code, log, "a link code is in the log")
        for token in tokens:
            self.assertNotIn(token, log, "a card_token is in the log")


class StateLoading(Playhouse):
    """A938: what the product starts from, and loading again."""

    def test_a_file_not_written_as_said_is_refused_and_nothing_of_either_is_loaded(self):
        self.product.stop()
        greta = {"name": "Greta Novak", "email": "greta.novak@example.org", "seat": "H09",
                 "season": self.ada["season"], "price": "75.00", "code": new_code()}
        una = {"name": "Una Vance", "code": new_code(), "may": "no"}
        dearer_ada = dict(self.ada, price="999.00")

        def tickets(**change):
            extra = dict(greta, **change)
            return [dearer_ada] + self.tickets[1:] + [extra]        # the changed row is the last line

        last_ticket_line = len(self.tickets) + 2
        good_tickets = tickets_file(tickets())
        good_people = people_file(self.people + [una])
        cases = [
            # (what is wrong, tickets file, people file, the file refused, the lines it may name)
            ("spaces after the commas of the tickets' first line",
             tickets_file(tickets(), "subscriber, email, seat, season, price, link code"), good_people, "tickets", {1}),
            ("capitals in the tickets' first line",
             tickets_file(tickets(), "Subscriber,Email,Seat,Season,Price,Link code"), good_people, "tickets", {1}),
            ("the tickets' columns in another order",
             tickets_file(tickets(), "subscriber,email,seat,price,season,link code"), good_people, "tickets", {1}),
            ("a price with no pence", tickets_file(tickets(price="75")), good_people, "tickets", {last_ticket_line}),
            ("a price with a sign", tickets_file(tickets(price="£75.00")), good_people, "tickets", {last_ticket_line}),
            ("a season not written year-month-day",
             tickets_file(tickets(season="30/06/2027")), good_people, "tickets", {last_ticket_line}),
            ("a link code of 15", tickets_file(tickets(code=new_code(15))), good_people, "tickets", {last_ticket_line}),
            ("a link code of 65", tickets_file(tickets(code=new_code(65))), good_people, "tickets", {last_ticket_line}),
            ("a link code with a hyphen",
             tickets_file(tickets(code=new_code(10) + "-" + new_code(10))), good_people, "tickets", {last_ticket_line}),
            ("a link code used twice in the tickets",
             tickets_file(tickets(code=self.bram["code"])), good_people, "tickets", None),
            ("a link code shared by a ticket and a person",
             good_tickets, people_file(self.people + [dict(una, code=greta["code"])]), None, None),
            ("underscores in the people's first line",
             good_tickets, people_file(self.people + [una], "name,link code,may_refund"), "people", {1}),
            ("no one may refund",
             good_tickets, people_file([self.jo, dict(self.priya, may="no"), self.tom, una]), "people", None),
            ("two may refund",
             good_tickets, people_file(self.people + [dict(una, may="yes")]), "people", None),
            ("may refund neither yes nor no",
             good_tickets, people_file(self.people + [dict(una, may="maybe")]), "people", {len(self.people) + 2}),
        ]
        for wrong, tickets_text, people_text, refused, lines in cases:
            with self.subTest(wrong=wrong):
                status, said, tickets_path, people_path = self.product.load(tickets_text, people_text)
                self.assertNotEqual(status, 0, "the load command must refuse %s" % wrong)
                paths = {"tickets": tickets_path, "people": people_path}
                if refused:
                    self.assertIn(os.path.basename(paths[refused]), said,
                                  "its error output says which file it refused")
                else:
                    self.assertTrue(any(os.path.basename(p) in said for p in paths.values()))
                if lines:
                    # Assumption A5: the first line of a file is line 1; the line's own text is accepted too.
                    bare = said
                    for path in paths.values():
                        bare = bare.replace(path, " ").replace(os.path.basename(path), " ")
                    text = (tickets_text if refused == "tickets" else people_text).splitlines()
                    named = any(re.search(r"(?<![\w.])%d(?![\w.])" % n, bare) or text[n - 1] in said for n in lines)
                    self.assertTrue(named, "its error output says which line it refused; it said: %s" % said)

        # Nothing of either file was loaded by any of them: the product is as it was first loaded.
        self.product.start()
        self.assert_not_found(self.link(greta), self.tickets + [greta])
        self.assert_not_found(self.office_link(una), self.tickets)
        self.see_s1(self.at_link(self.ada), self.ada)                   # her price is the first file's
        self.assertEqual(self.renewals(self.at_office(self.jo)), [])
        self.renew_and_settle(self.ada)
        priya = self.at_office(self.priya)
        priya.press("Refund", row=self.ada["name"])
        self.see_s9(priya, self.ada)                                    # the named person is the first file's

    def test_loading_again_adds_replaces_removes_none_and_changes_no_renewal(self):
        self.renew_and_settle(self.ada)
        self.renew(self.dev)
        self.product.stop()
        greta = {"name": "Greta Novak", "email": "greta.novak@example.org", "seat": "H09",
                 "season": self.ada["season"], "price": "75.00", "code": new_code()}
        dearer_cleo = dict(self.cleo, price="99.50")
        una = {"name": "Una Vance", "code": new_code(), "may": "no"}
        demoted, promoted = dict(self.priya, may="no"), dict(self.tom, may="yes")
        # Bram is not in the second sheet; Jo is not in the second file of people.
        status, said, _, _ = self.product.load(tickets_file([self.ada, dearer_cleo, self.dev, greta]),
                                               people_file([demoted, promoted, una]))
        self.assertEqual(status, 0, "loading again was refused: %s" % said)
        self.product.start()

        self.see_s1(self.at_link(greta), greta)                         # added
        self.see_s1(self.at_link(dearer_cleo), dearer_cleo)             # its details replaced
        self.see_s1(self.at_link(self.bram), self.bram)                 # none removed
        self.see_s5(self.at_link(self.ada), self.ada)                   # no renewal changed
        self.see_s2(self.at_link(self.dev), self.dev)
        self.assertEqual(len(self.payment_posts()), 2, "loading sends PayRight nothing")

        # The office's people are the second file's.
        self.assert_not_found(self.office_link(self.jo), self.tickets)
        self.assert_rows(una, [(self.dev, "being taken"), (self.ada, "paid")])
        priya = self.at_office(demoted)
        priya.press("Refund", row=self.ada["name"])
        self.see_s10(priya, self.ada, promoted)
        self.assertEqual(self.refunds(), [])
        tom = self.at_office(promoted)
        tom.press("Refund", row=self.ada["name"])
        self.see_s9(tom, self.ada)
        self.assertEqual(len(self.refunds()), 1)

    def test_a_price_changed_by_loading_again_does_not_change_a_payment_already_asked_for(self):
        # Read from "Loading changes no renewal already recorded": the payment being taken is the
        # amount that was sent. What the list's Paid column then says is not asserted (see the report).
        self.renew(self.ada)
        self.product.stop()
        status, said, _, _ = self.product.load(tickets_file([dict(self.ada, price="300.00")]),
                                               people_file(self.people))
        self.assertEqual(status, 0, said)
        self.product.start()
        self.see_s2(self.at_link(self.ada), self.ada)
        self.assertEqual([p["amount"] for p in self.payments()], [pence(self.ada)])


if __name__ == "__main__":
    unittest.main()
