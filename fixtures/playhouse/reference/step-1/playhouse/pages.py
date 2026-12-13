"""Subscriber and office pages: who is known by the link they opened, and what each is shown."""

import datetime
import pathlib
import string
from http.server import BaseHTTPRequestHandler

from playhouse import renewal

SCREENS = pathlib.Path(__file__).parent / "screens"


def screen(name, **shown):
    """A screen as the plan drew it, with what this person is shown put in."""
    drawn = (SCREENS / f"{name}.html").read_text(encoding="utf-8")
    return string.Template(drawn).substitute(shown).encode("utf-8")


def season_ticket(code, ticket, renewing):
    """What a subscriber's link shows, by where their season ticket stands; `renewing` once
    they have asked to renew one that has lapsed."""
    if not renewal.lapsed(ticket, datetime.date.today()):
        name = "renew"
    elif renewing:
        name = "renew-lapsed"
    else:
        name = "lapsed"
    until = renewal.day(ticket["season"])
    return screen(name, code=code, price=ticket["price"], until=until)


class Pages(BaseHTTPRequestHandler):
    """Answers each request for a page. Start-up hands it what is kept."""

    def do_GET(self):
        kind, _, rest = self.path.strip("/").partition("/")
        code, _, asked = rest.partition("/")
        if kind == "ticket" and code in self.kept["tickets"]:
            self.answer(200, season_ticket(code, self.kept["tickets"][code], asked))
        elif kind == "office" and code in self.kept["people"]:
            self.answer(200, screen("office-empty"))
        else:
            self.answer(404, screen("not-found"))

    def answer(self, status, page):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page)

    def log_message(self, *_said):
        """Nothing of a request is logged: its address holds the person's code."""
