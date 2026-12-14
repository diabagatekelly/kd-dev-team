"""Subscriber and office pages: who is known by the link they opened, and what each is shown."""

import datetime
import pathlib
import string
import urllib.parse
from http.server import BaseHTTPRequestHandler

from playhouse import renewal

SCREENS = pathlib.Path(__file__).parent / "screens"


def screen(name, **shown):
    """A screen as the plan drew it, with what this person is shown put in."""
    drawn = (SCREENS / f"{name}.html").read_text(encoding="utf-8")
    return string.Template(drawn).substitute(shown).encode("utf-8")


def season_ticket(code, ticket, held, renewing):
    """What a subscriber's link shows, by where their season ticket stands: `held` is its renewal,
    with how its payment stands, and `renewing` is set once they ask to renew a lapsed one."""
    if held.get("stands") == "pending":
        name = "recorded"
    elif held.get("stands") == "declined":
        name = "refused"
    elif held.get("stands") == renewal.NOT_KNOWN:
        name = "unknown"
    elif not renewal.lapsed(ticket, datetime.date.today()):
        name = "renew"
    elif renewing:
        name = "renew-lapsed"
    else:
        name = "lapsed"
    until = renewal.day(ticket["season"])
    return screen(name, code=code, price=ticket["price"], until=until)


class Pages(BaseHTTPRequestHandler):
    """Answers each request for a page. Start-up hands it what is kept, and PayRight."""

    def do_GET(self):
        asked = urllib.parse.urlsplit(self.path)
        kind, _, rest = asked.path.strip("/").partition("/")
        code, _, what = rest.partition("/")
        ticket = self.kept["tickets"].get(code)
        if kind == "ticket" and ticket and what == "paid":
            token = dict(urllib.parse.parse_qsl(asked.query)).get("card_token")
            renewal.pay(self.kept, self.payright, code, token)
            self.go(f"/ticket/{code}")
        elif kind == "ticket" and ticket:
            self.answer(200, season_ticket(code, ticket, self.kept["renewals"].get(code, {}), what))
        elif kind == "office" and code in self.kept["people"]:
            self.answer(200, screen("office-empty"))
        else:
            self.answer(404, screen("not-found"))

    def do_POST(self):
        """The button that pays: to PayRight's card form, which sends them back here."""
        back = f"http://{self.headers['Host']}{self.path.removesuffix('/renew')}/paid"
        self.go(f"{self.payright.address}/card-form?" + urllib.parse.urlencode({"return_to": back}))

    def go(self, address):
        self.send_response(303)
        self.send_header("Location", address)
        self.end_headers()

    def answer(self, status, page):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, *_said):
        """Nothing of a request is logged: its address holds the person's code."""
